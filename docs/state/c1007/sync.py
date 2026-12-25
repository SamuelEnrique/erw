#!/usr/bin/env python3
"""Chain 1007: the settled definitions (terms.csv) put into every page file, once the helpers have finished, so that one word has one meaning.

    <venv python> docs/state/c1007/sync.py            says what it changed, term by term
"""

import csv
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    with open(os.path.join(HERE, "terms.csv"), encoding="utf-8", newline="") as f:
        settled = {r["term"].strip().lower(): r for r in csv.DictReader(f)}
    changed, files = Counter(), 0
    for name in sorted(os.listdir(os.path.join(HERE, "pages"))):
        path = os.path.join(HERE, "pages", name)
        with open(path, encoding="utf-8") as f:
            p = json.load(f)
        hit = False
        for t in p["terms"]:
            r = settled.get(t["term"].strip().lower())
            if r and (t["means"] != r["means"] or t["term"] != r["term"]):
                t["term"], t["means"] = r["term"], r["means"]
                changed[r["term"]] += 1
                hit = True
        if hit:
            files += 1
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(p, indent=1, ensure_ascii=False) + "\n")
    print(f"sync: {files} files, {sum(changed.values())} definitions: " + ", ".join(f"{k} {n}" for k, n in changed.most_common()))


if __name__ == "__main__":
    main()
