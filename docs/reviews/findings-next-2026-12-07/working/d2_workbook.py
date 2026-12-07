#!/usr/bin/env python3
"""Part D, item D2 (chain 805): one EIA-930 balancing authority workbook to a small CSV of its hours.

    python d2_workbook.py <BA> <path of the workbook .xlsx> <label>

The workbook is the per-BA file the emissions connector saved (warehouse/raw/eia930_emissions/<run>/<...>_<BA>.xlsx),
the input warehouse/derived/mix_stress.py reads through mix_profile.eia_hourly. This is a copy of that function's
reading (sheet Published Hourly Data, EIA's Adjusted columns, an hour dated by its start: UTC time less one hour, rows
before 2018 left out), written out as it is read: no screen, no grouping, no shift. Read only; it writes
runs/c805/partd/d2_wb_<ba>_<label>.csv and nothing else.
"""
import csv
import datetime as dt
import os
import sys
from datetime import timedelta

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
CODES = ["NG", "COL", "NUC", "WND", "WNB", "SUN", "SNB", "WAT", "BAT", "PS", "OES", "UES", "OIL", "GEO", "OTH", "UNK"]


def main(ba, path, label):
    st = os.stat(path)
    print("run at", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    print(f"workbook {path}: {st.st_size:,} bytes, modified {dt.datetime.fromtimestamp(st.st_mtime, dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ}")
    ws = openpyxl.load_workbook(path, read_only=True, data_only=True)["Published Hourly Data"]
    rows = ws.iter_rows(values_only=True)
    head = list(next(rows))
    t = head.index("UTC time")
    cols = {"demand": head.index("Adjusted demand"), "net_generation": head.index("Adjusted net generation"),
            "interchange": head.index("Adjusted total interchange")}
    for c in CODES:
        if f"Adjusted {c} Gen" in head:
            cols[c] = head.index(f"Adjusted {c} Gen")
    print("columns found:", ", ".join(cols))
    print("source codes with no Adjusted column in this workbook:", ", ".join(c for c in CODES if c not in cols) or "none")
    dst = os.path.join(HERE, f"d2_wb_{ba.lower()}_{label}.csv")
    n = 0
    first = last = None
    with open(dst, "w", encoding="utf-8", newline="") as g:
        w = csv.writer(g, lineterminator="\n")
        w.writerow(["ts_utc"] + list(cols))
        for r in rows:
            ts = r[t]
            if ts is None or ts.year < 2018:
                continue
            ts = ts - timedelta(hours=1)
            out = [ts.strftime("%Y-%m-%dT%H:%M:%SZ")]
            for k, i in cols.items():
                v = r[i]
                out.append(repr(float(v)) if isinstance(v, (int, float)) else "")
            w.writerow(out)
            n += 1
            first = first or out[0]
            last = out[0]
    print(f"{n:,} hours, {first} to {last} -> {os.path.basename(dst)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
