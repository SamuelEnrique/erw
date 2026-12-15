"""Chain 920 (session 25001, 15 December 2026): the post specs of Part K's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersK.json. Nothing else is read.
Round Y9 kept T1, wind and solar against nuclear (q176), for the trade. It is one national comparison, so it has no map.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_k.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_k.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersK.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def day_words(d):
    return f"{int(d[8:10])} {MON[int(d[5:7]) - 1]} {d[:4]}"


# ---- wind and solar against nuclear, January to September (q176) ---------------------------------------------------------
def windsun():
    f = F["q176"]
    ws, nu = {}, {}
    for r in rows("q176"):
        if r["role"].startswith("ws_"):
            ws[r["role"][3:]] = ws.get(r["role"][3:], 0.0) + float(r["value"])
        elif r["role"].startswith("n_"):
            nu[r["role"][2:]] = nu.get(r["role"][2:], 0.0) + float(r["value"])
    yrs = sorted(ws)
    check("windsun: 26 years", len(yrs), 26); same("windsun: first year", yrs[0], "2001"); same("windsun: last year", yrs[-1], "2026")
    same("windsun: same years for nuclear", sorted(nu), yrs)
    for y in yrs:
        check(f"windsun: {y} wind and solar as route 1", round(ws[y], 2), round(f[f"ws_{y}"], 2))
        check(f"windsun: {y} nuclear as route 1", round(nu[y], 2), round(f[f"n_{y}"], 2))
    above = [y for y in yrs if ws[y] > nu[y]]
    same("windsun: the only year above", above, ["2026"]); same("windsun: the years above as route 1", ",".join(above), f["years_above"])
    W = [ws[y] / 1e6 for y in yrs]; N = [nu[y] / 1e6 for y in yrs]       # million MWh = billion kWh
    check("windsun: 2026 wind and solar 655 billion kWh", round(W[-1]), 655); check("windsun: 2026 nuclear 596 billion kWh", round(N[-1]), 596)
    check("windsun: 2026 10% above nuclear", round((W[-1] / N[-1] - 1) * 100), 10); check("windsun: 2025 2% short", round((W[-2] / N[-2] - 1) * 100), -2)
    check("windsun: 2026 as route 1 (WS26)", round(ws["2026"], 2), round(f["WS26"], 2))
    i16, i21 = yrs.index("2016"), yrs.index("2021")
    check("windsun: 2016 a third of nuclear", round(W[i16] / N[i16] * 100), 32)
    src = ("Source: EIA, electricity data (EIA-923), net generation, US, all sectors: wind and utility-scale solar (rooftop solar not counted) against nuclear, "
           "January to September of each year 2001 to 2026, via ERW (eia_state_generation_monthly).")
    put({"id": "windsun_run", "kind": "run",
         "title": "For the first time since at least 2001, US wind and solar farms out-made nuclear plants",
         "titleLines": 3, "source": src, "x": yrs,
         "xTicks": [{"i": i, "label": y} for i, y in enumerate(yrs) if int(y) % 5 == 0],
         "runYMin": 0, "yMax": 800,
         # film 64's reader: the "600 billion kWh" tick label sat on the nuclear line (about 600 every year); the unit moves to 400
         "yTicks": [{"v": 0, "label": "0"}, {"v": 200, "label": "200"}, {"v": 400, "label": "400 billion kWh"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(x, 3) for x in W]},
                    {"name": "", "tone": "mark", "values": [round(x, 3) for x in N]}],
         "notes": [{"i": yrs.index("2012"), "series": 0, "text": ["wind and solar farms"], "dy": -75, "tone": "cardinal"},
                   {"i": yrs.index("2008"), "series": 1, "text": ["nuclear plants"], "dy": -30, "tone": "ink"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "billion kWh from wind and solar farms,\nJanuary to September"},
         "endWords": ["2026: 10% more", "than nuclear"], "endAt": {"px": 0.70, "py": 0.0},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2)},
         "facts": {"question": "q176"}})
    rows_ = [{"label": "nuclear 2026", "value": round(N[-1], 3), "display": f"{N[-1]:.0f}", "tone": "ink", "tick": True, "name": "nuclear plants"},
             {"label": "wind, solar 2016", "value": round(W[i16], 3), "display": f"{W[i16]:.0f}", "tone": "ink", "tick": True, "name": "wind and solar farms"},
             {"label": "wind, solar 2026", "value": round(W[-1], 3), "display": f"{W[-1]:.0f}", "tone": "cardinal", "tick": True, "name": "wind and solar farms"}]
    check("windsun: 2021 wind and solar below nuclear", int(W[i21] < N[-1]), 1)
    # Reels took fourteen renders. Three bars with the figure above the plot stayed 26 to 28% empty; mends that passed the check put the title
    # or the figure's words on a bar (read on the sheets); bars for every year, or every five years, were emptier (26 to 33%).
    # What passes and reads clean: the figure inside the plot, narrow, over the short 2016 bar moved to the first slot
    # ("September by" and "wind, solar" still touched the nuclear bar on the fifteenth render's sheet,
    # the full stop of "made in Jan." on the sixteenth).
    ig_rows = [dict(rows_[1], name="wind, sun"), dict(rows_[0], name="nuclear"), dict(rows_[2], name="wind, sun")]
    put({"id": "windsun_bars", "kind": "bars",
         "title": f"In 2026 to September, US wind and solar farms made {W[-1]:.0f} billion kWh. Nuclear plants: {N[-1]:.0f} billion",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 700,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "billion kWh made from\nJanuary to September by"},
         # the empty space over the short 2016 bar holds the comparison checked above (32%)
         "notes": [{"i": 1, "text": ["in 2016,", "about a third", "of nuclear's"], "dy": -110, "tone": "ink"}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.4, tickerIn=True, rows=ig_rows, notes=[],
                               ticker={"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "billion kWh\nmade Jan.\nto Sept. by"})},
         "facts": {"question": "q176"}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    windsun()
    with open(os.path.join(HERE, "specs_check_k.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(c for c in S.CHECKS if c.startswith("DIFF")))
    if S.FAIL:
        print("DIFF:", S.FAIL)
        return 1
    os.makedirs(S.OUT, exist_ok=True)
    for k, s in S.SPECS.items():
        txt = json.dumps(s, ensure_ascii=False, indent=1)
        assert chr(0x2014) not in txt, k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
