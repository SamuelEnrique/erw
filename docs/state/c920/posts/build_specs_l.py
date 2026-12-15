"""Chain 920 (session 25001, 15 December 2026): the post specs of Part L's kept finding, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersL.json. Nothing else is read.
Round Y10 kept T8, homes' electricity bill (q183), mended: the bill's level and climb, not its race with gasoline
(the race turns on the start year). It is one national total, so it has no map.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_l.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_l.py
    exit 0 every spec written and every check equal; 1 a check differs (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersL.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


# ---- homes' electricity bill, January to July, every year from 2001 (q183) ---------------------------------------------------
def homebill():
    f = F["q183"]
    kwh, prc = {}, {}
    for r in rows("q183"):
        ro = r["role"]
        if ro.startswith("kwh_"):
            kwh[(ro[4:], r["label"])] = float(r["value"])
        elif ro.startswith("price_"):
            prc[(ro[6:], r["label"])] = float(r["value"])
    same("homebill: the same months for use and price", sorted(kwh), sorted(prc))
    yrs = sorted({y for y, _ in kwh})
    months = {y: sorted(m for yy, m in kwh if yy == y) for y in yrs}
    check("homebill: 26 years", len(yrs), 26); same("homebill: first year", yrs[0], "2001"); same("homebill: last year", yrs[-1], "2026")
    check("homebill: seven months each year", len({len(v) for v in months.values()}), 1); check("homebill: seven", len(months["2026"]), 7)
    same("homebill: January to July", [m[5:] for m in months["2026"]], ["01", "02", "03", "04", "05", "06", "07"])
    bill = {y: sum(kwh[(y, m)] * prc[(y, m)] for m in months[y]) for y in yrs}       # MWh times USD/MWh
    for y in ("2017", "2026"):
        check(f"homebill: {y} as route 1", bill[y], f[f"elec_usd_{y}"], tol=1.0)
    for y in range(2018, 2026):
        check(f"homebill: {y} as route 1", bill[str(y)], f[f"elec_usd_{y}"], tol=1.0)
    B = [bill[y] / 1e9 for y in yrs]
    check("homebill: 2026 $162 billion", round(B[-1]), 162); check("homebill: 2017 $102 billion", round(B[yrs.index("2017")]), 102)
    check("homebill: 2026 the most of the 26", int(max(B) == B[-1]), 1); check("homebill: rank as route 1", 1, f["elec_rank_2026"])
    rose = sum(1 for i in range(1, len(B)) if B[i] > B[i - 1])
    check("homebill: rose in 22 of 25 years", rose, 22); check("homebill: rises as route 1", rose, f["elec_rose_years_all"])
    up17 = (B[-1] / B[yrs.index("2017")] - 1) * 100
    check("homebill: +59% on 2017", round(up17), 59)
    b01 = B[0]
    use = {y: sum(kwh[(y, m)] for m in months[y]) for y in yrs}
    use_pct = (use["2026"] / use["2017"] - 1) * 100
    price_pct = (bill["2026"] / use["2026"] / (bill["2017"] / use["2017"]) - 1) * 100
    check("homebill: use since 2017 as route 1", use_pct, f["kwh_pct"], tol=1e-9); check("homebill: price since 2017 as route 1", price_pct, f["elec_price_pct"], tol=1e-9)
    check("homebill: use +12%", round(use_pct), 12); check("homebill: price +42%", round(price_pct), 42)
    check("homebill: 2001 $60 billion", round(b01), 60)
    src = ("Source: EIA, monthly retail sales of electricity (Form EIA-861M): residential sales times the residential average price, US, "
           "January to July of each year 2001 to 2026, via ERW (eia_retail_sales_monthly, eia_retail_electricity_prices). Dollars of each year.")
    put({"id": "homebill_run", "kind": "run",
         # first render: a four-line title touched the figure, and " billion" as a suffix wrapped the figure onto two lines
         "title": f"US homes paid ${B[-1]:.0f} billion for electricity from January to July, the most since at least 2001",
         "titleLines": 3, "source": src, "x": yrs,
         "xTicks": [{"i": i, "label": y} for i, y in enumerate(yrs) if int(y) % 5 == 0],
         "runYMin": 0, "yMax": 170,
         # the film check found 28% empty (limit 25%): the space over the line's start holds 2001 and 2017, both checked above
         "notes": [{"i": 0, "series": 0, "text": [f"2001: ${b01:.0f} billion"], "anchor": "left", "dx": 0, "dy": 50, "tone": "ink"},   # under the line: at -90 it sat under the $100 tick, at -32 the rising line crossed it; centred, the sheet showed it cut at the left edge
                   {"i": yrs.index("2017"), "series": 0, "text": [f"2017: ${B[yrs.index('2017')]:.0f} billion"], "dy": 55, "tone": "ink"}],
         "yTicks": [{"v": 0, "label": "0"}, {"v": 100, "label": "$100 billion"}, {"v": 150, "label": "$150"}],   # $50 sat on the line's start
         "series": [{"name": "", "tone": "cardinal", "values": [round(x, 3) for x in B]}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "billion paid by US homes\nfor electricity, January to July"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3)},
         "facts": {"question": "q183", "bill_bn": [round(x, 3) for x in B]}})
    i17 = yrs.index("2017")
    rows_ = [{"label": "2001", "value": round(b01, 3), "display": f"${b01:.0f}", "tone": "ink", "tick": True, "name": "2001"},
             {"label": "2017", "value": round(B[i17], 3), "display": f"${B[i17]:.0f}", "tone": "ink", "tick": True, "name": "2017"},
             {"label": "2026", "value": round(B[-1], 3), "display": f"${B[-1]:.0f}", "tone": "cardinal", "tick": True, "name": "2026"}]
    put({"id": "homebill_bars", "kind": "bars",
         "title": f"US homes paid ${B[-1]:.0f} billion for electricity from January to July 2026, {up17:.0f}% more than in 2017",
         "titleLines": 3, "source": src, "rows": rows_, "yMax": 170,
         "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "billion paid by US homes\nfor electricity, January to July of"},
         # the film check found 35% empty: the space over the short 2001 bar holds the climb, checked above (22 of 25)
         # then 26%: the space over the 2017 bar holds the split readers of round Y10 asked for (use against price), checked above
         "notes": [{"i": 0, "text": ["it rose in", f"{rose} of the {len(B) - 1}", "years after 2001"], "dy": -110, "tone": "ink"},
                   {"i": 1, "text": ["since 2017:", f"use +{use_pct:.0f}%,", f"average price +{price_pct:.0f}%"], "dy": -110, "tone": "ink"}],
         # Reels: the long words ran onto the tall 2026 bar on the sheet; narrow words, as in Part K
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.4, tickerIn=True,
                               ticker={"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "billion paid by\nUS homes for\nelectricity, Jan.\nto July of"},
                               notes=[])},   # the narrow words reach down to the note over 2001 (sheet): no note on Reels, as in Part K
         "facts": {"question": "q183"}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    homebill()
    with open(os.path.join(HERE, "specs_check_l.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
