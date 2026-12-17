"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y23's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersX.json. Nothing else is read.
Round Y23 kept two:
- Y1, for every reader (survives R0): Blue Mesa (q401, Part W, extended after the round). Mended: the newest day held named first;
  the unit in gallons; the year's releases were less than the year before's, so the fall did not come from larger releases.
- Y2, for the trade: Texas's reserve prices (q446). Mended: the least of the nine years held leads (2023 is not the only baseline);
  most of the fall came before ERCOT's market changed on 5 December 2025 (January to October 2025 already $2.79).
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_y.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_y.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {}
for nm_ in ("answersW.json", "answersY.json"):
    J.update({a["id"]: a for a in json.load(open(os.path.join(S.ANS, nm_), encoding="utf-8"))["answers"]})
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


# ---- Y1: Blue Mesa (q401) ---------------------------------------------------------------------------------------------------------
def bluemesa():
    f = F["q401"]
    B = {int(r["role"][2:]): float(r["value"]) for r in rows("q401") if r["role"].startswith("bm") and r["role"][2:].isdigit()}
    ys = sorted(B)
    for y in ys:
        check(f"bluemesa: {y} as route 1", B[y], f[f"bm_{y}"])
    same("bluemesa: 58 years, 1969 to 2026, 2026 the least, 140 thousand af, -65%",
         (len(ys), ys[0], ys[-1], min(B, key=B.get), round(B[2026] / 1e3), round((B[2026] / B[2025] - 1) * 100)), (58, 1969, 2026, 2026, 140, -65))
    same("bluemesa: released less than the year before (886 against 1,100 ft3/s)", (round(f["bm_release_mean_2026"]), round(f["bm_release_mean_2025"]), f["bm_release_mean_2026"] < f["bm_release_mean_2025"]), (886, 1100, True))
    ymx = max(B, key=B.get)
    S.CHECKS.append(f"note bluemesa: the most on 22 October was {B[ymx] / 1e3:.0f} thousand af in {ymx}")
    src = ("Source: Bureau of Reclamation (Upper Colorado Basin hydrodata, provisional) via ERW (usbr_crsp_reservoirs_daily). Blue Mesa Reservoir's storage on 22 October "
           "of each year held, 1969 to 2026; 22 October 2026 is the newest day held. An acre-foot is about 326,000 gallons.")
    xs = [str(y) for y in ys]
    put({"id": "bluemesa_run", "kind": "run",
         "title": "Water held in Colorado's Blue Mesa reservoir on 22 October of each year, 1969 to 2026",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("1969", "1980", "1990", "2000", "2010", "2026")],
         "runYMin": 0, "yMax": 900, "yTicks": [{"v": 0, "label": "0"}, {"v": 300, "label": "300"}, {"v": 600, "label": "600"}, {"v": 900, "label": "900 thousand acre-feet"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(B[y] / 1e3, 3) for y in ys]}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " thousand acre-feet", "series": 0, "words": "held on 22 October"},
         "endWords": ["The least of the 58 years held,", f"{(B[2026] / B[2025] - 1) * 100:.0f}% on 2025"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q401", "acre_feet_22_october": {str(y): B[y] for y in ys}}})
    bars = ((ymx, f"22 October {ymx}, the most"), (2025, "22 October 2025"), (2026, "22 October 2026"))
    put({"id": "bluemesa_bars", "kind": "bars",
         "title": "Water held in Colorado's Blue Mesa reservoir on 22 October: the most of 58 years, 2025, and 2026",
         "titleLines": 3, "source": src,
         "rows": [{"label": lab, "value": round(B[y] / 1e3, 3), "display": f"{B[y] / 1e3:.0f} thousand acre-feet", "tone": "cardinal" if y == 2026 else ("mark" if y == ymx else "ink"),
                   "tick": True, "name": lab} for y, lab in bars],
         "yMax": 900, "yTicks": [{"v": 0, "label": "0"}, {"v": 300, "label": "300"}, {"v": 600, "label": "600"}, {"v": 900, "label": "900 thousand acre-feet"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " thousand acre-feet", "series": 0, "words": "held:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q401", "acre_feet": {str(y): B[y] for y, _ in bars}}})


# ---- Y2: Texas's reserve prices (q446) ------------------------------------------------------------------------------------------------
def reserve():
    f = F["q446"]
    W = collections.defaultdict(lambda: [0.0, 0.0])
    for r in rows("q446"):
        s_, y = r["role"].rsplit("_", 1); h = float(r["label"].split("weight ")[1].split(" ")[0])
        W[(s_, int(y))][0] += float(r["value"]) * h; W[(s_, int(y))][1] += h
    M = {k: a / b for k, (a, b) in W.items()}
    rrs = {y: M[("RRS", y)] for s_, y in M if s_ == "RRS"}
    for (s_, y), v in M.items():
        check(f"reserve: {s_} {y} as route 1", v, f[f"{s_}_{y}"], tol=1e-9)
    same("reserve: RRS 1.61, 24.50, 2.79; 2026 the least of nine years 2018 to 2026; -93%",
         (round(rrs[2026], 2), round(rrs[2023], 2), round(rrs[2025], 2), min(rrs, key=rrs.get), len(rrs), min(rrs), round((rrs[2026] / rrs[2023] - 1) * 100)), (1.61, 24.5, 2.79, 2026, 9, 2018, -93))
    src = ("Source: ERCOT (day-ahead market clearing prices for capacity) via ERW (ercot_as_prices_monthly). Responsive reserve, US dollars for each megawatt held for an hour, "
           "January to October of each year, the monthly means weighted by hours. ERCOT's market changed on 5 December 2025.")
    ys = [2022, 2023, 2024, 2025, 2026]
    S.CHECKS.append(f"note reserve: the run draws 2022 to 2026; 2018 to 2021 are held ({', '.join(f'{y} {rrs[y]:.2f}' for y in range(2018, 2022))}); 2021's $371.60 would flatten the rest on one scale")
    xs = [str(y) for y in ys]
    put({"id": "reserve_run", "kind": "run",
         "title": "What Texas's grid paid a day ahead to hold power in reserve (responsive reserve), January to October, 2022 to 2026",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs)],
         "runYMin": 0, "yMax": 30, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "$30 a MW an hour"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(rrs[y], 4) for y in ys]}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": " a MW an hour", "series": 0, "words": "responsive reserve"},
         "endWords": ["The least of the nine years held,", "from 2018"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q446", "usd_per_mw_hour": {str(y): rrs[y] for y in sorted(rrs)}}})
    bars = ((2023, "Jan to Oct 2023"), (2025, "Jan to Oct 2025, before the change"), (2026, "Jan to Oct 2026"))
    put({"id": "reserve_bars", "kind": "bars",
         "title": "What Texas's grid paid a day ahead to hold power in reserve (responsive reserve): 2023, 2025 and 2026",
         "titleLines": 3, "source": src,
         "rows": [{"label": lab, "value": round(rrs[y], 4), "display": f"${rrs[y]:.2f}", "tone": "cardinal" if y == 2026 else "ink", "tick": True, "name": lab} for y, lab in bars],
         "yMax": 30, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "$30 a MW an hour"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": " a MW an hour", "series": 0, "words": "responsive reserve:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q446", "usd_per_mw_hour": {str(y): rrs[y] for y, _ in bars}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    bluemesa(); reserve()
    with open(os.path.join(HERE, "specs_check_y.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
        assert not os.path.exists(os.path.join(S.OUT, k + ".json")), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
