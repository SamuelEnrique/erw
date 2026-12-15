"""Reproduces the card's numbers from its CSV (ERW Research, battery_counties). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_battery_counties.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, dtype={"county": str, "asked_county": str})
d["nameplate_mw"] = d["nameplate_mw"].astype(float)
print("state_mw=%.3f" % d["nameplate_mw"].sum())
print("state_generators=%d" % len(d))
print("no_county_generators=%d" % (d["county"] == "").sum())
g = d[d["county"] != ""].groupby("county")["nameplate_mw"].agg(["sum", "count"]).reset_index()
g["neg"] = -g["sum"]
g = g.sort_values(["neg", "county"]).reset_index(drop=True)      # largest first, a tie by the county's name
print("counties=%d" % len(g))
for i in range(min(5, len(g))):
    print("top_%d_county=%s" % (i + 1, g["county"][i]))
    print("top_%d_mw=%.3f" % (i + 1, g["sum"][i]))
    print("top_%d_generators=%d" % (i + 1, g["count"][i]))
asked = d["asked_county"].iloc[0]
if asked:
    at = int(g.index[g["county"] == asked][0])
    print("county_mw=%.3f" % g["sum"][at])
    print("county_generators=%d" % g["count"][at])
    print("county_rank=%d" % (at + 1))
    print("county_share_pct=%.6f" % (g["sum"][at] / d["nameplate_mw"].sum() * 100))
