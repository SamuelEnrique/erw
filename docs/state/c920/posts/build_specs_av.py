"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y46's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAV.json. Nothing else is read.
Round Y46 kept one, for the trade, in the form the readers' faults left it (round_y46.md):
- Y40 (q902): California made nearly three times as much wind power from 1 to 15 December 2026 as on the same days of 2025,
  1.34 million MWh against 0.46 million, and took less than half as much power from its neighbours, 1.02 million MWh net against
  2.41 million. CAISO's hourly supply by source (Today's Outlook).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_av.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_av.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAV.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")


# ---- Y40: California's wind and net imports, 1 to 15 December (q902) --------------------------------------------------------------------
def calwind():
    f = F["q902"]
    tot = {}; day = {}
    for r in rows("q902"):
        if r["role"] == "1 to 15 December (MWh)":
            k, y = r["label"].split(" "); tot[(k, y)] = float(r["value"])
        elif r["role"] == "day (MWh)":
            k, y = r["label"].split(" "); day[(k, r["ts_utc"][:10])] = float(r["value"])
    D = [f"{d:02d}" for d in range(1, 16)]
    same("calwind: fifteen days of wind and imports in each year", sorted(day) == sorted((k, f"{y}-12-{d}") for k in ("imports", "wind") for y in ("2025", "2026") for d in D), True)
    for k in ("wind", "imports"):
        for y in ("2025", "2026"):
            check(f"calwind: {k} {y} as route 1", tot[(k, y)], f[f"{k}_mwh_{y}"], tol=1e-9)
            check(f"calwind: the days of {k} {y} add to the total", sum(day[(k, f"{y}-12-{d}")] for d in D), tot[(k, y)], tol=1e-3)
            for d in D:
                check(f"calwind: {k} {y}-12-{d} as route 1", day[(k, f"{y}-12-{d}")], f[f"{k}_day_mwh_{y}-12-{d}"], tol=1e-6)
    same("calwind: said: wind 1.34 against 0.46 million MWh, nearly three times (2.9); 16% against 5% of the supply",
         (round(tot[("wind", "2026")] / 1e6, 2), round(tot[("wind", "2025")] / 1e6, 2), round(tot[("wind", "2026")] / tot[("wind", "2025")], 1),
          round(f["wind_share_pct_2026"]), round(f["wind_share_pct_2025"])), (1.34, 0.46, 2.9, 16, 5))
    same("calwind: said: net imports 1.02 against 2.41 million MWh, less than half; 12% against 27%; below zero in 40 hours of 2026, none of 2025",
         (round(tot[("imports", "2026")] / 1e6, 2), round(tot[("imports", "2025")] / 1e6, 2), tot[("imports", "2026")] < tot[("imports", "2025")] / 2,
          round(f["imports_share_pct_2026"]), round(f["imports_share_pct_2025"]), f["imports_hours_below_zero_2026"], f["imports_hours_below_zero_2025"]),
         (1.02, 2.41, True, 12, 27, 40, 0))
    src = ("Source: CAISO, Today's Outlook, supply by source each hour, via ERW (caiso_fuel_supply); the hours of 1 to 15 December (Pacific) "
           "of each year. Imports are net: power sent out counts against them.")
    put({"id": "calwind_bars", "kind": "bars",
         "title": "California's wind power and its net imports, 1 to 15 December, 2025 and 2026",
         "titleLines": 2, "source": src,
         "rows": [{"label": "Wind 2025", "value": round(tot[("wind", "2025")] / 1e6, 4), "display": f"{tot[('wind', '2025')] / 1e6:.2f}", "tone": "ink", "tick": True, "name": "Wind, 1 to 15 December 2025"},
                  {"label": "Wind 2026", "value": round(tot[("wind", "2026")] / 1e6, 4), "display": f"{tot[('wind', '2026')] / 1e6:.2f}", "tone": "cardinal", "tick": True, "name": "Wind, 1 to 15 December 2026"},
                  {"label": "Imports 2025", "value": round(tot[("imports", "2025")] / 1e6, 4), "display": f"{tot[('imports', '2025')] / 1e6:.2f}", "tone": "ink", "tick": True, "name": "Net imports, 1 to 15 December 2025"},
                  {"label": "Imports 2026", "value": round(tot[("imports", "2026")] / 1e6, 4), "display": f"{tot[('imports', '2026')] / 1e6:.2f}", "tone": "cardinal", "tick": True, "name": "Net imports, 1 to 15 December 2026"}],
         "yMax": 2.5, "yTicks": [{"v": x, "label": f"{x:g} million MWh" if x == 2.5 else f"{x:g}"} for x in (0, 0.5, 1.0, 1.5, 2.0, 2.5)],
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "million MWh:"},
         "holdRow": 1,
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["2.9 times"]},
                   {"i": 3, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["less than half"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q902", "total_mwh": {f"{k} {y}": v for (k, y), v in tot.items()}}})
    X = [f"{int(d)} Dec" for d in D]
    put({"id": "calwind_run", "kind": "run",
         "title": "California's wind power each day, 1 to 15 December, 2026 against 2025",
         "titleLines": 2, "source": src,
         "x": X, "xTicks": [{"i": i, "label": X[i]} for i in (0, 7, 14)],
         "runYMin": 0, "yMax": 175, "yTicks": [{"v": x, "label": f"{x} thousand MWh" if x == 150 else str(x)} for x in (0, 50, 100, 150)],
         "series": [{"name": "2026", "tone": "cardinal", "values": [round(day[("wind", f"2026-12-{d}")] / 1e3, 3) for d in D], "nameI": 3},
                    {"name": "2025", "tone": "ink", "values": [round(day[("wind", f"2025-12-{d}")] / 1e3, 3) for d in D], "nameI": 9}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "thousand MWh\nof wind, 2026"},
         "endWords": [f"1 to 15 December: {tot[('wind', '2026')] / 1e6:.2f} million MWh,", f"against {tot[('wind', '2025')] / 1e6:.2f} million in 2025"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q902", "wind_day_mwh": {d: day[("wind", d)] for (k, d) in day if k == "wind"}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    calwind()
    with open(os.path.join(HERE, "specs_check_av.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
