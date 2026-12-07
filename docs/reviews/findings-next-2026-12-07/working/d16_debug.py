"""Part D, fourth run (chain 805): where part C of d16_public.py found a form of a held area draft's value in a file
that is not a held draft's script copy: the file, the line number and the length of the matched form, to tell a
coincidence from a leak. Prints to the terminal only (its output is not kept in a file); the matched form is shown
as its length and whether the line belongs to the hosting-pay draft. Reads only.

Run: python d16_debug.py
"""
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d16_spec as S  # noqa: E402
from d9_run import draft_csv  # noqa: E402
from d16_public import forms, has  # noqa: E402


def main():
    toks = {}
    for r in S.the_three():
        if not S.held(r):
            continue
        base = f"{S.ROOT}/docs/findings/{r['family']}/{r['slug']}"
        _, rows, _ = draft_csv(base + ".csv")
        for x in rows:
            for t in forms(float(x["value"])):
                toks.setdefault(t, f"{r['slug']} .csv {x['year']}")
        md = open(base + ".md", encoding="utf-8").read()
        for ln in md.splitlines():
            if ln.startswith("**The finding.**") or ln.startswith("**The figure by full year**") or ln.startswith("**Its strength.**"):
                for m in re.finditer(r"(?<![\w.])-?\d[\d,]*\.\d+", ln):
                    toks.setdefault(m.group(0), f"{r['slug']} .md {ln[:22]}")
        first = open(base + ".reproduce.py", encoding="utf-8").read().splitlines()[0]
        for m in re.finditer(r"-?\d+\.\d+", first):
            toks.setdefault(m.group(0), f"{r['slug']} script line 1")
    for p in (f"{S.PARTD}/d16_survey.out", f"{S.WORK}/137/hosting-pay-pay518-ny.reproduce.py"):
        for n, ln in enumerate(open(p, encoding="utf-8").read().splitlines(), 1):
            for t, where in toks.items():
                if has(t, ln):
                    print(f"{os.path.basename(p)} line {n}: a form of {len(t)} characters from [{where}]; the line begins: {ln[:40]!r}; the form sits at character {ln.find(t)} and is followed by {ln[ln.find(t) + len(t):ln.find(t) + len(t) + 28]!r}")


if __name__ == "__main__":
    main()
