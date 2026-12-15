"""Chain 900 (session 21034): row C910-17's marginal answer counted by hand, apart from the answer's own code.

A flat 100 MW load in 2025, ERCOT and CAISO: tons of CO2 at the average rate (carbon_intensity_hourly, intensity_demand)
and at EPA AVERT's marginal rate (epa_avert_marginal_co2_hourly: the mean of 2023's hours with the same month and local
standard hour, UTC-6 Texas, UTC-8 California). Plain pandas, no import of warehouse/analysis/research.

    .venv/Scripts/python.exe runs/c900/marg_hand.py C:/Users/Shared/Documents/erw/warehouse/output
"""
import sys

import pandas as pd

d = sys.argv[1]


def header_lines(path):
    """The count of the provenance lines before the column names (pandas comment= would cut rows holding '#')."""
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                return n
            n += 1
    return n


ci = pd.read_csv(f"{d}/carbon_intensity_hourly.csv", skiprows=header_lines(f"{d}/carbon_intensity_hourly.csv"), dtype=str,
                 usecols=["entity", "variable", "ts_utc", "value"], low_memory=False)
ci = ci[~ci["entity"].astype(str).str.startswith("#")]
ci = ci[(ci["variable"] == "intensity_demand") & ci["entity"].isin(["eia930:ERCO", "eia930:CISO"]) & ci["value"].notna() & (ci["value"] != "")]
ci = ci[ci["ts_utc"].str.startswith("2025")]
ci["value"] = ci["value"].astype(float)
w = ci.pivot_table(index="ts_utc", columns="entity", values="value", aggfunc="first").dropna()
print("hours both grids hold in 2025:", len(w))

m = pd.read_csv(f"{d}/epa_avert_marginal_co2_hourly.csv", skiprows=header_lines(f"{d}/epa_avert_marginal_co2_hourly.csv"), dtype=str, usecols=["entity", "variable", "ts_utc", "value"])
m = m[~m["entity"].astype(str).str.startswith("#")]
m = m[m["variable"] == "co2_rate_marginal"]
m["value"] = m["value"].astype(float)
t = pd.to_datetime(m["ts_utc"], utc=True)
off = m["entity"].map({"avert:texas": -6, "avert:california": -8})
loc = t + pd.to_timedelta(off, unit="h")
m["month"], m["hour"] = loc.dt.month, loc.dt.hour
prof = m.groupby(["entity", "month", "hour"])["value"].mean()
print("profile cells:", prof.groupby(level=0).size().to_dict())

ts = pd.to_datetime(pd.Series(w.index), utc=True)
for ba, region, o in (("eia930:ERCO", "avert:texas", -6), ("eia930:CISO", "avert:california", -8)):
    avg_t = (100 * w[ba]).sum() / 1000
    lt = ts + pd.Timedelta(hours=o)
    rates = [prof[(region, a, b)] for a, b in zip(lt.dt.month, lt.dt.hour)]
    marg_t = 100 * sum(rates) / 1000
    print(f"{ba}: average {avg_t:,.3f} t ({avg_t * 1000 / (100 * len(w)):.4f} kg/MWh); marginal {marg_t:,.3f} t ({marg_t * 1000 / (100 * len(w)):.4f} kg/MWh)")
