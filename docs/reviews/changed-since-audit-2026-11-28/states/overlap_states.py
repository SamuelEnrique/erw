"""/states: the page files read EIA-860M's operating inventory of October 2026 and its planned one of September 2026
(the same pair the company files hold). From the company files' public links (each generator once, with its state,
fuel group, planned month and MW), the generators in both lists by state and planned year, set beside each state
file's "coming by year". Standard library, read only, run from the repository root."""
import json
import os
from collections import defaultdict

D = "site/data/companies"
ix = json.load(open(f"{D}/index.json", encoding="utf-8"))
ti = {t: i for i, t in enumerate(ix["tables"])}
op, pl = ti["eia860m_operating_generators"], ti["eia860m_planned_generators"]
ops, pls = {}, {}
for i in range(256):
    for cid, c in json.load(open(f"{D}/c/{i:02x}.json", encoding="utf-8")).items():
        for l in c["links"]:
            if l[1] == op:
                ops[l[2]] = l
            elif l[1] == pl:
                pls[l[2]] = l
both = sorted(set(ops) & set(pls))
by = defaultdict(float)
rows = []
for g in both:
    l = pls[g]
    st, yr, fuel, mw = l[10], (l[8] or "")[:4], l[9], float(l[6] or 0)
    by[(st, yr)] += mw
    rows.append([g, st, yr, fuel, mw, ops[g][8]])
out = {"generators": len(both), "mw": round(sum(r[4] for r in rows), 1), "by_state_year": {f"{k[0]} {k[1]}": round(v, 1) for k, v in sorted(by.items())}}
states = {}
for (st, yr), mw in sorted(by.items()):
    fn = f"site/data/states/{st.lower()}.json"
    if not os.path.exists(fn):
        continue
    p = json.load(open(fn, encoding="utf-8"))["plants"]
    cb = p.get("coming_by_year") or {}
    tot = None
    if isinstance(cb, dict):
        v = cb.get(yr)
        if isinstance(v, dict):
            tot = round(sum(x for x in v.values() if isinstance(x, (int, float))), 1)
        elif isinstance(v, (int, float)):
            tot = v
    states[f"{st} {yr}"] = {"overlap_mw": round(mw, 1), "file_coming_that_year_mw": tot, "file_vintage": p.get("vintage")}
out["states"] = states
out["sample"] = rows[:15]
out["coming_by_year_shape"] = str(json.load(open("site/data/states/tx.json", encoding="utf-8"))["plants"]["coming_by_year"])[:300]
print(json.dumps(out, indent=1))
