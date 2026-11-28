"""Session 11412: are the four older plant types' figures unchanged by the new types? Compares every figure of the
seventeen earlier cases of replication/impact/page_figures.json at the commit before coal (1c7fcd7cc^) with origin/main.
Usage: python older_unchanged.py <repository root>. Prints the counts; writes older_unchanged.out beside itself."""
import json
import os
import subprocess
import sys

ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))


def at(rev):
    out = subprocess.run(["git", "-C", ROOT, "show", rev + ":replication/impact/page_figures.json"], capture_output=True,
                         text=True, encoding="utf-8").stdout
    d = json.loads(out)
    return {(f["case"], f["scenario"], f["figure"]): (f.get("page"), f.get("shown")) for f in d["figures"]}


old, new = at("1c7fcd7cc^"), at("origin/main")
cases = {k[0] for k in old}
same = diff = gone = 0
lines = []
for k, v in old.items():
    if k not in new:
        gone += 1
        lines.append("GONE %s" % (k,))
    elif new[k] == v:
        same += 1
    else:
        diff += 1
        lines.append("DIFF %s: %s -> %s" % (k, v, new[k]))
added = [k for k in new if k[0] in cases and k not in old]
lines.append("cases %d; figures before %d: same %d, differ %d, gone %d; added in those cases %d"
             % (len(cases), len(old), same, diff, gone, len(added)))
with open(os.path.join(HERE, "older_unchanged.out"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines[-15:]))
