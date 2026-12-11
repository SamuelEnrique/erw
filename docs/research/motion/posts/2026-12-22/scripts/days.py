"""Lower 48 electricity use hour by hour (Eastern), Thanksgiving 2025 and Christmas 2025, route 1 (pandas).

Input: chain 850's grep extract of eia930_ba_demand_hourly (demand_mw, November and December), read only:
  C:/Users/Shared/Documents/erw-w3/runs/c850/answers/g2/ba_novdec.csv
Cleaning, chain 850's rule (Q7): drop a value <= 0 or > 250,000 MW, or outside a fifth to three times the
authority's own November-December median. A day's sum uses only the authorities with all 24 hours that day.
usage: python days.py <out.csv>
"""
import sys
import pandas as pd

SRC = "C:/Users/Shared/Documents/erw-w3/runs/c850/answers/g2/ba_novdec.csv"
DAYS = {"thanksgiving_2025": "2025-11-27", "christmas_2025": "2025-12-25", "thanksgiving_2024": "2024-11-28", "christmas_2024": "2024-12-25"}
h = pd.read_csv(SRC, usecols=["entity", "ts_utc", "value"])
h["ts"] = pd.to_datetime(h["ts_utc"], utc=True)
h["ba"] = h["entity"].str.replace("eia930:", "", regex=False)
med = h.groupby("ba")["value"].transform("median")
bad = (h["value"] <= 0) | (h["value"] > 250000) | (h["value"] > 3 * med) | (h["value"] < med / 5)
print("rows", len(h), "removed", int(bad.sum()))
h = h[~bad]
out = []
for name, d in DAYS.items():
    lo = pd.Timestamp(d, tz="America/New_York").tz_convert("UTC")
    hi = lo + pd.Timedelta(hours=24)
    w = h[(h.ts >= lo) & (h.ts < hi)].copy()
    cnt = w.groupby("ba").size()
    full = cnt[cnt == 24].index
    w = w[w.ba.isin(full)]
    w["hour"] = w.ts.dt.tz_convert("America/New_York").dt.hour
    s = w.groupby("hour")["value"].sum()
    pk = int(s.idxmax())
    print(name, "authorities", len(full), "left out", sorted(set(cnt.index) - set(full)), "peak hour", pk, int(s.max()), "noon", int(s[12]), "day MWh", int(s.sum()))
    for hr, v in s.items():
        out.append((name, int(hr), int(v), len(full)))
pd.DataFrame(out, columns=["day", "hour_eastern", "mw", "authorities"]).to_csv(sys.argv[1], index=False)
