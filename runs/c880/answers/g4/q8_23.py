import pandas as pd
OUT = r"C:\Users\Shared\Documents\erw\warehouse\output\\"
def nhash(p):
    n = 0
    with open(p, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                n += 1
            else:
                break
    return n
frames = []
for t in ("caiso_fuel_supply_history", "caiso_fuel_supply"):
    p = OUT + t + ".csv"
    frames.append(pd.read_csv(p, skiprows=nhash(p), usecols=["variable", "ts_utc", "value"]))
df = pd.concat(frames)
dups = df.duplicated(["variable", "ts_utc"]).sum()
print("duplicate variable-hours across the two tables", dups)
df = df.drop_duplicates(["variable", "ts_utc"], keep="last")
w = df.pivot(index="ts_utc", columns="variable", values="value")
w.index = pd.to_datetime(w.index, utc=True)
print("hours", len(w), "first", w.index.min(), "last", w.index.max())
w["total"] = w.sum(axis=1)  # all 13 columns, batteries net (charging negative), imports net
local = w.index.tz_convert("America/Los_Angeles")
w["day"] = local.date.astype(str)
w["hour_local"] = local.hour

# Q8
for d in ("2025-12-21", "2025-06-21", "2024-12-21", "2024-06-21"):
    x = w[w.day == d]
    s = x.solar_mw.sum(); tot = x.total.sum()
    pos = x.drop(columns=["total", "day", "hour_local"]).clip(lower=0).sum(axis=1).sum()
    print(f"Q8 {d}: hours {len(x)} solar MWh {s:.0f} total(net) MWh {tot:.0f} share {s/tot*100:.2f}% ; share of gross supply (charging and exports left out) {s/pos*100:.2f}% ; peak solar hour MW {x.solar_mw.max():.0f}")

# Q23
ren = ["solar_mw", "wind_mw", "geothermal_mw", "biomass_mw", "biogas_mw", "small_hydro_mw"]
w["ren"] = w[ren].sum(axis=1)
w["ok"] = w.ren >= w.total
days_held = w.groupby("day").size()
print("days with fewer than 23 hours", (days_held < 23).sum())
for y in ("2025", "2026"):
    for end in ("-11-30", "-12-10", "-12-31"):
        m = (w.day >= y + "-01-01") & (w.day <= y + end)
        held = w[m].day.nunique()
        okdays = w[m & w.ok].day.nunique()
        okhours = int((m & w.ok).sum())
        print(f"Q23 {y} 01-01 to {y}{end}: days held {held}, days with >=1 hour renewables>=load {okdays}, hours {okhours}")
okd = w[w.ok].groupby(w[w.ok].day.str[:7]).day.nunique()
print("Q23 qualifying days by month\n", okd.to_string())
print("Q23 first qualifying day ever", w[w.ok].day.min(), " table starts", w.day.min())
by_year = w[w.ok].groupby(w[w.ok].day.str[:4]).day.nunique()
print("by year (whole table)", by_year.to_dict())
print("hours by local hour of day, qualifying\n", w[w.ok].hour_local.value_counts().sort_index().to_dict())
print("max ren/total", (w.ren / w.total).max(), w.loc[(w.ren / w.total).idxmax(), "day"])
