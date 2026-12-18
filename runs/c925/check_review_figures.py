"""Chain 925 (session 24118): every figure the review page gives is one docs/state/c925/review_counts.csv counted by
code. Prints each number on the page that is not a count there and not a date, a time, a year, a chain or session
number, a form's item number, an HTTP status or a list's numeral. Exit 0 when none is left, 1 otherwise. No request.
    python -I runs/c925/check_review_figures.py
"""
import csv
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PAGE = os.path.join(ROOT, "docs", "reviews", "review-2026-12-15-large-load.md")
COUNTS = os.path.join(ROOT, "docs", "state", "c925", "review_counts.csv")
MONTHS = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
NOT_A_FIGURE = [
    r"\b\d{1,2}:\d{2}\b",                                  # a time
    r"\b\d{1,2} " + MONTHS + r"(?: \d{4})?",               # a date
    MONTHS + r" \d{4}",
    r"\b(?:19|20)\d\d\b",                                   # a year
    r"\b[Cc]hains? \d+(?: and \d+)?|chain \d+'s|\bC\d+-\d+\b|\bwindow \d+",
    r"\bsessions? \d+(?: (?:to|on) \d+)?",
    r"\bItems? \d+\.\d+(?: or \d+\.\d+)?|\b\d\.\d\d\b",     # a Form 8-K item
    r"\b(?:HTTP |answered )\d{3}\b",
    r"^\s*\d+\. ",                                          # a list's numeral
    r"\bForm \d+-[A-Z]\b|\b\d+-[KQF]s?\b",                  # a form's name
    r"`[^`]*`",                                             # a file name or a command
]


def main():
    vals = {r["value"] for r in csv.DictReader(ln for ln in open(COUNTS, encoding="utf-8") if not ln.startswith("#"))}
    left = []
    for i, line in enumerate(open(PAGE, encoding="utf-8"), 1):
        t = line
        for p in NOT_A_FIGURE:
            t = re.sub(p, " ", t, flags=re.M)
        for m in re.finditer(r"(?<![\w/.-])(\d[\d,]*(?:\.\d+)?)(?![\w/:-])", t):
            n = m.group(1).replace(",", "")
            if n not in vals:
                left.append((i, m.group(1), line.strip()[:100]))
    for i, n, l in left:
        print(f"line {i}: {n} | {l}")
    print(f"{len(left)} figure(s) on the page not counted in {os.path.relpath(COUNTS, ROOT)}")
    sys.exit(1 if left else 0)


if __name__ == "__main__":
    main()
