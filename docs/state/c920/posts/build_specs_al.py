"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y36's three kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAL.json (and answersAK.json for
January 2026's battery month, q688). Nothing else is read.
Round Y36 kept three, all for the trade (round_y36.md):
- Y22 (q710): in February 2026 Texas's batteries offered 41% of their real-time energy at $100 a MWh or less, 9% of their day-ahead.
- Y23 (q708): on Christmas Eve 2022, in Elliott, a modelled 2-hour Texas battery would have earned $20,617 a MW, nearly all from reserves.
- Y24 (q714): of what is under construction or built and waiting to start, batteries 23.3 GW against gas 13.1 GW.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_al.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_al.py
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
for nm_ in ("answersAK.json", "answersAL.json"):
    J.update({a["id"]: a for a in json.load(open(os.path.join(S.ANS, nm_), encoding="utf-8"))["answers"]})
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def gw(v):
    return f"{v:.1f}" if v >= 0.05 else "<0.1"


# ---- Y22: batteries' offers, real time against day ahead, February 2026 (q710) ---------------------------------------------------
def offers():
    f = F["q710"]
    STEPS = (0, 25, 50, 100, 250, 1000)
    RT = {}; DA = collections.Counter(); DAY = collections.defaultdict(set)
    for r in rows("q710"):
        ro = r["role"]
        if ro.startswith("rt_offered_sell_le_"):
            RT[int(ro.split("_")[4])] = float(r["value"])
        elif ro.startswith("da_energy_offer_mwh"):
            k = ro[len("da_energy_offer_mwh"):]
            DA["all" if not k else int(k.split("_")[2])] += float(r["value"]); DAY[k].add(r["ts_utc"][:10])
    same("offers: real-time steps held, and February's 28 days for every day-ahead variable", (sorted(RT), {len(v) for v in DAY.values()}), (list(STEPS), {28}))
    DS = {p: 100 * DA[p] / DA["all"] for p in STEPS}
    for p in STEPS:
        check(f"offers: real time at or below ${p} as route 1", RT[p], f[f"rt_share_le_{p}_feb"], tol=0.05)
        check(f"offers: day ahead at or below ${p} as route 1", DS[p], f[f"dam_share_le_{p}_feb"], tol=0.05)
    same("offers: said: 41% real time and 9% day ahead at $100 or less; above $1,000 48% real time, 87% day ahead; the real-time share above "
         "the day-ahead at every step from $25 (at $0 both about 0.5%)",
         (round(RT[100]), round(DS[100]), round(100 - RT[1000]), round(100 - DS[1000]), all(RT[p] > DS[p] for p in STEPS if p >= 25)),
         (41, 9, 48, 87, True))
    S.CHECKS.append("note offers: real time " + str({p: round(RT[p], 1) for p in STEPS}) + "; day ahead " + str({p: round(DS[p], 1) for p in STEPS}))
    src = ("Source: ERCOT's 60-day disclosures of storage offers via ERW (ercot_storage_rt_offers_monthly, ercot_storage_dam_offers_daily). "
           "Share of the energy offered, February 2026. Offers, not sales.")
    lab = {0: "$0", 25: "$25", 50: "$50", 100: "$100", 250: "$250", 1000: "$1,000"}
    put({"id": "offers_run", "kind": "run",
         "title": "Share of Texas batteries' energy offered at or below each price, Feb 2026",   # three lines in Reels (15:49 UTC: a fourth held only 2026)
         "titleLines": 3, "source": src + " Price steps in $ a MWh, not to scale.",
         "x": [f"at or below {lab[p]}" for p in STEPS], "xTicks": [{"i": i, "label": lab[p]} for i, p in enumerate(STEPS)],
         "runYMin": 0, "yMax": 60, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40"}, {"v": 50, "label": "50"}, {"v": 60, "label": "60%"}],
         "series": [{"name": "Real time", "tone": "cardinal", "values": [round(RT[p], 4) for p in STEPS], "nameI": 4},   # at 3 the end words ran into it (16:20 UTC)
                    {"name": "Day ahead", "tone": "mark", "values": [round(DS[p], 4) for p in STEPS], "nameI": 3}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of real-time offers at or\nbelow this price, $ a MWh"},
         "holdI": 3,
         "endWords": ["At $100 or less: 41% in", "real time, 9% day ahead.", "Above $1,000: 48% in", "real time, 87% day ahead"],
         "endAt": {"px": 0.45, "py": 0.04},   # anchored at its right edge: 0.02 cut it at the left (first stills, 15:35 UTC)
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},   # Reels empty 31% before (15:40 UTC)
         "facts": {"question": "q710", "rt_share_pct": RT, "da_share_pct": DS}})
    bars = []
    for p in STEPS:
        bars.append({"label": lab[p], "value": round(RT[p], 4), "display": f"{RT[p]:.0f}%" if p > 0 else "", "tone": "cardinal", "tick": True,
                     "name": f"real time, up to {lab[p]}"})   # "or less" met the $100 bar's label (16:34 UTC)
        bars.append({"label": "", "value": round(DS[p], 4), "display": f"{DS[p]:.0f}%" if p > 0 else "", "tone": "ink", "tick": False,
                     "name": f"day ahead, up to {lab[p]}"})
    put({"id": "offers_bars", "kind": "bars",
         "title": "Share of Texas batteries' energy offered at or below each price, Feb 2026",   # three lines in Reels (15:49 UTC: a fourth held only 2026)
         "titleLines": 3, "source": src + " Each pair: real time, then day ahead; price steps in $ a MWh.",
         "rows": bars,
         "yMax": 60, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40"}, {"v": 50, "label": "50"}, {"v": 60, "label": "60%"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of the energy offered at\nor below the price:"},
         "holdRow": 6,
         # "Real time" left of the $100 bar sat on the figure's words in the square film from 4 s (film 174)
         "notes": [{"i": 4, "dx": -40, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["Real time"]},
                   {"i": 1, "dx": 0, "dy": -105, "tone": "ink", "series": 0, "anchor": "left", "text": ["Day ahead"]}],   # -100 sat on the $25 bar's 8% (16:31 UTC)
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3, tickerIn=True,
                               notes=[{"i": 6, "dx": -40, "dy": 40, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["Real time"]},
                                      {"i": 1, "dx": 0, "dy": -300, "tone": "ink", "series": 0, "anchor": "left", "text": ["Day ahead"]},
                                      {"i": 0, "dx": 30, "dy": -500, "tone": "ink", "series": 0, "anchor": "left", "text": ["Offered above", "$1,000 a MWh:", "48% real time,", "87% day ahead"]}]),
                               # 26% empty with the default notes (16:14 UTC); at yMax 55 the figure's line ran into the $100 bar (16:15)
                    "x": dict(SQ, tickerIn=True, yMax=70, yTicks=[{"v": v, "label": f"{v}%" if v == 70 else str(v)} for v in range(0, 71, 10)])},   # yMax 70: at 60 the figure's words met the $100 bar (film 174); empty 28% and 39% before (15:39 UTC); Reels 29% with the figure inside (15:56), 36% without (15:59)
         "facts": {"question": "q710", "rt_share_pct": RT, "da_share_pct": DS}})


