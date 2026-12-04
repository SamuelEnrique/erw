# Chain 810 (session 12600): a first look at the cached tables for the Research queue. Prints shapes only.
# Usage: python runs/c810/look.py <table> [<column>=<substring> ...]   filters are AND; prints the distinct
# entity, variable, unit sets and a few rows.
import sys

import pandas as pd

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from wh import table  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_colwidth", 60)

name = sys.argv[1]
df, where = table(name)
print(where, len(df), "rows")
for arg in sys.argv[2:]:
    col, sub = arg.split("=", 1)
    df = df[df[col].str.contains(sub, case=False, regex=True)]
print("after filters:", len(df))
for col in ("entity", "variable", "unit", "freq", "geo", "source"):
    if col in df.columns:
        vals = sorted(df[col].unique())
        print(f"{col}: {len(vals)} distinct: {vals[:60]}")
extra = [c for c in df.columns if c not in ("entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "market", "node", "source", "source_url", "retrieved_at", "vintage")]
print("other columns:", extra)
if "ts_utc" in df.columns and len(df):
    print("ts:", df["ts_utc"].min(), "to", df["ts_utc"].max())
print(df.head(6).to_string()[:2500])
if len(df):
    print("retrieved_at:", df["retrieved_at"].min() if "retrieved_at" in df.columns else "", "to", df["retrieved_at"].max() if "retrieved_at" in df.columns else "")
    print("source_url e.g.:", df["source_url"].iloc[0] if "source_url" in df.columns else "")
