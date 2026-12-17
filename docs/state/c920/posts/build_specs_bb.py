"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y52's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBB.json. Nothing else is read.
Round Y52 kept one, for every reader, in the form the readers' faults left it (round_y52.md):
- Y45 (q1021): on 22 October 2026, the newest day held, Lake Mead stood at 1,037.16 feet above sea level, lower than on any day
  since 1937, when the lake was still filling: 3.4 feet under the earlier low of 28 July 2022 (1,040.58 feet), and below it every
  day since 6 August 2026.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bb.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bb.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBB.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")


# ---- Y45: Lake Mead, the last day held of each month from January 2000 to 22 October 2026, and each year's lowest day (q1021) -------
def mead():
    f = F["q1021"]
    me = {}; ym = {}
    for r in rows("q1021"):
        if r["variable"] == "pool_elevation, month end":
            me[r["ts_utc"][:7]] = (r["ts_utc"][:10], float(r["value"]))
        elif r["variable"] == "pool_elevation, lowest day of the year":
            ym[r["ts_utc"][:4]] = (r["ts_utc"][:10], float(r["value"]))
    M = [f"{y}-{m:02d}" for y in range(2000, 2027) for m in range(1, 13) if f"{y}-{m:02d}" <= "2026-10"]
    Y = [str(y) for y in range(2000, 2027)]
    same("mead: 322 months, January 2000 to October 2026; 27 years, 2000 to 2026", (sorted(me), sorted(ym)), (M, Y))
    for m in M:
        check(f"mead: {m} month end as route 1", me[m][1], f[f"monthend_ft_{m}"], tol=1e-9)
        same(f"mead: {m} the day", me[m][0], f[f"monthend_day_{m}"])
    for y in Y:
        check(f"mead: {y} lowest day as route 1", ym[y][1], f[f"yearmin_ft_{y}"], tol=1e-9)
        same(f"mead: {y} lowest day's date", ym[y][0], f[f"yearmin_date_{y}"])
    same("mead: said: 1,037.16 feet on 22 October 2026, the newest day held, lower than any day from 1938; 3.4 feet under 1,040.58 on 28 July 2022; below it every day since 6 August, 78 days",
         (me["2026-10"], f["alldays_min_ft"], f["alldays_min_date"], round(f["ft_below_pre2026_min"], 1), f["pre2026_min_ft"], f["pre2026_min_date"],
          f["first_day_below_pre2026_min"], f["days_2026_below_pre2026_min"]),
         (("2026-10-22", 1037.16), 1037.16, "2026-10-22", 3.4, 1040.58, "2022-07-28", "2026-08-06", 78))
    same("mead: said: 2022's lowest day is the earlier low, and 2026's lowest day is 22 October",
         (ym["2022"], ym["2026"], min(Y[:-1], key=lambda y: ym[y][1])), (("2022-07-28", 1040.58), ("2026-10-22", 1037.16), "2022"))
    same("mead: said: 20.5 feet under 22 October 2025; 18% less water", (round(-f["change_ft"], 1), round(-f["storage_change_pct"])), (20.5, 18))
    lo = min(v for _, v in me.values()); hi = max(v for _, v in me.values())
    same("mead: the axis 1,000 to 1,220 feet holds every month end", (lo > 1000, hi < 1220, round(lo, 2), round(hi, 2)), (True, True, 1037.16, round(hi, 2)))
    src = ("Source: U.S. Bureau of Reclamation, Lake Mead (Hoover Dam) daily pool elevation, provisional, via ERW (usbr_mead_powell_daily); "
           "feet above mean sea level; 22 October 2026 the newest day held (retrieved 24 October 2026).")
    MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    lab = lambda m: f"{MN[int(m[5:7]) - 1]} {m[:4]}" if m != "2026-10" else "22 Oct 2026"
    put({"id": "mead_run", "kind": "run",
         "title": "Lake Mead's level at the end of each month, 2000 to 22 October 2026",
         "titleLines": 2,
         "source": src.replace("Source:", "The last day held of each month. Source:"),
         "x": [lab(m) for m in M], "xTicks": [{"i": M.index(f"{y}-01"), "label": str(y)} for y in (2000, 2005, 2010, 2015, 2020, 2025)],
         "runYMin": 1000, "yMax": 1220,
         "yTicks": [{"v": x, "label": f"{x:,} feet" if x == 1200 else f"{x:,}"} for x in (1000, 1050, 1100, 1150, 1200)],
         "series": [{"name": "Lake Mead", "tone": "cardinal", "values": [round(me[m][1], 2) for m in M], "nameI": 24}],
         "ref": {"v": f["pre2026_min_ft"], "label": "The low of July 2022: 1,040.58"},
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "feet above sea level,"},
         "endWords": ["22 Oct 2026: 1,037.16 feet,", "the lowest since 1937"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q1021", "month_end_ft": {m: me[m][1] for m in M}, "month_end_day": {m: me[m][0] for m in M}}})
    put({"id": "mead_bars", "kind": "bars",
         "title": "Lake Mead's lowest level of each year, 2000 to 2026",
         "titleLines": 2,
         "source": src.replace("Source:", "Each year's lowest day; 2026 to 22 October. Source:"),
         "rows": [{"label": y if y in ("2000", "2010", "2020", "2026") else y[2:], "value": round(ym[y][1], 2), "display": f"{ym[y][1]:,.1f}",
                   "tone": "cardinal" if y == "2026" else "ink", "tick": True, "name": f"{y}, lowest on {int(ym[y][0][8:10])} {MN[int(ym[y][0][5:7]) - 1]}"} for y in Y],
         "barYMin": 1000, "yMax": 1220,
         "yTicks": [{"v": x, "label": f"{x:,} feet" if x == 1200 else f"{x:,}"} for x in (1000, 1050, 1100, 1150, 1200)],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "feet above sea level, the year's lowest day:"},
         "holdRow": 26,
         "notes": [{"i": 22, "dx": 0, "dy": -10, "tone": "ink", "series": 0, "anchor": "center", "text": ["2022: 1,040.6"]},
                   {"i": 26, "dx": -6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2026: the lowest since 1937"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q1021", "year_lowest_ft": {y: ym[y][1] for y in Y}, "year_lowest_day": {y: ym[y][0] for y in Y}}})
    same("mead: bars 2000 to 2026, 2022 at row 22, 2026 at row 26", (Y[0], Y[-1], Y[22], Y[26]), ("2000", "2026", "2022", "2026"))


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    mead()
    with open(os.path.join(HERE, "specs_check_bb.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(c for c in S.CHECKS if c.startswith("DIFF") or c.startswith("note")))
    if S.FAIL:
        print("DIFF:", S.FAIL)
        return 1
    import glob
    others = [open(p_, encoding="utf-8").read() for p_ in glob.glob(os.path.join(HERE, "build_specs*.py")) if os.path.basename(p_) != os.path.basename(__file__)]
    taken = [k for k in S.SPECS if any(f'"id": "{k}"' in o for o in others)]
    if taken:
        print("ids made by another builder:", taken)
        return 1
    os.makedirs(S.OUT, exist_ok=True)
    for k, s in S.SPECS.items():
        txt = json.dumps(s, ensure_ascii=False, indent=1)
        assert chr(0x2014) not in txt, k
        assert "--remake" in sys.argv or not os.path.exists(os.path.join(S.OUT, k + ".json")), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
