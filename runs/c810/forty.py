# Chain 810 (session 12600): list the forty shortlisted drafts of site/data/findings_audit.json, one line each.
# Usage: python runs/c810/forty.py <path to findings_audit.json> [draft id for a full print]
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
path = sys.argv[1]
d = json.load(open(path, encoding="utf-8"))
print("counts", d["counts"], "known", d["known_counts"])
drafts = d["drafts"]
if len(sys.argv) > 2:
    print(json.dumps(drafts[sys.argv[2]], indent=1)[:6000])
    sys.exit(0)
first = drafts[d["sheet"][0]]
print("keys of a draft:", list(first.keys()))
for n, i in enumerate(d["sheet"], 1):
    r = drafts[i]
    tables = sorted({t["name"].rsplit("_20", 1)[0] if t["name"][-4:].isdigit() else t["name"] for t in r.get("tables", [])})
    lic = sorted({t["license"] for t in r.get("tables", [])})
    print(f"{n}. [{r['family']}] {r['verdict']} | {r['known']['state']} | tables {tables} {lic} | blocked {r.get('blocked')} | slug {r['slug']}")
    print("   ", r["sentence"][:330])
