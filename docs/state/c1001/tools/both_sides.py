"""Energy Research Warehouse (ERW), chain 1001 (session 43505): what each side of a border between regions reports for the grid page's week.

The map reads each tie from one side. Where the two sides disagree the page gives both, so this adds up every pair of regions from each
side's own daily reports, in Eastern days, and writes site/data/design1001/both.json: {pair: [a's report, b's report]}, GW from a to b, only
where both sides hold all seven days of every tie they list. Reads the month's parts of eia930_daily_interchange from the private archive
bucket (warehouse/archive/archive.py, reads only); the last line of a key wins.

  <repo python> docs/state/c1001/tools/both_sides.py <main copy of the repository>
"""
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
days = json.loads((HERE / "site/data/design1001/grid.json").read_text(encoding="utf-8"))["days"]
start, end = days["from"], days["to"]
bucket, parts = archive.Bucket(True), []
for o in bucket.ls(f"eia930_daily_interchange/{end[:7]}"):
    parts.append(pd.read_csv(io.BytesIO(gzip.decompress(bucket.get(f"eia930_daily_interchange/{end[:7]}/{o['name']}"))), dtype=str, keep_default_na=False))
if start[:7] != end[:7]:
    raise SystemExit("the week spans two months: read both")
d = pd.concat(parts).sort_values("_run_id", kind="stable")
d = d[(d["ts_utc"].str[:10] >= start) & (d["ts_utc"].str[:10] <= end) & (d["x_timezone"] == "Eastern")]
d = d.groupby(["entity", "ts_utc"], as_index=False).tail(1)
d = d[d["_op"] == "upsert"]
d = d.assign(value=d["value"].astype(float), a=d["ba"].str.upper().map(REGION), b=d["x_to_ba"].str.upper().map(REGION))
d = d[d["a"].notna() & d["b"].notna() & (d["a"] != d["b"])]
side = {}
for (a, b), g in d.groupby(["a", "b"]):
    ties = g.groupby("entity").size()
    if (ties == 7).all():
        side[a, b] = g["value"].sum() / 168 / 1000
out = {f"{a}-{b}": [round(v, 2), round(-side[b, a], 2)] for (a, b), v in sorted(side.items()) if a < b and (b, a) in side}
if not out:
    raise SystemExit("no border holds the whole week from both sides; nothing written")
path = HERE / "site/data/design1001/both.json"
path.write_text(json.dumps({"from": start, "to": end, "archived_to": d["_archived_at"].max(), "pairs": out}, indent=1) + "\n", encoding="utf-8", newline="\n")
print(out)
