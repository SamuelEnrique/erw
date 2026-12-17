"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y56's three kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBF.json. Nothing else is read.
Round Y56 kept three, for the trade, in the form the readers' faults left them (round_y56.md):
- Y47 (q1113): of the 59.3 GW of pumped storage in Oak Ridge's 2026 list of US hydropower in development, 0.05 MW is under
  construction; 47.4 GW holds only a preliminary permit. 22.2 GW of pumped storage was running in October 2026.
- Y48 (q1108): in October 2026 Texas's batteries had 19.8 GW of nameplate power and 33.2 GWh of energy (1.7 hours at full
  power); California's 16.5 GW and 56.5 GWh (3.4 hours).
- Y49 (q1112): 10.4 GW of New York's natural gas capacity running in October 2026 came on line in 1975 or before, 42.8% of
  its 24.2 GW; Texas 18.4%, America 14.2%.
Each has a bar chart and a tile map that proposes three measures and draws two (the third named in a note).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bf.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bf.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBF.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID
SQ = {"scale": 1.08}
NAME = {s: GRID[s][2] for s in GRID}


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


def ticks(top, step, unit):
    xs = [i * step for i in range(int(top / step) + 1) if i * step < top]
    return [{"v": x, "label": f"{x:g}{unit}" if x == xs[-1] else f"{x:g}"} for x in xs]


