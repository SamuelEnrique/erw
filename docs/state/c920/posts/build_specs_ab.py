"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y26's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAB.json. Nothing else is read.
Round Y26 kept two, both for the trade:
- Y6: drilling permits on federal land against wells started (q520): 5,740 permits in fiscal 2025, 73% more than in fiscal
  2024 and the most since 2008; wells started 2,358 against 2,383. Two readers said fiscal 2025 spans two administrations:
  the specs give the months.
- Y7: France's power to Britain (q508): 21.9 TWh on balance in 2025, the most of the 28 years held; in 2022 Britain sent
  France 10.0 TWh.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_ab.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_ab.py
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
for nm_ in ("answersAB.json",):
    J.update({a["id"]: a for a in json.load(open(os.path.join(S.ANS, nm_), encoding="utf-8"))["answers"]})
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
GRID = S.GRID


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def sgn(v):
    return f"+{v:,.0f}" if v >= 0 else f"-{-v:,.0f}"


# ---- Y6: drilling permits on federal land against wells started (q520) -----------------------------------------------------------
def permits():
    f = F["q520"]
    AP = collections.defaultdict(float); SP = collections.defaultdict(float); ST = {}
    for r in rows("q520"):
        ro = r["role"]
        if ro.startswith("fy") and ro[2:].isdigit():
            AP[int(ro[2:])] += float(r["value"])
        elif ro.startswith("spud_fy"):
            SP[int(ro[7:])] += float(r["value"])
        elif ro.startswith("st_"):
            st_, fy_ = ro[3:].split("_fy")
            ST[(st_.upper(), int(fy_))] = float(r["value"])
    ys = sorted(AP)
    same("permits: fiscal years 2001 to 2025, every one with wells started", (ys[0], ys[-1], len(ys), sorted(SP) == ys), (2001, 2025, 25, True))
    for y in ys:
        check(f"permits: permits {y} as route 1", AP[y], f[f"yr_apds_fy{y}"], tol=1e-6)
        check(f"permits: wells started {y} as route 1", SP[y], f[f"yr_spud_fy{y}"], tol=1e-6)
    since = max(y for y in ys if y < 2025 and AP[y] >= AP[2025])
    top = max(ys, key=lambda y: AP[y])
    same("permits: 5,740 in fiscal 2025, +73% on 2024, the most since 2008; the most of all 2007 (7,124); wells 2,358 against 2,383, -1%",
         (AP[2025], round(100 * (AP[2025] / AP[2024] - 1)), since, top, AP[top], SP[2025], SP[2024], round(100 * (SP[2025] / SP[2024] - 1))),
         (5740.0, 73, 2008, 2007, 7124.0, 2358.0, 2383.0, -1))
    same("permits: three in four in New Mexico", round(4 * ST[("NM", 2025)] / AP[2025]), 3)
    src = ("Source: Bureau of Land Management (Oil and Gas Statistics, federal onshore land) via ERW (blm_oil_gas_statistics_annual). Applications for permit to "
           "drill approved, and wells spud, the states summed, each federal fiscal year (October to September; fiscal 2025 is October 2024 to September 2025).")
    put({"id": "permits_run", "kind": "run",
         "title": "Oil and gas drilling permits approved on federal land, and wells started, fiscal 2001 to 2025",
         "titleLines": 3, "source": src,
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys) if y in (2001, 2007, 2013, 2019, 2025)],
         "runYMin": 0, "yMax": 8000, "yTicks": [{"v": 0, "label": "0"}, {"v": 4000, "label": "4,000"}, {"v": 8000, "label": "8,000"}],
         "series": [{"name": "Permits approved", "tone": "cardinal", "values": [AP[y] for y in ys], "nameV": 7000},   # first-five reader (film 135): the name sat on its own line; set above the 2007 peak
                    {"name": "Wells started", "tone": "mark", "values": [SP[y] for y in ys]}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "permits approved,\nfiscal year"},
         "endWords": ["Permits +73% in a year,", "the most since 2008;", "wells started -1%"],
         "endAt": {"px": 0.97, "py": 0.02},   # mended after the first stills: off the x ticks, into the free top right
         # mended after check_post_film (Reels 27% empty above the lines): notes carry values the series already hold
         "notes": [{"i": k, "text": [f"{ys[k]}: {AP[ys[k]]:,.0f}" + (" permits" if k == 15 else "")], "dx": dx, "dy": dy, "anchor": an, "tone": "cardinal", "series": 0}
                   for k, dx, dy, an in ((20, 0, -80, "center"),)],   # film 138: the 2016 note still read as wells between the two lines; dropped   # first-five reader (film 135): the 2016 note read as wells; set in the permits colour, the 2007 note gives way to the name
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q520", "permits": {str(y): AP[y] for y in ys}, "wells_started": {str(y): SP[y] for y in ys}}})

    states = sorted({s_ for s_, _ in ST})
    ch = {s_: ST[(s_, 2025)] - ST[(s_, 2024)] for s_ in states}
    lv = {s_: ST[(s_, 2025)] for s_ in states}
    for s_ in states:
        check(f"permits: {s_} 2025 as route 1", lv[s_], f[f"st_apds_{s_.lower()}_fy2025"], tol=1e-6)
    od_c = sorted(states, key=lambda s_: (-ch[s_], s_)); od_a = sorted(states, key=lambda s_: (-abs(ch[s_]), -ch[s_], s_)); od_l = sorted(states, key=lambda s_: (-lv[s_], s_))
    same("permits: New Mexico gained the most and approved the most", (od_c[0], od_l[0]), ("NM", "NM"))
    same("permits: the states sum to the total, both years", (sum(ST[(s_, 2025)] for s_ in states), sum(ST[(s_, 2024)] for s_ in states)), (AP[2025], AP[2024]))
    off = [s_ for s_ in states if s_ not in GRID]
    same("permits: every state held is on the grid", off, [])
    n_up = sum(1 for s_ in ch if ch[s_] > 0); n_dn = sum(1 for s_ in ch if ch[s_] < 0)
    same("permits: states that rose and fell as route 1", (n_up, n_dn), (int(f["states_rose"]), int(f["states_fell"])))
    S.CHECKS.append(f"note permits: change NM {ch['NM']:+.0f}, then {od_c[1]} {ch[od_c[1]]:+.0f}, {od_c[2]} {ch[od_c[2]]:+.0f}; {n_up} states rose, {n_dn} fell; "
                    f"2025 NM {lv['NM']:.0f}, {od_l[1]} {lv[od_l[1]]:.0f}, {od_l[2]} {lv[od_l[2]]:.0f}")
    src_m = src + " Grey: not in the table (DC)."
    put({"id": "permits_map", "kind": "tiles",
         "title": "Change in federal oil and gas drilling permits by state, fiscal 2024 to 2025: New Mexico led",
         "titleLines": 3, "source": src_m,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "permits approved, fiscal 2025 against 2024"},
         "cols": 11, "rowsN": 8, "tileMax": 250.0,
         # first-five readers (films 134, 136): the headline spent seconds on +0 states; tiles now run by the size of the change, either way
         "tiles": [{"code": s_, "name": GRID[s_][2], "col": GRID[s_][0], "row": GRID[s_][1], "value": round(ch[s_], 4), "display": sgn(ch[s_])} for s_ in od_a],
         "missing": [{"code": s_, "col": GRID[s_][0], "row": GRID[s_][1]} for s_ in GRID if s_ not in ch],
         "summary": {"display": sgn(AP[2025] - AP[2024]), "name": "Every state"},
         "legend": {"fall": "fewer", "rise": "more permits: palest +0, darkest +250 and over. Grey: not in the table"},
         "fallScale": True,
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q520", "change": ch, "total_change": AP[2025] - AP[2024]}})
    put({"id": "permits_level_map", "kind": "tiles",
         "title": "Permits to drill approved on federal land in each state, fiscal 2025: New Mexico the most",
         "titleLines": 3, "source": src_m,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "permits approved, fiscal 2025"},
         "cols": 11, "rowsN": 8, "tileMax": 1000.0,
         "tiles": [{"code": s_, "name": GRID[s_][2], "col": GRID[s_][0], "row": GRID[s_][1], "value": round(lv[s_], 4), "display": f"{lv[s_]:,.0f}"} for s_ in od_l],
         "missing": [{"code": s_, "col": GRID[s_][0], "row": GRID[s_][1]} for s_ in GRID if s_ not in lv],
         "summary": {"display": f"{AP[2025]:,.0f}", "name": "Every state"},
         "legend": {"fall": "", "rise": "permits: lightest 0, darkest 1,000 and over. Grey: not in the table"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q520", "permits_2025": lv}})


# ---- Y7: France's power to Britain (q508) ------------------------------------------------------------------------------------------
def france():
    f = F["q508"]
    FR = {}; IMP = {}
    for r in rows("q508"):
        ro = r["role"]
        if ro.startswith("fr_net_"):
            FR[int(ro[7:])] = float(r["value"]) / 1e6
        elif ro.startswith("imp25_"):
            IMP[ro[6:]] = float(r["value"]) / 1e6
    ys = sorted(FR)
    same("france: 1998 to 2025, 28 years", (ys[0], ys[-1], len(ys)), (1998, 2025, 28))
    for y in ys:
        check(f"france: {y} as route 1", FR[y] * 1e6, f[f"fr_net_{y}"], tol=1e-6)
    top = max(ys, key=lambda y: FR[y]); low = min(ys, key=lambda y: FR[y])
    same("france: 21.9 TWh in 2025, the most of 28 years; 2022 the only year the other way, 10.0 TWh",
         (round(FR[2025], 1), top, low, round(-FR[2022], 1), [y for y in ys if FR[y] < 0]), (21.9, 2025, 2022, 10.0, [2022]))
    src = ("Source: Department for Energy Security and Net Zero (Digest of UK Energy Statistics, table 5.13) via ERW (desnz_uk_interconnector_flows_annual). "
           "The UK's imports less exports over the undersea cables to France, each year, TWh.")
    put({"id": "france_run", "kind": "run",
         "title": "Electricity France sent Britain over the undersea cables, less what it took back, 1998 to 2025",
         "titleLines": 3, "source": src,
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys) if y in (1998, 2005, 2012, 2019, 2025)],
         "runYMin": -12, "yMax": 24, "yTicks": [{"v": -10, "label": "-10"}, {"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20 TWh"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(FR[y], 4) for y in ys]}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " TWh", "series": 0, "words": "France to Britain,\non balance"},
         "endWords": ["2025: the most of 28 years;", "2022: 10.0 TWh the other way"],
         "endAt": {"px": 0.8, "py": 0.82},   # mended after the first stills: off the x ticks, left of the 2022 dip
         # after the tint ran to zero (first-five reader, film 137), the Reels frame was 34% empty: notes carry values the series hold
         "notes": [{"i": k, "text": [f"{ys[k]}: {FR[ys[k]]:.1f} TWh"], "dx": dx, "dy": dy, "anchor": an, "tone": "ink", "series": 0}
                   for k, dx, dy, an in ((16, 0, -60, "center"), (10, 0, -60, "center"))],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3)},
         "facts": {"question": "q508", "france_net_twh": {str(y): FR[y] for y in ys}}})

    for k, v in IMP.items():
        check(f"france: imports 2025 {k} as route 1", v * 1e6, f[f"imports_2025_{k}"], tol=1e-6)
    NAME = {"france": "France", "norway": "Norway", "denmark": "Denmark", "belgium": "Belgium", "netherlands": "Netherlands"}
    ire = IMP["ireland_wales"] + IMP["ireland_northern_ireland"]
    bars = sorted(((NAME[k], v) for k, v in IMP.items() if k in NAME), key=lambda kv: -kv[1]) + [("Ireland", ire)]
    same("france: the links sum to the UK's imports in 2025", round(sum(v for _, v in bars), 4), round(f["imports_mwh_2025"] / 1e6, 4))
    same("france: France's cables the most, then Norway's", (bars[0][0], bars[1][0]), ("France", "Norway"))
    put({"id": "uklinks_bars", "kind": "bars",
         "title": "Electricity Britain took in over each of its undersea cables in 2025, by the country at the other end",
         "titleLines": 3,
         "source": ("Source: Department for Energy Security and Net Zero (Digest of UK Energy Statistics, table 5.13) via ERW (desnz_uk_interconnector_flows_annual). "
                    "The UK's imports over each interconnector in 2025, TWh. Ireland: the two cables, through Wales and through Northern Ireland, together."),
         "rows": [{"label": n, "value": round(v, 4), "display": f"{v:.1f}", "tone": "cardinal" if n == "France" else "ink", "tick": True, "name": n} for n, v in bars[::-1]],   # mended after the first stills: the figure ends on the last bar, so the largest (France) goes last
         "yMax": 25, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "TWh Britain took in in 2025\nover the cables to"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3, tickerIn=True)},
         "facts": {"question": "q508", "imports_twh_2025": dict(bars)}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    permits()
    france()
    with open(os.path.join(HERE, "specs_check_ab.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
