"""A page file at two commits: how many leaves differ (keys "built", "retrieved"
and any key ending in "_at" set aside), and the first few that do.
Usage: jdiff.py REPO REV_A REV_B FILE [FILE...]"""
import json
import subprocess
import sys

REPO, A, B = sys.argv[1:4]
SKIP = ("built", "retrieved", "generated", "built_at", "read_at")


def load(rev, f):
    r = subprocess.run(["git", "-C", REPO, "show", rev + ":" + f], capture_output=True, text=True, encoding="utf-8")
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


def leaves(x, p, out):
    if isinstance(x, dict):
        for k, v in x.items():
            if k in SKIP or k.endswith("_at"):
                continue
            leaves(v, p + "." + str(k), out)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            leaves(v, p + "[%d]" % i, out)
    else:
        out[p] = x


for f in sys.argv[4:]:
    a, b = load(A, f), load(B, f)
    if a is None or b is None:
        print("==", f, "missing at", A if a is None else B)
        continue
    la, lb = {}, {}
    leaves(a, "", la)
    leaves(b, "", lb)
    changed = [k for k in la if k in lb and la[k] != lb[k]]
    added = [k for k in lb if k not in la]
    gone = [k for k in la if k not in lb]
    print("== %s: %d leaves, %d changed, %d added, %d gone" % (f, len(lb), len(changed), len(added), len(gone)))
    for k in changed[:5]:
        print("   ~", k, repr(la[k])[:60], "->", repr(lb[k])[:60])
    for k in added[:3]:
        print("   +", k, repr(lb[k])[:80])
    for k in gone[:3]:
        print("   -", k, repr(la[k])[:80])
