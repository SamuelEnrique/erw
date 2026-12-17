"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y68's four kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBR.json. Nothing else is read.
Round Y68 kept four for the trade (round_y68.md), each after its faults were checked:
- Y69 (q1358): from 2014 to 2024 China added 4,375 TWh of yearly generation, about all the US generated in 2024 (4,393 TWh).
- Y70 (q1344): American homes bought 16 TWh more electricity than businesses in 2025, the smallest gap since 2001.
- Y71 (q1341): 15 of 53 grid operators had a day in 2026 at least 1% busier than any of 2019 to 2025; the lower 48 none.
- Y72 (q1345): factories paid 10 cents or more a kilowatt-hour in 18 states, January to September 2026, against 12 in 2025.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_br.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_br.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBR.json"), encoding="utf-8"))["answers"]}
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


def ticks(top, step, unit):
    out = [{"v": v, "label": f"{v:,}"} for v in range(0, top + 1, step)]
    out[-1]["label"] = f"{top:,} {unit}"
    return out


# ---- Y69: China's ten years against the whole US (q1358) ------------------------------------------------------------------------
SRC_W = ("Electricity generated in a year (net generation), by country, terawatt-hours (a TWh is a billion kilowatt-hours); EIA's newest year is 2024. "
         "Source: U.S. Energy Information Administration, International Energy Statistics, via ERW (eia_world_electricity_annual).")
COUNTRY = {"CHN": "China", "IND": "India", "USA": "United States", "IDN": "Indonesia", "VNM": "Vietnam", "BRA": "Brazil"}


