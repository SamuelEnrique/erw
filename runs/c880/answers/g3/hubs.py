"""Q28 route 1: wholesale hub day-ahead price, Jan 1 to Sep 30 local time, 2025 and 2026.
ERCOT North Hub: mean of daily day-ahead means (ercot_hub_prices_daily, local Central days).
CAISO SP15: mean of hourly day-ahead prices whose interval starts in Jan 1 to Sep 30 Pacific time (iso_hub_prices_history)."""
import pandas as pd

OUT = r"C:\Users\Shared\Documents\erw\warehouse\output"


def hashlines(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                n += 1
            else:
                break
    return n


p = f"{OUT}\\ercot_hub_prices_daily.csv"
d = pd.read_csv(p, skiprows=hashlines(p), usecols=["entity", "variable", "ts_utc", "value"])
d = d[(d.entity == "ercot:HB_NORTH") & (d.variable == "da_mean")].copy()
d["day"] = pd.to_datetime(d.ts_utc.str[:10])
for y in (2025, 2026):
    w = d[(d.day >= f"{y}-01-01") & (d.day <= f"{y}-09-30")]
    print("ERCOT HB_NORTH da", y, "days", len(w), "mean", round(w.value.mean(), 3))

p = f"{OUT}\\iso_hub_prices_history.csv"
parts = []
for ch in pd.read_csv(p, skiprows=hashlines(p), usecols=["entity", "variable", "ts_utc", "value"], chunksize=500000):
    parts.append(ch[(ch.entity == "caiso:TH_SP15_GEN-APND") & (ch.variable == "lmp_dam")])
c = pd.concat(parts)
c["local"] = pd.to_datetime(c.ts_utc, utc=True).dt.tz_convert("America/Los_Angeles")
c["y"] = c.local.dt.year
c["m"] = c.local.dt.month
print("SP15 dup timestamps:", c.ts_utc.duplicated().sum())
for y in (2025, 2026):
    w = c[(c.y == y) & (c.m <= 9)]
    print("CAISO SP15 da", y, "hours", len(w), "days", w.local.dt.date.nunique(), "mean", round(w.value.mean(), 3))
