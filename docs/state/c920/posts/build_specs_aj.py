"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y34's four kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAJ.json. Nothing else is read.
Round Y34 kept four, all for the trade (round_y34.md):
- Y16 (q665): Texas's grid runs more battery power than California's, but California's batteries hold nearly twice the energy.
- Y17 (q668): last February, Texas's midday power price was the lowest of any month since 2015.
- Y18 (q667): West Texas's real-time price lost its premium over Houston's in 2026 (it has come and gone before).
- Y19 (q663): California came within 3% of its 2022 peak in 2026 with no energy emergency alert.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_aj.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_aj.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {}
for nm_ in ("answersAJ.json",):
    J.update({a["id"]: a for a in json.load(open(os.path.join(S.ANS, nm_), encoding="utf-8"))["answers"]})
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- Y16: battery power against stored energy (q665) ----------------------------------------------------------------------------
def batteries():
    f = F["q665"]
    MW = collections.Counter(); MWH = collections.Counter(); OY = collections.Counter()
    for r in rows("q665"):
        lb = r["role"]
        if lb.startswith("mw_"):
            MW[lb[3:]] += float(r["value"])
        elif lb.startswith("mwh_"):
            MWH[lb[4:]] += float(r["value"])
        elif lb.startswith("oy_"):
            _, k, y = lb.split("_")
            OY[(k, int(y))] += float(r["value"])
    NAME = {"ERCOT": "Texas (ERCOT)", "CAISO": "California (CAISO)", "MISO": "Midwest (MISO)", "PJM": "Mid-Atlantic (PJM)",
            "SPP": "Central (SPP)", "NYISO": "New York", "ISO-NE": "New England", "none": "Rest of the US"}
    same("batdur: the grids held", sorted(MW), sorted(NAME))
    # the axis words: eight bars leave room for about eight letters each (12:24 stills: the full names ran into each other)
    SHORT = {"ERCOT": "Texas", "CAISO": "California", "MISO": "Midwest", "PJM": "Mid-Atl.", "SPP": "Plains", "NYISO": "New York", "ISO-NE": "New Eng.", "none": "Others"}
    H = {k: MWH[k] / MW[k] for k in MW}
    for k in H:
        check(f"batdur: {k} MW as route 1", MW[k], f[f"mw_{k}"], tol=1e-6)
        check(f"batdur: {k} hours as route 1", H[k], f[f"hours_{k}"], tol=1e-9)
    order = sorted(H, key=H.get)
    same("batdur: said: 19.6 GW against 17.3 GW; 33.0 GWh against 59.7 GWh; 1.7 and 3.5 hours; Texas the shortest of every grid, California the longest",
         (round(MW["ERCOT"] / 1e3, 1), round(MW["CAISO"] / 1e3, 1), round(MWH["ERCOT"] / 1e3, 1), round(MWH["CAISO"] / 1e3, 1),
          round(H["ERCOT"], 1), round(H["CAISO"], 1), order[0], order[-1]),
         (19.6, 17.3, 33.0, 59.7, 1.7, 3.5, "ERCOT", "CAISO"))
    ys = list(range(2019, 2027))
    CUM = {k: [sum(v for (k2, y2), v in OY.items() if k2 == k and y2 <= y) for y in ys] for k in ("ERCOT", "CAISO")}
    for k in CUM:
        for i, y in enumerate(ys):
            check(f"batdur: {k} in service by {y} as route 1", CUM[k][i], f[f"cum_mw_{k}_{y}"], tol=1e-6)
    passes = min(y for i, y in enumerate(ys) if CUM["ERCOT"][i] > CUM["CAISO"][i])
    same("batdur: said: Texas passes California in 2026 (units in service in October 2026, by the year each started)", passes, int(f["ercot_passes_caiso_year"]))
    same("batdur: said: 2026 at 19.6 GW and 17.3 GW is the whole fleet", (round(CUM["ERCOT"][-1] / 1e3, 1), round(CUM["CAISO"][-1] / 1e3, 1)), (19.6, 17.3))
    S.CHECKS.append("note batdur: hours " + str({k: round(H[k], 2) for k in order}))
    src = ("Source: EIA-860M, October 2026, batteries in service, via ERW (storage_capacity). Each grid's stored energy (MWh) over its power (MW); "
           "one California unit of 17.5 MW gives no energy and counts as none.")
    put({"id": "batdur_bars", "kind": "bars",
         "title": "How many hours America's batteries can run at full power, by grid, October 2026",
         "titleLines": 3, "source": src + " Mid-Atl.: PJM; Plains: SPP; Others: outside the seven grids.",
         "rows": [{"label": SHORT[k], "value": round(H[k], 4), "display": f"{H[k]:.1f}",
                   "tone": "cardinal" if k in ("ERCOT", "CAISO") else "ink", "tick": True, "name": NAME[k]} for k in order],
         "yMax": 4.0, "yTicks": [{"v": 0, "label": "0"}, {"v": 1, "label": "1"}, {"v": 2, "label": "2"}, {"v": 3, "label": "3"}, {"v": 4, "label": "4 hours"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " hours", "series": 0, "words": "at full power, then empty:"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q665", "hours": H, "mw": dict(MW), "mwh": dict(MWH)}})
    put({"id": "batdur_run", "kind": "run",
         "title": "Battery power running in Texas's grid and in California's, by the year it started, 2019 to 2026",
         "titleLines": 3,
         "source": src[:src.index(" Each grid's")] + " Batteries still in service in October 2026, by the year each started; any since retired are not counted.",
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys) if y in (2019, 2021, 2023, 2026)],
         "runYMin": 0, "yMax": 22, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15"}, {"v": 20, "label": "20 GW"}],
         "series": [{"name": "Texas (ERCOT)", "tone": "cardinal", "values": [round(v / 1e3, 4) for v in CUM["ERCOT"]], "nameV": 3},
                    {"name": "California (CAISO)", "tone": "mark", "values": [round(v / 1e3, 4) for v in CUM["CAISO"]], "nameV": 13}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "of batteries in Texas's grid by"},
         "endWords": ["2026: Texas passes", "California"],
         "endAt": {"px": 0.6, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q665", "cum_mw": {k: dict(zip(map(str, ys), v)) for k, v in CUM.items()}}})


# ---- Y17: February's midday price in Texas (q668) -------------------------------------------------------------------------------
def february():
    f = F["q668"]
    MD = {}; PM = {}; ALL = {}
    for r in rows("q668"):
        lb = r["role"]
        if lb.startswith("febmd"):
            MD[int(lb[5:])] = float(r["value"])
        elif lb.startswith("febpm"):
            PM[int(lb[5:])] = float(r["value"])
        elif lb == "mdall":
            ALL[r["label"]] = float(r["value"])
    ys = list(range(2015, 2027))
    same("febmid: Februaries held, 2015 to 2026", (sorted(MD), sorted(PM)), (ys, ys))
    for y in ys:
        check(f"febmid: {y} midday as route 1", MD[y], f[f"feb_md_{y}"], tol=1e-9)
        check(f"febmid: {y} evening as route 1", PM[y], f[f"feb_pm_{y}"], tol=1e-9)
    lo = sorted(ALL, key=ALL.get)
    same("febmid: said: $2.99, the lowest of all 144 months from January 2015; $25.89 in the evening; next February 2024 $4.925, March 2024 $7.88; q1 below zero",
         (MD[2026], lo[0], len(ALL), min(ALL), PM[2026], lo[1], round(ALL[lo[1]], 3), lo[2], ALL[lo[2]], f["midday_q1_2026_02"] < 0),
         (2.99, "2026-02", 144, "2015-01", 25.89, "2024-02", 4.925, "2024-03", 7.88, True))
    S.CHECKS.append("note febmid: February midday " + str(MD) + " evening " + str(PM))
    src = ("Source: ERCOT real-time prices via ERW (ercot_peak_premium_monthly). Median of February's 15-minute prices at ERCOT's hub average, "
           "noon to 4 pm Central clock. Wholesale, not a bill.")
    put({"id": "febmid_bars", "kind": "bars",
         "title": "Texas's typical power price from noon to 4 pm each February, 2015 to 2026",
         "titleLines": 3, "source": src + " The typical price is the median.",
         "rows": [{"label": str(y), "value": round(MD[y], 4), "display": f"${MD[y]:.2f}" if y in (2015, 2022, 2024, 2026) else "",
                   "tone": "cardinal" if y == 2026 else "ink", "tick": y in (2015, 2018, 2021, 2024, 2026), "name": str(y)} for y in ys],
         "yMax": 26, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "$20 a MWh"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a MWh at midday\nin February"},
         "notes": [{"i": 10, "dx": 104, "dy": -14, "tone": "cardinal", "series": 0, "anchor": "right",
                    "text": ["The lowest of any", "month since 2015"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q668", "february_midday_median": MD}})
    ymax = 5 * (int(max(PM.values()) / 5) + 2)
    put({"id": "febmid_run", "kind": "run",
         "title": "Texas's typical power price each February, from 4 to 9 pm and from noon to 4 pm, 2015 to 2026",
         "titleLines": 3, "source": src.replace("noon to 4 pm Central clock", "4 to 9 pm and noon to 4 pm, Central clock") + " The typical price is the median.",
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys) if y in (2015, 2018, 2021, 2024, 2026)],
         "runYMin": 0, "yMax": ymax, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "$30 a MWh"}],
         "series": [{"name": "4 to 9 pm", "tone": "mark", "values": [round(PM[y], 4) for y in ys], "nameV": round(PM[2015] + 3, 1)},
                    {"name": "Noon to 4 pm", "tone": "cardinal", "values": [round(MD[y], 4) for y in ys], "nameV": round(MD[2015] - 6, 1)}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 1, "words": "a MWh at midday in February"},
         "endWords": ["2026: $2.99", "at midday"],
         "endAt": {"px": 0.62, "py": 0.6},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q668", "february_midday_median": MD, "february_evening_median": PM}})
    same("febmid_run: yMax above every February evening median", ymax > max(PM.values()) and ymax >= 30, True)


# ---- Y18: West Texas against Houston (q667) -------------------------------------------------------------------------------------
def west():
    f = F["q667"]
    W = {}; H = {}
    for r in rows("q667"):
        lb = r["role"]
        if lb.startswith("rtm_year_LZ_WEST_"):
            W[int(lb[-4:])] = float(r["value"])
        elif lb.startswith("rtm_year_LZ_HOUSTON_"):
            H[int(lb[-4:])] = float(r["value"])
    ys = list(range(2015, 2027))
    same("westprem: years held, 2015 to 2026", (sorted(W), sorted(H)), (ys, ys))
    R = {y: W[y] / H[y] for y in ys}
    for y in ys:
        check(f"westprem: {y} premium as route 1", 100 * (R[y] - 1), f[f"rtm_year_west_pct_over_houston_{y}"], tol=1e-9)
    same("westprem: said: 2025 27% (whole year; 25% over the same days); 2026 level (to 13 December); below Houston in 2016, 2017, 2021, 2022",
         (round(100 * (R[2025] - 1)), round(f["rtm_west_pct_over_houston_2025"]), round(100 * (R[2026] - 1), 1) == 0.0,
          f["last_interval_2026"][:10], [y for y in ys if R[y] < 1 and y != 2026]),
         (27, 25, True, "2026-12-13", [2016, 2017, 2021, 2022]))
    same("westprem: said (the post): $42.16 against $33.66 (2025, same days), $34.14 and $34.15 (2026)",
         (round(f["spp_rtm_LZ_WEST_2025"], 2), round(f["spp_rtm_LZ_HOUSTON_2025"], 2), round(W[2026], 2), round(H[2026], 2)), (42.16, 33.66, 34.14, 34.15))
    S.CHECKS.append("note westprem: ratio " + str({y: round(R[y], 3) for y in ys}))
    src = ("Source: ERCOT real-time load zone prices (NP6-785-ER) via ERW (ercot_zone_prices_history). Mean of the year's 15-minute prices "
           "in the West and Houston load zones; 2026 to 13 December. Not what customers pay.")
    put({"id": "westprem_bars", "kind": "bars",
         "title": "What real-time power costs in West Texas for each $1 it costs in Houston, 2015 to 2026",
         "titleLines": 3, "source": src,
         "rows": [{"label": str(y), "value": round(R[y], 4), "display": f"${R[y]:.2f}" if y in (2016, 2020, 2025, 2026) else "",
                   "tone": "cardinal" if y == 2026 else "ink", "tick": y in (2015, 2018, 2021, 2024, 2026), "name": str(y)} for y in ys],
         "yMax": 1.5, "yTicks": [{"v": 0, "label": "0"}, {"v": 0.5, "label": "0.50"}, {"v": 1, "label": "$1.00"}],
         "ref": {"v": 1.0, "label": "Same as Houston"},
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "in West Texas for each $1\nin Houston, in"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q667", "ratio": R}})
    y5 = list(range(2022, 2027))
    put({"id": "westprem_run", "kind": "run",
         "title": "The real-time power price in West Texas and in Houston, each year from 2022 to 2026",
         "titleLines": 3, "source": src,
         "x": [str(y) for y in y5], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(y5)],
         "runYMin": 0, "yMax": 75, "yTicks": [{"v": 0, "label": "0"}, {"v": 25, "label": "25"}, {"v": 50, "label": "50"}, {"v": 75, "label": "$75 a MWh"}],
         "series": [{"name": "West Texas", "tone": "cardinal", "values": [round(W[y], 4) for y in y5], "nameI": 3, "nameV": 52},
                    {"name": "Houston", "tone": "mark", "values": [round(H[y], 4) for y in y5], "nameV": 22}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a MWh in West Texas in"},
         "endWords": ["2026: the same", "as Houston"],
         "endAt": {"px": 0.97, "py": 0.3},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q667", "west": {y: W[y] for y in y5}, "houston": {y: H[y] for y in y5}}})


# ---- Y19: California's peak with no alert (q663) --------------------------------------------------------------------------------
def california():
    f = F["q663"]
    PK = collections.defaultdict(dict); EA = collections.Counter()
    for r in rows("q663"):
        lb = r["role"]
        if lb[:1] == "p" and lb[1:].isdigit():
            PK[int(lb[1:])][r["label"]] = float(r["value"])
        elif lb.startswith("eea") and lb[3:].isdigit():
            EA[int(lb[3:])] += float(r["value"])
    ys = list(range(2022, 2027))
    for y in ys:
        check(f"caalert: {y} alerts as route 1", EA[y], f[f"eea_alerts_{y}"], tol=1e-9)
        check(f"caalert: {y} peak as route 1", max(PK[y].values()), f[f"peak_mw_{y}"], tol=1e-9)
    p22, p26 = max(PK[2022].values()), max(PK[2026].values())
    same("caalert: said: 49,959 MW on 9 September 2026; 51,104 MW on 6 September 2022; 1,145 MW short (2.2%); eleven alerts in 2022, none in 2026; 2023 one, 2024 and 2025 none",
         (p26, max(PK[2026], key=PK[2026].get), p22, max(PK[2022], key=PK[2022].get), p22 - p26, round(100 * (1 - p26 / p22), 1), [EA[y] for y in ys]),
         (49959.0, "2026-09-09", 51104.0, "2022-09-06", 1145.0, 2.2, [11.0, 1.0, 0.0, 0.0, 0.0]))
    days = [d for d in sorted(PK[2026]) if "07-01" <= d[5:] <= "09-30"]
    md = [d[5:] for d in days]
    same("caalert_run: 1 July to 30 September held in both years", ([d[5:] for d in sorted(PK[2022]) if "07-01" <= d[5:] <= "09-30"], len(md)), (md, 92))
    v22 = [PK[2022]["2022-" + m] for m in md]; v26 = [PK[2026]["2026-" + m] for m in md]
    same("caalert_run: each year's peak falls inside July to September", (max(v22), max(v26)), (p22, p26))
    MON = {"07": "Jul", "08": "Aug", "09": "Sep"}
    src = ("Source: EIA-930 hourly demand of the CAISO balancing area, and CAISO's notices, via ERW (caiso_reliability_daily). "
           "Energy emergency alerts, stages 1 to 3, counted one a day a stage.")
    put({"id": "caalert_bars", "kind": "bars",
         "title": "Energy emergency alerts from California's grid operator each year, 2022 to 2026",
         "titleLines": 3, "source": src,
         "rows": [{"label": str(y), "value": EA[y], "display": f"{EA[y]:.0f}", "tone": "cardinal" if y == 2026 else "ink", "tick": True, "name": str(y)} for y in ys],
         "yMax": 12, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10 alerts"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " alerts", "series": 0, "words": "in"},
         "notes": [{"i": 0, "dx": 80, "dy": 170, "tone": "ink", "series": 0, "anchor": "left", "text": ["Peak: 51,104 MW,", "6 September 2022"]},
                   {"i": 4, "dx": -20, "dy": -150, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["Peak: 49,959 MW,", "9 September 2026,", "1,145 MW short"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q663", "alerts": dict(EA), "peak_2022": p22, "peak_2026": p26}})
    put({"id": "caalert_run", "kind": "run",
         "title": "California's highest hour of demand each day, July to September, 2022 against 2026",
         "titleLines": 3, "source": src.replace(" Energy emergency alerts, stages 1 to 3, counted one a day a stage.", " The day's highest hour, MW."),
         "x": [f"{int(m[3:])} {MON[m[:2]]}" for m in md],
         "xTicks": [{"i": i, "label": f"{int(m[3:])} {MON[m[:2]]}"} for i, m in enumerate(md) if m in ("07-01", "08-01", "09-01", "09-30")],
         "runYMin": 20, "yMax": 55, "yTicks": [{"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40"}, {"v": 50, "label": "50 GW"}],
         "series": [{"name": "2022: 11 alerts", "tone": "mark", "values": [round(v / 1e3, 4) for v in v22], "nameV": 24},
                    {"name": "2026: none", "tone": "cardinal", "values": [round(v / 1e3, 4) for v in v26], "nameV": 53}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 1, "words": "at the day's peak in 2026,"},
         "endWords": ["2026's peak: 49,959 MW, no alert"],
         "endAt": {"px": 0.98, "py": 0.86},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q663", "days": md, "peak_2022": dict(zip(md, v22)), "peak_2026": dict(zip(md, v26))}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    batteries(); february(); west(); california()
    with open(os.path.join(HERE, "specs_check_aj.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
        # --remake rewrites only this builder's own ids (the check above refuses an id another builder made)
        assert "--remake" in sys.argv or not os.path.exists(os.path.join(S.OUT, k + ".json")), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
