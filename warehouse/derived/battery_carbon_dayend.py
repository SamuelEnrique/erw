"""Chain 820, session 15005 (the laptop's row FW21): why the model's 2-hour battery ends its days holding energy, at HB_WEST and HB_HOUSTON (and the hub average).
For each day solved over record 1's twelve months: the energy stored at the day's end (MWh per MW), and which of three
causes it is: backing the upward reserves awarded in the last hour; charge bought at a negative price; or neither.
Run: python warehouse/derived/battery_carbon_dayend.py <repository root> <directory of the tables>. Reads only; writes nothing.
docs/methods/battery_carbon.md, section 1, gives its figures of 10 December 2026."""
import os
import sys

import numpy as np

wt, in_dir = sys.argv[1], sys.argv[2]
for p in ("connectors", "derived"):
    sys.path.insert(0, os.path.join(wt, "warehouse", p))
import battery_dispatch_export as ex  # noqa: E402
import battery_stack as bs  # noqa: E402
import decision_records as dr  # noqa: E402
import iso_prices as ip  # noqa: E402
import price_board as pb  # noqa: E402

ip.OUT_DIR = in_dir
monthly = ex.read_monthly(in_dir)
main = pb.MAIN["ercot"]
dur, strat = dr.BATTERY["dur"], dr.BATTERY["strat"]
l12 = ex.last_twelve(ex.months_of(monthly, f"ercot:{main}", strat, dur))
m = bs.MARKETS["ercot"]
reserve = bs.as_prices(m["as_table"], m["products"])
mk = bs.STRATEGIES[strat]
tz = pb.TZ["ercot"]
eta = float(np.sqrt(bs.RTE))
import pandas as pd  # noqa: E402

for hub in [main] + dr.BATTERY["hubs"]:
    pb.MAIN["ercot"] = hub
    energy, _ = bs.energy_prices("ercot", mk, print)
    days = left_all = 0
    by = {"reserve": [0, 0.0], "negative price": [0, 0.0], "neither": [0, 0.0]}
    neg_hours = neg_charge = 0.0
    a = pd.Timestamp(l12[0] + "-01")
    b = pd.Timestamp(l12[-1] + "-01") + pd.offsets.MonthBegin(1) - pd.Timedelta(days=1)
    for ts in pd.date_range(a, b, freq="D"):
        day = ts.strftime("%Y-%m-%d")
        hrs = bs.day_hours(day, tz)
        prods = [p for p in m["products"] if p["first"] is None or p["first"] <= day]
        pr = [reserve[p["key"]].reindex(hrs) for p in prods]
        ep = energy.reindex(hrs)
        if any(s.isna().any() for s in pr) or ep.isna().any():
            continue
        spec = tuple((p["up"], bs.required_hours(p, day)[0]) for p in prods)
        sol = bs.solve_day(ep.values, [s.values for s in pr], spec, dur)
        days += 1
        c, soc, price = np.asarray(sol["charge"]), np.asarray(sol["soc"]), ep.values
        neg_hours += float((price < 0).sum())
        neg_charge += float(c[price < 0].sum())
        left = max(0.0, float(soc[-1]))
        if left <= 1e-6:
            continue
        left_all += left
        t = len(c) - 1
        need_up = sum(sol["awards"][j][t] * h / eta for j, (up, h) in enumerate(spec) if bs.sides(up)[0])
        charged_neg = float(c[price < 0].sum()) * eta
        k = "reserve" if left <= need_up + 1e-6 else "negative price" if charged_neg >= left - 1e-6 else "neither"
        by[k][0] += 1
        by[k][1] += left
    print(f"{hub}: {days} days solved; {left_all:.2f} MWh per MW left at the days' ends; hours at a negative price {neg_hours:.0f}, "
          f"charged in them {neg_charge:.2f} MWh per MW")
    for k, (n, e) in by.items():
        print(f"   {k}: {n} days, {e:.2f} MWh per MW ({100 * e / left_all if left_all else 0:.1f} percent of the energy left)")
pb.MAIN["ercot"] = main
