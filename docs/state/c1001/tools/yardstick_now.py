"""Energy Research Warehouse (ERW), chain 1001 (session 43000): this week counted the way the earlier years are.

The map reads each tie from the authority whose code sorts first (docs/methods/grid_network.md), hour by hour in UTC days. The
earlier years of yardstick.json read California's own reports in Eastern days. To 2024 the two sides agree; from 2025 the Arizona
ties do not (data fault eia930_ciso_ties_disagree), so this counts the lead's week the second way and adds it to yardstick.json
as "this_week". Reads the month's parts of eia930_daily_interchange and eia930_daily_demand from the private archive bucket
(warehouse/archive/archive.py, reads only); the last line of a key wins.

  <repo python> docs/state/c1001/tools/yardstick_now.py <main copy of the repository>
"""
import datetime as dt
import gzip
import io
import json
import pathlib
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(pathlib.Path(sys.argv[1]) / "warehouse/archive"))
import archive  # noqa: E402

NAMES = json.loads((HERE / "site/data/eia930_ba_names.json").read_text(encoding="utf-8"))["authorities"]
REGION = {k: v.get("region_code") for k, v in NAMES.items()}
INSIDE = {k for k, v in REGION.items() if v == "CAL"}
end = json.loads((HERE / "site/data/design985/home.json").read_text(encoding="utf-8"))["flows"]["hours"][-1][:10]
start = str(dt.date.fromisoformat(end) - dt.timedelta(days=6))
bucket = archive.Bucket(True)


def table(name):
    parts = []
    for month in sorted({start[:7], end[:7], str(dt.date.fromisoformat(end) + dt.timedelta(days=5))[:7]}):
        for o in bucket.ls(f"{name}/{month}"):
            parts.append(pd.read_csv(io.BytesIO(gzip.decompress(bucket.get(f"{name}/{month}/{o['name']}"))), dtype=str, keep_default_na=False))
    d = pd.concat(parts).sort_values("_run_id", kind="stable")
    d = d[(d["ts_utc"].str[:10] >= start) & (d["ts_utc"].str[:10] <= end) & (d["x_timezone"] == "Eastern")]
    d = d.groupby(["entity", "ts_utc"], as_index=False).tail(1)
    d = d[(d["_op"] == "upsert") & d["ba"].str.upper().isin(INSIDE)]
    return d.assign(value=d["value"].astype(float))


flow, load = table("eia930_daily_interchange"), table("eia930_daily_demand")
flow = flow[~flow["x_to_ba"].str.upper().isin(INSIDE)]
pairs = flow.groupby("ts_utc").size()
if len(load) != 7 * len(INSIDE) or len(pairs) != 7 or pairs.nunique() != 1:
    raise SystemExit(f"the week is not whole: {len(load)} demand rows of {7 * len(INSIDE)}, pairs a day {pairs.to_dict()}; nothing written")
by = -flow.groupby(flow["x_to_ba"].str.upper().map(REGION))["value"].sum() / 168 / 1000
week = {"from": start, "to": end, "share": round(-100 * flow["value"].sum() / load["value"].sum(), 2),
        "by": {k: round(v, 2) for k, v in by.items()}, "pairs": int(pairs.iloc[0]), "archived_to": flow["_archived_at"].max()}
path = HERE / "site/data/design1001/yardstick.json"
out = json.loads(path.read_text(encoding="utf-8"))
out["this_week"] = week
path.write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")
print(week)
