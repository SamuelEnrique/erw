"""Chain 910 (session 23065): a load in a daily window against the same load in every hour, counted with the csv module alone.
The day-ahead price in an hour is the plain mean of the grid's hubs (ERCOT HB_HUBAVG; CAISO TH_SP15_GEN-APND and TH_NP15_GEN-APND), the
history table first and the daily table only where the history lacks the hour; an hour counts when every hub holds it. Hours are read on
the grid's standard time all year (UTC-6 for ERCOT, UTC-8 for CAISO), over the calendar year 2025 on that clock.
Usage: win_65_handcheck.py <tables folder>"""
import csv
import datetime as dt
import os
import sys

folder = sys.argv[1]
CASES = [("ERCOT", "ercot_all_hub_prices_history", "ercot_dam", ["HB_HUBAVG"], -6, 22, 6, 100),
         ("CAISO", "iso_hub_prices_history", "caiso_dam", ["TH_SP15_GEN-APND", "TH_NP15_GEN-APND"], -8, 10, 16, 50)]


def rows(name, market, nodes, lo, hi):
    out = {}
    with open(os.path.join(folder, name + ".csv"), encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["market"] == market and r["node"] in nodes and lo <= r["ts_utc"] < hi and r["ts_utc"].endswith(":00:00Z"):
                out.setdefault(r["node"], {}).setdefault(r["ts_utc"], float(r["value"]))
    return out


for grid, hist, market, nodes, offset, start, end, mw in CASES:
    a = dt.datetime(2025, 1, 1) - dt.timedelta(hours=offset)
    b = dt.datetime(2026, 1, 1) - dt.timedelta(hours=offset)
    lo, hi = a.strftime("%Y-%m-%dT%H:%M:%SZ"), b.strftime("%Y-%m-%dT%H:%M:%SZ")
    first, second = rows(hist, market, nodes, lo, hi), rows("iso_dam_hub_prices", market, nodes, lo, hi)
    per = {}
    for node in nodes:
        d = dict(second.get(node, {}))
        d.update(first.get(node, {}))      # the history wins where both hold the hour
        per[node] = d
    common = set.intersection(*(set(d) for d in per.values()))
    s_all = s_win = 0.0
    h_all = h_win = 0
    for t in common:
        price = sum(per[n][t] for n in nodes) / len(nodes)
        local = dt.datetime.strptime(t, "%Y-%m-%dT%H:%M:%SZ") + dt.timedelta(hours=offset)
        inside = (start <= local.hour < end) if start < end else (local.hour >= start or local.hour < end)
        s_all += price
        h_all += 1
        if inside:
            s_win += price
            h_win += 1
    print(f"{grid} {mw} MW, window {start}:00 to {end}:00: window {h_win} hours, USD {mw * s_win:.2f}, {s_win / h_win:.4f} per MWh; "
          f"every hour {h_all} hours, USD {mw * s_all:.2f}, {s_all / h_all:.4f} per MWh; less {s_win / h_win - s_all / h_all:.4f}")
