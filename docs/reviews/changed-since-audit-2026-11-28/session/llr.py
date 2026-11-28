"""The large-load rules page file, before the three changes of 26 November
(at the policy audit's commit) and now: rules, held rows, laws by status,
changes and their newest date. Read only."""
import json
import subprocess
import sys
from collections import Counter

ROOT = sys.argv[1]
OLD = sys.argv[2]
F = "site/data/siting/large_load_rules.json"


def load(rev):
    txt = subprocess.run(["git", "-C", ROOT, "show", rev + ":" + F], capture_output=True, text=True,
                         encoding="utf-8").stdout
    return json.loads(txt)


def describe(d, tag):
    rules = d.get("rules", [])
    pub = [r for r in rules if r.get("fields")]
    heldrows = [r for r in rules if not r.get("fields")]
    laws = d.get("laws", [])
    ch = d.get("changes", [])
    print("==", tag, "built", d.get("built"))
    print("  rules with fields:", len(pub), " rows with a name only:", len(heldrows))
    print("  utilities with fields:", len({r.get("utility") for r in pub}))
    print("  laws:", len(laws), dict(Counter(l.get("status") for l in laws)))
    dates = sorted(c.get("date", "") for c in ch)
    print("  changes:", len(ch), " dates", dates[:1], "to", dates[-1:])
    for k, v in d.items():
        if k not in ("rules", "laws", "changes") and isinstance(v, dict) and len(json.dumps(v)) < 600:
            print("  ", k, json.dumps(v))
    return {r["id"]: r for r in rules}, {l.get("id", l.get("bill", "")): l for l in laws}


a_rules, a_laws = describe(load(OLD), "at " + OLD)
b_rules, b_laws = describe(load("origin/main"), "origin/main")
print("rules added:", sorted(set(b_rules) - set(a_rules)))
print("rules gone:", sorted(set(a_rules) - set(b_rules)))
for k in sorted(set(a_laws) & set(b_laws)):
    if a_laws[k].get("status") != b_laws[k].get("status"):
        print("law status moved:", k, a_laws[k].get("status"), "->", b_laws[k].get("status"),
              b_laws[k].get("state"), b_laws[k].get("effective") or b_laws[k].get("status_date"))
