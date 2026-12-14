"""Chain 900, part E (session 21029): Alberta (Canada). Beside aeso_data_load.py (MW Type exactly "Data Load", the
connector's reader): every row of each saved copy whose MW Type names a data load ("Data Load", "Gas + Data Load" and
any other type containing those words), not filed Recently Energized or Recently Cancelled, with its first load figure
as the connector takes it (Load MW, DTS MW Change, DTS MW, EN1 DTS MW; the first present). Also the rows whose Project
Type, where the copy has that column, names a data centre. Totals by copy; no request; no project named.
    python runs/c900/aeso_data_load_all.py
"""
import importlib.util
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
spec = importlib.util.spec_from_file_location("llw", os.path.join(ROOT, "warehouse", "connectors", "large_load_waits.py"))
llw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(llw)
RAW = os.path.join(ROOT, "warehouse", "raw", "large_load_waits")
DL = re.compile(r"(?i)data load")
DC = re.compile(r"(?i)data cent")


def num(v):
    try:
        return float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return None


def read(path):
    for _name, rows in llw.workbook_grids(path):
        hi = next((i for i, r in enumerate(rows[:8]) if r and "mw type" in [llw.squeeze(v if v is not None else "").lower() for v in r]), None)
        if hi is None:
            continue
        head = [llw.squeeze(v if v is not None else "").lower() for v in rows[hi]]
        at = {}
        for j, h in enumerate(head):
            at.setdefault(h, j)
        c_mw = next((at[h] for h in ("load mw", "dts mw change", "dts mw", "en1 dts mw") if h in at), None)
        c_st, c_pt, c_ty = at.get("status"), at.get("project type"), at["mw type"]
        section, out = "", []
        for r in rows[hi + 1:]:
            filled = [v for v in r if v is not None and llw.squeeze(v) != ""]
            if not filled:
                continue
            if len(filled) == 1 and isinstance(filled[0], str):
                if len(llw.squeeze(filled[0])) <= 40:
                    section = llw.squeeze(filled[0])
                continue
            cell = lambda j: r[j] if j is not None and j < len(r) else None
            state = llw.squeeze(cell(c_st) or "") if c_st is not None else section
            if state.lower() in llw.AESO_ENDS:
                continue
            out.append((llw.squeeze(cell(c_ty) or ""), llw.squeeze(cell(c_pt) or "") if c_pt is not None else None, num(cell(c_mw))))
        return out, c_pt is not None
    return [], False


by_day = {}
for c in llw.read_captures(RAW):
    if c["publisher"] != "aeso" or c["status"] != "200" or not c["file"]:
        continue
    path = os.path.join(RAW, c["file"])
    if not os.path.exists(path) or not path.lower().endswith((".xls", ".xlsx")):
        continue
    day, _f, _w = llw.aeso_day(path, c.get("last_modified", ""), c["original"])
    if day and day not in by_day:
        by_day[day] = read(path)

print("copy date  | exactly Data Load: n, MW | any type naming a data load: n, MW, rows without a number | Project Type names a data centre: n, MW")
for day in sorted(by_day):
    rows, has_pt = by_day[day]
    ex = [r for r in rows if r[0].lower() == "data load"]
    an = [r for r in rows if DL.search(r[0])]
    pt = [r for r in rows if r[1] and DC.search(r[1])] if has_pt else None
    if not an and not pt:
        continue
    s = lambda xs: sum(x[2] for x in xs if x[2] is not None)
    ptxt = f"{len(pt):3d} {s(pt):10,.1f}" if pt is not None else "  (no Project Type column)"
    print(f"{day} | {len(ex):3d} {s(ex):10,.1f} | {len(an):3d} {s(an):10,.1f} {sum(x[2] is None for x in an):3d} | {ptxt}")
