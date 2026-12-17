"""Chain 920 (session 25001, 16 December 2026): the post specs of Part N's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersN.json. Nothing else is read.
Round Y12 kept three:
- N1, T4: a year's household electricity bill, the South against New England (q221), mended with all home energy (2024);
- N2, T6: Christmas Eve against Christmas Day on the grid (q226);
- N3, T8: where the crude oil the US imports comes from (q232).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_n.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_n.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersN.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID
SOUTH = "DE MD DC VA WV NC SC GA FL KY TN AL MS AR LA OK TX".split()
NENG = "CT ME MA NH RI VT".split()


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def tile(s, value, display):
    return {"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


# ---- N1: a year's household electricity bill, the South against New England, 2025 (q221) --------------------------------------
def homebill():
    f = F["q221"]
    t, n = defaultdict(float), defaultdict(int)
    for r in rows("q221"):
        t[r["role"]] += float(r["value"]); n[r["role"]] += 1
    usd = defaultdict(float)
    by = defaultdict(dict)
    for r in rows("q221"):
        by[(r["role"], r["label"])] = float(r["value"])
    sts = sorted({k.split("_")[0] for k in t if k.endswith("_mwh") and len(k.split("_")[0]) == 2 and k.split("_")[0] != "US"})
    check("homebill: 51 held (50 states and DC)", len(sts), 51)
    months = sorted({lab for (ro, lab) in by if ro == "US_p"})
    check("homebill: twelve months of 2025", len(months), 12); same("homebill: 2025", {m[:4] for m in months}, {"2025"})
    bill, cents = {}, {}
    for s in sts + ["US"]:
        u = sum(by[(f"{s}_mwh", m)] * by[(f"{s}_p", m)] for m in months)
        c = t[f"{s}_cus"] / n[f"{s}_cus"]
        bill[s] = u / c; cents[s] = u / t[f"{s}_mwh"] / 10; usd[s] = u
    for s in ("AL", "MA", "GA", "HI", "NM", "OH"):
        check(f"homebill: {s} bill as route 1", bill[s], f[f"{s}_bill"], tol=1e-6); check(f"homebill: {s} cents as route 1", cents[s], f[f"{s}_cents"], tol=1e-9)
    check("homebill: US bill as route 1", bill["US"], f["US_bill"], tol=1e-6)
    grp = {}
    for k, g in (("south", SOUTH), ("neng", NENG)):
        u = sum(usd[s] for s in g); c = sum(t[f"{s}_cus"] / n[f"{s}_cus"] for s in g); m = sum(t[f"{s}_mwh"] for s in g)
        grp[k] = (u / c, u / m / 10, m / c)
        check(f"homebill: {k} bill as route 1", grp[k][0], f[f"{k}_bill"], tol=1e-6); check(f"homebill: {k} cents as route 1", grp[k][1], f[f"{k}_cents"], tol=1e-9)
    check("homebill: South $1,952", round(grp["south"][0]), 1952); check("homebill: New England $2,133", round(grp["neng"][0]), 2133); check("homebill: US $1,808", round(bill["US"]), 1808)
    check("homebill: 14.9 cents", round(grp["south"][1], 1), 14.9); check("homebill: 28.8 cents", round(grp["neng"][1], 1), 28.8); check("homebill: US 17.2 cents", round(cents["US"], 1), 17.2)
    check("homebill: 1.8 times the use", round(grp["south"][2] / grp["neng"][2], 1), 1.8); check("homebill: nearly twice the price (1.9)", round(grp["neng"][1] / grp["south"][1], 1), 1.9)
    check("homebill: only 9% more a year", round((grp["neng"][0] / grp["south"][0] - 1) * 100), 9)
    check("homebill: Alabama $2,212", round(bill["AL"]), 2212); check("homebill: Massachusetts $2,173", round(bill["MA"]), 2173)
    # all the energy a home buys, 2024 (EIA SEDS over the residential customers of 2024)
    for k in ("south", "neng"):
        homes = t[f"{k}_cus24"] / 12
        check(f"homebill: {k} twelve months of customers a state", n[f"{k}_cus24"], 12 * (17 if k == "south" else 6))
        a24 = t[f"{k}_all24"] / homes
        check(f"homebill: {k} all energy 2024 as route 1", a24, f[f"{k}_all24_home"], tol=1e-6)
        grp[k] = grp[k] + (a24,)
    check("homebill: New England all energy $3,529", round(grp["neng"][3]), 3529); check("homebill: South all energy $2,173", round(grp["south"][3]), 2173)
    src = ("Source: EIA, monthly retail sales of electricity (Form EIA-861M), residential sector, 2025, via ERW (eia_retail_sales_monthly, eia_retail_electricity_prices). "
           "A year's bill: sales times price over customers, before taxes EIA does not count. South: the Census Bureau's 16 states and DC. New England: CT, ME, MA, NH, RI, VT.")
    rows_ = [{"label": f"US: {cents['US']:.1f}\u00a2 a kWh", "value": round(bill["US"], 2), "display": f"${bill['US']:,.0f}", "tone": "mark", "tick": True, "name": "the average US home"},
             {"label": f"the South: {grp['south'][1]:.1f}\u00a2 a kWh", "value": round(grp["south"][0], 2), "display": f"${grp['south'][0]:,.0f}", "tone": "cardinal", "tick": True, "name": "a home in the South"},
             {"label": f"New England: {grp['neng'][1]:.1f}\u00a2 a kWh", "value": round(grp["neng"][0], 2), "display": f"${grp['neng'][0]:,.0f}", "tone": "ink", "tick": True, "name": "a home in New England"}]
    put({"id": "rbill_bars", "kind": "bars",
         "title": f"New England's homes paid nearly twice the South's price for electricity in 2025, and only {(grp['neng'][0] / grp['south'][0] - 1) * 100:.0f}% more a year",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 2400, "lead": 2,    # the South and New England rise first (first-5 reader of film72)
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a year's electricity bill,\n2025, for"},
         "notes": [],    # the price a kWh is in each bar's label: a note on the last bar never reaches full strength
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, tickerIn=True, yMax=3700,
                               rows=[dict(r, label=r["label"].split(":")[0], name=r["name"] + ", at " + r["label"].split(": ")[1]) for r in rows_],
                               ticker={"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a year's electricity\nbill, 2025, for"})},
         "facts": {"question": "q221", "bill": {k: round(v[0], 2) for k, v in grp.items()} | {"US": round(bill["US"], 2)},
                   "cents": {k: round(v[1], 3) for k, v in grp.items()} | {"US": round(cents["US"], 3)},
                   "mwh_a_home": {k: round(v[2], 3) for k, v in grp.items()}, "all_energy_2024_a_home": {k: round(v[3], 2) for k, v in grp.items()}}})
    od = sorted(sts, key=lambda s: bill[s])
    same("homebill map: lowest", od[0], "NM"); same("homebill map: highest", od[-1], "HI")
    put({"id": "rbill_map", "kind": "tiles",
         "title": f"A year's household electricity bill in 2025: ${bill['NM']:,.0f} in New Mexico, ${bill['HI']:,.0f} in Hawaii, ${bill['US']:,.0f} across the US",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "a home's electricity bill,\nall of 2025"},
         "cols": 11, "rowsN": 8, "tileMax": 1400.0,
         "tiles": [tile(s, round(bill[s] - 1000, 2), f"${bill[s]:,.0f}") for s in od], "missing": [],    # the shade starts at $1,000, so the states' differences show
         "summary": {"display": f"${bill['US']:,.0f}", "name": "United States"},
         "legend": {"fall": "", "rise": "lightest $1,000, darkest $2,400 and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q221", "bill": {s: round(bill[s], 2) for s in od}, "shade": "bill minus $1,000 over $1,400"}})
    oc = sorted(sts, key=lambda s: cents[s])
    same("homebill price map: lowest", oc[0], "ND"); same("homebill price map: Idaho second, the same to a tenth", (oc[1], round(cents["ID"], 1)), ("ID", round(cents["ND"], 1))); same("homebill price map: highest", oc[-1], "HI")
    put({"id": "rbill_price_map", "kind": "tiles",
         "title": f"What a kilowatt-hour cost a home in 2025: {cents[oc[0]]:.1f} cents in North Dakota and Idaho, {cents['HI']:.1f} in Hawaii",
         "titleLines": 3, "source": src.split(" A year's bill:")[0] + " The price over the year: the year's spending over the year's sales.",
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "cents a kilowatt-hour for a home,\nall of 2025"},
         "cols": 11, "rowsN": 8, "tileMax": 30.0,
         "tiles": [tile(s, round(cents[s], 3), f"{cents[s]:.1f}c") for s in oc], "missing": [],
         "summary": {"display": f"{cents['US']:.1f}c", "name": "United States"},
         "legend": {"fall": "", "rise": "lightest 0, darkest 30 cents and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q221", "cents": {s: round(cents[s], 3) for s in oc}}})


# ---- N2: Christmas Eve against Christmas Day, the lower 48, December 2025 (q226) ------------------------------------------------
def xmas():
    f = F["q226"]
    day = {}
    for r in rows("q226"):
        if r["label"].startswith("2025-12-"):
            day[int(r["label"][8:10])] = float(r["value"])
    same("xmas: every day of December 2025", sorted(day), list(range(1, 32)))
    check("xmas: Eve as route 1", day[24], f["eve_2025"]); check("xmas: Day as route 1", day[25], f["day_2025"])
    od = sorted(day[d] for d in range(1, 24)); med = od[11]      # 23 days: the 12th is the median
    check("xmas: the ordinary day (median of 1 to 23) as route 1", med, f["ord_med_2025"])
    check("xmas: Eve 10.5 million", round(day[24] / 1e6, 1), 10.5); check("xmas: Day 10.0 million", round(day[25] / 1e6, 1), 10.0); check("xmas: ordinary 12.1 million", round(med / 1e6, 1), 12.1)
    check("xmas: 6 of 7 years", f["n_eve_more"], 6)
    same("xmas run: every day above 8 million", min(day.values()) > 8e6, True); same("xmas run: Eve below 23 December", day[24] < day[23], True); same("xmas run: Day below Eve", day[25] < day[24], True)
    src = ("Source: EIA, hourly electric grid monitor (Form EIA-930), demand of the lower 48 states, each day of December 2025, via ERW (eia930_daily_demand). "
           "Million megawatt-hours over EIA's Eastern day. Ordinary day: the median of 1 to 23 December.")
    put({"id": "xeve_bars", "kind": "bars",
         "title": "America's electricity use in December 2025: an ordinary day, Christmas Eve and Christmas Day",
         "titleLines": 3, "source": src,
         "rows": [{"label": "ordinary day", "value": round(med / 1e6, 4), "display": f"{med / 1e6:.1f}", "tone": "mark", "tick": True, "name": "an ordinary December day"},
                  {"label": "Christmas Eve", "value": round(day[24] / 1e6, 4), "display": f"{day[24] / 1e6:.1f}", "tone": "cardinal", "tick": True, "name": "Christmas Eve, 24 December"},
                  {"label": "Christmas Day", "value": round(day[25] / 1e6, 4), "display": f"{day[25] / 1e6:.1f}", "tone": "ink", "tick": True, "name": "Christmas Day, 25 December"}],
         "yMax": 15, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million megawatt-hours used by\nthe lower 48 states, December 2025, on"},
         "notes": [{"i": 1, "text": ["more than", "Christmas Day in", "6 of the last 7 years"], "dy": -60, "tone": "cardinal"}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, yMax=13.6)},
         "facts": {"question": "q226", "ordinary": med, "eve": day[24], "day": day[25]}})
    D0 = 14    # from 14 December, so Christmas Eve is drawn by about 4.1 s (first-5 reader of film74 saw only 1 to 23 December)
    xs = [f"{d} Dec" for d in range(D0, 32)]
    vals = [round(day[d] / 1e6, 4) for d in range(D0, 32)]
    put({"id": "xeve_run", "kind": "run",
         "title": "In late December 2025 America's electricity use fell on Christmas Eve, and fell further on Christmas Day",
         "titleLines": 3, "source": src.replace(" Ordinary day: the median of 1 to 23 December.", ""),
         "x": xs, "xTicks": [{"i": i, "label": f"{d} Dec"} for i, d in enumerate(range(D0, 32)) if d in (14, 24, 31)],
         "runYMin": 8, "yMax": 13.5, "yTicks": [{"v": 8, "label": "8"}, {"v": 10, "label": "10"}],
         "series": [{"name": "", "tone": "cardinal", "values": vals}],
         "notes": [{"i": 24 - D0, "series": 0, "text": ["Christmas Eve"], "anchor": "right", "dx": -14, "dy": 50, "tone": "ink"},
                   {"i": 25 - D0, "series": 0, "text": ["Christmas Day"], "anchor": "left", "dx": 14, "dy": 50, "tone": "cardinal"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million megawatt-hours used by\nthe lower 48 states that day"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2)},
         "facts": {"question": "q226", "days": dict(zip(xs, vals))}})


# ---- N3: where the crude oil the US imports comes from, January to September, 2001 to 2026 (q232) ------------------------------
def crude():
    f = F["q232"]
    t = defaultdict(float)
    for r in rows("q232"):
        t[r["role"]] += float(r["value"])
    yrs = list(range(2001, 2027))
    ca = [t[f"canada{y}"] / t[f"total{y}"] * 100 for y in yrs]; pg = [t[f"gulf{y}"] / t[f"total{y}"] * 100 for y in yrs]
    for i, y in enumerate(yrs):
        check(f"crude: Canada {y} as route 1", ca[i], f[f"canada_pct_{y}"], tol=1e-9); check(f"crude: Gulf {y} as route 1", pg[i], f[f"gulf_pct_{y}"], tol=1e-9)
    check("crude: Canada 63% (2026)", round(ca[-1]), 63); check("crude: Gulf 7% (2026)", round(pg[-1]), 7)
    check("crude: Canada 14% (2001)", round(ca[0]), 14); check("crude: Gulf 28% (2001)", round(pg[0]), 28)
    cross = next(y for i, y in enumerate(yrs) if ca[i] > pg[i]); check("crude: Canada first above the Gulf", cross, f["canada_over_gulf_first"])
    mx = t["mexico2026"] / t["total2026"] * 100; sa = t["saudi2026"] / t["total2026"] * 100
    check("crude: Mexico 4%", round(mx), 4); check("crude: Saudi Arabia 4%", round(sa), 4)
    rest = 100 - ca[-1] - pg[-1] - mx
    check("crude: 2001 the Gulf twice Canada", round(pg[0] / ca[0]), 2)
    check("crude: the rest 25%", round(rest), 25)
    src = ("Source: EIA, US imports of crude oil by country of origin, January to September of each year, via ERW (eia_crude_imports_by_country). "
           "Shares of the months' barrels a day. Persian Gulf: EIA's group (Bahrain, Iran, Iraq, Kuwait, Qatar, Saudi Arabia, the UAE).")
    put({"id": "crude_run", "kind": "run",
         "title": "Where the crude oil the US imports comes from: Canada against the Persian Gulf, 2001 to 2026",
         "titleLines": 3, "source": src,
         "x": [str(y) for y in yrs], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(yrs) if y in (2001, 2009, 2017, 2026)],
         "runYMin": 0, "yMax": 66,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "50%"}],
         "series": [{"name": "Canada", "tone": "cardinal", "values": [round(x, 3) for x in ca], "nameI": yrs.index(2020)}, {"name": "Persian Gulf", "tone": "ink", "values": [round(x, 3) for x in pg], "nameI": yrs.index(2020)}],
         "notes": [{"i": yrs.index(cross), "series": 0, "text": [f"Canada passes", f"the Gulf, {cross}"], "anchor": "right", "dx": -10, "dy": -60, "tone": "ink"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of US crude oil imports came\nfrom Canada, January to September"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2)},
         "facts": {"question": "q232", "canada": dict(zip(yrs, [round(x, 3) for x in ca])), "gulf": dict(zip(yrs, [round(x, 3) for x in pg]))}})
    put({"id": "crude_bars", "kind": "bars",
         "title": "The Persian Gulf's and Canada's shares of the crude oil the US imported, 2001 and 2026",
         "titleLines": 3, "source": src,
         "rows": [{"label": "Gulf, 2001", "value": round(pg[0], 3), "display": f"{pg[0]:.0f}%", "tone": "ink", "tick": True, "name": "from the Persian Gulf in 2001"},
                  {"label": "Canada, 2001", "value": round(ca[0], 3), "display": f"{ca[0]:.0f}%", "tone": "cardinal", "tick": True, "name": "from Canada in 2001"},
                  {"label": "Gulf, 2026", "value": round(pg[-1], 3), "display": f"{pg[-1]:.0f}%", "tone": "ink", "tick": True, "name": "from the Persian Gulf in 2026"},
                  {"label": "Canada, 2026", "value": round(ca[-1], 3), "display": f"{ca[-1]:.0f}%", "tone": "cardinal", "tick": True, "name": "from Canada in 2026"}],
         "yMax": 66, "tickerIn": True, "lead": 1, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of US crude oil imports,\nJanuary to September, came"},
         "notes": [],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.4, yMax=64.5)},
         "facts": {"question": "q232", "shares": {"Persian Gulf 2001": round(pg[0], 3), "Canada 2001": round(ca[0], 3), "Persian Gulf 2026": round(pg[-1], 3), "Canada 2026": round(ca[-1], 3)},
                   "also_2026": {"Mexico": round(mx, 3), "Saudi Arabia": round(sa, 3), "others": round(rest, 3)}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    homebill(); xmas(); crude()
    with open(os.path.join(HERE, "specs_check_n.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(c for c in S.CHECKS if c.startswith("DIFF")))
    if S.FAIL:
        print("DIFF:", S.FAIL)
        return 1
    # an id another part's builder makes is refused: Part N first reused homebill_bars, xmas_bars and xmas_run and overwrote them (restored from git)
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
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
