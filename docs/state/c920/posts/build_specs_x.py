"""Chain 920 (session 25001, 16 December 2026): the post specs of Part X's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersX.json. Nothing else is read.
Round Y22 kept three, all for the trade:
- X1: California's curtailment (q425); six pass-ons. Mended: "+51%" for "half as much again"; "the first full year held" for
  "since 2015"; the local (transmission) share; the April and May rise. Every year drawn over the same days, 1 January to 12 December.
- X2: the outlook to 2050 (q440); six pass-ons. Mended: "in none of its 11 cases" for "expect"; projections, no reference case.
- X3: the wait to connect (q431); three pass-ons (investors). Mended: "the most of any year held (1999 on)"; the wait includes building.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_x.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_x.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersX.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


# ---- X1: California's curtailment (q425) ----------------------------------------------------------------------------------------
def curtail():
    f = F["q425"]
    ytd = collections.defaultdict(float); full = collections.defaultdict(float); loc = 0.0; sysw = 0.0; mm = collections.defaultdict(float)
    for r in rows("q425"):
        p = r["role"]; x = float(r["value"])
        if p.endswith("_ytd"):
            ytd[int(p[1:5])] += x
        elif p[0] == "c" and p[1:].isdigit():
            full[int(p[1:])] += x
        elif p == "loc2026":
            loc += x
        elif p == "sys2026":
            sysw += x
        elif p.startswith("m20"):
            mm[p[1:]] += x
    ys = sorted(y for y in ytd if y >= 2015)
    for y in ys:
        if y < 2026:
            check(f"curtail: {y} full as route 1", full[y], f[f"mwh_{y}"], tol=1e-6)
    check("curtail: 2026 to 12 December as route 1", ytd[2026], f["mwh_2026_ytd"], tol=1e-6)
    check("curtail: 2025 to 12 December as route 1", ytd[2025], f["mwh_2025_ytd"], tol=1e-6)
    same("curtail: +51%, 5.7 and 3.7 billion kWh, more than any full year 2015 to 2025, the table's first full year 2015",
         (round((ytd[2026] / ytd[2025] - 1) * 100), round(ytd[2026] / 1e6, 1), round(ytd[2025] / 1e6, 1), ytd[2026] > max(full[y] for y in range(2015, 2026)), min(full)),
         (51, 5.7, 3.7, True, 2014))
    same("curtail: 2026 the most of every year's same days held", max(ys, key=lambda y: ytd[y]), 2026)
    same("curtail: local 82% of 2026, the parts sum to the total", (round(loc / (loc + sysw) * 100), round(loc + sysw), round(ytd[2026])), (82, round(ytd[2026]), round(ytd[2026])))
    same("curtail: April 1.46 against 0.74, May 1.45 against 0.45 (TWh)", tuple(round(mm[k] / 1e6, 2) for k in ("2026_04", "2025_04", "2026_05", "2025_05")), (1.46, 0.74, 1.45, 0.45))
    S.CHECKS.append(f"note curtail: 2014 begins in May ({full[2014] / 1e6:.2f} TWh), so it is not drawn; 2015 is the first full year held")
    src = ("Source: CAISO (production and curtailment data) via ERW (caiso_curtailment_daily). Solar and wind curtailed in CAISO's area, "
           "1 January to 12 December of each year. 2015 is the first full year held.")
    xs = [str(y) for y in ys]
    put({"id": "curtail_run", "kind": "run",
         "title": "Solar and wind power California's grid curtailed, 1 January to 12 December of each year, 2015 to 2026",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("2015", "2018", "2021", "2024", "2026")],
         "runYMin": 0, "yMax": 6, "yTicks": [{"v": 0, "label": "0"}, {"v": 2, "label": "2"}, {"v": 4, "label": "4"}, {"v": 6, "label": "6 bn kWh"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(ytd[y] / 1e6, 4) for y in ys]}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " bn kWh", "series": 0, "words": "curtailed, 1 January\nto 12 December"},
         "endWords": [f"+{(ytd[2026] / ytd[2025] - 1) * 100:.0f}% on the same days of 2025,", "the most of every year held"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q425", "mwh_1jan_12dec": {str(y): round(ytd[y], 3) for y in ys}, "local_share_2026_pct": round(loc / (loc + sysw) * 100, 3)}})
    bars = (("2025_04", "April 2025"), ("2026_04", "April 2026"), ("2025_05", "May 2025"), ("2026_05", "May 2026"))
    put({"id": "curtail_bars", "kind": "bars",
         "title": "Solar and wind power California's grid curtailed in April and May, 2025 against 2026",
         "titleLines": 3, "source": src.replace("1 January to 12 December of each year. 2015 is the first full year held.", "April and May of 2025 and 2026, when most of 2026's rise came."),
         "rows": [{"label": lab, "value": round(mm[k] / 1e6, 4), "display": f"{mm[k] / 1e6:.2f} bn kWh", "tone": "cardinal" if k.startswith("2026") else "ink", "tick": True, "name": lab} for k, lab in bars],
         "yMax": 1.6, "yTicks": [{"v": 0, "label": "0"}, {"v": 0.5, "label": "0.5"}, {"v": 1.0, "label": "1.0"}, {"v": 1.5, "label": "1.5 bn kWh"}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": " bn kWh", "series": 0, "words": "curtailed:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q425", "mwh": {k: round(mm[k], 3) for k, _ in bars}}})


# ---- X2: the outlook to 2050 (q440) ----------------------------------------------------------------------------------------------
def outlook():
    f = F["q440"]
    U = {}; names = {}
    for r in rows("q440"):
        p = r["role"]; c, y = p[:-4], p[-4:]
        U[(c, y)] = float(r["value"]); names[c] = r["label"].split("; ", 1)[1]
    cs = sorted({c for c, _ in U})
    ch = {c: (U[(c, "2050")] / U[(c, "2025")] - 1) * 100 for c in cs}
    for c in cs:
        check(f"outlook: {c} change as route 1", ch[c], f[f"change_{c}"], tol=1e-9)
    lo = min(cs, key=ch.get); hi = max(cs, key=ch.get)
    same("outlook: 11 cases, +27% to +51%, none double, the most High Electricity Demand, 2025 4.3 trillion kWh in every case",
         (len(cs), round(ch[lo]), round(ch[hi]), all(v < 100 for v in ch.values()), names[hi], {round(U[(c, "2025")] / 1e9, 1) for c in cs}),
         (11, 27, 51, True, "High Electricity Demand", {4.3}))
    src = ("Source: EIA (Annual Energy Outlook 2026, table 8) via ERW (eia_aeo_electricity). Total electricity use, 2050 against 2025, in each of the "
           "outlook's 11 cases. Projections, not data; EIA names no reference case.")
    order = sorted(cs, key=ch.get)
    put({"id": "aeo_bars", "kind": "bars",
         "title": "How much more electricity America uses in 2050 than in 2025, in each of the 11 cases of the government's 2026 outlook",
         "titleLines": 3, "source": src,
         "rows": [{"label": names[c], "value": round(ch[c], 3), "display": f"+{ch[c]:.0f}%", "tone": "cardinal" if c == hi else "ink", "tick": c in (lo, hi), "name": names[c]} for c in order],
         "yMax": 100, "yTicks": [{"v": 0, "label": "0"}, {"v": 50, "label": "+50%"}, {"v": 100, "label": "+100%: double"}],
         "ticker": {"prefix": "+", "decimals": 0, "suffix": "%", "series": 0, "words": "more electricity in 2050:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q440", "change_2050_over_2025_pct": {names[c]: round(ch[c], 3) for c in cs}}})
    put({"id": "aeo_scale", "kind": "bars",
         "title": "America's electricity use in 2025, and in 2050 in the lowest and highest of the government's 11 outlook cases, against double 2025",
         "titleLines": 3, "source": src.replace("in each of the outlook's 11 cases", "in its lowest and highest case; double 2025 drawn for scale"),
         "rows": [{"label": "2025", "value": round(U[(lo, "2025")] / 1e9, 4), "display": f"{U[(lo, '2025')] / 1e9:.1f} trillion kWh", "tone": "mark", "tick": True, "name": "2025"},
                  {"label": "2050, lowest case", "value": round(U[(lo, "2050")] / 1e9, 4), "display": f"{U[(lo, '2050')] / 1e9:.1f} trillion kWh", "tone": "ink", "tick": True, "name": names[lo]},
                  {"label": "2050, highest case", "value": round(U[(hi, "2050")] / 1e9, 4), "display": f"{U[(hi, '2050')] / 1e9:.1f} trillion kWh", "tone": "cardinal", "tick": True, "name": names[hi]},
                  {"label": "Double 2025", "value": round(2 * U[(lo, "2025")] / 1e9, 4), "display": f"{2 * U[(lo, '2025')] / 1e9:.1f} trillion kWh", "tone": "mark", "tick": True, "name": "Double 2025, for scale"}],
         "yMax": 10, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10 trillion kWh"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " trillion kWh", "series": 0, "words": "of electricity:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q440", "mwh": {"2025": U[(lo, "2025")], "2050_lowest": U[(lo, "2050")], "2050_highest": U[(hi, "2050")]}, "cases": [names[lo], names[hi]]}})


# ---- X3: the wait to connect (q431) ----------------------------------------------------------------------------------------------
def wait():
    f = F["q431"]
    M = {}; N = {}
    for r in rows("q431"):
        p = r["role"]; x = float(r["value"])
        if p.startswith("median_months") and p[13:].isdigit():
            M[int(p[13:])] = x
        elif p.startswith("projects") and p[8:].isdigit():
            N[int(p[8:])] = x
    ys = [y for y in sorted(M) if y >= 2000]
    for y in ys:
        check(f"wait: {y} as route 1", M[y], f[f"median_months_{y}"], tol=0)
    same("wait: 65, 38, 22 months; 2025 the most of every year held from 1999", (round(M[2025]), round(M[2015]), round(M[2008]), max(M, key=M.get), min(M)), (65, 38, 22, 2025, 1999))
    S.CHECKS.append(f"note wait: 1999 holds {N.get(1999, 0):.0f} project ({M[1999]} months) and is not drawn; 2000 holds {N[2000]:.0f}")
    src = ("Source: Berkeley Lab (Queued Up) via ERW (interconnection_durations_summary). Median months from an interconnection request to commercial "
           "operation, US, by the year the plant began operating. Finished plants only; the wait includes building.")
    xs = [str(y) for y in ys]
    put({"id": "wait_run", "kind": "run",
         "title": "How long America's new power plants waited from asking to connect to the grid to switching on, by the year they started, 2000 to 2025",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("2000", "2005", "2010", "2015", "2020", "2025")],
         "runYMin": 0, "yMax": 72, "yTicks": [{"v": 0, "label": "0"}, {"v": 24, "label": "2 years"}, {"v": 48, "label": "4"}, {"v": 72, "label": "6 years"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(M[y], 4) for y in ys]}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " months", "series": 0, "words": "median wait"},
         "endWords": [f"{M[2025]:.0f} months in 2025,", "the most of every year held"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q431", "median_months": {str(y): M[y] for y in ys}, "projects": {str(y): N[y] for y in ys}}})
    bars = (2008, 2015, 2025)
    put({"id": "wait_bars", "kind": "bars",
         "title": "How long America's new power plants waited from asking to connect to the grid to switching on: 2008, 2015 and 2025",
         "titleLines": 3, "source": src,
         "rows": [{"label": f"Started in {y}", "value": round(M[y], 3), "display": f"{M[y]:.0f} months", "tone": "cardinal" if y == 2025 else "ink", "tick": True,
                   "name": f"{N[y]:.0f} plants that started in {y}"} for y in bars],
         "yMax": 72, "yTicks": [{"v": 0, "label": "0"}, {"v": 24, "label": "2 years"}, {"v": 48, "label": "4"}, {"v": 72, "label": "6 years"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": " months", "series": 0, "words": "median wait:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q431", "median_months": {str(y): M[y] for y in bars}, "projects": {str(y): N[y] for y in bars}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    curtail(); outlook(); wait()
    with open(os.path.join(HERE, "specs_check_x.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
