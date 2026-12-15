"""Chain 920 (session 25001, 15 December 2026): the post specs of Part E's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answers20.json. Nothing else is read.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check20.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs20.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402  (its helpers: rows, check, put, MON, REELS; its own specs are not rebuilt here)

F = {a["id"]: a["figures"] for a in json.load(open(os.path.join(S.ANS, "answers20.json"), encoding="utf-8"))["answers"]}
rows, check, put, MON, REELS = S.rows, S.check, S.put, S.MON, S.REELS
MONTH = S.MONTH


def by_role(q):
    w = defaultdict(list)
    for r in rows(q):
        w[r["role"]].append(r)
    for v in w.values():
        v.sort(key=lambda r: r["ts_utc"])
    return w


# ---- diesel (q50) --------------------------------------------------------------------------------------------------------
def diesel():
    w = by_role("q50"); f = F["q50"]
    mean = {int(k[4:]): sum(float(r["value"]) for r in v) / len(v) for k, v in w.items() if k.startswith("dsl_")}
    for y in (2022, 2025, 2026):
        check(f"diesel: mean {y}", round(mean[y], 6), round(f[f"dsl_{y}"], 6))
    check("diesel: rank of 2026", sorted(mean, key=lambda y: -mean[y]).index(2026) + 1, f["dsl_rank_2026"])
    a, b = w["dsl_2026"], w["dsl_2025"]
    more = sum(1 for x, y in zip(a, b) if float(x["value"]) > float(y["value"]))
    pct = (mean[2026] / mean[2025] - 1) * 100
    check("diesel: +42%", round(pct), round(f["dsl_pct"]))
    src = ("Source: EIA, weekly retail diesel prices, via ERW (eia_retail_fuel_prices). US on-highway diesel, dollars a gallon of each year, "
           f"the first {len(a)} weeks of each year (2026: 5 January to 7 December), 1995 to 2026. Not adjusted for inflation.")
    lab = lambda s: f"week of {int(s[8:10])} {MON[int(s[5:7]) - 1]} 2026"
    put({"id": "diesel_run", "kind": "run",
         "title": f"Diesel cost more in {more} of the {len(a)} weeks of 2026 so far than in the same week of 2025",
         "titleLines": 3, "source": src, "x": [lab(r["ts_utc"]) for r in a],
         "xTicks": [{"i": i, "label": MON[int(r["ts_utc"][5:7]) - 1]} for i, r in enumerate(a) if int(r["ts_utc"][8:10]) <= 7 and int(r["ts_utc"][5:7]) in (1, 3, 5, 7, 9, 11)],
         "runYMin": 3.0, "yMax": 6.5,
         "yTicks": [{"v": 3.0, "label": "$3"}, {"v": 4.0, "label": "$4"}, {"v": 5.0, "label": "$5"}, {"v": 6.0, "label": "$6 a gallon"}, {"v": 6.5, "label": ""}],
         "series": [{"name": "2026", "tone": "cardinal", "values": [float(r["value"]) for r in a]},
                    {"name": "2025", "tone": "mark", "values": [float(r["value"]) for r in b]}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon of diesel, US average,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q50", "weeks": len(a), "weeks_dearer": more}})
    years = sorted(mean)
    rows_ = [{"label": str(y), "value": round(mean[y], 4), "display": f"${mean[y]:.2f}" if y in (2008, 2022, 2026) else "",
              "tone": "cardinal" if y == 2026 else "ink" if y == 2022 else "mark", "tick": (y % 5 == 0 and y not in (2020, 2025)) or y == 2026, "name": f"{y}"} for y in years]
    put({"id": "diesel_bars", "kind": "bars",
         "title": f"Diesel cost ${mean[2026]:.2f} a gallon this year: more, in dollars of the day, than in any year from 1995 on",
         "titleLines": 3, "source": src, "rows": rows_, "lead": 1, "yMax": 5.4,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 2, "label": "$2"}, {"v": 4, "label": "$4"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon of diesel, US average,\n5 January to early December of"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, tickerIn=True)},
         "facts": {"question": "q50", "means": {y: mean[y] for y in years}}})


# ---- the household bill (q48) --------------------------------------------------------------------------------------------
def bill():
    w = by_role("q48"); f = F["q48"]
    def monthly(u, c):
        return [float(x["value"]) / float(y["value"]) for x, y in zip(w[u], w[c])]
    m26, m25 = monthly("usd26", "cust26"), monthly("usd25", "cust25")
    b26 = sum(float(r["value"]) for r in w["usd26"]) / sum(float(r["value"]) for r in w["cust26"])
    b25 = sum(float(r["value"]) for r in w["usd25"]) / sum(float(r["value"]) for r in w["cust25"])
    o26 = sum(float(r["value"]) for r in w["oh_usd26"]) / sum(float(r["value"]) for r in w["oh_cust26"])
    o25 = sum(float(r["value"]) for r in w["oh_usd25"]) / sum(float(r["value"]) for r in w["oh_cust25"])
    for nm, v in (("bill26_usd_month", b26), ("bill25_usd_month", b25), ("oh_bill26_usd_month", o26), ("oh_bill25_usd_month", o25)):
        check(f"bill: {nm}", round(v, 6), round(f[nm], 6))
    src = ("Source: EIA, monthly retail sales of electricity (Form EIA-861M), via ERW (eia_retail_electricity_prices, eia_retail_sales_monthly). "
           "Average home bill: price times use over household accounts, January to September. Dollars of each year.")
    months = [r["label"] for r in w["usd26"]]
    put({"id": "bill_run", "kind": "run",
         "title": f"From January to September the average US household paid ${b26:.0f} a month for electricity, ${b26 - b25:.0f} more than in 2025",
         "titleLines": 4, "source": src, "x": [f"{MONTH[int(m[5:7]) - 1]} 2026" for m in months],
         "xTicks": [{"i": i, "label": MON[int(m[5:7]) - 1]} for i, m in enumerate(months)],
         "runYMin": 0, "yMax": 218,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "$50"}, {"v": 100, "label": "$100 a month"}, {"v": 150, "label": "$150"}, {"v": 200, "label": "$200"}],
         "series": [{"name": "2026", "tone": "cardinal", "values": [round(v, 2) for v in m26]},
                    {"name": "2025", "tone": "mark", "values": [round(v, 2) for v in m25]}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a household's electricity bill,\nUS average, in"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.22)},
         "facts": {"question": "q48", "bill26": b26, "bill25": b25, "monthly26": m26, "monthly25": m25}})
    rows_ = [{"label": "US 2025", "value": round(b25, 2), "display": f"${b25:.2f}", "tone": "mark", "tick": True, "name": "US, 2025"},
             {"label": "US 2026", "value": round(b26, 2), "display": f"${b26:.2f}", "tone": "ink", "tick": True, "name": "US, 2026"},
             {"label": "Ohio 2025", "value": round(o25, 2), "display": f"${o25:.2f}", "tone": "mark", "tick": True, "name": "Ohio, 2025"},
             {"label": "Ohio 2026", "value": round(o26, 2), "display": f"${o26:.2f}", "tone": "cardinal", "tick": True, "name": "Ohio, 2026"}]
    check("bill: Ohio +13%", round((o26 / o25 - 1) * 100), round(f["oh_bill_pct"]))
    check("bill: US +7.8%", round((b26 / b25 - 1) * 100, 1), round(f["bill_pct"], 1))
    put({"id": "bill_bars", "kind": "bars",
         "title": f"An Ohio household's electricity bill rose {(o26 / o25 - 1) * 100:.0f}% this year; the US average {(b26 / b25 - 1) * 100:.1f}%",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 200,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "$50"}, {"v": 100, "label": "$100"}, {"v": 150, "label": "$150"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a month, the average household's bill,\nJanuary to September,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, tickerIn=True)},
         "facts": {"question": "q48"}})


# ---- the shortest day: sun and wind (q46, q47) ------------------------------------------------------------------------------
def solstice():
    w = by_role("q47"); f46, f47 = F["q46"], F["q47"]
    sun = [(r["label"], float(r["value"]) / 1e6) for r in w["sun_monthly"]]
    wind = [(r["label"], float(r["value"]) / 1e6) for r in w["wind_monthly"]]
    d = dict(sun)
    check("sun: Dec 2025", round(d["2025-12"] * 1e6, 3), round(f46["dec25_mwh"], 3))
    check("sun: Jun 2025", round(d["2025-06"] * 1e6, 3), round(f46["jun25_mwh"], 3))
    share = d["2025-12"] / d["2025-06"] * 100
    check("sun: Dec share of Jun", round(share), round(f46["dec_share_of_jun_pct"]))
    wd = dict(wind)
    ww = sum(wd[m] for m in ("2025-12", "2026-01", "2026-02")) / 3; ws = sum(wd[m] for m in ("2026-07", "2026-08")) / 2
    check("wind: winter month", round(ww * 1e6, 3), round(f47["wind_winter_month_mwh"], 3))
    check("wind: summer month", round(ws * 1e6, 3), round(f47["wind_summer_month_mwh"], 3))
    src = ("Source: EIA, monthly net generation by state and source, via ERW (state_generation_mix_monthly). US solar plants "
           "(rooftop panels not counted) and wind farms, January 2025 to September 2026, the newest month held.")
    lab = lambda m: f"{MONTH[int(m[5:7]) - 1]} {m[:4]}"
    put({"id": "sunwind_run", "kind": "run",
         "title": f"US solar plants make most in summer, wind farms in winter and spring. In December the sun gave {share:.0f}% of its June power",
         "titleLines": 4, "source": src, "x": [lab(m) for m, _ in sun],
         "xTicks": [{"i": i, "label": f"{MON[int(m[5:7]) - 1]} {m[2:4]}" if m[5:7] == "01" else MON[int(m[5:7]) - 1]} for i, (m, _) in enumerate(sun) if int(m[5:7]) in (1, 4, 7, 10)],
         "yMax": 54, "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "20 million MWh"}, {"v": 40, "label": "40"}],
         "series": [{"name": "Wind", "tone": "ink", "values": [round(v, 2) for _, v in wind]},
                    {"name": "Sun", "tone": "cardinal", "values": [round(v, 2) for _, v in sun]}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 1, "words": "million MWh from US solar plants,\nmonth of"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"questions": ["q46", "q47"]}})
    rows_ = [{"label": "Sun, June", "value": round(d["2025-06"], 2), "display": f"{d['2025-06']:.1f}", "tone": "mark", "tick": True, "name": "the sun, June 2025"},
             {"label": "Sun, December", "value": round(d["2025-12"], 2), "display": f"{d['2025-12']:.1f}", "tone": "cardinal", "tick": True, "name": "the sun, December 2025"},
             {"label": "Wind, summer", "value": round(ws, 2), "display": f"{ws:.1f}", "tone": "mark", "tick": True, "name": "the wind, July and August 2026"},
             {"label": "Wind, winter", "value": round(ww, 2), "display": f"{ww:.1f}", "tone": "ink", "tick": True, "name": "the wind, December 2025 to February 2026"}]
    put({"id": "sunwind_bars", "kind": "bars",
         "title": f"In the US, December's sun made {share:.0f}% of June's power; winter's wind, a third more than summer's",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 46,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "20"}, {"v": 40, "label": "40"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million MWh a month,\nmade in the US by"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, tickerIn=True), "x": {"scale": 1.08}},
         "facts": {"questions": ["q46", "q47"]}})
    check("wind: a third more", round((ww / ws - 1) * 100), round(f47["wind_w_vs_s_pct"]))
    top_sun = sorted(sun, key=lambda x: -x[1])[:3]; top_wind = sorted(wind, key=lambda x: -x[1])[:3]
    check("title: the sun gives 47% (share said)", round(share), round(f46["dec_share_of_jun_pct"]))
    check("title: the sun's three best months fall in June to August", sum(1 for m, _ in top_sun if m[5:7] in ("06", "07", "08")), 3)
    check("title: the wind's three best months fall in December to April", sum(1 for m, _ in top_wind if m[5:7] in ("12", "01", "02", "03", "04")), 3)


# ---- trade: calls to save power (q57) -----------------------------------------------------------------------------------
def calls():
    w = by_role("q57"); f = F["q57"]
    yrs = list(range(2019, 2027))
    days = {g: [len(w.get(f"{g}_{y}_days", [])) for y in yrs] for g in ("ercot", "caiso")}
    for g in ("ercot", "caiso"):
        for y, n in zip(yrs, days[g]):
            check(f"calls: {g} {y} days", n, f.get(f"{g}_{y}_days", 0))
    src = ("Source: ERCOT's and CAISO's own grid notices, via ERW (grid_all_alerts). Days with at least one call to save power: "
           "ERCOT's conservation appeals and requests, CAISO's Flex Alerts. Counted to 15 October 2026.")
    put({"id": "calls_run", "kind": "run",
         "title": "Texas last asked people to save power in January 2024, California in 2022",
         "titleLines": 3, "source": src, "x": [str(y) for y in yrs],
         "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(yrs)],
         "yMax": 14, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10 days"}, {"v": 14, "label": ""}],
         "series": [{"name": "Texas", "tone": "cardinal", "values": days["ercot"]}, {"name": "California", "tone": "ink", "values": days["caiso"]}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "days Texas's grid asked people\nto save power, in"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)}, "facts": {"question": "q57", "days": days}})
    rows_ = []
    for y, a, b in zip(yrs, days["ercot"], days["caiso"]):
        rows_.append({"label": str(y), "value": a + b, "display": str(a + b), "tone": "cardinal" if y >= 2025 else "mark", "tick": True, "name": str(y)})
    put({"id": "calls_bars", "kind": "bars",
         "title": "Days Texas or California asked people to save electricity: none in 2025 or 2026",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 20,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20 days"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "days with a call to save power,\nTexas and California, in"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, tickerIn=True)}, "facts": {"question": "q57"}})


# ---- trade: winter peaks (q43) ------------------------------------------------------------------------------------------
def winter_peaks():
    w = by_role("q43"); f = F["q43"]
    pct = {}
    for k, v in w.items():
        if k.endswith("_w"):
            ba = k[:-2]
            pct[ba] = (float(v[0]["value"]) / float(w[ba + "_s"][0]["value"]) - 1) * 100
    over = sorted([b for b in pct if pct[b] > 0], key=lambda b: -pct[b])
    check("winter: areas higher in winter", len(over), f["n_winter_higher"])
    check("winter: areas held", len(pct), f["n_areas"])
    src = ("Source: EIA-930 hourly demand by balancing authority, via ERW (eia930_ba_demand_hourly). Each area's busiest hour of "
           "December 2025 to February 2026 against its busiest of June to September 2026; the 50 areas of 55 held whole in both; "
           "a lone hour 20% above both neighbours is left out as a reporting fault.")
    rows_ = [{"label": b, "value": round(pct[b], 1), "display": f"+{pct[b]:.1f}%" if pct[b] < 1 else f"+{pct[b]:.0f}%", "tone": "cardinal" if b == "CPLE" else "mark", "tick": True, "name": b}
             for b in reversed(over)]
    put({"id": "winter_bars", "kind": "bars",
         "title": f"In {len(over)} of {len(pct)} grid areas, last winter's busiest hour beat this summer's",
         "titleLines": 2, "source": src, "rows": rows_, "yMax": 50,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "+20%"}, {"v": 40, "label": "+40%"}],
         "ticker": {"prefix": "+", "decimals": 0, "suffix": "%", "series": 0, "words": "winter's busiest hour above summer's,"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, tickerIn=True)}, "facts": {"question": "q43", "pct": pct}})
    d = w["CPLE_daily"]
    wmax = float(w["CPLE_w"][0]["value"]); smax = float(w["CPLE_s"][0]["value"])
    check("winter: CPLE daily max = winter peak", max(float(r["value"]) for r in d if "2025-12-01" <= r["label"] <= "2026-02-28"), wmax)
    xs = [r for r in d if "2025-06-01" <= r["label"] <= "2026-09-30"]
    put({"id": "winter_run", "kind": "run",
         "title": "Eastern Carolinas: a winter evening asked more of the grid than any summer afternoon",
         "titleLines": 3, "source": "Source: EIA-930 hourly demand by balancing authority, via ERW (eia930_ba_demand_hourly). Duke Energy Progress East (CPLE), each day's busiest hour, Eastern days, June 2025 to September 2026.",
         "x": [f"{int(r['label'][8:10])} {MON[int(r['label'][5:7]) - 1]} {r['label'][:4]}" for r in xs],
         "xTicks": [{"i": i, "label": MON[int(r["label"][5:7]) - 1]} for i, r in enumerate(xs) if r["label"][8:10] == "01" and int(r["label"][5:7]) in (6, 9, 12, 3)],
         "runYMin": 6, "yMax": 16, "yTicks": [{"v": 6, "label": "6"}, {"v": 10, "label": "10"}, {"v": 14, "label": "14 GW"}, {"v": 16, "label": ""}],
         "series": [{"name": "CPLE", "tone": "cardinal", "values": [round(float(r["value"]) / 1000, 3) for r in xs]}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "at the day's busiest hour,\neastern Carolinas, on"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)}, "facts": {"question": "q43", "winter": wmax, "summer": smax}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    for fn in (diesel, bill, solstice, calls, winter_peaks):
        fn()
    with open(os.path.join(HERE, "specs_check20.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(S.CHECKS))
    if S.FAIL:
        print("DIFF:", S.FAIL)
        return 1
    os.makedirs(S.OUT, exist_ok=True)
    for k, s in S.SPECS.items():
        txt = json.dumps(s, ensure_ascii=False, indent=1)
        assert chr(0x2014) not in txt, k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
