"""Tables new to docs/redivis/release-v1/tables.csv and site/data/license_status.json
since a commit: their name, release mark and license words. Read only.
Usage: newtables.py REPO OLD_REV"""
import csv
import io
import json
import subprocess
import sys

REPO, OLD = sys.argv[1:3]


def show(rev, f):
    return subprocess.run(["git", "-C", REPO, "show", rev + ":" + f], capture_output=True, text=True,
                          encoding="utf-8").stdout


def rows(rev):
    txt = show(rev, "docs/redivis/release-v1/tables.csv")
    lines = [l for l in txt.splitlines() if not l.startswith("#")]
    return {r[0]: r for r in csv.reader(io.StringIO("\n".join(lines))) if r}


a, b = rows(OLD), rows("origin/main")
for t in sorted(set(b) - set(a)):
    print("release list:", t, "|", b[t][1], "|", b[t][2][:150])
for t in sorted(set(a) - set(b)):
    print("release list gone:", t)


def lic(rev):
    d = json.loads(show(rev, "site/data/license_status.json") or "{}")
    rs = d.get("tables") or d.get("rows") or d
    if isinstance(rs, dict):
        return {k: v for k, v in rs.items()}
    return {r.get("table"): r for r in rs}


la, lb = lic(OLD), lic("origin/main")
for t in sorted(set(lb) - set(la)):
    print("license_status:", t, "|", json.dumps(lb[t])[:200])
