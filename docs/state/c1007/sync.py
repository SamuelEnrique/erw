#!/usr/bin/env python3
"""Chain 1007: one word, one meaning. Puts the settled definitions (terms.csv) and the settled wordings below into every page file's NEW words.

    <venv python> docs/state/c1007/sync.py [--write]      without --write it only says what it would change

It never touches the words of today, the evidence, the reasons or the doubts: only what is offered as new.
"""

import csv
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
# a term's old name -> its settled name
NAMES = {"license needed": "we need a license", "not in erw": "we have no figure", "power exchange": "imports and exports", "price spread": "daily price spread",
         "standard error": "standard error (se)", "p-value": "p-value (p)", "kilowatt": "kilowatt (kw)"}
# a wording in the new words -> its settled wording; read the printed lines, for grammar is not checked here
WORDS = [
    (r"\bheld, not shown: license needed\b", "we need a license"),
    (r"\blicensed source needed\b", "we need a license"),
    (r"\bLicense needed\b", "We need a license"),
    (r"\blicense needed\b", "we need a license"),
    (r"\b[Pp]aused while (its |the |MISO's )?terms are (being )?reviewed\b", "not shown while we review MISO's terms"),
    (r"\bnot in ERW\b", "we have no figure"),
    (r"\bNot in ERW\b", "We have no figure"),
    (r"\bMidwest \(MISO\)", "Midwest to Louisiana (MISO)"),
    (r"\bMid-Atlantic \(PJM\)", "Mid-Atlantic to Illinois (PJM)"),
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    write = "--write" in sys.argv[1:]
    with open(os.path.join(HERE, "terms.csv"), encoding="utf-8", newline="") as f:
        settled = {r["term"].strip().lower(): r for r in csv.DictReader(f)}
    defs, words, files = Counter(), [], 0
    for name in sorted(os.listdir(os.path.join(HERE, "pages"))):
        path = os.path.join(HERE, "pages", name)
        with open(path, encoding="utf-8") as f:
            p = json.load(f)
        before = json.dumps(p, sort_keys=True)

        def mend(o, k):
            if not isinstance(o.get(k), str):
                return
            new = o[k]
            for a, b in WORDS:
                new = re.sub(a, b, new)
            if new != o[k]:
                words.append(f"   {name[:-5]}: {o[k]!r} -> {new!r}")
                o[k] = new

        for part in ("menu", "title", "line", "first"):
            if isinstance(p.get(part), dict):
                mend(p[part], "new")
        mend(p["line"], "template")
        for c in p["controls"] + p["messages"]:
            mend(c, "new")
        for e in p.get("each") or []:
            for k in ("title", "line", "first", "new"):
                if isinstance(e.get(k), dict):
                    mend(e[k], "new")
                else:
                    mend(e, k)
        seen, kept = set(), []
        for t in p["terms"]:
            key = t["term"].strip().lower()
            r = settled.get(NAMES.get(key, key))
            if r and (t["means"] != r["means"] or t["term"] != r["term"]):
                t["term"], t["means"] = r["term"], r["means"]
                defs[r["term"]] += 1
            if t["term"].lower() not in seen:
                kept.append(t)
            seen.add(t["term"].lower())
        p["terms"] = kept
        if json.dumps(p, sort_keys=True) != before:
            files += 1
            if write:
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(json.dumps(p, indent=1, ensure_ascii=False) + "\n")
    print(f"sync{'' if write else ' (nothing written)'}: {files} files, {sum(defs.values())} definitions, {len(words)} wordings")
    print("   " + ", ".join(f"{k} {n}" for k, n in defs.most_common()))
    print("\n".join(words))


if __name__ == "__main__":
    main()
