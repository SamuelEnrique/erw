"""Chain 920 (session 25001, 16 December 2026): the post specs of Part R's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersR.json. Nothing else is read.
Round Y16 kept:
- R1, T4: the average American home buys less electricity than it did, and pays more (q318), mended on the start year
  (every year 2008 to 2025 drawn, not 2010 alone) and with the bill beside the use.
- R2, T12: a co-op home's kilowatt-hour is cheaper and its monthly bill bigger (q309).
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_r.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_r.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersR.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def tile(s, value, display):
    return {"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


def art(name):
    return "an" if name[0] in "AEIOU" else "a"


def usd(v):
    r = round(v)
    return ("+" if r > 0 else "-" if r < 0 else "") + f"${abs(r):.0f}"


# ---- R1: what the average home buys, and what it pays, each year (q318) ---------------------------------------------------
def home_use():
    f = F["q318"]
    sal = defaultdict(dict); acc = defaultdict(dict); pr = defaultdict(dict)
    for r in rows("q318"):
        p = r["role"].split("_")
        if p[0] in ("s", "c", "p") and len(p) == 3:
            {"s": sal, "c": acc, "p": pr}[p[0]][(p[1], int(p[2]))][r["label"]] = float(r["value"])
    per = {k: sum(sal[k].values()) / (sum(acc[k].values()) / len(acc[k])) for k in sal}   # MWh a home in the year
    for k, v in per.items():
        check(f"home use: {k[0]} {k[1]} as route 1", v, f[f"per_{k[0]}_{k[1]}"], tol=1e-9)
    yrs = sorted(y for (s, y) in per if s == "US")
    same("home use: the US 2008 to 2025", (yrs[0], yrs[-1], len(yrs)), (2008, 2025, 18))
    us = {y: per[("US", y)] * 1000 for y in yrs}   # kWh
    bill = {y: sum(sal[("US", y)][m] * pr[("US", y)][m] for m in sal[("US", y)]) / (sum(acc[("US", y)].values()) / 12) for y in yrs}
    cents = {y: sum(sal[("US", y)][m] * pr[("US", y)][m] for m in sal[("US", y)]) / sum(sal[("US", y)].values()) / 10 for y in yrs}
    for y in yrs:
        check(f"home use: bill {y} as route 1", bill[y], f[f"bill_US_{y}"], tol=1e-9)
        check(f"home use: cents {y} as route 1", cents[y], f[f"cents_US_{y}"], tol=1e-9)
    same("home use: 2010 the most", max(yrs, key=us.get), 2010); same("home use: 2023 the least", min(yrs, key=us.get), 2023)
    same("home use: 11.0, 11.5, 10.8, 10.3, 10.5 MWh", [round(us[y] / 1000, 1) for y in (2008, 2010, 2015, 2023, 2025)], [11.0, 11.5, 10.8, 10.3, 10.5])
    same("home use: bill $1,327 in 2010, $1,808 in 2025", (round(bill[2010]), round(bill[2025])), (1327, 1808))
    same("home use: 11.5 and 17.2 cents", (round(cents[2010], 1), round(cents[2025], 1)), (11.5, 17.2))
    # each state, 2025 against 2015, and against 2010
    sts = sorted(s for (s, y) in per if y == 2015 and s != "US" and (s, 2025) in per)
    same("home use: 50 states and DC with 2015", len(sts), 51)
    p15 = {s: (per[(s, 2025)] / per[(s, 2015)] - 1) * 100 for s in sts}
    p10 = {s: (per[(s, 2025)] / per[(s, 2010)] - 1) * 100 for s in sts}
    for s in sts:
        check(f"home use: {s} against 2015 as route 1", p15[s], f[f"per_pct15_{s}"], tol=1e-9)
        check(f"home use: {s} against 2010 as route 1", p10[s], f[f"per_pct_{s}"], tol=1e-9)
    n15 = sum(1 for s in sts if p15[s] < 0); n10 = sum(1 for s in sts if p10[s] < 0)
    same("home use: less than 2015 in 39", n15, f["n_less_per_home_2015"]); same("home use: 39", n15, 39)
    same("home use: less than 2010 in 47", n10, 47)
    lo = min(sts, key=p15.get); hi = max(sts, key=p15.get)
    S.CHECKS.append(f"note home use map: against 2015 least {lo} {p15[lo]:+.1f}%, most {hi} {p15[hi]:+.1f}%; US {(us[2025] / us[2015] - 1) * 100:+.1f}%")
    S.CHECKS.append("note home use map: three measures proposed: (1) each home's use, 2025 against 2015, percent; (2) 2025 against 2010, percent; "
                    "(3) each home's use in 2025, kWh. Drawn: (1) and (3). Not drawn: (2), its start the hot year 2010 the readers faulted")
    src = ("Source: EIA (Form EIA-861M) via ERW (eia_retail_sales_monthly, eia_retail_electricity_prices). A year's home sales over its "
           "average home accounts; grid power only. Not adjusted for weather or inflation.")
    xs = [str(y) for y in yrs]
    put({"id": "huse_run", "kind": "run",
         "title": "How much electricity the average American home bought each year, 2008 to 2025",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("2008", "2013", "2018", "2025")],
         "runYMin": 0, "yMax": 12500, "yTicks": [{"v": 0, "label": "0"}, {"v": 5000, "label": "5,000"}, {"v": 10000, "label": "10,000"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(us[y], 1) for y in yrs]}],
         "notes": [{"i": yrs.index(2010), "series": 0, "text": [f"2010: {us[2010]:,.0f}"], "anchor": "center", "dy": -30, "tone": "ink"},
                   {"i": yrs.index(2025), "series": 0, "text": [f"2025: {us[2025]:,.0f}"], "anchor": "right", "dx": -10, "dy": -30, "tone": "ink"}],
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "kilowatt-hours the average\nAmerican home bought in"},
         "endWords": ["The year's bill still rose:", f"${bill[2010]:,.0f} in 2010, ${bill[2025]:,.0f} in 2025"],
         "endAt": {"px": 0.97, "py": 0.62},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2)},
         "facts": {"question": "q318", "kwh_a_home": {str(y): round(us[y], 2) for y in yrs}, "bill_a_home_usd": {str(y): round(bill[y], 2) for y in yrs},
                   "cents_kwh": {str(y): round(cents[y], 4) for y in yrs}}})
    o15 = sorted(sts, key=lambda s: (-abs(p15[s]), s))
    put({"id": "huse_map", "kind": "tiles",
         "title": "How much more or less electricity the average home bought in 2025 than in 2015, by state",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "%", "series": 0, "words": "a home's electricity bought,\n2025 against 2015"},
         "cols": 11, "rowsN": 8, "tileMax": round(max(abs(p15[lo]), abs(p15[hi])), 1),
         "tiles": [tile(s, round(p15[s], 3), f"{p15[s]:+.1f}%") for s in o15],
         "missing": [],
         "summary": {"display": f"{(us[2025] / us[2015] - 1) * 100:+.1f}%", "name": "United States"},
         "legend": {"fall": f"less: {n15} of 51", "rise": "more"}, "fallScale": True,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q318", "pct_2025_on_2015": {s: round(p15[s], 4) for s in o15}}})
    k25 = {s: per[(s, 2025)] * 1000 for s in sts}
    ok = sorted(sts, key=lambda s: (-k25[s], s))
    put({"id": "huse_level_map", "kind": "tiles",
         "title": f"How much electricity the average home bought in 2025, by state: {GRID[ok[0]][2]} the most",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "kilowatt-hours a home bought,\n2025"},
         "cols": 11, "rowsN": 8, "tileMax": round(k25[ok[0]]),
         "tiles": [tile(s, round(k25[s], 1), f"{k25[s] / 1000:.1f}k") for s in ok],
         "missing": [],
         "summary": {"display": f"{us[2025]:,.0f}", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest {k25[ok[-1]]:,.0f} ({GRID[ok[-1]][2]}), darkest {k25[ok[0]]:,.0f}"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q318", "kwh_a_home_2025": {s: round(k25[s], 2) for s in ok}}})


# ---- R2: the co-op home against the investor-owned utility's home (q309) -------------------------------------------------
def coop():
    f = F["q309"]
    t = defaultdict(float)
    for r in rows("q309"):
        p = r["role"].split("_")
        if len(p) == 2:
            t[(p[0], p[1], "US")] += float(r["value"])
        else:
            t[(p[0], p[1], p[2])] += float(r["value"])
    def fig(own, st):
        s_, r_, c_ = t[("s", own, st)], t[("r", own, st)], t[("c", own, st)]
        return r_ / s_ / 10, s_ / c_, r_ / c_ / 12   # cents a kWh, MWh a home, USD a month
    sts = f["states_both"].split(",")
    same("co-op: 43 states with both", len(sts), 43)
    v = {}
    for own in ("coop", "iou"):
        for st in ["US"] + sts:
            v[(own, st)] = fig(own, st)
            sfx = "" if st == "US" else f"_{st}"
            check(f"co-op: {own} {st} cents as route 1", v[(own, st)][0] * 10, f[f"usd_mwh_{own}{sfx}"], tol=1e-9)
            check(f"co-op: {own} {st} bill as route 1", v[(own, st)][2], f[f"bill_month_{own}{sfx}"], tol=1e-9)
    same("co-op: 14.1 and 17.8 cents", (round(v[("coop", "US")][0], 1), round(v[("iou", "US")][0], 1)), (14.1, 17.8))
    same("co-op: 13.5 and 9.8 MWh", (round(v[("coop", "US")][1], 1), round(v[("iou", "US")][1], 1)), (13.5, 9.8))
    same("co-op: $159 and $146", (round(v[("coop", "US")][2]), round(v[("iou", "US")][2])), (159, 146))
    gap = {st: v[("coop", st)][2] - v[("iou", st)][2] for st in sts}
    cgap = {st: v[("coop", st)][0] - v[("iou", st)][0] for st in sts}
    same("co-op: bigger bill in 30", sum(1 for st in sts if gap[st] > 0), f["n_coop_bigger_bill"]); same("co-op: 30", f["n_coop_bigger_bill"], 30)
    same("co-op: cheaper kWh in 29", sum(1 for st in sts if cgap[st] < 0), f["n_coop_cheaper_kwh"])
    same("co-op: both in 17", ",".join(sorted(st for st in sts if gap[st] > 0 and cgap[st] < 0)), f["states_cheaper_and_bigger"])
    for st in ("IN", "MN", "OH", "TX"):
        S.CHECKS.append(f"note co-op: {st} co-op {v[('coop', st)][0]:.1f} cents, {v[('coop', st)][1]:.1f} MWh, ${v[('coop', st)][2]:.0f}; "
                        f"investor-owned {v[('iou', st)][0]:.1f} cents, {v[('iou', st)][1]:.1f} MWh, ${v[('iou', st)][2]:.0f}")
    hi = max(sts, key=gap.get); lo = min(sts, key=gap.get)
    S.CHECKS.append(f"note co-op map: co-op bill bigger by most in {hi} {usd(gap[hi])}, smaller by most in {lo} {usd(gap[lo])}")
    S.CHECKS.append("note co-op map: three measures proposed: (1) the co-op home's monthly bill minus the investor-owned utility home's, dollars; "
                    "(2) the same for the price of a kWh, cents; (3) the co-op home's use over the other's. Drawn: (1) and (2); (3) is the reason, said in the bars")
    missing = sorted(set(GRID) - set(sts))
    src = ("Source: EIA (Form EIA-861), 2025, via ERW (eia861_utility_sales). Homes on full (bundled) service. "
           "Monthly bill: the year's home revenue over home customers, by twelve.")
    rw = [("Co-op", v[("coop", "US")][2], "cardinal", "a co-op home"), ("Investor", v[("iou", "US")][2], "ink", "an investor-owned utility's home")]
    for st in ("IN", "MN"):   # no retail choice for homes in either, so every home is on full service
        rw += [(f"{st} co-op", v[("coop", st)][2], "cardinal", f"{art(GRID[st][2])} {GRID[st][2]} co-op home"), (f"{st} investor", v[("iou", st)][2], "ink", f"{art(GRID[st][2])} {GRID[st][2]} investor-owned utility's home")]
    put({"id": "coop_bars", "kind": "bars",
         "title": f"A co-op home's kWh cost less, {v[('coop', 'US')][0]:.1f} cents against {v[('iou', 'US')][0]:.1f}, but its monthly bill was bigger",
         "titleLines": 3, "source": src + f" A year's use: co-op home {v[('coop', 'US')][1]:.1f} MWh, other {v[('iou', 'US')][1]:.1f}.",
         "rows": [{"label": a, "value": round(b, 2), "display": f"${b:.0f}", "tone": tn, "tick": True, "name": nm} for a, b, tn, nm in rw],
         "yMax": round(max(r[1] for r in rw) * 1.15), "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a home's monthly\nelectricity bill, 2025:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q309", "cents": {f"{o}_{s}": round(v[(o, s)][0], 4) for (o, s) in v}, "mwh_home": {f"{o}_{s}": round(v[(o, s)][1], 4) for (o, s) in v},
                   "bill_month": {f"{o}_{s}": round(v[(o, s)][2], 4) for (o, s) in v}}})
    og = sorted(sts, key=lambda s: (-abs(gap[s]), s))
    put({"id": "coop_gap_map", "kind": "tiles",
         "title": f"A co-op home's monthly bill was bigger than an investor-owned utility home's in {f['n_coop_bigger_bill']} of {len(sts)} states",
         "titleLines": 3, "source": src + " Grey: no co-op, or no investor-owned utility.",
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "a co-op home's monthly bill in 2025, more (+) or less (-)\nthan an investor-owned utility home's, dollars"},
         "cols": 11, "rowsN": 8, "tileMax": round(max(abs(gap[hi]), abs(gap[lo]))),
         "tiles": [tile(s, round(gap[s], 2), usd(gap[s])) for s in og],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in missing],
         "summary": {"display": usd(v[("coop", "US")][2] - v[("iou", "US")][2]), "name": "United States"},
         "legend": {"fall": "co-op smaller", "rise": "co-op bigger. Grey: a state without both kinds"}, "fallScale": True,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q309", "coop_minus_iou_bill": {s: round(gap[s], 3) for s in og}}})
    oc = sorted(sts, key=lambda s: (-abs(cgap[s]), s))
    put({"id": "coop_price_map", "kind": "tiles",
         "title": f"A co-op home's kWh was cheaper than an investor-owned utility home's in {f['n_coop_cheaper_kwh']} of {len(sts)} states in 2025",
         "titleLines": 3, "source": src + " Grey: no co-op, or no investor-owned utility.",
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "a co-op home's kWh, cents more (+) or less (-)\nthan an investor-owned utility home's"},
         "cols": 11, "rowsN": 8, "tileMax": round(max(abs(x) for x in cgap.values()), 1),
         "tiles": [tile(s, round(cgap[s], 3), (f"{cgap[s]:+.1f}" if round(cgap[s], 1) else "0.0")) for s in oc],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in missing],
         "summary": {"display": f"{v[('coop', 'US')][0] - v[('iou', 'US')][0]:+.1f}", "name": "United States"},
         "legend": {"fall": "co-op cheaper", "rise": "co-op dearer. Grey: a state without both kinds"}, "fallScale": True,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q309", "coop_minus_iou_cents": {s: round(cgap[s], 4) for s in oc}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    home_use(); coop()
    with open(os.path.join(HERE, "specs_check_r.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
