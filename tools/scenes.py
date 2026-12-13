"""Crime-scene pins: data/research/scenes.csv says where an episode's pin goes.

Every kind of scene can get its own pin: a public place ("crime", "body") or the home
where it happened ("home", pinned on the house when a source gives the address). Used by
build.py and validate_research.py; RESEARCH.md ("Scenes") has the rules.
"""
import csv
import math
import re
import os

FILE = os.path.join(os.path.dirname(__file__), "..", "data", "research", "scenes.csv")
COLS = ["episode", "kind", "label", "query", "lat", "lon", "reviewed_by", "sources", "notes", "updated"]
KINDS = {
    "crime": "where the crime happened",      # a public place
    "body": "where the remains were found",   # a public place; the killing was elsewhere or unknown
    "home": "the home where it happened",     # pinned at the house (or its road) when sources say where
    "unknown": "not known",
}
MAX_KM = 80  # a scene farther than this from the town is treated as a wrong match

# OpenStreetMap results that are, or may be, someone's home. Not accepted for a public scene
# (a "crime" or "body" query that lands on a house is a wrong match); fine for a "home" scene.
RESIDENTIAL = ("building/house", "building/residential", "building/detached", "building/apartments",
               "building/semidetached_house", "building/terrace", "building/bungalow", "building/farm",
               "building/cabin", "building/dormitory", "building/static_caravan", "building/yes",
               "place/house", "place/isolated_dwelling", "landuse/residential", "highway/residential")
# Kinds of places that keep a street address but aren't homes.
PUBLIC_WITH_ADDRESS = ("amenity", "shop", "tourism", "office", "leisure", "historic", "craft",
                       "healthcare", "railway", "aeroway", "club", "emergency")


# Results that are a whole town or region, not a spot: a pin there would only look precise.
AREA = ("boundary/administrative", "boundary/census", "boundary/political", "place/county", "place/state",
        "place/region", "place/province", "place/city", "place/town", "place/municipality", "place/borough",
        "place/suburb", "place/quarter", "place/neighbourhood")
_LEAD = re.compile(r"^.*\b(?:off|near|by|outside|on|at|in|along|behind|beside)\s+(?:the\s+|a\s+)?(.+)$", re.I)
GENERIC = set("""road rd street st avenue ave drive dr lane ln highway hwy route loop connector way trail
county state river lake creek park forest church school motel hotel inn resort cemetery center centre
parking lot field area site the near rural wooded woods old former north south east west recovery
grounds waters bank campsite access ditch bridge marsh beach island""".split())
# What kind of OpenStreetMap result each kind of place must come back as.
NEEDS = [
    (re.compile(r"\b(road|rd|street|highway|hwy|route|lane|drive|avenue|loop|connector)\b", re.I), ("highway/",)),
    (re.compile(r"\b(river|creek|lake|bay|pond|marsh|reservoir|waters)\b", re.I), ("natural/", "water/", "waterway/", "place/")),
    (re.compile(r"\b(church|chapel|tabernacle)\b", re.I), ("amenity/", "building/church")),
    (re.compile(r"\b(motel|hotel|inn|resort|lodge)\b", re.I), ("tourism/", "amenity/", "leisure/")),
    (re.compile(r"\bcemetery\b", re.I), ("landuse/cemetery", "amenity/grave_yard")),
    (re.compile(r"\b(forest|park|recreation area)\b", re.I), ("landuse/", "leisure/", "boundary/protected_area", "boundary/national_park", "natural/")),
]


def core(query):
    """The named place in a query: 'Wooded area off Stagecoach Road, X' -> 'Stagecoach Road'."""
    first = query.split(",")[0].strip()
    m = _LEAD.match(first)
    return m.group(1).strip() if m else first


def candidates(query):
    """Searches to try, most specific first: as written; from the named place on; then the
    named place with just the state (the search stays within ~80 km of the town either way).
    Never a search for the town name alone."""
    parts = [p.strip() for p in query.split(",") if p.strip()]
    if not parts:
        return []
    first, rest = parts[0], parts[1:]
    named = core(query)
    town_names = {p.lower() for p in rest}
    out = [query]
    if named.lower() != first.lower() and named.lower() not in town_names:
        out.append(", ".join([named] + rest))
    if len(rest) >= 2 and named.lower() not in town_names:
        out.append(f"{named}, {rest[-1]}")
    seen, uniq = set(), []
    for q in out:
        if q.lower() not in seen:
            seen.add(q.lower())
            uniq.append(q)
    return uniq


