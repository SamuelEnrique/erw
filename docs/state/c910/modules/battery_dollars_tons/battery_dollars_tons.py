"""Reproduces the card's numbers from its CSV (ERW Research, battery_dollars_tons). Python 3, pandas.

One row a grid, a measure and a month. measure usd: value is the model's revenue, USD per MW. measure co2_average and co2_marginal: the
battery's kg of CO2 discharged, charged and left stored at each day's end, per MW; t avoided = (discharged - charged + left) / 1000,
positive avoided, negative added.
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_battery_dollars_tons.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype={"month": str})
months = sorted(d["month"].unique())
print("grids=%d" % d["grid"].nunique())
print("months=%d" % len(months))
print("first_month=%s" % months[0])
print("last_month=%s" % months[-1])
print("duration_hours=%d" % d["duration_hours"].iloc[0])
print("strategy=%s" % d["strategy"].iloc[0])
usd, t, tm = {}, {}, {}
for g in sorted(d["grid"].unique()):
    x = d[d["grid"] == g]
    k = g.lower()
    u = x[x["measure"] == "usd"]
    usd[g] = u["value"].sum()
    print("%s_usd_per_mw=%.4f" % (k, usd[g]))
    print("%s_usd_energy_per_mw=%.4f" % (k, u["energy_usd_per_mw"].fillna(0).sum()))
    print("%s_usd_ancillary_per_mw=%.4f" % (k, u["ancillary_usd_per_mw"].fillna(0).sum()))
    print("%s_days_held=%d" % (k, u["days"].sum()))
    print("%s_days_in_months=%d" % (k, u["days_in_month"].sum()))
    counted = False
    for measure, tag, keep in (("co2_average", "", t), ("co2_marginal", "_marginal", tm)):
        c = x[x["measure"] == measure]
        if not len(c):
            continue
        kd, kc, kl = c["kg_discharged_per_mw"].sum(), c["kg_charged_per_mw"].sum(), c["kg_left_per_mw"].sum()
        keep[g] = (kd - kc + kl) / 1000
        print("%s_t_avoided%s_per_mw=%.4f" % (k, tag, keep[g]))
        print("%s_t_discharged%s_per_mw=%.4f" % (k, tag, kd / 1000))
        print("%s_t_charged%s_per_mw=%.4f" % (k, tag, kc / 1000))
        print("%s_t_left%s_per_mw=%.4f" % (k, tag, kl / 1000))
        if not counted:
            counted = True
            print("%s_days_carbon=%d" % (k, c["days"].sum()))
            print("%s_days_solved=%d" % (k, c["days_solved"].sum()))
            print("%s_days_out=%d" % (k, c["days_solved"].sum() - c["days"].sum()))
            print("%s_mwh_charged_per_mw=%.4f" % (k, c["mwh_charged_per_mw"].sum()))
            print("%s_mwh_discharged_per_mw=%.4f" % (k, c["mwh_discharged_per_mw"].sum()))
    if g in t and g in tm:
        print("%s_t_marginal_less_average_per_mw=%.4f" % (k, round(tm[g], 4) - round(t[g], 4)))
if len(usd) > 1:
    usd = {g: round(v, 4) for g, v in usd.items()}
    print("highest_usd_grid=%s" % max(usd, key=usd.get))
    print("lowest_usd_grid=%s" % min(usd, key=usd.get))
    print("usd_apart_per_mw=%.4f" % (max(usd.values()) - min(usd.values())))
    for keep, tag in ((t, ""), (tm, "_marginal")):
        if len(keep) > 1:
            keep = {g: round(v, 4) for g, v in keep.items()}
            print("highest_t%s_grid=%s" % (tag, max(keep, key=keep.get)))
            print("lowest_t%s_grid=%s" % (tag, min(keep, key=keep.get)))
            print("t_apart%s_per_mw=%.4f" % (tag, max(keep.values()) - min(keep.values())))