# ---- Y23: a modelled battery through Winter Storm Elliott (q708), against January 2026 (q688) --------------------------------------
def elliott():
    f = F["q708"]
    D = {}
    for r in rows("q708"):
        if r["role"] == "el":
            D[r["label"]] = float(r["value"])
    ds = sorted(D)
    same("elliott: the storm's days held, 19 to 29 December 2022", (ds[0], ds[-1], len(ds)), ("2022-12-19", "2022-12-29", f["elliott_days"]))
    tot = sum(D.values())
    check("elliott: the storm's sum as route 1", tot, f["elliott_sum_usd_per_mw"], tol=1e-6)
    top = max(ds, key=D.get)
    jan = [float(r["value"]) for r in rows("q688") if r["role"] == "dayahead_t" and r["label"] == "2026-01"]
    same("elliott: January 2026 held once in q688", len(jan), 1)
    jan = jan[0]
    same("elliott: said: 24 December the top day, $20,617, 71% of $29,122; $21,371 from reserves, -$754 on energy; 23 December $5,193; "
         "the other nine days $189 to $901; January 2026 $11,330, less than the top day",
         (top, round(D[top]), round(100 * D[top] / tot), round(tot), round(f["elliott_top_ancillary_usd_per_mw"]), round(f["elliott_top_energy_usd_per_mw"]),
          round(D["2022-12-23"]), round(min(v for d, v in D.items() if d not in ("2022-12-23", "2022-12-24"))),
          round(max(v for d, v in D.items() if d not in ("2022-12-23", "2022-12-24"))), round(jan), D[top] > jan),
         ("2022-12-24", 20617, 71, 29122, 21371, -754, 5193, 189, 901, 11330, True))
    cum, run_ = [], 0.0
    for d in ds:
        run_ += D[d]; cum.append(round(run_, 4))
    first_over = next(i for i, v in enumerate(cum) if v > jan)
    same("elliott_run: the running sum first passes January 2026 on 24 December", ds[first_over], "2022-12-24")
    same("elliott_bars: Christmas Eve's reserves less its energy loss make the day", round(f["elliott_top_ancillary_usd_per_mw"] + f["elliott_top_energy_usd_per_mw"]), round(D["2022-12-24"]))
    same("elliott_bars: the energy part of Christmas Eve is a loss", f["elliott_top_energy_usd_per_mw"] < 0, True)
    src = ("Source: the ERW's battery revenue model (battery_stack_stress_daily, battery_stack_monthly), from ERCOT's day-ahead prices. "
           "A 2-hour battery at ERCOT's hub average on the day-ahead schedule, $ a MW of power; not what any battery earned.")
    # elliott_bars: Christmas Eve 2022 beside each whole month of 2026 (q688), the same model. The first cut, the storm's eleven days,
    # failed the film check's empty rule (31% square, 43% Reels at 15:47 UTC): one spike and nine days under $1,000.
    MO = {r["label"]: float(r["value"]) for r in rows("q688") if r["role"] == "dayahead_t" and r["label"].startswith("2026-")}
    ms = sorted(MO)
    same("elliott_bars: months of 2026 held, January to October", (ms[0], ms[-1], len(ms)), ("2026-01", "2026-10", 10))
    same("elliott_bars: said: one day, Christmas Eve 2022, above every whole month of 2026 (the most, January, $11,330; the least, February, $2,199)",
         (D[top] > max(MO.values()), max(MO, key=MO.get), round(max(MO.values())), min(MO, key=MO.get), round(min(MO.values()))),
         (True, "2026-01", 11330, "2026-02", 2199))
    MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"]
    FULL = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October"]
    put({"id": "elliott_bars", "kind": "bars",
         "title": "What a 2-hour Texas battery would have earned on Christmas Eve 2022, against each month of 2026",
         "titleLines": 3, "source": src,
         "rows": [{"label": MN[i], "value": round(MO[m], 4), "display": f"{MO[m]:,.0f}" if m != "2026-01" else "", "tone": "ink", "tick": True,
                   "name": f"all of {FULL[i]} 2026"} for i, m in enumerate(ms)]
                 + [{"label": "24 Dec", "value": round(D[top], 4), "display": "", "tone": "cardinal", "tick": True, "name": "24 December 2022, one day"}],
         "yMax": 22000, "yTicks": [{"v": 0, "label": "0"}, {"v": 10000, "label": "10,000"}, {"v": 20000, "label": "$20,000"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a MW of power:"},
         "ref": {"v": round(MO["2026-01"], 4), "label": f"January 2026, the most of any month: ${MO['2026-01']:,.0f}"},   # empty 26% and 27% before (15:55 UTC)
         "notes": [{"i": 10, "dx": -40, "dy": 120, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["One day: more than", "any whole month of 2026"]}],
         "frames": 300,
         # endWords sat on the figure in both films (15:51 UTC); the note stands lower, left of the tall bar
         # Reels: the figure stands over the axis words, so its tick labels are blank; the line and the bars carry the values (16:05 UTC)
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, tickerIn=True,
                               yTicks=[{"v": 0, "label": ""}, {"v": 10000, "label": ""}, {"v": 20000, "label": ""}],
                               notes=[{"i": 10, "dx": -64, "dy": 380, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["One day: more than", "any whole month of 2026"]}]),
                    "x": dict(SQ, titleLines=4,
                              notes=[{"i": 10, "dx": -40, "dy": 60, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["One day: more than", "any whole month of 2026"]}])},
         "facts": {"question": "q708 and q688", "christmas_eve_2022_usd_per_mw": D[top], "months_2026_usd_per_mw": MO}})
    put({"id": "elliott_run", "kind": "run",
         "title": "What a 2-hour Texas battery would have earned in Winter Storm Elliott, added up, 2022",
         "titleLines": 3, "source": src + " January 2026 from battery_stack_monthly.",
         "x": [f"{int(d[8:])} December 2022" for d in ds], "xTicks": [{"i": i, "label": f"{int(d[8:])} Dec"} for i, d in enumerate(ds) if i in (0, 5, 10)],
         "runYMin": 0, "yMax": 30000, "yTicks": [{"v": 0, "label": "0"}, {"v": 5000, "label": "5,000"}, {"v": 10000, "label": "10,000"}, {"v": 15000, "label": "15,000"}, {"v": 20000, "label": "20,000"}, {"v": 25000, "label": "25,000"}, {"v": 30000, "label": "$30,000"}],
         "series": [{"name": "Added up", "tone": "cardinal", "values": cum}],
         "ref": {"v": round(jan, 4), "label": f"All of January 2026: ${jan:,.0f}"},
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a MW of power,\nthe storm so far:"},
         "endWords": [f"11 days: ${tot:,.0f},", f"{100 * D[top] / tot:.0f}% of it on Christmas Eve"],
         "endAt": {"px": 0.44, "py": 0.14},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4), "x": dict(SQ, titleLines=4)},
         "facts": {"question": "q708", "running_usd_per_mw": dict(zip(ds, cum)), "january_2026_usd_per_mw": jan}})


