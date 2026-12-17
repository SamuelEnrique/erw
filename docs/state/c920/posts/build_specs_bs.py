"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y69's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBS.json. Nothing else is read.
Round Y69 kept two for the trade (round_y69.md), each mended after its faults were checked:
- Y73 (q1361): what homes pay for a kilowatt-hour rose 9.6% on the year in January 2026 and 0.7% in September; over the twelve
  months to September 5.9%, a tenth or more in 10 states and DC.
- Y74 (q1368): at 8 of the 20 largest grid operators last winter's busiest day used more electricity than the summer's, against
  2 of 21 in the winter of 2019 to 2020; the lower 48's busiest winter day came within 5.5% of summer's, against 14.2%.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bs.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bs.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBS.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID
SQ = {"scale": 1.08}
NAME = {s: GRID[s][2] for s in GRID}
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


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


# ---- Y73: what homes pay, on the year, month by month (q1361) -------------------------------------------------------------------
SRC_P = ("Average price of electricity to homes (revenue over sales, every charge on the bill), dollars as paid; each month against the same month a year "
         "before; twelve months are October to September, each month weighted by what homes bought; 2026 preliminary. Source: U.S. Energy Information "
         "Administration, Electric Power Monthly, via ERW (eia_retail_electricity_prices, eia_retail_sales_monthly).")


