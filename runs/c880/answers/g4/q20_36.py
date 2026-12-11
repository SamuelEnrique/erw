import pandas as pd
P = r"C:\Users\Shared\Documents\erw\warehouse\output\state_generation_mix_monthly.csv"
def nhash(p):
    n = 0
    with open(p, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                n += 1
            else:
                break
    return n
df = pd.read_csv(P, skiprows=nhash(P), usecols=["entity", "variable", "ts_utc", "value"])
us = df[df.entity == "eia:US"].copy()
us["y"] = us.ts_utc.str[:4].astype(int)
us["m"] = us.ts_utc.str[5:7].astype(int)
print("newest US month", us.ts_utc.max())
for y in (2025, 2026):
    print(y, "months held", sorted(us[us.y == y].m.unique()))
sub = us[us.y.isin([2025, 2026]) & (us.m <= 9)]
t = sub.pivot_table(index="variable", columns="y", values="value", aggfunc="sum")
tot = t.sum()
print(t)
print("total MWh", tot)
sh = t / tot * 100
print("shares pct\n", sh.round(2))
cf = ["net_generation_nuclear_mwh", "net_generation_hydro_mwh", "net_generation_wind_mwh", "net_generation_solar_mwh"]
print("carbon-free share pct", (t.loc[cf].sum() / tot * 100).round(2))
print("carbon-free MWh", t.loc[cf].sum())
# full-year history of coal share, Jan-Sep each year, for context
h = us[us.m <= 9].pivot_table(index="y", columns="variable", values="value", aggfunc="sum")
h = h[h.index >= 2015]
print("Jan-Sep coal share by year", (h["net_generation_coal_mwh"] / h.sum(axis=1) * 100).round(2).to_dict())
print("Jan-Sep carbon-free share by year", (h[cf].sum(axis=1) / h.sum(axis=1) * 100).round(2).to_dict())
