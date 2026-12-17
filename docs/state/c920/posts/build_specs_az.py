"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y50's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAZ.json. Nothing else is read.
Round Y50 kept one, for the trade, in the form the readers' faults left it (round_y50.md):
- Y44 (q988): in July 2026 companies bid $4.0 billion to win federal oil and gas leases in two New Mexico counties, Lea and Eddy.
  That made July the largest month for federal oil and gas revenue in ONRR's record from 2003: $5.8 billion, against $3.8 billion
  in May 2008, the next largest. Even without any lease bids, January to August 2026 brought in more than the same months of any
  year held: $11.3 billion, 32% more than 2025, as royalties on oil rose 38%.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_az.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_az.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersAZ.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")


# ---- Y44: federal oil and gas revenue, each month from January 2025 to August 2026, and January to August without lease bids (q988) -------
def fedrev():
    f = F["q988"]
    mm = {}; nb = {}
    for r in rows("q988"):
        if r["variable"] == "revenue, each month":
            mm[r["ts_utc"][:7]] = float(r["value"])
        elif r["variable"] == "revenue without bonuses, sum":
            nb[r["ts_utc"][:4]] = float(r["value"])
    M = [f"2025-{m:02d}" for m in range(1, 13)] + [f"2026-{m:02d}" for m in range(1, 9)]
    Y = [str(y) for y in range(2003, 2027)]
    same("fedrev: 20 months, January 2025 to August 2026; 24 years, 2003 to 2026", (sorted(mm), sorted(nb)), (M, Y))
    for m in M:
        check(f"fedrev: {m} as route 1", mm[m], f[f"month_usd_{m}"], tol=1e-9)
    for y in Y:
        check(f"fedrev: {y} without bids as route 1", nb[y], f[f"nobonus_usd_{y}"], tol=1e-9)
    same("fedrev: said: $4.0 billion bid in Lea and Eddy in July 2026; July $5.8 billion, the largest of 284 months from January 2003; May 2008 $3.8 billion next",
         (round(f["jul_2026_bonus_lea_eddy"] / 1e9, 1), round(mm["2026-07"] / 1e9, 1), f["month_rank_2026_07"], f["months_compared"], f["first_month"], f["month_second"],
          round(f["month_second_usd"] / 1e9, 1)),
         (4.0, 5.8, 1, 284, "2003-01", "2008-05", 3.8))
    same("fedrev: said: without bids $11.3 billion January to August 2026, 32% more than 2025, the most of 24 years; 2022 next ($11.0); oil royalties 38% more",
         (round(nb["2026"] / 1e9, 1), round(100 * (nb["2026"] / nb["2025"] - 1)), f["nobonus_rank_2026"], len(nb), f["nobonus_second_year"], round(nb["2022"] / 1e9, 1),
          round(f["royalties_oil_change_pct"]), max(nb, key=lambda y: nb[y])),
         (11.3, 32, 1, 24, "2022", 11.0, 38, "2026"))
    same("fedrev: Lea and Eddy each", (round(f["jul_2026_bonus_New Mexico_Lea"] / 1e9, 2), round(f["jul_2026_bonus_New Mexico_Eddy"] / 1e9, 2)), (2.25, 1.76))
    src = ("Source: US Office of Natural Resources Revenue, monthly revenue, via ERW (onrr_revenue_monthly): federal land and offshore, oil, gas, "
           "gas liquids and leases not yet producing; dollars of each year; August 2026 the newest month held.")
    b = lambda x: round(x / 1e9, 4)
    MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    put({"id": "fedrev_run", "kind": "run",
         "title": "What the federal government took in from oil and gas each month, January 2025 to August 2026",
         "titleLines": 2,
         "source": src.replace("Source:", "July 2026 includes $4.0 billion companies bid for leases in Lea and Eddy counties, New Mexico. Source:"),
         "x": M, "xTicks": [{"i": i, "label": lab} for i, lab in ((0, "Jan 2025"), (6, "Jul 2025"), (12, "Jan 2026"), (18, "Jul 2026"))],
         "runYMin": 0, "yMax": 6, "yTicks": [{"v": x, "label": f"${x} billion" if x == 6 else f"${x}"} for x in (0, 2, 4, 6)],
         "series": [{"name": "Each month", "tone": "cardinal", "values": [b(mm[m]) for m in M], "nameI": 3}],
         "ticker": {"prefix": "$", "decimals": 1, "suffix": "", "series": 0, "words": "billion that month"},
         "endWords": ["July 2026: $5.8 billion, the largest", "month since 2003 (May 2008: $3.8 billion)"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q988", "usd_billion": {m: mm[m] / 1e9 for m in M}, "month_labels": MN}})
    ys = Y[-12:]
    put({"id": "fedrev_bars", "kind": "bars",
         "title": "Federal oil and gas revenue without lease bids, January to August of each year",
         "titleLines": 2,
         "source": src.replace("Source:", "Lease bids left out: $5.0 billion in 2026, $0.1 billion in 2025. Source:"),
         "rows": [{"label": y if y in ("2015", "2020", "2026") else y[2:], "value": b(nb[y]), "display": f"{nb[y] / 1e9:.1f}",
                   "tone": "cardinal" if y == "2026" else "ink", "tick": True, "name": f"January to August {y}"} for y in ys],
         "yMax": 12, "yTicks": [{"v": x, "label": f"${x} billion" if x == 12 else f"${x}"} for x in (0, 4, 8, 12)],
         "ticker": {"prefix": "$", "decimals": 1, "suffix": "", "series": 0, "words": "billion, January to August:"},
         "holdRow": 11,
         "notes": [{"i": 7, "dx": 0, "dy": -10, "tone": "ink", "series": 0, "anchor": "center", "text": ["2022: 11.0"]},
                   {"i": 11, "dx": -6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2026: the most since 2003"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q988", "jan_aug_without_bids_usd": {y: nb[y] for y in Y}}})
    same("fedrev: bars 2015 to 2026, 2022 at row 7", (ys[0], ys[-1], ys[7]), ("2015", "2026", "2022"))
    same("fedrev: said: bids $5.0 billion in 2026, $0.1 billion in 2025", (round(f["bonus_jan_aug_usd_2026"] / 1e9, 1), round(f["bonus_jan_aug_usd_2025"] / 1e9, 1)), (5.0, 0.1))


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    fedrev()
    with open(os.path.join(HERE, "specs_check_az.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
