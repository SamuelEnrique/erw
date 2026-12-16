"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y33's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAI.json. Nothing else is read.
Round Y33 kept one, for the trade:
- Y15: Texas's evening price against midday's (q650). The readers faulted the dollar gap ($13.80 in 2026, as wide in 2022 when
  every price was twice as high); the measure kept is the ratio of the two medians at ERCOT's hub average, by Central clock hour:
  the evening (4 to 9 pm) over midday (noon to 4 pm). Within 4% of even every year from 2015 to 2020, 1.68 in 2026 (to 14
  December), wider each year since 2023 (round_y33.md).
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_ai.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_ai.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {}
for nm_ in ("answersAI.json",):
    J.update({a["id"]: a for a in json.load(open(os.path.join(S.ANS, nm_), encoding="utf-8"))["answers"]})
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- Y15: Texas's evening price against midday's (q650) ------------------------------------------------------------------------
def evening():
    f = F["q650"]
    PM = {}; MD = {}; N = {}
    for r in rows("q650"):
        lb = r["role"]
        if lb.startswith("pm") and lb[2:].isdigit():
            PM[int(lb[2:])] = float(r["value"])
        elif lb.startswith("md") and lb[2:].isdigit():
            MD[int(lb[2:])] = float(r["value"])
        elif lb.startswith("n") and lb[1:].isdigit():
            N[int(lb[1:])] = float(r["value"])
    ys = list(range(2015, 2027))
    same("ppratio: years held, 2015 to 2026", (sorted(PM), sorted(MD)), (ys, ys))
    R = {y: PM[y] / MD[y] for y in ys}
    for y in ys:
        check(f"ppratio: {y} ratio as route 1", R[y], f[f"medratio_{y}"], tol=1e-12)
    check("ppratio: 2026 evening median as route 1", PM[2026], f["peak_median_2026"], tol=1e-9)
    check("ppratio: 2026 midday median as route 1", MD[2026], f["midday_median_2026"], tol=1e-9)
    same("ppratio: said: 68% (1.68), $33.97 against $20.17; 2015 to 2020 within 4%; the widest year 2026; wider each year from 2023 (26%, 45%, 61%, 68%)",
         (round(100 * (R[2026] - 1)), round(R[2026], 2), round(PM[2026], 2), round(MD[2026], 2), max(abs(R[y] - 1) for y in range(2015, 2021)) < 0.04,
          max(ys, key=R.get), all(R[y] > R[y - 1] for y in range(2024, 2027)), [round(100 * (R[y] - 1)) for y in range(2023, 2027)]),
         (68, 1.68, 33.97, 20.17, True, 2026, True, [26, 45, 61, 68]))
    same("ppratio: 2026 runs to 14 December (33,408 intervals, 348 days)", (N[2026], N[2026] / 96), (33408.0, 348.0))
    same("ppratio: said (a note): 2022's prices about twice 2024's", (round(PM[2022] / PM[2024], 1), round(MD[2022] / MD[2024], 1)), (2.2, 2.5))
    S.CHECKS.append("note ppratio: ratio by year " + str({y: round(R[y], 3) for y in ys}))
    src = ("Source: ERCOT real-time prices via ERW (ercot_peak_premium_annual). Median of the year's 15-minute prices at ERCOT's hub average, "
           "4 to 9 pm against noon to 4 pm, Central clock; 2026 to 14 December.")
    put({"id": "ppratio_bars", "kind": "bars",
         "title": "What power costs in Texas from 4 to 9 pm for each $1 it costs from noon to 4 pm, 2015 to 2026",
         "titleLines": 3, "source": src,
         "rows": [{"label": str(y), "value": round(R[y], 4), "display": f"${R[y]:.2f}" if y in (2015, 2020, 2022, 2026) else "",
                   "tone": "cardinal" if y == 2026 else "ink", "tick": y in (2015, 2018, 2021, 2024, 2026), "name": str(y)} for y in ys],
         "yMax": 1.85, "yTicks": [{"v": 0, "label": "0"}, {"v": 0.5, "label": "0.50"}, {"v": 1, "label": "1.00"}, {"v": 1.5, "label": "$1.50"}],
         "ref": {"v": 1.0, "label": "The same as midday"},
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "in the evening for each $1\nat midday, in"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": {"scale": 1.08}},
         "facts": {"question": "q650", "ratio": {str(y): R[y] for y in ys}}})
    put({"id": "ppratio_run", "kind": "run",
         "title": "Texas's typical power price in the evening and at midday, each year from 2015 to 2026",
         "titleLines": 3, "source": src + " The typical price is the median.",
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys) if y in (2015, 2018, 2021, 2024, 2026)],
         "runYMin": 0, "yMax": 66, "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "20"}, {"v": 40, "label": "40"}, {"v": 60, "label": "$60 a MWh"}],
         "series": [{"name": "4 to 9 pm", "tone": "cardinal", "values": [round(PM[y], 4) for y in ys], "nameV": 64},
                    {"name": "Noon to 4 pm", "tone": "mark", "values": [round(MD[y], 4) for y in ys], "nameV": 8}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a MWh from 4 to 9 pm in"},
         "endWords": ["2026: 68% more", "in the evening"],
         "endAt": {"px": 0.97, "py": 0.22},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": {"scale": 1.08}},
         "facts": {"question": "q650", "peak_median": {str(y): PM[y] for y in ys}, "midday_median": {str(y): MD[y] for y in ys}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    evening()
    with open(os.path.join(HERE, "specs_check_ai.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
        # --remake rewrites only this builder's own ids (the check above refuses an id another builder made)
        assert "--remake" in sys.argv or not os.path.exists(os.path.join(S.OUT, k + ".json")), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
