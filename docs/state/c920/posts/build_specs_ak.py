"""Chain 920 (session 25001, 16 December 2026): the post specs of round Y35's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersAK.json. Nothing else is read.
Round Y35 kept two, both for the trade (round_y35.md):
- Y20 (q684): Canada sold the US hardly any power on balance last winter, the least of the 18 winters held.
- Y21 (q688): last January paid a modelled Texas battery 27% of its January to October, the leanest of nine years.
Every superlative a spec says is checked against the whole table it comes from (round Y20's lesson).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_ak.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_ak.py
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
for nm_ in ("answersAK.json",):
    J.update({a["id"]: a for a in json.load(open(os.path.join(S.ANS, nm_), encoding="utf-8"))["answers"]})
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def winter(y):
    """The winter named by the year of its January, as the axis says it: 2009 is 2008-09."""
    return f"{y - 1}-{str(y)[2:]}"


# ---- Y20: Canada's net sales to the US each winter (q684) -----------------------------------------------------------------------
def canada():
    f = F["q684"]
    E = collections.Counter(); I = collections.Counter(); N = collections.Counter()
    for r in rows("q684"):
        lb = r["role"]
        if lb[:5] in ("exp_w", "imp_w") and len(lb) == 9 and lb[5:].isdigit():   # exp_w2009; not exp_w26, the newest winter's own role
            y = int(lb[5:])
            (E if lb.startswith("exp") else I)[y] += float(r["value"])
            N[(lb[:3], y)] += 1
    ys = sorted(E)
    same("canwin: winters held whole, 2008-09 to 2025-26, three months each way", (ys[0], ys[-1], len(ys), set(N.values())), (2009, 2026, 18, {3}))
    NET = {y: E[y] - I[y] for y in ys}
    for y in ys:
        check(f"canwin: {y} net as route 1", NET[y], f[f"net_w{y}"], tol=1e-6)
    avg = 3 * (f["exp_winter_mean"] - f["imp_winter_mean"])
    order = sorted(ys, key=NET.get)
    same("canwin: said: 9.1 delivered, 7.7 bought back, 1.4 net in 2025-26; the least of 18; 2023-24 next least at 2.3; 2024-25 6.5; "
         "the average winter of 2016 to 2025 about 10.5 (three times the mean winter month, 30 months); 2016-17 the most, 16.5",
         (round(E[2026] / 1e6, 1), round(I[2026] / 1e6, 1), round(NET[2026] / 1e6, 1), order[0], len(ys), order[1], round(NET[2024] / 1e6, 1),
          round(NET[2025] / 1e6, 1), round(avg / 1e6, 1), f["exp_winter_months"], order[-1], round(NET[order[-1]] / 1e6, 1)),
         (9.1, 7.7, 1.4, 2026, 18, 2024, 2.3, 6.5, 10.5, 30, 2017, 16.5))
    S.CHECKS.append("note canwin: net TWh " + str({winter(y): round(NET[y] / 1e6, 2) for y in ys}))
    src = ("Source: Statistics Canada (table 25-10-0016-01) via ERW (statcan_electricity_trade_monthly). Canada's deliveries of electricity to the US "
           "and its purchased receipts from it, December to February of each winter.")
    ticks = (2009, 2014, 2019, 2026)
    put({"id": "canwin_bars", "kind": "bars",
         "title": "Canada's electricity sold to the US less what it bought back, each winter, 2008-09 to 2025-26",
         "titleLines": 3, "source": src + " Sold less bought, TWh. The average winter: three times the mean winter month of 2016 to 2025.",
         "rows": [{"label": winter(y), "value": round(NET[y] / 1e6, 4), "display": f"{NET[y] / 1e6:.1f}" if y in (2017, 2024, 2026) else "",
                   "tone": "cardinal" if y == 2026 else "ink", "tick": y in ticks, "name": f"winter {winter(y)}"} for y in ys],
         # 14:33 stills: a reference line at the average crossed the bars and its words sat on them; the average goes in the note
         "yMax": 19, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15 TWh"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " TWh", "series": 0, "words": "sold to the US on balance,\nDecember to February:"},
         "notes": [{"i": len(ys) - 1, "dx": 24, "dy": -330, "tone": "cardinal", "series": 0, "anchor": "right",
                    "text": ["The least of 18 winters.", "Average winter of", f"2016 to 2025: {avg / 1e6:.1f}"]}],
         "frames": 300,
         # 14:36 stills: the 4:5 plot is taller, so the note needs a larger lift to clear the bars
         "shapes": {"ig": dict(REELS["ig"], titleLines=4), "x": SQ,
                    "p45": {"notes": [{"i": len(ys) - 1, "dx": 24, "dy": -530, "tone": "cardinal", "series": 0, "anchor": "right",
                                       "text": ["The least of 18 winters.", "Average winter of", f"2016 to 2025: {avg / 1e6:.1f}"]}]}},
         "facts": {"question": "q684", "net_mwh": {winter(y): NET[y] for y in ys}, "average_winter_mwh": avg}})
    put({"id": "canwin_run", "kind": "run",
         "title": "Canada's electricity sold to the US and bought back from it, each winter, 2008-09 to 2025-26",
         "titleLines": 3, "source": src + " TWh.",
         "x": [winter(y) for y in ys], "xTicks": [{"i": i, "label": winter(y)} for i, y in enumerate(ys) if y in ticks],
         "runYMin": 0, "yMax": 20, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "5"}, {"v": 10, "label": "10"}, {"v": 15, "label": "15"}, {"v": 20, "label": "20 TWh"}],   # film 170's reader: the line climbed past the top labelled tick
         "series": [{"name": "Sold to the US", "tone": "cardinal", "values": [round(E[y] / 1e6, 4) for y in ys], "nameV": round(E[2009] / 1e6 + 4, 1)},
                    {"name": "Bought back", "tone": "mark", "values": [round(I[y] / 1e6, 4) for y in ys], "nameV": round(I[2009] / 1e6 - 1, 1)}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": " TWh", "series": 0, "words": "sold to the US, December\nto February of the winter"},   # film 170's reader: "winter" was not defined
         "endWords": ["2025-26: 9.1 sold,", "7.7 bought back"],
         "endAt": {"px": 0.98, "py": 0.04},
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4), "x": SQ},
         "facts": {"question": "q684", "delivered_mwh": {winter(y): E[y] for y in ys}, "bought_mwh": {winter(y): I[y] for y in ys}}})
    same("canwin_run: yMax above every winter's deliveries", 20 > max(E.values()) / 1e6, True)


# ---- Y21: a modelled Texas battery, each month of 2026 and each year's January to October (q688) ---------------------------------
def battery():
    f = F["q688"]
    M = {}; JO = collections.Counter(); JN = collections.Counter()
    for r in rows("q688"):
        lb = r["role"]
        if lb == "dayahead_t":
            M[r["label"]] = float(r["value"])
        elif lb.startswith("jo"):
            JO[int(lb[2:])] += float(r["value"]); JN[int(lb[2:])] += 1
    ms = sorted(M)
    same("batjan: the months of 2026 held, January to October", (ms[0], ms[-1], len(ms)), ("2026-01", "2026-10", 10))
    tot = sum(M.values())
    check("batjan: January to October as route 1", tot, f["dayahead_year_usd_per_mw"], tol=1e-6)
    same("batjan: said: $11,330 in January, the top month; 27% of $41,330; $7,001 from reserves",
         (round(M["2026-01"]), max(M, key=M.get), round(100 * M["2026-01"] / tot), round(tot), round(f["dayahead_top_ancillary"])),
         (11330, "2026-01", 27, 41330, 7001))
    ys = sorted(JO)
    same("batrev: years held whole, 2018 to 2026, ten months each", (ys[0], ys[-1], set(JN.values())), (2018, 2026, {10}))
    for y in ys:
        check(f"batrev: {y} as route 1", JO[y], f[f"dayahead_janoct_{y}"], tol=1e-6)
    lo = min(ys, key=JO.get)
    early = [JO[y] for y in (2018, 2019, 2020)]
    same("batrev: said: 2026 the least of nine years; 2025 $46,887; 2024 $98,015; 2023 $403,871 (2026 90% below); 2022 $255,778; "
         "2018 to 2020 $133,577 to $292,019; 2021 $3.3 million",
         (lo, len(ys), round(JO[2025]), round(JO[2024]), round(JO[2023]), round(100 * (1 - JO[2026] / JO[2023])), round(JO[2022]),
          round(min(early)), round(max(early)), round(JO[2021] / 1e6, 1)),
         (2026, 9, 46887, 98015, 403871, 90, 255778, 133577, 292019, 3.3))
    S.CHECKS.append("note batrev: " + str({y: round(JO[y]) for y in ys}))
    # 14:36 stills: batrev's source ran off the foot of the square; shortened for both
    src = ("Source: the ERW's battery revenue model (battery_stack_monthly), from ERCOT's day-ahead prices. A 2-hour battery at ERCOT's "
           "hub average on the day-ahead schedule, $ a MW of power; not what any battery earned.")
    MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"]
    put({"id": "batjan_bars", "kind": "bars",
         "title": "What a 2-hour battery in Texas would have earned each month of 2026, January to October",
         "titleLines": 3, "source": src,
         "rows": [{"label": MON[i], "value": round(M[m], 4), "display": f"${M[m]:,.0f}" if i in (0, 9) else "",
                   "tone": "cardinal" if i == 0 else "ink", "tick": True, "name": MON[i] + " 2026"} for i, m in enumerate(ms)],
         "yMax": 12500, "yTicks": [{"v": 0, "label": "0"}, {"v": 4000, "label": "4,000"}, {"v": 8000, "label": "8,000"}, {"v": 12000, "label": "$12,000"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a MW of power,\nday-ahead schedule:"},
         "holdRow": 0,   # once the sweep ends the figure names January, the point (14:38 stills: it ended on October)
         "notes": [{"i": 0, "dx": 70, "dy": 40, "tone": "cardinal", "series": 0, "anchor": "left",
                    "text": ["January: 27% of", "January to October"]}],
         "frames": 300,
         # 14:37 film: 28% empty at 1.08, the upper right over the low months; the note moves there with the reserves' part
         "shapes": {"ig": dict(REELS["ig"], titleLines=4), "x": {"scale": 1.15, "notes": [
             {"i": 6, "dx": 0, "dy": -170, "tone": "cardinal", "series": 0,
              "text": ["January: 27% of", "January to October,", f"${f['dayahead_top_ancillary']:,.0f} of it from reserves"]}]}},
         "facts": {"question": "q688", "usd_per_mw": M}})
    ry = [y for y in ys if y >= 2022]
    put({"id": "batrev_bars", "kind": "bars",
         "title": "What a 2-hour battery in Texas would have earned from January to October, 2022 to 2026",
         "titleLines": 3,
         "source": src + " 2018 to 2020: $133,577 to $292,019; 2021: $3.3 million (February's storm).",
         "rows": [{"label": str(y), "value": round(JO[y], 4), "display": f"${JO[y]:,.0f}",
                   "tone": "cardinal" if y == 2026 else "ink", "tick": True, "name": str(y)} for y in ry],
         "yMax": 420000, "yTicks": [{"v": 0, "label": "0"}, {"v": 100000, "label": "100,000"}, {"v": 200000, "label": "200,000"},
                                    {"v": 300000, "label": "300,000"}, {"v": 400000, "label": "$400,000"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a MW of power,\nJanuary to October"},
         "notes": [{"i": len(ry) - 1, "dx": 0, "dy": -60, "tone": "cardinal", "series": 0, "anchor": "right",
                    "text": ["The least of", "nine years held"]}],
         "frames": 300,
         # 14:37 film: 27% empty at 1.08; the note says how far below 2023 (checked above: 90%)
         "shapes": {"ig": dict(REELS["ig"], titleLines=4), "x": {"scale": 1.15, "notes": [
             {"i": len(ry) - 1, "dx": 0, "dy": -60, "tone": "cardinal", "series": 0, "anchor": "right",
              "text": ["The least of", "nine years held,", f"{100 * (1 - JO[2026] / JO[2023]):.0f}% below 2023"]}]}},
         "facts": {"question": "q688", "janoct_usd_per_mw": {str(y): JO[y] for y in ys}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    canada(); battery()
    with open(os.path.join(HERE, "specs_check_ak.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
