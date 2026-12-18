"""Chain 945, Part C: the seven bar lines of each verdict of chain 930, passed or failed, read from the verdict itself.
Usage: python bar_lines.py <folder of chain 930's reports>. It writes only its own lines."""
import os
import re
import sys
from collections import Counter

R = sys.argv[1]
NAMES = {1: "niche sharply defined", 2: "trends: number, chart, source", 3: "companies, status, round", 4: "last twelve months",
         5: "open questions", 6: "neutral", 7: "no filler or banned item"}
tot, hold, odd = Counter(), {}, []
for f in sorted(os.listdir(R)):
    if not re.search(r"_verdict_[ab]\.md$", f):
        continue
    got = {}
    for line in open(os.path.join(R, f), encoding="utf-8"):
        if not line.startswith("|"):
            continue
        c = [x.strip().strip("*") for x in line.strip().strip("|").split("|")]
        n = re.match(r"^(\d)\b", c[0])
        if not n or not 1 <= int(n[1]) <= 7 or int(n[1]) in got:
            continue
        w = next((x for x in c[1:] if re.match(r"(?i)\W*(pass|fail|partly|partial|mixed|weak|yes|no\b|not met|met|borderline|marginal)", x)), None)
        if w:
            got[int(n[1])] = w
    if len(got) != 7:
        odd.append((f[:-3], sorted(got)))
    for k, w in got.items():
        v = "fail" if re.match(r"(?i)\W*(fail|no\b|not met)", w) else "pass" if re.match(r"(?i)\W*(pass|yes|met)\W*$", w) else "between"
        tot[(k, v)] += 1
        hold.setdefault(f[:-3], {})[k] = v[0]
print("verdicts read whole", sum(len(v) == 7 for v in hold.values()), "of", len(hold), "| others", odd)
for k in NAMES:
    print(k, NAMES[k], {v: tot[(k, v)] for v in ("fail", "between", "pass")})
for k, v in hold.items():
    print(f"{k:26}", "".join(v.get(i, "?") for i in range(1, 8)))
print("which lines a verdict failed, how many verdicts")
for k, n in Counter(tuple(i for i in range(1, 8) if v.get(i) == "f") for v in hold.values()).most_common():
    print(n, "verdicts failed", ", ".join(map(str, k)) or "none")
no = {k for k in hold}
for fix in ((3,), (7,), (3, 7), (3, 4), (3, 4, 7), (2, 3, 4, 7)):
    print("with lines", fix, "mended, verdicts left with no failed line:", sum(all(v.get(i) != "f" or i in fix for i in range(1, 8)) for v in hold.values()))
