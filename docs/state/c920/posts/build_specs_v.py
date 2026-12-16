"""Chain 920 (session 25001, 16 December 2026): the post specs of Part V's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersV.json. Nothing else is read.
Round Y20 kept two:
- V1: oil reserves counted in years of that year's production, 1977 to 2021 (q386); survives R0, five pass-ons. For Samuel's ruling before
  any film: the tables end at 2021. Mended: "the newest year we hold"; from 1978 the country pumped 3.5 times the end-1977 reserves.
- V2, for the trade: ERCOT's large loads (q391); six pass-ons, every professional. Mended: each figure's date; the simultaneous peak;
  "highest hour since 2015", the years the table holds.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_v.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_v.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersV.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def day(d):
    return f"{int(d[8:10])} {MON[int(d[5:7]) - 1]} {d[:4]}"


# ---- V1: oil reserves in years (q386) --------------------------------------------------------------------------------------------
def reserves():
    f = F["q386"]
    R = {}; Pd = {}; after = 0.0
    for r in rows("q386"):
        p = r["role"]; x = float(r["value"])
        if p == "p_after":
            after += x
        elif p[0] == "r" and p[1:].isdigit():
            R[int(p[1:])] = x
        elif p[0] == "p" and p[1:].isdigit():
            Pd[int(p[1:])] = x
    yrs = sorted(set(R) & set(Pd))
    same("reserves: 1977 to 2021, 45 years", (yrs[0], yrs[-1], len(yrs)), (1977, 2021, 45))
    yr = {y: R[y] / Pd[y] for y in yrs}
    for y in yrs:
        check(f"reserves: {y} years as route 1", yr[y], f[f"years_{y}"], tol=1e-12)
    lo = min(yrs, key=lambda y: yr[y]); hi = max(yrs, key=lambda y: yr[y])
    same("reserves: 10.7 in 2021, 11.1 in 1977, least 9.0 (1986), most 14.5 (2011), every year 9 to 15",
         (round(yr[2021], 1), round(yr[1977], 1), round(yr[lo], 1), lo, round(yr[hi], 1), hi, all(9 <= v <= 15 for v in yr.values())),
         (10.7, 11.1, 9.0, 1986, 14.5, 2011, True))
    check("reserves: production 1978 to 2021 as route 1", after, f["production_after_first"], tol=0)
    same("reserves: 3.5 times the end-1977 reserves", round(after / R[1977], 1), 3.5)
    same("reserves: 31.8 bn barrels at the end of 1977, 111.4 bn pumped 1978 to 2021, 41.2 bn at the end of 2021",
         (round(R[1977] / 1e6, 1), round(after / 1e6, 1), round(R[2021] / 1e6, 1)), (31.8, 111.4, 41.2))
    S.CHECKS.append(f"note reserves: years above 12: {[y for y in yrs if yr[y] > 12]}; the line's 'in no year fewer than 9 or more than 15' read over all {len(yrs)} years held")
    src = ("Source: EIA (U.S. Crude Oil and Natural Gas Proved Reserves) via ERW (eia_crude_reserves_annual). Proved reserves of crude oil and lease condensate "
           "at each year's end over that year's production, the US. 2021 is the newest year the ERW holds.")
    xs = [str(y) for y in yrs]
    put({"id": "oilres_run", "kind": "run",
         "title": "How many years America's proved oil reserves would last at each year's rate of pumping, 1977 to 2021",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("1977", "1990", "2000", "2010", "2021")],
         "runYMin": 0, "yMax": 16, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10 years"}, {"v": 15, "label": "15"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(yr[y], 4) for y in yrs]}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " years", "series": 0, "words": "of oil left at that\nyear's rate of pumping"},
         "endWords": [f"Never under {int(yr[lo])} or over {int(yr[hi]) + 1} years,", f"while 3.5 times the 1977 reserves were pumped"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q386", "years_of_production": {str(y): round(yr[y], 4) for y in yrs}}})
    put({"id": "oilres_bars", "kind": "bars",
         "title": "America's proved oil reserves at the end of 1977, the oil pumped since, and the reserves at the end of 2021",
         "titleLines": 3, "source": src.replace("at each year's end over that year's production", "at the year's end, and the production of 1978 to 2021 summed"),
         "rows": [{"label": "Reserves, end of 1977", "value": round(R[1977] / 1e6, 3), "display": f"{R[1977] / 1e6:.1f} bn barrels", "tone": "mark", "tick": True, "name": "Proved reserves, end of 1977"},
                  {"label": "Pumped, 1978 to 2021", "value": round(after / 1e6, 3), "display": f"{after / 1e6:.1f} bn barrels", "tone": "cardinal", "tick": True, "name": "Pumped, 1978 to 2021"},
                  {"label": "Reserves, end of 2021", "value": round(R[2021] / 1e6, 3), "display": f"{R[2021] / 1e6:.1f} bn barrels", "tone": "ink", "tick": True, "name": "Proved reserves, end of 2021"}],
         "yMax": 120, "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "50 bn"}, {"v": 100, "label": "100 bn barrels"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " bn barrels", "series": 0, "words": "of oil:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q386", "kbbl": {"reserves_1977": R[1977], "production_1978_2021": after, "reserves_2021": R[2021]}}})


# ---- V2: ERCOT's large loads (q391) ----------------------------------------------------------------------------------------------
def bigload():
    f = F["q391"]
    ap = {}; sim = {}; one = {}
    for r in rows("q391"):
        p = r["role"]; x = float(r["value"])
        if p == "ap_all":
            ap[r["label"]] = x
        elif p == "sim_all":
            sim[r["label"]] = x
        elif p.startswith("n_") or p == "peak":
            one[p] = (x, r["ts_utc"])
    ds = sorted(ap)
    same("bigload: the same 12 reports for both series", (ds, len(ds)), (sorted(sim), 12))
    check("bigload: approved newest as route 1", ap[ds[-1]], f["approved_to_energize_mw_newest"], tol=0)
    check("bigload: simultaneous newest as route 1", sim[ds[-1]], f["observed_simultaneous_peak_mw_newest"], tol=0)
    req = one["n_new_submissions_mw"]; pk = one["peak"]
    same("bigload: 140 GW requested (13 March 2026), 91.1 GW (22 July 2026), 1.5 times",
         (round(req[0] / 1e3), req[1][:10], round(pk[0] / 1e3, 1), pk[1][:10], round(req[0] / pk[0], 1)), (140, "2026-03-13", 91.1, "2026-07-22", 1.5))
    same("bigload: approved 6,874 to 8,927 MW (+30%); drawn at once 3,441 to 3,675 (+7%); 28 May 2025 to 19 June 2026",
         (ap[ds[0]], ap[ds[-1]], round((ap[ds[-1]] / ap[ds[0]] - 1) * 100), sim[ds[0]], sim[ds[-1]], round((sim[ds[-1]] / sim[ds[0]] - 1) * 100), ds[0], ds[-1]),
         (6874.0, 8927.0, 30, 3441.0, 3675.0, 7, "2025-05-28", "2026-06-19"))
    same("bigload: the highest hour is the highest of 2015 on (route 1's sentence)", "since 2015" in J["q391"]["sentence"], True)
    S.CHECKS.append(f"note bigload: approved highest {max(ap.values()):.0f} MW ({max(ap, key=ap.get)}), drawn at once highest {max(sim.values()):.0f} ({max(sim, key=sim.get)}); "
                    "new submissions are in one report only (13 March 2026), so they are drawn as one bar, not a line")
    src = ("Source: ERCOT (Large Load Interconnection Status Updates; hourly load) via ERW (ercot_large_load_status, ercot_zone_load_hourly). New requests from the "
           "March 2026 report; large loads approved to switch on, and their combined peak drawn at one moment, 19 June 2026; ERCOT's highest hour since 2015, 22 July 2026.")
    put({"id": "bigload_bars", "kind": "bars",
         "title": "Power asked for by big new users on ERCOT's Texas grid, against its highest hour since 2015, and what they draw",
         "titleLines": 3, "source": src,
         "rows": [{"label": "Requested, March 2026", "value": round(req[0] / 1e3, 3), "display": f"{req[0] / 1e3:,.0f} GW", "tone": "cardinal", "tick": True, "name": "New requests, March 2026 report"},
                  {"label": "Highest hour, July 2026", "value": round(pk[0] / 1e3, 3), "display": f"{pk[0] / 1e3:.1f} GW", "tone": "mark", "tick": True, "name": "ERCOT's highest hour since 2015"},
                  {"label": "Approved, June 2026", "value": round(ap[ds[-1]] / 1e3, 3), "display": f"{ap[ds[-1]] / 1e3:.1f} GW", "tone": "ink", "tick": True, "name": "Large loads approved to switch on"},
                  {"label": "Drawn at once", "value": round(sim[ds[-1]] / 1e3, 3), "display": f"{sim[ds[-1]] / 1e3:.1f} GW", "tone": "ink", "tick": True, "name": "What they drew at one moment"}],
         "yMax": 150, "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "50"}, {"v": 100, "label": "100 GW"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "of power:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q391", "mw": {"requested": req[0], "highest_hour_since_2015": pk[0], "approved": ap[ds[-1]], "drawn_at_once": sim[ds[-1]]}}})
    put({"id": "bigload_run", "kind": "run",
         "title": "Big new users approved to switch on in ERCOT's Texas grid, and what they drew at one moment, each monthly report",
         "titleLines": 3, "source": src.replace("New requests from the March 2026 report; large loads", "Large loads").replace("; ERCOT's highest hour since 2015, 22 July 2026", "")
         .replace(", 19 June 2026", ", each report from 28 May 2025 to 19 June 2026").replace(", ercot_zone_load_hourly", "").replace("; hourly load", ""),
         "x": [day(d) for d in ds], "xTicks": [{"i": i, "label": f"{MON[int(d[5:7]) - 1][:3]} {d[:4]}"} for i, d in enumerate(ds) if i in (0, 5, len(ds) - 1)],
         "runYMin": 0, "yMax": 10, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10 GW"}],
         "series": [{"name": "Approved to switch on", "tone": "cardinal", "values": [round(ap[d] / 1e3, 4) for d in ds]},
                    {"name": "Drawn at one moment", "tone": "mark", "values": [round(sim[d] / 1e3, 4) for d in ds]}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " GW", "series": 0, "words": "approved to\nswitch on"},
         "endWords": [f"Approved +{(ap[ds[-1]] / ap[ds[0]] - 1) * 100:.0f}% in 13 months;", f"drawn at once +{(sim[ds[-1]] / sim[ds[0]] - 1) * 100:.0f}%"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q391", "approved_mw": ap, "simultaneous_peak_mw": sim}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    reserves(); bigload()
    with open(os.path.join(HERE, "specs_check_v.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
        assert not os.path.exists(os.path.join(S.OUT, k + ".json")), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
