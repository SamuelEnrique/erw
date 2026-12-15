"""Chain 920 (session 25001, 15 December 2026): the post specs of Part G's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersG.json. Nothing else is read.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_g.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_g.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import datetime as dt
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

G = {a["id"]: a["figures"] for a in json.load(open(os.path.join(S.ANS, "answersG.json"), encoding="utf-8"))["answers"]}
rows, check, put, MON, MONTH, REELS, GRID, sgn = S.rows, S.check, S.put, S.MON, S.MONTH, S.REELS, S.GRID, S.sgn


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def by_role(q):
    w = defaultdict(list)
    for r in rows(q):
        w[r["role"]].append(r)
    for v in w.values():
        v.sort(key=lambda r: r["ts_utc"])
    return w


def days_to(md_last="12-13"):
    d, out = dt.date(2026, 1, 1), []
    while d.strftime("%m-%d") <= md_last and d.year == 2026:
        out.append(d.strftime("%m-%d")); d += dt.timedelta(days=1)
    return out


def cumulative(labels, mds):
    """labels: the 'YYYY-MM-DD...' label of each counted row; returns the running count at the end of each month-day."""
    n = defaultdict(int)
    for l in labels:
        n[l[5:10]] += 1
    c, t = [], 0
    for m in mds:
        t += n.get(m, 0); c.append(t)
    return c


# ---- the household price since 2020 (q88) ---------------------------------------------------------------------------------
def since_2020():
    f = G["q88"]
    pq, q = defaultdict(float), defaultdict(float)
    for r in rows("q88"):
        st, sec, kind = r["role"].split("_")
        (pq if kind.startswith("pq") else q)[(st, kind[-2:])] += float(r["value"])
    p = {st: (pq[(st, "20")] / q[(st, "20")], pq[(st, "25")] / q[(st, "25")]) for st in {k[0] for k in pq}}
    pct = {st: (b / a - 1) * 100 for st, (a, b) in p.items()}
    cents = {st: (b - a) / 10 for st, (a, b) in p.items()}
    us = pct.pop("US"); usc = cents.pop("US")
    check("since 2020: US", round(us, 6), round(f["US_RES_pct"], 6))
    for st in ("DC", "ME", "CA", "IA", "NE", "OH"):
        check(f"since 2020: {st}", round(pct[st], 6), round(f[f"{st}_RES_pct"], 6))
    od = sorted(pct, key=pct.get)
    same("since 2020: most", od[-1], f["most"]); same("since 2020: least", od[0], f["least"])
    check("since 2020: places", len(pct), f["n_places"])
    check("since 2020: none fell", sum(1 for v in pct.values() if v < 0), 0)
    states = [s for s in pct if s in GRID]
    check("since 2020: every tile held", len(states), 51)
    src = ("Source: EIA, monthly retail sales of electricity (Form EIA-861M), via ERW (eia_retail_electricity_prices, eia_retail_sales_monthly). "
           "Average household price a kWh, the whole of 2025 against the whole of 2020, weighted by households' use each month. "
           "Before inflation: the warehouse holds no price index.")
    tiles = [{"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": round(pct[s], 3), "display": sgn(round(pct[s]), 0)}
             for s in sorted(states, key=lambda s: -pct[s])]
    put({"id": "since20_map", "kind": "tiles",
         "title": f"Before inflation, households paid {us:.0f}% more for each unit of electricity in 2025 than in 2020, and {pct['DC']:.0f}% more in Washington DC",
         "titleLines": 4, "source": src,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "rise in the price a kWh, 2025 against 2020"},
         "cols": 11, "rowsN": 8, "tileMax": 60.0, "tiles": tiles, "missing": [],
         "summary": {"display": sgn(round(us), 0), "name": "United States"},
         "legend": {"fall": "no state fell", "rise": "rose: lightest +0%, darkest +60% and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=5)},
         "facts": {"question": "q88", "us_pct": us, "oh_pct": pct["OH"]}})
    # the map's second measure: cents a kWh added (2025 less 2020)
    tiles_c = [{"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": round(cents[s], 4), "display": f"+{cents[s]:.1f}"}
               for s in sorted(states, key=lambda s: -cents[s])]
    oc = sorted(cents, key=cents.get)
    put({"id": "since20_cents_map", "kind": "tiles",
         "title": f"Since 2020 a kilowatt-hour cost households {usc:.1f} cents more, and {cents[oc[-1]]:.1f} cents more in {GRID[oc[-1]][2]}, before inflation",
         "titleLines": 4, "source": src,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "cents more a kWh, 2025 against 2020"},
         "cols": 11, "rowsN": 8, "tileMax": 10.0, "tiles": tiles_c, "missing": [],
         "summary": {"display": f"+{usc:.1f}", "name": "United States, cents"},
         "legend": {"fall": "no state fell", "rise": "cents added: darkest +10 and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=5)},
         "facts": {"question": "q88", "us_cents": usc, "most": oc[-1]}})
    # the second chart: what households paid a kWh in 2020 and in 2025, Iowa, the US and Washington DC (a percent bar of seven places left a wedge of empty frame)
    c = {st: (p[st][0] / 10, p[st][1] / 10) for st in ("IA", "US", "DC")}
    check("since 2020: US cents 2020", round(c["US"][0], 2), 13.16); check("since 2020: US cents 2025", round(c["US"][1], 2), 17.24)
    for st in ("IA", "DC"):
        check(f"since 2020: {st} rise from its cents", round((c[st][1] / c[st][0] - 1) * 100, 6), round(f[f"{st}_RES_pct"], 6))
    nm = {"IA": "Iowa", "US": "US", "DC": "DC"}
    rows_ = []
    for st in ("IA", "US", "DC"):
        rows_.append({"label": f"{nm[st]} 2020", "value": round(c[st][0], 4), "display": f"{c[st][0]:.1f}", "tone": "mark", "tick": True, "name": f"{GRID[st][2] if st != 'US' else 'United States'}, 2020"})
        rows_.append({"label": f"{nm[st]} 2025", "value": round(c[st][1], 4), "display": f"{c[st][1]:.1f}", "tone": "cardinal" if st == "DC" else "ink", "tick": True,
                      "name": f"{GRID[st][2] if st != 'US' else 'United States'}, 2025"})
    put({"id": "since20_bars", "kind": "bars",
         "title": f"Since 2020 the household price of electricity rose {pct['IA']:.0f}% in Iowa and {pct['DC']:.0f}% in Washington DC",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 25, "lead": 2,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "cents a kWh households paid,\nbefore inflation,"},
         "tickerIn": True, "shapes": {"ig": dict(REELS["ig"], titleLines=4, tickerIn=True)},
         "facts": {"question": "q88", "cents": c}})


# ---- heating oil and propane (q90) ----------------------------------------------------------------------------------------
def heating_oil():
    w = by_role("q90"); f = G["q90"]
    mean = lambda v: sum(v) / len(v)
    yrs = list(range(2012, 2027))
    oil = [mean([float(r["value"]) for r in w[f"oil{y % 100:02d}"]]) for y in yrs]
    pro = [mean([float(r["value"]) for r in w[f"propane{y % 100:02d}"]]) for y in yrs]
    for y, o, p_ in zip(yrs, oil, pro):
        check(f"heating oil: October {y}", round(o, 6), round(f[f"oil{y % 100:02d}"], 6))
        check(f"propane: October {y}", round(p_, 6), round(f[f"propane{y % 100:02d}"], 6))
    check("heating oil: +73%", round((oil[-1] / oil[-2] - 1) * 100, 1), round(f["oil_pct"], 1))
    check("heating oil: 2026 the dearest October", sorted(yrs, key=lambda y: -oil[yrs.index(y)]).index(2026) + 1, f["oil_oct_rank_2026"])
    src = ("Source: EIA, Heating Oil and Propane Update, via ERW (eia_heating_fuel_prices_weekly). Average residential price with delivery, dollars a gallon, "
           "the weeks of 1 to 21 October of each year, in the 21 states EIA surveys, most of them in the Northeast and Midwest. The latest week held is 19 October 2026. Not adjusted for inflation.")
    put({"id": "heatoil_run", "kind": "run",
         "title": f"Heating oil cost more this October than in any October since {yrs[0]}: ${oil[-1]:.2f} a gallon, {(oil[-1] / oil[-2] - 1) * 100:.0f}% more than a year before",
         "titleLines": 4, "source": src, "x": [f"October {y}" for y in yrs],
         "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(yrs) if y % 2 == 0],
         "runYMin": 0, "yMax": 7.2,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 2, "label": "$2"}, {"v": 4, "label": "$4"}, {"v": 6, "label": "$6 a gallon"}],
         "series": [{"name": "heating oil", "tone": "cardinal", "values": [round(v, 4) for v in oil]},
                    {"name": "propane", "tone": "mark", "values": [round(v, 4) for v in pro]}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon of heating oil, what\nhouseholds paid in early"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=5)},
         "facts": {"question": "q90", "oil": oil, "propane": pro}})
    rows_ = [{"label": "Heating oil 2025", "value": round(oil[-2], 4), "display": f"${oil[-2]:.2f}", "tone": "mark", "tick": True, "name": "heating oil, October 2025"},
             {"label": "Heating oil 2026", "value": round(oil[-1], 4), "display": f"${oil[-1]:.2f}", "tone": "cardinal", "tick": True, "name": "heating oil, October 2026"},
             {"label": "Propane 2025", "value": round(pro[-2], 4), "display": f"${pro[-2]:.2f}", "tone": "mark", "tick": True, "name": "propane, October 2025"},
             {"label": "Propane 2026", "value": round(pro[-1], 4), "display": f"${pro[-1]:.2f}", "tone": "ink", "tick": True, "name": "propane, October 2026"}]
    put({"id": "heatoil_bars", "kind": "bars",
         "title": f"Heating oil cost {(oil[-1] / oil[-2] - 1) * 100:.0f}% more this October than last, propane {(pro[-1] / pro[-2] - 1) * 100:.0f}% more",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 7.0,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon, what households paid,\n1 to 21 October,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q90"}})
    check("propane: +9%", round((pro[-1] / pro[-2] - 1) * 100, 1), round(f["propane_pct"], 1))


# ---- California's batteries against gas at 7 pm (q96), a trade note -------------------------------------------------------
def ca_batteries():
    w = by_role("q96"); f = G["q96"]
    mds = days_to()
    c26 = cumulative([r["label"] for r in w["win26"]], mds); c25 = cumulative([r["label"] for r in w["win25"]], mds)
    check("batteries: days won 2026", c26[-1], f["win26"]); check("batteries: days won 2025", c25[-1], f["win25"])
    check("batteries: days held 2026", len(w["bat26"]), f["days26"]); check("batteries: days held 2025", len(w["bat25"]), f["days25"])
    mean = lambda k: sum(float(r["value"]) for r in w[k]) / len(w[k]) / 1000
    for k in ("bat26", "gas26", "bat25", "gas25"):
        check(f"batteries: mean {k}", round(mean(k), 6), round(f[k + "_mw"] / 1000, 6))
    src = ("Source: CAISO, Today's Outlook, supply by fuel, via ERW (caiso_fuel_supply, caiso_fuel_supply_history). The hour from 7 to 8 pm Pacific, "
           f"CAISO's grid (most of California), 1 January to 13 December of each year: {f['days26']:.0f} days held in 2026, {f['days25']:.0f} in 2025. "
           "Batteries net of charging; imports not counted as gas.")
    lab = lambda m: f"{int(m[3:5])} {MON[int(m[:2]) - 1]}"
    put({"id": "cabatt_run", "kind": "run",
         "title": f"At 7 pm, California's batteries beat its gas plants on {c26[-1]} days this year, against {c25[-1]} in 2025",
         "titleLines": 3, "source": src, "x": [lab(m) for m in mds],
         "xTicks": [{"i": i, "label": MON[int(m[:2]) - 1]} for i, m in enumerate(mds) if m[3:5] == "01" and int(m[:2]) % 2 == 1],
         "runYMin": 0, "yMax": 230,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "50"}, {"v": 100, "label": "100 days"}, {"v": 150, "label": "150"}],
         "series": [{"name": "2026", "tone": "cardinal", "values": c26, "nameI": mds.index("05-01")},
                    {"name": "2025", "tone": "mark", "values": c25, "nameI": mds.index("09-01")}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "days batteries gave more power than gas\nplants, 7 to 8 pm, California, by"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2, endWords=["average, 7 to 8 pm, 2026:", f"batteries {mean('bat26'):.1f} GW", f"gas plants {mean('gas26'):.1f} GW"],
                               endAt={"px": 0.64, "py": 0.0})},
         "facts": {"question": "q96"}})
    rows_ = [{"label": "Gas 2025", "value": round(mean("gas25"), 4), "display": f"{mean('gas25'):.1f}", "tone": "mark", "tick": True, "name": "gas plants, 2025"},
             {"label": "Batteries 2025", "value": round(mean("bat25"), 4), "display": f"{mean('bat25'):.1f}", "tone": "mark", "tick": True, "name": "batteries, 2025"},
             {"label": "Gas 2026", "value": round(mean("gas26"), 4), "display": f"{mean('gas26'):.1f}", "tone": "ink", "tick": True, "name": "gas plants, 2026"},
             {"label": "Batteries 2026", "value": round(mean("bat26"), 4), "display": f"{mean('bat26'):.1f}", "tone": "cardinal", "tick": True, "name": "batteries, 2026"}]
    put({"id": "cabatt_bars", "kind": "bars",
         "title": "From 7 to 8 pm, California's batteries now give more power than its gas plants on an average day",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 9.4, "lead": 1,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "average power from 7 to 8 pm,\n1 January to 13 December,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q96"}})
    check("batteries: 2026 above gas", int(mean("bat26") > mean("gas26")), 1)


# ---- Texas's hours above 80 GW (q84), a trade note ------------------------------------------------------------------------
def texas_80():
    w = by_role("q84"); f = G["q84"]
    mds = [m for m in days_to() if "06-01" <= m <= "10-31"]   # every 2026 hour above 80 GW falls June to October (checked below); a run from January sat flat for half the film
    h26 = cumulative([r["label"] for r in w["h26"]], mds)
    early25 = [r["label"] for r in w["h25"] if r["label"][5:10] < "06-01"]
    same("texas: 2025's one hour before June", early25, ["2025-02-20 07:00"])
    h25 = [len(early25) + v for v in cumulative([r["label"] for r in w["h25"]], mds)]   # the 2025 line starts at 1: the hour of 20 February 2025
    check("texas: 2026 hours outside June to October", sum(1 for r in w["h26"] if not "06-01" <= r["label"][5:10] <= "10-31"), 0)
    check("texas: 2025 hours after October", sum(1 for r in w["h25"] if r["label"][5:10] > "10-31"), 0)
    check("texas: hours 2026", h26[-1], f["hours26"]); check("texas: hours 2025 (whole year)", len(w["h25"]), f["hours25"])
    check("texas: no 2025 hour after 13 December", h25[-1], len(w["h25"]))
    yr = {r["label"]: float(r["value"]) / 1000 for r in w["ymax_before"]}
    yr["2026"] = float(w["max26"][0]["value"]) / 1000
    check("texas: 2026 max", round(yr["2026"] * 1000, 3), round(f["max26_mw"], 3))
    same("texas: busiest hour said 22 July, 5 pm Central", f["max26_hour"], "2026-07-22 17:00")
    check("texas: max before", round(max(v for k, v in yr.items() if k != "2026") * 1000, 3), round(f["max_2019_2025_mw"], 3))
    src = ("Source: EIA-930 hourly demand of ERCOT's balancing area, via ERW (eia930_ba_demand_hourly), Central time; the hourly record begins in July 2018. "
           f"2026 to 13 December. Texas's summer (June to August, NOAA statewide) was {f['summer26_vs_25_degF']:.1f} degrees F hotter than 2025's and "
           f"{-f['summer26_vs_23_degF']:.1f} cooler than 2023's. Drawn from 1 June: 2025's line starts at 1, its one hour above 80 GW before June (20 February 2025).")
    lab = lambda m: f"{int(m[3:5])} {MON[int(m[:2]) - 1]}"
    put({"id": "tx80_run", "kind": "run",
         "title": f"Texas's grid used more than 80 GW for {h26[-1]} hours this year, all from June to October, against {f['hours25']:.0f} in 2025",
         "titleLines": 3, "source": src, "x": [lab(m) for m in mds],
         "xTicks": [{"i": i, "label": MON[int(m[:2]) - 1]} for i, m in enumerate(mds) if m[3:5] == "01"],
         "runYMin": 0, "yMax": 700,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 200, "label": "200"}, {"v": 400, "label": "400 hours"}, {"v": 600, "label": "600"}],
         "series": [{"name": "2026", "tone": "cardinal", "values": h26, "nameI": mds.index("08-01")},
                    {"name": "2025", "tone": "mark", "values": h25, "nameI": mds.index("10-01")}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "hours ERCOT's demand was above\n80 GW, by"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2, yMax=660, endWords=[f"busiest hour: {f['max26_mw'] / 1000:.1f} GW,", "22 July, 5 pm Central"], endAt={"px": 0.5, "py": 0.2})},
         "facts": {"question": "q84"}})
    ys = sorted(yr)
    rows_ = [{"label": y, "value": round(yr[y], 3), "display": f"{yr[y]:.1f}", "tone": "cardinal" if y == "2026" else "mark", "tick": True, "name": y} for y in ys]
    put({"id": "tx80_bars", "kind": "bars",
         "title": f"Texas's busiest hour this year, {yr['2026']:.1f} GW, was {yr['2026'] - max(v for k, v in yr.items() if k != '2026'):.1f} GW above any year's since 2019",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 100, "lead": 1,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "ERCOT's demand in the busiest hour\nof the year,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q84", "yearly_max_gw": yr}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    for fn in (since_2020, heating_oil, ca_batteries, texas_80):
        fn()
    with open(os.path.join(HERE, "specs_check_g.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
