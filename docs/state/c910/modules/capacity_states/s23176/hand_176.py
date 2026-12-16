"""Chain 910 (session 23176): from eia860m_operating_generators alone, the nameplate MW of one EIA technology whose operating year is a year
named, by state, and the technology's whole operating MW.

    <python> runs/c910/hand_176.py <eia860m_operating_generators.csv> "<EIA technology>" <year>
"""
import sys

import pandas as pd

path, tech, year = sys.argv[1], sys.argv[2], sys.argv[3]
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))      # a "#" inside a row is not a comment
d = pd.read_csv(path, skiprows=skip, dtype=str)
d = d[d["technology"] == tech]
d["mw"] = d["nameplate_mw"].astype(float)
y = d[d["operating_year"].fillna("").str.split(".").str[0] == year]
print(tech, "operating", len(d), round(d["mw"].sum(), 3))
print(year, len(y), round(y["mw"].sum(), 3))
print(y.groupby("state")["mw"].agg(["count", "sum"]).sort_values("sum", ascending=False).round(3).to_string())
