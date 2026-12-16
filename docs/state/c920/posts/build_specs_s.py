"""Chain 920 (session 25001, 16 December 2026): the post specs of Part S's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersS.json. Nothing else is read.
Round Y17 kept:
- S1, T10: what American homes pay for a kilowatt-hour rose 6.1% in 2026 (q337), mended on the readers' faults: January to
  September set against January to September in every year, in dollars of each year, and each state's change.
- S2, T3: on ordinary days a co-op customer is without power longer than an investor-owned utility's, every year 2015 to
  2025 (q328), mended: no claim about ownership, Michigan's storm dropped, "were without power" for "waited".
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_s.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_s.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersS.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def tile(s, value, display):
    return {"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


def pct(v, d=1):
    r = round(v, d)
    return f"{r:+.{d}f}%" if r else f"{0:.{d}f}%"


# ---- S1: what American homes pay for a kilowatt-hour, January to September of each year (q337) ----------------------------
def price():
    f = F["q337"]
    sal = defaultdict(dict); pr = defaultdict(dict)
    for r in rows("q337"):
        p = r["role"]
        if p.startswith("s9_"):
            sal[("US", int(p[3:]))][r["label"]] = float(r["value"])
        elif p.startswith("p9_"):
            pr[("US", int(p[3:]))][r["label"]] = float(r["value"])
        elif p.startswith("st_s_"):
            _, _, st, y = p.split("_"); sal[(st, int(y))][r["label"]] = float(r["value"])
        elif p.startswith("st_p_"):
            _, _, st, y = p.split("_"); pr[(st, int(y))][r["label"]] = float(r["value"])
    cents = {k: sum(sal[k][m] * pr[k][m] for m in sal[k]) / sum(sal[k].values()) / 10 for k in sal}
    yrs = sorted(y for (s, y) in cents if s == "US")
    same("price: 2001 to 2026, January to September", (yrs[0], yrs[-1], len(yrs), len(sal[("US", 2026)])), (2001, 2026, 26, 9))
    for y in yrs:
        check(f"price: US {y} cents as route 1", cents[("US", y)], f["cents_jansep"][str(y)], tol=1e-9)
    rise = {y: (cents[("US", y)] / cents[("US", y - 1)] - 1) * 100 for y in yrs[1:]}
    rk = sorted(rise, key=lambda y: -rise[y])
    same("price: 2026 +6.1%", round(rise[2026], 1), 6.1); same("price: 2026 rank 4 in percent", rk.index(2026) + 1, f["rank_2026_jansep_pct"])
    same("price: rank 4", f["rank_2026_jansep_pct"], 4); same("price: after 2006, 2022, 2023", rk[:3], [2006, 2022, 2023])
    same("price: 18.19 cents in 2026, 17.14 in 2025", (round(cents[("US", 2026)], 2), round(cents[("US", 2025)], 2)), (18.19, 17.14))
    sts = sorted(s for (s, y) in cents if s != "US" and y == 2026)
    chg = {s: (cents[(s, 2026)] / cents[(s, 2025)] - 1) * 100 for s in sts}
    for s in sts:
        check(f"price: {s} change as route 1", chg[s], f["state_change_pct"][s], tol=1e-9)
    nr = sum(1 for s in sts if chg[s] > 0)
    same("price: rose in 48 of 49", (nr, len(sts)), (f["n_states_rose"], f["n_states_held"])); same("price: 48 of 49", (nr, len(sts)), (48, 49))
    miss = sorted(set(GRID) - set(sts)); same("price: CO and NM not held", ",".join(miss), f["states_missing"])
    hi = max(sts, key=chg.get); lo = min(sts, key=chg.get)
    same("price: Ohio +12.7%", round(chg["OH"], 1), 12.7); same("price: Connecticut the only fall", [s for s in sts if chg[s] <= 0], ["CT"])
    S.CHECKS.append(f"note price map: most {hi} {chg[hi]:+.1f}%, least {lo} {chg[lo]:+.1f}%; over 10% in {sum(1 for s in sts if chg[s] > 10)}")
    S.CHECKS.append("note price map: three measures proposed: (1) each state's change, January to September 2026 against 2025, percent; (2) the same in cents; "
                    "(3) each state's price, January to September 2026, cents. Drawn: (1) and (3); (2) follows the price's level, so it says little the two do not")
    src = ("Source: EIA (Form EIA-861M) via ERW (eia_retail_sales_monthly, eia_retail_electricity_prices). Homes, January to September, "
           "each month weighted by its sales. Dollars of each year, not adjusted for inflation.")
    us = [round(cents[("US", y)], 3) for y in yrs]
    xs = [str(y) for y in yrs]
    put({"id": "price_run", "kind": "run",
         "title": "What American homes paid for a kilowatt-hour from January to September, each year from 2001 to 2026",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("2001", "2006", "2011", "2016", "2021", "2026")],
         "runYMin": 0, "yMax": 20, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20 cents"}],
         "series": [{"name": "", "tone": "cardinal", "values": us}],
         "notes": [{"i": yrs.index(2022), "series": 0, "text": ["2022: +9.9%"], "anchor": "right", "dx": -8, "dy": -34, "tone": "ink"}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "cents a kilowatt-hour, American\nhomes, January to September"},
         "endWords": [f"2026: {pct(rise[2026])} on 2025,", "the fourth-largest rise since 2002"],
         "endAt": {"px": 0.97, "py": 0.78},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q337", "cents_jansep": {str(y): round(cents[("US", y)], 4) for y in yrs}, "rise_pct": {str(y): round(rise[y], 4) for y in rise}}})
    oc = sorted(sts, key=lambda s: (-abs(chg[s]), s))
    put({"id": "price_map", "kind": "tiles",
         "title": f"How much more American homes paid for a kilowatt-hour in 2026 than in 2025: more in {nr} of {len(sts)} states",
         "titleLines": 3, "source": src + " Grey: a month not held.",
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "a home's kilowatt-hour, January to\nSeptember 2026 against 2025"},
         "cols": 11, "rowsN": 8, "tileMax": round(max(abs(chg[hi]), abs(chg[lo])), 1),
         "tiles": [tile(s, round(chg[s], 3), pct(chg[s])) for s in oc],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": pct(rise[2026]), "name": "United States"},
         "legend": {"fall": "less", "rise": f"more: {nr} of {len(sts)}. Grey: not held"}, "fallScale": True,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q337", "pct_2026_on_2025_jansep": {s: round(chg[s], 4) for s in oc}}})
    c26 = {s: cents[(s, 2026)] for s in sts}
    ol = sorted(sts, key=lambda s: (-c26[s], s))
    put({"id": "price_level_map", "kind": "tiles",
         "title": f"What homes paid for a kilowatt-hour from January to September 2026, by state: {GRID[ol[0]][2]} the most",
         "titleLines": 3, "source": src + " Grey: a month not held.",
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "cents a kilowatt-hour, homes,\nJanuary to September 2026"},
         "cols": 11, "rowsN": 8, "tileMax": round(c26[ol[0]], 1),
         "tiles": [tile(s, round(c26[s], 3), f"{c26[s]:.1f}") for s in ol],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{cents[('US', 2026)]:.1f}", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest {c26[ol[-1]]:.1f} ({GRID[ol[-1]][2]}), darkest {c26[ol[0]]:.1f}. Grey: not held"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q337", "cents_2026_jansep": {s: round(c26[s], 4) for s in ol}}})


# ---- S2: co-op customers' hours without power on ordinary days, each year (q328) -------------------------------------------
def outage():
    f = F["q328"]
    yr = defaultdict(dict)     # (own, year) -> entity -> {var: value}
    st = defaultdict(dict)     # 2025, by state: (own, state) -> entity -> {var: value}
    for r in rows("q328"):
        p = r["role"]
        if p.startswith("yr_"):
            q = p.split("_"); own, y = q[-2], int(q[-1]); var = "_".join(q[1:-2])
            yr[(own, y)].setdefault(r["entity"], {})[var] = float(r["value"])
        else:
            kind, own = p.split("_")
            s_ = r["label"].split("; ")[-1]
            st[(own, s_)].setdefault(r["entity"], {})[{"saidi": "with", "wo": "without", "cust": "cust"}[kind]] = float(r["value"])

    def wm(d, var, cust="customers"):
        L = [x for x in d.values() if var in x and cust in x]
        return sum(x[var] * x[cust] for x in L) / sum(x[cust] for x in L) / 60
    yrs = sorted(set(y for (o, y) in yr))
    same("outage: 2015 to 2025", (yrs[0], yrs[-1], len(yrs)), (2015, 2025, 11))
    h = {}
    for o in ("coop", "iou"):
        for y in yrs:
            h[(o, y)] = (wm(yr[(o, y)], "saidi_with_med"), wm(yr[(o, y)], "saidi_without_med"))
            check(f"outage: {o} {y} storms in as route 1", h[(o, y)][0], f["by_year_with_without_h"][f"{o}_{y}"][0], tol=1e-9)
            check(f"outage: {o} {y} ordinary as route 1", h[(o, y)][1], f["by_year_with_without_h"][f"{o}_{y}"][1], tol=1e-9)
    same("outage: co-op longer on ordinary days in all 11 years", sum(1 for y in yrs if h[("coop", y)][1] > h[("iou", y)][1]), 11)
    same("outage: 11 as route 1", f["n_years_coop_longer_ordinary"], 11)
    same("outage: 2.7 and 2.1 hours in 2025", (round(h[("coop", 2025)][1], 1), round(h[("iou", 2025)][1], 1)), (2.7, 2.1))
    same("outage: 2024 with storms 11.5 and 12.0", (round(h[("coop", 2024)][0], 1), round(h[("iou", 2024)][0], 1)), (11.5, 12.0))
    same("outage: co-op lower with storms in 2019 and 2024", sorted(y for y in yrs if h[("coop", y)][0] < h[("iou", y)][0]), [2019, 2020, 2024])
    lo_o = min(h[("coop", y)][1] for y in yrs); hi_o = max(h[("coop", y)][1] for y in yrs)
    lo_i = min(h[("iou", y)][1] for y in yrs); hi_i = max(h[("iou", y)][1] for y in yrs)
    S.CHECKS.append(f"note outage: ordinary days co-op {lo_o:.2f} to {hi_o:.2f} h, investor-owned {lo_i:.2f} to {hi_i:.2f} h; storms in, 2020 co-op {h[('coop', 2020)][0]:.3f}, other {h[('iou', 2020)][0]:.3f}")
    both = sorted(s for (o, s) in st if o == "coop" and ("iou", s) in st)
    gap_o = {s: wm(st[("coop", s)], "without", "cust") - wm(st[("iou", s)], "without", "cust") for s in both
             if any("without" in x for x in st[("coop", s)].values()) and any("without" in x for x in st[("iou", s)].values())}
    gap_w = {s: wm(st[("coop", s)], "with", "cust") - wm(st[("iou", s)], "with", "cust") for s in both}
    for s in gap_o:
        a_, b_ = f["by_state_coop_iou_ordinary_h"][s]
        check(f"outage: {s} ordinary gap as route 1", gap_o[s], a_ - b_, tol=1e-9)
    for s in gap_w:
        a_, b_ = f["by_state_coop_iou_h"][s]
        check(f"outage: {s} storms-in gap as route 1", gap_w[s], a_ - b_, tol=1e-9)
    no = sum(1 for s in gap_o if gap_o[s] > 0); nw = sum(1 for s in gap_w if gap_w[s] > 0)
    same("outage: ordinary, co-op longer in 22 of 37", (no, len(gap_o)), (f["n_states_coop_longer_ordinary"], f["n_states_both_ordinary"]))
    same("outage: storms in, co-op longer in 25 of 37", (nw, len(gap_w)), (f["n_states_coop_longer"], f["n_states_both"]))
    S.CHECKS.append("note outage map: three measures proposed: (1) co-op minus investor-owned hours, ordinary days, 2025; (2) the same with the storms; "
                    "(3) co-op over investor-owned hours, ordinary days, a ratio. Drawn: (1) and (2); (3) swells where both are small")
    src = ("Source: EIA (Form EIA-861, reliability) via ERW (eia861_utility_reliability). SAIDI (IEEE 1366): a customer's hours without power "
           "in a year, each utility weighted by its customers. Ordinary days: major event days left out.")
    xs = [str(y) for y in yrs]
    put({"id": "coopout_run", "kind": "run",
         "title": "On ordinary days a co-op customer was without power longer than an investor-owned utility's, every year from 2015 to 2025",
         "titleLines": 4, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("2015", "2017", "2019", "2021", "2023", "2025")],
         "runYMin": 0, "yMax": 3.6, "yTicks": [{"v": 0, "label": "0"}, {"v": 1, "label": "1"}, {"v": 2, "label": "2"}, {"v": 3, "label": "3 hours"}],
         "series": [{"name": "co-op", "tone": "cardinal", "values": [round(h[("coop", y)][1], 4) for y in yrs], "nameI": 4},
                    {"name": "investor-owned utility", "tone": "ink", "values": [round(h[("iou", y)][1], 4) for y in yrs], "nameI": 6}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "hours without power for a co-op\ncustomer, ordinary days, in"},
         "endWords": ["With the storms the order changes:", f"2024, co-op {h[('coop', 2024)][0]:.1f} hours, other {h[('iou', 2024)][0]:.1f}"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=5, scale=1.1)},
         "facts": {"question": "q328", "hours_with_without": {f"{o}_{y}": [round(h[(o, y)][0], 4), round(h[(o, y)][1], 4)] for (o, y) in h}}})
    miss = sorted(set(GRID) - set(gap_o))
    og = sorted(gap_o, key=lambda s: (-abs(gap_o[s]), s))
    put({"id": "coopout_map", "kind": "tiles",
         "title": f"On ordinary days in 2025 a co-op customer was without power longer than an investor-owned utility's in {no} of {len(gap_o)} states",
         "titleLines": 3, "source": src + " Grey: no co-op, or no investor-owned utility, reporting.",
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "hours without power, ordinary days, 2025: co-op\nmore (+) or less (-) than investor-owned"},
         "cols": 11, "rowsN": 8, "tileMax": round(max(abs(x) for x in gap_o.values()), 1),
         "tiles": [tile(s, round(gap_o[s], 3), f"{gap_o[s]:+.1f}" if round(gap_o[s], 1) else "0.0") for s in og],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{h[('coop', 2025)][1] - h[('iou', 2025)][1]:+.1f}", "name": "United States"},
         "legend": {"fall": "co-op shorter", "rise": "co-op longer. Grey: not both kinds"}, "fallScale": True,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q328", "coop_minus_iou_hours_ordinary_2025": {s: round(gap_o[s], 4) for s in og}}})
    ow = sorted(gap_w, key=lambda s: (-abs(gap_w[s]), s))
    put({"id": "coopout_storm_map", "kind": "tiles",
         "title": f"With the storms, a co-op customer was without power longer than an investor-owned utility's in {nw} of {len(gap_w)} states in 2025",
         "titleLines": 3, "source": src + " Here the major event days are counted. Grey: no co-op, or no investor-owned utility, reporting.",
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "hours without power, storms in, 2025: co-op\nmore (+) or less (-) than investor-owned"},
         "cols": 11, "rowsN": 8, "tileMax": round(max(abs(x) for x in gap_w.values()), 1),
         "tiles": [tile(s, round(gap_w[s], 3), f"{gap_w[s]:+.1f}" if round(gap_w[s], 1) else "0.0") for s in ow],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in sorted(set(GRID) - set(gap_w))],
         "summary": {"display": f"{h[('coop', 2025)][0] - h[('iou', 2025)][0]:+.1f}", "name": "United States"},
         "legend": {"fall": "co-op shorter", "rise": "co-op longer. Grey: not both kinds"}, "fallScale": True,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q328", "coop_minus_iou_hours_with_storms_2025": {s: round(gap_w[s], 4) for s in ow}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    price(); outage()
    with open(os.path.join(HERE, "specs_check_s.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
        assert not os.path.exists(os.path.join(S.OUT, k + ".json")) or '"question": "q3' in open(os.path.join(S.OUT, k + ".json"), encoding="utf-8").read(), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