# ---- Y47: pumped storage in development by permit status, and by state (q1113) -------------------------------------------
def psh():
    f = F["q1113"]
    st = defaultdict(dict); perm = {}; run = None
    for r in rows("q1113"):
        if r["role"] in ("MW by state", "projects by state"):
            st[r["label"]][r["role"]] = float(r["value"])
        elif r["role"] == "MW by permit status":
            perm[r["label"]] = float(r["value"])
        elif r["role"].startswith("pumped storage running"):
            run = float(r["value"])
    same("psh: states with projects, as route 1", len(st), f["psh_states"])
    check("psh: the states' MW sum to the US", round(sum(v["MW by state"] for v in st.values()), 6), round(f["psh_mw"], 6), tol=1e-6)
    check("psh: the states' projects sum to the US", sum(v["projects by state"] for v in st.values()), f["psh_projects"])
    check("psh: the statuses' MW sum to the US", round(sum(perm.values()), 6), round(f["psh_mw"], 6), tol=1e-6)
    for k, v in perm.items():
        check(f"psh: {k} as route 1", v, f[f"permit_{k}_mw"], tol=1e-9)
    check("psh: running as route 1", run, f["running_psh_mw"], tol=1e-9)
    same("psh: said: 59.3 GW; 0.05 MW being built; 47.4 GW preliminary permit; 22.2 GW running; California 25.7 GW in 19 projects",
         (half(f["psh_mw"] / 1e3, 1), half(perm["under_construction"], 2), half(perm["issued_preliminary_permit"] / 1e3, 1), half(run / 1e3, 1), half(st["CA"]["MW by state"] / 1e3, 1), int(st["CA"]["projects by state"])),
         (59.3, 0.05, 47.4, 22.2, 25.7, 19))
    order = [("Running", "running", "mark", "Pumped storage running, October 2026 (EIA-860M)"),
             ("Building", "under_construction", "cardinal", "Under construction"),
             ("Licensed", "issued_license", "ink", "Licence issued"),
             ("Licence asked", "pending_license", "ink", "Licence pending"),
             ("Permit", "issued_preliminary_permit", "ink", "Preliminary permit issued: a site reserved for study"),
             ("Permit asked", "pending_preliminary_permit", "ink", "Preliminary permit pending"),
             ("Exempt", "issued_exemption", "ink", "Exemption issued")]

    def disp(mw):
        return f"{mw:.2f} MW" if mw < 1 else f"{mw / 1e3:.1f}"
    brs = [{"label": l, "value": round((run if k == "running" else perm[k]) / 1e3, 5), "display": disp(run if k == "running" else perm[k]), "tone": t, "tick": True, "name": n}
           for l, k, t, n in order]
    same("psh: bar displays", [b["display"] for b in brs], ["22.2", "0.05 MW", "3.3", "2.7", "47.4", "6.0", "0.24 MW"])
    src_p = ("MW as each project proposes it. Source: Oak Ridge National Laboratory, US Hydropower Development Pipeline Data 2026, pumped storage projects, "
             "via ERW (ornl_hydropower_pipeline); running: EIA, Form EIA-860M, October 2026 (eia860m_operating_generators).")
    put({"id": "psh_status_bars", "kind": "bars",
         "title": "Pumped storage proposed in America: 59.3 GW, of which 0.05 MW is being built",
         "titleLines": 2, "source": src_p,
         "rows": brs, "yMax": 50, "yTicks": ticks(50, 10, " GW"),
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW of pumped storage:"},
         "notes": [{"i": 1, "dx": 0, "dy": -16, "tone": "cardinal", "series": 0, "anchor": "middle", "text": ["0.05 MW", "being built"]},
                   {"i": 4, "dx": -6, "dy": -10, "tone": "ink", "series": 0, "anchor": "right", "text": ["47.4 GW: only a site", "reserved for study"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q1113", "mw_by_status": perm, "running_mw": run}})
    miss = sorted(s for s in GRID if s not in st)
    same("psh map: every state with a project is on the grid", sorted(s for s in st if s not in GRID), [])
    om = sorted(st, key=lambda s: (-st[s]["MW by state"], s))
    S.CHECKS.append("note psh map: three measures proposed: (1) MW in development by state; (2) projects by state; (3) MW with a licence issued or pending, by state "
                    "(8 projects in all: too few to carry a map); (1) and (2) are drawn")
    put({"id": "psh_state_map", "kind": "tiles",
         "title": f"Pumped storage proposed in each state: California {st['CA']['MW by state'] / 1e3:.1f} GW of the 59.3",
         "titleLines": 2, "source": src_p + " Grey: no project.",
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW of pumped storage proposed"},
         "cols": 11, "rowsN": 8, "tileMax": round(st["CA"]["MW by state"] / 1e3, 3),
         "tiles": [tile(s, round(st[s]["MW by state"] / 1e3, 4), f"{st[s]['MW by state'] / 1e3:.1f}") for s in om],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{f['psh_mw'] / 1e3:.1f}", "name": "United States, GW"},
         "legend": {"fall": "", "rise": f"lightest 0.2 GW, darkest {st['CA']['MW by state'] / 1e3:.1f} GW (California)"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)},
         "facts": {"question": "q1113", "mw_by_state": {s: st[s]["MW by state"] for s in om}}})
    op = sorted(st, key=lambda s: (-st[s]["projects by state"], s))
    put({"id": "psh_projects_map", "kind": "tiles",
         "title": f"Pumped storage projects proposed in each state: {f['psh_projects']} in {len(st)} states",
         "titleLines": 2, "source": src_p + " Grey: no project.",
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "pumped storage projects proposed"},
         "cols": 11, "rowsN": 8, "tileMax": st["CA"]["projects by state"],
         "tiles": [tile(s, int(st[s]["projects by state"]), f"{int(st[s]['projects by state'])}") for s in op],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{f['psh_projects']}", "name": "United States"},
         "legend": {"fall": "", "rise": "lightest 1, darkest 19 (California)"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)},
         "facts": {"question": "q1113", "projects_by_state": {s: int(st[s]["projects by state"]) for s in op}}})
    same("psh map: lightest MW 0.2 GW (Idaho), 20 states, 68 projects", (half(min(v["MW by state"] for v in st.values()) / 1e3, 1), len(st), f["psh_projects"]), (0.2, 20, 68))


# ---- Y48: batteries' hours at full power, by state, October 2026 (q1108) -------------------------------------------------
def battdur():
    f = F["q1108"]
    b = defaultdict(dict)
    for r in rows("q1108"):
        if r["role"] in ("battery MW running, October 2026", "battery MWh running, October 2026"):
            b[r["label"]][r["variable"]] = float(r["value"])
    same("battdur: states and territories, as route 1", len(b), f["m860_states"])
    check("battdur: MW sum to the US", round(sum(v["nameplate_mw"] for v in b.values()), 6), round(f["m860_us_mw"], 6), tol=1e-6)
    check("battdur: MWh sum to the US", round(sum(v["energy_capacity_mwh"] for v in b.values()), 6), round(f["m860_us_mwh"], 6), tol=1e-6)
    hrs = {s: v["energy_capacity_mwh"] / v["nameplate_mw"] for s, v in b.items()}
    for s in ("TX", "CA", "AZ"):
        check(f"battdur: {s} hours as route 1", hrs[s], f[f"m860_{s}_hours"], tol=1e-9)
    us = f["m860_us_mwh"] / f["m860_us_mw"]
    same("battdur: said: Texas 19.8 GW, 33.2 GWh, 1.7 hours; California 16.5 GW, 56.5 GWh, 3.4 hours; 20% more power, 41% less energy; US 2.8 hours",
         (half(b["TX"]["nameplate_mw"] / 1e3, 1), half(b["TX"]["energy_capacity_mwh"] / 1e3, 1), half(hrs["TX"], 1), half(b["CA"]["nameplate_mw"] / 1e3, 1),
          half(b["CA"]["energy_capacity_mwh"] / 1e3, 1), half(hrs["CA"], 1), half(100 * (b["TX"]["nameplate_mw"] / b["CA"]["nameplate_mw"] - 1)),
          half(100 * (1 - b["TX"]["energy_capacity_mwh"] / b["CA"]["energy_capacity_mwh"])), half(us, 1)),
         (19.8, 33.2, 1.7, 16.5, 56.5, 3.4, 20.0, 41.0, 2.8))
    big = sorted(b, key=lambda s: (-b[s]["nameplate_mw"], s))[:6]
    same("battdur: the six states with the most battery power", big, ["TX", "CA", "AZ", "NV", "NM", "FL"])
    src_b = ("Hours at full power: the batteries' nameplate energy over their nameplate power, as owners report them. Source: EIA, Form EIA-860M, "
             "operating generators, October 2026, batteries, via ERW (eia860m_operating_generators).")
    brs = [{"label": s, "value": round(hrs[s], 4), "display": f"{hrs[s]:.1f}", "tone": "cardinal" if s == "TX" else "ink", "tick": True,
            "name": f"{NAME[s]}: {b[s]['nameplate_mw'] / 1e3:.1f} GW, {b[s]['energy_capacity_mwh'] / 1e3:.1f} GWh"} for s in big]
    brs.append({"label": "US", "value": round(us, 4), "display": f"{us:.1f}", "tone": "mark", "tick": True,
                "name": f"United States: {f['m860_us_mw'] / 1e3:.1f} GW, {f['m860_us_mwh'] / 1e3:.1f} GWh"})
    put({"id": "battdur_bars", "kind": "bars",
         "title": "How long the batteries of the six states with the most battery power can run at full power, October 2026",
         "titleLines": 2, "source": src_b,
         "rows": brs, "yMax": 4.5, "yTicks": ticks(4.5, 1, " hours"),
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "hours at full power:"},
         "notes": [{"i": 0, "dx": 6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["Texas: the most power,", "19.8 GW, but 1.7 hours"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q1108", "hours": {s: hrs[s] for s in big}, "us_hours": us}})
    off = sorted(s for s in b if s not in GRID)
    same("battdur map: off the grid of states", off, ["PR"])
    miss = sorted(s for s in GRID if s not in b)
    S.CHECKS.append(f"note battdur map: three measures proposed: (1) hours at full power by state; (2) energy (GWh) by state; (3) power (GW) by state, "
                    f"which the bars name for the six largest; (1) and (2) are drawn. Puerto Rico ({b['PR']['nameplate_mw']:.1f} MW) is off the grid of states; "
                    f"grey, no battery listed: {miss}")
    oh = sorted((s for s in b if s in GRID), key=lambda s: (-hrs[s], s))
    hmax = max(hrs[s] for s in oh)
    put({"id": "battdur_map", "kind": "tiles",
         "title": "How long each state's batteries can run at full power, October 2026",
         "titleLines": 2, "source": src_b + " Grey: no battery listed.",
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "hours at full power"},
         "cols": 11, "rowsN": 8, "tileMax": round(hmax, 3),
         "tiles": [tile(s, round(hrs[s], 4), f"{hrs[s]:.1f}") for s in oh],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{us:.1f}", "name": "United States, hours"},
         "legend": {"fall": "", "rise": f"lightest {min(hrs[s] for s in oh):.1f} hours, darkest {hmax:.1f}"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)},
         "facts": {"question": "q1108", "hours": {s: hrs[s] for s in oh}}})
    oe = sorted((s for s in b if s in GRID), key=lambda s: (-b[s]["energy_capacity_mwh"], s))
    put({"id": "battgwh_map", "kind": "tiles",
         "title": f"Energy held in each state's batteries, October 2026: California {b['CA']['energy_capacity_mwh'] / 1e3:.1f} GWh, Texas {b['TX']['energy_capacity_mwh'] / 1e3:.1f}",
         "titleLines": 2, "source": src_b + " Grey: no battery listed.",
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GWh held in batteries"},
         "cols": 11, "rowsN": 8, "tileMax": round(b["CA"]["energy_capacity_mwh"] / 1e3, 3),
         "tiles": [tile(s, round(b[s]["energy_capacity_mwh"] / 1e3, 4), f"{b[s]['energy_capacity_mwh'] / 1e3:.1f}") for s in oe],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{f['m860_us_mwh'] / 1e3:.1f}", "name": "United States, GWh"},
         "legend": {"fall": "", "rise": f"lightest under 0.1 GWh, darkest {b['CA']['energy_capacity_mwh'] / 1e3:.1f} (California)"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)},
         "facts": {"question": "q1108", "mwh": {s: b[s]["energy_capacity_mwh"] for s in oe}}})
    same("battgwh map: California the most energy", oe[0], "CA")
    same("battgwh map: the lightest tile under 0.1 GWh", min(b[s]["energy_capacity_mwh"] for s in oe) < 100, True)


# ---- Y49: gas capacity on line 1975 or before, by state, October 2026 (q1112) --------------------------------------------
def nygas():
    f = F["q1112"]
    g = defaultdict(dict)
    for r in rows("q1112"):
        if r["table"] == "eia860m_operating_generators":
            g[r["label"]][r["variable"]] = float(r["value"])
    OLD, ALL = "nameplate_mw, on line 1975 or before", "nameplate_mw, all"
    same("nygas: states and territories, as route 1", len(g), f["m860_states"])
    check("nygas: old MW sum to the US", round(sum(v[OLD] for v in g.values()), 6), round(f["m860_us_old_mw"], 6), tol=1e-6)
    check("nygas: all MW sum to the US", round(sum(v[ALL] for v in g.values()), 6), round(f["m860_us_all_mw"], 6), tol=1e-6)
    sh = {s: 100 * v[OLD] / v[ALL] for s, v in g.items()}
    for s in ("NY", "TX"):
        check(f"nygas: {s} share as route 1", sh[s], f[f"m860_{s}_old_pct"], tol=1e-9)
    same("nygas: said: New York 10.4 of 24.2 GW, 42.8%; Texas 18.4%; America 14.2%",
         (half(g["NY"][OLD] / 1e3, 1), half(g["NY"][ALL] / 1e3, 1), half(sh["NY"], 1), half(sh["TX"], 1), half(f["m860_us_old_pct"], 1)), (10.4, 24.2, 42.8, 18.4, 14.2))
    big = [s for s in g if g[s][ALL] >= 5000]
    ob = sorted(big, key=lambda s: (-sh[s], s))
    same("nygas: New York first of the states with 5 GW of gas or more; the six", ob[:6], ["NY", "OK", "LA", "NC", "PA", "TX"])
    allfirst = sorted(g, key=lambda s: (-sh[s], s))[:3]
    S.CHECKS.append(f"note nygas: of all states and territories the highest shares are {[(s, round(sh[s], 1), round(g[s][ALL])) for s in allfirst]}: "
                    f"small fleets; the bars hold the states with 5 GW of gas or more, and say so")
    src_g = ("Nameplate capacity of generators in EIA's natural gas group running in October 2026, by their first year in operation. Source: EIA, Form EIA-860M, "
             "operating generators, October 2026, via ERW (eia860m_operating_generators).")
    brs = [{"label": s, "value": round(sh[s], 3), "display": f"{sh[s]:.0f}%", "tone": "cardinal" if s == "NY" else "ink", "tick": True,
            "name": f"{NAME[s]}: {g[s][OLD] / 1e3:.1f} of {g[s][ALL] / 1e3:.1f} GW"} for s in ob[:6]]
    brs.append({"label": "US", "value": round(f["m860_us_old_pct"], 3), "display": f"{f['m860_us_old_pct']:.0f}%", "tone": "mark", "tick": True,
                "name": f"United States: {f['m860_us_old_mw'] / 1e3:.1f} of {f['m860_us_all_mw'] / 1e3:.1f} GW"})
    put({"id": "nygas_share_bars", "kind": "bars",
         "title": "Share of each state's gas power capacity that came on line in 1975 or before, October 2026",
         "titleLines": 2, "source": src_g + " States with 5 GW of gas or more.",
         "rows": brs, "yMax": 50, "yTicks": ticks(50, 10, "%"),
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "on line 1975 or before:"},
         "notes": [{"i": 0, "dx": 6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "left", "text": ["New York: 10.4 of", "its 24.2 GW"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q1112", "share_pct": {s: sh[s] for s in ob[:6]}, "us_pct": f["m860_us_old_pct"]}})
    off = sorted(s for s in g if s not in GRID)
    same("nygas map: off the grid of states", off, ["PR"])
    miss = sorted(s for s in GRID if s not in g)
    S.CHECKS.append(f"note nygas map: three measures proposed: (1) the share on line 1975 or before; (2) the MW on line 1975 or before; (3) all gas MW; (1) and (2) are drawn. "
                    f"Puerto Rico ({sh['PR']:.1f}% of {g['PR'][ALL]:.0f} MW) is off the grid of states; grey, no gas generator listed: {miss}")
    os_ = sorted((s for s in g if s in GRID), key=lambda s: (-sh[s], s))
    put({"id": "nygas_map", "kind": "tiles",
         "title": "Share of each state's gas power capacity that came on line in 1975 or before, October 2026",
         "titleLines": 2, "source": src_g + " Grey: no gas generator listed.",
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of gas capacity on line\n1975 or before"},
         "cols": 11, "rowsN": 8, "tileMax": 50.0,
         "tiles": [tile(s, round(sh[s], 3), f"{sh[s]:.0f}%") for s in os_],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{f['m860_us_old_pct']:.0f}%", "name": "United States"},
         "legend": {"fall": "", "rise": "lightest 0%, darkest 50% and over"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)},
         "facts": {"question": "q1112", "share_pct": {s: sh[s] for s in os_}}})
    oo = sorted((s for s in g if s in GRID), key=lambda s: (-g[s][OLD], s))
    same("nygas mw map: Texas then New York", oo[:2], ["TX", "NY"])
    put({"id": "nygas_mw_map", "kind": "tiles",
         "title": f"Gas power capacity on line since 1975 or before, October 2026: Texas {g['TX'][OLD] / 1e3:.1f} GW, New York {g['NY'][OLD] / 1e3:.1f}",
         "titleLines": 2, "source": src_g + " Grey: no gas generator listed.",
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "GW of gas on line 1975 or before"},
         "cols": 11, "rowsN": 8, "tileMax": round(g["TX"][OLD] / 1e3, 3),
         "tiles": [tile(s, round(g[s][OLD] / 1e3, 4), f"{g[s][OLD] / 1e3:.1f}") for s in oo],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{f['m860_us_old_mw'] / 1e3:.1f}", "name": "United States, GW"},
         "legend": {"fall": "", "rise": f"lightest none, darkest {g['TX'][OLD] / 1e3:.1f} GW (Texas)"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=3)},
         "facts": {"question": "q1112", "old_mw": {s: g[s][OLD] for s in oo}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    psh()
    battdur()
    nygas()
    with open(os.path.join(HERE, "specs_check_bf.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