def china():
    f = F["q1358"]
    g = {}
    for r in rows("q1358"):
        if r["variable"] == "generation_twh":
            c, y = r["label"].split()
            g.setdefault(c, {})[y] = float(r["value"])
    ys = [str(y) for y in range(2014, 2025)]
    for c in ("CHN", "USA"):
        for y in ys:
            check(f"china: {c} {y} as route 1", g[c][y], f[f"{c}_run_{y}"], tol=1e-9)
    add = {c: g[c]["2024"] - g[c]["2014"] for c in g if "2014" in g[c] and "2024" in g[c]}
    top6 = sorted(add, key=lambda c: (-add[c], c))[:6]
    same("china: the six that added most as route 1", " ".join(top6), f["added_top6"])
    for c in top6:
        check(f"china: {c} added as route 1", add[c], f[f"{c}_added_twh"], tol=1e-9)
    same("china: said: China 5,786 (2014) to 10,162 (2024), +4,375; the US 4,105 to 4,393, +288, +7%; India +724; 99 countries at 10 TWh in 2014, 14 grew by half",
         (half(g["CHN"]["2014"]), half(g["CHN"]["2024"]), half(add["CHN"]), half(g["USA"]["2014"]), half(g["USA"]["2024"]), half(add["USA"]),
          half(100 * (g["USA"]["2024"] / g["USA"]["2014"] - 1)), half(add["IND"]), f["held"], f["count"]),
         (5786.0, 10162.0, 4375.0, 4105.0, 4393.0, 288.0, 7.0, 724.0, 99, 14))
    put({"id": "china_us_generation_run", "kind": "run",
         "title": "Electricity generated in a year, China and the United States, 2014 to 2024",
         "titleLines": 2, "source": SRC_W,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys) if i % 2 == 0],
         "runYMin": 0, "yMax": 12000, "yTicks": ticks(12000, 3000, "TWh"),
         "series": [{"name": "United States", "tone": "ink", "values": [g["USA"][y] for y in ys], "nameI": 1},
                    {"name": "China", "tone": "cardinal", "values": [g["CHN"][y] for y in ys], "nameI": 1}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 1, "words": "TWh China generated,"},
         "notes": [{"i": 10, "dx": -8, "dy": -12, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["10,162", "4,375 more than 2014"]},
                   {"i": 10, "dx": -8, "dy": 16, "tone": "ink", "series": 0, "anchor": "right", "text": ["4,393, all of the US"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.1)},
         "facts": {"question": "q1358", "twh": {c: g[c] for c in ("CHN", "USA")}, "added_2014_2024": {c: add[c] for c in top6}}})
    brs = [{"label": COUNTRY[c], "value": add[c], "display": f"{add[c]:,.0f}", "tone": "cardinal" if c == "CHN" else ("ink" if c == "USA" else "mark"), "tick": True,
            "name": f"{COUNTRY[c]}: {add[c]:,.0f} TWh more in 2024 than in 2014"} for c in top6]
    put({"id": "generation_added_bars", "kind": "bars",
         "title": "How much more electricity each country generated in 2024 than in 2014: the six that added the most",
         "titleLines": 3, "source": SRC_W,
         "rows": brs, "yMax": 5000, "yTicks": ticks(5000, 1000, "TWh"),
         "ticker": {"prefix": "+", "decimals": 0, "suffix": "", "series": 0, "words": "TWh added,"},
         "notes": [{"i": 0, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["China +4,375: about all the US made in 2024 (4,393)"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1358", "added_2014_2024": {c: add[c] for c in top6}, "us_2024_twh": g["USA"]["2024"]}})


# ---- Y70: homes against businesses (q1344) --------------------------------------------------------------------------------------
SRC_S = ("Electricity sold to homes (residential) and to businesses (commercial: shops, offices, schools, hospitals and data centres; factories are counted "
         "apart, as industrial), the whole of each year, terawatt-hours. Source: U.S. Energy Information Administration, Electric Power Monthly (Form EIA-861M), "
         "via ERW (eia_retail_sales_monthly).")


def homes_business():
    f = F["q1344"]
    v = {"COM": {}, "RES": {}}
    for r in rows("q1344"):
        if r["variable"] == "retail_sales_year":
            _, k, _, y = r["label"].split()
            v[k][y] = float(r["value"])
    ys = [str(y) for y in range(2001, 2026)]
    for y in ys:
        check(f"homes_business: businesses {y} as route 1", v["COM"][y], f[f"us_com_year_twh_{y}"], tol=1e-9)
        check(f"homes_business: homes {y} as route 1", v["RES"][y], f[f"us_res_year_twh_{y}"], tol=1e-9)
    gp = {y: v["RES"][y] - v["COM"][y] for y in ys}
    smallest = min(ys, key=lambda y: (gp[y], y))
    same("homes_business: the smallest gap as route 1", smallest, f["year_gap_smallest"])
    same("homes_business: said: the gap 119 (2001) ... 79 (2019), 177 (2020), 142, 118, 42, 32, 16 (2025), the smallest; before 2020 the smallest 26 (2017); "
         "2025 homes 1,519, businesses 1,503",
         ([half(gp[y]) for y in ys], smallest, min((y for y in ys if y < "2020"), key=lambda y: gp[y]), half(min(gp[y] for y in ys if y < "2020")),
          half(v["RES"]["2025"]), half(v["COM"]["2025"])),
         ([119.0, 161.0, 77.0, 62.0, 84.0, 52.0, 56.0, 45.0, 58.0, 116.0, 95.0, 47.0, 58.0, 55.0, 43.0, 44.0, 26.0, 87.0, 79.0, 177.0, 142.0, 118.0, 42.0, 32.0, 16.0],
          "2025", "2017", 26.0, 1519.0, 1503.0))
    put({"id": "homes_business_run", "kind": "run",
         "title": "Electricity bought in a year by American homes and by businesses, 2001 to 2025",
         "titleLines": 2, "source": SRC_S,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys) if i % 4 == 0],
         "runYMin": 0, "yMax": 1600, "yTicks": ticks(1600, 400, "TWh"),
         "series": [{"name": "Homes", "tone": "ink", "values": [v["RES"][y] for y in ys], "nameI": 2},
                    {"name": "Businesses", "tone": "cardinal", "values": [v["COM"][y] for y in ys], "nameI": 10}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 1, "words": "TWh businesses bought,"},
         "notes": [{"i": 24, "dx": -8, "dy": -12, "tone": "ink", "series": 0, "anchor": "right", "text": ["Homes 1,519"]},
                   {"i": 24, "dx": -8, "dy": 16, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["Businesses 1,503"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.1)},
         "facts": {"question": "q1344", "homes_twh": v["RES"], "businesses_twh": v["COM"]}})
    brs = [{"label": y if (i % 4 == 0 or y == "2025") else "", "value": gp[y], "display": f"{gp[y]:,.0f}", "tone": "cardinal" if y == "2025" else "mark", "tick": y == "2025" or i % 4 == 0,
            "name": f"{y}: homes bought {gp[y]:,.0f} TWh more than businesses"} for i, y in enumerate(ys)]
    put({"id": "homes_business_gap_bars", "kind": "bars",
         "title": "How much more electricity American homes bought than businesses, each year from 2001 to 2025",
         "titleLines": 3, "source": SRC_S,
         "rows": brs, "yMax": 200, "yTicks": ticks(200, 50, "TWh"),
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "TWh more for homes,"},
         "notes": [{"i": 24, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["16 in 2025, the smallest"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1344", "gap_twh": gp}})


# ---- Y71: the grid operators' busiest days (q1341) --------------------------------------------------------------------------------
SRC_D = ("The busiest day: a grid operator's demand totalled over the day, MWh, as EIA sums its hours (a wrong hour an operator reports is in it); 2026 to "
         "13 December, the newest day held. Source: U.S. Energy Information Administration, Hourly Electric Grid Monitor (Form EIA-930), via ERW (eia930_daily_demand).")
ISO7 = {"ERCO": "ERCOT (Texas)", "PJM": "PJM (13 states and DC)", "MISO": "MISO (Midwest)", "CISO": "California ISO", "SWPP": "Southwest Power Pool",
        "NYIS": "New York ISO", "ISNE": "ISO New England"}


def busiest():
    f = F["q1341"]
    rec = {}; us = {}
    for r in rows("q1341"):
        if r["variable"] == "demand_mwh":
            b, k = r["label"].split()
            rec.setdefault(b, {})[k] = (r["ts_utc"][:10], float(r["value"]))
        elif r["variable"] == "demand_mwh_year_max":
            us[r["label"].split()[2]] = (r["ts_utc"][:10], float(r["value"]))
    up = {b: 100 * (rec[b]["2026"][1] / rec[b]["old"][1] - 1) for b in ISO7}
    for b in ISO7:
        check(f"busiest: {b} 2026 against its busiest of 2019 to 2025 as route 1", up[b], f[f"{b}_vs_old_pct"], tol=1e-9)
        same(f"busiest: {b} days as route 1", (rec[b]["2026"][0], rec[b]["old"][0]), (f[f"{b}_new_day"], f[f"{b}_best_old_day"]))
    ys = [str(y) for y in range(2019, 2027)]
    for y in ys:
        check(f"busiest: the lower 48 {y} as route 1", us[y][1], f[f"us48_max_{y}"], tol=1e-9)
    same("busiest: the 20 records are the operators with rows of both kinds", sorted(b for b in f["list"].split()), sorted(b for b in rec if b in f["list"].split() and "old" in rec[b] and "2026" in rec[b]))
    r1 = sorted(b for b in f["list"].split() if 100 * (rec[b]["2026"][1] / rec[b]["old"][1] - 1) >= 1)
    same("busiest: the 15 by 1% or more as route 1", " ".join(r1), " ".join(sorted(f["list_1pct"].split())))
    same("busiest: said: 15 of 53 by 1% or more; ERCOT +5.2, PJM +2.3, MISO +2.2, SPP +0.7, CAISO +0.8, NYISO -1.5, ISO-NE -2.5; the lower 48 2 July 2026 15.29 "
         "million MWh, 0.4% short of 29 July 2025 (15.35)",
         (f["count_1pct"], f["held"], [half(up[b], 1) for b in ("ERCO", "PJM", "MISO", "SWPP", "CISO", "NYIS", "ISNE")], us["2026"][0], half(us["2026"][1] / 1e6, 2),
          half(100 * (1 - us["2026"][1] / us["2025"][1]), 1), us["2025"][0], half(us["2025"][1] / 1e6, 2)),
         (15, 53, [5.2, 2.3, 2.2, 0.7, 0.8, -1.5, -2.5], "2026-07-02", 15.29, 0.4, "2025-07-29", 15.35))
    order7 = sorted(ISO7, key=lambda b: (-up[b], b))
    brs = [{"label": ISO7[b], "value": 100 + up[b], "display": f"{100 + up[b]:.1f}", "tone": "cardinal" if up[b] >= 1 else "mark", "tick": True,
            "name": f"{ISO7[b]}: busiest day of 2026 {up[b]:+.1f}% against its busiest of 2019 to 2025"} for b in order7]
    put({"id": "busiest_day_iso_bars", "kind": "bars",
         "title": "The busiest day of 2026 for the seven largest grid operators, where each one's busiest day of 2019 to 2025 is 100",
         "titleLines": 3, "source": SRC_D,
         "rows": brs, "barYMin": 90, "yMax": 110,
         "yTicks": [{"v": 90, "label": "90"}, {"v": 95, "label": "95"}, {"v": 100, "label": "100, the busiest day before"}, {"v": 105, "label": "105"},
                    {"v": 110, "label": "110"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "the busiest day of 2026,\nthe busiest before = 100"},
         "notes": [{"i": 0, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["ERCOT 105.2, 24 August"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1341", "vs_old_pct": up, "days": {b: {"2026": rec[b]["2026"][0], "before": rec[b]["old"][0]} for b in ISO7},
                   "operators_by_1pct": f["list_1pct"]}})
    put({"id": "us48_busiest_day_run", "kind": "run",
         "title": "The busiest day of each year on the lower 48 states' grid, 2019 to 2026",
         "titleLines": 2, "source": SRC_D,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys)],
         "runYMin": 0, "yMax": 16, "yTicks": [{"v": v, "label": str(v)} for v in (0, 4, 8, 12)] + [{"v": 16, "label": "16 million MWh"}],
         "series": [{"name": "The lower 48, busiest day", "tone": "cardinal", "values": [us[y][1] / 1e6 for y in ys], "nameI": 2}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "million MWh on the busiest day,"},
         "notes": [{"i": 6, "dx": -6, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["15.35, 29 July 2025"]},
                   {"i": 7, "dx": -6, "dy": 16, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["15.29, 2 July 2026"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.1)},
         "facts": {"question": "q1341", "us48_busiest": {y: {"day": us[y][0], "mwh": us[y][1]} for y in ys}}})


# ---- Y72: factories at 10 cents (q1345) -------------------------------------------------------------------------------------------
SRC_I = ("Average price of electricity to factories and other industrial customers (revenue over sales), January to September of each year, each month weighted "
         "by what they bought; cents a kilowatt-hour in dollars as paid, not adjusted for inflation; 2026 preliminary. Source: U.S. Energy Information "
         "Administration, Electric Power Monthly, via ERW (eia_retail_electricity_prices, eia_retail_sales_monthly).")


def factories():
    f = F["q1345"]
    p = {}
    for r in rows("q1345"):
        if r["variable"] == "industrial_price_jan_sep":
            s, y = r["label"].split()
            p.setdefault(s, {})[y] = float(r["value"]) / 10
    ys = [str(y) for y in range(2019, 2027)]
    st = sorted(s for s in p if s != "US")
    n10 = {y: sum(1 for s in st if p[s][y] >= 10) for y in ys}
    for y in ys:
        check(f"factories: states at 10 cents {y} as route 1", n10[y], f[f"run_count_{y}"], tol=0)
        check(f"factories: US cents {y} as route 1", p["US"][y], f[f"run_us_{y}"] / 10, tol=1e-9)
    up = {s: p[s]["2026"] - p[s]["2019"] for s in st}
    for s in st:
        check(f"factories: {s} cents added as route 1", up[s], f[f"{s}_cents_added"], tol=1e-9)
    l26 = sorted(s for s in st if p[s]["2026"] >= 10); l25 = sorted(s for s in st if p[s]["2025"] >= 10)
    first = {s: min((y for y in ys if p[s][y] >= 10), default="") for s in st}
    same("factories: said: 9 9 8 10 12 10 12 18; new in 2026 against 2025; US 6.86 (2019) 8.54 (2025) 9.14 (2026), +7.0% in a year; HI 38.18 the most, NM 5.31 the least; "
         "NM the only state cheaper than in 2019",
         ([n10[y] for y in ys], [s for s in l26 if s not in l25], half(p["US"]["2019"], 2), half(p["US"]["2025"], 2), half(p["US"]["2026"], 2),
          half(100 * (p["US"]["2026"] / p["US"]["2025"] - 1), 1), max(st, key=lambda s: p[s]["2026"]), half(max(p[s]["2026"] for s in st), 2),
          min(st, key=lambda s: p[s]["2026"]), half(min(p[s]["2026"] for s in st), 2), [s for s in st if up[s] < 0]),
         ([9, 9, 8, 10, 12, 10, 12, 18], [s for s in l26 if s not in l25], 6.86, 8.54, 9.14, 7.0, "HI", 38.18, "NM", 5.31, ["NM"]))
    S.CHECKS.append("note busiest bars: bars rise from the axis line, so a fall below the old record is drawn as an index (old record = 100) on an axis from 90, which the tick at 100 names")
    same("factories: DC among the 18 of 2026 and the 12 of 2025, not the 9 of 2019", ("DC" in l26, "DC" in l25, "DC" in [s for s in st if p[s]["2019"] >= 10]), (True, True, False))
    S.CHECKS.append(f"note factories: new at 10 cents in 2026 against 2025: {', '.join(s for s in l26 if s not in l25)}; left: {', '.join(s for s in l25 if s not in l26) or 'none'}")
    put({"id": "ind10c_count_run", "kind": "run",
         "title": "States where factories paid 10 cents or more for a kilowatt-hour of electricity, January to September, 2019 to 2026 (DC counted)",
         "titleLines": 3, "source": SRC_I,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys)],
         "runYMin": 0, "yMax": 20, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15"},
                                              {"v": 20, "label": "20 states"}],
         "series": [{"name": "States at 10 cents or more", "tone": "cardinal", "values": [n10[y] for y in ys], "nameI": 3}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "states at 10 cents or more,"},
         "notes": [{"i": 0, "dx": 6, "dy": 14, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["9 in 2019"]},
                   {"i": 7, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["18 in 2026 (17 and DC), 12 in 2025"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1345", "states_10c": n10, "list_2026": l26, "list_2025": l25, "us_cents": {y: p["US"][y] for y in ys}, "first_year_at_10c": first}})
    o26 = sorted(st, key=lambda s: (-p[s]["2026"], s)); ou = sorted(st, key=lambda s: (-up[s], s))
    off = [s for s in st if p[s]["2026"] > 20]
    S.CHECKS.append("note factories maps: three measures proposed: (1) the price factories paid, January to September 2026, by state; (2) the cents added since the same "
                    "months of 2019; (3) the first year a state reached 10 cents. (1) and (2) are drawn: (3) leaves 33 states blank. Tiles stop at 20 cents "
                    f"(over it: {', '.join(off)}) and at 10 cents added (over it: {', '.join(s for s in st if up[s] > 10)}); New Mexico's -0.2 is drawn as 0.")
    put({"id": "ind_price_map", "kind": "tiles",
         "title": "What factories paid for a kilowatt-hour of electricity, January to September 2026, by state",
         "titleLines": 3, "source": SRC_I,
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "cents a kilowatt-hour,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 20.0,
         "tiles": [tile(s, round(min(p[s]["2026"], 20.0), 3), f"{p[s]['2026']:.0f}") for s in o26],
         "missing": [],
         "summary": {"display": f"{p['US']['2026']:.2f}", "name": "United States, cents"},
         "legend": {"fall": "", "rise": "cents a kWh: lightest 0, darkest 20 and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1345", "cents_2026": {s: p[s]["2026"] for s in o26}}})
    put({"id": "ind_rise_map", "kind": "tiles",
         "title": "How many more cents factories paid for a kilowatt-hour, January to September 2026 against the same months of 2019, by state",
         "titleLines": 3, "source": SRC_I,
         "ticker": {"prefix": "+", "decimals": 2, "suffix": "", "series": 0, "words": "cents a kilowatt-hour,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 10.0,
         "tiles": [tile(s, round(max(min(up[s], 10.0), 0.0), 3), f"{up[s]:+.0f}") for s in ou],
         "missing": [],
         "summary": {"display": f"+{p['US']['2026'] - p['US']['2019']:.2f}", "name": "United States, cents"},
         "legend": {"fall": "", "rise": "cents added: lightest 0 or less, darkest 10 and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1345", "cents_added": {s: up[s] for s in ou}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    china(); homes_business(); busiest(); factories()
    with open(os.path.join(HERE, "specs_check_br.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
