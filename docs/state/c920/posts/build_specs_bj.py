"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y60's three kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBJ.json. Nothing else is read.
Round Y60 kept three, all for the trade, in the form the readers' faults left them (round_y60.md):
- Y57 (q1185): Britain's grid batteries gave back more electricity than its pumped storage in 2025, the first year they did:
  2.27 TWh against 1.44 TWh, pumped storage's weakest of 30 years; the batteries' 2.27 TWh is above pumped storage's
  2015 to 2024 mean (2.22 TWh) too.
- Y58 (q1195): America used 1.30 trillion cubic feet of gas in 2025 to move gas, the most of the 25 years held, 91% more than in
  2015 while dry production rose 45%; 3.3% of the gas produced, back to the 2000s' level after 2.5% in 2015.
- Y59 (q1184): the major investor-owned utilities' nuclear plants cost $23.89 a MWh to run in 2025, fuel included, against
  $28.22 for EIA's "gas turbine and small scale" plants; fuel apart, $17.24 against $3.60.
No map: none of the three is held by place. Each has two charts.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bj.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bj.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBJ.json"), encoding="utf-8"))["answers"]}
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


def series(R, entity, variable):
    return {r["label"]: float(r["value"]) for r in R if r["entity"] == entity and r["variable"] == variable}


# ---- Y57: Britain's batteries against its pumped storage (q1185) ---------------------------------------------------------
SRC_ST = ("Electricity given back to the grid by storage; grid-scale batteries only, batteries behind the meter not counted. "
          "Source: DESNZ, Digest of UK Energy Statistics 2026, table 5.16, 1996 to 2025, via ERW (desnz_uk_storage_annual).")