def matches(named, kind, name):
    """Does a result plausibly *be* the named place? It must share a distinctive word with
    it, and be the right kind of thing (a road for a road, water for a river...)."""
    words = {w for w in re.findall(r"[a-z0-9]+", named.lower()) if len(w) >= 4 and w not in GENERIC}
    got = set(re.findall(r"[a-z0-9]+", (name or "").lower()))
    if words and not words & got:
        return False
    head = (re.findall(r"[A-Za-z]+", named) or [""])[-1]  # "River Road" is a road; "Coosa River" a river
    for rx, allowed in NEEDS:
        if rx.search(head) or (rx.pattern.endswith("area)\\b") and rx.search(named)):
            return kind.startswith(allowed)
    return True


def read(path=FILE):
    """{episode: row} for every reviewed scene."""
    out = {}
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                n = (row.get("episode") or "").strip()
                if n.isdigit():
                    out[int(n)] = {k: (row.get(k) or "").strip() for k in COLS}
    except OSError:
        pass
    return out


def km(lat1, lon1, lat2, lon2):
    p = math.pi / 180
    a = (math.sin((lat2 - lat1) * p / 2) ** 2 +
         math.cos(lat1 * p) * math.cos(lat2 * p) * math.sin((lon2 - lon1) * p / 2) ** 2)
    return 12742 * math.asin(math.sqrt(a))


def public_result(res):
    """True if an OpenStreetMap search result is safe to pin (not a home)."""
    kind = f'{res.get("category", "")}/{res.get("type", "")}'
    if kind in RESIDENTIAL or kind.startswith(AREA):
        return False
    if (res.get("address") or {}).get("house_number") and res.get("category") not in PUBLIC_WITH_ADDRESS:
        return False
    return True


# A home's query names a street: a house number, or a road word.
STREETISH = re.compile(r"^\s*\d+\s+\w|\b(road|rd|street|avenue|ave|drive|lane|ln|highway|hwy|route|way|court|"
                       r"circle|boulevard|blvd|place|trail|pike|terrace|parkway|loop|run|hollow)\b", re.I)


ORDINALS = {"first": "1st", "second": "2nd", "third": "3rd", "fourth": "4th", "fifth": "5th", "sixth": "6th",
            "seventh": "7th", "eighth": "8th", "ninth": "9th", "tenth": "10th", "northwest": "nw",
            "northeast": "ne", "southwest": "sw", "southeast": "se", "saint": "st"}


def _toks(text):
    out = []
    for w in re.findall(r"[a-z0-9]+", (text or "").lower().replace("'", "").replace("\u2019", "")):
        w = ORDINALS.get(w, w)
        out.append(w[:-1] if len(w) > 4 and w.endswith("s") else w)  # "Leonards" = "Leonard's"
    return out


def home_match(named, display):
    """Does an OpenStreetMap result plausibly sit at the home's address? It mustn't be a whole
    town or county (checked by the caller), and its address must share a distinctive word (the
    street name, or a road number). An all-generic name ("Loop Road") must match exactly."""
    words = {w for w in _toks(named) if (len(w) >= 4 and w not in GENERIC) or any(c.isdigit() for c in w)}
    got = set(_toks(display))
    if not words:
        first = (display or "").split(",")
        first = first[1] if first[0].strip().isdigit() and len(first) > 1 else first[0]
        return _toks(first) == [w for w in _toks(named) if not w.isdigit()]
    return bool(words & got)


# Results that only share the street's name ("First Avenue Field") or are a long feature, not a home.
NOT_HOME = ("leisure/", "waterway/", "natural/", "landuse/")


def home_kind_ok(kind, query):
    """A home pin must land on the house, its building or its road, never on a park, field,
    river or neighborhood that only shares the name. Without a house number in the search,
    a single house result is some other house on that road, so it doesn't count either."""
    if kind.startswith(NOT_HOME):
        return False
    numbered = re.match(r"^\s*\d+[a-z]?\s+\S", query or "", re.I)
    return bool(numbered) or not kind.startswith("place/house")


def home_candidates(query):
    """Searches for a home: as written, then without the house number (the street still places it)."""
    out = candidates(query)
    bare = re.sub(r"^\s*\d+[a-z]?\s+(?=\D)", "", query, flags=re.I)
    if bare != query:
        out += [q for q in candidates(bare) if q not in out]
    return out
