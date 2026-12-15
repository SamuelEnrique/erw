"""Chain 920 (session 25001, 15 December 2026): the post specs of Part J's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersJ.json. Nothing else is read.
Round Y8 kept one candidate, T1, the emergency oil reserve (q141). The reserve is one national figure in the table, so it has no map.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_j.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_j.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersJ.json"), encoding="utf-8"))["answers"]}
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


# ---- the emergency oil reserve (q141) ---------------------------------------------------------------------------------------
def reserve():
    f = F["q141"]
    wk = sorted((r["ts_utc"][:10], float(r["value"])) for r in rows("q141") if r["role"] == "all")
    check("reserve: 2,306 weeks", len(wk), 2306)
    d = [x for x, _ in wk]; v = [y / 1e3 for _, y in wk]          # million barrels
    same("reserve: the first week", d[0], "1982-08-20"); same("reserve: the last week", d[-1], "2026-12-04")
    lo = min(range(len(v)), key=lambda k: v[k]); hi = max(range(len(v)), key=lambda k: v[k])
    same("reserve: the lowest week is the last", lo, len(v) - 1); same("reserve: the lowest week", d[lo], f["low_week"])
    same("reserve: the fullest week", d[hi], f["peak_week"])
    check("reserve: now", round(v[-1] * 1e3, 3), round(f["now"], 3)); check("reserve: fullest", round(v[hi] * 1e3, 3), round(f["peak"], 3))
    check("reserve: 267 million", round(v[-1]), 267); check("reserve: 727 million", round(v[hi]), 727)
    check("reserve: the first week held more than now (270.5 million)", round(v[0], 1), 270.5)
    same("reserve: no other week at or under now", sum(1 for x in v if x <= v[-1]), 1)
    end20 = [x for x in wk if x[0] <= "2020-12-31"][-1]
    same("reserve: end of 2020 week", end20[0], "2020-12-25"); check("reserve: end of 2020", round(end20[1], 3), round(f["end20"], 3))
    y26 = [(x, y) for x, y in zip(d, v) if x >= "2026-01-01"]
    m26 = max(y26, key=lambda t: t[1])
    same("reserve: the most of 2026 first held in March", m26[0][:7], "2026-03")
    check("reserve: 415 million in March", round(m26[1]), 415)
    gone = m26[1] - v[-1]
    check("reserve: 148 million barrels gone since March", round(gone), 148); check("reserve: 36% of March's", round(gone / m26[1] * 100), 36)
    i95 = next(k for k, x in enumerate(d) if x >= "1995-01-01")
    src = ("Source: EIA, Weekly Petroleum Status Report, crude oil in the Strategic Petroleum Reserve at the end of each week, 20 August 1982 "
           "(the first week EIA reports) to 4 December 2026, via ERW (eia_petroleum_stocks_weekly).")
    put({"id": "spr_run", "kind": "run",
         "title": "America's emergency oil reserve is at its lowest since 1982",
         "titleLines": 3, "source": src, "x": [day_words(x) for x in d],
         "xTicks": [{"i": next(k for k, x in enumerate(d) if x >= f"{y}-01-01"), "label": str(y)} for y in (1990, 2000, 2010, 2020)],
         "runYMin": 0, "yMax": 800,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 200, "label": "200"}, {"v": 400, "label": "400"}, {"v": 600, "label": "600 million barrels"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(x, 3) for x in v]}],
         "notes": [{"i": hi, "series": 0, "text": ["fullest, January 2010:", f"{v[hi]:.0f} million"], "dy": -30, "tone": "ink"},
                   # the dashed line named in words above it, once the head has passed 1995 (a note at the last week never shows: it fades in after the head passes)
                   {"i": i95, "series": 0, "at": "plot", "px": 0.30, "py": round(1 - v[-1] / 800 - 0.02, 4), "anchor": "left",
                    "text": ["dashed: today's level, lower than", "every week since August 1982"], "tone": "cardinal"}],
         "ref": {"v": round(v[-1], 3), "label": ""},
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "million barrels of crude oil in the\nemergency reserve, week to"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2)},
         "facts": {"question": "q141"}})
    rows_ = [{"label": "January 2010", "value": round(v[hi], 3), "display": f"{v[hi]:.0f}", "tone": "ink", "tick": True, "name": "at its fullest, 1 January 2010"},
             {"label": "end of 2020", "value": round(end20[1] / 1e3, 3), "display": f"{end20[1] / 1e3:.0f}", "tone": "ink", "tick": True, "name": "the end of 2020"},
             {"label": "March 2026", "value": round(m26[1], 3), "display": f"{m26[1]:.0f}", "tone": "ink", "tick": True, "name": "March 2026, the most of this year"},
             {"label": "4 December 2026", "value": round(v[-1], 3), "display": f"{v[-1]:.0f}", "tone": "cardinal", "tick": True, "name": "4 December 2026, the least since 1982"}]
    put({"id": "spr_bars", "kind": "bars",
         "title": f"America's emergency oil reserve held {v[hi]:.0f} million barrels at its fullest, in 2010. This December: {v[-1]:.0f} million",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 800,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "million barrels of crude oil in the\nemergency reserve,"},
         # the readers' "why did it fall?" answered with the when, the one thing the table gives (round Y8)
         # on the March bar, reaching right: a note on the last bar never finishes fading in (it fades as the bars pass i + 0.6 to i + 1.6)
         "notes": [{"i": 2, "text": [f"{gone:.0f} million barrels", "drawn out since March"], "anchor": "left", "dx": 40, "dy": -80, "tone": "cardinal"}],
         # Reels: the figure stays above the plot; inside it, the tall 2010 and 2020 bars ran through its words (sheet of the first render)
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3)},
         "facts": {"question": "q141"}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    reserve()
    with open(os.path.join(HERE, "specs_check_j.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