def homeprice():
    f = F["q1361"]
    us = {}; sep = {}; tw = {}
    for r in rows("q1361"):
        lab = r["label"].split()
        if r["variable"] == "retail_price" and lab[0] == "US" and len(lab) == 2 and len(lab[1]) == 7:
            us[lab[1]] = float(r["value"])
        elif r["variable"] == "retail_price" and len(lab) == 2 and len(lab[1]) == 4:
            sep[(lab[0], lab[1])] = float(r["value"])
        elif r["variable"] == "retail_price_twelve_months":
            tw[(lab[0], lab[2])] = float(r["value"])
    ms = [f"{y}-{m:02d}" for y in (2025, 2026) for m in range(1, 13) if not (y == 2026 and m > 9)]
    yoy = {k: 100 * (us[k] / us[f"{int(k[:4]) - 1}{k[4:]}"] - 1) for k in ms}
    for k in ms:
        check(f"homeprice: US on the year {k} as route 1", yoy[k], f[f"us_yoy_{k}"], tol=1e-9)
    st = sorted(s for (s, y) in tw if y == "2026" and s != "US")
    ch = {s: 100 * (tw[(s, "2026")] / tw[(s, "2025")] - 1) for s in st}
    for s in st:
        check(f"homeprice: {s} twelve months as route 1", ch[s], f[f"twelve_{s}"], tol=1e-9)
    t10 = sorted(s for s in st if ch[s] >= 10)
    same("homeprice: the 11 at a tenth or more over twelve months as route 1", " ".join(t10), f["twelve_list10_2026"])
    sch = {s: 100 * (sep[(s, "2026")] / sep[(s, "2025")] - 1) for s in sorted({s for (s, y) in sep if s != "US"})}
    same("homeprice: said: on the year +9.6 (Jan 2026) +7.6 +9.2 +9.7 +6.4 +5.2 +5.3 +3.4 +0.7 (Sep); 2025 from +1.9 to +7.3; states up a tenth 20 20 20 18 12 9 14 10 4; "
         "twelve months +5.9 (+4.3 the year before), 10 states and DC, 2 fell (CT NV), CO NM missing; Ohio 19.09 against 17.53 and +11.5 over twelve months",
         ([half(yoy[f"2026-{m:02d}"], 1) for m in range(1, 10)], half(min(yoy[k] for k in ms if k < "2026"), 1), half(max(yoy[k] for k in ms if k < "2026"), 1),
          [f[f"count10_2026-{m:02d}"] for m in range(1, 10)], half(f["twelve_us_2026"], 1), half(f["twelve_us_2025"], 1), len(t10), "DC" in t10,
          f["twelve_fell_2026"], f["twelve_missing_2026"], half(sep[("OH", "2026")] / 10, 2), half(sep[("OH", "2025")] / 10, 2), half(ch["OH"], 1)),
         ([9.6, 7.6, 9.2, 9.7, 6.4, 5.2, 5.3, 3.4, 0.7], 1.9, 7.3, [20, 20, 20, 18, 12, 9, 14, 10, 4], 5.9, 4.3, 11, True, "CT NV", "CO NM", 19.09, 17.53, 11.5))
    put({"id": "homeprice_yoy_run", "kind": "run",
         "title": "How much more American homes paid for a kilowatt-hour of electricity than a year before, each month, January 2025 to September 2026",
         "titleLines": 3, "source": SRC_P,
         "x": [f"{MON[int(k[5:]) - 1]} {k[:4]}" for k in ms], "xTicks": [{"i": i, "label": f"{MON[int(k[5:]) - 1]} {k[2:4]}"} for i, k in enumerate(ms) if k[5:] in ("01", "07")],
         "runYMin": 0, "yMax": 12, "yTicks": [{"v": 0, "label": "0"}, {"v": 4, "label": "4"}, {"v": 8, "label": "8"}, {"v": 12, "label": "12% more"}],
         "series": [{"name": "Against the same month a year before", "tone": "cardinal", "values": [yoy[k] for k in ms], "nameI": 3}],
         "noBand": True,
         "ticker": {"prefix": "+", "decimals": 1, "suffix": "%", "series": 0, "words": "on the year,"},
         "notes": [{"i": 12, "dx": 0, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["+9.6%, January 2026"]},
                   {"i": 20, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["+0.7%, September"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1361", "us_on_the_year_pct": yoy, "states_up_a_tenth_2026": {f"2026-{m:02d}": f[f"count10_2026-{m:02d}"] for m in range(1, 10)},
                   "twelve_months_us_pct": f["twelve_us_2026"]}})
    miss = sorted(s for s in GRID if s not in st)
    o = sorted(st, key=lambda s: (-ch[s], s))
    S.CHECKS.append("note homeprice maps: three measures proposed: (1) the change over the twelve months October 2025 to September 2026 against the twelve before; "
                    "(2) September 2026 against September 2025; (3) the cents a kilowatt-hour in the twelve months. (1) and (2) are drawn: (1) is the finding, "
                    "(2) shows how one month misleads; (3) is a level, Y64's. Tiles stop at 0 and at 15%; below 0: "
                    f"{', '.join(s for s in o if ch[s] < 0)} (twelve months), {', '.join(sorted(s for s in sch if sch[s] < 0))} (September); grey: {', '.join(miss)}.")
    put({"id": "homeprice_twelve_map", "kind": "tiles",
         "title": "How much more homes paid for a kilowatt-hour in the twelve months to September 2026 than in the twelve before, by state",
         "titleLines": 3, "source": SRC_P,
         "ticker": {"prefix": "+", "decimals": 1, "suffix": "%", "series": 0, "words": "over twelve months,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 15.0,
         "tiles": [tile(s, round(max(min(ch[s], 15.0), 0.0), 3), f"{ch[s]:+.0f}") for s in o],
         "missing": [gap(s) for s in miss],
         "summary": {"display": f"+{f['twelve_us_2026']:.1f}%", "name": "United States"},
         "legend": {"fall": "", "rise": "% more: lightest 0 or less, darkest 15 and over; grey, months missing"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1361", "twelve_months_pct": {s: ch[s] for s in o}}})
    os_ = sorted(sch, key=lambda s: (-sch[s], s))
    put({"id": "homeprice_sept_map", "kind": "tiles",
         "title": "How much more homes paid for a kilowatt-hour in September 2026 than in September 2025, by state",
         "titleLines": 3, "source": SRC_P,
         "ticker": {"prefix": "+", "decimals": 1, "suffix": "%", "series": 0, "words": "September on the year,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 15.0,
         "tiles": [tile(s, round(max(min(sch[s], 15.0), 0.0), 3), f"{sch[s]:+.0f}") for s in os_],
         "missing": [gap(s) for s in sorted(GRID) if s not in sch],
         "summary": {"display": f"+{f['us_pct']:.1f}%", "name": "United States"},
         "legend": {"fall": "", "rise": "% more: lightest 0 or less, darkest 15 and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1361", "september_pct": {s: sch[s] for s in os_}}})


# ---- Y74: winter's busiest day against summer's (q1368) ---------------------------------------------------------------------------
SRC_W = ("The busiest day: a grid operator's demand totalled over the day, MWh, as EIA sums its hours; winter is December to February, summer June to "
         "August before it; the large operators are those whose summer's busiest day was 100,000 MWh or more. Source: U.S. Energy Information "
         "Administration, Hourly Electric Grid Monitor (Form EIA-930), via ERW (eia930_daily_demand).")
WN = {"BPAT": "Bonneville Power Administration", "CPLE": "Duke Energy Progress East", "DUK": "Duke Energy Carolinas", "ERCO": "ERCOT", "FPC": "Duke Energy Florida",
      "LGEE": "LG&E and KU", "SOCO": "Southern Company", "TVA": "Tennessee Valley Authority"}


def winter():
    f = F["q1368"]
    sea = {}; us = {}
    for r in rows("q1368"):
        lab = r["label"].split()
        if r["variable"] == "demand_mwh_season_max":
            sea[(lab[0], lab[1], lab[2])] = float(r["value"])
        elif lab[0] == "US48" and len(lab) == 3 and lab[1] in ("winter", "summer"):
            us[(lab[1], lab[2])] = float(r["value"])
    ys = [str(y) for y in range(2019, 2026)]
    big = {y: sorted({b for (b, k, yy) in sea if yy == y}) for y in ys}
    hit = {y: [b for b in big[y] if sea[(b, "winter", y)] > sea[(b, "summer", y)]] for y in ys}
    idx = {y: 100 * us[("winter", y)] / us[("summer", y)] for y in ys}
    for y in ys:
        check(f"winter: large held {y} as route 1", len(big[y]), f[f"run_big_held_{y}"], tol=0)
        same(f"winter: the large with a busier winter {y} as route 1", " ".join(hit[y]), f[f"run_big_list_{y}"])
        check(f"winter: the lower 48 {y} as route 1", idx[y] - 100, f[f"run_us48_pct_{y}"], tol=1e-9)
    same("winter: said: large 2 6 6 9 10 10 8 of 21 21 20 20 21 21 20; all operators 17 23 17 28 24 27 23; the lower 48 -14.2 -7.9 -8.2 -5.2 -3.3 +2.0 -5.5; "
         "2025-26 the eight named",
         ([len(hit[y]) for y in ys], [len(big[y]) for y in ys], [f[f"run_count_{y}"] for y in ys], [half(idx[y] - 100, 1) for y in ys], hit["2025"]),
         ([2, 6, 6, 9, 10, 10, 8], [21, 21, 20, 20, 21, 21, 20], [17, 23, 17, 28, 24, 27, 23], [-14.2, -7.9, -8.2, -5.2, -3.3, 2.0, -5.5],
          ["BPAT", "CPLE", "DUK", "ERCO", "FPC", "LGEE", "SOCO", "TVA"]))
    lab = [f"{y[2:]}-{int(y[2:]) + 1}" for y in ys]
    brs = [{"label": f"Winter {lab[i]}", "value": len(hit[y]), "display": f"{len(hit[y])} of {len(big[y])}", "tone": "cardinal" if y == "2025" else "mark", "tick": True,
            "name": f"winter {y} to {int(y) + 1}: {len(hit[y])} of {len(big[y])} large operators busier in winter"} for i, y in enumerate(ys)]
    put({"id": "winter_large_count_bars", "kind": "bars",
         "title": "Large grid operators whose busiest winter day used more electricity than their busiest day of the summer before, each winter from 2019 to 2026",
         "titleLines": 3, "source": SRC_W,
         "rows": brs, "yMax": 12, "yTicks": [{"v": 0, "label": "0"}, {"v": 4, "label": "4"}, {"v": 8, "label": "8"}, {"v": 12, "label": "12 operators"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "large operators busier in winter,"},
         "notes": [{"i": 0, "dx": 0, "dy": -10, "tone": "mark", "series": 0, "anchor": "left", "text": ["2 of 21"]},
                   {"i": 6, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["8 of 20"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1368", "large_busier_in_winter": {y: hit[y] for y in ys}, "large_held": {y: len(big[y]) for y in ys},
                   "names_2025_26": [WN[b] for b in hit["2025"]], "hourly_check": "16 of the 23 operators with a busier winter day of 2025 to 2026 also had a higher winter hour; ERCOT did not"}})
    put({"id": "us48_winter_summer_run", "kind": "run",
         "title": "The lower 48's busiest winter day against its busiest day of the summer before, where the summer's is 100, each winter from 2019 to 2026",
         "titleLines": 3, "source": SRC_W,
         "x": lab, "xTicks": [{"i": i, "label": l} for i, l in enumerate(lab)],
         "runYMin": 80, "yMax": 105, "yTicks": [{"v": 80, "label": "80"}, {"v": 90, "label": "90"}, {"v": 100, "label": "100, summer's busiest day"}, {"v": 105, "label": "105"}],
         "series": [{"name": "The lower 48, busiest winter day", "tone": "cardinal", "values": [idx[y] for y in ys], "nameI": 2}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "winter's busiest day,\nsummer's = 100"},
         "notes": [{"i": 0, "dx": 6, "dy": 14, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["85.8"]},
                   {"i": 5, "dx": 0, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["102.0"]},
                   {"i": 6, "dx": -8, "dy": 14, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["94.5"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1368", "us48_winter_over_summer": idx}})
    same("winter: the notes 85.8, 102.0, 94.5", [half(idx[y], 1) for y in ("2019", "2024", "2025")], [85.8, 102.0, 94.5])


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    homeprice(); winter()
    with open(os.path.join(HERE, "specs_check_bs.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
