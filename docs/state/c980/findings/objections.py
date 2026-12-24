#!/usr/bin/env python3
"""The objections of the fourth marker that need a number of their own.   python objections.py <csv folder>  writes objections.json
bill: use and price per kWh behind the home bill, January to September, in dollars of 2026. windy: the same comparison inside the West, and with other cut-offs.
chips: the 2019 comparison after inflation. california: days of emergency by year. venezuela: months it outsold Saudi Arabia."""
import sys, os, json, pandas as pd
F = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); O = json.load(open(os.path.join(H, "figures.json"), encoding="utf-8"))["figures"]; out = {}
def R(t, c):
    d = pd.read_csv(f"{F}/{t}.csv", skiprows=sum(1 for l in iter_head(t)), usecols=c, dtype={"entity": str}); d["y"] = d.ts_utc.str[:4].astype(int); d["m"] = d.ts_utc.str[5:7].astype(int); return d
def iter_head(t):
    with open(f"{F}/{t}.csv", encoding="utf-8") as h:
        for l in h:
            if not l.startswith("#"): return
            yield l
C = ["entity", "ts_utc", "value"]
s = R("eia_steo_forecasts", C + ["vintage"]); s = s[s.entity == "eia_steo:CICPIUS"]; c = s[s.vintage == s.vintage.max()].set_index(["y", "m"]).value
r = R("eia_retail_sales_monthly", C + ["variable"]); u = r[r.entity.str.contains(":US:RES") & (r.m <= 9) & (r.y >= 2008)].pivot_table(index=["y", "m"], columns="variable", values="value")
e = R("eia_retail_electricity_prices", C); u["p"] = e[e.entity == "eia:retail_price:US:RES"].set_index(["y", "m"]).value; u["real"] = u.p / c.reindex(u.index) * c.loc[2026].loc[1:9].mean() / 10; g = u.groupby("y")
out["bill"] = {"kwh_a_month": (g.retail_sales.sum() / g.customers.sum() * 1000).round(0).to_dict(), "cents_per_kwh_2026_dollars": ((u.real * u.retail_sales).groupby("y").sum() / g.retail_sales.sum()).round(2).to_dict()}
rise = pd.Series(O["windy"]["rise_all_pct"]); q = R("eia_state_generation_monthly", C); k = q.entity.str.split(":"); q["s"] = k.str[2]; q["f"] = k.str[3]
q = q[(q.y == 2025) & q.f.isin(["WND", "SUN", "ALL"]) & q.s.isin(rise.index)].pivot_table(index="s", columns="f", values="value", aggfunc="sum").fillna(0); sh = ((q.WND + q.SUN) / q.ALL).sort_values(ascending=False)
W = "MN IA MO ND SD NE KS OK TX AR LA MT WY CO NM ID UT AZ NV WA OR CA".split(); top = list(sh.index[:10]); assert set(top) <= set(W)
out["windy"] = {"west_of_the_mississippi": {"top_ten_median": round(rise[top].median(), 1), "the_other_twelve_median": round(rise[[x for x in W if x not in top]].median(), 1)}, "medians_by_cut": {n: [round(rise[sh.index[:n]].median(), 1), round(rise[sh.index[n:]].median(), 1)] for n in (5, 8, 10, 12, 15)}}
k = c[c.index.get_level_values(1) <= 8].groupby("y").mean(); ch = O["chips"]; out["chips"] = {"prices_2026_over_2019": round(k[2026] / k[2019], 3), "figures": ch}
i = R("eia_crude_imports_by_country", C); L = i[i.entity.isin(["eia:MCRIMUSSA2", "eia:MCRIMUSVE2"])].pivot_table(index="ts_utc", columns="entity", values="value").dropna(); a = L[L["eia:MCRIMUSVE2"] > L["eia:MCRIMUSSA2"]].index
out["venezuela"] = {"months_ahead": len(a), "of": len(L), "last_before_2026": max(x[:7] for x in a if x < "2026"), "in_2026": [x[:7] for x in a if x >= "2026"]}
out["california"] = O["california"]
json.dump(out, open(os.path.join(H, "objections.json"), "w", encoding="utf-8", newline="\n"), indent=1); print(json.dumps(out)[:4200])
