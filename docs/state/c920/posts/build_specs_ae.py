"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y29's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAE.json. Nothing else is read.
Round Y29 kept three, all for the trade:
- Y10: ERCOT's responsive reserve (q577): the day-ahead price averaged $1.57 a MW for each hour from 1 January to 30 October 2026,
  94% below the same days of 2023 and 92% below 2022; it fell every year since 2023. Readers thought 2023 a spike year: the run
  shows 2022 to 2026, and 2021 (February's storm) is left out of both charts and said so in the source line.
- Y11: SPP's queue (q571): fuel-burning plants, nearly all gas, are the largest single kind (35 GW of 134 GW), just ahead of
  batteries (30 GW); batteries with hybrids are 50 GW. Every reader who stopped named the split: the bars show every kind,
  and the maps draw gas and storage (batteries with hybrids) by state. A third measure, each state's whole queue, is not drawn:
  it hides the split the readers asked about.
- Y12: California's curtailment (q561): 5.6 million MWh from 1 January to 3 December 2026, more than any whole year held and 1.5 times
  the same days of 2025. Readers faulted a multiple against 2021: the run sets 2026 against 2025 day by day, the bars give every year.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_ae.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_ae.py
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
for nm_ in ("answersAE.json",):
    J.update({a["id"]: a for a in json.load(open(os.path.join(S.ANS, nm_), encoding="utf-8"))["answers"]})
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def gw(v):
    return f"{v:.1f}" if v >= 0.05 else "<0.1"


# ---- Y10: ERCOT's responsive reserve (q577) ---------------------------------------------------------------------------------------
def reserve():
    f = F["q577"]
    V = collections.defaultdict(list)
    for r in rows("q577"):
        V[r["role"]].append(float(r["value"]))
    ys = list(range(2018, 2027))
    RR = {y: sum(V[f"RRS{y}"]) / len(V[f"RRS{y}"]) for y in ys}
    RU = {y: sum(V[f"REGUP{y}"]) / len(V[f"REGUP{y}"]) for y in ys}
    for y in ys:
        check(f"rrs: responsive reserve mean {y} as route 1", RR[y], f[f"rrs_mean_{y}"], tol=1e-9)
        check(f"rrs: regulation up mean {y} as route 1", RU[y], f[f"regup_mean_{y}"], tol=1e-9)
    same("rrs: the newest day is 30 October 2026", f["newest_day"], 20261030.0)
    same("rrs: $1.57 in 2026, $24.52 in 2023, $19.90 in 2022, $6.40 in 2024, $2.79 in 2025; 94% and 92% less; fell every year since 2023",
         (round(RR[2026], 2), round(RR[2023], 2), round(RR[2022], 2), round(RR[2024], 2), round(RR[2025], 2), round(100 * (1 - RR[2026] / RR[2023])),
          round(100 * (1 - RR[2026] / RR[2022])), RR[2023] > RR[2024] > RR[2025] > RR[2026]), (1.57, 24.52, 19.9, 6.4, 2.79, 94, 92, True))
    same("rrs: 2026 the lowest of every year held from 2018; 2021 the storm's", (min(ys, key=lambda y: RR[y]), max(ys, key=lambda y: RR[y])), (2026, 2021))
    same("rrs: regulation up fell 93% from 2023", round(100 * (1 - RU[2026] / RU[2023])), 93)
    src = ("Source: ERCOT (day-ahead ancillary service prices, NP4-181-ER and NP4-188-CD) via ERW (ercot_as_prices_daily). The day-ahead clearing price "
           "for each reserve, the mean of 1 January to 30 October, USD a MW for each hour; a price, not the amount bought. 2021 (a storm: $373) not drawn.")
    yr = list(range(2022, 2027))
    put({"id": "rrs_run", "kind": "run",
         "title": "Day-ahead price of two of Texas's grid reserves, 1 January to 30 October of each year, 2022 to 2026",
         "titleLines": 3, "source": src,
         "x": [str(y) for y in yr], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(yr)],
         "runYMin": 0, "yMax": 38, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "$30"}],   # 38 (was 35): room for the name above the 2023 peak
         "series": [{"name": "Responsive reserve", "tone": "cardinal", "values": [round(RR[y], 4) for y in yr], "nameV": 8},   # first stills: the name sat on its line; second (11:18): at 14 it still crossed the fall after 2023
                    {"name": "Regulation up", "tone": "mark", "values": [round(RU[y], 4) for y in yr], "nameV": 38}],   # stills of 12:12 (35.5 touched the peak in the square): at 31 the rising line crossed the name, at 25.5 (between the lines) the red line did in 4:5; at the top, above the 2023 peak
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a MW for each hour,\nresponsive reserve"},
         "endWords": ["2026: $1.57, 94% below 2023", "and 92% below 2022"],
         "endAt": {"px": 0.97, "py": 0.22},   # 0.1 sat on the $30 line once yMax was 38
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": {"scale": 1.08}},
         "facts": {"question": "q577", "rrs_mean": {str(y): RR[y] for y in ys}, "regup_mean": {str(y): RU[y] for y in ys}}})
    put({"id": "rrs_bars", "kind": "bars",
         "title": "Day-ahead price of Texas's responsive reserve, 1 January to 30 October, 2023 against 2026",
         "titleLines": 3, "source": src,
         "rows": [{"label": str(y), "value": round(RR[y], 4), "display": f"${RR[y]:.2f}", "tone": "cardinal" if y == 2026 else "ink", "tick": True, "name": str(y)}
                  for y in (2023, 2026)],
         # first film (12:20): 38% empty over the 2026 bar; it holds the falls checked above
         "notes": [{"i": 1, "dy": -40, "tone": "cardinal", "series": 0, "text": ["94% below 2023,", "92% below 2022"]}],
         "yMax": 26, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a MW for each hour,\nthe same days of"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, tickerIn=True), "x": {"scale": 1.08}},
         "facts": {"question": "q577", "rrs_mean": {str(y): RR[y] for y in (2023, 2026)}}})


