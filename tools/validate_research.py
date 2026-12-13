#!/usr/bin/env python3
"""Check data/research/ against the rules in RESEARCH.md.

Runs on every pull request (see .github/workflows/validate-research.yml) and can
be run locally: python3 tools/validate_research.py
Errors fail the check; warnings are printed for the reviewer.
"""
import csv
import glob
import json
import os
import re
import sys

import content_warnings as cwmod  # tools/content_warnings.py
import scenes as scmod  # tools/scenes.py

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RES = os.path.join(ROOT, "data", "research")
COLS = ["episode", "crime_date", "victims", "cause_of_death", "criminals", "charge",
        "sentence", "conviction", "last_meal", "claim_to_fame", "case_link", "sources",
        "notes", "researched_by", "checked_by", "updated"]
WHO = {"claude", "chatgpt", "desmond"}
STATUSES = {"open", "in-progress", "in-review", "merged", "verified"}
URL = re.compile(r"^https?://\S+$")
DATA_COLS = COLS[1:10]  # crime_date .. claim_to_fame: shown on the map
# A claim to fame is the case's hook, not its appeal history (RESEARCH.md).
COURTSPEAK = re.compile(r"\b(supreme court|court of (criminal )?appeals|appellate|affirmed|"
                        r"upheld|reversed|appeals?\b|opinion|judgment)", re.I)
CAVEAT = re.compile(r"\(secondary reporting\)|\bnot (independently )?(verified|confirmed)\b|"
                    r"\bunverified\b|\breportedly\b", re.I)


