"""Q25 and Q26: ERCOT real-time hub prices, 2026 and 2025, 1 Jan to 10 Dec (Central operating days).
Reads ercot_all_hub_prices_history.csv read-only, columns needed only."""
import pandas as pd

P = r"C:\Users\Shared\Documents\erw\warehouse\output\ercot_all_hub_prices_history.csv"
skip = 0
with open(P, encoding="utf-8") as f:
    for line in f:
        if line.startswith("#"):
            skip += 1
        else:
            break
cols = ["entity", "ts_utc", "value", "market", "year"]
parts = []
for ch in pd.read_csv(P, skiprows=skip, usecols=cols, chunksize=500_000, dtype={"year": "Int64"}):
    ch = ch[(ch["market"] == "ercot_rtm") | (ch["market"] == "ercot_dam")]
    parts.append(ch)
df = pd.concat(parts)
df["ts"] = pd.to_datetime(df["ts_utc"], utc=True)
df["local"] = df["ts"].dt.tz_convert("America/Chicago")
df["lday"] = df["local"].dt.date
df["ly"] = df["local"].dt.year
df["md"] = df["local"].dt.strftime("%m-%d")

rt = df[df["market"] == "ercot_rtm"]
print("RT newest local day held:", rt["lday"].max())
print("RT intervals per hub in 2026:", rt[rt.ly == 2026].groupby("entity").size().to_dict())

span = rt[(rt["md"] <= "12-10")]
for yr in (2025, 2026):
    s = span[span.ly == yr]
    print(f"\n{yr} 1 Jan to 10 Dec, intervals per hub:", s.groupby("entity").size().to_dict())
    le0 = s[s.value <= 0].groupby("entity").size() / 4
    lt0 = s[s.value < 0].groupby("entity").size() / 4
    print(f"{yr} hours at or below zero (intervals/4):", le0.to_dict())
    print(f"{yr} hours strictly below zero (intervals/4):", lt0.to_dict())

# whole years for context, every year held
print("\nWhole-year hours at or below zero, HB_NORTH and HB_WEST, every year held:")
for e in ("ercot:HB_NORTH", "ercot:HB_WEST"):
    s = span[span.entity == e]
    print(e, "(1 Jan to 10 Dec each year):", (s[s.value <= 0].groupby("ly").size() / 4).to_dict())

# Q26: highest price in 2026, RT and DA, every hub; and against every year held
for mk in ("ercot_rtm", "ercot_dam"):
    m = df[(df.market == mk) & (df.ly == 2026)]
    r = m.loc[m.value.idxmax()]
    print(f"\nQ26 {mk} 2026 max: {r.entity} {r.value} at {r.ts_utc} UTC = {r.local} Central")
    top = m.sort_values("value", ascending=False).head(8)
    print(top[["entity", "ts_utc", "value"]].to_string())
    allm = df[df.market == mk]
    by = allm.groupby("ly")["value"].max()
    print(f"{mk} max by local year:", by.to_dict())
    r2 = allm.loc[allm.value.idxmax()]
    print(f"{mk} max in whole table: {r2.entity} {r2.value} at {r2.ts_utc}; table from {allm.ts.min()}")
