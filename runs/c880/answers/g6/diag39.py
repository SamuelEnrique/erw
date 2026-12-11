"""Chain 880 g6: why do route 1 (state_generation_mix_monthly) and route 2 (eia_state_generation_monthly) differ for Q39?
Prints, for the given states, each month of the 24: mix wind, mix solar, mix total vs EIA WND, SUN, ALL, and the mix rows' retrieved_at."""
import sys
import pandas as pd

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
STATES = sys.argv[1].split(",")
MONTHS = ["2024-%02d" % m for m in (10, 11, 12)] + ["2025-%02d" % m for m in range(1, 13)] + ["2026-%02d" % m for m in range(1, 10)]


def load(name):
    skip = 0
    with open(OUT + name, encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith("#"):
                break
            skip += 1
    df = pd.read_csv(OUT + name, skiprows=skip, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"], dtype=str)
    df["month"] = df["ts_utc"].str[:7]
    df["value"] = df["value"].astype(float)
    return df[df["month"].isin(MONTHS)]


g = load("state_generation_mix_monthly.csv")
g["st"] = g["entity"].str.split(":").str[1]
r = load("eia_state_generation_monthly.csv")
p = r["entity"].str.split(":")
r["st"] = p.str[2]
r["fuel"] = p.str[3]
for s in STATES:
    print("==", s)
    gs = g[g["st"] == s]
    rs = r[r["st"] == s]
    for m in MONTHS:
        a = gs[gs["month"] == m]
        b = rs[rs["month"] == m]
        w = a[a.variable == "net_generation_wind_mwh"].value.sum()
        so = a[a.variable == "net_generation_solar_mwh"].value.sum()
        t = a.value.sum()
        W = b[b.fuel == "WND"].value.sum()
        S = b[b.fuel == "SUN"].value.sum()
        T = b[b.fuel == "ALL"].value.sum()
        parts = b[~b.fuel.isin(["ALL", "DPV"])].value.sum()
        flag = "" if (abs(w - W) < 1 and abs(so - S) < 1 and abs(t - T) < 1) else "  <-- differs"
        print(m, "mix w %.0f s %.0f tot %.0f | eia WND %.0f SUN %.0f ALL %.0f sumfuels %.0f | mix retrieved %s%s" % (
            w, so, t, W, S, T, parts, ",".join(sorted(set(a.retrieved_at))), flag))
