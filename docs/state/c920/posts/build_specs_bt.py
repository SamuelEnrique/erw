"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y70's three kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBT.json. Nothing else is read.
Round Y70 kept three for the trade (round_y70.md), each mended after its faults were checked:
- Y75 (q1393): Texas's solar farms made more electricity than its coal plants from January to September 2026, 64.8 TWh against 50.2;
  in 2019, 3.4 against 71.8. Of the 34 states still burning a billion kWh or more of coal, solar farms out-made it in 5.
- Y76 (q1383): last winter was ERCOT's dearest on average of any held but 2020 to 2021's, $34.71 a MWh, with 6 days at $100 or more;
  this winter to 15 December, none.
- Y77 (q1398): 2.6 GW of coal plants retired in 2025, the least of any year from 2015; none yet in 2026 on EIA's August list,
  4.1 GW dated to retire in 2026 and 7.1 GW in 2027 on its October list of plants still running.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bt.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bt.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBT.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


# ---- Y75: Texas's solar farms against its coal plants (q1393) -------------------------------------------------------------------
SRC_T = ("Net generation, January to September of each year, terawatt-hours: solar farms (utility-scale; rooftop solar left out) and coal; 2026's months "
         "are EIA's first figures. Source: U.S. Energy Information Administration, Electric Power Monthly, via ERW (eia_state_generation_monthly).")


