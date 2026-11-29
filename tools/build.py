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
                "virgin islands": "VI"})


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


def region_info(region):
    """'AR ', 'Arkansas' or 'Ontario, Canada' -> (display, state_abbr or None)."""
    r = clean(region).rstrip(".")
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


# ------------------------------------------------------------ the sources
def read_feed():
    path = os.path.join(RAW, "feed.xml")
    if not os.path.exists(path):
        return []
    root = ET.parse(path).getroot()
    items = []
    for it in root.iter("item"):
        title = clean(it.findtext("title"))
        loc = None
        parts = re.split(r"\s+[-–—]\s+", title)
        if len(parts) >= 2 and "," in parts[-1]:
            town, _, region = parts[-1].rpartition(",")
            loc = (clean(town), clean(region))
            name_parts = parts[:-1]
        else:
            name_parts = parts
        num = first_int(it.findtext("itunes:episode", namespaces=NS) or "")
        if name_parts and re.fullmatch(r"#?\d+", name_parts[0].strip()):
            num = num or int(name_parts[0].strip().lstrip("#"))
            name_parts = name_parts[1:]
        name = " - ".join(name_parts).strip()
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
            "summary": feed_summary(it.findtext("description") or ""),
            "type": clean(it.findtext("itunes:episodeType", namespaces=NS)),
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
]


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
    for r in rows:
        get = lambda f: clean(r[idx[f]]) if f in idx and idx[f] < len(r) else ""
        num, title = first_int(get("num")), get("title")
        if not num or not title:
            continue  # placeholder rows with only a number
        victims = get("victims")
        vcount = None
        first_line = victims.split("\n", 1)[0].strip()
        if re.fullmatch(r"\d+", first_line):
            vcount = int(first_line)
            victims = victims.split("\n", 1)[1].strip() if "\n" in victims else ""
        spoiler = re.split(r"\n-{3,}", get("spoiler"), 1)[0].strip()
        info = get("info")
        out[num] = {
            "title": title,
            "town": get("town"),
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
            "jr": yes(get("jr")) if get("jr") else None,
            "meth": yes(get("meth")) if get("meth") else None,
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
]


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
        b = rec.pop("birds")
        rec["birds"] = yes(b) if b else None
        out[num] = rec
    return out


# -------------------------------------------------------------- geocoding
class Geocoder:
    def __init__(self, enabled, limit):
        self.enabled, self.limit, self.calls, self.last = enabled, limit, 0, 0.0
        try:
            with open(CACHE, encoding="utf-8") as f:
                self.cache = json.load(f)
        except (OSError, ValueError):
            self.cache = {}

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

    def lookup(self, town, region, abbr):
        town1 = re.split(r"\s*(?:/|&|\band\b|;)\s*", town)[0].strip()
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
            if abbr:
                want = f"US-{abbr}"
                attempts = [
                    {"city": town1, "state": US[abbr], "country": "United States"},
                    {"q": f"{town1}, {US[abbr]}, United States"},
                    {"q": f"{town1}, {US[abbr]}"},
                ]
                for a in attempts:
                    found = self._get({**a, "format": "jsonv2", "addressdetails": 1,
                                       "limit": 5})
                    for f in found:
                        ad = f.get("address", {})
                        if ad.get("ISO3166-2-lvl4") == want or ad.get("state") == US[abbr]:
                            res = f
                            break
                    if res:
                        break
            else:
                found = self._get({"q": f"{town1}, {region}", "format": "jsonv2",
                                   "addressdetails": 1, "limit": 1})
                res = found[0] if found else None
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
        if n and n not in feed_by_num:
            feed_by_num[n] = it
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
        if m and m.get("town"):
            town, region = m["town"], m["region"]
        elif f and f.get("town"):
            town, region = f["town"], f["region"]
        elif fd and fd["loc"]:
            town, region = fd["loc"]
        else:
            town, region = "", ""
        region_disp, abbr = region_info(region)
        if not abbr and fd and fd["loc"] and key(fd["loc"][0]) == key(town):
            # e.g. my log says "AR"; feed spells it out - either way we want the state
            region_disp, abbr = region_info(fd["loc"][1])

        date = (fd and fd["date"]) or (m and m.get("release")) or (f and f["release"])

        ep = {
            "n": n,
            "est": n in estimated,
            "title": title,
            "town": clean(town),
            "region": region_disp,
            "st": abbr,
            "date": iso(date),
            "summary": (fd and fd["summary"]) or (f and f["summary"]) or "",
            "along": f and f["along"],
            "express": f and f["express"],
            "live": f and f["live"],
            "length": (f and f["length"]) or (fd and fd["duration"]),
            "link": fd and fd["link"],
            "src": src,
        }
        if f:
            ep["fan"] = prune({
                "crime_date": f["crime_date"], "victims": f["victims"],
                "victim_count": f["victim_count"], "perps": f["perps"],
                "survivors": f["survivors"], "outcome": f["outcome"],
                "spoiler": f["spoiler"], "triggers": f["triggers"],
                "jr": f["jr"], "meth": f["meth"], "hava": f["hava"],
                "source_link": f["source_link"],
            })
        if m:
            ep["mine"] = prune({k: m[k] for k in (
                "crime_date", "victims", "cause", "criminals", "charge", "sentence",
                "conviction", "last_meal", "song", "claim")})
            if m["birds"] is not None:
                ep["birds"] = m["birds"]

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
            loc = geo.lookup(ep["town"], ep["region"], ep["st"])
        if loc:
            ep["lat"], ep["lon"] = loc["lat"], loc["lon"]
        else:
            unmapped.append(n)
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
    print(json.dumps(out["counts"], indent=1))
    if unmapped:
        print("not on the map yet:", ", ".join(map(str, unmapped[:60])),
              "..." if len(unmapped) > 60 else "")
    print(f"geocoder calls this run: {geo.calls}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
