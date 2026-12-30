"""Energy Research Warehouse (ERW), chain 985 (sessions 33031 to 33036): the figures of the Forecast, Network, Datacenters grid by grid and Map of queues
directions, all from the site's own page files. No request is made.

    python docs/state/c985/tools/design_next_data.py

  score    site/data/predict/scores.json: percent error of the ERW forecast, the operator's and "the same as yesterday", 13 regions: the last two years over
           the hours of the months whose operator filing passes its check, and by month and by clock hour
  net      site/data/grid_network.json: each of the seven grids' trade with each neighbour, hour by hour, the week held; positive = the grid sends it out
  bill     site/data/datacenter/*.json: the mean day-ahead price by month, and by month and hour, at nine places, whole months only
  built    site/data/queues.json (LBNL, 2026 edition): what became of the requests of each entry year, by queue
Writes site/data/design985/next.json.
"""
import calendar, datetime as dt, json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
D = os.path.join(ROOT, "site", "data")
load = lambda *f: json.load(open(os.path.join(D, *f), encoding="utf-8"))
r1 = lambda v, n=2: None if v is None else round(v, n)

s, WHO = load("predict", "scores.json"), ("erw", "operator", "yesterday")
idx = {(r[0], r[2], r[3], r[4]): r[7] for r in s["rows"] if r[1] == "demand"}
assert s["rows_columns"][:8] == ["place", "series", "method", "cut", "key", "hours", "mae", "mape"]
score = {}
for p in sorted({k[0] for k in idx if k[0].startswith("region-")}):
    ms = sorted({k[3] for k in idx if k[0] == p and k[2] == "month"})[-25:-1]  # 24 whole months; the running month is left out
    score[p[7:].upper()] = {"two": [r1(idx[p, w, "operator_sound_last_2_years", ""]) for w in WHO], "months": ms, "month": [[r1(idx.get((p, w, "month", m))) for m in ms] for w in WHO], "hour": [[r1(idx.get((p, w, "hour", str(h)))) for h in range(24)] for w in WHO]}
    print(p, score[p[7:].upper()]["two"], ms[0], ms[-1], sum(v is None for a in score[p[7:].upper()]["month"] for v in a))

g = load("grid_network.json")
NAMES = {n["id"]: n["name"] for n in g["nodes"]}
net = {}
for n in g["nodes"]:
    if not n["iso"]:
        continue
    t = {}
    for l in g["links"]:
        if n["id"] in (l["a"], l["b"]):
            o, k = (l["b"], 1) if l["a"] == n["id"] else (l["a"], -1)
            t[o] = [None if v is None else round(k * v) for v in l["mw"]]
    net[n["id"]] = {"grid": n["iso"], "with": t}
    print(n["iso"], {o: round(sum(v or 0 for v in x) / len(x)) for o, x in t.items()}, "gaps", sum(v is None for x in t.values() for v in x))
used = sorted({o for v in net.values() for o in v["with"]} | set(net))

HUB = {"ercot": [("HB_NORTH", "North Texas"), ("HB_HOUSTON", "Houston"), ("HB_WEST", "West Texas"), ("HB_SOUTH", "South Texas")], "caiso": [("TH_NP15_GEN-APND", "Northern California"), ("TH_ZP26_GEN-APND", "Central California"), ("TH_SP15_GEN-APND", "Southern California")], "spp": [("SPPNORTH_HUB", "The northern Plains"), ("SPPSOUTH_HUB", "The southern Plains")]}
bill, MONTHS = [], ["2025-12"] + ["2026-%02d" % m for m in range(1, 12)]
for grid, hubs in HUB.items():
    f = {y: load("datacenter", "%s_%d.json" % (grid, y)) for y in (2025, 2026)}
    for hub, name in hubs:
        mean, shape = [], []
        for m in MONTHS:
            y, mo = int(m[:4]), int(m[5:])
            v, lead = f[y]["regions"][hub]["da"]["v"], f[y]["regions"][hub]["da"]["s"]
            a = (dt.date(y, mo, 1) - dt.date(y, 1, 1)).days * 24 - lead
            x = v[a:a + calendar.monthrange(y, mo)[1] * 24]
            held = [q for q in x if q is not None]
            gap = len(x) - len(held)
            if gap: print("   ", hub, m, "hours not held:", gap)
            assert len(held) >= 0.9 * len(x) and len(x) >= 672, (hub, m, len(held))
            mean.append(round(sum(held) / len(held), 2))
            shape.append([round(sum(q for q in x[h::24] if q is not None) / sum(q is not None for q in x[h::24]), 1) for h in range(24)])
        bill.append([hub, name, grid.upper(), mean, shape])
        print(name, mean)

q = load("queues.json")
built = {k: {y: [v["requests_entered"], v["requests_operating"], v["requests_withdrawn"]] for y, v in sorted(q["views"][k + "|all"]["years"].items()) if 2005 <= int(y) <= 2025} for k in ("ercot", "caiso", "spp", "miso", "pjm", "nyiso", "isone", "west", "southeast", "us")}
whole = {k: [q["views"][k + "|all"]["whole"].get(n) for n in ("past_requests", "past_operating_share_pct", "past_withdrawn_share_pct", "median_years_to_operation")] for k in built}
print("past", q["past"], whole)
p = os.path.join(D, "design985", "next.json")
json.dump({"_about": "Written by docs/state/c985/tools/design_next_data.py", "score": score, "score_built": s["built"][:10], "net": net, "names": {k: NAMES[k] for k in used if k in NAMES}, "hours": g["hours"], "bill": bill, "bill_months": MONTHS, "built": built, "whole": whole}, open(p, "w", encoding="utf-8", newline="\n"), separators=(",", ":"))
print("bytes", os.path.getsize(p))