def texas():
    f = F["q1393"]
    m = {}
    for r in rows("q1393"):
        lab = r["label"].split()
        if lab[0] == "TX" and len(lab) == 3 and len(lab[2]) == 7:
            m[(lab[1], lab[2])] = float(r["value"])
    ys = [str(y) for y in range(2019, 2027)]
    js = {(fu, y): sum(m.get((fu, f"{y}-{k:02d}"), 0.0) for k in range(1, 10)) / 1e6 for fu in ("SUN", "COW") for y in ys}
    for y in ys:
        for fu in ("SUN", "COW"):
            check(f"texas: {fu} January to September {y} as route 1", js[(fu, y)], f[f"tx_{fu.lower()}_{y}_twh"], tol=1e-9)
    for fu in ("SUN", "COW"):
        check(f"texas: {fu} the whole of 2025 as route 1", sum(m[(fu, f"2025-{k:02d}")] for k in range(1, 13)) / 1e6, f[f"tx_{fu.lower()}_2025_year_twh"], tol=1e-9)
    mo = " ".join(f"{k:02d}" for k in range(1, 10) if m[("SUN", f"2026-{k:02d}")] > m[("COW", f"2026-{k:02d}")])
    same("texas: the months of 2026 solar led as route 1", mo, f["tx_months_solar_2026"])
    same("texas: said: 64.8 against 50.2 (2026), 3.4 against 71.8 (2019), 30.9 and 48.8 (2024), 51.4 and 52.5 (2025); every month but January; whole 2025 coal 68.9, "
         "solar 66.1; 5 of the 34 states burning a billion kWh of coal (AZ FL MS TX VA), 1 of 37 in 2019 (NV)",
         ([half(js[("SUN", y)], 1) for y in ("2026", "2019", "2024", "2025")], [half(js[("COW", y)], 1) for y in ("2026", "2019", "2024", "2025")], mo,
          half(f["tx_cow_2025_year_twh"], 1), half(f["tx_sun_2025_year_twh"], 1), f["bigcoal_solar_2026"], f["bigcoal_2026"], f["bigcoal_solar_2019"], f["bigcoal_2019"]),
         ([64.8, 3.4, 30.9, 51.4], [50.2, 71.8, 48.8, 52.5], "02 03 04 05 06 07 08 09", 68.9, 66.1, "AZ FL MS TX VA", 34, "NV", 37))
    put({"id": "tx_solar_coal_run", "kind": "run",
         "title": "Electricity Texas made from solar farms and from coal, January to September of each year, 2019 to 2026",
         "titleLines": 3, "source": SRC_T,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys)],
         "runYMin": 0, "yMax": 80, "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "20"}, {"v": 40, "label": "40"}, {"v": 60, "label": "60"}, {"v": 80, "label": "80 TWh"}],
         "series": [{"name": "Solar farms", "tone": "cardinal", "values": [js[("SUN", y)] for y in ys], "nameI": 4},
                    {"name": "Coal", "tone": "mark", "values": [js[("COW", y)] for y in ys], "nameI": 2}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": " TWh", "series": 0, "words": "solar farms,\nJanuary to September"},
         "notes": [{"i": 0, "dx": 6, "dy": -12, "tone": "mark", "series": 1, "anchor": "left", "text": ["coal 71.8"]},
                   {"i": 7, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["solar 64.8"]},
                   {"i": 7, "dx": -8, "dy": 16, "tone": "mark", "series": 1, "anchor": "right", "text": ["coal 50.2"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1393", "texas_jan_sep_twh": {y: {"solar": js[("SUN", y)], "coal": js[("COW", y)]} for y in ys},
                   "months_solar_led_2026": mo, "whole_2025_twh": {"solar": f["tx_sun_2025_year_twh"], "coal": f["tx_cow_2025_year_twh"]},
                   "states_burning_1_twh_of_coal_where_solar_led": {"2019": f["bigcoal_solar_2019"], "2026": f["bigcoal_solar_2026"]}}})
    brs = [{"label": lab, "value": js[(fu, y)], "display": f"{js[(fu, y)]:.1f}", "tone": "cardinal" if fu == "SUN" else "mark", "tick": True,
            "name": f"{lab}: {js[(fu, y)]:.1f} TWh"}
           for y, fu, lab in (("2019", "COW", "Coal, 2019"), ("2019", "SUN", "Solar farms, 2019"), ("2026", "COW", "Coal, 2026"), ("2026", "SUN", "Solar farms, 2026"))]
    put({"id": "tx_solar_coal_bars", "kind": "bars",
         "title": "Electricity Texas made from coal and from solar farms, January to September, 2019 against 2026",
         "titleLines": 3, "source": SRC_T,
         "rows": brs, "yMax": 80, "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "20"}, {"v": 40, "label": "40"}, {"v": 60, "label": "60"}, {"v": 80, "label": "80 TWh"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " TWh", "series": 0, "words": "January to September"},
         "notes": [{"i": 3, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["more than coal"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1393", "bars_twh": {b["label"]: b["value"] for b in brs}}})


# ---- Y76: ERCOT's winters (q1383) -----------------------------------------------------------------------------------------------
SRC_E = ("The day's mean of ERCOT's real-time price at the hub average (every 15-minute interval, Central time), dollars a megawatt-hour; winter is December "
         "to February. Source: ERCOT, settlement point prices, via ERW (ercot_all_hub_prices_history).")


def ercot():
    f = F["q1383"]
    dm = {}
    for r in rows("q1383"):
        lab = r["label"].split()
        if lab[0] == "day":
            dm[lab[1]] = float(r["value"])
    ws = list(range(2015, 2026))

    def wd(y):
        return sorted(d for d in dm if (d[:4] == str(y) and d[5:7] == "12") or (d[:4] == str(y + 1) and d[5:7] in ("01", "02")))
    cnt = {y: sum(1 for d in wd(y) if dm[d] >= 100) for y in ws}
    for y in ws:
        check(f"ercot: days at $100 or more, winter {y} as route 1", cnt[y], f[f"count_{y}"], tol=0)
        check(f"ercot: days held, winter {y} as route 1", len(wd(y)), f[f"held_{y}"], tol=0)
    dec = sorted(d for d in dm if d[:7] == "2026-12")
    check("ercot: December 2026 days held as route 1", len(dec), f["held_dec2026"], tol=0)
    check("ercot: December 2026 dearest as route 1", max(dm[d] for d in dec), f["max_dec2026"], tol=1e-9)
    same("ercot: said: 6 days (1 Dec, 24 to 28 Jan), $263 on 25 Jan, mean $34.71; winters' means 16.60 22.76 26.72 24.95 16.83 487.29 33.36 31.50 23.12 29.50 34.71; "
         "this winter to 15 December 0 days, dearest $36.93 on 8 December, mean $23.82",
         (cnt[2025], f["list_2025"], half(f["max_2025"]), f["max_day_2025"], [half(f[f"mean_{y}"], 2) for y in ws], f["count_dec2026"], f["last_dec2026"],
          half(f["max_dec2026"], 2), f["max_day_dec2026"], half(f["mean_dec2026"], 2)),
         (6, "2025-12-01 2026-01-24 2026-01-25 2026-01-26 2026-01-27 2026-01-28", 263.0, "2026-01-25",
          [16.6, 22.76, 26.72, 24.95, 16.83, 487.29, 33.36, 31.5, 23.12, 29.5, 34.71], 0, "2026-12-15", 36.93, "2026-12-08", 23.82))
    lab = [f"{str(y)[2:]}-{str(y + 1)[2:]}" for y in ws] + ["26-27"]
    vals = [cnt[y] for y in ws] + [f["count_dec2026"]]
    brs = [{"label": f"Winter {lab[i]}" if i < len(ws) else "This winter, to 15 Dec", "value": v,
            "display": str(v), "tone": "cardinal" if i == len(ws) - 1 else ("mark" if i < len(ws) else "ink"), "tick": True,
            "name": f"winter {lab[i]}: {v} days at $100 or more" + ("" if i < len(ws) else ", to 15 December")} for i, v in enumerate(vals)]
    put({"id": "ercot_winter_days_bars", "kind": "bars",
         "title": "Days when power in Texas averaged $100 a megawatt-hour or more on ERCOT's grid, each winter from 2015 to 2016",
         "titleLines": 3, "source": SRC_E,
         "rows": brs, "yMax": 10, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10 days"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "days at $100 or more,"},
         "notes": [{"i": 5, "dx": 0, "dy": -10, "tone": "mark", "series": 0, "anchor": "center", "text": ["9"]},
                   {"i": 10, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["6, last winter"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1383", "days_at_100": dict(zip(lab, vals)), "winter_means_usd": {lab[i]: f[f"mean_{y}"] for i, y in enumerate(ws)},
                   "this_winter_to": f["last_dec2026"]}})
    w = wd(2025)
    put({"id": "ercot_winter_daily_run", "kind": "run",
         "title": "What power cost each day on ERCOT's grid in Texas, last winter, December 2025 to February 2026",
         "titleLines": 3, "source": SRC_E,
         "x": [f"{int(d[8:])} {MON[int(d[5:7]) - 1]}" for d in w],
         "xTicks": [{"i": i, "label": f"1 {MON[int(d[5:7]) - 1]}"} for i, d in enumerate(w) if d[8:] == "01"],
         "runYMin": 0, "yMax": 300, "yTicks": [{"v": 0, "label": "0"}, {"v": 100, "label": "100"}, {"v": 200, "label": "200"}, {"v": 300, "label": "$300 a MWh"}],
         "series": [{"name": "The day's mean", "tone": "cardinal", "values": [dm[d] for d in w], "nameI": 40}],
         "noBand": True,
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a megawatt-hour,\nthe day's mean"},
         "notes": [{"i": w.index("2026-01-25"), "dx": 8, "dy": 4, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["$263, 25 January"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1383", "days_at_100": f["list_2025"], "mean_usd": f["mean_2025"]}})


# ---- Y77: coal plants retired, and dated to retire (q1398) ---------------------------------------------------------------------
SRC_C = ("Coal generators' capacity, gigawatts, by the year of their retirement date (EIA-860M's retired generators, August 2026's list) or of their "
         "planned retirement date (its operating generators, October 2026's list; a planned date can move). Source: U.S. Energy Information "
         "Administration, Form EIA-860M, via ERW (eia860m_retired_generators_all, eia860m_operating_generators).")


def coal():
    f = F["q1398"]
    ret = collections.defaultdict(float); pl = collections.defaultdict(float)
    for r in rows("q1398"):
        if r["variable"] == "coal_mw_retired":
            ret[r["ts_utc"][:4]] += float(r["value"])
        elif r["variable"] == "coal_mw_planned_retirement":
            pl[r["ts_utc"][:4]] += float(r["value"])
    ys = [str(y) for y in range(2015, 2027)]
    for y in ys:
        check(f"coal: GW retired {y} as route 1", ret[y] / 1000, f[f"gw_{y}"], tol=1e-9)
    for y in ("2026", "2027"):
        check(f"coal: GW dated to retire {y} as route 1", pl[y] / 1000, f[f"planned_gw_{y}"], tol=1e-9)
    same("coal: said: 16.7 8.7 6.9 14.6 14.5 12.1 6.4 15.1 9.5 4.5 2.6 0 GW from 2015; 2025 the least; dated 4.1 GW 2026 (9 units, CO IN MI MN), 7.1 GW 2027 (19 units)",
         ([half(ret[y] / 1000, 1) for y in ys], min(ys[:-1], key=lambda y: ret[y]), half(f["planned_gw_2026"], 1), f["planned_units_2026"], f["planned_list_2026"],
          half(f["planned_gw_2027"], 1), f["planned_units_2027"]),
         ([16.7, 8.7, 6.9, 14.6, 14.5, 12.1, 6.4, 15.1, 9.5, 4.5, 2.6, 0.0], "2025", 4.1, 9, "CO IN MI MN", 7.1, 19))
    brs = [{"label": y if y != "2026" else "2026, to August", "value": ret[y] / 1000, "display": f"{ret[y] / 1000:.1f}",
            "tone": "cardinal" if y == "2025" else "mark", "tick": True, "name": f"{y}: {ret[y] / 1000:.1f} GW of coal retired"} for y in ys]
    put({"id": "coal_retired_bars", "kind": "bars",
         "title": "Coal power plants retired in America each year, 2015 to 2026",
         "titleLines": 2, "source": SRC_C,
         "rows": brs, "yMax": 20, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15"}, {"v": 20, "label": "20 GW"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "retired,"},
         "notes": [{"i": 0, "dx": 0, "dy": -10, "tone": "mark", "series": 0, "anchor": "left", "text": ["16.7"]},
                   {"i": 10, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["2.6"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1398", "gw_retired": {y: ret[y] / 1000 for y in ys}, "retired_list": "August 2026"}})
    b2 = [{"label": "Retired in 2025", "value": ret["2025"] / 1000, "display": f"{ret['2025'] / 1000:.1f}", "tone": "mark", "tick": True, "name": "retired in 2025"},
          {"label": "Retired in 2026, to August", "value": ret["2026"] / 1000, "display": f"{ret['2026'] / 1000:.1f}", "tone": "mark", "tick": True, "name": "retired in 2026 to August"},
          {"label": "Still dated for 2026", "value": pl["2026"] / 1000, "display": f"{pl['2026'] / 1000:.1f}", "tone": "cardinal", "tick": True, "name": "dated to retire in 2026"},
          {"label": "Dated for 2027", "value": pl["2027"] / 1000, "display": f"{pl['2027'] / 1000:.1f}", "tone": "cardinal", "tick": True, "name": "dated to retire in 2027"}]
    put({"id": "coal_dated_bars", "kind": "bars",
         "title": "Coal power plants retired in 2025 and 2026, and still dated to retire in 2026 and 2027",
         "titleLines": 3, "source": SRC_C,
         "rows": b2, "yMax": 8, "yTicks": [{"v": 0, "label": "0"}, {"v": 2, "label": "2"}, {"v": 4, "label": "4"}, {"v": 6, "label": "6"}, {"v": 8, "label": "8 GW"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "of coal"},
         "notes": [{"i": 2, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["Colorado, Indiana,", "Michigan, Minnesota"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1398", "gw": {b["label"]: b["value"] for b in b2}, "lists": "retired: August 2026; dated: October 2026"}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    texas(); ercot(); coal()
    with open(os.path.join(HERE, "specs_check_bt.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
