"""Chain 905: for each table named, its header comment's first lines, its columns, and (for a series table) each
variable with its entities, unit, span and row count. Read only, no model call.

Usage: python runs/c905/table_vars.py TABLE_DIR table [table ...]
"""
import os
import sys

import pandas as pd

table_dir = sys.argv[1]
for t in sys.argv[2:]:
    path = os.path.join(table_dir, t + ".csv")
    print("=" * 20, t)
    if not os.path.exists(path):
        print("  not on this machine")
        continue
    head = []
    with open(path, encoding="utf-8") as f:
        for ln in f:
            if not ln.startswith("#"):
                break
            head.append(ln.rstrip())
    for ln in head[:6]:
        print("  " + ln[:220])
    df = pd.read_csv(path, skiprows=len(head), dtype=str, keep_default_na=False)
    print("  columns:", ", ".join(df.columns)[:400], "| rows", len(df))
    if {"entity", "variable", "ts_utc", "value"} <= set(df.columns):
        keys = ["variable"] + (["unit"] if "unit" in df.columns else [])
        g = df.groupby(keys).agg(ents=("entity", "nunique"), e1=("entity", "first"), lo=("ts_utc", "min"), hi=("ts_utc", "max"), n=("value", "size"))
        for k, r in g.head(60).iterrows():
            print(f"   {k} | {r.ents} entities (e.g. {r.e1}) | {r.lo[:10]} to {r.hi[:10]} | {r.n}")
    else:
        print("  first row:", dict(list(df.iloc[0].items())[:14]) if len(df) else "none")
