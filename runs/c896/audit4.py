"""Chain 896 (session 18006): the page's dispatch at Siler-Evans, Azevedo and Morgan's (2012) marginal CO2 factor for
TRE (ERCOT) by hour of day, the regression on EPA's CEMS data of 2006 to 2011.

The spreadsheet of the CMU CEDM Marginal Emissions Factors Repository,
https://www.cmu.edu/cedm/tools-for-cedm/files/marginal_emissions_factors-3.xlsx (linked from
https://www.cmu.edu/cedm/tools-for-cedm/marginal-emissions-factors-repository-mefr.html; fetched 11 December 2026 to
runs/c896/dl_cedm/, not in git), sheet "TimeOfDay", the CO2 block, region TRE: MEF by hour 1 to 24, with its 2-sigma
bounds. CEMS hours are local standard time; the sheet does not say whether hour 1 starts or ends at 01:00, so both are
run. Usage: ../erw/.venv/Scripts/python.exe runs/c896/audit4.py > runs/c896/audit4.out 2>&1
"""
import sys
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import audit as A  # noqa: E402


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    wb = openpyxl.load_workbook(HERE / "dl_cedm" / "mef.xlsx", read_only=True, data_only=True)
    rows = list(wb["TimeOfDay"].iter_rows(values_only=True))
    col = next(j for j, v in enumerate(rows[3]) if v == "TRE")
    assert rows[3][col - 1] == "CO2 (kg/MWh)" and rows[4][col] == "MEF", (rows[3][col - 1], rows[4][col])
    tod = pd.DataFrame([dict(h=int(r[col - 1]), mef=float(r[col]), lo=float(r[col + 1]), hi=float(r[col + 2])) for r in rows[5:29]])
    assert list(tod.h) == list(range(1, 25))
    print("TRE CO2 MEF by hour (kg/MWh): " + " ".join(f"{h}:{v:.0f}" for h, v in zip(tod.h, tod.mef)))
    h = pd.read_csv(HERE / "audit_hours.csv")
    lst = (pd.to_datetime(h.hour_utc, utc=True) - pd.Timedelta(hours=6)).dt.hour   # hour starting, 0 to 23
    for lab, key in (("hour 1 = 00:00 to 01:00 (hour ending)", lst + 1), ("hour 1 = 01:00 to 02:00 (hour starting)", lst.replace(0, 24))):
        for c in ("mef", "lo", "hi"):
            h[c] = key.map(dict(zip(tod.h, tod[c])))
            h.loc[h.avg_live.isna(), c] = np.nan
        A.rule(lab)
        for c in ("mef", "lo", "hi"):
            A.tons(h, c, f"Siler-Evans and others (2012), TRE, {c}")


if __name__ == "__main__":
    main()
