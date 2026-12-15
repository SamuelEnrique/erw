"""Chain 920 (session 25001, 15 December 2026): the post specs of Part I's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersI.json. Nothing else is read.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_i.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_i.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import json
import math
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

I = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersI.json"), encoding="utf-8"))["answers"]}
F = {k: v["figures"] for k, v in I.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def sums(q):
    t = defaultdict(float)
    for r in rows(q):
        t[r["role"]] += float(r["value"])
    return t


def means(q):
    t, n = defaultdict(float), defaultdict(int)
    for r in rows(q):
        t[r["role"]] += float(r["value"]); n[r["role"]] += 1
    return {k: t[k] / n[k] for k in t}


def tile(s, value, display):
    return {"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


def day_words(d):
    return f"{int(d[8:10])} {MON[int(d[5:7]) - 1]} {d[:4]}"


# ---- home energy as a share of income (q130) --------------------------------------------------------------------------------
def burden():
    f = F["q130"]; t = sums("q130")
    B = [("ami_0_30", "under 30%", "income under 30% of the area's median"), ("ami_30_60", "30 to 60%", "income 30 to 60% of the area's median"),
         ("ami_60_80", "60 to 80%", "income 60 to 80% of the area's median"), ("ami_80_100", "80 to 100%", "income 80 to 100% of the area's median"),
         ("ami_100_150", "100 to 150%", "income 100 to 150% of the area's median"), ("ami_150_up", "150% or more", "income 150% of the area's median or more")]
    bur = {b: t[f"{b}_ch"] / t[f"{b}_ih"] * 100 for b, _, _ in B}
    cost = {b: t[f"{b}_ch"] / t[f"{b}_h"] for b, _, _ in B}
    for b, _, _ in B:
        check(f"burden: {b} share of income", round(bur[b], 6), round(f[f"{b}_burden"], 6))
        check(f"burden: {b} dollars", round(cost[b], 6), round(f[f"{b}_cost"], 6))
    same("burden: each bracket below the one before", all(bur[B[k][0]] > bur[B[k + 1][0]] for k in range(5)), True)
    check("burden: poorest 16.1%", round(bur["ami_0_30"], 1), 16.1); check("burden: top bracket 1.4%", round(bur["ami_150_up"], 1), 1.4)
    check("burden: $1,999", round(cost["ami_0_30"]), 1999); check("burden: $2,813", round(cost["ami_150_up"]), 2813)
    check("burden: the top bracket pays 41% more in dollars", round((cost["ami_150_up"] / cost["ami_0_30"] - 1) * 100), 41)
    src = ("Source: DOE, Low-Income Energy Affordability Data (LEAD), 2022, the latest year held, via ERW (doe_lead_energy_burden). Home energy: electricity, gas and other "
           "home fuels. Each group's yearly energy cost over its income, the 50 states and DC; a household's group is its income against the median of its area.")
    SHORT = {"under 30%": "under 30%", "30 to 60%": "30-60%", "60 to 80%": "60-80%", "80 to 100%": "80-100%", "100 to 150%": "100-150%", "150% or more": "150%+"}   # Reels: labels at scale 1.3
    rows_ = [{"label": l, "value": round(bur[b], 4), "display": f"{bur[b]:.1f}", "tone": "cardinal" if b in ("ami_0_30", "ami_150_up") else "ink", "tick": True, "name": nm}
             for b, l, nm in reversed(B)]
    put({"id": "burden_bars", "kind": "bars",
         "title": f"In 2022 the poorest American households spent {bur['ami_0_30']:.1f}% of their income on home energy; those with the most, {bur['ami_150_up']:.1f}%",
         "titleLines": 4, "source": src, "rows": rows_, "yMax": 18, "lead": 1,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "of income spent on home energy\nin 2022, households with"},
         "tickerIn": True,
         "notes": [{"i": 4, "text": ["in dollars a year:", f"${cost['ami_0_30']:,.0f} against ${cost['ami_150_up']:,.0f}"], "anchor": "right", "dx": 60, "dy": -40, "tone": "cardinal"}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=5, tickerIn=True, yMax=16.6, scale=1.3,
                               rows=[dict(r, label=SHORT[r["label"]], name=r["name"].replace("of the area's median", "of area median")) for r in rows_],
                               notes=[{"i": 1, "text": ["in dollars a year:", f"${cost['ami_0_30']:,.0f} for the poorest,", f"${cost['ami_150_up']:,.0f} for those", "with the most"], "anchor": "left", "dx": -60, "dy": -330, "tone": "cardinal"}])},
         "facts": {"question": "q130", "burden": bur, "cost": cost}})
    # the maps: the poorest group's share of income, and its dollars, by state
    b0 = {st: t[f"{st}_cost0"] / t[f"{st}_inc0"] * 100 for st in GRID if f"{st}_cost0" in t}
    c0 = {st: t[f"{st}_cost0"] for st in GRID if f"{st}_cost0" in t}
    check("burden map: every tile held", len(b0), 51)
    for st in ("ME", "MS", "OH", "WA", "CA"):
        check(f"burden map: {st}", round(b0[st], 6), round(f[f"{st}_burden0"], 6))
    od = sorted(b0, key=lambda s: -b0[s])
    same("burden map: highest", od[0], I["q130"]["order"][0]); same("burden map: lowest", od[-1], I["q130"]["order"][-1])
    put({"id": "burden_map", "kind": "tiles",
         "title": f"In 2022 the poorest households spent {b0['ME']:.0f}% of their income on home energy in Maine, {b0['WA']:.0f}% in Washington",
         "titleLines": 4, "source": src,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "of income spent on home energy, 2022,\nhouseholds under 30% of the area's median"},
         "cols": 11, "rowsN": 8, "tileMax": 26.0, "tiles": [tile(s, round(b0[s], 3), f"{b0[s]:.0f}") for s in od], "missing": [],
         "summary": {"display": f"{bur['ami_0_30']:.0f}%", "name": "United States"},
         "legend": {"fall": "", "rise": "% of income: lightest 0, darkest 26 and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q130"}})
    oc = sorted(c0, key=lambda s: -c0[s])
    put({"id": "burden_cost_map", "kind": "tiles",
         "title": f"In 2022 the poorest households paid from ${min(c0.values()):,.0f} a year for home energy in {GRID[oc[-1]][2]} to ${max(c0.values()):,.0f} in {GRID[oc[0]][2]}",
         "titleLines": 4, "source": src,
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a year for home energy, 2022,\nhouseholds under 30% of the area's median"},
         "cols": 11, "rowsN": 8, "tileMax": 3300.0, "tiles": [tile(s, round(c0[s], 2), f"{c0[s]:,.0f}") for s in oc], "missing": [],
         "summary": {"display": f"${cost['ami_0_30']:,.0f}", "name": "United States"},
         "legend": {"fall": "", "rise": "dollars a year: lightest 0, darkest 3,300"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q130"}})


# ---- Christmas the quietest day of last winter (q127) -----------------------------------------------------------------------
def christmas():
    f = F["q127"]
    days = sorted((r["ts_utc"][:10], float(r["value"])) for r in rows("q127") if r["role"] == "day")
    check("christmas: 90 days", len(days), 90)
    d = [x for x, _ in days]; v = [y / 1e6 for _, y in days]
    lo = min(range(90), key=lambda k: v[k]); hi = max(range(90), key=lambda k: v[k])
    same("christmas: the quietest day", d[lo], f["min_day"]); same("christmas: the busiest day", d[hi], f["max_day"])
    med = sorted(v)[44:46]; med = sum(med) / 2
    check("christmas: median", round(med * 1e6, 4), round(f["median_mwh"], 4))
    check("christmas: 10.0 million", round(v[lo], 1), 10.0); check("christmas: 11.9 million", round(med, 1), 11.9); check("christmas: 14.5 million", round(v[hi], 1), 14.5)
    less = (1 - v[lo] / med) * 100
    check("christmas: 16% less than the median day", round(less), 16)
    src = ("Source: EIA, Hourly Electric Grid Monitor (EIA-930), daily demand of the lower 48 states, via ERW (eia930_daily_demand). Each day as EIA counts it, "
           "1 December 2025 to 28 February 2026; the median day is the middle of the 90.")
    put({"id": "xmas_run", "kind": "run",
         "title": f"Last winter Americans used the least electricity on Christmas Day, {less:.0f}% less than on the median winter day",
         "titleLines": 3, "source": src, "x": [day_words(x) for x in d],
         "xTicks": [{"i": d.index(x), "label": l} for x, l in (("2025-12-01", "1 Dec"), ("2026-01-01", "1 Jan"), ("2026-02-01", "1 Feb"))],
         "runYMin": 0, "yMax": 16,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15 million MWh"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(x, 4) for x in v]}],
         "notes": [{"i": lo, "series": 0, "text": ["Christmas Day:", "the quietest"], "dy": 70, "tone": "cardinal"},
                   {"i": hi, "series": 0, "text": [f"{int(d[hi][8:10])} January:", "the busiest"], "dy": -30, "tone": "ink"}],
         "ref": {"v": round(med, 4), "label": "the median day"},
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million megawatt-hours of electricity\nused in the lower 48 states on"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q127"}})
    rows_ = [{"label": "Christmas Day", "value": round(v[lo], 4), "display": f"{v[lo]:.1f}", "tone": "cardinal", "tick": True, "name": "Christmas Day 2025"},
             {"label": "the median day", "value": round(med, 4), "display": f"{med:.1f}", "tone": "ink", "tick": True, "name": "the median day of the winter"},
             {"label": f"{int(d[hi][8:10])} January", "value": round(v[hi], 4), "display": f"{v[hi]:.1f}", "tone": "ink", "tick": True, "name": f"{int(d[hi][8:10])} January 2026, the busiest"}]
    put({"id": "xmas_bars", "kind": "bars",
         "title": f"Americans used {less:.0f}% less electricity on Christmas Day 2025 than on the median day of the winter",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 16,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million megawatt-hours used in a day,\nlower 48 states,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=5, tickerIn=True, yMax=19, scale=1.3)},
         "facts": {"question": "q127"}})


# ---- gasoline at Christmas against the summer (q123) ------------------------------------------------------------------------
def gasoline():
    f = F["q123"]; m = means("q123")
    yrs = sorted(int(k[1:]) for k in m if k.startswith("x"))
    check("gasoline: 35 years", len(yrs), 35); same("gasoline: from 1991", yrs[0], 1991); same("gasoline: to 2025", yrs[-1], 2025)
    xs = [m[f"x{y}"] for y in yrs]; ss = [m[f"s{y}"] for y in yrs]
    for y, a, b in zip(yrs, xs, ss):
        check(f"gasoline: {y} Christmas", round(a, 6), round(f[f"x{y}"], 6)); check(f"gasoline: {y} summer", round(b, 6), round(f[f"s{y}"], 6))
    cheaper = sum(1 for a, b in zip(xs, ss) if a < b)
    check("gasoline: cheaper at Christmas in 25 years", cheaper, f["years_cheaper"]); check("gasoline: 25", cheaper, 25)
    src = ("Source: EIA, weekly retail price of regular gasoline, US average, via ERW (eia_retail_fuel_prices). Christmas: the weeks dated 15 to 31 December; "
           "summer: the weeks of June to August of the same year. Dollars a gallon, not adjusted for inflation.")
    top = round(max(ss + xs) + 0.2, 1)
    put({"id": "gas_xmas_run", "kind": "run",
         "title": f"In {cheaper} of the {len(yrs)} years from 1991 to 2025, US gasoline cost less at Christmas than in the summer before",
         "titleLines": 4, "source": src, "x": [str(y) for y in yrs],
         "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(yrs) if y % 5 == 0],
         "runYMin": 0, "yMax": top,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 2, "label": "$2"}, {"v": 4, "label": "$4 a gallon"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(a, 4) for a in xs]},
                    {"name": "", "tone": "mark", "values": [round(b, 4) for b in ss]}],
         # both named where they are furthest apart, 2008, as the head passes (a name standing from frame one sat on the other line)
         "notes": [{"i": yrs.index(2008), "series": 0, "text": ["at Christmas"], "dy": 60, "tone": "cardinal"},
                   {"i": yrs.index(2006), "series": 1, "text": ["in summer"], "dy": -30, "tone": "ink"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon of regular gasoline at\nChristmas, US average, in"},
         "endWords": ["cheaper at Christmas", f"in {cheaper} of the {len(yrs)} years"], "endAt": {"px": 0.78, "py": 0.0},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2)},
         "facts": {"question": "q123", "cheaper": cheaper}})
    rows_ = []
    for y in (2024, 2025):
        rows_ += [{"label": f"summer {y}", "value": round(m[f's{y}'], 4), "display": f"{m[f's{y}']:.2f}", "tone": "ink", "tick": True, "name": f"June to August {y}"},
                  {"label": f"Christmas {y}", "value": round(m[f'x{y}'], 4), "display": f"{m[f'x{y}']:.2f}", "tone": "cardinal", "tick": True, "name": f"15 to 31 December {y}"}]
    check("gasoline: 2025 Christmas 29 cents below summer", round((m["s2025"] - m["x2025"]) * 100), 29); check("gasoline: 2025 Christmas $2.85", round(m["x2025"], 2), 2.85); check("gasoline: 2025 summer $3.14", round(m["s2025"], 2), 3.14)
    put({"id": "gas_xmas_bars", "kind": "bars",
         "title": f"Last Christmas a gallon of regular gasoline cost ${m['x2025']:.2f}, against ${m['s2025']:.2f} the summer before",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 4.0,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon of regular gasoline,\nUS average,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, tickerIn=True, yMax=5.0)},
         "facts": {"question": "q123"}})


# ---- wind's share of each state's power (q134) ------------------------------------------------------------------------------
def wind():
    f = F["q134"]; t = sums("q134")
    sh = {st: t[f"{st}_w"] / t[f"{st}_a"] * 100 for st in GRID if f"{st}_w" in t and f"{st}_wind_pct" in f}
    for st in sh:
        check(f"wind: {st}", round(sh[st], 6), round(f[f"{st}_wind_pct"], 6))
    us = t["US_w"] / t["US_a"] * 100
    check("wind: US", round(us, 6), round(f["US_wind_pct"], 6))
    od = sorted(sh, key=lambda s: -sh[s])
    same("wind: Iowa first", od[0], "IA"); same("wind: South Dakota second", od[1], "SD")
    missing = [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in GRID if s not in sh]
    check("wind: tiles and grey tiles", len(sh) + len(missing), 51)
    src = ("Source: EIA-923, net generation by state, all sectors, 2025, via ERW (eia_state_generation_monthly). Wind's share of the electricity made in each state, "
           "not of what it uses. Grey: no wind generation reported in every month of 2025.")
    put({"id": "wind_map", "kind": "tiles",
         "title": f"Wind made {sh['IA']:.1f}% of the electricity made in Iowa in 2025, and {us:.1f}% across the US",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of the electricity made in 2025\ncame from wind"},
         "cols": 11, "rowsN": 8, "tileMax": 60.0, "tiles": [tile(s, round(sh[s], 3), f"{sh[s]:.0f}") for s in od], "missing": missing,
         "summary": {"display": f"{us:.0f}", "name": "United States"},
         "legend": {"fall": "", "rise": "% from wind: lightest 0, darkest 60"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q134", "missing": [x["code"] for x in missing]}})
    nq = sum(1 for s in od if sh[s] > 25)
    WORDS = {8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}
    rows_ = [{"label": s, "value": round(sh[s], 4), "display": f"{sh[s]:.0f}", "tone": "cardinal" if s == "IA" else "ink", "tick": True, "name": GRID[s][2]} for s in od[:nq]]
    rows_ = [{"label": "US", "value": round(us, 4), "display": f"{us:.0f}", "tone": "mark", "tick": True, "name": "the United States"}] + rows_[::-1]
    put({"id": "wind_bars", "kind": "bars",
         "title": f"In {WORDS[nq]} states wind made a quarter or more of the electricity made there in 2025; across the US, {us:.0f}%",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 64, "lead": 1,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of the electricity made in 2025\ncame from wind,"},
         "tickerIn": True, "shapes": {"ig": dict(REELS["ig"], titleLines=4, tickerIn=True)},
         "facts": {"question": "q134"}})
    check("wind: the last bar above a quarter", int(sh[od[nq - 1]] > 25), 1); check("wind: the next state not above a quarter", int(sh[od[nq]] <= 25), 1)


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    for fn in (burden, christmas, gasoline, wind):
        fn()
    with open(os.path.join(HERE, "specs_check_i.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(c for c in S.CHECKS if c.startswith("DIFF")))
    if S.FAIL:
        print("DIFF:", S.FAIL)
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
