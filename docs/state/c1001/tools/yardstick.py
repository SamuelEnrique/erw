"""Energy Research Warehouse (ERW), chain 1001 (session 43000): is the lead's figure high, low or ordinary?

For the region the front page's lead names (California: the balancing authorities EIA puts in it), net imports as a share of demand,
from EIA-930's daily tables: every seven-day run ending on 19 December of an earlier year, and the last 365 days the tables hold.
Reads warehouse/output only and writes site/data/design1001/yardstick.json. Days are Eastern, as the daily tables give them.
A day counts only when every authority's demand is there; a neighbor pair with two reports is taken from the California side.

  python docs/state/c1001/tools/yardstick.py <folder of warehouse/output>
"""
import datetime as dt
import json
import pathlib
import sys

import pandas as pd

OUT, HERE = pathlib.Path(sys.argv[1]), pathlib.Path(__file__).resolve().parents[4]
NAMES = json.loads((HERE / "site/data/eia930_ba_names.json").read_text(encoding="utf-8"))["authorities"]
REGION = {k: v.get("region_code") for k, v in NAMES.items()}
INSIDE = {k for k, v in REGION.items() if v == "CAL"}


def table(name, cols):
    path = OUT / name
    with open(path, encoding="utf-8") as f:
        skip = 0
        while f.readline().startswith("#"):
            skip += 1
    parts = []
    for c in pd.read_csv(path, skiprows=skip, usecols=cols, chunksize=500_000):
        if "x_timezone" in cols:
            c = c[c["x_timezone"] == "Eastern"]
        parts.append(c[c["ba"].astype(str).str.upper().isin(INSIDE)])
    d = pd.concat(parts)
    d["ba"] = d["ba"].str.upper()
    return d


def net_in(d):
    d = d.assign(to=d["x_to_ba"].astype(str).str.upper())
    d = d[~d["to"].isin(INSIDE)]                       # power moved inside California is not an import
    return -d.groupby("ts_utc")["value"].sum()          # EIA: positive is sent out


flow = table("eia930_daily_interchange.csv", ["ts_utc", "value", "ba", "x_to_ba", "x_timezone"])
load = table("eia930_daily_demand.csv", ["ts_utc", "value", "ba", "x_timezone"])
for name, d, key in (("interchange", flow, ["ts_utc", "ba", "x_to_ba"]), ("demand", load, ["ts_utc", "ba"])):
    print(name, len(d), "rows,", int(d.duplicated(key).sum()), "repeated keys")
imports, used, full = net_in(flow), load.groupby("ts_utc")["value"].sum(), load.groupby("ts_utc")["ba"].nunique()
days = pd.DataFrame({"in": imports, "use": used, "n": full}).dropna()
days = days[days["n"] == len(INSIDE)]
days.index = pd.to_datetime(days.index).date
print("days", len(days), days.index.min(), days.index.max())

# the check: the same days from the hourly table, which the map itself is drawn from
hourly = table("eia930_all_interchange.csv", ["ts_utc", "value", "ba", "x_to_ba"])
hourly["ts_utc"] = (pd.to_datetime(hourly["ts_utc"]) - pd.Timedelta(hours=5)).dt.date.astype(str)
h = net_in(hourly)
h.index = pd.to_datetime(h.index).date
both = pd.DataFrame({"daily": days["in"], "hourly": h}).dropna().iloc[1:-1]
if len(both):
    print("check over", len(both), "days", both.index.min(), both.index.max(), "daily over hourly:", round(both["daily"].sum() / both["hourly"].sum(), 4))

week = json.loads((HERE / "site/data/design985/home.json").read_text(encoding="utf-8"))["flows"]["hours"]
end = dt.date.fromisoformat(week[-1][:10])
share = lambda q: round(100 * q["in"].sum() / q["use"].sum(), 2)
weeks = {}
for y in range(days.index.min().year, end.year):
    last = end.replace(year=y)
    q = days.loc[[d for d in days.index if last - dt.timedelta(days=6) <= d <= last]]
    print(y, len(q), share(q) if len(q) else None)
    if len(q) == 7:
        a, z = str(last - dt.timedelta(days=6)), str(last)
        w = flow[(flow["ts_utc"].str[:10] >= a) & (flow["ts_utc"].str[:10] <= z) & ~flow["x_to_ba"].str.upper().isin(INSIDE)]
        by = -w.groupby(w["x_to_ba"].str.upper().map(REGION).fillna("none"))["value"].sum() / 168 / 1000      # GW into California, the week's average
        weeks[y] = {"from": a, "to": z, "share": share(q), "gw": round(q["in"].sum() / 168 / 1000, 2), "by": {k: round(v, 2) for k, v in by.items()}}
        print("  ", weeks[y]["by"], "pairs a day", sorted(int(n) for n in w.groupby("ts_utc").size().unique()))
top = days.index.max()
year = days.loc[[d for d in days.index if top - dt.timedelta(days=364) <= d <= top]]
roll = (days["in"].rolling(7).sum() / days["use"].rolling(7).sum() * 100).loc[[d for d in year.index]]
print("last year of days", len(year), year.index.min(), top, share(year), "weekly range", round(roll.min(), 1), round(roll.max(), 1))
json.dump({"region": "CAL", "tables": ["eia930_daily_interchange", "eia930_daily_demand"], "same_week": weeks,
           "year": {"from": str(year.index.min()), "to": str(top), "days": len(year), "share": share(year)}},
          open(HERE / "site/data/design1001/yardstick.json", "w", encoding="utf-8", newline="\n"), indent=1)
