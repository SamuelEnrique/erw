"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y25's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAA.json. Nothing else is read.
Round Y25 kept one, for the trade:
- Y5: the Permian's share of the country's crude (q484): 49% in January to July 2026, 22% in 2016, higher every year since
  2015. No reader named a fault.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_aa.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_aa.py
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
for nm_ in ("answersAA.json",):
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


# ---- Y5: the Permian's share of the country's crude (q484) ----------------------------------------------------------------------
def permian():
    f = F["q484"]
    P_ = collections.defaultdict(float); U_ = collections.defaultdict(float); ST = collections.defaultdict(list)
    for r in rows("q484"):
        ro = r["role"]
        if ro.startswith("yrp_"):
            P_[int(ro[4:])] += float(r["value"])
        elif ro.startswith("yru_"):
            U_[int(ro[4:])] += float(r["value"])
        elif ro.startswith("st16_") or ro.startswith("st26_"):
            ST[ro].append(float(r["value"]))
    ys = list(range(2015, 2027))
    sh = {y: P_[y] / U_[y] * 100 for y in ys}
    for y in ys:
        check(f"permian: share {y} as route 1", sh[y], f[f"yr_share_pct_{y}"], tol=1e-6)
    same("permian: 49% and 6.7 million barrels a day in 2026; 22% in 2016; 20% in 2015; seven months; higher every year",
         (round(sh[2026]), round(f["permian_kbd_2026"] / 1e3, 1), round(sh[2016]), round(sh[2015]), f["months_2026"], all(sh[y] > sh[y - 1] for y in ys[1:])),
         (49, 6.7, 22, 20, 7, True))
    src = ("Source: EIA, Short-Term Energy Outlook (crude oil by basin) and Petroleum Supply Monthly (field production of crude oil, and by state), via ERW "
           "(eia_basin_production_monthly, eia_petroleum_snd_monthly, eia_crude_production_state_monthly). January to July of each year, barrels a day. "
           "The basin series is EIA's estimate.")
    put({"id": "permian_run", "kind": "run",
         "title": "Share of US crude oil from the Permian basin (Texas, New Mexico), January to July, 2015 to 2026",
         "titleLines": 3, "source": src,
         "x": [str(y) for y in ys], "xTicks": [{"i": i, "label": str(y)} for i, y in enumerate(ys) if y in (2015, 2018, 2021, 2024, 2026)],
         "runYMin": 0, "yMax": 50, "yTicks": [{"v": 0, "label": "0"}, {"v": 25, "label": "25"}, {"v": 50, "label": "50%"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(sh[y], 4) for y in ys]}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of US crude oil,\nJanuary to July"},
         "endWords": ["Higher every year,", f"{sh[2016]:.0f}% in 2016"],
         "endAt": {"px": 0.97, "py": 0.6},
         "notes": [{"i": 1, "text": [f"2016: {sh[2016]:.0f}%"], "dx": -10, "dy": -60, "anchor": "left", "tone": "ink", "series": 0},
                   {"i": 6, "text": [f"2021: {sh[2021]:.0f}%"], "dx": 0, "dy": -60, "anchor": "center", "tone": "ink", "series": 0}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q484", "share_pct": {str(y): sh[y] for y in ys}, "permian_kbd_2026": f["permian_kbd_2026"]}})

    # the states, from the same months: change 2016 to 2026, and 2026 itself
    a16 = {ro[5:]: sum(v) / len(v) for ro, v in ST.items() if ro.startswith("st16_")}
    a26 = {ro[5:]: sum(v) / len(v) for ro, v in ST.items() if ro.startswith("st26_")}
    for s_ in a26:
        check(f"permian: {s_} 2026 as route 1", a26[s_], f[f"st_kbd_2026_{s_}"], tol=1e-6)
        check(f"permian: {s_} 2016 as route 1", a16[s_], f[f"st_kbd_2016_{s_}"], tol=1e-6)
    ch = {s_: a26[s_] - a16[s_] for s_ in a26}
    od_c = sorted(ch, key=lambda s_: -ch[s_]); od_a = sorted(ch, key=lambda s_: (-abs(ch[s_]), -ch[s_], s_)); od_l = sorted(a26, key=lambda s_: -a26[s_])
    same("permian: Texas and New Mexico gained the most, and produce the most (of every state held)", (od_c[0], od_c[1], od_l[0], od_l[1]), ("TX", "NM", "TX", "NM"))
    same("permian: no state left out for a missing month", f["states_left_out"], 0.0)
    off = [s_ for s_ in a26 if s_ not in GRID]
    same("permian: every state held is on the grid", off, [])
    n_fell = sum(1 for s_ in ch if ch[s_] < 0)
    S.CHECKS.append(f"note permian: change TX {ch['TX']:+.0f}, NM {ch['NM']:+.0f}, then {od_c[2]} {ch[od_c[2]]:+.0f}; {n_fell} of {len(ch)} states fell; "
                    f"2026 TX {a26['TX']:.0f}, NM {a26['NM']:.0f}, {od_l[2]} {a26[od_l[2]]:.0f}")
    us_ch = f["us_kbd_2026"] - f["us_kbd_2016"]
    src_m = src + " States only: the federal offshore areas are not drawn. Grey: none reported."
    put({"id": "permian_map", "kind": "tiles",
         "title": "Change in crude oil output by state, January to July, 2016 to 2026: Texas and New Mexico led",
         "titleLines": 3, "source": src_m,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "thousand barrels a day, 2026 against 2016"},
         "cols": 11, "rowsN": 8, "tileMax": 500.0,
         # first-five readers (films 134, 136): the headline spent seconds on +0 states; tiles now run by the size of the change, either way
         "tiles": [{"code": s_, "name": GRID[s_][2], "col": GRID[s_][0], "row": GRID[s_][1], "value": round(ch[s_], 4), "display": sgn(ch[s_])} for s_ in od_a],
         "missing": [{"code": s_, "col": GRID[s_][0], "row": GRID[s_][1]} for s_ in GRID if s_ not in ch],
         "summary": {"display": sgn(us_ch), "name": "US with offshore"},   # mended after the second stills: a shorter name keeps the words clear of the tiles
         "legend": {"fall": "less", "rise": "more, thousand barrels a day: palest +0, darkest +500 and over. Grey: none reported"},
         "fallScale": True,
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q484", "change_kbd": ch, "us_change_kbd": us_ch}})
    put({"id": "permian_level_map", "kind": "tiles",
         "title": "Crude oil each state produced, January to July 2026: Texas and New Mexico the most",
         "titleLines": 3, "source": src_m,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "thousand barrels a day, January to July 2026"},
         "cols": 11, "rowsN": 8, "tileMax": 1000.0,
         "tiles": [{"code": s_, "name": GRID[s_][2], "col": GRID[s_][0], "row": GRID[s_][1], "value": round(a26[s_], 4), "display": f"{a26[s_]:,.0f}"} for s_ in od_l],
         "missing": [{"code": s_, "col": GRID[s_][0], "row": GRID[s_][1]} for s_ in GRID if s_ not in a26],
         "summary": {"display": f"{f['us_kbd_2026']:,.0f}", "name": "US with offshore"},   # mended after the second stills: a shorter name keeps the words clear of the tiles
         "legend": {"fall": "", "rise": "thousand barrels a day: lightest 0, darkest 1,000 and over. Grey: none reported"},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q484", "kbd_2026": a26, "us_kbd_2026": f["us_kbd_2026"]}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    permian()
    with open(os.path.join(HERE, "specs_check_aa.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
