"""Chain 880 part B, group g2: fuel price questions (Q5, Q6, Q7, Q11, Q12, Q21, Q22, Q29).
Read only. Route 1 (pandas). Route 2 is done separately by awk on the raw rows."""
import pandas as pd

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"


def load(name, usecols=("entity", "variable", "ts_utc", "value", "unit")):
    path = OUT + name + ".csv"
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                n += 1
            else:
                break
    df = pd.read_csv(path, skiprows=n, usecols=list(usecols))
    df["ts"] = pd.to_datetime(df["ts_utc"]).dt.tz_localize(None)
    print(f"[{name}] header lines skipped: {n}; rows {len(df)}")
    return df


def nearest(s, when):
    """the reading whose date is nearest to `when` (s indexed by date)"""
    i = (s.index - pd.Timestamp(when)).to_series().abs().values.argmin()
    return s.index[i], s.iloc[i]


fuel = load("eia_retail_fuel_prices")
reg = fuel[fuel.entity == "eia:EMM_EPMR_PTE_NUS_DPG"].set_index("ts")["value"].sort_index()
print("regular: first", reg.index[0].date(), "last", reg.index[-1].date(), "n", len(reg), "unit", fuel[fuel.entity == "eia:EMM_EPMR_PTE_NUS_DPG"].unit.unique())
gaps = reg.index.to_series().diff().dt.days.value_counts()
print("gaps between readings (days: count):", dict(gaps))
print("last 14 weeks of regular:")
print(reg.tail(14).to_string())

# Q5
newest = reg.index[-1]
d25, v25 = nearest(reg, newest - pd.Timedelta(days=364))
v26 = reg.iloc[-1]
print("\nQ5: newest", newest.date(), v26, "x15 =", round(15 * v26, 2), "| 2025 week", d25.date(), v25, "x15 =", round(15 * v25, 2),
      "| diff", round(15 * (v26 - v25), 2), "pct", round(100 * (v26 / v25 - 1), 1))

# Q6: reading nearest 7 December (the newest week's calendar date) in each year 2019 to 2026
print("\nQ6: reading nearest", newest.strftime("%d %b"), "each year")
for y in range(1990, 2027):
    try:
        d, v = nearest(reg[str(y)], pd.Timestamp(y, newest.month, newest.day))
        tag = "  <==" if y >= 2019 else ""
        print(y, d.date(), v, tag)
    except Exception as e:
        print(y, "none", e)

# Q21: first N weekly readings of 2026 and 2025, N = number held in 2026
r26 = reg["2026"]
n = len(r26)
r25 = reg["2025"].iloc[:n]
print(f"\nQ21: 2026 weeks {r26.index[0].date()}..{r26.index[-1].date()} n={n} mean={r26.mean():.4f}")
print(f"     2025 weeks {r25.index[0].date()}..{r25.index[-1].date()} n={len(r25)} mean={r25.mean():.4f}")
print(f"     diff {r26.mean()-r25.mean():.4f}  pct {100*(r26.mean()/r25.mean()-1):.2f}  sum26 {r26.sum():.3f} sum25 {r25.sum():.3f}")
print("     full year 2025 mean", round(reg['2025'].mean(), 4), "n", len(reg['2025']))
for y in range(2019, 2027):
    ry = reg[str(y)].iloc[:n]
    print("     first", n, "weeks of", y, round(ry.mean(), 4), ry.index[-1].date())

# Q29: four-week change, readings exactly 28 days apart
r = reg.to_frame("v")
r["prev_date"] = r.index - pd.Timedelta(days=28)
r["prev"] = reg.reindex(r["prev_date"]).values
r["chg"] = r["v"] / r["prev"] - 1
print("\nQ29: weeks with a 4-week comparison:", r["chg"].notna().sum(), "of", len(r))
print("autumn 2026 four-week changes:")
print(r.loc["2026-09-01":, ["v", "prev", "chg"]].to_string())
worst26 = r.loc["2026", "chg"].min()
print("worst four-week change in 2026:", round(100 * worst26, 2), "at", r.loc["2026", "chg"].idxmin().date())
for thr in (-0.16, -0.15, round(worst26 - 1e-9, 6)):
    hit = r[r["chg"] <= thr]
    # group consecutive weeks into episodes
    ep = (hit.index.to_series().diff().dt.days != 7).cumsum()
    print(f"\n threshold {100*thr:.2f}%: {len(hit)} weeks, {ep.nunique() if len(hit) else 0} episodes")
    for k, g in hit.groupby(ep.values):
        w = g["chg"].idxmin()
        print(f"   {g.index[0].date()} to {g.index[-1].date()} ({len(g)} wk); deepest {100*g['chg'].min():.1f}% week {w.date()} from {g.loc[w,'prev']} to {g.loc[w,'v']}")

# Henry Hub, Q12 and Q22
spot = load("eia_fuel_spot_prices")
hh = spot[spot.entity == "eia:henry_hub"].set_index("ts")["value"].sort_index()
print("\nhenry hub: first", hh.index[0].date(), "last", hh.index[-1].date(), "unit", spot[spot.entity == "eia:henry_hub"].unit.unique())
print(hh.tail(12).to_string())
last = hh.index[-1]
for y in (2026, 2025, 2024):
    s = hh[(hh.index >= pd.Timestamp(y, 12, 1)) & (hh.index <= pd.Timestamp(y, 12, last.day))]
    print(f"Q12 {y}: 1-{last.day} Dec, {len(s)} days, mean {s.mean():.4f}, sum {s.sum():.3f}; values {list(s.values)}")
for y in range(2019, 2027):
    s = hh[(hh.index >= pd.Timestamp(y, 1, 1)) & (hh.index <= pd.Timestamp(y, last.month, last.day))]
    print(f"Q22 {y}: 1 Jan-{last.day} Dec, {len(s)} days, mean {s.mean():.4f}, sum {s.sum():.3f}")
print("full-year 2025 mean", round(hh["2025"].mean(), 4), len(hh["2025"]))
neg = hh[hh <= 0]
print("non-positive Henry Hub days in 2025-2026:", neg["2025":].to_dict())

# Q7: US residential electricity price
el = load("eia_retail_electricity_prices")
us = el[el.entity == "eia:retail_price:US:RES"].set_index("ts")["value"].sort_index()
print("\nUS residential: unit", el[el.entity == "eia:retail_price:US:RES"].unit.unique())
print(us.tail(15).to_string())

# Q11: heating oil, New England residential
hf = load("eia_heating_fuel_prices_weekly", usecols=("entity", "variable", "ts_utc", "value", "unit", "node"))
ne = hf[hf.entity == "eia_heating_price:W_EPD2F_PRS_R1X_DPG"].set_index("ts")["value"].sort_index()
print("\nNew England heating oil residential: node", hf[hf.entity == "eia_heating_price:W_EPD2F_PRS_R1X_DPG"].node.unique())
print(ne["2025-09-01":].to_string())
print("newest", ne.index[-1].date())
d, v = nearest(ne, ne.index[-1] - pd.Timedelta(days=364))
print("same week 2025:", d.date(), v)
