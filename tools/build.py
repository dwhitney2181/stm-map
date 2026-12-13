#!/usr/bin/env python3
"""Merge the raw sources into data/episodes.json for the map.

Priority when sources disagree:
  location / details : Desmond's log  >  fan sheet  >  show feed
  release date       : show feed (public date)  >  Desmond's log  >  fan sheet
Nothing is invented: a field no source has is simply left out, and every
episode records which sources it came from.

Geocoding uses OpenStreetMap's Nominatim (1 request/second, results cached in
data/geocache.json so each town is only looked up once). Run with --no-geocode
to build from the cache alone.
"""
import csv
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

import content_warnings  # tools/content_warnings.py
import scenes  # tools/scenes.py

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW = os.path.join(ROOT, "data", "raw")
OUT = os.path.join(ROOT, "data", "episodes.json")
CACHE = os.path.join(ROOT, "data", "geocache.json")
OVERRIDES = os.path.join(ROOT, "data", "location_overrides.json")

UA = "stm-map/1.0 (+https://github.com/dwhitney2181/stm-map)"
NS = {"itunes": "http://www.itunes.com/dtds/podcast-1.0.dtd"}

US = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas",
    "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware",
    "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii",
    "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas",
    "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland",
    "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi",
    "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
    "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York",
    "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma",
    "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
    "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah",
    "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia",
    "WI": "Wisconsin", "WY": "Wyoming", "PR": "Puerto Rico", "GU": "Guam",
    "VI": "U.S. Virgin Islands",
}
BY_NAME = {v.lower(): k for k, v in US.items()}
BY_NAME.update({"washington d.c.": "DC", "washington, d.c.": "DC", "d.c.": "DC",
                "virgin islands": "VI", "massachussets": "MA", "massachusets": "MA",
                "conneticut": "CT", "pennsylvannia": "PA", "tennesee": "TN",
                "missisippi": "MS", "louisianna": "LA", "west virgina": "WV"})

# Places outside the US that can end an episode title ("Town, Ontario").
INTL = {
    "canada", "alberta", "british columbia", "manitoba", "new brunswick",
    "newfoundland", "newfoundland and labrador", "nova scotia", "ontario", "quebec",
    "saskatchewan", "prince edward island", "yukon", "england", "scotland", "wales",
    "northern ireland", "ireland", "uk", "united kingdom", "australia",
    "new south wales", "queensland", "south australia", "victoria",
    "western australia", "tasmania", "northern territory", "new zealand", "mexico",
    "germany", "france", "italy", "spain", "japan", "norway", "sweden", "iceland",
    "netherlands", "belgium", "denmark", "finland", "south africa", "india",
}
ALIASES = {"can": "Canada", "u.k.": "UK", "u.k": "UK", "aus": "Australia", "nz": "New Zealand"}

# Geocoder results that are a road, building, park etc. rather than a town.
BAD_KINDS = ("highway/", "building/", "amenity/", "leisure/", "water/", "railway/",
             "shop/", "tourism/", "office/", "natural/", "landuse/", "man_made/")


# ---------------------------------------------------------------- helpers
def clean(s):
    if s is None:
        return ""
    s = str(s).replace("\r\n", "\n").replace("\r", "\n")
    s = re.sub(r"[ \t]+", " ", s)
    s = "\n".join(line.strip() for line in s.split("\n"))
    return s.strip()


