"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y75's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/q1482.csv, q1498.csv and q1495.csv, and each figure said in words is checked against answersBY.json.
Nothing else is read. Round Y75 kept three for the trade (round_y75.md), after their faults were checked:
- Y86 (q1482): from 1 to 14 December 2026 the tie with Hydro-Quebec carried 48 MW into New England on average, against between
  1,264 and 1,796 MW in every year from 2018 to 2024; in 2025 it carried 112 MW the other way. Power flowed in on 9 of the 14 days
  of 2026 and 7 of 2025, against all 14 in every year before.
- Y87 (q1498): in the seven months from February to August 2026 together, ERCOT's batteries of 2 to 4 hours took in $10,733 per MW
  of power in Texas's markets, 40% more than the $7,681 of those under 2 hours; the fleet $9,126.
- Y88 (q1495): from January to July 2026 America's product supplied of hydrocarbon gas liquids was 3.92 million barrels a day,
  817,000 more than in 2019, while finished motor gasoline fell 546,000 barrels a day to 8.77 million.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_by.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_by.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import calendar
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBY.json"), encoding="utf-8"))["answers"]}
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


def mw(v):
    """a mean flow in words: into New England above zero, out of it below."""
    return f"{half(v):,.0f} MW in" if half(v) >= 0 else f"{-half(v):,.0f} MW out"


# ---------------- Y86: New England's power from Hydro-Quebec, December
SRC_N = ("Net flow over each day between Hydro-Quebec's grid and ISO New England's, as ISO New England reports it to EIA (Canadian grids do "
         "not report to EIA-930), 1 to 14 December, Eastern days. Source: U.S. EIA, Hourly Electric Grid Monitor (EIA-930), via ERW "
         "(interchange_pair_daily).")


