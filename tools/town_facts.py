#!/usr/bin/env python3
"""Fetch a short Wikipedia summary for every town on the map (free, no key).

Reads data/episodes.json, looks up each town not yet in data/towns.json, and
saves {"extract", "url", "title"} per "town|region". A page only counts if it's a
real article (not a disambiguation page) that mentions the state/province, so a
wrong "Springfield" never sneaks in. Misses are remembered and retried after 60 days.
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
    new = miss = 0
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
    with open(TOWNS, "w", encoding="utf-8") as f:
        json.dump(towns, f, ensure_ascii=False, indent=0, sort_keys=True)
    print(f"town facts: {new} new, {miss} not found, {len(towns)} total")


if __name__ == "__main__":
    main()
