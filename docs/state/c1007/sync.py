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
PAGES = os.environ.get("C1007_PAGES") or os.path.join(HERE, "pages")
# a term's old name -> its settled name
CLOSED = "not shown without its publisher's permission"
NAMES = {"license needed": CLOSED, "we need a license": CLOSED, "needs the publisher's permission": CLOSED, "not in erw": "we have no figure",
         "power exchange": "imports and exports", "price spread": "daily price spread", "standard error": "standard error (se)", "p-value": "p-value (p)", "kilowatt": "kilowatt (kw)",
         "texas average": "texas average (ercot)", "the texas average": "texas average (ercot)", "load zone": "zone"}
OLD = r"(?:held, not shown: license needed|licensed source needed|license needed|we need a license|needs? (?:the|its) publisher's permission)"
# a wording in the new words -> its settled wording; read the printed lines, for grammar is not checked here
WORDS = [
    (r"^" + OLD + "$", CLOSED),
    (r"(?<=: )" + OLD + r"(?=$|[.;,)])", CLOSED),
    # a sentence that already says whose permission: the label in front of it goes
    (r"\b(?:License needed|We need a license): ((?:this|the) (?:operator's|news outlets')) (?:written )?permission(?: is needed)?,? before ", r"We need \1 permission before "),
    (r"\b(?:License needed|We need a license): (?=\w[^.]*(?:permission|let us))(\w)", lambda m: m.group(1).upper()),
    (r"\b(?:license needed|we need a license)\. (?=Its publisher asks)I", "i"),
    (r"\b(?:License needed|We need a license): ", "We need its publisher's permission: "),
    (r"\bwe need a license from (their|its) publisher\b", r"we need \1 publisher's permission"),
    (r"^(?:License needed|We need a license)$", "Not shown without its publisher's permission"),
    (r"\b(?:license needed|we need a license)\b", "we need the publisher's permission"),
    (r"\b[Pp]aused while (its |the |MISO's )?terms are (being )?reviewed\b", "not shown while we review MISO's terms"),
    (r"\bnot in ERW\b", "we have no figure"),
    (r"\bNot in ERW\b", "We have no figure"),
    (r"\bMidwest \(MISO\)", "Midwest to Louisiana (MISO)"),
    (r"\bMid-Atlantic \(PJM\)", "Mid-Atlantic to Illinois (PJM)"),
    (r"\b[Pp]ower exchange\b", "imports and exports"),
    (r"\bload zone\b", "zone"),
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    write = "--write" in sys.argv[1:]
    with open(os.path.join(HERE, "terms.csv"), encoding="utf-8", newline="") as f:
        settled = {r["term"].strip().lower(): r for r in csv.DictReader(f)}
    defs, words, files = Counter(), [], 0
    for name in sorted(os.listdir(PAGES)):
        path = os.path.join(PAGES, name)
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
            r = settled.get(NAMES.get(key, key).lower())
            if r and (t["means"] != r["means"] or t["term"] != r["term"]):
                t["term"], t["means"] = r["term"], r["means"]
                defs[r["term"]] += 1
            if t["term"].lower() not in seen:
                kept.append(t)
            seen.add(t["term"].lower())
        have = {t["term"].lower() for t in kept}
        if "usd per megawatt-hour" in have and "megawatt-hour (mwh)" not in have:
            r = settled["megawatt-hour (mwh)"]
            kept.append({"term": r["term"], "means": r["means"]})
            defs["megawatt-hour added"] += 1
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
