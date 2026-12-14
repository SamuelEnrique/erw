"""Builder 2 (session 23011): look at the three tables (read-only). Prints; writes nothing."""
import csv
import collections
import sys

IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"


def rows(table):
    with open(IN + "\\" + table + ".csv", encoding="utf-8", newline="") as f:
        data = (ln for ln in f if not ln.startswith("#"))
        yield from csv.DictReader(data)


what = sys.argv[1]
if what == "stack":
    ent = collections.Counter()
    last = {}
    for r in rows("battery_stack_monthly"):
        ent[(r["entity"], r["market"], r["x_strategy"], r["x_duration_hours"])] += 1
        if r["x_duration_hours"] == "2" and r["x_metric"] in ("revenue_total_usd_per_mw", "days_held", "days_in_month", "days_left_out", "revenue_energy_usd_per_mw", "revenue_ancillary_usd_per_mw") and r["ts_utc"] >= "2025-09":
            last[(r["entity"], r["x_strategy"], r["ts_utc"][:7], r["x_metric"])] = (r["value"], r["retrieved_at"], r["unit"])
    for k in sorted(ent):
        print(k, ent[k])
    for k in sorted(last):
        print(k, last[k])
elif what == "as":
    c = collections.Counter()
    ent = collections.Counter()
    short = []
    for r in rows("ercot_as_prices_daily"):
        ent[(r["entity"], r["variable"], r["unit"], r["market"])] += 1
        if r["variable"] == "mcpc_dam_mean":
            c[(r["entity"], r["ts_utc"][:4])] += 1
    for k in sorted(ent):
        print(k, ent[k])
    for k in sorted(c):
        print(k, c[k])
elif what == "build":
    ent = collections.Counter()
    dec = {}
    for r in rows("storage_buildout_monthly"):
        ent[r["entity"]] += 1
        if r["variable"] in ("battery_operating_mw", "battery_operating_mwh", "battery_operating_units") and (r["ts_utc"][5:7] == "12" or r["ts_utc"][:7] == "2026-10") and r["ts_utc"] >= "2019":
            dec[(r["entity"], r["variable"], r["ts_utc"][:7])] = (r["value"], r["unit"], r["retrieved_at"], r["geo"])
    for k in sorted(ent):
        print(k, ent[k])
    for k in sorted(dec):
        print(k, dec[k])
