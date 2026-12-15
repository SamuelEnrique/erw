"""Chain 920 (session 25001, 15 December 2026): the post specs of Part H's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersH.json. Nothing else is read.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_h.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_h.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

H = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersH.json"), encoding="utf-8"))["answers"]}
F = {k: v["figures"] for k, v in H.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID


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


# ---- hours without power (q110) -------------------------------------------------------------------------------------------
def outages():
    f = F["q110"]; t = sums("q110")
    hrs = {st: t[f"{st}_cm"] / t[f"{st}_cu"] / 60 for st in GRID if f"{st}_cu" in t}
    wo = {st: t[f"{st}_wo_cm"] / t[f"{st}_wo_cu"] / 60 for st in GRID if f"{st}_wo_cu" in t}
    us = t["us_cm"] / t["us_cu"] / 60
    check("outages: US 2025", round(us, 6), round(f["us_hours"], 6))
    for st in ("WV", "VA", "MI", "OH", "DC", "AZ"):
        check(f"outages: {st} 2025", round(hrs[st], 6), round(f[f"{st}_hours"], 6))
    for st in ("WV", "MS", "VA", "OH"):
        check(f"outages without storms: {st} 2025", round(wo[st], 6), round(f[f"{st}_wo_hours"], 6))
    check("outages: every tile held", len(hrs), 51); check("outages without storms: every tile held", len(wo), 51)
    yrs = list(range(2015, 2026))
    w_ = [t[f"us{y % 100:02d}_w_cm"] / t[f"us{y % 100:02d}_w_cu"] / 60 for y in yrs]
    o_ = [t[f"us{y % 100:02d}_wo_cm"] / t[f"us{y % 100:02d}_wo_cu"] / 60 for y in yrs]
    for y, a, b in zip(yrs, w_, o_):
        check(f"outages: US {y} with storms", round(a, 6), round(f[f"us{y % 100:02d}_w_hours"], 6))
        check(f"outages: US {y} without storms", round(b, 6), round(f[f"us{y % 100:02d}_wo_hours"], 6))
    check("outages: 2025 with storms (yearly series) equals the map's", round(w_[-1], 6), round(us, 6))
    check("outages: without storms, lowest of the years", round(min(o_), 2), 1.93); check("outages: without storms, highest", round(max(o_), 2), 2.19)
    check("outages: with storms, lowest", round(min(w_), 2), 3.48); check("outages: with storms, highest (2024)", round(w_[yrs.index(2024)], 2), 11.04)
    same("outages: 2024 the worst year", yrs[w_.index(max(w_))], 2024)
    src = ("Source: EIA-861, distribution system reliability, via ERW (eia861_utility_reliability). SAIDI (IEEE 1366): minutes without power for each customer in a year, "
           "shown in hours, each utility weighted by its customers; only utilities that report IEEE figures. Major storms are IEEE's major event days. 2025 is the latest year.")
    od = sorted(hrs, key=lambda s: -hrs[s])
    put({"id": "outage_map", "kind": "tiles",
         "title": f"In 2025 the average American electricity customer was without power for {us:.1f} hours, storms included, and {hrs['WV']:.1f} in West Virginia",
         "titleLines": 4, "source": src,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "hours without power for the average\ncustomer in 2025, storms included"},
         "cols": 11, "rowsN": 8, "tileMax": 12.0, "tiles": [tile(s, round(hrs[s], 3), f"{hrs[s]:.1f}") for s in od], "missing": [],
         "summary": {"display": f"{us:.1f}", "name": "United States"},
         "legend": {"fall": "", "rise": "hours: lightest 0, darkest 12 and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=5)},
         "facts": {"question": "q110", "us_hours": us, "oh_hours": hrs["OH"]}})
    ow = sorted(wo, key=lambda s: -wo[s]); uswo = o_[-1]
    check("outages: US 2025 without storms", round(uswo, 6), round(f["us25_wo_hours"], 6))
    put({"id": "outage_wo_map", "kind": "tiles",
         "title": f"Leave out the major storms and the average customer was without power for {uswo:.1f} hours in 2025; in West Virginia, {wo['WV']:.1f}",
         "titleLines": 4, "source": src,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "hours without power for the average\ncustomer in 2025, major storms left out"},
         "cols": 11, "rowsN": 8, "tileMax": 6.0, "tiles": [tile(s, round(wo[s], 3), f"{wo[s]:.1f}") for s in ow], "missing": [],
         "summary": {"display": f"{uswo:.1f}", "name": "United States"},
         "legend": {"fall": "", "rise": "hours: lightest 0, darkest 6 and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=5)},
         "facts": {"question": "q110", "us_wo_hours": uswo}})
    put({"id": "outage_run", "kind": "run",
         "title": f"Without major storms, the average American customer has lost about 2 hours of power a year since 2015; with them, from {min(w_):.1f} to {max(w_):.0f} hours",
         "titleLines": 4, "source": src, "x": [str(y) for y in yrs],
         "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(yrs) if y % 2 == 1],
         "runYMin": 0, "yMax": 12.5,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 4, "label": "4"}, {"v": 8, "label": "8 hours"}, {"v": 12, "label": "12"}],
         "series": [{"name": "storms included", "tone": "cardinal", "values": [round(v, 4) for v in w_], "nameI": yrs.index(2020)},
                    {"name": "major storms left out", "tone": "mark", "values": [round(v, 4) for v in o_], "nameI": yrs.index(2022)}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "hours without power for the average\ncustomer, storms included, in"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=5, scale=1.2, yMax=12, endWords=["the worst year held:", f"{yrs[w_.index(max(w_))]}, {max(w_):.1f} hours"], endAt={"px": 0.56, "py": 0.0})},
         "facts": {"question": "q110", "with": w_, "without": o_}})


# ---- the US share of the world's oil (q117) ---------------------------------------------------------------------------------
def oil():
    f = F["q117"]; m = means("q117")
    yrs = list(range(2005, 2026))
    ser = {c: [m[f"{c}{y}"] / 1000 for y in yrs] for c in ("us", "sa", "ru")}
    for c in ("us", "sa", "ru"):
        for y, v in zip(yrs, ser[c]):
            check(f"oil: {c} {y}", round(v * 1000, 6), round(f[f"{c}{y}"], 6))
    check("oil: 2005, the US below both", int(ser["us"][0] < min(ser["sa"][0], ser["ru"][0])), 1)
    check("oil: 2025, the US more than twice either", int(ser["us"][-1] > 2 * max(ser["sa"][-1], ser["ru"][-1])), 1)
    first = next(y for y, a, b, c in zip(yrs, ser["us"], ser["sa"], ser["ru"]) if a > max(b, c))
    for k in ("us", "sa", "ru", "world", "us_crude", "sa_crude", "ru_crude", "world_crude"):
        check(f"oil 2026: {k}", round(m[k], 6), round(f[k], 6))
    check("oil 2026: share 24%", round(m["us"] / m["world"] * 100), 24); check("oil 2026: crude share 17%", round(m["us_crude"] / m["world_crude"] * 100), 17)
    check("oil 2026: crude 1.7 times Saudi", round(m["us_crude"] / m["sa_crude"], 1), round(f["us_over_sa_crude"], 1))
    src = ("Source: EIA, International Energy Statistics, via ERW (eia_world_oil_monthly). Oil and other liquids: crude oil and condensate, natural gas plant liquids, "
           "biofuels and refinery gain. Million barrels a day, the mean of each year's months; 2026 is January to June, the latest month held.")
    put({"id": "oil_run", "kind": "run",
         "title": f"In 2005 the US produced less oil than Saudi Arabia or Russia; in 2025, more than twice as much as either",
         "titleLines": 3, "source": src, "x": [str(y) for y in yrs],
         "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(yrs) if y % 5 == 0],
         "runYMin": 0, "yMax": 26,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20 million barrels a day"}],
         "series": [{"name": "United States", "tone": "cardinal", "values": [round(v, 4) for v in ser["us"]], "nameI": yrs.index(2016)},
                    {"name": "", "tone": "ink", "values": [round(v, 4) for v in ser["sa"]]},
                    {"name": "", "tone": "mark", "values": [round(v, 4) for v in ser["ru"]]}],
         # Saudi Arabia and Russia named as the head passes them (a series name stands from frame one, before its line is drawn: film 47, 52)
         "notes": [{"i": yrs.index(2009), "series": 1, "text": ["Saudi Arabia"], "dy": -22, "tone": "ink"},
                   {"i": yrs.index(2014), "series": 2, "text": ["Russia"], "dy": 62, "tone": "ink"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million barrels a day of oil and other\nliquids, United States, in"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q117", "us_first_above_both": first}})
    nm = {"sa": "Saudi Arabia", "ru": "Russia", "us": "United States"}
    # crude oil alone, the three producers (six bars of crude and all liquids crowded their labels; all liquids are in the run)
    rows_ = [{"label": nm[c], "value": round(m[f'{c}_crude'] / 1000, 4), "display": f"{m[f'{c}_crude'] / 1000:.1f}",
              "tone": "cardinal" if c == "us" else "ink", "tick": True, "name": nm[c]} for c in ("sa", "ru", "us")]
    put({"id": "oil_bars", "kind": "bars",
         "title": f"Counting crude oil alone, the US produced {m['us_crude'] / m['sa_crude']:.1f} times as much as Saudi Arabia in the first half of 2026",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 14.4, "lead": 1,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million barrels a day of crude oil,\nJanuary to June 2026,"},
         "tickerIn": True, "shapes": {"ig": dict(REELS["ig"], titleLines=4, tickerIn=True)},
         "facts": {"question": "q117"}})


# ---- energy jobs (q114) ----------------------------------------------------------------------------------------------------
def jobs():
    a = H["q114"]; f = a["figures"]; t = sums("q114")
    for k in ("solar", "wind", "coal", "gas", "oil", "fossil", "sunwind", "solar_constr"):
        check(f"jobs: {k}", round(t[k], 4), round(f[f"{k}_jobs"], 4))
    check("jobs: fossil 1.04 million", round(t["fossil"] / 1e6, 2), 1.04); check("jobs: solar and wind 490 thousand", round(t["sunwind"] / 1e3), 490)
    check("jobs: solar 2.9 times coal", round(t["solar"] / t["coal"], 1), 2.9); check("jobs: solar construction 48%", round(t["solar_constr"] / t["solar"] * 100), 48)
    src = ("Source: DOE, US Energy and Employment Report 2026 (jobs in 2025), via ERW (doe_useer_employment). Coal, gas and oil: their fuels and their power plants; "
           f"solar and wind: power generation. A count of jobs, not of power made; {t['solar_constr'] / t['solar'] * 100:.0f}% of solar's jobs are in construction.")
    order = [("coal", "Coal"), ("wind", "Wind"), ("solar", "Solar"), ("gas", "Gas"), ("oil", "Oil")]
    rows_ = [{"label": l, "value": round(t[k] / 1e3, 3), "display": f"{t[k] / 1e3:.0f}", "tone": "cardinal" if k in ("solar", "wind") else "ink", "tick": True,
              "name": {"coal": "coal", "wind": "wind power", "solar": "solar power", "gas": "natural gas", "oil": "oil"}[k]}
             for k, l in order]
    put({"id": "jobs_bars", "kind": "bars",
         "title": f"Coal, gas and oil employed {t['fossil'] / 1e6:.2f} million Americans in 2025; solar and wind power, {t['sunwind'] / 1e3:.0f},000",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 570,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "thousand jobs in 2025,"},
         "tickerIn": True, "shapes": {"ig": dict(REELS["ig"], titleLines=4, tickerIn=True, scale=1.3,
                                                notes=[{"i": 2, "text": ["solar alone:", f"{t['solar'] / t['coal']:.1f} times as many", "jobs as coal"], "anchor": "right", "dx": -215, "dy": 250, "tone": "cardinal"}])},
         "facts": {"question": "q114"}})
    # the map: solar jobs for each coal job, by state
    sj = {st: t[f"{st}_solar"] for st in GRID if f"{st}_solar" in t}
    cj = {st: t[f"{st}_coal"] for st in GRID if f"{st}_coal" in t}
    ratio = {st: sj[st] / cj[st] for st in sj if cj.get(st, 0) > 0}
    for st in ("WV", "OH", "CA", "TX"):
        check(f"jobs map: {st}", round(ratio[st], 6), round(f[f"{st}_solar_per_coal"], 6))
    more = sorted([st for st, v in ratio.items() if v > 1] + [st for st in sj if st not in ratio]); less = sorted(st for st, v in ratio.items() if v < 1)
    same("jobs map: solar more", more, a["states_solar_more"]); same("jobs map: coal more", less, a["states_coal_more"])
    check("jobs map: every tile held", len(more) + len(less), 51)
    disp = lambda v: f"{v:.2f}" if v < 1 else f"{v:.1f}"
    val = lambda v: round(v - 1, 4) if v >= 1 else round(-(1 / v - 1), 4)
    tiles = [tile(s, val(ratio[s]), disp(ratio[s])) for s in sorted(ratio, key=lambda s: -ratio[s])]
    tiles += [tile(s, 9.0, "no coal") for s in sj if s not in ratio]
    put({"id": "jobs_map", "kind": "tiles",
         "title": (f"More Americans worked in solar power than in coal in {len(more) - 1} states and DC in 2025; coal led in {len(less)}" if "DC" in more else
                   f"More Americans worked in solar power than in coal in {len(more)} states in 2025; coal led in {len(less)}"),
         "titleLines": 3, "source": src.replace("Coal, gas and oil: their fuels and their power plants; solar and wind: power generation.",
                                                "Coal: its mines and processing and its power plants; solar: power generation."),
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "solar jobs for each coal job, 2025"},
         "cols": 11, "rowsN": 8, "tileMax": 9.0, "tiles": tiles, "missing": [],
         "summary": {"display": f"{t['solar'] / t['coal']:.1f}", "name": "United States"},
         "legend": {"fall": "more coal jobs than solar", "rise": "more solar jobs: darkest 10 to 1 or more"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q114", "more": more, "less": less}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    for fn in (outages, oil, jobs):
        fn()
    with open(os.path.join(HERE, "specs_check_h.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
