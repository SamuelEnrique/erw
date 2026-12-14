"""Chain 900, part E (session 21029): Alberta (Canada). For three saved copies of the operator's connection project
list (4 March 2025, 2 September 2025, 1 December 2026; the first two are the copies nearest its two data-centre decks),
the rows whose MW Type names a data load ("Data Load", "Gas + Data Load"), not filed Recently Energized or Recently
Cancelled: their count and their megawatts three ways, from the columns EN1, EN2 and EN3 DTS MW (demand transmission
service at the first, second and third energization): the first, the last stated, and the three summed. The list does
not say whether EN2 and EN3 are totals or additions, so all three are printed. No request; no project named.
    python runs/c900/aeso_data_load_en.py
"""
import importlib.util
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
spec = importlib.util.spec_from_file_location("llw", os.path.join(ROOT, "warehouse", "connectors", "large_load_waits.py"))
llw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(llw)
RAW = os.path.join(ROOT, "warehouse", "raw", "large_load_waits")
DAYS = ("2025-03-04", "2025-09-02", "2026-12-01")


def num(v):
    try:
        return float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return None


def sq(v):
    return llw.squeeze(v if v is not None else "")


done = set()
print("copy date  | rows | EN1 DTS MW | last stated | EN1+EN2+EN3")
for c in llw.read_captures(RAW):
    if c["publisher"] != "aeso" or c["status"] != "200" or not c["file"].lower().endswith((".xls", ".xlsx")):
        continue
    path = os.path.join(RAW, c["file"])
    if not os.path.exists(path):
        continue
    day, _f, _w = llw.aeso_day(path, c.get("last_modified", ""), c["original"])
    if day not in DAYS or day in done:
        continue
    done.add(day)
    for _name, rows in llw.workbook_grids(path):
        hi = next((i for i, r in enumerate(rows[:8]) if r and "mw type" in [sq(v).lower() for v in r]), None)
        if hi is None:
            continue
        head = [sq(v).lower() for v in rows[hi]]
        at = {}
        for j, h in enumerate(head):
            at.setdefault(h, j)
        cols = [at.get(h) for h in ("en1 dts mw", "en2 dts mw", "en3 dts mw")]
        section, n, first, last, total = "", 0, 0.0, 0.0, 0.0
        for r in rows[hi + 1:]:
            filled = [v for v in r if v is not None and sq(v) != ""]
            if not filled:
                continue
            if len(filled) == 1 and isinstance(filled[0], str):
                if len(sq(filled[0])) <= 40:
                    section = sq(filled[0])
                continue

            def cell(j):
                return r[j] if j is not None and j < len(r) else None
            state = sq(cell(at.get("status"))) if at.get("status") is not None else section
            if state.lower() in llw.AESO_ENDS or not re.search(r"(?i)data load", sq(cell(at["mw type"]))):
                continue
            vals = [num(cell(j)) for j in cols]
            n += 1
            first += vals[0] or 0
            last += next((v for v in reversed(vals) if v is not None), 0)
            total += sum(v for v in vals if v is not None)
        print(f"{day} | {n:4d} | {first:10,.1f} | {last:11,.1f} | {total:11,.1f}")
        break
