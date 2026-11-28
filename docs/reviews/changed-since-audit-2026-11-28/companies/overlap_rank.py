"""The effect of the October-operating, September-planned overlap on the figures a reader sees (rebuilt files of
8bfc0cc50): each company's planned MW and footprint without the planned share of a generator its operating links
already hold, and the default order's first 10 and 50. Standard library, read only, run from the repository root."""
import json
import subprocess
import sys

REV = "8bfc0cc50"


def show(path):
    return json.loads(subprocess.run(["git", "show", f"{REV}:{path}"], capture_output=True).stdout.decode("utf-8"))


ix = show("site/data/companies/index.json")
cols = ix["columns"]
rows = [dict(zip(cols, r)) for r in ix["rows"]] if "rows" in ix else None
if rows is None:
    raise SystemExit("index has no rows key: " + ",".join(ix))
ti = {t: i for i, t in enumerate(ix["tables"])}
op, pl = ti["eia860m_operating_generators"], ti["eia860m_planned_generators"]
over = {}
detail = []
for i in range(256):
    for cid, c in show(f"site/data/companies/c/{i:02x}.json").items():
        o = {l[2] for l in c["links"] if l[1] == op}
        p = {l[2]: float(l[6] or 0) for l in c["links"] if l[1] == pl}
        both = o & set(p)
        if both:
            over[cid] = sum(p[k] for k in both)
            detail.append([cid, c["name"], sorted(both), round(over[cid], 1), c["figures"]["planned_mw"], c["figures"]["plants_mw"]])


def order(rs, fp):
    return [r["id"] for r in sorted(rs, key=lambda r: (-fp(r), -r["n_links"], r["id"]))]


base = order(rows, lambda r: r["footprint_mw"])
alt = order(rows, lambda r: r["footprint_mw"] - over.get(r["id"], 0.0))
res = {
    "companies": len(over), "mw": round(sum(over.values()), 1),
    "planned_mw_all_listed": round(sum(r["planned_mw"] for r in rows), 1),
    "companies_whose_planned_becomes_zero": sum(1 for d in detail if abs(d[4] - d[3]) < 0.05),
    "top10_changed_places": sum(1 for a, b in zip(base[:10], alt[:10]) if a != b),
    "top10_left": sorted(set(base[:10]) - set(alt[:10])),
    "top50_changed_places": sum(1 for a, b in zip(base[:50], alt[:50]) if a != b),
    "top50_left": sorted(set(base[:50]) - set(alt[:50])),
    "largest": sorted(detail, key=lambda d: -d[3])[:12],
}
json.dump(res, sys.stdout, indent=1)
