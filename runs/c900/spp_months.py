"""Chain 900, part D (session 21021): SPP's twelve monthly VER curtailment files of 2025 against spp_curtailment_daily,
month by month, to see whether any month SPP posts now differs from the daily files the table was built from (27 Sept
2026). The files are saved under runs/c900/spp_raw/ on the data machine only (SPP's terms need written permission to
publish; nothing of them goes to the repository).
    python runs/c900/spp_months.py fetch      each month not yet saved, two seconds apart (portal.spp.org's robots
                                              address answers the portal's page, no rules; read 14 December 2026)
    python runs/c900/spp_months.py compare    no request
"""
import os
import sys
import time

import pandas as pd
import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RAW = os.path.join(ROOT, "runs", "c900", "spp_raw")
BASE = "https://portal.spp.org/file-browser-api/download/ver-curtailments"
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-curtailment/0.1; +https://github.com/SamuelEnrique/erw)"}
COLS = ["WindRedispatchCurtailments", "WindManualCurtailments", "WindCurtailedForEnergy",
        "SolarRedispatchCurtailments", "SolarManualCurtailments", "SolarCurtailedForEnergy"]


def fetch():
    n = 0
    for m in range(1, 13):
        p = os.path.join(RAW, f"m2025{m:02d}.csv")
        if os.path.exists(p):
            continue
        time.sleep(2)
        url = f"{BASE}?path=/2025/{m:02d}/VER-Curtailments-MONTHLY-2025{m:02d}.csv"
        r = requests.get(url, headers=UA, timeout=300)
        n += 1
        print(f"2025-{m:02d}: HTTP {r.status_code}, {len(r.content)} bytes")
        if r.status_code == 200 and r.content[:200].lower().find(b"<html") < 0:
            open(p, "wb").write(r.content)
    print(f"requests: {n}")


def table():
    path = os.path.join(ROOT, "warehouse", "output", "spp_curtailment_daily.csv")
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    d = pd.read_csv(path, skiprows=n, low_memory=False)
    d = d[d.ts_utc.str[:4] == "2025"]
    return d


def compare():
    d = table()
    print(f"table variables: {sorted(d.variable.unique())[:10]}")
    tot = {"file": 0.0, "table": 0.0}
    for m in range(1, 13):
        p = os.path.join(RAW, f"m2025{m:02d}.csv")
        if not os.path.exists(p):
            print(f"2025-{m:02d}: not saved")
            continue
        f = pd.read_csv(p)
        f.columns = [c.strip() for c in f.columns]
        tcol = [c for c in f.columns if "time" in c.lower() or "interval" in c.lower()][0]
        hours = 1 / 12  # five-minute intervals
        fm = {c: float(pd.to_numeric(f[c], errors="coerce").fillna(0).sum()) * hours for c in COLS if c in f.columns}
        tm = d[d.ts_utc.str[:7] == f"2025-{m:02d}"]
        line = []
        names = {"WindRedispatchCurtailments": "curtailed_wind_redispatch_mwh", "WindManualCurtailments": "curtailed_wind_manual_mwh"}
        for c in COLS[:2]:
            tv = float(tm[tm.variable == names[c]].value.sum())
            tot["table"] += tv
            line.append(f"{c}: file {fm.get(c, float('nan')):,.1f}, table {tv:,.1f}, difference {fm.get(c, 0) - tv:,.1f} MWh")
        wf = fm.get("WindRedispatchCurtailments", 0) + fm.get("WindManualCurtailments", 0)
        tot["file"] += wf
        print(f"2025-{m:02d} ({tcol}, {len(f)} rows): " + "; ".join(line))
    print(f"wind redispatch+manual, 2025: files {tot['file']:,.1f} MWh (average {tot['file'] / 8760:,.1f} MW); table {tot['table']:,.1f} MWh (average {tot['table'] / 8760:,.1f} MW)")


if __name__ == "__main__":
    {"fetch": fetch, "compare": compare}[sys.argv[1]]()
