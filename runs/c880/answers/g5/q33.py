"""Q33: Dominion Virginia Power zone (EIA-930 sub-region PJM:DOM) demand, same span each year.
Input: dom_rows.csv, the PJM:DOM rows grepped from the year files and the live file (entity,variable,ts_utc,value,file)."""
import pandas as pd

d = pd.read_csv(r"C:\Users\Shared\Documents\erw-w3\runs\c880\answers\g5\dom_rows.csv",
                names=["entity", "variable", "ts_utc", "value", "file"])
print("rows read:", len(d))
# the live file and the 2026 year file overlap from 2026-09-12: compare, then keep one row per hour
d["ts"] = pd.to_datetime(d["ts_utc"], utc=True)
dup = d[d.duplicated("ts", keep=False)]
if len(dup):
    piv = dup.pivot_table(index="ts", columns="file", values="value")
    print("overlap hours:", len(piv), "hours where the two files differ:", int((piv.nunique(axis=1) > 1).sum()))
    print(piv[piv.nunique(axis=1) > 1].head(10).to_string())
d = d.sort_values(["ts", "file"]).drop_duplicates("ts", keep="last")  # keep live file's row where both

# cleaning rule: no value at or below 0 and none above 40,000 MW (the zone's peak is ~ 20-25 GW)
bad = d[(d.value <= 0) | (d.value > 40000)]
print("rows removed by cleaning rule:", len(bad))
print(bad.head().to_string())
d = d[~d.index.isin(bad.index)]
d["y"] = d.ts.dt.year
d["m"] = d.ts.dt.month

def span(yr, m_end):
    s = d[(d.y == yr) & (d.m <= m_end)]
    return len(s), s.value.sum(), s.value.mean()

for m_end, label in ((11, "Jan-Nov"), (10, "Jan-Oct")):
    print(f"\n{label} each year (UTC hours): hours held, MWh sum, mean MW")
    for yr in range(2020, 2027):
        n, tot, mean = span(yr, m_end)
        print(yr, n, round(tot), round(mean, 1))

print("\nWhole years: hours, MWh, mean MW")
for yr in range(2020, 2026):
    s = d[d.y == yr]
    print(yr, len(s), round(s.value.sum()), round(s.value.mean(), 1))

# missing hours in Jan-Nov of 2021 and 2026
for yr in (2021, 2026):
    full = pd.date_range(f"{yr}-01-01", f"{yr}-12-01", freq="h", tz="UTC", inclusive="left")
    have = set(d[(d.y == yr) & (d.m <= 11)].ts)
    miss = [t for t in full if t not in have]
    print(yr, "Jan-Nov hours expected", len(full), "missing", len(miss), miss[:5])
print("newest hour held:", d.ts.max())
