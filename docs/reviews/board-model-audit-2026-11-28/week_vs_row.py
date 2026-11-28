# Session 11411: on each board file since 22 November, the week table's real time less day-ahead (the trader table's
# 7 days) against the group "Day-ahead minus real time" row's 7-day avg with its sign turned (the 7 calendar days of
# the board's own rows). The week's head says they are the same figure. Public hubs only (ERCOT, CAISO).
#   python week_vs_row.py boards/*.json
import json
import sys

HELD = ("nyiso", "isone", "miso", "pjm")
for p in sys.argv[1:]:
    b = json.load(open(p, encoding="utf-8"))
    rows = {r["id"]: r for r in b["rows"] if r.get("status") == "ok"}
    out = []
    for w in b["week"]:
        if w["hub"].startswith(HELD):
            continue
        m = w["means"].get("da_rt_spread_mean_usd")
        r = rows.get(f"{w['hub']}-da-minus-rt")
        if not m or not r or not r.get("avg7"):
            continue
        same_end = r["last"]["t"][:10] == m["end"]
        gap = m["v"] + r["avg7"]["v"]
        if abs(gap) > 0.0015 or not same_end:
            out.append(f"{w['hub']}: week {m['v']} to {m['end']} (change {m['ch']}); row 7-day {r['avg7']['v']} n {r['avg7']['n']} to {r['last']['t'][:10]}; gap {gap:.4f}")
    print(f"{p} built {b['built']}: {len(out)} hubs differ")
    for x in out:
        print("   " + x)
