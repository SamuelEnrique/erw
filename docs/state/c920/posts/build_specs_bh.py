"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y58's three kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBH.json. Nothing else is read.
Round Y58 kept three, in the form the readers' faults left them (round_y58.md):
- Y52 (q1141), for every reader: America's homes paid $6.19 a gallon for heating oil in the week of 19 October 2026 (the newest
  the ERW holds), 76% more than a year before ($3.53), the most for that week of October since 2012, as far back as the ERW holds.
- Y53 (q1142), for the trade: Norway's hydropower lakes were 69.3% full in the week to 18 October 2026, against a median 83.5%;
  their refill from April reached 69.3%, the third lowest of 32 years.
- Y54 (q1155), for the trade: ERCOT's grid served 27.2% more electricity in 2025 than in 2019 (55.7 GW against 43.8 GW average),
  growing in five of the six years.
No map: Y52's states are mostly in one region, Y53 is one country's total, and Y54's map waits for the seven areas in the map kit.
Each has two charts of two kinds.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bh.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bh.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBH.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


def day(iso):
    """'2026-10-19' -> '19 Oct 2026'"""
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%b')} {d.year}"


# ---- Y52: heating oil (q1141) -------------------------------------------------------------------------------------------
SRC_HO = ("Dollars a gallon as paid, not adjusted for inflation; EIA surveys in the heating season. Source: EIA, weekly heating oil and propane "
          "prices, US residential No. 2 heating oil; weeks held from 2012 to 19 October 2026, the newest the ERW holds, via ERW (eia_heating_fuel_prices_weekly).")


