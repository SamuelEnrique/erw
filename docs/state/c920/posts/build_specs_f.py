"""Chain 920 (session 25001, 15 December 2026): the post specs of Part F's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersF.json. Nothing else is read.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_f.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_f.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402  (its helpers: rows, check, put, MON, MONTH, REELS, GRID, sgn)

F = {a["id"]: a["figures"] for a in json.load(open(os.path.join(S.ANS, "answersF.json"), encoding="utf-8"))["answers"]}
rows, check, put, MON, MONTH, REELS, GRID, sgn = S.rows, S.check, S.put, S.MON, S.MONTH, S.REELS, S.GRID, S.sgn


def same(what, said, figure):
    """check() for words and lists: equal or not, recorded the same way."""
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


# ---- the month bills peak (q70) -------------------------------------------------------------------------------------------
def bill_peak():
    w = by_role("q70"); f = F["q70"]
    bill = {k[:-5]: [float(r["value"]) for r in v] for k, v in w.items() if k.endswith("_bill")}
    months = [r["label"] for r in w["US_bill"]]
    sw = {}
    for s in bill:
        sm = max(float(r["value"]) for r in w[f"{s}_sum"]); wm = max(float(r["value"]) for r in w[f"{s}_win"])
        sw[s] = (sm / wm - 1) * 100
        check(f"bills: {s} summer over winter", round(sw[s], 6), round(f[f"{s}_summer_over_winter_pct"], 6))
    peak = {s: months[v.index(max(v))] for s, v in bill.items()}
    st50 = [s for s in bill if s not in ("US", "DC")]
    summer = [s for s in st50 if peak[s][5:7] in ("06", "07", "08", "09")]
    winter = [s for s in st50 if peak[s][5:7] in ("12", "01", "02")]
    other = [s for s in st50 if s not in summer and s not in winter]
    check("bills: states", len(st50), f["n_states"])
    check("bills: summer peaks", len(summer), f["n_summer_peak"])
    check("bills: winter peaks", len(winter), f["n_winter_peak"])
    same("bills: other peaks", ",".join(other), "ME")
    same("bills: winter states", ", ".join(sorted(winter)), f["winter_peak_states"])
    # the map's sign: summer peaks are red, winter peaks blue; Maine (March) by its own summer against winter
    check("bills: summer peaks with summer dearer", sum(1 for s in summer if sw[s] > 0), len(summer))
    check("bills: winter peaks with winter dearer", sum(1 for s in winter if sw[s] < 0), len(winter))
    us = bill["US"]
    check("bills: US July", round(max(us), 6), round(f["US_peak_usd"], 6))
    check("bills: US April", round(min(us), 6), round(f["US_low_usd"], 6))
    check("bills: Ohio July", round(max(bill["OH"]), 6), round(f["OH_peak_usd"], 6))
    src = ("Source: EIA, monthly retail sales of electricity (Form EIA-861M), via ERW (eia_retail_electricity_prices, eia_retail_sales_monthly). "
           "Average home bill each month of 2025: price times use over household accounts. Summer June to September, winter December to February. "
           f"Maine's bill was highest in March. Dollars of 2025.")
    tiles = [{"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": round(sw[s], 3), "display": sgn(round(sw[s]), 0)}
             for s in sorted([x for x in bill if x in GRID], key=lambda s: -abs(sw[s]))]   # by size, either sign: winter states light up within five seconds (films 18, 24, 28)
    put({"id": "peak_map", "kind": "tiles",
         "title": f"In {len(summer)} of the 50 states the home electricity bill was highest in summer, in {len(winter)} in winter, and in Maine in March",
         "titleLines": 4, "source": src,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0,
                    "words": "average home bill, summer peak against winter peak, 2025"},
         "cols": 11, "rowsN": 8, "tileMax": 40.0, "tiles": tiles, "missing": [],
         "summary": {"display": sgn(round(sw["US"]), 0), "name": "United States"},
         "legend": {"fall": "winter's bill was higher", "rise": "summer's was higher: darkest +40% and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=5)},
         "facts": {"question": "q70", "summer": summer, "winter": winter, "other": other, "us_pct": sw["US"]}})
    wa = bill["MT"]   # Montana: its January ($130) starts well clear of the US line ($168), so the two names never cross a line
    put({"id": "peak_run", "kind": "run",
         "title": f"The average US home's electricity bill was highest in July and lowest in April. In Montana it was highest in {MONTH[int(peak['MT'][5:7]) - 1]}",
         "titleLines": 4, "source": src, "x": [f"{MONTH[int(m[5:7]) - 1]} 2025" for m in months],
         "xTicks": [{"i": i, "label": MON[int(m[5:7]) - 1]} for i, m in enumerate(months) if i % 2 == 0],
         "runYMin": 0, "yMax": 218,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 100, "label": "$100"}, {"v": 200, "label": "$200 a month"}],
         "series": [{"name": "US average", "tone": "cardinal", "values": [round(v, 2) for v in us]},
                    {"name": "Montana", "tone": "mark", "values": [round(v, 2) for v in wa]}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a home's electricity bill,\nUS average, in"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=5, scale=1.22)},
         "facts": {"question": "q70", "us": us, "mt": wa, "mt_peak": peak["MT"]}})
    same("bills: Montana's dearest month", peak["MT"], f["MT_peak_month"])


# ---- the gas price homes paid (q68) ---------------------------------------------------------------------------------------
def gas_price():
    w = by_role("q68"); f = F["q68"]
    yrs = sorted(int("20" + k[3:]) for k in w if k.startswith("usd"))
    price = {y: sum(float(r["value"]) for r in w[f"usd{str(y)[2:]}"]) / sum(float(r["value"]) for r in w[f"mmcf{str(y)[2:]}"]) for y in yrs}
    for y in yrs:
        check(f"gas: {y}", round(price[y], 6), round(f[f"price{str(y)[2:]}_usd_mcf"], 6))
    order = sorted(yrs, key=lambda y: -price[y])
    check("gas: 2026's rank", order.index(2026) + 1, f["rank_2026"])
    same("gas: next year", str(order[1]), f["second_year"])
    check("gas: +11%", round((price[2026] / price[2025] - 1) * 100, 1), round(f["price_pct"], 1))
    mo = lambda y: [float(a["value"]) / float(b["value"]) for a, b in zip(w[f"usd{str(y)[2:]}"], w[f"mmcf{str(y)[2:]}"])]
    m26, m25 = mo(2026), mo(2025)
    above = sum(1 for a, b in zip(m26, m25) if a > b)
    check("gas: months 2026 above 2025", above, f["months_2026_above_2025"])
    last = int(f["last_month"][5:7])
    src = ("Source: EIA, Natural Gas Monthly, via ERW (eia_gas_prices_state_monthly, eia_gas_consumption_state_monthly). US residential price, "
           f"with delivery, January to {MONTH[last - 1]} (the latest month in the data), weighted by the gas burned each month. Not adjusted for inflation.")
    put({"id": "gasprice_run", "kind": "run",
         "title": f"US homes paid more for natural gas in each of the first {above} months of 2026 than a year before",
         "titleLines": 3, "source": src, "x": [f"{MONTH[k]} 2026" for k in range(last)],
         "xTicks": [{"i": k, "label": MON[k]} for k in range(last)],
         "runYMin": 0, "yMax": 29,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "$10"}, {"v": 20, "label": "$20"}],
         "series": [{"name": "2026", "tone": "cardinal", "values": [round(v, 4) for v in m26]},
                    {"name": "2025", "tone": "mark", "values": [round(v, 4) for v in m25]}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "per thousand cubic feet of gas,\nwhat US homes paid in"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q68", "m26": m26, "m25": m25}})
    rows_ = [{"label": str(y), "value": round(price[y], 4), "display": f"${price[y]:.2f}" if y in (order[1], 2026) else "",
              "tone": "cardinal" if y == 2026 else "ink" if y == order[1] else "mark", "tick": (y % 5 == 0 and y != 2025) or y in (2001, 2026), "name": f"{y}"} for y in yrs]
    put({"id": "gasprice_bars", "kind": "bars",
         "title": f"US homes paid more for natural gas this year than in any year since {yrs[0]}, before inflation",
         "titleLines": 3, "source": src, "rows": rows_, "lead": 1, "yMax": 18,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "$5"}, {"v": 10, "label": "$10"}, {"v": 15, "label": "$15"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": f"per thousand cubic feet, what US homes\npaid for gas, January to {MONTH[last - 1]} of"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, tickerIn=True)},
         "facts": {"question": "q68", "prices": price}})


# ---- West Texas below zero (q64), a trade note ------------------------------------------------------------------------------
def west_texas():
    w = by_role("q64"); f = F["q64"]
    cum = {}
    for k in ("west_2026", "west_2025", "hubavg_2026", "hubavg_2025"):
        c, t = [], 0.0
        for r in w[k]:
            t += float(r["value"]); c.append(t)
        cum[k] = c
        check(f"west: {k} hours", round(t, 6), round(f[f"{k}_h"], 6))
    days = [r["label"] for r in w["west_2026"]]
    same("west: same days each year", ",".join(d[5:] for d in days) == ",".join(r["label"][5:] for r in w["west_2025"]), True)
    pct = (cum["west_2026"][-1] / cum["west_2025"][-1] - 1) * 100
    check("west: +70%", round(pct), round(f["west_pct"]))
    src = ("Source: ERCOT, real-time settlement point prices, via ERW (ercot_hub_prices_daily). Hours each day when the real-time price at the hub "
           "was below zero, counted 1 January to 13 December of each year. Average: ERCOT's hub average, of its four trading hubs.")
    lab = lambda d: f"{int(d[8:10])} {MON[int(d[5:7]) - 1]}"
    put({"id": "west_run", "kind": "run",
         "title": f"West Texas power cost less than nothing for {cum['west_2026'][-1]:,.0f} hours this year, {pct:.0f}% more than in 2025",
         "titleLines": 3, "source": src, "x": [lab(d) for d in days],
         "xTicks": [{"i": i, "label": MON[int(d[5:7]) - 1]} for i, d in enumerate(days) if d[8:10] == "01" and int(d[5:7]) % 2 == 1],
         "runYMin": 0, "yMax": 1150,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 250, "label": "250"}, {"v": 500, "label": "500 hours"}, {"v": 750, "label": "750"}, {"v": 1000, "label": "1,000"}],
         "series": [{"name": "West hub, 2026", "tone": "cardinal", "values": cum["west_2026"], "nameV": 930},
                    {"name": "West hub, 2025", "tone": "mark", "values": cum["west_2025"], "nameV": 900}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "hours the real-time price was below zero\nat ERCOT's West hub, by"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q64"}})
    rows_ = [{"label": "Average 2025", "value": cum["hubavg_2025"][-1], "display": f"{cum['hubavg_2025'][-1]:,.0f}", "tone": "mark", "tick": True, "name": "hub average, 2025"},
             {"label": "Average 2026", "value": cum["hubavg_2026"][-1], "display": f"{cum['hubavg_2026'][-1]:,.0f}", "tone": "ink", "tick": True, "name": "hub average, 2026"},
             {"label": "West 2025", "value": cum["west_2025"][-1], "display": f"{cum['west_2025'][-1]:,.0f}", "tone": "mark", "tick": True, "name": "West hub, 2025"},
             {"label": "West 2026", "value": cum["west_2026"][-1], "display": f"{cum['west_2026'][-1]:,.0f}", "tone": "cardinal", "tick": True, "name": "West hub, 2026"}]
    put({"id": "west_bars", "kind": "bars",
         "title": f"Below-zero hours rose {pct:.0f}% at ERCOT's West Texas hub this year and fell across the hub average",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 1090,
         "yTicks": [{"v": 0, "label": "0"}],   # every bar carries its value; a tick under the figure (film 23) or one the bars pass (film 27) misleads
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "hours the real-time price was below\nzero, 1 January to 13 December,"},
         "tickerIn": True, "shapes": {"ig": dict(REELS["ig"], titleLines=4, tickerIn=True), "x": {"scale": 1.08}},
         "facts": {"question": "q64"}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    for fn in (bill_peak, gas_price, west_texas):
        fn()
    with open(os.path.join(HERE, "specs_check_f.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(c for c in S.CHECKS if "summer over winter" not in c and "gas: 20" not in c))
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
