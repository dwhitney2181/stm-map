#!/usr/bin/env python3
"""Fetch a short Wikipedia summary for every town on the map (free, no key).

Reads data/episodes.json, looks up each town not yet in data/towns.json, and
saves {"extract", "url", "title"} per "town|region". A page only counts if it's a
real article (not a disambiguation page) that mentions the state/province, so a
wrong "Springfield" never sneaks in. Misses are remembered and retried after 60 days.

It also reads each article's census table ({{US Census population}} or
{{Historical populations}}) into "census": {"1980": 4210, ...}, rechecked yearly,
so the map can show the population around the time of the crime.
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EPISODES = os.path.join(ROOT, "data", "episodes.json")
TOWNS = os.path.join(ROOT, "data", "towns.json")
UA = "stm-map/1.0 (+https://github.com/dwhitney2181/stm-map)"
API = "https://en.wikipedia.org/api/rest_v1/page/summary/"


def get(title):
    url = API + urllib.parse.quote(title.replace(" ", "_"), safe="")
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except Exception:
        return None


RAW = "https://en.wikipedia.org/w/index.php?action=raw&title="
CENSUS_TEMPLATES = ("us census population", "uscensuspop", "historical populations", "historical population")


def wikitext(title):
    req = urllib.request.Request(RAW + urllib.parse.quote(title.replace(" ", "_"), safe=""),
                                 headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read().decode("utf-8", "replace")
    except Exception:
        return None


def template_body(text, start):
    """Text of the {{...}} that opens at text[start], nested templates included."""
    depth, i = 0, start
    while i < len(text) - 1:
        pair = text[i:i + 2]
        if pair == "{{":
            depth += 1; i += 2; continue
        if pair == "}}":
            depth -= 1; i += 2
            if depth == 0:
                return text[start:i]
            continue
        i += 1
    return text[start:]


def strip_noise(s):
    s = re.sub(r"<ref[^>/]*/>", "", s)
    s = re.sub(r"<ref.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    return s


def num(s):
    s = s.strip().replace(",", "")
    return int(s) if re.fullmatch(r"\d+", s) else None


def parse_census(text):
    """{"1980": 4210, ...} from the article's census table, or {}."""
    low = text.lower()
    for name in CENSUS_TEMPLATES:
        m = re.search(r"\{\{\s*" + re.escape(name).replace(r"\ ", r"[ _]") + r"\s*[|}]", low)
        if not m:
            continue
        body = strip_noise(template_body(text, m.start()))
        body = re.sub(r"\{\{(?!\s*" + re.escape(name)[:4] + r").*?\}\}", "", body, flags=re.S | re.I)
        parts = [p.strip() for p in body.strip("{}").split("|")[1:]]
        out = {}
        if name.startswith(("us", "uscensus")):
            for p in parts:  # |1980= 4,210
                k, _, v = p.partition("=")
                if re.fullmatch(r"1[789]\d0|20\d0", k.strip()) and num(v) is not None:
                    out[k.strip()] = num(v)
        else:
            pos = [p for p in parts if "=" not in p]  # |1981|4,210|1986|4,550
            for y, v in zip(pos[::2], pos[1::2]):
                y = re.sub(r"[^\d]", "", y)[:4]
                if re.fullmatch(r"1[789]\d\d|20\d\d", y) and num(v) is not None:
                    out[y] = num(v)
        if out:
            return out
    return {}


def first_sentences(text, n=3):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z])", text.strip())
    return " ".join(parts[:n])


def lookup(town, region):
    town = re.sub(r"\s*\(.*?\)\s*", " ", town).strip()
    main = region.split(",")[0].strip()
    country = region.split(",")[-1].strip()
    titles = [f"{town}, {main}", f"{town}, {region}", town]
    for t in dict.fromkeys(titles):
        page = get(t)
        time.sleep(0.2)
        if not page or page.get("type") != "standard":
            continue
        extract = page.get("extract", "")
        blob = f'{extract} {page.get("description", "")}'
        if main.lower() not in blob.lower() and country.lower() not in blob.lower():
            continue
        return {
            "title": page.get("title", t),
            "extract": first_sentences(extract),
            "url": page.get("content_urls", {}).get("desktop", {}).get("page", ""),
        }
    return None


def main():
    with open(EPISODES, encoding="utf-8") as f:
        eps = json.load(f)["episodes"]
    try:
        with open(TOWNS, encoding="utf-8") as f:
            towns = json.load(f)
    except (OSError, ValueError):
        towns = {}
    now = datetime.now(timezone.utc)
    places = {(e["town"], e["region"]) for e in eps if e.get("town") and e.get("region")}
    new = miss = cen = 0
    for town, region in sorted(places):
        k = f"{town}|{region}"
        hit = towns.get(k)
        if hit and "extract" in hit:
            continue
        if hit and hit.get("miss"):
            tried = datetime.fromisoformat(hit["tried"])
            if (now - tried).days < 60:
                continue
        res = lookup(town, region)
        if res:
            towns[k] = res
            new += 1
        else:
            towns[k] = {"miss": True, "tried": now.isoformat(timespec="seconds")}
            miss += 1
    for k, hit in sorted(towns.items()):  # census tables, rechecked yearly
        if not hit.get("title"):
            continue
        last = hit.get("census_checked")
        if last and (now - datetime.fromisoformat(last)).days < 365:
            continue
        text = wikitext(hit["title"])
        time.sleep(0.2)
        if text is None:
            continue
        c = parse_census(text)
        if c:
            hit["census"] = c
            cen += 1
        else:
            hit.pop("census", None)
        hit["census_checked"] = now.isoformat(timespec="seconds")
    with open(TOWNS, "w", encoding="utf-8") as f:
        json.dump(towns, f, ensure_ascii=False, indent=0, sort_keys=True)
    print(f"town facts: {new} new, {miss} not found, {cen} census tables read, {len(towns)} total")


if __name__ == "__main__":
    main()
