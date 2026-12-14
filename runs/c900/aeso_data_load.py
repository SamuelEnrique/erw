"""Chain 900, part E (session 21026): Alberta (Canada). The rows of MW Type "Data Load" in each dated copy of the
Alberta Electric System Operator's connection project list already saved by large_load_waits (no request): per copy,
the projects still in the list's stages (not filed as Recently Energized or Recently Cancelled), their count and their
megawatts as written, summed where the cell is a number. The copy's date and the rows are taken by the connector's own
functions (read_aeso, aeso_day); a copy the connector does not use is not used here. Totals only: no project named.
    python runs/c900/aeso_data_load.py
"""
import collections
import importlib.util
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
spec = importlib.util.spec_from_file_location("llw", os.path.join(ROOT, "warehouse", "connectors", "large_load_waits.py"))
llw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(llw)
RAW = os.path.join(ROOT, "warehouse", "raw", "large_load_waits")

by_day = {}
for c in llw.read_captures(RAW):
    if c["publisher"] != "aeso" or c["status"] != "200" or not c["file"]:
        continue
    path = os.path.join(RAW, c["file"])
    if not os.path.exists(path) or not path.lower().endswith((".xls", ".xlsx")):
        continue
    day, _full, why = llw.aeso_day(path, c.get("last_modified", ""), c["original"])
    if not day:
        continue
    rows, _notes = llw.read_aeso(path)
    by_day.setdefault(day, (path, rows))

print("copy date   | Data Load projects in stages | MW (numbers summed) | without a number | energized or cancelled filed in the copy")
for day in sorted(by_day):
    path, rows = by_day[day]
    dl = [r for r in rows if r["mw_type"].lower() == "data load"]
    live = [r for r in dl if r["status_words"].lower() not in llw.AESO_ENDS]
    mw, nonum = 0.0, 0
    for r in live:
        try:
            mw += float(str(r["mw"]).replace(",", ""))
        except ValueError:
            nonum += 1
    ended = collections.Counter(r["status_words"] for r in dl if r["status_words"].lower() in llw.AESO_ENDS)
    print(f"{day} | {len(live):4d} | {mw:12,.1f} | {nonum:3d} | {dict(ended)}")
