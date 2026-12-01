"""Content warnings: the fixed labels, the reviewed tags in
data/research/content-warnings.csv, and the tags the build can infer on its own.

Used by build.py and validate_research.py. RESEARCH.md says what each label means.
"""
import csv
import os
import re

# key -> label shown on the map (order here is the order shown)
LABELS = {
    "child": "Child victim",
    "sexual": "Sexual violence",
    "gore": "Torture or mutilation",
    "suicide": "Suicide",
    "animal": "Animal cruelty",
    "hate": "Hate crime",
}
COLS = ["episode", "warnings", "reviewed_by", "notes", "updated"]
FILE = os.path.join(os.path.dirname(__file__), "..", "data", "research", "content-warnings.csv")

# Patterns for the tags the build adds without review. They only ever add a tag;
# a reviewer removes a wrong one with "-key" in content-warnings.csv.
_PATTERNS = {
    "sexual": re.compile(r"\b(rap(e|ed|es|ing|ist)|sexual(ly)? (assault|abuse|battery|violence|assaulted|abused)|"
                         r"sodom\w*|molest\w*)\b", re.I),
    "gore": re.compile(r"\b(dismember\w*|decapitat\w*|behead\w*|cannibal\w*|tortur\w*|mutilat\w*|"
                       r"burned alive|set on fire while alive)\b", re.I),
    "suicide": re.compile(r"\b(suicide|killed (him|her|them)sel(f|ves)|took (his|her|their) own li(fe|ves))\b", re.I),
    "hate": re.compile(r"\bhate crime\b", re.I),
}
_NEGATED = re.compile(r"\b(no|not|without|never|ruled out|no evidence of|no sign of|denied|staged|faked?|look(ed)? like|appear(ed)? to be|disguised as|initially ruled|passed off as)\b[^.;\n]{0,25}$", re.I)
_AGE = re.compile(r"\((\d{1,3})(?=[)\s,;])")
_YOUNG = re.compile(r"\(\d+[- ]?(month|week|day)s?\b|\b(infant|newborn|toddler|baby|unborn)\b", re.I)


def _found(rx, text):
    for m in rx.finditer(text or ""):
        if not _NEGATED.search(text[max(0, m.start() - 40):m.start()]):
            return True
    return False


def inferred(case):
    """Tags supported by the case fields shown on the map (victims' ages and wording)."""
    tags = set()
    for line in (case.get("victims") or "").splitlines():
        if line.strip().lower().startswith("wrongly convicted"):
            continue
        m = _AGE.search(line)
        if (m and int(m.group(1)) < 18) or _YOUNG.search(line):
            tags.add("child")
    if _YOUNG.search(case.get("cause") or ""):
        tags.add("child")
    text = "\n".join(case.get(k) or "" for k in ("cause", "criminals", "charge", "sentence", "claim"))
    for key, rx in _PATTERNS.items():
        if _found(rx, text):
            tags.add(key)
    return tags


def parse(cell):
    """'child sexual -suicide' -> ({'child','sexual'}, {'suicide'}). Commas or semicolons work too."""
    add, remove = set(), set()
    for tok in re.split(r"[\s,;]+", (cell or "").strip().lower()):
        if tok:
            (remove if tok.startswith("-") else add).add(tok.lstrip("-"))
    return add, remove


def read_reviewed(path=FILE):
    """{episode: (add, remove)} for every reviewed episode."""
    out = {}
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                n = (row.get("episode") or "").strip()
                if n.isdigit():
                    out[int(n)] = parse(row.get("warnings"))
    except OSError:
        pass
    return out


def tags_for(n, case, reviewed):
    """(ordered keys to show, reviewed?)"""
    add, remove = reviewed.get(n, (set(), set()))
    keys = (inferred(case) | add) - remove
    return [k for k in LABELS if k in keys], n in reviewed
