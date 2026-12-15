"""Chain 910 (session 23148): per year (UTC), the hours eia930_all_generation holds for ERCO's solar, wind and total net generation."""
import sys

import pandas as pd

d = pd.read_csv(sys.argv[1], comment="#", usecols=["entity", "variable", "ts_utc", "value"], dtype=str)
d = d[(d["entity"] == "eia930:ERCO") & d["variable"].isin(["net_generation_solar_mw", "net_generation_wind_mw", "net_generation_mw"])]
d["y"] = d["ts_utc"].str[:4]
print(d.groupby(["variable", "y"])["ts_utc"].agg(["count", "min", "max"]).to_string())
