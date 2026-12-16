"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y45's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAU.json. Nothing else is read.
Round Y45 kept one, for the trade, in the form the readers' faults left it (round_y45.md):
- Y39 (q895): California's grid operator cut back 5.6 million MWh of wind and solar from January to November 2026, the most of any year
  since 2015 and 50% more than in 2025; over the ten months both hold, 6.5% of what wind and solar could have given, against 5.0%,
  while output rose 6.7%. CAISO's reported curtailments, mostly for local limits (82%).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_au.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_au.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAU.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- Y39: California's curtailment, each year and each month (q895) -------------------------------------------------------------------
def cutback():
    f = F["q895"]
    yr = {}; mo = {}
    for r in rows("q895"):
        if r["role"] == "year":
            yr[r["label"]] = float(r["value"])
        elif r["role"] == "month" and r["label"] == "caiso":
            k = r["ts_utc"][:7]; mo[k] = mo.get(k, 0.0) + float(r["value"])
    ys = [str(y) for y in range(2015, 2027)]
    MM = [f"{m:02d}" for m in range(1, 12)]
    same("cutback: every year 2015 to 2026; every month January to November of 2025 and 2026", (sorted(yr) == ys, sorted(mo) == [f"{y}-{m}" for y in ("2025", "2026") for m in MM]), (True, True))
    for y in ys:
        check(f"cutback: January to November {y} as route 1", yr[y], f[f"caiso_jan_nov_mwh_{y}"], tol=1e-9)
    for y in ("2025", "2026"):
        for m in MM:
            check(f"cutback: {y}-{m} as route 1", mo[f"{y}-{m}"], f[f"caiso_month_mwh_{y}-{m}"], tol=1e-6)
        check(f"cutback: the months of {y} add to the year", sum(mo[f"{y}-{m}"] for m in MM), yr[y], tol=1e-3)
    same("cutback: said: 5.6 million MWh, the most of the twelve years from 2015; 50% more than 2025's 3.7; 2015 0.18",
         (round(yr["2026"] / 1e6, 1), max(yr, key=yr.get), len(yr), round(100 * (yr["2026"] / yr["2025"] - 1)), round(yr["2025"] / 1e6, 1), round(yr["2015"] / 1e6, 2)),
         (5.6, "2026", 12, 50, 3.7, 0.18))
    same("cutback: said: 6.5% against 5.0% over ten months (November 2026 has no share); output +6.7%; local 82%",
         (round(f["caiso_share_pct_2026"], 1), round(f["caiso_share_pct_2025"], 1), f["caiso_share_months"], f["caiso_share_months_missing"], round(f["caiso_output_change_pct"], 1),
          round(f["caiso_local_share_pct_2026"])), (6.5, 5.0, 10, "11", 6.7, 82))
    top = max(MM, key=lambda m: mo[f"2026-{m}"])
    same("cutback: 2026's largest month is April, 1.46 million MWh", (top, round(mo["2026-04"] / 1e6, 2)), ("04", 1.46))
    src = ("Source: CAISO's reported wind and solar curtailments, via ERW (iso_curtailment_monthly), January to November of each year; to 2025 CAISO's "
           "production and curtailments workbook, from 2026 its Daily Renewable Report.")
    put({"id": "cutback_bars", "kind": "bars",
         "title": "Wind and solar power California's grid cut back, January to November of each year",
         "titleLines": 2, "source": src,
         "rows": [{"label": y if y in ("2015", "2020", "2026") else y[2:], "value": round(yr[y] / 1e6, 4), "display": f"{yr[y] / 1e6:.1f}",
                   "tone": "cardinal" if y == "2026" else "ink", "tick": True, "name": f"January to November {y}"} for y in ys],
         "yMax": 6, "yTicks": [{"v": x, "label": f"{x} million MWh" if x == 6 else str(x)} for x in (0, 2, 4, 6)],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million MWh cut back:"},
         "holdRow": 11,
         "notes": [{"i": 10, "dx": 0, "dy": -10, "tone": "ink", "series": 0, "anchor": "center", "text": ["2025: 3.7"]},
                   {"i": 11, "dx": -6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2026: the most"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q895", "jan_nov_mwh": yr}})
    MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
    put({"id": "cutback_run", "kind": "run",
         "title": "Wind and solar power California's grid cut back each month, 2026 against 2025",
         "titleLines": 2, "source": src,
         "x": MN, "xTicks": [{"i": i, "label": MN[i]} for i in (0, 3, 6, 10)],
         "runYMin": 0, "yMax": 1.6, "yTicks": [{"v": x, "label": f"{x:g} million MWh" if x == 1.5 else f"{x:g}"} for x in (0, 0.5, 1.0, 1.5)],
         "series": [{"name": "2026", "tone": "cardinal", "values": [round(mo[f"2026-{m}"] / 1e6, 4) for m in MM], "nameI": 3},
                    {"name": "2025", "tone": "ink", "values": [round(mo[f"2025-{m}"] / 1e6, 4) for m in MM], "nameI": 8}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "million MWh\ncut back, 2026"},
         "holdI": 10,
         "endWords": [f"January to November: {yr['2026'] / 1e6:.1f} million MWh,", f"against {yr['2025'] / 1e6:.1f} in 2025"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q895", "month_mwh": mo}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    cutback()
    with open(os.path.join(HERE, "specs_check_au.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