def main():
    errors, warnings = [], []
    err = errors.append
    warn = warnings.append

    try:
        with open(os.path.join(ROOT, "data", "episodes.json"), encoding="utf-8") as f:
            known = {e["n"] for e in json.load(f)["episodes"]}
    except (OSError, ValueError):
        known = set()

    # batches.csv
    bpath = os.path.join(RES, "batches.csv")
    batches = {}
    with open(bpath, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            batches[row["batch"]] = row
            if row["status"] not in STATUSES:
                err(f"batches.csv batch {row['batch']}: status '{row['status']}' "
                    f"must be one of {sorted(STATUSES)}")
            if row["assigned_to"] and row["assigned_to"] not in WHO:
                err(f"batches.csv batch {row['batch']}: assigned_to '{row['assigned_to']}'")

    seen = {}
    for path in sorted(glob.glob(os.path.join(RES, "*.csv"))):
        name = os.path.basename(path)
        if name in ("batches.csv", "worklist.csv", "content-warnings.csv", "scenes.csv"):
            continue
        m = re.fullmatch(r"batch-(\d{2})\.csv", name)
        if not m:
            err(f"{name}: research files must be named batch-NN.csv")
            continue
        b = int(m.group(1))
        lo, hi = (b - 1) * 25 + 1, b * 25
        if m.group(1) not in batches:
            err(f"{name}: batch {m.group(1)} isn't listed in batches.csv")
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != COLS:
                err(f"{name}: header must be exactly: {','.join(COLS)}")
                continue
            for i, row in enumerate(reader, start=2):
                where = f"{name} line {i}"
                ep = row["episode"].strip()
                if not ep.isdigit():
                    err(f"{where}: episode '{ep}' is not a number")
                    continue
                n = int(ep)
                where = f"{name} episode {n}"
                if not lo <= n <= hi:
                    err(f"{where}: belongs in batch-{(n - 1) // 25 + 1:02d}.csv")
                if known and n not in known:
                    err(f"{where}: no such episode on the map")
                if n in seen:
                    err(f"{where}: also in {seen[n]}")
                seen[n] = name

                srcs = row["sources"].split()
                if not srcs:
                    err(f"{where}: needs at least one source URL")
                bad = [s for s in srcs if not URL.match(s)]
                if bad:
                    err(f"{where}: sources must be space-separated URLs (got {bad[:2]})")
                if row["case_link"] and not URL.match(row["case_link"].strip()):
                    err(f"{where}: case_link must be a single URL")
                if row["case_link"] and row["case_link"].strip() not in srcs:
                    warn(f"{where}: case_link isn't also listed in sources")
                if row["researched_by"] not in WHO:
                    err(f"{where}: researched_by must be one of {sorted(WHO)}")
                if row["checked_by"] and row["checked_by"] not in WHO:
                    err(f"{where}: checked_by must be blank or one of {sorted(WHO)}")
                if row["checked_by"] and row["checked_by"] == row["researched_by"]:
                    err(f"{where}: checked_by must be someone other than researched_by")
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["updated"].strip()):
                    err(f"{where}: updated must be YYYY-MM-DD")
                if not (row["victims"].strip() or row["criminals"].strip()):
                    if not row["notes"].strip():
                        err(f"{where}: no victims or criminals; explain why in notes")
                    else:
                        warn(f"{where}: no victims or criminals ({row['notes'][:60]})")
                if COURTSPEAK.search(row["claim_to_fame"]):
                    warn(f"{where}: claim_to_fame reads like court history, not what the "
                         f"case is known for ('{row['claim_to_fame'][:50]}')")
                for col in DATA_COLS:
                    if CAVEAT.search(row[col]):
                        warn(f"{where}: {col} contains a caveat; move it to notes "
                             f"('{CAVEAT.search(row[col]).group(0)}')")
                if len(row["claim_to_fame"]) > 220:
                    err(f"{where}: claim_to_fame is over 220 characters")
                for col in COLS:
                    if len(row[col]) > 1500:
                        err(f"{where}: {col} is over 1500 characters")
                    if re.search(r"\b(TODO|TBD|unknown\?|\?\?\?)", row[col], re.I):
                        warn(f"{where}: {col} looks unfinished ('{row[col][:40]}')")

    # content-warnings.csv (RESEARCH.md, "Content warnings")
    cw_seen = set()
    try:
        with open(cwmod.FILE, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != cwmod.COLS:
                err(f"content-warnings.csv: header must be exactly: {','.join(cwmod.COLS)}")
            for row in reader:
                ep = (row.get("episode") or "").strip()
                where = f"content-warnings.csv episode {ep or '?'}"
                if not ep.isdigit():
                    err(f"{where}: episode must be a number")
                    continue
                if int(ep) in cw_seen:
                    err(f"{where}: listed twice")
                cw_seen.add(int(ep))
                if known and int(ep) not in known:
                    err(f"{where}: no such episode on the map")
                add, remove = cwmod.parse(row.get("warnings"))
                bad = sorted((add | remove) - set(cwmod.LABELS))
                if bad:
                    err(f"{where}: unknown warning(s) {bad}; use {list(cwmod.LABELS)}")
                if (row.get("reviewed_by") or "").strip() not in WHO:
                    err(f"{where}: reviewed_by must be one of {sorted(WHO)}")
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", (row.get("updated") or "").strip()):
                    err(f"{where}: updated must be YYYY-MM-DD")
    except OSError:
        pass

    # scenes.csv (RESEARCH.md, "Scenes")
    sc_seen = set()
    try:
        with open(scmod.FILE, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != scmod.COLS:
                err(f"scenes.csv: header must be exactly: {','.join(scmod.COLS)}")
            for row in reader:
                row = {k: (v or "").strip() for k, v in row.items()}
                ep = row.get("episode", "")
                where = f"scenes.csv episode {ep or '?'}"
                if not ep.isdigit():
                    err(f"{where}: episode must be a number")
                    continue
                if int(ep) in sc_seen:
                    err(f"{where}: listed twice")
                sc_seen.add(int(ep))
                if known and int(ep) not in known:
                    err(f"{where}: no such episode on the map")
                kind = row.get("kind", "")
                if kind not in scmod.KINDS:
                    err(f"{where}: kind must be one of {list(scmod.KINDS)}")
                elif kind == "unknown":
                    if any(row.get(k) for k in ("label", "query", "lat", "lon")):
                        err(f"{where}: an unknown scene gets no label, query or coordinates")
                else:
                    if kind != "home" and not row.get("label"):
                        err(f"{where}: a {kind} scene needs a label (the place name shown on the map)")
                    has_ll = bool(row.get("lat") or row.get("lon"))
                    if has_ll:
                        try:
                            la, lo = float(row["lat"]), float(row["lon"])
                            if not (-90 <= la <= 90 and -180 <= lo <= 180):
                                raise ValueError
                        except ValueError:
                            err(f"{where}: lat and lon must both be valid numbers")
                    elif not row.get("query") and kind != "home":
                        err(f"{where}: a {kind} scene needs a query or lat/lon")
                    if kind != "home" and re.match(r"\d+\s+\w", row.get("query", "")):
                        warn(f"{where}: query starts with a street number; make sure it's a business, not a home")
                if row.get("reviewed_by") not in WHO:
                    err(f"{where}: reviewed_by must be one of {sorted(WHO)}")
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row.get("updated", "")):
                    err(f"{where}: updated must be YYYY-MM-DD")
    except OSError:
        pass
    gha = os.environ.get("GITHUB_ACTIONS") == "true"
    for w in warnings:
        print(f"::warning title=Research check::{w}" if gha else f"warning: {w}")
    for e in errors:
        print(f"::error title=Research check::{e}" if gha else f"ERROR: {e}")
    print(f"{len(sc_seen)} scenes checked")
    print(f"{len(cw_seen)} content-warning reviews checked")
    print(f"{len(seen)} researched episodes checked, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
