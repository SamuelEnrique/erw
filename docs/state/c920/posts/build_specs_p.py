"""Chain 920 (session 25001, 16 December 2026): the post specs of Part P's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersP.json. Nothing else is read.
Round Y14 kept:
- P1, T1: the months a home's electricity bill passed $200 (q267), mended as months, same months against same months, the average month beside them.
- P2, T8: the states that make most of their electricity from gas (q276), mended as the electricity made in the state, with the gas burned beside it (q275).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_p.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_p.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersP.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID
MON, MONTH = S.MON, S.MONTH


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def tile(s, value, display):
    return {"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


# ---- P1: a home's monthly electricity bill, 2025 and 2026 (q267) ---------------------------------------------------------
def bills():
    f = F["q267"]
    v = defaultdict(dict)
    for r in rows("q267"):
        k, st, m = r["role"].split("_")
        v[(st, m)][k] = float(r["value"])
    bill = {key: d["s"] / d["c"] * d["p"] for key, d in v.items()}   # MWh an account times USD/MWh
    for key, b in bill.items():
        check(f"bills: {key[0]} {key[1]} as route 1", b, f[f"bill_{key[0]}_{key[1]}"], tol=1e-9)
    m25 = [f"2025-{i:02d}" for i in range(1, 13)]
    m26 = sorted(m for (s, m) in bill if s == "US" and m[:4] == "2026")
    same("bills: 2026 to September", len(m26), 9)
    months = m25 + m26
    us = [bill[("US", m)] for m in months]
    check("bills: US July 2025 $202", round(bill[("US", "2025-07")]), 202); check("bills: US July 2026 $212", round(bill[("US", "2026-07")]), 212)
    check("bills: US August 2026 $209", round(bill[("US", "2026-08")]), 209)
    avg25 = sum(bill[("US", m)] for m in m25) / 12
    avg26 = sum(bill[("US", m)] for m in m26) / len(m26); avg25s = sum(bill[("US", m)] for m in m25[:len(m26)]) / len(m26)
    check("bills: the 2025 average month $151", round(avg25), 151); check("bills: Jan to Sep average month 2025 $155", round(avg25s), 155); check("bills: Jan to Sep 2026 $168", round(avg26), 168)
    j25 = sorted(s for s in GRID if any(bill.get((s, m), 0) > 200 for m in m25[:9])); j26 = sorted(s for s in GRID if any(bill.get((s, m), 0) > 200 for m in m26))
    same("bills: January to September 2025, 25 states", (len(j25), "DC" in j25), (25, False)); same("bills: January to September 2026, 34 states and DC", (len(j26), "DC" in j26), (35, True))
    over = [m for m in months if bill[("US", m)] > 200]
    same("bills: US months over $200", over, ["2025-07", "2026-07", "2026-08"])
    lo = min(m25, key=lambda m: bill[("US", m)]); same("bills: 2025's lowest month April", lo, "2025-04"); check("bills: April 2025 $116", round(bill[("US", lo)]), 116)
    src = ("Source: EIA, monthly retail sales of electricity (Form EIA-861M), residential sector, via ERW (eia_retail_sales_monthly, eia_retail_electricity_prices). "
           "A month's bill: the month's sales over its accounts, times its average price. Electricity only, not gas. Not adjusted for inflation.")
    xs = [f"{MON[int(m[5:]) - 1]} {m[:4]}" for m in months]
    put({"id": "mbill_run", "kind": "run",
         "title": "What the average American home paid for electricity each month, January 2025 to September 2026",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("Jan 2025", "Jul 2025", "Jan 2026", "Jul 2026")],
         "runYMin": 80, "yMax": 230, "yTicks": [{"v": 100, "label": "$100"}, {"v": 200, "label": "$200"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(x, 2) for x in us]}],
         "notes": [{"i": months.index("2025-07"), "series": 0, "text": [f"July 2025: ${bill[('US', '2025-07')]:.0f}"], "anchor": "left", "dx": 24, "dy": -30, "tone": "ink"},
                   {"i": months.index("2025-04"), "series": 0, "text": ["April 2025:", f"${bill[('US', '2025-04')]:.0f}"], "anchor": "center", "dy": 62, "tone": "ink"},
                   {"i": months.index("2026-07"), "series": 0, "text": ["July 2026:", f"${bill[('US', '2026-07')]:.0f}"], "anchor": "center", "dy": -64, "tone": "ink"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "the average American home's\nelectricity bill in"},
         "endWords": [f"January to September, the average month:", f"${avg25s:.0f} in 2025, ${avg26:.0f} in 2026"],
         "endAt": {"px": 0.97, "py": 0.80},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2)},
         "facts": {"question": "q267", "us_bill": dict(zip(months, [round(x, 3) for x in us])), "avg_month_2025": round(avg25, 3),
                   "avg_month_2026_jan_sep": round(avg26, 3), "avg_month_2025_jan_sep": round(avg25s, 3)}})
    S.CHECKS.append(f"note bills: average month January to September, 2025 ${avg25s:.2f}, 2026 ${avg26:.2f}")

    # the map: three measures proposed, two drawn
    sts = sorted(s for s in GRID if all((s, m) in bill for m in m25))
    same("bills map: 50 states and DC", len(sts), 51)
    nover = {s: sum(1 for m in m25 if bill[(s, m)] > 200) for s in sts}
    top = {s: max(bill[(s, m)] for m in m25) for s in sts}
    avg = {s: sum(bill[(s, m)] for m in m25) / 12 for s in sts}
    same("bills map: states with a month over $200", sorted(s for s in sts if nover[s]), sorted(f["states_over200_2025"].split(",")))
    same("bills map: 25 states", sum(1 for s in sts if nover[s]), 25); same("bills map: DC not among them", nover["DC"], 0)
    same("bills map: months over $200 as route 1", sum(nover.values()), f["months_over200_2025"])
    hi_n = max(sts, key=lambda s: nover[s]); same("bills map: Hawaii, 8 months", (hi_n, nover[hi_n]), ("HI", 8))
    same("bills map: Connecticut 7", nover["CT"], 7)
    t1 = max(sts, key=lambda s: top[s]); same("bills map: New Jersey highest", t1, "NJ"); check("bills map: $288", round(top[t1]), 288)
    above_avg = sorted(s for s in sts if avg[s] > 200)
    S.CHECKS.append(f"note bills map: measure 3, the year's average month over $200: {above_avg} (two states: too few to carry a map); "
                    f"measure 1 months over $200 (0 to 12) and measure 2 the dearest month are drawn")
    od = sorted(sts, key=lambda s: (-nover[s], s))
    put({"id": "mbill_map", "kind": "tiles",
         "title": "Months of 2025 in which each state's average home paid more than $200 for electricity",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "months of 2025 a state's average\nhome's electricity bill passed $200"},
         "cols": 11, "rowsN": 8, "tileMax": 8.0,
         "tiles": [tile(s, nover[s], f"{nover[s]}") for s in od],
         "missing": [],
         "summary": {"display": "1", "name": "United States: July"},
         "legend": {"fall": "", "rise": "lightest none, darkest 8 months (Hawaii)"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q267", "months_over_200": {s: nover[s] for s in od}}})
    ot = sorted(sts, key=lambda s: (-top[s], s))
    put({"id": "mbill_top_map", "kind": "tiles",
         "title": f"Each state's dearest month of 2025 for a home's electricity bill: New Jersey's July, ${top['NJ']:.0f}",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "the average home's electricity\nbill in its state's dearest month"},
         "cols": 11, "rowsN": 8, "tileMax": round(top[t1]),
         "tiles": [tile(s, round(top[s], 2), f"${top[s]:.0f}") for s in ot],
         "missing": [],
         "summary": {"display": f"${bill[('US', '2025-07')]:.0f}", "name": "United States (July)"},
         "legend": {"fall": "", "rise": f"lightest ${min(top.values()):.0f}, darkest ${top[t1]:.0f}"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q267", "dearest_month": {s: [round(top[s], 3), max(m25, key=lambda m: bill[(s, m)])] for s in ot}}})


# ---- P2: the states that make most of their electricity from gas, and the states that burn the most (q276, q275) ---------
def gas():
    f6, f5 = F["q276"], F["q275"]
    t = defaultdict(float); nm = defaultdict(int)
    for r in rows("q276"):
        t[r["role"]] += float(r["value"])
        nm[r["role"]] += 1
    sts = sorted(s for s in GRID if t.get(f"ALL_{s}") and nm[f"ALL_{s}"] == 12)
    same("gas: 50 states and DC, twelve months each", len(sts), 51)
    sh = {s: t[f"NG_{s}"] / t[f"ALL_{s}"] * 100 for s in sts}
    for s in sts:
        if f"NG_share_{s}" in f6:
            check(f"gas: {s} share as route 1", sh[s], f6[f"NG_share_{s}"], tol=1e-9)
    us = t["NG_US"] / t["ALL_US"] * 100
    check("gas: US 41%", round(us), 41); check("gas: US as route 1", us, f6["NG_share_US"], tol=1e-9)
    rk = sorted(sts, key=lambda s: -sh[s])
    same("gas: first three", rk[:3], ["RI", "DE", "MA"]); check("gas: RI 88%", round(sh["RI"]), 88); check("gas: DE 86%", round(sh["DE"]), 86)
    check("gas: TX 15th", rk.index("TX") + 1, 15); check("gas: TX 48%", round(sh["TX"]), 48)
    v = defaultdict(float)
    for r in rows("q275"):
        v[r["role"]] += float(r["value"])
    vs = sorted(s for s in GRID if f"{s}2025" in v)
    vol = {s: v[f"{s}2025"] for s in vs}
    check("gas: TX burned 2.08 trillion cubic feet", round(vol["TX"] / 1e6, 2), 2.08); check("gas: TX as route 1", vol["TX"], f5["TX_2025"], tol=1e-9)
    check("gas: TX 16% of the US", round(vol["TX"] / v["US2025"] * 100), 16)
    check("gas: TX 30 times RI", round(vol["TX"] / vol["RI"]), 30)
    same("gas: TX the most", max(vs, key=vol.get), "TX")
    missing = sorted(set(GRID) - set(vs))
    S.CHECKS.append(f"note gas map: states without every month of power plants' gas in 2010 and 2025 (grey on the volume map): {missing}")
    S.CHECKS.append("note gas map: measure 3, the change in gas's share since 2010, is not drawn: the two drawn answer the readers' fault, share against volume")
    src = ("Source: EIA, net generation by state and source (Form EIA-923), 2025, via ERW (eia_state_generation_monthly). "
           "Gas's share of the electricity made in each state, utility-scale plants; a state can also buy power from its neighbours.")
    src2 = ("Source: EIA, natural gas delivered to the electric power sector by state, 2025, via ERW (eia_gas_consumption_state_monthly). "
            "Billion cubic feet burned by each state's power plants.")
    rws = [{"label": "United States", "value": round(us, 3), "display": f"{us:.0f}%", "tone": "mark", "tick": True, "name": "the United States"},
           {"label": "Texas, 15th", "value": round(sh["TX"], 3), "display": f"{sh['TX']:.0f}%", "tone": "cardinal", "tick": True, "name": "Texas, 15th"}]
    rws += [{"label": GRID[s][2], "value": round(sh[s], 3), "display": f"{sh[s]:.0f}%", "tone": "ink", "tick": True, "name": GRID[s][2]} for s in reversed(rk[:3])]
    put({"id": "ngshare_bars", "kind": "bars",
         "title": f"Natural gas's share of the electricity made in each state, 2025: Rhode Island first, {sh['RI']:.0f}%; Texas 15th, {sh['TX']:.0f}%",
         "titleLines": 3, "source": src,
         "rows": rws, "yMax": 100, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of its electricity\nwas made from gas"},
         "tickerIn": True,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.15)},
         "facts": {"question": "q276", "share_pct": {s: round(sh[s], 3) for s in rk}, "us_pct": round(us, 3), "tx_over_ri_volume": round(vol["TX"] / vol["RI"], 3)}})
    put({"id": "ngshare_map", "kind": "tiles",
         "title": f"How much of each state's electricity was made from natural gas, 2025: Rhode Island {sh['RI']:.0f}%, Texas {sh['TX']:.0f}%",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "%", "series": 0, "words": "of the electricity made in the\nstate came from natural gas"},
         "cols": 11, "rowsN": 8, "tileMax": 100.0,
         "tiles": [tile(s, round(sh[s], 2), f"{sh[s]:.0f}%") for s in rk],
         "missing": [],
         "summary": {"display": f"{us:.0f}%", "name": "United States"},
         "legend": {"fall": "", "rise": "lightest 0%, darkest 100%"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q276", "share_pct": {s: round(sh[s], 3) for s in rk}}})
    ov = sorted(vs, key=lambda s: -vol[s])
    put({"id": "ngburn_map", "kind": "tiles",
         "title": f"Natural gas burned by each state's power plants, 2025: Texas {vol['TX'] / vol['RI']:.0f} times as much as Rhode Island",
         "titleLines": 3, "source": src2 + (" Grey: " + ", ".join(GRID[s][2] for s in missing) + ", a month of 2010 or 2025 not reported." if missing else ""),
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "billion cubic feet of gas burned\nby the state's power plants"},
         "cols": 11, "rowsN": 8, "tileMax": round(vol["TX"] / 1e3),
         "tiles": [tile(s, round(vol[s] / 1e3, 3), f"{vol[s] / 1e3:,.0f}") for s in ov],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in missing],
         "summary": {"display": f"{v['US2025'] / 1e3:,.0f}", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest 0, darkest {vol['TX'] / 1e3:,.0f} (Texas)"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q275", "bcf_2025": {s: round(vol[s] / 1e3, 3) for s in ov}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    bills(); gas()
    with open(os.path.join(HERE, "specs_check_p.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(S.CHECKS) + "\n")
    print("\n".join(c for c in S.CHECKS if c.startswith("DIFF")))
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
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
