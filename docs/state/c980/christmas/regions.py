#!/usr/bin/env python3
"""Chain 980 part A: the thirteen EIA-930 regions, hourly demand on each region's own clock, 2019 to 2025.

Input: the demand_mw rows of eia930_ba_demand_hourly (cut to ba,region,ts,value,basis,reported by a one-pass filter).
eia930_region_hourly is not used: it writes a region's demand only when every authority of the region has a value, and
generation-only authorities never have one, so CAR, NW, SE and SW are absent and MIDW nearly so.
Here a region-hour is the sum of the authorities that report demand; an authority missing an hour that it reports on
other hours of the same year is counted, never filled.
"""
import sys
import numpy as np, pandas as pd

TZ = {"CAL": "America/Los_Angeles", "NW": "America/Los_Angeles", "SW": "America/Phoenix", "TEX": "America/Chicago",
      "CENT": "America/Chicago", "MIDW": "America/Chicago", "TEN": "America/Chicago", "SE": "America/Chicago",
      "MIDA": "America/New_York", "CAR": "America/New_York", "FLA": "America/New_York", "NY": "America/New_York",
      "NE": "America/New_York"}  # EIA's own time zone for each region

def load(path):
    d = pd.read_csv(path)
    d = d[d.region.isin(TZ)]
    d["ts"] = pd.to_datetime(d.ts, format="%Y-%m-%dT%H", utc=True)
    w = d.pivot(index="ts", columns="ba", values="value")
    reg = d.groupby("ba").region.agg(lambda s: s.iloc[-1]).to_dict()
    return w, reg

def regional(w, reg):
    """{region: Series on local time}, and the count of authority-hours missing among those active in the year"""
    out, miss = {}, {}
    for r, tz in TZ.items():
        cols = [b for b in w.columns if reg[b] == r]
        x = w[cols]
        out[r] = x.sum(axis=1, min_count=1)
        act = x.groupby(x.index.year).transform(lambda s: s.notna().mean() > 0.5)
        miss[r] = ((x.isna()) & act).sum(axis=1)
        out[r].index = out[r].index.tz_convert(tz); miss[r].index = miss[r].index.tz_convert(tz)
    return out, miss
