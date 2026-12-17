"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y67's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBQ.json. Nothing else is read.
Round Y67's one survivor (q1326) re-found finding H1 (q110, Part H: build_specs_h.py's outage_run, outage_map and outage_wo_map):
leaving out major event days, the average American electricity customer went without power for about two hours a year in
every year from 2015 to 2025 (1.9 to 2.2); counting them, from 3.5 hours (2015) to 11.0 (2024) and 4.5 (2025). H1 already
draws the run and 2025's map, so this builder adds only what H1 lacks, the state map of the average year 2015 to 2025
(outage_average_map), and checks the facts the round added (round_y67.md). No new finding number is taken.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bq.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bq.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBQ.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID
SQ = {"scale": 1.08}
NAME = {s: GRID[s][2] for s in GRID}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


def tile(s, value, display):
    return {"code": s, "name": NAME[s], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


def gap(s):
    return {"code": s, "col": GRID[s][0], "row": GRID[s][1]}


# ---- Y69: hours without power, with and without the storms (q1326) ------------------------------------------------------------
SRC_O = ("Hours without power per customer in a year (SAIDI) under the IEEE standard, each utility weighted by its customers; 'major event days' are the "
         "days of large storms and other events the standard sets apart; utilities reporting under another standard or none, mostly small, are left out "
         "(114 million customers counted in 2015, 131 million in 2025). Source: U.S. Energy Information Administration, Form EIA-861, via ERW "
         "(eia861_utility_reliability).")


def outage():
    f = F["q1326"]
    ys = [str(y) for y in range(2015, 2026)]
    w = {}; wo = {}; st = {}
    for r in rows("q1326"):
        s, y = r["label"].split()
        if r["variable"] == "ieee_saidi_with_med_weighted":
            (w if s == "US" else st.setdefault(s, {}))[y] = float(r["value"]) if s != "US" else float(r["value"])
        elif r["variable"] == "ieee_saidi_without_med_weighted":
            wo[y] = float(r["value"])
    for y in ys:
        check(f"outage: US with major events {y} as route 1", w[y], f[f"run_with_{y}"], tol=1e-9)
        check(f"outage: US without {y} as route 1", wo[y], f[f"run_without_{y}"], tol=1e-9)
        n8 = sorted(s for s in st if y in st[s] and st[s][y] > 8)
        check(f"outage: states over eight hours {y} as route 1", len(n8), f[f"run_count8_{y}"], tol=0)
        same(f"outage: the states over eight hours {y} as route 1", " ".join(n8), f[f"run_list8_{y}"])
    every8 = sorted(s for s in st if all(st[s].get(y, 0) > 8 for y in ys))
    full = sorted(s for s in st if all(y in st[s] for y in ys))
    mean = {s: sum(st[s][y] for y in ys) / len(ys) for s in full}
    yrs8 = {s: sum(1 for y in ys if st[s].get(y, 0) > 8) for s in st}
    same("outage: said: with major events 3.5 (2015) 4.5 8.4 5.8 4.9 7.6 7.9 5.6 6.1 11.0 (2024) 4.5 (2025); without 1.9 to 2.2 every year; states over eight hours "
         "4 4 11 11 5 14 12 10 13 19 6; West Virginia the only state over eight hours every year (10.1 to 19.4); Ohio 2.8, 8.5, 3.4; the 528 utilities of both "
         "end years 3.4 and 4.4 hours, 4 and 7 states; customers 114 and 131 million",
         ([half(w[y], 1) for y in ys], half(min(wo.values()), 1), half(max(wo.values()), 1), [f[f"run_count8_{y}"] for y in ys], every8,
          half(min(st["WV"].values()), 1), half(max(st["WV"].values()), 1), half(st["OH"]["2015"], 1), half(st["OH"]["2024"], 1), half(st["OH"]["2025"], 1),
          f["same_utilities"], half(f["same_hours_2015"], 1), half(f["same_hours_2025"], 1), f["same_count8_2015"], f["same_count8_2025"],
          half(f["run_customers_2015"] / 1e6), half(f["run_customers_2025"] / 1e6)),
         ([3.5, 4.5, 8.4, 5.8, 4.9, 7.6, 7.9, 5.6, 6.1, 11.0, 4.5], 1.9, 2.2, [4, 4, 11, 11, 5, 14, 12, 10, 13, 19, 6], ["WV"], 10.1, 19.4, 2.8, 8.5, 3.4,
          528, 3.4, 4.4, 4, 7, 114.0, 131.0))
    miss = sorted(s for s in GRID if s not in full)
    om = sorted(full, key=lambda s: (-mean[s], s))
    S.CHECKS.append("note outage maps: three measures proposed: (1) each state's hours without power a customer in 2025, storms counted; (2) its average year, "
                    "2015 to 2025, storms counted; (3) the number of years of the eleven it was over eight hours. (2) is drawn here; (1) is H1's outage_map: the "
                    "average year lets a reader find their state without one storm carrying it. (3) is in the facts (West Virginia 11 of 11). Tiles stop at 16 "
                    f"hours; over it: {', '.join(s for s in om if mean[s] > 16) or 'none'} (average), {', '.join(sorted(s for s in full if st[s]['2025'] > 16))} (2025).")
    us_mean = sum(w[y] for y in ys) / len(ys)
    put({"id": "outage_average_map", "kind": "tiles",
         "title": "Hours the average electricity customer went without power in a year, storms counted, averaged over 2015 to 2025, by state",
         "titleLines": 3, "source": SRC_O,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "hours a year,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 16.0,
         "tiles": [tile(s, round(min(mean[s], 16.0), 3), f"{mean[s]:.1f}") for s in om],
         "missing": [gap(s) for s in miss],
         "summary": {"display": f"{us_mean:.1f}", "name": "United States, hours a year"},
         "legend": {"fall": "", "rise": "hours a year: lightest 0, darkest 16 and over; grey, a year missing"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1326", "mean_hours_2015_2025": {s: mean[s] for s in om}, "years_over_8_hours": {s: yrs8[s] for s in sorted(yrs8)}}})
    h25 = [s for s in st if "2025" in st[s]]
    same("outage: six states over eight hours in 2025, the states of H1's outage_map", sum(1 for s in h25 if st[s]["2025"] > 8), 6)


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    outage()
    with open(os.path.join(HERE, "specs_check_bq.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
