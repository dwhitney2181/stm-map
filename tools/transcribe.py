#!/usr/bin/env python3
"""Transcribe episodes with Whisper and keep only mentions of the show's running bits.

Runs in GitHub Actions (.github/workflows/transcribe.yml), never locally: it downloads
each episode's audio from the feed, transcribes it on the runner's CPU with
faster-whisper, and records lines that mention a bird, meth, a Jr. or Hava Nagila.
Full transcripts are thrown away: the repo is public, and publishing them would
republish the show. Only a few words of context per hit are kept.

  transcribe.py --shard 3 --shards 20 --minutes 300 --out hits/   (one runner's share)
  transcribe.py --merge hits/                                      (fold results into data/mentions/)

data/mentions/transcribed.csv lists finished episodes, so each run picks up where
the last left off; new episodes get done the night after they appear in the feed.
"""
import argparse
import csv
import glob
import json
import os
import re
import sys
import tempfile
import time
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FEED = os.path.join(ROOT, "data", "raw", "feed.xml")
EPISODES = os.path.join(ROOT, "data", "episodes.json")
OUTDIR = os.path.join(ROOT, "data", "mentions")
DONE = os.path.join(OUTDIR, "transcribed.csv")
HITS = os.path.join(OUTDIR, "mentions.csv")
MODEL = "base.en"
UA = "stm-map/1.0 (+https://github.com/dwhitney2181/stm-map)"
NS = {"itunes": "http://www.itunes.com/dtds/podcast-1.0.dtd"}

BIRDS = (r"birds?|birdie|birdy|robins?|crows?|ravens?|pigeons?|seagulls?|gulls?|eagles?|hawks?|owls?|"
         r"parrots?|parakeets?|budgies?|cockatiels?|cockatoos?|macaws?|turkeys?|chickens?|roosters?|"
         r"hens|ducks?|ducklings?|geese|goose|vultures?|buzzards?|ostrich(es)?|emus?|peacocks?|peahens?|"
         r"pelicans?|flamingos?|cardinals?|blue ?jays?|sparrows?|finch(es)?|hummingbirds?|woodpeckers?|"
         r"swans?|storks?|herons?|egrets?|cranes?|canar(y|ies)|magpies?|condors?|falcons?|quail|pheasants?|"
         r"doves?|starlings?|grackles?|toucans?|penguins?|puffins?|loons?|orioles?|wrens?|"
         r"bluebirds?|blackbirds?|roadrunners?|cockatoo|kiwis?|pterodactyls?")
BITS = {
    "birds": re.compile(r"\b(" + BIRDS + r")\b", re.I),
    "meth": re.compile(r"\b(meth|methamphetamine|crystal meth|tweakers?|tweaking)\b", re.I),
    "jr": re.compile(r"\b(junior|jr)\b", re.I),
    "hava": re.compile(r"\b(hava nagila|havana gila|nagila|hava)\b", re.I),
}
# Bird words that are usually something else; still recorded, but flagged.
WEAK = re.compile(r"^(turkey|turkeys|chicken|chickens|crane|cranes|robin|robins|kiwi|kiwis|"
                  r"cardinal|cardinals|eagle|eagles|hawk|hawks|falcon|falcons|raven|ravens|"
                  r"duck|ducks|goose|swan|swans|hen|hens|crow|crows|loon|loons|oriole|orioles)$", re.I)
HIT_COLS = ["episode", "guid", "bit", "time", "word", "weak", "context"]
DONE_COLS = ["episode", "guid", "model", "audio_minutes", "hits", "transcribed", "audio"]


def hms(sec):
    sec = int(sec)
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


def context(text, start, end, words=6):
    """A few words either side of the match, nothing more."""
    before = re.search(r"(?:\S+\s+){0,%d}$" % words, text[:start]).group(0)
    after = re.match(r"(?:\s*\S+){0,%d}" % words, text[end:]).group(0)
    return (before + text[start:end] + after).strip()


def find_hits(text, at):
    out = []
    for bit, rx in BITS.items():
        for m in rx.finditer(text):
            word = m.group(0)
            out.append({"bit": bit, "time": hms(at), "word": word.lower(),
                        "weak": "yes" if bit == "birds" and WEAK.match(word) else "",
                        "context": context(text, m.start(), m.end())})
    return out


def feed_items():
    root = ET.parse(FEED).getroot()
    out = []
    for it in root.iter("item"):
        enc = it.find("enclosure")
        title = (it.findtext("title") or "").strip()
        num = (it.findtext("itunes:episode", namespaces=NS) or "").strip()
        m = re.match(r"#?(\d+)\s+[-–—]", title)
        out.append({"guid": (it.findtext("guid") or "").strip(), "title": title,
                    "url": enc.get("url") if enc is not None else "",
                    "num": int(num) if num.isdigit() else (int(m.group(1)) if m else None),
                    "type": (it.findtext("itunes:episodeType", namespaces=NS) or "").strip()})
    return out


