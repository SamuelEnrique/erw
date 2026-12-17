"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y65's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBO.json. Nothing else is read.
Round Y65 kept two, in the form the readers' faults left them (round_y65.md):
- Y64 (q1282), kept for every reader: in September 2026 homes in 14 states and DC paid 20 cents or more for a kilowatt-hour,
  against 7 states in September 2019; the count was 6 to 11 from 2020 to 2024 and reached 15 in September 2025, the same 15
  as in 2026. Across the country homes paid 18.17 cents, 38% more than in September 2019 (13.16), in dollars as paid. The
  map lets every reader find her own state; three measures are proposed and two drawn.
- Y65 (q1283), kept for the trade: a gallon of heating oil cost American homes $6.19 in the week of 19 October 2026, the
  newest week the table holds, the most for that week of the 15 years from 2012 (2022: $5.70) and 76% more than a year
  before. Diesel, the nearest fuel, cost $5.02 in the week of 14 December 2026: 20% less than on 19 October, yet still the
  most for that week of the 15 years and 39% more than a year before.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bo.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bo.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBO.json"), encoding="utf-8"))["answers"]}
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


# ---- Y64: the states where homes paid 20 cents or more for a kilowatt-hour (q1282) -----------------------------------------------
SRC_P = ("Average price of electricity to homes in September of each year: the homes' revenue over their sales, so every charge on the bill is in it; "
         "cents a kilowatt-hour in dollars as paid (not adjusted for inflation); September 2026 is preliminary. DC counted as a state. "
         "Source: U.S. Energy Information Administration, Electric Power Monthly, via ERW (eia_retail_electricity_prices).")


