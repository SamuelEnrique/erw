"""Chain 1007: what changed on each page after its last readers saw it.

A reader sees a sheet (sheet.py). This compares the sheet of a page's last reading with the sheet of its words now and
writes changed_since.csv: page, round, and what is different (title, line, first step, and how many other lines).
Usage: changed.py <folder that holds r1, r2, ... and now>   (now = sheet.py <folder>/now)
"""
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HEADS = ("TITLE", "UNDER THE TITLE", "WHAT TO TRY FIRST")


def blocks(path):
    """The sheet's blocks: a heading in capitals, then its lines."""
    got, head = {}, ""
    with open(path, encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if ln and ln == ln.upper() and re.search(r"[A-Z]{3}", ln) and not ln.startswith("-"):
                head = ln
            elif ln:
                got.setdefault(head, []).append(ln)
    return got


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    base = sys.argv[1]
    last = {}
    for name in os.listdir(os.path.join(HERE, "readers")):
        with open(os.path.join(HERE, "readers", name), encoding="utf-8") as f:
            for a in json.load(f):
                last[a["page"]] = max(last.get(a["page"], -1), int(re.sub(r"\D", "", name)))
    out, lost = [], []
    for page, r in sorted(last.items()):
        old, new = os.path.join(base, f"r{r}", page + ".txt"), os.path.join(base, "now", page + ".txt")
        if not os.path.exists(old) or not os.path.exists(new):
            lost.append(f"{page} (round {r})")
            continue
        a, b = blocks(old), blocks(new)
        what = [w for h, w in zip(HEADS, ("title", "line under it", "first step")) if a.get(h) != b.get(h)]
        rest = sum(len(set(b.get(h, [])) - set(a.get(h, []))) for h in b if h not in HEADS)
        if what or rest:
            out.append({"page": page, "round": r, "top": ", ".join(what), "other_lines": rest})
    with open(os.path.join(HERE, "changed_since.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["page", "round", "top", "other_lines"], lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(f"changed since the last reading: {len(out)} of {len(last)} pages; in title, line or first step: {sum(bool(o['top']) for o in out)}; no sheet to compare: {lost}")
    for o in out:
        print(f"  {o['page']} (round {o['round']}): {o['top'] or 'nothing at the top'}; {o['other_lines']} other lines")


if __name__ == "__main__":
    main()
