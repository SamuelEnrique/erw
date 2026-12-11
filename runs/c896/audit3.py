"""Chain 896 (session 18004): the page's dispatch at NREL Cambium 2023's long-run marginal rate for ERCOT.

Cambium 2023, "Long-run Marginal Emission Rates for Electricity" (released February 2024), the workbook
https://data.nlr.gov/system/files/230/1707947178-Cambium23_LRMER_GEAregions_0.xlsx (fetched 11 December 2026 to
runs/c896/dl_cambium/, not in git), sheet "Data - Month-hour", unlevelized year-over-year values: CO2 from direct
combustion, kg per MWh of end-use demand, Mid-case, region ERCOT, 2025 and 2030 (2026 taken a fifth of the way from
2025 to 2030). Its hours are standard time, hour-starting (the workbook's guidance), so Central Standard Time, UTC-6.
Each hour of the page's dispatch (runs/c896/audit_hours.csv) takes the rate of its month and standard hour.

Usage: ../erw/.venv/Scripts/python.exe runs/c896/audit3.py > runs/c896/audit3.out 2>&1
"""
import sys
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import audit as A  # noqa: E402

BOOK = HERE / "dl_cambium" / "cambium23_lrmer_gea.xlsx"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    wb = openpyxl.load_workbook(BOOK, read_only=True, data_only=True)
    rows = list(wb["Data - Month-hour"].iter_rows(values_only=True))
    head3, head4, head5 = rows[2], rows[3], rows[4]
    assert str(head3[17]).startswith("CO2 from Direct Combustion") and head4[17] == "Mid-case" and head5[17] == 2025 and head5[18] == 2030
    region = month = None
    out = []
    for r in rows[5:]:
        if r[1] is not None:
            region = r[1]
        if r[2] is not None:
            month = int(r[2])
        if region == "ERCOT" and r[3] is not None and r[17] is not None:
            out.append(dict(month=month, hour=int(r[3]), r2025=float(r[17]), r2030=float(r[18])))
    cam = pd.DataFrame(out)
    assert len(cam) == 288, len(cam)
    cam["r2026"] = cam.r2025 + 0.2 * (cam.r2030 - cam.r2025)
    print(f"ERCOT, Mid-case, combustion CO2 per MWh of end-use demand: 2025 mean {cam.r2025.mean():.1f}, 2026 {cam.r2026.mean():.1f}, 2030 {cam.r2030.mean():.1f} kg/MWh; "
          "(per MWh of end-use demand: a busbar rate is lower by the distribution losses; the sign is the same)")
    print("2026 hour-of-day means: " + " ".join(f"{h}:{v:.0f}" for h, v in cam.groupby("hour").r2026.mean().items()))
    h = pd.read_csv(HERE / "audit_hours.csv")
    ts = pd.to_datetime(h.hour_utc, utc=True) - pd.Timedelta(hours=6)
    h["month"], h["hour"] = ts.dt.month, ts.dt.hour
    h = h.merge(cam[["month", "hour", "r2025", "r2026"]], on=["month", "hour"], how="left")
    for c in ("r2025", "r2026"):
        h.loc[h.avg_live.isna(), c] = np.nan
    A.rule("Cambium 2023 long-run marginal rate, the page's dispatch and days")
    A.tons(h, "r2025", "Cambium LRMER 2025, per MWh of end-use demand")
    A.tons(h, "r2026", "Cambium LRMER 2026 (interpolated), per MWh of end-use demand")


if __name__ == "__main__":
    main()
