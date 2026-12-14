"""Chain 900, part D (session 21013): SPP's wind curtailment against its market monitor, year by year.

Reads spp_curtailment_daily (warehouse/output) and, when given, one of SPP's monthly VER files saved by hand
(runs/c900/spp_raw/m202503.csv on the data machine only, never in the repository: SPP's terms are on the license
record as needing written permission; requested once on 14 December 2026 from
https://portal.spp.org/file-browser-api/download/ver-curtailments?path=/2025/03/VER-Curtailments-MONTHLY-202503.csv),
and prints: the yearly average MW of redispatch and manual curtailment and of "curtailed for energy", beside the market
monitor's figures (SPP MMU, State of the Market 2025, runs/c601/spp_mmu_2025.txt, the text of the PDF saved in
runs/license_reads/c601/); and the March 2025 monthly file against the table, day by day. No request is made.

    python runs/c900/spp_gap.py --root C:/Users/Shared/Documents/erw
"""
import argparse
import calendar
import os

import pandas as pd

# The monitor's figures, as its report prints them (State of the Market 2025; printed page = PDF page less 12)
MONITOR = {2019: (137, "p. 54: 'increased substantially from 137 MW'"),
           2024: (1483, "p. 54: 'to 1,483 MW'"),
           2025: (1382, "p. 54: 'falling to 1,382 MW from 1,483 MW in 2024'")}
MONITOR_2025_OTHER = "p. 82: 'Curtailments average just over 1,300 MW'"
MONITOR_SOLAR_2025 = "p. 54: 'solar curtailments average only 10 MW per hour and represent only 0.73% of total curtailments'"


def read(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return pd.read_csv(path, skiprows=n, low_memory=False)  # header lines by count, never comment='#'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    a = ap.parse_args()
    d = read(os.path.join(a.root, "warehouse", "output", "spp_curtailment_daily.csv"))
    d = d[d.entity == "spp:SPP"].copy()
    d["y"] = d.ts_utc.str[:4].astype(int)
    print("A. SPP area, yearly average MW (MWh over the year's hours)")
    print(f"  {'year':<6}{'days':>6}{'redispatch+manual':>19}{'  of it wind':>12}{'  of it solar':>13}{'for energy':>12}{'monitor':>9}  difference")
    for y in sorted(d.y.unique()):
        x = d[d.y == y]
        h = (366 if calendar.isleap(y) else 365) * 24
        rm = x[x.variable.str.contains("redispatch|manual")]
        w = rm[rm.variable.str.contains("wind")].value.sum() / h
        s = rm[rm.variable.str.contains("solar")].value.sum() / h
        e = x[x.variable.str.contains("economic")].value.sum() / h
        mon = MONITOR.get(y)
        diff = f"{100 * (w + s - mon[0]) / mon[0]:+.1f}% ({mon[1]})" if mon else ""
        print(f"  {y:<6}{x.ts_utc.nunique():>6}{w + s:>19.1f}{w:>12.1f}{s:>13.1f}{e:>12.1f}{(mon[0] if mon else ''):>9}  {diff}")
    print(f"  the same report on 2025: {MONITOR_2025_OTHER}; solar: {MONITOR_SOLAR_2025}")

    m_path = os.path.join(a.root, "runs", "c900", "spp_raw", "m202503.csv")
    if os.path.exists(m_path):
        m = pd.read_csv(m_path)
        end = pd.to_datetime(m.GMTIntervalEnding, format="%m/%d/%Y %H:%M:%S.%f", utc=True)
        m["day"] = (end - pd.Timedelta(minutes=5)).dt.tz_convert("America/Chicago").dt.date.astype(str)
        cols = {"WindRedispatchCurtailments": "curtailed_wind_redispatch_mwh", "WindManualCurtailments": "curtailed_wind_manual_mwh",
                "WindCurtailedForEnergy": "curtailed_wind_economic_mwh", "SolarRedispatchCurtailments": "curtailed_solar_redispatch_mwh",
                "SolarManualCurtailments": "curtailed_solar_manual_mwh", "SolarCurtailedForEnergy": "curtailed_solar_economic_mwh"}
        g = m.groupby("day")[list(cols)].sum() * 5 / 60
        t = d[d.ts_utc.str[:7] == "2025-03"].pivot_table(index=d.ts_utc.str[:10], columns="variable", values="value")
        print(f"B. SPP's monthly file for March 2025 against the table: {len(m)} intervals, {m['day'].nunique()} days")
        worst = 0.0
        for c, v in cols.items():
            dd = (g[c] - t[v]).abs().max()
            worst = max(worst, dd)
            print(f"  {c}: file {g[c].sum():,.1f} MWh, table {t[v].sum():,.1f} MWh, largest day difference {dd:.3f} MWh")
        print(f"  largest difference of any day and column: {worst:.3f} MWh")


if __name__ == "__main__":
    main()