# ---- Y11: SPP's queue (q571) ----------------------------------------------------------------------------------------------------
def sppq():
    f = F["q571"]
    K = collections.Counter(); ST = collections.Counter(); N = collections.Counter()
    for r in rows("q571"):
        ro = r["role"]
        if ro in ("battery", "hybrid", "solar", "wind", "thermal", "all"):
            K[ro] += float(r["value"])
        elif ro.startswith("st_"):
            _, k, sx = ro.split("_", 2)
            ST[(k, sx)] += float(r["value"]); N[(k, sx)] += 1
    for k in ("battery", "hybrid", "solar", "wind", "thermal", "all"):
        check(f"sppq: {k} MW as route 1", K[k], f[f"{k}_mw"], tol=1e-6)
    for (k, sx), v in ST.items():
        check(f"sppq: {sx} {k} as route 1", v, f[f"state_{k}_mw_{sx}"], tol=1e-6)
    same("sppq: 134 GW; fuel-burning 35 (26%) the largest single kind; batteries 30; solar 27; wind 23; hybrids 19; batteries with hybrids 50",
         (round(K["all"] / 1000), round(K["thermal"] / 1000), round(100 * K["thermal"] / K["all"]), max(("battery", "hybrid", "solar", "wind", "thermal"), key=lambda k: K[k]),
          round(K["battery"] / 1000), round(K["solar"] / 1000), round(K["wind"] / 1000), round(K["hybrid"] / 1000), round((K["battery"] + K["hybrid"]) / 1000)),
         (134, 35, 26, "thermal", 30, 27, 23, 19, 50))
    states = sorted({sx for _, sx in ST if sx != "none"})
    same("sppq: the states held are on the grid", [s_ for s_ in states if s_ not in GRID], [])
    same("sppq: positions naming no state, and their MW", (N[("all", "none")], round(ST[("all", "none")])), (4, 160))
    gas = {s_: ST[("thermal", s_)] / 1000 for s_ in states if ST[("thermal", s_)] > 0}
    sto = {s_: (ST[("battery", s_)] + ST[("hybrid", s_)]) / 1000 for s_ in states if ST[("battery", s_)] + ST[("hybrid", s_)] > 0}
    og = sorted(gas, key=lambda s_: (-gas[s_], s_)); os_ = sorted(sto, key=lambda s_: (-sto[s_], s_))
    S.CHECKS.append(f"note sppq: gas {[(s_, round(gas[s_], 1)) for s_ in og]}; storage {[(s_, round(sto[s_], 1)) for s_ in os_]}")
    src = ("Source: Southwest Power Pool (generation interconnection queue) via ERW (spp_interconnection_queue). Active requests on 7 December 2026, "
           "GW by SPP's own fuel words; a request is not a plant.")
    # second stills (11:18): the counter ends on the last bar, so gas comes last; "Hybrids" alone (the long name ran into "Wind"), said in the source line
    bars = [("Hybrids", K["hybrid"]), ("Wind", K["wind"]), ("Solar", K["solar"]), ("Batteries", K["battery"]), ("Gas and other fuels", K["thermal"])]
    put({"id": "sppq_bars", "kind": "bars",
         "title": "Projects waiting to connect to the Southwest Power Pool's grid, by kind, 7 December 2026",
         "titleLines": 3, "source": src + " Hybrids: mostly solar or wind with storage.",
         "rows": [{"label": n, "value": round(v / 1000, 4), "display": f"{v / 1000:.0f}", "tone": "cardinal" if n.startswith("Gas") else "ink", "tick": True, "name": n}
                  for n, v in bars],
         # first film (12:20): 26% empty over the short bars; the total, checked above
         "notes": [{"i": 0, "dy": -60, "tone": "ink", "series": 0, "text": ["134 GW", "waiting in all"]}],
         "yMax": 36, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " GW", "series": 0, "words": "waiting to connect:"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3)},
         "facts": {"question": "q571", "gw_by_kind": {n: v / 1000 for n, v in bars}, "all_gw": K["all"] / 1000}})
    src_m = src + " Grey: no request in SPP's queue."
    put({"id": "sppq_gas_map", "kind": "tiles",
         "title": "Gas and other fuel-burning plants waiting to connect to SPP's grid, by state, 7 December 2026",
         "titleLines": 3, "source": src_m,
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "GW of gas and other fuels waiting"},
         "cols": 11, "rowsN": 8, "tileMax": 10.0,
         "tiles": [{"code": s_, "name": GRID[s_][2], "col": GRID[s_][0], "row": GRID[s_][1], "value": round(gas[s_], 4), "display": gw(gas[s_])} for s_ in og],
         "missing": [{"code": s_, "col": GRID[s_][0], "row": GRID[s_][1]} for s_ in GRID if s_ not in gas],
         "summary": {"display": f"{K['thermal'] / 1000:.0f} GW", "name": "SPP"},
         "legend": {"fall": "", "rise": "GW: lightest 0, darkest 10 and over. Grey: none in the queue"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q571", "gas_gw_by_state": gas}})
    put({"id": "sppq_storage_map", "kind": "tiles",
         "title": "Batteries and hybrids waiting to connect to SPP's grid, by state, 7 December 2026",
         "titleLines": 3, "source": src_m,
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "GW of batteries and hybrids waiting"},
         "cols": 11, "rowsN": 8, "tileMax": 10.0,
         "tiles": [{"code": s_, "name": GRID[s_][2], "col": GRID[s_][0], "row": GRID[s_][1], "value": round(sto[s_], 4), "display": gw(sto[s_])} for s_ in os_],
         "missing": [{"code": s_, "col": GRID[s_][0], "row": GRID[s_][1]} for s_ in GRID if s_ not in sto],
         "summary": {"display": f"{(K['battery'] + K['hybrid']) / 1000:.0f} GW", "name": "SPP"},
         "legend": {"fall": "", "rise": "GW: lightest 0, darkest 10 and over. Grey: none in the queue"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q571", "storage_gw_by_state": sto}})


# ---- Y12: California's curtailment (q561) ---------------------------------------------------------------------------------------
def curtail():
    f = F["q561"]
    D = collections.defaultdict(lambda: collections.defaultdict(float)); SP = collections.Counter()
    for r in rows("q561"):
        ro = r["role"]
        if ro in ("solar_2026", "wind_2026"):
            D[2026][r["label"][5:]] += float(r["value"]); SP[2026] += float(r["value"])
        elif ro == "span2025":
            D[2025][r["label"][5:]] += float(r["value"])
        if ro.startswith("span"):
            SP[int(ro[4:])] += float(r["value"])
        elif ro in ("solar_2021", "wind_2021"):
            SP[2021] += float(r["value"])
    SP[2025] = sum(D[2025].values())
    for y in (2019, 2020, 2022, 2023, 2024, 2025):
        check(f"curtail26: span {y} as route 1", SP[y], f[f"total_mwh_span_{y}"], tol=1e-6)
    check("curtail26: span 2026 as route 1", SP[2026], f["total_mwh_span_2026"], tol=1e-6)
    check("curtail26: span 2021 as route 1", SP[2021], f["total_mwh_span_2021"], tol=1e-6)
    days = sorted(D[2026])
    same("curtail26: 337 days, 1 January to 3 December, in both years", (len(days), days[0], days[-1], sorted(D[2025]) == days), (337, "01-01", "12-03", True))
    ys = list(range(2019, 2027))
    best = max(f[f"total_mwh_year_{y}"] for y in range(2019, 2026))
    same("curtail26: the most curtailed whole year, 2019 to 2025, is 2025 (the bars' reference line)", max(range(2019, 2026), key=lambda y: f[f"total_mwh_year_{y}"]), 2025)
    same("curtail26: 5.6 million MWh; more than any whole year (3.8 million, 2025); 1.5 times the same days of 2025; 92% solar; the most of the spans",
         (round(SP[2026] / 1e6, 1), round(best / 1e6, 1), SP[2026] > best, round(SP[2026] / SP[2025], 1), round(f["solar_share_2026_pct"]), max(ys, key=lambda y: SP[y])),
         (5.6, 3.8, True, 1.5, 92, 2026))
    cum = {y: [] for y in (2025, 2026)}
    for y in (2025, 2026):
        t = 0.0
        for d in days:
            t += D[y][d]; cum[y].append(round(t / 1e6, 4))
    src = ("Source: California ISO (production and curtailments data; daily renewable reports) via ERW (caiso_curtailment_intervals). "
           "Solar and wind power curtailed, million MWh, 1 January to 3 December of each year.")
    mstart = [i for i, d in enumerate(days) if d[3:] == "01" and d[:2] in ("01", "04", "07", "10")] + [len(days) - 1]
    put({"id": "curtail26_run", "kind": "run",
         "title": "Solar and wind power curtailed in California since 1 January, added up day by day, 2025 and 2026",
         "titleLines": 3, "source": src,
         "x": [f"{int(d[3:])} {S.MON[int(d[:2]) - 1]}" for d in days], "xTicks": [{"i": i, "label": f"{int(days[i][3:])} {S.MON[int(days[i][:2]) - 1]}"} for i in mstart],
         "runYMin": 0, "yMax": 6, "yTicks": [{"v": 0, "label": "0"}, {"v": 2, "label": "2"}, {"v": 4, "label": "4 million MWh"}],   # first stills: a top label met the counter
         "series": [{"name": "", "tone": "cardinal", "values": cum[2026]}, {"name": "", "tone": "mark", "values": cum[2025]}],
         # first stills: the series names fell under the axis at the flat start; each year is named on its own line instead
         "notes": [{"i": 150, "text": ["2026"], "dx": -20, "dy": -10, "anchor": "end", "tone": "cardinal", "series": 0},
                   {"i": 250, "text": ["2025"], "dx": 0, "dy": 60, "anchor": "center", "tone": "ink", "series": 1}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million MWh curtailed\nin 2026 so far"},
         "endWords": ["2026: 5.6 million MWh,", "1.5 times 2025's same days"],
         "endAt": {"px": 0.6, "py": 0.05},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": {"scale": 1.08}},
         "facts": {"question": "q561", "span_mwh": {str(y): SP[y] for y in ys}}})
    put({"id": "curtail26_bars", "kind": "bars",
         "title": "Solar and wind power curtailed in California, 1 January to 3 December, 2019 to 2026",
         "titleLines": 3, "source": src,
         "rows": [{"label": str(y), "value": round(SP[y] / 1e6, 4), "display": "" if y in (2024, 2025) else f"{SP[y] / 1e6:.1f}", "tone": "cardinal" if y == 2026 else "ink", "tick": True, "name": str(y)}
                  for y in ys],
         # first film (12:20): 31% empty over the early bars; the comparison with the whole of 2025, checked above
         "notes": [{"i": 1, "dy": -60, "tone": "cardinal", "series": 0, "text": ["2026 to 3 Dec.:", "1.5 times the", "same days of 2025"]}],
         # second film (12:24): 29% empty; the line of 2025's whole year, the most of any whole year, checked above
         "ref": {"v": round(best / 1e6, 4), "label": "All of 2025, the most of any whole year: 3.8"},   # the line crossed the 2024 and 2025 labels: those two unlabelled, yMax 5.8
         "yMax": 5.8, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "million MWh curtailed,\n1 Jan to 3 Dec"},
         # 14:10 reader (film 150): at scale 1.08 the title ran to a fourth line over the figure; "of each year" cut (the bars are the years)
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, tickerIn=True), "x": {"scale": 1.2, "titleLines": 4, "notes": [{"i": 1, "dy": -45, "tone": "cardinal", "series": 0, "text": ["2026 to 3 Dec.: 1.5 times", "the same days of 2025"]}]}},   # 14:15: 27% empty at 1.08 with three title lines, 26% at 1.13 (the note touched the line); the figure inside the plot ran into the line
         "facts": {"question": "q561", "span_mwh": {str(y): SP[y] for y in ys}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    reserve()
    sppq()
    curtail()
    with open(os.path.join(HERE, "specs_check_ae.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
