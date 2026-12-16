"""Chain 910 (session 23205): from iso_hub_prices_history (a CAISO hub's day-ahead rows) and carbon_intensity_hourly (EIA-930's CISO
intensity_demand) alone, a flat load's day-ahead energy cost and tons of CO2 over the hours of a year both hold. The year is tried on UTC and
on California's standard time; the answer's own hour count says which it reads.

    <python> runs/c910/hand_205.py <in folder> <price entity> <YYYY> <MW>
"""
import os
import sys

import pandas as pd

folder, ent, year, mw = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])


def read(name, keep):
    p = os.path.join(folder, name + ".csv")
    skip = sum(1 for line in open(p, encoding="utf-8") if line.startswith("#"))
    parts = [ch[keep(ch)] for ch in pd.read_csv(p, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value"], chunksize=500000)]
    return pd.concat(parts).drop_duplicates("ts_utc").set_index("ts_utc")["value"].astype(float)


price = read("iso_hub_prices_history", lambda c: (c["entity"] == ent) & (c["variable"] == "lmp_dam"))
rate = read("carbon_intensity_hourly", lambda c: (c["entity"] == "eia930:CISO") & (c["variable"] == "intensity_demand"))
both = pd.concat([price.rename("usd"), rate.rename("kg")], axis=1, join="inner")
t = pd.to_datetime(both.index, utc=True)
for label, shift in (("UTC", 0), ("PST", 8)):
    b = both[(t - pd.Timedelta(hours=shift)).year == year]
    print(label, ent, year, "hours", len(b), "MWh", len(b) * mw, "USD", round((b["usd"] * mw).sum(), 2), "t CO2", round((b["kg"] * mw).sum() / 1000, 2),
          "USD per MWh", round(b["usd"].mean(), 4), "kg per MWh", round(b["kg"].mean(), 4))