# ---- Y24: batteries and gas waiting to be built (q714) ---------------------------------------------------------------------------
def pipeline():
    f = F["q714"]
    ST = collections.Counter(); BY = collections.Counter(); BA = collections.Counter(); TS_ = set()
    for r in rows("q714"):
        _, ba, st, src_, status, _yr = r["entity"].split(":")
        k = "battery" if src_ == "MWH" else "gas"
        same_ok = (src_ == "MWH" and r["role"] == "bat") or (src_ == "NG" and r["role"] == "gas")
        if not same_ok:
            same(f"pipe: role matches source in {r['entity']}", (src_, r["role"]), "match")
        v = float(r["value"]) / 1000
        ST[(k, status)] += v; BA[(k, ba)] += v; TS_.add(r["ts_utc"])
        if status in ("U", "V", "TS"):
            BY[(k, st)] += v
    same("pipe: one snapshot, September 2026", sorted(TS_), ["2026-09-01T00:00:00Z"])
    for (k, s_), v in ST.items():
        check(f"pipe: {k} {s_} as route 1", 1000 * v, f[f"us_{k}_mw_{s_}"], tol=1e-6)
    built = {k: sum(ST[(k, s_)] for s_ in ("U", "V", "TS")) for k in ("battery", "gas")}
    alls = {k: sum(v for (k2, _), v in ST.items() if k2 == k) for k in ("battery", "gas")}
    check("pipe: batteries in all statuses as route 1", 1000 * alls["battery"], f["us_battery_mw"], tol=1e-6)
    check("pipe: gas in all statuses as route 1", 1000 * alls["gas"], f["us_gas_mw"], tol=1e-6)
    same("pipe: said: Texas's grid 24.2 GW of batteries against 17.4 of gas, the most batteries of any grid; under construction or built "
         "and waiting, batteries 23.3 against gas 13.1; planned with no approval sought, gas 39.7 against 20.2; in all, 64.7 against 71.1",
         (round(BA[("battery", "ERCO")], 1), round(BA[("gas", "ERCO")], 1), max((b for k, b in BA if k == "battery"), key=lambda b: BA[("battery", b)]),
          round(built["battery"], 1), round(built["gas"], 1), round(ST[("gas", "P")], 1), round(ST[("battery", "P")], 1),
          round(alls["battery"], 1), round(alls["gas"], 1)),
         (24.2, 17.4, "ERCO", 23.3, 13.1, 39.7, 20.2, 64.7, 71.1))
    STAGES = [("Being built\nor built, waiting", ("U", "V", "TS")), ("Approved\nnot started", ("T",)), ("In review\nawaiting approval", ("L",)), ("Not applied\nno approval sought", ("P",))]
    S.CHECKS.append("note pipe: by stage " + str({n.replace(chr(10), " "): (round(sum(ST[("battery", s_)] for s_ in ss), 1), round(sum(ST[("gas", s_)] for s_ in ss), 1)) for n, ss in STAGES}))
    src = ("Source: EIA's monthly list of planned generators (EIA-860M), September 2026, via ERW (generator_pipeline_by_grid). "
           "Nameplate GW of batteries and of gas-fired plants not yet running. Planned is not built.")
    bars = []
    for n, ss in STAGES:
        for k in ("battery", "gas"):
            v = sum(ST[(k, s_)] for s_ in ss)
            bars.append({"label": n.split(chr(10))[0] if k == "battery" else "", "value": round(v, 4), "display": f"{v:.1f}",
                         "tone": "cardinal" if k == "battery" else "ink", "tick": k == "battery",
                         "name": ("batteries, " if k == "battery" else "gas, ") + n.split(chr(10))[0].lower()})   # the stage's short name: the long ones wrapped the square film's figure into the title (first-five reader, film 178)
    put({"id": "pipe_bars", "kind": "bars",
         "title": "Batteries and gas plants planned in the US, by how far along they are, September 2026",
         "titleLines": 3, "source": ("Source: EIA's monthly list of planned generators (EIA-860M), September 2026, via ERW (generator_pipeline_by_grid). "
                                     "Nameplate GW not yet running. Each pair: batteries, then gas. Being built: under construction or finished, not yet running; in review: approvals pending; not applied: none sought."),
         "rows": bars,
         "yMax": 42, "yTicks": [{"v": 0, "label": "0"}, {"v": 20, "label": "20"}, {"v": 40, "label": "40 GW"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "planned:"},
         "holdRow": 0,
         "notes": [{"i": 0, "dx": 0, "dy": -80, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Batteries"]},
                   {"i": 1, "dx": 20, "dy": -40, "tone": "ink", "series": 0, "anchor": "left", "text": ["Gas"]},
                   {"i": 2, "dx": 0, "dy": -330, "tone": "ink", "series": 0, "anchor": "left", "text": [f"In all: batteries {alls['battery']:.1f} GW,", f"gas {alls['gas']:.1f} GW"]}],
         "frames": 300,
         # empty 27% square, 38% Reels; the figure wrapped in the square (16:07 UTC)
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, tickerIn=True,
                               yTicks=[{"v": 0, "label": ""}, {"v": 20, "label": ""}, {"v": 40, "label": ""}],   # under the figure and on a bar (16:12 UTC); every bar is labelled
                               notes=[{"i": 0, "dx": 0, "dy": -80, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Batteries"]},
                                      {"i": 1, "dx": 20, "dy": -40, "tone": "ink", "series": 0, "anchor": "left", "text": ["Gas"]},
                                      {"i": 2, "dx": 0, "dy": -540, "tone": "ink", "series": 0, "anchor": "left", "text": [f"In all: batteries {alls['battery']:.1f} GW,", f"gas {alls['gas']:.1f} GW"]}]),
                    "x": SQ},
         "facts": {"question": "q714", "gw_by_stage": {n.replace(chr(10), " "): {k: sum(ST[(k, s_)] for s_ in ss) for k in ("battery", "gas")} for n, ss in STAGES}}})
    for k, word, words in (("battery", "Batteries", "GW of batteries being\nbuilt or ready to start"), ("gas", "Gas-fired plants", "GW of gas being built\nor ready to start")):   # "built or built, waiting" read as a typo (film 179)
        vals = {st: v for (k2, st), v in BY.items() if k2 == k and v > 0}
        off = sorted(s_ for s_ in vals if s_ not in GRID)
        same(f"pipe_{k}_map: states off the tile grid (said in the source line)", off, ["PR"] if k == "battery" else [])
        od = sorted((s_ for s_ in vals if s_ in GRID), key=lambda s_: (-vals[s_], s_))
        S.CHECKS.append(f"note pipe_{k}_map: " + str([(s_, round(vals[s_], 2)) for s_ in od]))
        put({"id": f"pipe_{k}_map", "kind": "tiles",
             "title": f"{word} under construction or built and waiting to start, by state, September 2026",
             "titleLines": 3, "source": src + (" Puerto Rico, off the map: less than 0.1 GW." if off else "") + " Grey: none.",
             "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": words},
             "cols": 11, "rowsN": 8, "tileMax": 5.0,
             "tiles": [{"code": s_, "name": GRID[s_][2], "col": GRID[s_][0], "row": GRID[s_][1], "value": round(vals[s_], 4), "display": gw(vals[s_])} for s_ in od],
             "missing": [{"code": s_, "col": GRID[s_][0], "row": GRID[s_][1]} for s_ in GRID if s_ not in vals],
             "summary": {"display": f"{built[k]:.1f} GW", "name": "the US"},
             "legend": {"fall": "", "rise": "GW: lightest 0, darkest 5 and over. Grey: none"},
             "frames": 300,
             "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
             "facts": {"question": "q714", "gw_by_state": vals}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    offers(); elliott(); pipeline()
    with open(os.path.join(HERE, "specs_check_al.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
