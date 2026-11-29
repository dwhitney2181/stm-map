#!/usr/bin/env python3
"""Download the three sources the map is built from into data/raw/.

  feed.xml      - the show's podcast feed (every episode's title, date, summary)
  fan_sheet.csv - the fan-made STM spreadsheet (victims, perpetrators, sentences...)
  my_log.csv    - Desmond's own episode log (Google Sheet "Small Town Murder", tab STM)

A source that can't be downloaded keeps its previous copy, so one bad
download never wipes data off the map.
"""
import os
import sys
import urllib.request

RAW = os.path.join(os.path.dirname(__file__), "..", "data", "raw")

FEED_URL = "https://rss.libsyn.com/shows/580095/destinations/5028715.xml"
FAN_SHEET_ID = "1DQdMrm0Wgy9sMMbGjcbYOv3decc6yBPtDBXb2XSA3lg"
MY_SHEET_ID = "1odjy0EXgf-l22FD1EYjxjUqYpJB2fDM0oZStRiCYjfo"

SOURCES = [
    ("feed.xml", FEED_URL, b"<rss"),
    ("fan_sheet.csv",
     f"https://docs.google.com/spreadsheets/d/{FAN_SHEET_ID}/export?format=csv&gid=0",
     b"Episode Title"),
    ("my_log.csv",
     os.environ.get("MY_SHEET_CSV_URL")
     or f"https://docs.google.com/spreadsheets/d/{MY_SHEET_ID}/export?format=csv&gid=0",
     b"Episode"),
]

UA = "stm-map/1.0 (+https://github.com/dwhitney2181/stm-map)"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    os.makedirs(RAW, exist_ok=True)
    ok = True
    for name, url, must_contain in SOURCES:
        path = os.path.join(RAW, name)
        try:
            body = fetch(url)
            # A private sheet answers with a Google sign-in page, not CSV.
            if must_contain not in body[:5000] and must_contain not in body:
                raise ValueError("response doesn't look like the expected file "
                                 "(is the sheet shared 'Anyone with the link'?)")
            with open(path, "wb") as f:
                f.write(body)
            print(f"[ok]   {name}: {len(body):,} bytes")
        except Exception as e:  # keep the previous copy
            ok = False
            kept = "keeping previous copy" if os.path.exists(path) else "no copy yet"
            print(f"[warn] {name}: {e} ({kept})")
    return 0 if ok else 0  # never fail the run; build uses whatever is on disk


if __name__ == "__main__":
    sys.exit(main())