def hq_tie():
    f = F["q1482"]
    day = collections.defaultdict(dict); mean = {}
    for r in rows("q1482"):
        if r["label"].startswith("hqt day "):
            day[r["ts_utc"][:4]][r["ts_utc"][:10]] = float(r["value"])
        elif r["table"] == "interchange_pair_daily":
            mean[(r["label"].split()[0], r["label"].split()[1])] = float(r["value"])
    ys = [str(y) for y in range(2018, 2027)]
    din = {}
    for y in ys:
        check(f"hq tie: {y} has 14 days", len(day[y]), f[f"hqt_days_{y}"])
        din[y] = sum(1 for v in day[y].values() if v > 0)
        check(f"hq tie: {y} days into New England as route 1", din[y], f[f"hqt_days_in_{y}"])
        check(f"hq tie: {y} mean of the days as route 1", sum(day[y].values()) / len(day[y]), f[f"hqt_mean_mw_{y}"], tol=1e-9)
        check(f"hq tie: {y} the year's row as route 1", mean[("hqt", y)], f[f"hqt_mean_mw_{y}"], tol=1e-9)
        check(f"hq tie: {y} New Brunswick's row as route 1", mean[("nbso", y)], f[f"nbso_mean_mw_{y}"], tol=1e-9)
    hq = {y: mean[("hqt", y)] for y in ys}; nb = {y: mean[("nbso", y)] for y in ys}
    same("hq tie: said: 48 MW in for 2026; 1,264 to 1,796 in 2018 to 2024; 112 out in 2025; New Brunswick 138 in for 2026; 9 and 7 days in, 14 every year before",
         (half(hq["2026"]), half(min(hq[y] for y in ys[:7])), half(max(hq[y] for y in ys[:7])), half(-hq["2025"]), half(nb["2026"]), din["2026"], din["2025"],
          sorted({din[y] for y in ys[:7]})),
         (48.0, 1264.0, 1796.0, 112.0, 138.0, 9, 7, [14]))
    brs = [{"label": y, "value": din[y], "display": f"{din[y]}", "tone": "cardinal" if y >= "2025" else "mark", "tick": True,
            "name": f"1 to 14 December {y}: on average {mw(hq[y])}"} for y in ys]
    same("hq tie: said: the bars' years and days", [(b["label"], b["display"]) for b in brs],
         [("2018", "14"), ("2019", "14"), ("2020", "14"), ("2021", "14"), ("2022", "14"), ("2023", "14"), ("2024", "14"), ("2025", "7"), ("2026", "9")])
    same("hq tie: said: the bars' names", [b["name"].split(": ")[1] for b in brs],
         ["on average 1,659 MW in", "on average 1,607 MW in", "on average 1,552 MW in", "on average 1,528 MW in", "on average 1,796 MW in",
          "on average 1,264 MW in", "on average 1,459 MW in", "on average 112 MW out", "on average 48 MW in"])
    put({"id": "ne_hq_tie_days_bars", "kind": "bars",
         "title": "Days from 1 to 14 December on which power flowed from Hydro-Quebec into New England, each year from 2018 to 2026",
         "titleLines": 3, "source": "A day counts when the day's net flow ran into New England. " + SRC_N,
         "rows": brs, "yMax": 14,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 7, "label": "7"}, {"v": 14, "label": "14 days"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " of 14 days", "series": 0, "words": "power flowed from Hydro-Quebec\ninto New England,"},
         "notes": [{"i": 8, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["48 MW in", "on average"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1482", "days_in": din, "hqt_mean_mw": hq}})
    put({"id": "ne_hq_canada_ties_run", "kind": "run",
         "title": "Average power flowing into New England from Hydro-Quebec and from New Brunswick, 1 to 14 December, each year from 2018 to 2026",
         "titleLines": 3, "source": "Below zero, power flowed out of New England. " + SRC_N,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys)],
         "runYMin": -500, "yMax": 2000,
         "yTicks": [{"v": -500, "label": "-500"}, {"v": 0, "label": "0"}, {"v": 500, "label": "500"}, {"v": 1000, "label": "1,000"}, {"v": 1500, "label": "1,500"},
                    {"v": 2000, "label": "2,000 MW"}],
         "series": [{"name": "New Brunswick", "tone": "mark", "values": [nb[y] for y in ys], "nameI": 2},
                    {"name": "Hydro-Quebec", "tone": "cardinal", "values": [hq[y] for y in ys], "nameI": 4}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": " MW", "series": 1, "words": "from Hydro-Quebec on average,\nbelow zero out of New England"},
         "notes": [{"i": 8, "dx": -8, "dy": -14, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["48 MW in 2026"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1482", "hqt_mean_mw": hq, "nbso_mean_mw": nb}})


# ---------------- Y87: ERCOT's battery revenue per MW, by duration
SRC_E = ("Energy and reserve sales in ERCOT's markets, with real-time energy valued at the hub average's price, not each battery's own node; "
         "contracts outside the market and most settlement charges are left out, so it is not what any battery was paid. Per MW: over the "
         "months' average MW. A battery's class is a floor on the hours it was seen to hold; the class of 4 hours and over (6 batteries, "
         "10 to 570 MW) is left out. Source: ERCOT, 60-day disclosure reports, the ERW's sums, via ERW (ercot_storage_rt_monthly).")
CL = [("esr_class_under_2h", "Under 2 hours"), ("esr_class_2_to_4h", "2 to 4 hours"), ("esr_fleet", "Whole fleet")]


def ercot_esr():
    f = F["q1498"]
    rv = collections.defaultdict(dict); mws = collections.defaultdict(dict)
    for r in rows("q1498"):
        c = r["entity"].split(":")[1]; m = r["ts_utc"][:7]
        if r["variable"] == "revenue_market_hub_usd":
            rv[c][m] = float(r["value"])
        elif r["variable"] == "mw":
            mws[c][m] = float(r["value"])
    ms = [f"2026-{m:02d}" for m in range(2, 9)]
    per = {}; mon = {}
    for c, _ in CL + [("esr_class_4h_and_over", "")]:
        check(f"esr: {c} months as route 1", len(rv[c]), f[f"months_{c}"])
        per[c] = sum(rv[c][m] for m in ms) / (sum(mws[c][m] for m in ms) / len(ms))
        check(f"esr: {c} per MW as route 1", per[c], f[f"usd_per_mw_{c}"], tol=1e-6)
        check(f"esr: {c} mean MW as route 1", sum(mws[c][m] for m in ms) / len(ms), f[f"mean_mw_{c}"], tol=1e-6)
        mon[c] = [rv[c][m] / mws[c][m] for m in ms]
        check(f"esr: {c} the months' per MW summed as route 1", sum(mon[c]), f[f"sum_monthly_per_mw_{c}"], tol=1e-3)
    a, b, fl = per["esr_class_2_to_4h"], per["esr_class_under_2h"], per["esr_fleet"]
    same("esr: said: $10,733 for 2 to 4 hours, 40% more than $7,681 under 2 hours; fleet $9,126 over about 20 GW",
         (half(a), half(100 * (a / b - 1)), half(b), half(fl), half(f["mean_mw_esr_fleet"] / 1000)), (10733.0, 40.0, 7681.0, 9126.0, 20.0))
    brs = [{"label": n, "value": per[c], "display": f"${half(per[c]):,.0f}", "tone": "cardinal" if c == "esr_class_2_to_4h" else ("ink" if c == "esr_fleet" else "mark"),
            "tick": True, "name": f"{n}: {sum(mws[c][m] for m in ms) / len(ms):,.0f} MW on average"} for c, n in CL]
    same("esr: said: the bars", [(x["label"], x["display"]) for x in brs], [("Under 2 hours", "$7,681"), ("2 to 4 hours", "$10,733"), ("Whole fleet", "$9,126")])
    put({"id": "ercot_esr_class_per_mw_bars", "kind": "bars",
         "title": "What ERCOT's batteries took in per MW of power in Texas's markets, February to August 2026 together, by hours of storage",
         "titleLines": 3, "source": SRC_E,
         "rows": brs, "yMax": 12000,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 4000, "label": "4,000"}, {"v": 8000, "label": "8,000"}, {"v": 12000, "label": "$12,000"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "per MW, February to August\n2026 together,"},
         "notes": [{"i": 1, "dx": 0, "dy": -44, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["40% more"]}],
         "holdRow": 1,
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1498", "usd_per_mw": {c: per[c] for c, _ in CL}}})
    hi = max(max(mon[c]) for c, _ in CL)
    same("esr: said: every month's per MW is above zero and below $3,000", (min(min(mon[c]) for c, _ in CL) > 0, hi < 3000), (True, True))
    put({"id": "ercot_esr_class_month_run", "kind": "run",
         "title": "What ERCOT's batteries took in per MW of power each month of 2026, by hours of storage",
         "titleLines": 3, "source": SRC_E,
         "x": [calendar.month_name[int(m[5:])] + " 2026" for m in ms], "xTicks": [{"i": i, "label": calendar.month_abbr[int(m[5:])]} for i, m in enumerate(ms)],
         "runYMin": 0, "yMax": 3000,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 1000, "label": "1,000"}, {"v": 2000, "label": "2,000"}, {"v": 3000, "label": "$3,000"}],
         "series": [{"name": "Under 2 hours", "tone": "mark", "values": mon["esr_class_under_2h"], "nameI": 5},
                    {"name": "2 to 4 hours", "tone": "cardinal", "values": mon["esr_class_2_to_4h"], "nameI": 3}],
         "noBand": True,
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 1, "words": "per MW in the month,\n2 to 4 hours"},
         "notes": [{"i": 6, "dx": -8, "dy": -14, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["$10,733 in the seven months"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.1)},
         "facts": {"question": "q1498", "usd_per_mw_month": {c: dict(zip(ms, mon[c])) for c, _ in CL}}})


# ---------------- Y88: gas liquids up, gasoline down
SRC_P = ("Product supplied, EIA's measure of what leaves primary stocks for use, not fuel burned: barrels a day over January to July of "
         "each year. Hydrocarbon gas liquids are EIA's group of ethane, propane, the butanes and pentanes; in 2021, the newest year the "
         "table splits them, ethane was 52.5% of them. Source: U.S. EIA, Petroleum Supply Monthly, via ERW (eia_product_supplied_monthly).")


def products():
    f = F["q1495"]
    s = {}
    for r in rows("q1495"):
        k = tuple(r["label"].split())
        assert k not in s, k
        s[k] = float(r["value"])
    ys = [str(y) for y in range(2019, 2027)]
    kbd = {p: [] for p in ("MNGUPUS1", "MGFUPUS1")}
    for p in kbd:
        for y in ys:
            v = s[(p, y)] / sum(calendar.monthrange(int(y), m)[1] for m in range(1, 8))
            check(f"products: {p} {y} barrels a day as route 1", v, f[f"janjul_kbd_{y}_{p}"], tol=1e-9)
            kbd[p].append(v / 1000)
    check("products: ethane's share of 2021 as route 1", 100 * s[("METUPUS1", "2021", "year")] / s[("MNGUPUS1", "2021", "year")], f["ethane_share_of_hgl_last_year"], tol=1e-9)
    hg, gs = kbd["MNGUPUS1"], kbd["MGFUPUS1"]
    same("products: said: gas liquids 3.92 million, 817,000 more than 2019; gasoline down 546,000 to 8.77 million; ethane 52.5% in 2021",
         (half(hg[-1], 2), half(1000 * (hg[-1] - hg[0])), half(1000 * (gs[0] - gs[-1])), half(gs[-1], 2), half(f["ethane_share_of_hgl_last_year"], 1), f["ethane_last_year"]),
         (3.92, 817.0, 546.0, 8.77, 52.5, 2021))
    brs = [{"label": y, "value": hg[i], "display": f"{half(hg[i], 2):.2f}", "tone": "cardinal" if y == "2026" else "mark", "tick": True,
            "name": f"January to July {y}: gasoline {half(gs[i], 2):.2f} million"} for i, y in enumerate(ys)]
    same("products: said: the bars", [(x["label"], x["display"]) for x in brs],
         [("2019", "3.10"), ("2020", "3.10"), ("2021", "3.37"), ("2022", "3.45"), ("2023", "3.43"), ("2024", "3.60"), ("2025", "3.86"), ("2026", "3.92")])
    put({"id": "hgl_janjul_bars", "kind": "bars",
         "title": "America's product supplied of hydrocarbon gas liquids, January to July, each year from 2019 to 2026",
         "titleLines": 3, "source": SRC_P,
         "rows": brs, "yMax": 4.5,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 1.5, "label": "1.5"}, {"v": 3, "label": "3.0"}, {"v": 4.5, "label": "4.5 million barrels a day"}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": " million", "series": 0, "words": "barrels a day of gas liquids,"},
         "notes": [{"i": 7, "dx": 0, "dy": -44, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["+817,000"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1495", "hgl_million_bd": dict(zip(ys, hg)), "gasoline_million_bd": dict(zip(ys, gs))}})
    put({"id": "hgl_gasoline_janjul_run", "kind": "run",
         "title": "America's product supplied of finished motor gasoline and of hydrocarbon gas liquids, January to July, each year from 2019 to 2026",
         "titleLines": 3, "source": SRC_P,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys)],
         "runYMin": 0, "yMax": 10,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 2.5, "label": "2.5"}, {"v": 5, "label": "5.0"}, {"v": 7.5, "label": "7.5"}, {"v": 10, "label": "10 million barrels a day"}],
         "series": [{"name": "Finished motor gasoline", "tone": "ink", "values": gs, "nameI": 3},
                    {"name": "Gas liquids", "tone": "cardinal", "values": hg, "nameI": 3}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 2, "suffix": " million", "series": 1, "words": "barrels a day of gas liquids,"},
         "notes": [{"i": 7, "dx": -8, "dy": -14, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["+817,000 on 2019"]},
                   {"i": 7, "dx": -8, "dy": -14, "tone": "ink", "series": 0, "anchor": "right", "text": ["-546,000 on 2019"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1495", "hgl_million_bd": dict(zip(ys, hg)), "gasoline_million_bd": dict(zip(ys, gs))}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    hq_tie(); ercot_esr(); products()
    with open(os.path.join(HERE, "specs_check_by.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
