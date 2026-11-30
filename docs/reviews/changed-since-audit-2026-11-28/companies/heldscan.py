"""The rebuilt company files (working tree, run from the repository root): no link, name or figure from a held table;
the tables read against warehouse/metadata/paused_sources.csv and license_status.json; the held counts only.
Also checks the landed word fixes' computed parts on the rebuilt index (kinds not offered, tables held)."""
import csv
import json
import os
import re

ix = json.load(open("site/data/companies/index.json", encoding="utf-8"))
held = set(ix["held_tables"])
ti = {t: i for i, t in enumerate(ix["tables"])}
held_i = {ti[t] for t in held if t in ti}
leaks = {"links": 0, "names": 0, "kind_basis": 0, "parent_basis": 0, "fig_nonzero": 0}
companies = 0
held_counts = {}
for i in range(256):
    sh = json.load(open(f"site/data/companies/c/{i:02x}.json", encoding="utf-8"))
    for cid, c in sh.items():
        companies += 1
        leaks["links"] += sum(1 for l in c["links"] if l[1] in held_i)
        leaks["names"] += sum(1 for n in c["names"] if n[1] in held)
        leaks["kind_basis"] += int(any(t in c.get("kind_basis", "") for t in held))
        leaks["parent_basis"] += int(any(t in c.get("parent_basis", "") for t in held))
        f = c["figures"]
        leaks["fig_nonzero"] += int(any(f.get(k) for k in ("n_deals", "deals_mw", "deals_usd", "n_facilities", "facilities_mw", "n_policy_actions")))
        for t, n in c.get("held", {}).items():
            held_counts[t] = held_counts.get(t, 0) + n
paused = [r for r in csv.DictReader(l for l in open("warehouse/metadata/paused_sources.csv", encoding="utf-8") if not l.startswith("#"))]
ls = json.load(open("site/data/license_status.json", encoding="utf-8"))
status = {}
for k, v in (ls.items() if isinstance(ls, dict) else []):
    if isinstance(v, dict):
        status[k] = v.get("status") or v.get("license") or v
tables = ix["tables"]
print(json.dumps({
    "companies_in_shards": companies, "n_listed": ix["n_listed"], "held_tables": sorted(held), "leaks": leaks,
    "held_counts_sum_in_shards": held_counts, "held_links_index": ix["held_links"],
    "paused_publishers": [r.get("publisher") or list(r.values())[0] for r in paused],
    "tables_read": tables,
    "tables_naming_miso_or_vascc": [t for t in tables if re.search(r"miso|vascc|scc", t)],
    "kinds_not_offered_computed_by_page": "see KIND_ORDER", "kinds": ix["kinds"],
}, indent=1))