def heatoil():
    f = F["q1141"]
    R = rows("q1141")
    wk = {r["label"]: float(r["value"]) for r in R if r["variable"] == "residential_price, heating oil" and r["role"].startswith("US residential heating oil price, every week held")}
    same("heatoil: weeks held as route 1", len(wk), f["oil_us_weeks"])
    for k, v in wk.items():
        check(f"heatoil: {k} as route 1", v, f[f"oil_us_w_{k}"], tol=1e-9)
    wh = {r["label"]: float(r["value"]) for r in R if r["variable"] == "wholesale_price, heating oil"}
    same("heatoil: said: $6.19 against $3.53, +76%; the most of every week held; before: $5.90, week of 7 November 2022; wholesale $5.32 against $2.34, +128%",
         (half(wk["2026-10-19"], 2), half(wk["2025-10-20"], 2), half(100 * (wk["2026-10-19"] / wk["2025-10-20"] - 1)), max(wk, key=wk.get),
          half(max(v for k, v in wk.items() if k < "2026"), 2), max((k for k in wk if k < "2026"), key=wk.get),
          half(wh["2026-10-19"], 2), half(wh["2025-10-20"], 2), half(100 * (wh["2026-10-19"] / wh["2025-10-20"] - 1))),
         (6.19, 3.53, 76.0, "2026-10-19", 5.9, "2022-11-07", 5.32, 2.34, 128.0))
    oct3 = {k[:4]: k for k in sorted(wk) if k[5:7] == "10" and 16 <= int(k[8:]) <= 22}
    years = sorted(oct3)
    same("heatoil oct: 15 years, 2012 to 2026, one week each", (len(years), years[0], years[-1]), (f["oil_us_oct3_years"], "2012", "2026"))
    for y in years:
        same(f"heatoil oct: {y} week as route 1", oct3[y], f[f"oil_us_oct3_week_{y}"])
        check(f"heatoil oct: {y} price as route 1", wk[oct3[y]], f[f"oil_us_oct3_{y}"], tol=1e-9)
    o = sorted(years, key=lambda y: -wk[oct3[y]])
    same("heatoil oct: said: 2026 the most, 2022 next ($5.72)", (o[0], o[1], half(wk[oct3["2022"]], 2)), ("2026", "2022", 5.72))
    brs = [{"label": y, "value": round(wk[oct3[y]], 4), "display": f"${wk[oct3[y]]:.2f}", "tone": "cardinal" if y == "2026" else "ink" if y == "2022" else "mark",
            "tick": int(y) % 2 == 0, "name": f"week of {day(oct3[y])}"} for y in years]
    put({"id": "heatoil_oct_bars", "kind": "bars",
         "title": "What America's homes paid for heating oil in the third week of October, 2012 to 2026",
         "titleLines": 3, "source": SRC_HO,
         "rows": brs, "yMax": 7, "yTicks": [{"v": 0, "label": "$0"}, {"v": 2, "label": "$2"}, {"v": 4, "label": "$4"}, {"v": 6, "label": "$6 a gallon"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon of heating oil,"},
         "notes": [{"i": years.index("2022"), "dx": 0, "dy": -10, "tone": "ink", "series": 0, "anchor": "center", "text": ["2022:", "$5.72"]},
                   {"i": years.index("2026"), "dx": -6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2026: $6.19,", "76% more than 2025"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1141", "third_week_of_october_usd_a_gallon": {y: wk[oct3[y]] for y in years}}})
    ks = sorted(wk)
    vals = [round(wk[k], 4) for k in ks]
    firsts = [i for i, k in enumerate(ks) if i == 0 or (k[:4] != ks[i - 1][:4] and int(k[:4]) % 2 == 0)]
    hi, new = ks.index("2022-11-07"), ks.index("2026-10-19")
    same("heatoil week: the newest week is the last and the most", (new, max(vals)), (len(ks) - 1, vals[new]))
    put({"id": "heatoil_week_run", "kind": "run",
         "title": "America's heating oil price, each week EIA surveyed it, 2012 to October 2026",
         "titleLines": 3, "source": SRC_HO + " The weeks of each season follow one another; the summers between are left out.",
         "x": [f"week of {day(k)}" for k in ks],
         "xTicks": [{"i": i, "label": ks[i][:4]} for i in firsts],
         "yMax": 7, "yTicks": [{"v": 0, "label": "$0"}, {"v": 2, "label": "$2"}, {"v": 4, "label": "$4"}, {"v": 6, "label": "$6 a gallon"}],
         "series": [{"name": "Heating oil, US homes", "tone": "cardinal", "values": vals}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a gallon of heating oil,"},
         "notes": [{"i": hi, "dx": -8, "dy": -10, "tone": "ink", "series": 0, "anchor": "right", "text": ["$5.90,", "November 2022"]},
                   {"i": new, "dx": -8, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["$6.19,", "19 October 2026"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1141", "weekly_usd_a_gallon": dict(zip(ks, vals))}})


# ---- Y53: Norway's lakes (q1142) ----------------------------------------------------------------------------------------
SRC_NVE = ("Source: NVE, reservoir statistics, all Norway's reservoirs, filling in percent of capacity, by ISO week, 1995 to week 42 of 2026 "
           "(the week to 18 October, the newest the ERW holds), via ERW (nve_norway_reservoirs_weekly).")


def nvemag():
    f = F["q1142"]
    R = rows("q1142")
    w26 = {int(r["label"][-2:]): float(r["value"]) for r in R if r["role"] == "filling in 2026, week by week (%)"}
    med = {int(r["label"][-2:]): float(r["value"]) for r in R if r["role"] == "the median filling of the week, 1995 to 2025 (%)"}
    same("nvemag: 2026 weeks 1 to 42; median weeks 1 to 52", (sorted(w26), sorted(med)), (list(range(1, f["last_week_2026"] + 1)), list(range(1, 53))))
    for w in w26:
        check(f"nvemag: 2026 week {w} as route 1", w26[w], f[f"fill_2026_w{w:02d}"], tol=1e-9)
    for w in med:
        check(f"nvemag: median week {w} as route 1", med[w], f[f"median_w{w:02d}"], tol=1e-9)
    same("nvemag: said: week 42 69.3% against 83.5%; 69.5% against 67.2% in week 1; low 31.8% in week 16 against 31.6%; week 28 62.8% against 71.9%",
         (half(w26[42], 1), half(med[42], 1), half(w26[1], 1), half(med[1], 1), min(w26, key=w26.get), half(min(w26.values()), 1), half(med[16], 1), half(w26[28], 1), half(med[28], 1)),
         (69.3, 83.5, 69.5, 67.2, 16, 31.8, 31.6, 62.8, 71.9))
    weeks = list(range(1, 43))
    put({"id": "nvemag_week_lines", "kind": "run",
         "title": "How full Norway's hydropower lakes were each week of 2026, against a usual year",
         "titleLines": 3, "source": "A usual year: the median of each week, 1995 to 2025. " + SRC_NVE,
         "x": [f"week {w} of 2026" for w in weeks],
         "xTicks": [{"i": i, "label": lab} for i, lab in ((0, "Jan"), (13, "Apr"), (26, "Jul"), (39, "Oct"))],
         "yMax": 100, "yTicks": [{"v": 0, "label": "0"}, {"v": 25, "label": "25"}, {"v": 50, "label": "50"}, {"v": 75, "label": "75"}, {"v": 100, "label": "100% full"}],
         "series": [{"name": "2026", "tone": "cardinal", "values": [round(w26[w], 3) for w in weeks]},
                    {"name": "a usual year", "tone": "mark", "values": [round(med[w], 3) for w in weeks], "nameI": 30}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "full, Norway's lakes,"},
         "notes": [{"i": 41, "dx": -8, "dy": 22, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["69.3% in mid-October,", "against 83.5%"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1142", "filling_2026_pct": w26, "median_1995_2025_pct": med}})
    rf = {r["label"]: float(r["value"]) for r in R if r["role"] == f"the highest weekly filling in weeks 14 to {f['last_week_2026']} (%)"}
    years = sorted(rf)
    same("nvemag refill: 32 years, 1995 to 2026", (len(years), years[0], years[-1]), (f["years"], "1995", "2026"))
    for y in years:
        check(f"nvemag refill: {y} as route 1", rf[y], f[f"refill_max_{y}"], tol=1e-9)
    o = sorted(years, key=lambda y: (rf[y], y))
    same("nvemag refill: said: 2026 69.3%, the third lowest; 1996 63.8%, 2006 64.3%; the median 86.7%",
         (half(rf["2026"], 1), o.index("2026") + 1, o[0], half(rf["1996"], 1), o[1], half(rf["2006"], 1), half(f["refill_median_1995_2025"], 1)),
         (69.3, 3, "1996", 63.8, "2006", 64.3, 86.7))
    brs = [{"label": y, "value": round(rf[y], 3), "display": f"{rf[y]:.0f}%", "tone": "cardinal" if y == "2026" else "ink" if y in ("1996", "2006") else "mark",
            "tick": int(y) % 5 == 0 or y == "2026", "name": f"{y}"} for y in years]
    put({"id": "nvemag_refill_bars", "kind": "bars",
         "title": "The fullest Norway's hydropower lakes got between April and mid-October, each year since 1995",
         "titleLines": 3, "source": "The highest weekly filling from week 14 to week 42. " + SRC_NVE,
         "rows": brs, "lead": 1, "yMax": 100, "yTicks": [{"v": 0, "label": "0"}, {"v": 25, "label": "25"}, {"v": 50, "label": "50"}, {"v": 75, "label": "75"}, {"v": 100, "label": "100% full"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "full at most, April to mid-October,"},
         "notes": [{"i": years.index("2026"), "dx": -6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2026: 69%,", "third lowest of 32"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1142", "refill_highest_pct": rf}})


# ---- Y54: grid demand against 2019 (q1155) ------------------------------------------------------------------------------
SRC_930 = ("Average demand over the year's hours, as served by the grid; not adjusted for weather. Source: EIA, Form EIA-930 (Hourly Electric Grid Monitor), "
           "hourly demand of each balancing authority, 2019 to 2025, via ERW (eia930_demand_growth).")
NAMES = {"ERCO": ("ERCOT", "ERCOT (Texas)"), "SWPP": ("SPP", "SPP (central plains)"), "PJM": ("PJM", "PJM (mid-Atlantic and Ohio valley)"),
         "CISO": ("CAISO", "CAISO (California)"), "MISO": ("MISO", "MISO (Midwest and South)"), "ISNE": ("ISO-NE", "ISO-NE (New England)"),
         "NYIS": ("NYISO", "NYISO (New York)"), "US48": ("Lower 48", "the lower 48 together")}


def demand():
    f = F["q1155"]
    R = rows("q1155")
    a = {}
    for r in R:
        if r["variable"] == "avg_demand_mw":
            e, y = r["label"].split(" ")
            a[(e, y)] = float(r["value"])
    for (e, y), v in a.items():
        check(f"demand: {e} {y} as route 1", v, f[f"avg_mw_y{y}_{e}"], tol=1e-9)
    same("demand: every area 2019 to 2025", sorted({y for _, y in a}), [str(y) for y in range(2019, 2026)])
    idx = {e: 100 * a[(e, "2025")] / a[(e, "2019")] for e in NAMES}
    for e in NAMES:
        check(f"demand: {e} 2025 against 2019 as route 1", idx[e] - 100, f[f"growth_{e}"], tol=1e-9)
    order = sorted((e for e in NAMES if e != "US48"), key=lambda e: -idx[e]) + ["US48"]
    same("demand: said: ERCOT +27.2% (55.7 GW, 43.8), SPP +11.1, PJM +5.4, CAISO +4.5, MISO +2.2, ISO-NE -2.5, NYISO -2.7, lower 48 +7.0",
         [(NAMES[e][0], half(idx[e] - 100, 1)) for e in order] + [half(a[("ERCO", "2025")] / 1e3, 1), half(a[("ERCO", "2019")] / 1e3, 1)],
         [("ERCOT", 27.2), ("SPP", 11.1), ("PJM", 5.4), ("CAISO", 4.5), ("MISO", 2.2), ("ISO-NE", -2.5), ("NYISO", -2.7), ("Lower 48", 7.0), 55.7, 43.8])
    brs = [{"label": NAMES[e][0], "value": round(idx[e], 3), "display": f"{idx[e]:.0f}%", "tone": "cardinal" if e == "ERCO" else "ink" if e == "US48" else "mark",
            "tick": True, "name": f"{NAMES[e][1]}: {a[(e, '2025')] / 1e3:.1f} GW, against {a[(e, '2019')] / 1e3:.1f}"} for e in order]
    put({"id": "demand2019_bars", "kind": "bars",
         "title": "The electricity each US grid operator's area drew from the grid in 2025, as a share of 2019's",
         "titleLines": 3, "source": SRC_930,
         "rows": brs, "holdRow": 0, "yMax": 140, "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "50"}, {"v": 100, "label": "100%"}],
         "ref": {"v": 100, "label": "as much as in 2019"},
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of its 2019 demand, in 2025,"},
         "notes": [{"i": 0, "dx": 6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["ERCOT: 27% more"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1155", "pct_of_2019": idx}})
    years = [str(y) for y in range(2019, 2026)]
    ev = [a[("ERCO", y)] / 1e3 for y in years]
    yo = {y: 100 * (a[("ERCO", y)] / a[("ERCO", str(int(y) - 1))] - 1) for y in years[1:]}
    for y in yo:
        check(f"demand ercot: {y} on the year before as route 1", yo[y], f[f"yoy_{y}_ERCO"], tol=1e-9)
    same("demand ercot: said: GW 43.8 43.4 44.8 49.2 51.0 52.8 55.7; grew in 5 of 6; 2020 -1.0%",
         ([half(v, 1) for v in ev], sum(1 for v in yo.values() if v > 0), half(yo["2020"], 1), f["years_grown_ERCO"]),
         ([43.8, 43.4, 44.8, 49.2, 51.0, 52.8, 55.7], 5, -1.0, 5))
    put({"id": "ercot_year_run", "kind": "run",
         "title": "The average demand on ERCOT's grid in Texas, each year from 2019 to 2025",
         "titleLines": 2, "source": SRC_930,
         "x": years, "xTicks": [{"i": i, "label": y} for i, y in enumerate(years)],
         "yMax": 60, "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "20"}, {"v": 40, "label": "40"}, {"v": 60, "label": "60 GW"}],
         "series": [{"name": "ERCOT", "tone": "cardinal", "values": [round(v, 4) for v in ev]}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW, ERCOT's average demand,"},
         "notes": [{"i": 6, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["55.7 GW in 2025,", "27% more than 2019"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.1)},
         "facts": {"question": "q1155", "ercot_avg_gw": dict(zip(years, ev))}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    heatoil()
    nvemag()
    demand()
    with open(os.path.join(HERE, "specs_check_bh.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
