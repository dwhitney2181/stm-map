"""Crime-scene pins: data/research/scenes.csv says where an episode's pin goes.

Only public places get their own pin. A private home is recorded as kind "home"
with no address or coordinates, and its pin stays at the town center. Used by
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
    "home": "a private home",                 # never pinned; the pin stays at the town center
    "unknown": "not known",
}
MAX_KM = 80  # a scene farther than this from the town is treated as a wrong match

# OpenStreetMap results that are, or may be, someone's home. Never pinned.
RESIDENTIAL = ("building/house", "building/residential", "building/detached", "building/apartments",
               "building/semidetached_house", "building/terrace", "building/bungalow", "building/farm",
               "building/cabin", "building/dormitory", "building/static_caravan", "building/yes",
               "place/house", "place/isolated_dwelling", "landuse/residential", "highway/residential")
# Kinds of places that keep a street address but aren't homes.
PUBLIC_WITH_ADDRESS = ("amenity", "shop", "tourism", "office", "leisure", "historic", "craft",
                       "healthcare", "railway", "aeroway", "club", "emergency")


# Results that are a whole area, not a spot: a pin there would only look precise.
AREA = ("boundary/", "place/county", "place/state", "place/region", "place/province", "place/city",
        "place/town", "place/municipality", "place/borough", "place/suburb", "place/quarter",
        "place/neighbourhood", "landuse/")
_LEAD = re.compile(r"^.*\b(?:off|near|by|outside|on|at|in|along|behind|beside)\s+(?:the\s+|a\s+)?(.+)$", re.I)


def candidates(query):
    """The query as written, then (if its first part starts with a description such as
    "Wooded area off Stagecoach Road") the same query from the named place on."""
    out = [query]
    first, _, rest = query.partition(",")
    m = _LEAD.match(first.strip())
    if m and m.group(1).strip().lower() != first.strip().lower():
        out.append(m.group(1).strip() + ("," + rest if rest else ""))
    return out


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
