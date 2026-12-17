"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y66's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBP.json. Nothing else is read.
Round Y66 kept three, in the form the readers' faults left them (round_y66.md):
- Y66 (q1302), kept for every reader: from January to September 2026 the average home's electricity bill came to $150 a
  month or more in 29 of the 46 contiguous states held, against 2 in the same months of 2019; the count ran 2, 1, 2, 12, 11,
  16, 23, 29. The country's bill was $168 a month, against $119; use per home rose 1% and the price 39%, in dollars as paid.
  The map lets every reader find their own state; three measures are proposed and two drawn.
- Y67 (q1303), kept for the trade: from January to July 2026, 19 of the 137 utilities selling electricity to 100,000 homes or
  more charged them 25 cents or more a kilowatt-hour, against 3 of 134 in 2019.
- Y68 (q1312), kept for the trade: batteries are 26.8 GW of the 92.5 GW planned to start in 2027 in EIA's list of September
  2026; 11.4 GW of them were under construction; they lead the plan in 8 states.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bp.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bp.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBP.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID
SQ = {"scale": 1.08}
NAME = {s: GRID[s][2] for s in GRID}
L48 = sorted(s for s in GRID if s not in ("AK", "HI", "DC"))


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


def tile(s, value, display):
    return {"code": s, "name": NAME[s], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


def gap(s):
    return {"code": s, "col": GRID[s][0], "row": GRID[s][1]}


# ---- Y66: the states where the average home's bill is $150 a month or more (q1302) -----------------------------------------------
SRC_B = ("The average home's electricity bill, January to September of each year: EIA's residential price (revenue over sales, every charge on the bill) "
         "times the homes' sales, over the homes served, a month; dollars as paid (not adjusted for inflation); 2026 preliminary; Colorado and New Mexico lack "
         "a month of 2026. Source: U.S. Energy Information Administration, Electric Power Monthly, via ERW (eia_retail_electricity_prices, eia_retail_sales_monthly).")


def bill150():
    f = F["q1302"]
    b = {}
    for r in rows("q1302"):
        s, y = r["label"].split()
        b.setdefault(s, {})[y] = float(r["value"])
    ys = [str(y) for y in range(2019, 2027)]
    n150 = {y: sum(1 for s in L48 if b.get(s, {}).get(y, 0) >= 150) for y in ys}
    held = {y: sum(1 for s in L48 if y in b.get(s, {})) for y in ys}
    for y in ys:
        check(f"bill150: states at $150 {y} as route 1", n150[y], f[f"count_{y}"], tol=0)
        check(f"bill150: states held {y} as route 1", held[y], f[f"held_{y}"], tol=0)
        check(f"bill150: US {y} as route 1", b["US"][y], f[f"us_{y}"], tol=1e-9)
    l26 = sorted(s for s in L48 if b.get(s, {}).get("2026", 0) >= 150)
    miss = sorted(s for s in GRID if "2026" not in b.get(s, {}))
    same("bill150: said: 29 of 46 in 2026, 2 of 48 in 2019 (AL CT); the run 2 1 2 12 11 16 23 29; US $168, $155 (2025), $119; use +1% (922 against 912 kWh), price +39% "
         "(18.19 against 13.07 cents); $125: 15 and 42; $175: 0 and 16; Hawaii $237 the most, Utah $111 the least; CO and NM missing",
         (n150["2026"], held["2026"], n150["2019"], held["2019"], sorted(s for s in L48 if b[s]["2019"] >= 150), [n150[y] for y in ys], half(b["US"]["2026"]),
          half(b["US"]["2025"]), half(b["US"]["2019"]), half(100 * (f["us_use_kwh_month_2026"] / f["us_use_kwh_month_2019"] - 1)), half(f["us_use_kwh_month_2026"]),
          half(f["us_use_kwh_month_2019"]), half(100 * (f["us_price_cents_2026"] / f["us_price_cents_2019"] - 1)), half(f["us_price_cents_2026"], 2),
          half(f["us_price_cents_2019"], 2), f["count125_2019"], f["count125_2026"], f["count175_2019"], f["count175_2026"],
          max((s for s in GRID if "2026" in b.get(s, {})), key=lambda s: b[s]["2026"]), half(max(b[s]["2026"] for s in GRID if "2026" in b.get(s, {}))),
          min((s for s in GRID if "2026" in b.get(s, {})), key=lambda s: b[s]["2026"]), half(min(b[s]["2026"] for s in GRID if "2026" in b.get(s, {}))), miss),
         (29, 46, 2, 48, ["AL", "CT"], [2, 1, 2, 12, 11, 16, 23, 29], 168.0, 155.0, 119.0, 1.0, 922.0, 912.0, 39.0, 18.19, 13.07, 15, 42, 0, 16,
          "HI", 237.0, "UT", 111.0, ["CO", "NM"]))
    same("bill150: the 29 as route 1", " ".join(l26), f["list_2026"])
    put({"id": "bill150_count_run", "kind": "run",
         "title": "States where the average home's electricity bill came to $150 a month or more, January to September of each year from 2019 to 2026",
         "titleLines": 3, "source": SRC_B,
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys)],
         "runYMin": 0, "yMax": 40, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"},
                                              {"v": 40, "label": "40 states"}],
         "series": [{"name": "States at $150 a month or more, of the 48 contiguous", "tone": "cardinal", "values": [n150[y] for y in ys], "nameI": 3}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "states at $150 a month or more,"},
         "notes": [{"i": 0, "dx": 6, "dy": 14, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["2 in 2019"]},
                   {"i": 7, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["29 in 2026"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1302", "states_150": n150, "states_held": held, "list_2026": l26, "us_usd_month": {y: b["US"][y] for y in ys}}})
    have = [s for s in GRID if "2026" in b.get(s, {})]
    o26 = sorted(have, key=lambda s: (-b[s]["2026"], s))
    S.CHECKS.append("note bill150 map: three measures proposed: (1) the average home's monthly bill, January to September 2026, by state; (2) the dollars a month added since "
                    "2019; (3) the kWh a home used a month. (1) and (2) are drawn: (3) is not among q1302's rows by state. Colorado and New Mexico lack a month of 2026 and "
                    "are grey. Hawaii ($237) sits off the colour scale's top, which stops at $200, and the legend says so.")
    put({"id": "bill150_map", "kind": "tiles",
         "title": "The average home's electricity bill a month, January to September 2026, by state: $150 or more in 29 contiguous states",
         "titleLines": 3, "source": SRC_B,
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a month,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 200.0,
         "tiles": [tile(s, round(min(b[s]["2026"], 200.0), 3), f"{b[s]['2026']:.0f}") for s in o26],
         "missing": [gap(s) for s in miss],
         "summary": {"display": f"${b['US']['2026']:.0f}", "name": "United States, a month"},
         "legend": {"fall": "", "rise": "dollars a month: lightest 0, darkest 200 and over (Hawaii 237); grey, a month missing"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1302", "usd_month_2026": {s: b[s]["2026"] for s in o26}}})
    both = [s for s in have if "2019" in b[s]]
    up = {s: b[s]["2026"] - b[s]["2019"] for s in both}
    ou = sorted(both, key=lambda s: (-up[s], s))
    same("bill150 added map: every state held paid more than in 2019; the same states as the bill map", (min(up.values()) > 0, sorted(both) == sorted(have)), (True, True))
    S.CHECKS.append(f"note bill150 added map: most added {ou[0]} ${up[ou[0]]:.2f}, least {ou[-1]} ${up[ou[-1]]:.2f}; US ${b['US']['2026'] - b['US']['2019']:.2f}")
    put({"id": "bill150_added_map", "kind": "tiles",
         "title": "How many more dollars a month the average home's electricity bill came to in January to September 2026 than in 2019, by state",
         "titleLines": 3, "source": SRC_B,
         "ticker": {"prefix": "+$", "decimals": 0, "suffix": "", "series": 0, "words": "a month,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 80.0,
         "tiles": [tile(s, round(min(up[s], 80.0), 3), f"+{up[s]:.0f}") for s in ou],
         "missing": [gap(s) for s in miss],
         "summary": {"display": f"+${b['US']['2026'] - b['US']['2019']:.0f}", "name": "United States, a month"},
         "legend": {"fall": "", "rise": "dollars a month added: lightest 0, darkest 80 and over; grey, a month missing"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1302", "usd_added": {s: up[s] for s in ou}}})


# ---- Y67: the large utilities charging homes 25 cents or more (q1303) -------------------------------------------------------------
SRC_U = ("Each utility's revenue from homes over the kilowatt-hours it sold them, January to July, summed over its states; the homes buying their electricity "
         "from the utility (where homes choose a supplier, the others are not in it); utilities selling to 100,000 homes or more; dollars as paid; 2026 preliminary. "
         "Source: U.S. Energy Information Administration, Form EIA-861M, via ERW (eia861m_utility_sales_monthly).")
SHORT = {"19547": "Hawaiian Electric", "16609": "San Diego G&E", "4226": "Con Edison", "14328": "PG&E", "1179": "Versant", "11804": "Mass. Electric",
         "19497": "United Illuminating", "3249": "Central Hudson", "3266": "Central Maine", "13214": "Narragansett", "11171": "Long Island PA",
         "963": "Atlantic City El.", "14154": "Orange & Rockland", "4176": "Conn. Light & Power", "11208": "LA Water & Power", "15477": "PSE&G",
         "13511": "NYSEG", "15472": "PS New Hampshire", "5487": "Duquesne"}


def util25():
    f = F["q1303"]
    c = {}
    for r in rows("q1303"):
        u, y = r["label"].split()
        c.setdefault(y, {})[u] = float(r["value"])
    hi26 = sorted((u for u in c["2026"] if c["2026"][u] >= 25), key=lambda u: (-c["2026"][u], u))
    hi19 = sorted(u for u in c["2019"] if c["2019"][u] >= 25)
    for y, hi in (("2026", hi26), ("2019", hi19)):
        check(f"util25: utilities {y} as route 1", len(c[y]), f[f"utilities_{y}"], tol=0)
        check(f"util25: at 25 cents {y} as route 1", len(hi), f[f"count_{y}"], tol=0)
    same("util25: said: 19 of 137 against 3 of 134 (HECO, UI, Con Ed); Hawaiian Electric 47.5 against 32.2; the 19 named", (len(hi26), len(c["2026"]), len(hi19), len(c["2019"]),
         sorted(hi19), hi26[0], half(c["2026"][hi26[0]], 1), half(c["2019"][hi26[0]], 1), sorted(hi26) == sorted(SHORT)),
         (19, 137, 3, 134, ["19497", "19547", "4226"], "19547", 47.5, 32.2, True))
    for u in hi26:
        S.CHECKS.append(f"note util25: {SHORT[u]} {c['2026'][u]:.1f} cents in 2026, {c['2019'].get(u, float('nan')):.1f} in 2019")
    brs = [{"label": SHORT[u], "value": c["2026"][u], "display": f"{c['2026'][u]:.0f}", "tone": "cardinal" if u in hi19 else "mark", "tick": False,
            "name": f"{SHORT[u]}: {c['2026'][u]:.1f} cents a kWh, January to July 2026 ({c['2019'][u]:.1f} in 2019)"} for u in hi26]
    put({"id": "util25_bars", "kind": "bars",
         "title": "The 19 large utilities that charged homes 25 cents or more for a kilowatt-hour, January to July 2026",
         "titleLines": 2, "source": SRC_U,
         "rows": brs, "yMax": 50,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 25, "label": "25"}, {"v": 50, "label": "50 cents a kWh"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "cents a kWh,"},
         "notes": [{"i": 0, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Hawaiian Electric 47.5"]},
                   {"i": 18, "dx": 0, "dy": -10, "tone": "mark", "series": 0, "anchor": "right", "text": ["Duquesne 25.8"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.2), "x": SQ},
         "facts": {"question": "q1303", "cents_2026": {SHORT[u]: c["2026"][u] for u in hi26}, "cents_2019": {SHORT[u]: c["2019"][u] for u in hi26},
                   "dark_bars": "the three at 25 cents or more in 2019"}})
    bands = [("under 15", 0, 15), ("15 to 20", 15, 20), ("20 to 25", 20, 25), ("25 or more", 25, 1e9)]
    n = {y: [sum(1 for v in c[y].values() if lo <= v < hi) for _, lo, hi in bands] for y in ("2019", "2026")}
    same("util25 bands: each year's bands add to its utilities", (sum(n["2019"]), sum(n["2026"])), (134, 137))
    S.CHECKS.append(f"note util25 bands: 2019 {n['2019']}, 2026 {n['2026']}")
    brs = []
    for y in ("2019", "2026"):
        for (lab, _, _), k in zip(bands, n[y]):
            brs.append({"label": f"{lab}" if y == "2019" else lab, "value": k, "display": f"{k}", "tone": "cardinal" if y == "2026" else "mark", "tick": True,
                        "name": f"{y}: {k} utilities at {lab} cents a kWh"})
    put({"id": "util25_bands", "kind": "bars",
         "title": "Utilities selling electricity to 100,000 homes or more, by what homes paid a kilowatt-hour, January to July 2019 and 2026",
         "titleLines": 3, "source": SRC_U,
         "rows": brs, "yMax": 80,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 40, "label": "40"}, {"v": 80, "label": "80 utilities"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "utilities,"},
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "mark", "series": 0, "anchor": "center", "text": ["2019, cents a kWh"]},
                   {"i": 5, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["2026, cents a kWh"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1303", "bands": [b[0] for b in bands], "counts": n}})


# ---- Y68: batteries in the plants planned for 2027 (q1312) --------------------------------------------------------------------------
SRC_G = ("Planned generators in EIA's list of September 2026, MW planned to start in 2027, every status from not yet seeking approval to built but not yet running, "
         "as the ERW sums them; a plan, not a promise; battery MW is power, not the hours it can run. Source: U.S. Energy Information Administration, Form EIA-860M "
         "(Preliminary Monthly Electric Generator Inventory), via ERW (generator_pipeline_by_grid).")
STATUS = [("TS", "Built, not yet running"), ("V", "Over half built"), ("U", "Up to half built"), ("T", "Approved, not started"),
          ("L", "Awaiting approval"), ("P", "Approval not yet sought")]


def bat2027():
    f = F["q1312"]
    bat, allmw = {}, {}
    for r in rows("q1312"):
        k = r["label"].split()
        if len(k) == 2 and k[1] == "batteries":
            bat[k[0]] = float(r["value"])
        elif len(k) == 2 and k[1] == "all":
            allmw[k[0]] = float(r["value"])
    check("bat2027: batteries' MW summed over places as route 1", sum(bat.values()), f["batteries_mw"], tol=1e-6)
    check("bat2027: every kind's MW summed over places as route 1", sum(allmw.values()), f["all_mw"], tol=1e-6)
    st = {k: f[f"batteries_mw_status_{k}"] for k, _ in STATUS}
    check("bat2027: the statuses add to the batteries' MW", sum(st.values()), f["batteries_mw"], tol=1e-6)
    lead = f["list_batteries"].split()
    same("bat2027: said: 26.8 of 92.5 GW; 11.4 GW under construction (8.1 up to half, 3.4 over); 0.8 built; 1.4 approved; 6.9 awaiting; 6.3 not sought; "
         "8 states led by batteries with their MW; solar 29 states and PR; wind 5; gas 4; AK hydro; HI biomass",
         (half(f["batteries_mw"] / 1000, 1), half(f["all_mw"] / 1000, 1), half((st["U"] + st["V"]) / 1000, 1), half(st["U"] / 1000, 1), half(st["V"] / 1000, 1),
          half(st["TS"] / 1000, 1), half(st["T"] / 1000, 1), half(st["L"] / 1000, 1), half(st["P"] / 1000, 1),
          {s: half(bat[s], 1) for s in lead}, f["count_solar_states"], f["pr_largest"], f["count_wind"], f["count_gas"], f["other_largest"]),
         (26.8, 92.5, 11.4, 8.1, 3.4, 0.8, 1.4, 6.9, 6.3,
          {"AZ": 2954.0, "CA": 4215.3, "CT": 295.0, "MA": 475.7, "MN": 816.5, "MT": 250.0, "NJ": 49.8, "WV": 150.0}, 29, "SUN", 5, 4, "AK:WAT HI:OBS"))
    brs = [{"label": lab, "value": st[k] / 1000, "display": f"{st[k] / 1000:.1f}", "tone": "cardinal" if k in ("TS", "V", "U") else "mark", "tick": True,
            "name": f"{lab}: {st[k] / 1000:.1f} GW of batteries planned to start in 2027"} for k, lab in STATUS]
    put({"id": "bat2027_status_bars", "kind": "bars",
         "title": "Batteries planned to start running in America in 2027, by how far along they were in September 2026",
         "titleLines": 3, "source": SRC_G,
         "rows": brs, "yMax": 10,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10 GW"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW of batteries,"},
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["11.4 GW under construction"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2), "x": SQ},
         "facts": {"question": "q1312", "batteries_gw_by_status": {lab: st[k] / 1000 for k, lab in STATUS}, "batteries_gw": f["batteries_mw"] / 1000,
                   "all_gw": f["all_mw"] / 1000}})
    have = sorted(s for s in bat if s in GRID)
    miss = sorted(s for s in GRID if s not in bat)
    same("bat2027 map: places with a plan: 48 states and Puerto Rico; none in DC, NH, RI", (len(have), "PR" in bat, miss), (48, True, ["DC", "NH", "RI"]))
    ob = sorted(have, key=lambda s: (-bat[s], s))
    S.CHECKS.append("note bat2027 map: three measures proposed: (1) battery MW planned for 2027, by state; (2) batteries' share of each state's 2027 plan; (3) the largest "
                    "kind planned. (1) and (2) are drawn: (3) is said in words, as kinds are not a scale. Puerto Rico (batteries "
                    f"{bat['PR']:.0f} MW of {allmw['PR']:.0f}) has no tile on the grid and is named in the legend; DC, New Hampshire and Rhode Island have no plan for 2027 and are grey.")
    put({"id": "bat2027_map", "kind": "tiles",
         "title": "Batteries planned to start running in 2027, by state: 26.8 GW of the 92.5 GW planned across America",
         "titleLines": 3, "source": SRC_G,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW of batteries,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 3000.0,
         "tiles": [tile(s, round(min(bat[s], 3000.0), 3), f"{bat[s]:,.0f}") for s in ob],
         "missing": [gap(s) for s in miss],
         "summary": {"display": f"{f['batteries_mw'] / 1000:.1f}", "name": "United States, GW"},
         "legend": {"fall": "", "rise": "MW: lightest 0, darkest 3,000 and over (California 4,215); grey, no plan for 2027; Puerto Rico " + f"{bat['PR']:,.0f} MW"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1312", "batteries_mw": {s: bat[s] for s in ob}, "share_of_plan_pct": {s: 100 * bat[s] / allmw[s] for s in ob if allmw[s] > 0},
                   "puerto_rico_mw": bat["PR"]}})
    sh = {s: 100 * bat[s] / allmw[s] for s in have if allmw[s] > 0}
    os_ = sorted(sh, key=lambda s: (-sh[s], s))
    S.CHECKS.append("note bat2027 share map: the eight led by batteries: " + ", ".join(f"{s} {sh[s]:.0f}%" for s in lead)
                    + f"; the highest shares: " + ", ".join(f"{s} {sh[s]:.0f}%" for s in os_[:10]))
    put({"id": "bat2027_share_map", "kind": "tiles",
         "title": "Batteries' share of the power plants planned to start running in 2027, by state",
         "titleLines": 2, "source": SRC_G,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "batteries' share,\nUnited States"},
         "cols": 11, "rowsN": 8, "tileMax": 100.0,
         "tiles": [tile(s, round(sh[s], 3), f"{sh[s]:.0f}") for s in os_],
         "missing": [gap(s) for s in miss],
         "summary": {"display": f"{100 * f['batteries_mw'] / f['all_mw']:.0f}%", "name": "United States"},
         "legend": {"fall": "", "rise": "percent of the 2027 plan: lightest 0, darkest 100; grey, no plan for 2027"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q1312", "share_pct": {s: sh[s] for s in os_}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    bill150()
    util25()
    bat2027()
    with open(os.path.join(HERE, "specs_check_bp.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