def episode_numbers():
    """guid -> map episode number, from the last build (falls back to the feed's number)."""
    try:
        with open(EPISODES, encoding="utf-8") as f:
            return {e["guid"]: e["n"] for e in json.load(f)["episodes"] if e.get("guid")}
    except (OSError, ValueError, KeyError):
        return {}


def read_csv(path):
    try:
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except OSError:
        return []


def write_csv(path, cols, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def download(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)


def run_shard(shard, shards, minutes, outdir, limit):
    from faster_whisper import WhisperModel  # installed only on the runner

    nums = episode_numbers()
    done = {r["guid"] for r in read_csv(DONE)}
    todo = [it for it in feed_items()
            if it["url"] and it["guid"] not in done and it["type"] in ("", "full")]
    todo.sort(key=lambda it: nums.get(it["guid"]) or it["num"] or 0)
    mine = todo[shard::shards][:limit or None]
    print(f"shard {shard}/{shards}: {len(todo)} episodes left overall, {len(mine)} here")
    model = WhisperModel(MODEL, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    deadline = time.time() + minutes * 60
    hits, finished = [], []
    for it in mine:
        if time.time() > deadline:
            print("time budget used; the next run picks up the rest")
            break
        ep = nums.get(it["guid"]) or it["num"] or ""
        t0 = time.time()
        with tempfile.TemporaryDirectory() as tmp:
            audio = os.path.join(tmp, "ep.mp3")
            try:
                download(it["url"], audio)
                segments, info = model.transcribe(audio, language="en", beam_size=1, vad_filter=True,
                                                  condition_on_previous_text=False)
                found = []
                for seg in segments:
                    for h in find_hits(seg.text.strip(), seg.start):
                        found.append({"episode": ep, "guid": it["guid"], **h})
            except Exception as e:  # a bad file shouldn't sink the shard
                print(f"#{ep} failed: {e}")
                continue
        hits += found
        finished.append({"episode": ep, "guid": it["guid"], "model": MODEL,
                         "audio_minutes": round(info.duration / 60), "hits": len(found),
                         "transcribed": datetime.now(timezone.utc).date().isoformat()})
        print(f"#{ep}: {round(info.duration / 60)} min of audio in {round((time.time() - t0) / 60, 1)} min, "
              f"{len(found)} hits")
    os.makedirs(outdir, exist_ok=True)
    write_csv(os.path.join(outdir, f"hits-{shard}.csv"), HIT_COLS, hits)
    write_csv(os.path.join(outdir, f"done-{shard}.csv"), DONE_COLS, finished)


def merge(indir):
    nums = episode_numbers()
    done = {r["guid"]: r for r in read_csv(DONE)}
    hits = read_csv(HITS)
    new_guids = set()
    for path in sorted(glob.glob(os.path.join(indir, "**", "done-*.csv"), recursive=True)):
        for r in read_csv(path):
            done[r["guid"]] = r
            new_guids.add(r["guid"])
    hits = [h for h in hits if h["guid"] not in new_guids]  # a re-run replaces old hits
    for path in sorted(glob.glob(os.path.join(indir, "**", "hits-*.csv"), recursive=True)):
        hits += read_csv(path)
    audio = {it["guid"]: it["url"] for it in feed_items()}
    for row in list(done.values()) + hits:  # renumber from the latest build
        row["episode"] = nums.get(row["guid"], row["episode"])
    for row in done.values():  # for the review page's player (mentions.html)
        row["audio"] = audio.get(row["guid"], row.get("audio", ""))
    key = lambda r: (int(r["episode"]) if str(r["episode"]).isdigit() else 10 ** 6, r.get("time", ""))
    write_csv(DONE, DONE_COLS, sorted(done.values(), key=key))
    write_csv(HITS, HIT_COLS, sorted(hits, key=key))
    print(f"merged {len(new_guids)} episodes; {len(done)} transcribed so far, {len(hits)} mentions")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int)
    ap.add_argument("--shards", type=int, default=20)
    ap.add_argument("--minutes", type=int, default=300)
    ap.add_argument("--limit", type=int, default=0, help="episodes per shard (0 = no limit)")
    ap.add_argument("--out", default="hits")
    ap.add_argument("--merge")
    a = ap.parse_args()
    if a.merge:
        merge(a.merge)
    else:
        run_shard(a.shard, a.shards, a.minutes, a.out, a.limit)
    return 0


if __name__ == "__main__":
    sys.exit(main())
