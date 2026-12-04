# Chain 810 (session 12600): a closer look at three tables for the Research queue (queues, interchange, world coal).
import sys

import pandas as pd

sys.path.insert(0, __file__.replace("\\", "/").rsplit("/", 1)[0])
from wh import table  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)

q, _ = table("interconnection_queue_summary")
q["value"] = pd.to_numeric(q["value"], errors="coerce")
q["year"] = q["ts_utc"].str[:4].astype(int)
print("regions:", sorted({e.split(":")[1] for e in q["entity"].unique()}))
print("types:", sorted({e.split(":")[2] for e in q["entity"].unique()}))
print("x cols:", [c for c in q.columns if c.startswith("x_")])
for var in ("median_years_to_operation", "years_to_operation_n", "on_median_years_to_operation", "on_requests_dated", "total_active_mw", "past_mw_withdrawn_share_pct"):
    s = q[(q["variable"] == var)]
    us = s[s["entity"].str.contains("^queue:(us|all|total)[:_]", regex=True)]
    print(f"\n{var}: {len(s)} rows; regions with it: {sorted({e.split(':')[1] for e in s['entity'].unique()})}")
    pick = s[s["entity"].str.endswith(":all")]
    piv = pick.pivot_table(index="year", columns="entity", values="value")
    print(piv.tail(12).round(2).to_string()[:2500])

i, _ = table("eia930_daily_total_interchange")
i["value"] = pd.to_numeric(i["value"], errors="coerce")
i["year"] = i["ts_utc"].str[:4].astype(int)
regs = ["CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX", "US48"]
r = i[i["entity"].isin(["eia930:" + x for x in regs])]
piv = r.pivot_table(index="year", columns="entity", values="value", aggfunc=["sum", "count"])
print("\ninterchange by region, TWh a year (sum of the daily table):")
print((piv["sum"] / 1e6).round(2).to_string())
print(piv["count"].to_string())

c, _ = table("eia_world_coal_annual")
print("\nworld coal columns:", list(c.columns))
print("variables:", sorted(c["variable"].unique())[:20], "units:", sorted(c["unit"].unique()))
c["value"] = pd.to_numeric(c["value"], errors="coerce")
y = c[(c["ts_utc"].str[:4] == "2024") & (c["variable"] == "consumption")]
print(y.sort_values("value", ascending=False).head(25)[["entity", "variable", "value", "unit"] + [k for k in c.columns if k.startswith("x_")]].to_string())