def key(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def one_line(s):
    """Fan-sheet cells sometimes carry notes ("Ontario,\\nCanada", "...\\n\\n1ST INTL
    EPISODE!!", "Florida,\\n&\\nTexas"): keep the first place, on one line."""
    s = clean(s)
    s = re.split(r"\n\s*\n", s, maxsplit=1)[0]
    s = re.sub(r"\s*\n\s*", " ", s)
    s = re.split(r"\s+&\s+|\s+/\s+", s, maxsplit=1)[0]
    return s.strip(" ,;")


def region_info(region):
    """'AR ', 'Arkansas' or 'Ontario, Canada' -> (display, state_abbr or None)."""
    r = one_line(region).rstrip(".")
    parts = [p.strip() for p in r.split(",")]
    r = ", ".join(ALIASES.get(p.lower(), p) for p in parts if p)
    if not r:
        return "", None
    up = r.upper()
    if up in US:
        return US[up], up
    if r.lower() in BY_NAME:
        ab = BY_NAME[r.lower()]
        return US[ab], ab
    return r, None


def first_int(s):
    m = re.match(r"\s*#?(\d+)", s or "")
    return int(m.group(1)) if m else None


def yes(s):
    s = clean(s).lower()
    if s in ("y", "yes", "true", "x"):
        return True
    if s in ("n", "no", "false", "n/a", ""):
        return False
    return s.startswith("y")


def iso(dt):
    return dt.strftime("%Y-%m-%d") if dt else None


def parse_date(s):
    s = clean(s)
    for fmt in ("%a, %b %d, %Y", "%b %d, %Y", "%B %d, %Y", "%m/%d/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            pass
    return None


def strip_html(s):
    s = re.sub(r"<\s*br\s*/?>", "\n", s or "", flags=re.I)
    s = re.sub(r"</p\s*>", "\n\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    return clean(html.unescape(s))


PROMO = re.compile(
    r"^(go to|donate|hosted by|new episodes|check us out|get your tickets|tickets are|"
    r"video playback|follow us|see privacy|instagram|facebook|twitter|patreon|"
    r"check out james|www\.|https?://|support (this|the) show|use code|sponsor)",
    re.I)


def feed_summary(desc):
    text = strip_html(desc)
    paras = [p.strip() for p in re.split(r"\n\s*\n|\n", text) if p.strip()]
    keep = [p for p in paras if not PROMO.match(p)]
    for p in keep:
        if p.lower().startswith("this week"):
            return p
    return keep[0] if keep else ""


def split_along(text):
    """Older feed descriptions run 'This week...' and 'Along the way...' together."""
    m = re.search(r"\s*(\(part \d\)\s*)?Along the way\b", text, re.I)
    if m and m.start() > 0:
        return {"summary": text[:m.start()].strip(), "along": text[m.start():].strip()}
    return {"summary": text, "along": ""}


# ------------------------------------------------------------ the sources
def is_region(s):
    s = s.strip().rstrip(".").lower()
    return s.upper() in US or s in BY_NAME or s in INTL or s in ALIASES


def parse_feed_title(title):
    """'#272 - STM Express - Groundhog For Breakfast - Elizabeth, West Virginia'
       '#11 - Murder & Worse in South Lake Tahoe, California - Part 1'
       'Lawnmower Man - Willard, Ohio - SPECIAL GUEST: WILL FORTE!!'
    -> (number or None, title, (town, region) or None)"""
    parts = [p.strip() for p in re.split(r"\s+[-–—]\s+", title) if p.strip()]
    num = None
    if parts and re.fullmatch(r"#?\d+", parts[0]):
        num = int(parts.pop(0).lstrip("#"))
    if parts and re.fullmatch(r"stm express", parts[0], re.I):
        parts.pop(0)
    def place(s):  # "Town, Region" or "Town, Province, Country"
        segs = [x.strip() for x in s.split(",")]
        if 2 <= len(segs) <= 3 and segs[0] and is_region(segs[-1]):
            return segs[0], ", ".join(segs[1:])
        return None

    # a whole segment that is the place, searched from the end
    for i in range(len(parts) - 1, 0, -1):
        loc = place(parts[i])
        if loc:
            return num, " - ".join(parts[:i] + parts[i + 1:]), loc
    # older style: "Three Charred Bodies in Manistique, Michigan"
    for i in range(len(parts) - 1, -1, -1):
        m = re.match(r"^(.*\S)\s+in\s+([^,]+,.+)$", parts[i])
        loc = m and place(m.group(2))
        if loc:
            return num, " - ".join(parts[:i] + [m.group(1).rstrip(" ,;")] + parts[i + 1:]), loc
    return num, " - ".join(parts), None


def read_feed():
    path = os.path.join(RAW, "feed.xml")
    if not os.path.exists(path):
        return []
    root = ET.parse(path).getroot()
    items = []
    for it in root.iter("item"):
        title = clean(it.findtext("title"))
        num, name, loc = parse_feed_title(title)
        num = first_int(it.findtext("itunes:episode", namespaces=NS) or "") or num
        try:
            date = parsedate_to_datetime(it.findtext("pubDate") or "")
        except (TypeError, ValueError):
            date = None
        items.append({
            "num": num,
            "name": name,
            "raw_title": title,
            "loc": loc,
            "date": date,
            **split_along(feed_summary(it.findtext("description") or "")),
            "type": clean(it.findtext("itunes:episodeType", namespaces=NS)),
            "express": bool(re.search(r"\bSTM Express\b", title, re.I)),
            "duration": clean(it.findtext("itunes:duration", namespaces=NS)),
            "link": clean(it.findtext("link")),
            "guid": clean(it.findtext("guid")),
        })
    return items


FAN_COLS = [  # (field, header starts with)
    ("num", "wondery ep"), ("netflix", "netflix ep"), ("express", "express"),
    ("live", "live"), ("title", "episode title"), ("town", "small town name"),
    ("region", "state/"), ("release", "release date"), ("length", "length"),
    ("summary", "this week"), ("along", "along the way"), ("triggers", "trigger"),
    ("crime_date", "date of crime"), ("victims", "victim(s)"),
    ("perps", "perpetrator"), ("info", "add'l information"),
    ("survivors", "survivor"), ("jr", "is there a jr"), ("meth", "is meth"),
    ("motto", "town motto"), ("hava", "hava nagila"),
    ("spoiler", "summary (w/ spoilers)"), ("outcome", "crime convicted of"),
    ("panhandle", "pan-handle"), ("rants", "rants"),
]

NA = ("n/a", "na", "-", "none")


def is_unsolved(criminals, notes=""):
    """No one convicted of the killing: research notes say "Unsolved as of ...", the
    criminals cell starts with Unsolved/Unknown/Undetermined, or everyone listed is a
    suspect or was wrongly convicted."""
    if re.search(r"\bunsolved as of\b", notes or "", re.I):
        return True
    lines = [l.strip() for l in re.split(r"[\n;]", criminals or "") if l.strip()]
    if not lines:
        return False
    if re.match(r"(unsolved|undetermined|unknown)\b", lines[0], re.I):
        return True
    return all(re.match(r"wrongly convicted:", l, re.I) or re.search(r"\bsuspects?\)", l, re.I)
               for l in lines)


def substances(v):
    """'Is meth involved? (Or other substances?)' is free text: 'Meth', 'Y',
    'N (but Y on crack)', 'alcohol, drugs'... -> (meth: bool|None, note)."""
    v = clean(v)
    if not v or v.lower() in NA:
        return None, ""
    meth = bool(re.search(r"\bmeth", v, re.I)) or bool(re.match(r"y\b", v, re.I))
    note = re.sub(r"^(y|n|yes|no)\b[\s.,:]*", "", v, flags=re.I).strip(" ()\n")
    note = re.sub(r",?\s*\n\s*", ", ", note).strip(", ")
    if note.lower() in ("meth", "y", "yes"):
        note = ""
    return meth, note


def read_csv(name):
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        return [], []
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        return [], []
    header = [re.sub(r"\s+", " ", h).strip().lower() for h in rows[0]]
    return header, rows[1:]


def read_fan_sheet():
    header, rows = read_csv("fan_sheet.csv")
    idx = {}
    for field, prefix in FAN_COLS:
        for i, h in enumerate(header):
            if h.startswith(prefix) and i not in idx.values():
                idx[field] = i
                break
    out = {}
    prev = {}
    for r in rows:
        # '"' in a cell means "same as the row above" (two-part episodes)
        r = [prev.get(i, "") if c.strip() in ('"', '\u201c', '\u201d', '""') else c
             for i, c in enumerate(r)]
        prev = dict(enumerate(r))
        get = lambda f: clean(r[idx[f]]) if f in idx and idx[f] < len(r) else ""
        num, title = first_int(get("num")), get("title")
        if not num or not title:
            continue  # placeholder rows with only a number
        if title.upper().startswith("DUPLICATE"):
            continue  # #333 was pulled by the show
        victims = get("victims")
        vcount = None
        m = re.match(r"(\d+)\b[ \t]*(.*)", victims, re.S)
        if m:  # "4\nCarl Craft (47, ex-FIL)..." or just "1" or "1 (+?)"
            vcount = int(m.group(1))
            victims = m.group(2).strip()
        spoiler_all = get("spoiler")
        spoiler, _, quirks = spoiler_all.partition("\n---")
        spoiler, quirks = spoiler.strip(), quirks.lstrip("-").strip()
        meth, subst = substances(get("meth"))
        motto = get("motto")
        info = get("info")
        out[num] = {
            "title": title,
            "town": one_line(get("town")),
            "region": get("region"),
            "release": parse_date(get("release")),
            "express": yes(get("express")),
            "live": yes(get("live")),
            "length": get("length"),
            "summary": get("summary"),
            "along": get("along"),
            "triggers": get("triggers"),
            "crime_date": get("crime_date"),
            "victims": "" if victims.lower() in ("n/a", "na") else victims,
            "victim_count": vcount,
            "perps": get("perps"),
            "survivors": "" if get("survivors").lower() in ("n/a", "na") else get("survivors"),
            "outcome": "" if get("outcome").lower() in ("n/a", "na") else get("outcome"),
            "spoiler": spoiler,
            "quirks": quirks,
            "motto": "" if motto.lower() in NA else motto,
            "panhandle": "" if get("panhandle").lower() in NA else get("panhandle"),
            "rants": get("rants"),
            "jr": yes(get("jr")) if get("jr") else None,
            "meth": meth,
            "substances": subst,
            "hava": yes(get("hava")) if get("hava") else None,
            "source_link": info if re.match(r"https?://", info) else "",
        }
    return out


MY_COLS = [
    ("episode", "episode"), ("town", "city"), ("region", "state"),
    ("release", "release date"), ("crime_date", "crime date"),
    ("victims", "victim(s)"), ("cause", "cause of death"),
    ("criminals", "criminal(s)"), ("charge", "charge"), ("sentence", "sentence"),
    ("conviction", "conviction"), ("last_meal", "last meal"), ("birds", "birds"),
    ("song", "song"), ("claim", "claim to fame"),
    ("meth", "meth"), ("jr", "jr"), ("hava", "hava"),
]
SHEET_CSV = os.path.join(ROOT, "data", "case_details.csv")
SITE = "https://dwhitney2181.github.io/stm-map/"


def read_my_log():
    header, rows = read_csv("my_log.csv")
    idx = {}
    for field, prefix in MY_COLS:
        for i, h in enumerate(header):
            if h.startswith(prefix) and i not in idx.values():
                idx[field] = i
                break
    out = {}
    for r in rows:
        get = lambda f: clean(r[idx[f]]) if f in idx and idx[f] < len(r) else ""
        ep = get("episode")
        num = first_int(ep)
        if not num:
            continue
        title = re.sub(r"^\s*#?\d+\s*[-–:]\s*", "", ep).strip()
        rec = {k: get(k) for k, _ in MY_COLS if k not in ("episode",)}
        rec["title"] = title
        rec["release"] = parse_date(rec["release"])
        for k in ("birds", "meth", "jr", "hava"):
            v = rec.pop(k)
            rec[k] = yes(v) if v else None
        out[num] = rec
    return out


def read_research():
    """data/research/batch-NN.csv: researched case details (see RESEARCH.md)."""
    import glob
    out = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "data", "research", "batch-*.csv"))):
        with open(path, newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                n = first_int(row.get("episode", ""))
                if n:
                    out[n] = {k: clean(v) for k, v in row.items() if k and k != "episode"}
    return out


def write_sheet_csv(episodes):
    """data/case_details.csv: everything on the map, one row per episode, for the
    live tab in Desmond's sheet (=IMPORTDATA). One line per cell, so it imports cleanly."""
    flat = lambda v: re.sub(r"\s*\n\s*", " · ", v or "").strip()
    yn = lambda v: "Yes" if v is True else ("No" if v is False else "")
    cols = ["Episode", "Title", "City", "State", "Released", "Crime date", "Victim(s)",
            "Cause of death", "Criminal(s)", "Charge", "Sentence", "Conviction", "Last meal",
            "Claim to fame (spoiler)", "Birds?", "Meth?", "Jr in the mix?", "Hava Nagila?",
            "Case link", "Map"]
    with open(SHEET_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for e in sorted(episodes, key=lambda e: e["n"]):
            c = e.get("case", {})
            w.writerow([e["n"], e.get("title", ""), e.get("town", ""),
                        e.get("st") or e.get("region", ""), e.get("date", "")] +
                       [flat(c.get(k)) for k in ("crime_date", "victims", "cause", "criminals",
                                                 "charge", "sentence", "conviction",
                                                 "last_meal", "claim")] +
                       [yn(e.get("birds")), yn(e.get("meth")), yn(e.get("jr")),
                        yn(e.get("hava")), c.get("link", ""), f"{SITE}#ep={e['n']}"])


def write_worklist(episodes, fan, research):
    """data/research/worklist.csv: what each batch still needs, with leads."""
    path = os.path.join(ROOT, "data", "research", "worklist.csv")
    cols = ["episode", "batch", "researched", "title", "town", "region", "released",
            "show_summary", "lead_link", "lead_crime_date", "lead_victims", "lead_criminals"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for e in episodes:
            n, fm = e["n"], fan.get(e["n"], {})
            w.writerow([n, f"{(n - 1) // 25 + 1:02d}", "yes" if n in research else "no",
                        e.get("title", ""), e.get("town", ""), e.get("region", ""),
                        e.get("date", ""), e.get("summary", ""), fm.get("source_link", ""),
                        fm.get("crime_date", ""), fm.get("victims", "") or (
                            f'{fm["victim_count"]} victim(s)' if fm.get("victim_count") else ""),
                        fm.get("perps", "")])


def population(census, crime_date):
    """Census population nearest the crime (within 6 years) and the latest one.
    {"then": [1980, 4210], "now": [2020, 15900]}; "then" only when it differs from "now"."""
    if not census:
        return None
    years = sorted((int(y), n) for y, n in census.items())
    out = {"now": list(years[-1])}
    m = re.search(r"\b(1[89]\d\d|20[0-3]\d)\b", crime_date or "")
    if m:
        cy = int(m.group(1))
        y, n = min(years, key=lambda p: (abs(p[0] - cy), p[0]))
        if abs(y - cy) <= 6 and y != years[-1][0]:
            out["then"] = [y, n]
    return out


def read_towns():
    try:
        with open(os.path.join(ROOT, "data", "towns.json"), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


# -------------------------------------------------------------- geocoding
class Geocoder:
    def __init__(self, enabled, limit):
        self.enabled, self.limit, self.calls, self.last = enabled, limit, 0, 0.0
        try:
            with open(CACHE, encoding="utf-8") as f:
                self.cache = json.load(f)
        except (OSError, ValueError):
            self.cache = {}
        # forget earlier answers that were a road, park, building or a whole county
        for k in list(self.cache):
            v = self.cache[k]
            town = k.split("|")[0]
            county = (v.get("osm", "").split(",")[0].lower().endswith(" county")
                      and "county" not in town)
            if k.startswith(("scene|", "home|")):
                continue
            if "lat" in v and (v.get("kind", "").startswith(BAD_KINDS) or county):
                del self.cache[k]

    def save(self):
        with open(CACHE, "w", encoding="utf-8") as f:
            json.dump(self.cache, f, indent=0, sort_keys=True, ensure_ascii=False)

    def _get(self, params):
        wait = 1.1 - (time.time() - self.last)
        if wait > 0:
            time.sleep(wait)
        url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": UA,
                                                   "Accept-Language": "en"})
        self.last = time.time()
        self.calls += 1
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)

    @staticmethod
    def _ok(f, town):
        kind = f'{f.get("category", "")}/{f.get("type", "")}'
        if kind.startswith(BAD_KINDS):
            return False
        name = (f.get("name") or "").lower()
        if name.endswith(" county") and "county" not in town.lower():
            return False
        return True

    def scene(self, query, near, home=False):
        """The scene's spot near the town (data/research/scenes.csv), or None. A public scene
        must be the named place (scenes.matches) and not a house; a home scene must be on the
        named street (scenes.home_match). Never a whole town or county."""
        named = scenes.core(query)

        def ok(kind, name, lat, lon, display="", q=""):
            cat, _, typ = kind.partition("/")
            if scenes.km(near["lat"], near["lon"], lat, lon) > scenes.MAX_KM:
                return False
            if home:
                return (not kind.startswith(scenes.AREA) and scenes.home_kind_ok(kind, q)
                        and scenes.home_match(named, display or name))
            return (scenes.public_result({"category": cat, "type": typ})
                    and scenes.matches(named, kind, name))

        for q in (scenes.home_candidates(query) if home else scenes.candidates(query)):
            ck = f"{'home' if home else 'scene'}|{q}".lower()
            hit = self.cache.get(ck)
            if hit and "lat" in hit:
                name = hit.get("name") or hit.get("osm", "").split(",")[0]
                if ok(hit.get("kind", "/"), name, hit["lat"], hit["lon"], hit.get("osm", ""), q):
                    return hit
                continue
            if hit and hit.get("miss"):
                try:
                    age = time.time() - datetime.fromisoformat(hit["tried"]).timestamp()
                except (KeyError, ValueError):
                    age = 1e12
                if age < 30 * 86400:
                    continue
            if not self.enabled or self.calls >= self.limit:
                return None
            d = 0.8  # about 80 km of latitude
            box = f'{near["lon"] - d * 1.4},{near["lat"] + d},{near["lon"] + d * 1.4},{near["lat"] - d}'
            found = None
            try:
                for f in self._get({"format": "jsonv2", "addressdetails": 1, "limit": 8, "q": q,
                                    "viewbox": box, "bounded": 1}):
                    kind = f'{f.get("category", "")}/{f.get("type", "")}'
                    name = f.get("name") or f.get("display_name", "").split(",")[0]
                    if ((home or scenes.public_result(f))
                            and ok(kind, name, float(f["lat"]), float(f["lon"]), f.get("display_name", ""), q)):
                        found = {"lat": round(float(f["lat"]), 5), "lon": round(float(f["lon"]), 5),
                                 "name": name[:80], "osm": f.get("display_name", "")[:160], "kind": kind}
                        break
            except Exception as e:
                print(f"  scene geocode error for {q}: {e}")
                return None
            now = datetime.now(timezone.utc).isoformat(timespec="seconds")
            if found:
                found["tried"] = now
                self.cache[ck] = found
                return found
            self.cache[ck] = {"miss": True, "tried": now}
            print(f"  no scene match: {q}")
        return None

    def lookup(self, town, region, abbr):
        town1 = re.split(r"\s*(?:/|&|\band\b|;)\s*", town)[0].strip()
        town1 = re.sub(r"\s*\(.*?\)\s*", " ", town1).strip()  # "Cove Fort (Fillmore)"
        ck = f"{town1}|{region}".lower()
        hit = self.cache.get(ck)
        if hit and "lat" in hit:
            return hit
        if hit and hit.get("miss"):
            try:
                age = time.time() - datetime.fromisoformat(hit["tried"]).timestamp()
            except (KeyError, ValueError):
                age = 1e12
            if age < 30 * 86400:
                return None
        if not self.enabled or self.calls >= self.limit:
            return None
        res = None
        try:
            base = {"format": "jsonv2", "addressdetails": 1, "limit": 5}
            if abbr:
                want = f"US-{abbr}"
                attempts = [
                    {"city": town1, "state": US[abbr], "country": "United States",
                     "featureType": "settlement"},
                    {"q": f"{town1}, {US[abbr]}, United States", "featureType": "settlement"},
                    {"q": f"{town1}, {US[abbr]}, United States"},
                ]
                for a in attempts:
                    for f in self._get({**base, **a}):
                        ad = f.get("address", {})
                        in_state = ad.get("ISO3166-2-lvl4") == want or ad.get("state") == US[abbr]
                        if in_state and self._ok(f, town1):
                            res = f
                            break
                    if res:
                        break
            else:
                for a in ({"q": f"{town1}, {region}", "featureType": "settlement"},
                          {"q": f"{town1}, {region}"}):
                    res = next((f for f in self._get({**base, **a}) if self._ok(f, town1)), None)
                    if res:
                        break
        except Exception as e:
            print(f"  geocode error for {town1}, {region}: {e}")
            return None
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        if res:
            hit = {"lat": round(float(res["lat"]), 5), "lon": round(float(res["lon"]), 5),
                   "osm": res.get("display_name", "")[:160],
                   "kind": f'{res.get("category", "")}/{res.get("type", "")}',
                   "tried": now}
        else:
            hit = {"miss": True, "tried": now}
            print(f"  no match: {town1}, {region}")
        self.cache[ck] = hit
        return hit if "lat" in hit else None


# ------------------------------------------------------------------ build
def prune(d):
    return {k: v for k, v in d.items() if v not in (None, "", [], {}, False)}


def main(argv):
    geo = Geocoder(enabled="--no-geocode" not in argv,
                   limit=int(os.environ.get("GEOCODE_LIMIT", "2000")))
    try:
        with open(OVERRIDES, encoding="utf-8") as f:
            overrides = json.load(f)
    except (OSError, ValueError):
        overrides = {}
    ov_ep = overrides.get("by_episode", {})
    ov_place = {k.lower(): v for k, v in overrides.get("by_place", {}).items()}

    feed, fan, mine = read_feed(), read_fan_sheet(), read_my_log()
    research, towns = read_research(), read_towns()
    cw_reviewed = content_warnings.read_reviewed()
    scene_rows = scenes.read()
    print(f"sources: feed {len(feed)} items, fan sheet {len(fan)} episodes, "
          f"my log {len(mine)} episodes")

    # Match feed items to episode numbers: explicit number, else title match
    # against the fan sheet / my log.
    by_title = {}
    for n, r in list(fan.items()) + list(mine.items()):
        by_title.setdefault(key(r["title"]), n)
    feed_by_num, feed_extra = {}, []
    for it in feed:
        n = it["num"] or by_title.get(key(it["name"]))
        if n and (n not in feed_by_num or
                  (it["type"] in ("", "full") and feed_by_num[n]["type"] not in ("", "full"))):
            feed_by_num[n] = it  # a full episode beats a trailer with the same number
        elif it["loc"]:
            feed_extra.append(it)

    # Feed episodes newer than every numbered one get the next numbers, in
    # release order, flagged as estimated so the page can say so.
    numbered_dates = [it["date"] for it in feed_by_num.values() if it["date"]]
    last_dated = max(numbered_dates) if numbered_dates else None
    top = max(list(fan) + list(mine) + list(feed_by_num) + [0])
    estimated = set()
    for it in sorted(feed_extra, key=lambda i: i["date"] or datetime.min.replace(tzinfo=timezone.utc)):
        if last_dated and it["date"] and it["date"] > last_dated and it["type"] in ("", "full"):
            top += 1
            feed_by_num[top] = it
            estimated.add(top)
    unplaced_feed = [it for it in feed_extra if it not in feed_by_num.values()]

    episodes, unmapped = [], []
    for n in sorted(set(fan) | set(mine) | set(feed_by_num)):
        f, m, fd = fan.get(n), mine.get(n), feed_by_num.get(n)
        src = [s for s, v in (("mine", m), ("fan", f), ("feed", fd)) if v]

        title = (fd and fd["name"]) or (f and f["title"]) or (m and m["title"])
        # Where it happened: my log, then the show's own title, then the fan sheet.
        # If one can't be placed (typo, wrong state), the next one is tried.
        cands = []
        for t, r in ((m and m.get("town"), m and m.get("region")),
                     (fd and fd["loc"] and fd["loc"][0], fd and fd["loc"] and fd["loc"][1]),
                     (f and f.get("town"), f and f.get("region"))):
            if t:
                disp, ab = region_info(r or "")
                c = (one_line(t), disp, ab)
                if c[0] and c not in cands:
                    cands.append(c)
        town, region_disp, abbr = cands[0] if cands else ("", "", None)

        date = (fd and fd["date"]) or (m and m.get("release")) or (f and f["release"])

        r = research.get(n, {})
        fm = f or {}
        mm = m or {}

        def pick(*vals):
            return next((v for v in vals if v), "")

        fan_victims = ""
        if fm.get("victims") or fm.get("victim_count"):
            count = fm.get("victim_count")
            fan_victims = fm.get("victims") or (f"{count} victim" + ("s" if count != 1 else ""))
        # Each field: my log, then research, then the fan sheet to fill gaps.
        case = prune({
            "crime_date": pick(mm.get("crime_date"), r.get("crime_date"), fm.get("crime_date")),
            "victims": pick(mm.get("victims"), r.get("victims"), fan_victims),
            "cause": pick(mm.get("cause"), r.get("cause_of_death")),
            "criminals": pick(mm.get("criminals"), r.get("criminals"), fm.get("perps")),
            "charge": pick(mm.get("charge"), r.get("charge")),
            "sentence": pick(mm.get("sentence"), r.get("sentence"),
                             "" if r else fm.get("outcome")),
            "conviction": pick(mm.get("conviction"), r.get("conviction")),
            "last_meal": pick(mm.get("last_meal"), r.get("last_meal")),
            "claim": pick(mm.get("claim"), r.get("claim_to_fame"), fm.get("spoiler")),
            "survivors": fm.get("survivors") if not r else "",
            "link": pick(r.get("case_link"), fm.get("source_link")),
        })
        ep = {
            "n": n,
            "est": n in estimated,
            "title": title,
            "town": clean(town),
            "region": region_disp,
            "st": abbr,
            "date": iso(date),
            "summary": (fd and fd["summary"]) or (f and split_along(f["summary"])["summary"]) or "",
            "along": (f and f["along"]) or (fd and fd["along"]),
            "express": bool((f and f["express"]) or (fd and fd["express"])),
            "length": (f and f["length"]) or (fd and fd["duration"]),
            "link": fd and fd["link"],
            "guid": fd and fd["guid"],  # matches tools/transcribe.py results to the episode
            "case": case,
            "song": mm.get("song"),
            "src": src + (["research"] if r else []),
        }
        cw, cw_ok = content_warnings.tags_for(n, case, cw_reviewed)
        if cw:
            ep["cw"] = cw
        if cw_ok:
            ep["cw_ok"] = True
        if m and m["birds"] is not None:
            ep["birds"] = m["birds"]
        if is_unsolved(case.get("criminals"), r.get("notes")):
            ep["unsolved"] = True
        for k in ("meth", "jr", "hava"):  # running bits: your log > fan sheet; shown only when true
            v = m[k] if m and m.get(k) is not None else (f and f.get(k))
            if v:
                ep[k] = True

        # location: per-episode override > per-place override > geocoder
        loc = None
        o = ov_ep.get(str(n))
        if o:
            ep["town"] = o.get("town", ep["town"])
            if "region" in o:
                ep["region"], ep["st"] = region_info(o["region"])
            if "lat" in o:
                loc = {"lat": o["lat"], "lon": o["lon"]}
        place_key = f'{ep["town"]}|{ep["region"]}'.lower()
        if not loc and place_key in ov_place:
            lat, lon = ov_place[place_key]
            loc = {"lat": lat, "lon": lon}
        if not loc and ep["town"]:
            for t, r, ab in ([(ep["town"], ep["region"], ep["st"])] if o else cands):
                loc = geo.lookup(t, r, ab)
                if loc:
                    ep["town"], ep["region"], ep["st"] = t, r, ab
                    break
        sc = scene_rows.get(n)
        if loc and sc and sc["kind"] in ("crime", "body", "home") and (sc["label"] or sc["kind"] == "home"):
            spot = None
            if sc["lat"] and sc["lon"]:
                try:
                    spot = {"lat": round(float(sc["lat"]), 5), "lon": round(float(sc["lon"]), 5)}
                except ValueError:
                    spot = None
                if spot and scenes.km(loc["lat"], loc["lon"], spot["lat"], spot["lon"]) > scenes.MAX_KM:
                    print(f"  #{n}: scene coordinates are over {scenes.MAX_KM} km from the town; using the town")
                    spot = None
            elif sc["query"]:
                spot = geo.scene(sc["query"], loc, home=sc["kind"] == "home")
            if spot:
                ep["scene"] = {"kind": sc["kind"], "label": sc["label"]}
                loc = spot
        if loc:
            ep["lat"], ep["lon"] = loc["lat"], loc["lon"]
        else:
            unmapped.append(n)
        t = towns.get(f'{ep["town"]}|{ep["region"]}')
        if t and t.get("extract"):
            ep["town_facts"] = prune({"text": t["extract"], "url": t.get("url", ""),
                                      "pop": population(t.get("census"), case.get("crime_date"))})
        keep = {"n": n}
        if "birds" in ep:
            keep["birds"] = ep["birds"]  # "No birds" is worth showing too
        episodes.append(prune(ep) | keep)

    geo.save()
    mapped = len(episodes) - len(unmapped)
    out = {
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "counts": {
            "episodes": len(episodes), "mapped": mapped, "unmapped": len(unmapped),
            "from_my_log": sum(1 for e in episodes if "mine" in e.get("src", [])),
            "researched": sum(1 for e in episodes if "research" in e.get("src", [])),
            "with_case_details": sum(1 for e in episodes
                                     if e.get("case", {}).get("victims") or e.get("case", {}).get("criminals")),
            "with_town_facts": sum(1 for e in episodes if e.get("town_facts")),
            "from_fan_sheet": sum(1 for e in episodes if "fan" in e.get("src", [])),
            "from_feed": sum(1 for e in episodes if "feed" in e.get("src", [])),
            "feed_items_not_placed": len(unplaced_feed),
        },
        "episodes": episodes,
    }
    try:  # keep the old timestamp when nothing changed, so there's nothing to commit
        with open(OUT, encoding="utf-8") as f:
            prev = json.load(f)
        if prev.get("episodes") == out["episodes"] and prev.get("counts") == out["counts"]:
            out["generated"] = prev.get("generated", out["generated"])
    except (OSError, ValueError):
        pass
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    write_worklist(episodes, fan, research)
    write_sheet_csv(episodes)
    print(json.dumps(out["counts"], indent=1))
    if unmapped:
        print("not on the map yet:", ", ".join(map(str, unmapped[:60])),
              "..." if len(unmapped) > 60 else "")
    print(f"geocoder calls this run: {geo.calls}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
