"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y24's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersX.json. Nothing else is read.
Round Y24 kept two, both for the trade:
- Y3: the utilities' own forecasts (q471). Mended: the 82 areas in both filings lead (17.8% against 3.0%), with the median
  area and the same areas without ERCOT, PJM and MISO; the sum of each area's own peak is not drawn as a peak.
- Y4: the gas generators that can burn oil (q463). Mended: "on EIA's list of generators that can burn more than one fuel, not
  every gas plant"; the switchers split by the limits they report (33 GW report neither).
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_z.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_z.py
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
for nm_ in ("answersZ.json",):
    J.update({a["id"]: a for a in json.load(open(os.path.join(S.ANS, nm_), encoding="utf-8"))["answers"]})
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
GRID = S.GRID


# ---- Y3: the utilities' own forecasts (q471) -------------------------------------------------------------------------------------
def forecasts():
    f = F["q471"]
    SUM = collections.defaultdict(float)
    for r in rows("q471"):
        if r["role"].startswith("bo20"):
            SUM[r["role"][2:]] += float(r["value"])
    for v in ("2021", "2026"):
        for k in range(1, 6):
            check(f"forecasts: filed {int(v) - 1}, year {k} as route 1", SUM[f"{v}_{k}"], f[f"both_sum_{v}_{k}"], tol=1e-6)
    ix = {v: [SUM[f"{v}_{k}"] / SUM[f"{v}_1"] * 100 for k in range(1, 6)] for v in ("2021", "2026")}
    same("forecasts: 82 areas; 17.8 against 3.0; median 4.9 against 2.3; without the three 13.1 against 3.3; about six times",
         (f["areas_both"], round(f["both_growth_2026"], 1), round(f["both_growth_2021"], 1), round(f["median_area_growth_2026"], 1), round(f["median_area_growth_2021"], 1),
          round(f["both_ex3_growth_2026"], 1), round(f["both_ex3_growth_2021"], 1), round(f["both_growth_2026"] / f["both_growth_2021"])), (82, 17.8, 3.0, 4.9, 2.3, 13.1, 3.3, 6))
    check("forecasts: the run's last points are the bars' growth", round(ix["2026"][-1] - 100, 6), round(f["both_growth_2026"], 6), tol=1e-6)
    src = ("Source: FERC Form 714 (planning areas' ten-year forecasts) via PUDL and ERW (ferc714_planning_area_forecasts). Summer peak forecasts of the 82 planning areas "
           "in both the 2020 and the 2025 filings, each area's own peak added up (not one system peak). The utilities' forecasts, not load.")
    put({"id": "forecast_run", "kind": "run",
         "title": "Summer peaks America's utilities forecast, filed in 2020 and in 2025 (first year = 100)",
         "titleLines": 3, "source": src,
         "x": ["Year 1", "Year 2", "Year 3", "Year 4", "Year 5"], "xTicks": [{"i": i, "label": f"Year {i + 1}"} for i in range(5)],
         "runYMin": 95, "yMax": 120, "yTicks": [{"v": 100, "label": "100"}, {"v": 110, "label": "110"}, {"v": 120, "label": "120"}],
         "series": [{"name": "Filed in 2025: 2026 to 2030", "tone": "cardinal", "values": [round(x, 4) for x in ix["2026"]]},
                    {"name": "Filed in 2020: 2021 to 2025", "tone": "ink", "values": [round(x, 4) for x in ix["2021"]]}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "filed in 2025,\nfirst year = 100"},
         "endWords": [f"+{f['both_growth_2026']:.1f}% against +{f['both_growth_2021']:.1f}%,", "the same 82 areas"],
         "endAt": {"px": 0.97, "py": 0.42},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q471", "index_filed_2025": ix["2026"], "index_filed_2020": ix["2021"]}})
    # (short label under the bar, the full name the ticker shows, value, tone): labels kept short so they do not overlap (stills of 16 Dec)
    bars = (("All 82, 2020", "Filed 2020, all 82 areas", f["both_growth_2021"], "ink"), ("All 82, 2025", "Filed 2025, all 82 areas", f["both_growth_2026"], "cardinal"),
            ("Less 3 grids, 2020", "Filed 2020, without ERCOT, PJM, MISO", f["both_ex3_growth_2021"], "ink"),
            ("Less 3 grids, 2025", "Filed 2025, without ERCOT, PJM, MISO", f["both_ex3_growth_2026"], "mark"))
    put({"id": "forecast_bars", "kind": "bars",
         "title": "How much utilities forecast their summer peaks to grow in four years, filed in 2020 and in 2025",
         "titleLines": 3, "source": src,
         "rows": [{"label": lab, "value": round(v, 4), "display": f"+{v:.1f}%", "tone": tn, "tick": True, "name": nm} for lab, nm, v, tn in bars],
         "yMax": 20, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20%"}],
         "ticker": {"prefix": "+", "decimals": 1, "suffix": "%", "series": 0, "words": "forecast growth:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q471", "growth_pct": {nm: v for _, nm, v, _ in bars}, "median_area": [f["median_area_growth_2021"], f["median_area_growth_2026"]]}})


# ---- Y4: the gas generators that can burn oil (q463) -----------------------------------------------------------------------------
def dualfuel():
    f = F["q463"]
    R = collections.defaultdict(dict)
    for r in rows("q463"):
        R[r["role"]][r["entity"]] = float(r["value"])
    air, sto, sw = set(R["switch_air"]), set(R["switch_storage"]), R["switch"]
    both = sum(v for e, v in sw.items() if e in air and e in sto); air_only = sum(v for e, v in sw.items() if e in air and e not in sto)
    sto_only = sum(v for e, v in sw.items() if e in sto and e not in air); neither = sum(v for e, v in sw.items() if e not in air and e not in sto)
    no_sw = sum(R["gas"].values()) - sum(sw.values())
    check("dualfuel: neither as route 1", neither, f["mw_switch_neither"], tol=1e-6)
    check("dualfuel: the four parts make the switchers", both + air_only + sto_only + neither, f["mw_switch"], tol=1e-6)
    same("dualfuel: 162, 147, 92, 114 with a limit, 33 neither (GW)", (round(f["mw_gas"] / 1e3), round(f["mw_switch"] / 1e3), round(f["mw_switch_1h"] / 1e3), round((both + air_only + sto_only) / 1e3),
                                                                     round(neither / 1e3)), (162, 147, 92, 114, 33))
    src = ("Source: EIA-860, data year 2025, multifuel schedule, via ERW (eia860_multifuel_generators). Operating generators whose first fuel is natural gas, on EIA's list of generators "
           "that can burn more than one fuel (not every gas plant); nameplate GW; the limits are the owners' own reports.")
    # (short label, full name, MW, tone); the post's own bar, neither limit, last, so the ticker ends on it
    parts = (("Cannot switch", "Cannot switch to oil", no_sw, "mark"), ("Both limits", "Can switch, both limits", both, "ink"),
             ("Air permit only", "Can switch, air permit limits only", air_only, "ink"), ("Oil store only", "Can switch, oil storage limits only", sto_only, "ink"),
             ("Neither limit", "Can switch, report neither limit", neither, "cardinal"))
    put({"id": "dualfuel_bars", "kind": "bars",
         "title": "Gas generators that can burn two fuels: which can switch to oil, and the limits they report",
         "titleLines": 3, "source": src,
         "rows": [{"label": lab, "value": round(v / 1e3, 4), "display": f"{v / 1e3:.0f} GW", "tone": tn, "tick": True, "name": nm} for lab, nm, v, tn in parts],
         "yMax": 60, "yTicks": [{"v": 0, "label": "0"}, {"v": 30, "label": "30"}, {"v": 60, "label": "60 GW"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " GW", "series": 0, "words": "gas generators:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q463", "gw": {nm: v / 1e3 for _, nm, v, _ in parts}}})
    st = {k[len("switch_st_"):]: sum(d.values()) / 1e3 for k, d in R.items() if k.startswith("switch_st_")}
    for s_, v in st.items():
        check(f"dualfuel: {s_} as route 1", v * 1e3, f[f"mw_switch_st_{s_}"], tol=1e-6)
    st = {s_: v for s_, v in st.items() if s_ in GRID}
    od = sorted(st, key=lambda s_: -st[s_])
    S.CHECKS.append(f"note dualfuel: the most {od[0]} {st[od[0]]:.1f} GW, then {od[1]} {st[od[1]]:.1f}, {od[2]} {st[od[2]]:.1f}; {len(st)} states hold any")
    put({"id": "dualfuel_map", "kind": "tiles",
         "title": f"Gas generators that report they can switch to oil, by state: {sum(st.values()):.0f} GW in all, the most in {GRID[od[0]][2]}",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "gas generators that can\nswitch to oil"},
         "cols": 11, "rowsN": 8, "tileMax": 15.0,
         "tiles": [{"code": s_, "name": GRID[s_][2], "col": GRID[s_][0], "row": GRID[s_][1], "value": round(st[s_], 4), "display": f"{st[s_]:.1f}"} for s_ in od],
         "missing": [{"code": s_, "col": GRID[s_][0], "row": GRID[s_][1]} for s_ in GRID if s_ not in st],
         "summary": {"display": f"{sum(st.values()):.0f} GW", "name": "United States"},
         "legend": {"fall": "", "rise": "GW: lightest 0, darkest 15 and over. Grey: none listed"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q463", "gw_by_state": st}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    forecasts(); dualfuel()
    with open(os.path.join(HERE, "specs_check_z.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