def storage():
    f = F["q1185"]
    R = rows("q1185")
    ps = series(R, "desnz_st:pumped_storage", "output")
    bt = series(R, "desnz_st:battery_grid_scale", "output")
    for y in ps:
        check(f"storage: pumped storage {y} as route 1", ps[y], f[f"ps_out_{y}"], tol=1e-6)
    for y in bt:
        check(f"storage: batteries {y} as route 1", bt[y], f[f"battery_out_{y}"], tol=1e-6)
    years = [str(y) for y in range(2015, 2026)]
    mean = sum(ps[y] for y in years[:-1]) / 10
    first = min(y for y in bt if bt[y] > ps[y])
    cap_ps = series(R, "desnz_st:pumped_storage", "power_capacity"); cap_bt = series(R, "desnz_st:battery_grid_scale", "power_capacity")
    same("storage: said: batteries 2.27 TWh against pumped 1.44 in 2025, the first year (of 30 held); pumped's least of 30; its 2015 to 2024 mean 2.22, "
         "35% above 2025; batteries above every pumped year from 2019; capacity 7.5 GW against 2.7 GW, pumped the same every year from 2015",
         (half(bt["2025"] / 1e6, 2), half(ps["2025"] / 1e6, 2), first, len(ps), min(ps, key=ps.get), half(mean / 1e6, 2), half(100 * (1 - ps["2025"] / mean)),
          all(bt["2025"] > ps[str(y)] for y in range(2019, 2026)), half(cap_bt["2025"] / 1e3, 1), half(cap_ps["2025"] / 1e3, 1), len({cap_ps[y] for y in years})),
         (2.27, 1.44, "2025", 30, "2025", 2.22, 35.0, True, 7.5, 2.7, 1))
    put({"id": "gbstorage_run", "kind": "run",
         "title": "Electricity given back to Britain's grid by pumped storage hydro and by grid batteries, 2015 to 2025",
         "titleLines": 3, "source": SRC_ST,
         "x": years, "xTicks": [{"i": i, "label": y} for i, y in enumerate(years) if int(y) % 2 == 1],
         "yMax": 3.5, "yTicks": [{"v": 0, "label": "0"}, {"v": 1, "label": "1"}, {"v": 2, "label": "2"}, {"v": 3, "label": "3 TWh"}],
         "series": [{"name": "grid batteries", "tone": "cardinal", "values": [round(bt[y] / 1e6, 4) for y in years], "nameI": 8},
                    {"name": "pumped storage", "tone": "mark", "values": [round(ps[y] / 1e6, 4) for y in years], "nameI": 2}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "TWh given back by grid batteries,"},
         "notes": [{"i": 10, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2025: batteries 2.27 TWh,", "pumped storage 1.44"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1185", "pumped_twh": {y: ps[y] / 1e6 for y in years}, "batteries_twh": {y: bt[y] / 1e6 for y in years}}})
    brs = [{"label": "pumped storage", "value": round(ps["2025"] / 1e6, 4), "display": f"{ps['2025'] / 1e6:.2f}", "tone": "mark", "tick": True,
            "name": f"pumped storage hydro, 2025: {ps['2025'] / 1e6:.2f} TWh, its least of the 30 years held"},
           {"label": "grid batteries", "value": round(bt["2025"] / 1e6, 4), "display": f"{bt['2025'] / 1e6:.2f}", "tone": "cardinal", "tick": True,
            "name": f"grid batteries, 2025: {bt['2025'] / 1e6:.2f} TWh"}]
    put({"id": "gbstorage_bars", "kind": "bars",
         "title": "Electricity given back to Britain's grid in 2025, pumped storage hydro against grid batteries",
         "titleLines": 3, "source": SRC_ST + " The line is pumped storage's mean of 2015 to 2024.",
         "rows": brs, "holdRow": 1, "yMax": 3, "yTicks": [{"v": 0, "label": "0"}, {"v": 1, "label": "1"}, {"v": 2, "label": "2"}, {"v": 3, "label": "3 TWh"}],
         "ref": {"v": round(mean / 1e6, 4), "label": f"pumped storage, 2015 to 2024 mean: {mean / 1e6:.2f} TWh"},
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "TWh given back in 2025,"},
         "notes": [{"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["2.27 TWh"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1185", "twh_2025": {"pumped storage": ps["2025"] / 1e6, "grid batteries": bt["2025"] / 1e6}, "pumped_mean_2015_2024": mean / 1e6}})


# ---- Y58: the gas used to move gas (q1195) --------------------------------------------------------------------------------
SRC_PF = ("Pipeline and distribution use: the gas burned in compressors to push gas along pipelines and used in distribution, as EIA counts and partly estimates it. "
          "Source: EIA, natural gas consumption by end use and supply and disposition, the US, 2001 to 2025, via ERW (eia_gas_other_uses_state_annual, eia_gas_balance_annual).")


def pipefuel():
    f = F["q1195"]
    R = rows("q1195")
    p = series(R, "eia_gas_other_uses:VGP:NUS", "consumption_pipeline_fuel")
    dp = series(R, "eia_gas_balance:FPD:NUS", "dry_production")
    for y in p:
        check(f"pipefuel: {y} as route 1", p[y], f[f"pipeline_mmcf_{y}"], tol=1e-6)
    sh = {y: 100 * p[y] / dp[y] for y in p}
    for y in sh:
        check(f"pipefuel: share of production {y} as route 1", sh[y], f[f"pipeline_over_production_pct_{y}"], tol=1e-9)
    same("pipefuel: said: 1.30 tcf 2025, the most of 25; +91% on 2015 (0.68); production +45%; share of production 3.3% 2025, 2.5% 2015 (the low), 3.5% 2002 and 2022, 3.4% 2013",
         (half(p["2025"] / 1e6, 2), max(p, key=p.get), len(p), half(100 * (p["2025"] / p["2015"] - 1)), half(p["2015"] / 1e6, 2), half(100 * (dp["2025"] / dp["2015"] - 1)),
          half(sh["2025"], 1), half(sh["2015"], 1), min(sh, key=sh.get), half(sh["2002"], 1), half(sh["2013"], 1), half(sh["2022"], 1)),
         (1.3, "2025", 25, 91.0, 0.68, 45.0, 3.3, 2.5, "2015", 3.5, 3.4, 3.5))
    years = [str(y) for y in range(2015, 2026)]
    brs = [{"label": y, "value": round(p[y] / 1e6, 4), "display": f"{p[y] / 1e6:.2f}", "tone": "cardinal" if y == "2025" else "mark", "tick": int(y) % 2 == 1,
            "name": f"{y}: {p[y] / 1e6:.2f} trillion cubic feet"} for y in years]
    put({"id": "pipefuel_bars", "kind": "bars",
         "title": "Natural gas America used to move natural gas, 2015 to 2025",
         "titleLines": 2, "source": SRC_PF,
         "rows": brs, "holdRow": len(years) - 1, "yMax": 1.5, "yTicks": [{"v": 0, "label": "0"}, {"v": 0.5, "label": "0.5"}, {"v": 1, "label": "1.0"}, {"v": 1.5, "label": "1.5 tcf"}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "trillion cubic feet of gas used to move gas,"},
         "notes": [{"i": len(years) - 1, "dx": -6, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2025: 1.30,", "91% more than 2015"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.3), "x": SQ},
         "facts": {"question": "q1195", "tcf": {y: p[y] / 1e6 for y in years}}})
    ys = sorted(sh)
    put({"id": "pipefuel_share_run", "kind": "run",
         "title": "The share of America's gas production used to move gas, 2001 to 2025",
         "titleLines": 2, "source": SRC_PF + " Dry production from EIA's supply and disposition table.",
         "x": ys, "xTicks": [{"i": i, "label": y} for i, y in enumerate(ys) if int(y) % 4 == 1],
         "yMax": 4, "yTicks": [{"v": 0, "label": "0"}, {"v": 1, "label": "1"}, {"v": 2, "label": "2"}, {"v": 3, "label": "3"}, {"v": 4, "label": "4%"}],
         "series": [{"name": "of the gas produced", "tone": "cardinal", "values": [round(sh[y], 4) for y in ys], "nameI": 6}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "of the gas produced, used to move gas,"},
         "notes": [{"i": ys.index("2015"), "dx": 0, "dy": 14, "tone": "mark", "series": 0, "anchor": "center", "text": ["2015: 2.5%, the low"]},
                   {"i": len(ys) - 1, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2025: 3.3%"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=3, scale=1.1)},
         "facts": {"question": "q1195", "share_of_production_pct": sh}})


# ---- Y59: the cost of running nuclear and gas turbine plants (q1184) -----------------------------------------------------
SRC_PC = ("Operating expenses only (operation, maintenance and fuel), no capital; the major investor-owned utilities' plants, dollars as paid. "
          "Source: EIA, Electric Power Annual, table 8.4, 2015 to 2025, via ERW (eia_power_costs_annual).")
NAME = {"nuclear": "nuclear", "gas_turbine_and_small_scale": "gas turbine and small scale", "fossil_steam": "fossil steam", "hydro_electric": "hydro"}


def plantcost():
    f = F["q1184"]
    R = rows("q1184")
    tot = {p: series(R, f"eia_epa:iou_plant_expense:{p}", "total_expense") for p in NAME}
    years = [str(y) for y in range(2015, 2026)]
    for p in NAME:
        for y in years:
            check(f"plantcost: {p} total {y} as route 1", tot[p][y], f[f"total_{p}_{y}"], tol=1e-9)
    nu, gt = tot["nuclear"], tot["gas_turbine_and_small_scale"]
    same("plantcost: said: 2025 with fuel nuclear 23.89, gas turbine and small scale 28.22; fuel apart 17.24 against 3.60; fossil steam 42.12, hydro 16.43; "
         "nuclear below the gas group in years",
         (nu["2025"], gt["2025"], half(f["om_nuclear_2025"], 2), half(f["om_gas_turbine_and_small_scale_2025"], 2), tot["fossil_steam"]["2025"], tot["hydro_electric"]["2025"],
          [y for y in years if nu[y] < gt[y]]),
         (23.89, 28.22, 17.24, 3.6, 42.12, 16.43, [y for y in years if f[f"total_nuclear_{y}"] < f[f"total_gas_turbine_and_small_scale_{y}"]]))
    S.CHECKS.append("note plantcost: years nuclear below the gas group: " + ", ".join(y for y in years if nu[y] < gt[y]))
    put({"id": "plantcost_run", "kind": "run",
         "title": "What it cost the big utilities to run a nuclear plant and a gas turbine plant, fuel included, for each MWh, 2015 to 2025",
         "titleLines": 3, "source": SRC_PC + " Gas turbine is EIA's group 'gas turbine and small scale'.",
         "x": years, "xTicks": [{"i": i, "label": y} for i, y in enumerate(years) if int(y) % 2 == 1],
         "yMax": 40, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "$40 a MWh"}],
         "series": [{"name": "nuclear", "tone": "cardinal", "values": [nu[y] for y in years], "nameI": 3},
                    {"name": "gas turbine and small scale", "tone": "mark", "values": [gt[y] for y in years], "nameI": 7}],
         "noBand": True,
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a MWh to run a nuclear plant, fuel included,"},
         "notes": [{"i": 10, "dx": -8, "dy": 14, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2025: nuclear $23.89,", "gas turbine $28.22"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1184", "total_usd_mwh": {NAME[p]: tot[p] for p in NAME}}})
    order = sorted(NAME, key=lambda p: (tot[p]["2025"], p))
    brs = [{"label": NAME[p], "value": tot[p]["2025"], "display": f"${tot[p]['2025']:.2f}", "tone": "cardinal" if p == "nuclear" else "mark", "tick": True,
            "name": f"{NAME[p]}, 2025: ${tot[p]['2025']:.2f} a MWh, fuel included"} for p in order]
    put({"id": "plantcost_bars", "kind": "bars",
         "title": "What it cost the big utilities to run each kind of plant in 2025, fuel included, for each MWh",
         "titleLines": 3, "source": SRC_PC,
         "rows": brs, "holdRow": order.index("nuclear"), "yMax": 50,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40"}, {"v": 50, "label": "$50 a MWh"}],
         "ticker": {"prefix": "$", "decimals": 2, "suffix": "", "series": 0, "words": "a MWh to run the plant, fuel included,"},
         "notes": [{"i": order.index("nuclear"), "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["nuclear: $23.89"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1184", "total_usd_mwh_2025": {NAME[p]: tot[p]["2025"] for p in order}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    storage()
    pipefuel()
    plantcost()
    with open(os.path.join(HERE, "specs_check_bj.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