def res20c():
    f = F["q1282"]
    p = {}
    for r in rows("q1282"):
        s, y = r["label"].split()
        p.setdefault(s, {})[y] = float(r["value"])
    ys = [str(y) for y in range(2019, 2027)]
    st = sorted(s for s in p if s != "US")
    same("res20c: 50 states and DC", (len(st), all(s in GRID for s in st)), (51, True))
    n20 = {y: sum(1 for s in st if p[s].get(y, 0) >= 20) for y in ys}
    for y in ys:
        check(f"res20c: states at 20 cents {y} as route 1", n20[y], f[f"states_20c_{y}"], tol=0)
        check(f"res20c: US {y} as route 1", p["US"][y], f[f"us_{y}"], tol=1e-9)
    l26 = sorted(s for s in st if p[s]["2026"] >= 20); l19 = sorted(s for s in st if p[s]["2019"] >= 20); l25 = sorted(s for s in st if p[s]["2025"] >= 20)
    same("res20c: said: 14 states and DC in September 2026 against 7 states in 2019; the same list in September 2025; 6 to 11 from 2020 to 2024; US 18.17 against 13.16, +38%; "
         "Hawaii 48.31 the most, Nevada 13.25 the least; Ohio 19.09 against 12.08",
         (len(l26), "DC" in l26, len(l19), "DC" in l19, l25 == l26, min(n20[y] for y in ys[1:6]), max(n20[y] for y in ys[1:6]), half(p["US"]["2026"], 2), half(p["US"]["2019"], 2),
          half(100 * (p["US"]["2026"] / p["US"]["2019"] - 1)), max(st, key=lambda s: p[s]["2026"]), half(max(p[s]["2026"] for s in st), 2),
          min(st, key=lambda s: p[s]["2026"]), half(min(p[s]["2026"] for s in st), 2), half(p["OH"]["2026"], 2), half(p["OH"]["2019"], 2)),
         (15, True, 7, False, True, 6, 11, 18.17, 13.16, 38.0, "HI", 48.31, "NV", 13.25, 19.09, 12.08))
    put({"id": "res20c_count_run", "kind": "run",
         "title": "States where homes paid 20 cents or more for a kilowatt-hour of electricity, each September from 2019 to 2026",
         "titleLines": 3, "source": SRC_P,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys)],
         "runYMin": 0, "yMax": 20, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15"},
                                              {"v": 20, "label": "20 states"}],
         "series": [{"name": "States at 20 cents or more", "tone": "cardinal", "values": [n20[y] for y in ys], "nameI": 4}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "states at 20 cents or more,"},
         "notes": [{"i": 0, "dx": 6, "dy": 14, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["7 in 2019"]},
                   {"i": 7, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["15 in 2026"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1282", "states_20c": n20, "list_2019": l19, "list_2026": l26, "us_cents": {y: p["US"][y] for y in ys}}})
    o26 = sorted(st, key=lambda s: (-p[s]["2026"], s))
    S.CHECKS.append("note res20c map: three measures proposed: (1) the price homes paid in September 2026, by state; (2) the cents added since September 2019; "
                    "(3) the first September a state reached 20 cents. (1) and (2) are drawn: (3) leaves 36 states blank. Hawaii (48.31) sits off the colour scale's top, "
                    "which stops at 30 cents, and the legend says so.")
    put({"id": "res20c_price_map", "kind": "tiles",
         "title": "What homes paid for a kilowatt-hour of electricity in September 2026, by state: 20 cents or more in 14 states and DC",
         "titleLines": 3, "source": SRC_P,
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "cents a kilowatt-hour,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 30.0,
         "tiles": [tile(s, round(min(p[s]["2026"], 30.0), 3), f"{p[s]['2026']:.0f}") for s in o26],
         "missing": [],
         "summary": {"display": f"{p['US']['2026']:.2f}", "name": "United States, cents"},
         "legend": {"fall": "", "rise": "cents a kWh: lightest 0, darkest 30 and over (Hawaii 48)"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1282", "cents_2026": {s: p[s]["2026"] for s in o26}}})
    up = {s: p[s]["2026"] - p[s]["2019"] for s in st}
    ou = sorted(st, key=lambda s: (-up[s], s))
    same("res20c rise map: every state paid more than in September 2019", min(up.values()) > 0, True)
    S.CHECKS.append(f"note res20c rise map: most added {ou[0]} {up[ou[0]]:.2f} cents, least {ou[-1]} {up[ou[-1]]:.2f}; Ohio {up['OH']:.2f}; US {p['US']['2026'] - p['US']['2019']:.2f}")
    put({"id": "res20c_rise_map", "kind": "tiles",
         "title": "How many more cents homes paid for a kilowatt-hour in September 2026 than in September 2019, by state",
         "titleLines": 3, "source": SRC_P,
         "ticker": {"prefix": "+", "decimals": 2, "suffix": "", "series": 0, "words": "cents a kilowatt-hour,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 12.0,
         "tiles": [tile(s, round(min(up[s], 12.0), 3), f"+{up[s]:.0f}") for s in ou],
         "missing": [],
         "summary": {"display": f"+{p['US']['2026'] - p['US']['2019']:.2f}", "name": "United States, cents"},
         "legend": {"fall": "", "rise": "cents added: lightest 0, darkest 12 and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1282", "cents_added": {s: up[s] for s in ou}}})


# ---- Y65: heating oil and diesel (q1283) ----------------------------------------------------------------------------------
SRC_H = ("Average price of a gallon of No. 2 heating oil delivered to homes (the states EIA surveys in the heating season) and of on-highway diesel at the pump, "
         "the US, the Monday of the same week of each year; dollars as paid, taxes included. The heating oil table's newest week is 19 October 2026. "
         "Source: U.S. Energy Information Administration, Heating Oil and Propane Update and Gasoline and Diesel Fuel Update, via ERW "
         "(eia_heating_fuel_prices_weekly, eia_retail_fuel_prices).")


def heatoil():
    f = F["q1283"]
    h, d, dn, dates = {}, {}, {}, {}
    for r in rows("q1283"):
        k, y = r["label"].split()
        {"heating_oil": h, "diesel": d, "diesel_newest": dn}[k][y] = float(r["value"])
        if k == "diesel_newest":
            dates[y] = r["ts_utc"][:10]
    ys = sorted(h)
    for y in ys:
        check(f"heatoil: heating oil {y} as route 1", h[y], f[f"heating_oil_{y}"], tol=1e-9)
        check(f"heatoil: diesel {y} as route 1", d[y], f[f"diesel_{y}"], tol=1e-9)
    for y in dn:
        check(f"heatoil: diesel newest week {y} as route 1", dn[y], f[f"diesel_newest_week_{y}"], tol=1e-9)
    before = {y: h[y] for y in ys if y != "2026"}
    same("heatoil: said: $6.19 week of 19 October 2026, the most of 15 from 2012; before 2022 $5.70; +76% on $3.53; diesel $6.28 that week; "
         "diesel week of 14 December $5.02, most of 15, +39% on $3.61, -20% on 19 October; 2022 second at $4.60",
         (f["date_2026"], half(h["2026"], 2), len(ys), ys[0], max(h, key=h.get), max(before, key=before.get), half(before[max(before, key=before.get)], 2),
          half(100 * (h["2026"] / h["2025"] - 1)), half(h["2025"], 2), half(d["2026"], 2), dates["2026"], half(dn["2026"], 2), max(dn, key=dn.get), len(dn),
          half(100 * (dn["2026"] / dn["2025"] - 1)), half(dn["2025"], 2), half(f["diesel_newest_vs_oct19_pct"]),
          sorted(dn, key=lambda y: -dn[y])[1], half(sorted(dn.values())[-2], 2)),
         ("2026-10-19", 6.19, 15, "2012", "2026", "2022", 5.7, 76.0, 3.53, 6.28, "2026-12-14", 5.02, "2026", 15, 39.0, 3.61, -20.0, "2022", 4.6))
    put({"id": "heatoil_october_run", "kind": "run",
         "title": "A gallon of heating oil for homes and of diesel at the pump, the week of 19 October, each year from 2012 to 2026",
         "titleLines": 3, "source": SRC_H,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys) if i % 2 == 0],
         "runYMin": 0, "yMax": 7, "yTicks": [{"v": 0, "label": "$0"}, {"v": 2, "label": "$2"}, {"v": 4, "label": "$4"}, {"v": 6, "label": "$6"},
                                             {"v": 7, "label": "$7 a gallon"}],
         "series": [{"name": "Diesel at the pump", "tone": "mark", "values": [d[y] for y in ys], "nameI": 4},
                    {"name": "Heating oil for homes", "tone": "cardinal", "values": [h[y] for y in ys], "nameI": 9}],
         "noBand": True,
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 1, "words": "a gallon of heating oil,"},
         "notes": [{"i": 14, "dx": -8, "dy": -12, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["$6.19"]},
                   {"i": 10, "dx": 0, "dy": -12, "tone": "cardinal", "series": 1, "anchor": "center", "text": ["$5.70"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1283", "heating_oil": h, "diesel": d}})
    yb = [str(y) for y in range(2019, 2027)]
    brs = [{"label": y, "value": dn[y], "display": f"${dn[y]:.2f}", "tone": "cardinal" if y == "2026" else "mark", "tick": True,
            "name": f"{y}: diesel ${dn[y]:.2f} a gallon in the week of {dates[y]}"} for y in yb]
    put({"id": "diesel_december_bars", "kind": "bars",
         "title": "A gallon of diesel at the pump in mid-December, each year from 2019 to 2026",
         "titleLines": 2, "source": SRC_H.replace("the Monday of the same week of each year", "the Monday of the week of 14 December 2026 and of the same week of each year"),
         "rows": brs, "yMax": 6,
         "yTicks": [{"v": 0, "label": "$0"}, {"v": 2, "label": "$2"}, {"v": 4, "label": "$4"}, {"v": 6, "label": "$6 a gallon"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon of diesel,"},
         "notes": [{"i": 7, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["$5.02"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1283", "diesel_mid_december": {y: dn[y] for y in yb}, "dates": {y: dates[y] for y in yb}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    res20c()
    heatoil()
    with open(os.path.join(HERE, "specs_check_bo.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
