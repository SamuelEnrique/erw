"""Chain 900, part E (session 21030): Alberta (Canada). How the size classes of Alberta's requests in large_load_waits
would read if a request's megawatts were its three demand columns summed (EN1 + EN2 + EN3 DTS MW, as the operator's
own data-centre decks add them; aeso_data_load_en.py) instead of the first figure the connector takes. For each
project number in the table, the last saved copy that lists it with those columns: its classes both ways. Counts only;
no request; no project named. Copies without EN2 or EN3 columns (2016 to 2020) give no sum and are left out.
    python runs/c900/aeso_size_sum.py
"""
import collections
import importlib.util
import os

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
spec = importlib.util.spec_from_file_location("llw", os.path.join(ROOT, "warehouse", "connectors", "large_load_waits.py"))
llw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(llw)
RAW = os.path.join(ROOT, "warehouse", "raw", "large_load_waits")
TABLE = os.path.join(ROOT, "warehouse", "output", "large_load_waits.csv")


def num(v):
    try:
        return float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return None


def sq(v):
    return llw.squeeze(v if v is not None else "")


n = sum(1 for line in open(TABLE, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(TABLE, skiprows=n, low_memory=False)
a = d[d.entity_group.astype(str).str.startswith("Alberta")]
ids = set(a.request_id.astype(str))
table_class = a.groupby(a.request_id.astype(str)).size_class.first().to_dict()

latest = {}   # project number -> (day, en1, summed)
for c in llw.read_captures(RAW):
    if c["publisher"] != "aeso" or c["status"] != "200" or not c["file"].lower().endswith((".xls", ".xlsx")):
        continue
    path = os.path.join(RAW, c["file"])
    if not os.path.exists(path):
        continue
    day, _f, _w = llw.aeso_day(path, c.get("last_modified", ""), c["original"])
    if not day:
        continue
    for _name, rows in llw.workbook_grids(path):
        hi = next((i for i, r in enumerate(rows[:8]) if r and "mw type" in [sq(v).lower() for v in r]), None)
        if hi is None:
            continue
        head = [sq(v).lower() for v in rows[hi]]
        at = {}
        for j, h in enumerate(head):
            at.setdefault(h, j)
        cols = [at.get(h) for h in ("en1 dts mw", "en2 dts mw", "en3 dts mw")]
        if cols[0] is None or cols[1] is None:
            break
        c_name = at.get("project name", at.get("project"))
        for r in rows[hi + 1:]:
            if c_name is None or c_name >= len(r):
                continue
            m = __import__("re").match(r"^P0*(\d+)\b", sq(r[c_name]))
            if not m or m.group(1) not in ids:
                continue
            if not llw.AESO_LOAD.match(sq(r[at["mw type"]]) if at["mw type"] < len(r) else ""):
                continue
            vals = [num(r[j]) if j is not None and j < len(r) else None for j in cols]
            if vals[0] is None:
                continue
            if m.group(1) not in latest or day > latest[m.group(1)][0]:
                latest[m.group(1)] = (day, vals[0], sum(v for v in vals if v is not None))
        break

moves = collections.Counter()
for pid, (day, en1, tot) in latest.items():
    moves[(llw.size_class(en1), llw.size_class(tot))] += 1
print(f"Alberta requests in the table: {len(ids)}; with EN1 to EN3 columns in a saved copy: {len(latest)}")
print(f"  of these, the table's own class equals the first-figure class: "
      f"{sum(table_class.get(p) == llw.size_class(v[1]) for p, v in latest.items())}")
print("first figure's class -> summed class: count")
for (f, t), k in sorted(moves.items()):
    print(f"  {f} -> {t}: {k}{'' if f == t else '   (moves)'}")
print(f"requests that move class: {sum(k for (f, t), k in moves.items() if f != t)}")

neg = [v for v in latest.values() if llw.size_class(v[1]) == "megawatts not a number"]
print(f"classed 'megawatts not a number' with a figure in EN1: {len(neg)}; of them below zero: {sum(v[1] < 0 for v in neg)}; "
      f"zero: {sum(v[1] == 0 for v in neg)}")
