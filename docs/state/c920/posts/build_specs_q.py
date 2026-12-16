"""Chain 920 (session 25001, 16 December 2026): the post specs of Part Q's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersQ.json. Nothing else is read.
Round Y15 kept:
- Q1, T4: January's gas bill against January's electricity bill (q290), mended on the base: the gas bill of a home with gas
  (about half of homes), the electricity bill of the average home, each named; Ohio drawn.
- Q2, T7: homes pay more for a kilowatt-hour than businesses in every state (q297), with a business account's use beside it.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_q.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_q.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersQ.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID, sgn = S.rows, S.check, S.put, S.REELS, S.GRID, S.sgn


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def tile(s, value, display):
    return {"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


def usd(v):
    return ("+" if v > 0 else "-" if v < 0 else "") + f"${abs(v):.0f}"


# ---- Q1: a home's January gas bill against the electricity bill (q290) ---------------------------------------------------
def gas_bill():
    f = F["q290"]
    v = defaultdict(dict)
    for r in rows("q290"):
        k, st = r["role"].split("_")
        v[st][k] = float(r["value"])
    sts = sorted(s for s in v if s != "US")
    gb = {s: v[s]["gv"] * 1000 * v[s]["gp"] / v[s]["gn"] for s in list(v)}
    eb = {s: v[s]["es"] / v[s]["ec"] * v[s]["ep"] for s in list(v)}
    for s in v:
        check(f"gas bill: {s} gas as route 1", gb[s], f[f"gas_bill_{s}"], tol=1e-9)
        check(f"gas bill: {s} electricity as route 1", eb[s], f[f"el_bill_{s}"], tol=1e-9)
    same("gas bill: 47 states and DC", len(sts), 48)
    missing = sorted(set(GRID) - set(sts)); same("gas bill: no January gas figure", missing, ["FL", "LA", "NM"])
    check("gas bill: US gas $184", round(gb["US"]), 184); check("gas bill: US electricity $175", round(eb["US"]), 175)
    check("gas bill: OH $201 and $195", round(gb["OH"]) * 1000 + round(eb["OH"]), 201195)
    check("gas bill: MA $402 and $223", round(gb["MA"]) * 1000 + round(eb["MA"]), 402223)
    check("gas bill: TX $144 and $170", round(gb["TX"]) * 1000 + round(eb["TX"]), 144170)
    more = sorted(s for s in sts if gb[s] > eb[s])
    same("gas bill: 24 states and DC with gas the bigger", (len(more), "DC" in more), (25, True)); same("gas bill: the list as route 1", ",".join(more), f["gas_more"])
    share = v["US"]["gn"] / v["US"]["ec"] * 100
    check("gas bill: 74 million homes with gas", round(v["US"]["gn"] / 1e6), 74); check("gas bill: about half of homes (51%)", round(share), 51)
    check("gas bill: share as route 1", share, f["gas_homes_share_pct"], tol=1e-9)
    gap = {s: gb[s] - eb[s] for s in sts}
    hi = max(sts, key=lambda s: gap[s]); lo = min(sts, key=lambda s: gap[s])
    same("gas bill: widest gap Massachusetts", hi, "MA"); check("gas bill: +$179", round(gap[hi]), 179)
    S.CHECKS.append(f"note gas bill: electricity the bigger by most in {lo}, {usd(gap[lo])}; gas the biggest bill {max(sts, key=gb.get)}")
    S.CHECKS.append("note gas bill map: measure 3, gas as a share of the two bills together, is not drawn: it gives the same sign as measure 1, and the two drawn give the dollars")
    src = ("Source: EIA via ERW (eia_gas_consumption_state_monthly, eia_gas_prices_state_monthly, eia_gas_consumers_state_annual, eia_retail_sales_monthly, "
           "eia_retail_electricity_prices), January 2026. Gas: a home with gas (customers of 2024). Electricity: the average home.")
    rw = [("Electricity, US", eb["US"], "ink", "the average US home's electricity"),
          ("Gas, US", gb["US"], "cardinal", "a US home's gas"),
          ("Electricity, Ohio", eb["OH"], "ink", "an Ohio home's electricity"),
          ("Gas, Ohio", gb["OH"], "cardinal", "an Ohio home's gas"),
          ("Electricity, Mass.", eb["MA"], "ink", "a Massachusetts home's electricity"),
          ("Gas, Mass.", gb["MA"], "cardinal", "a Massachusetts home's gas")]
    put({"id": "gbill_bars", "kind": "bars",
         "title": f"In January 2026 an American home with gas paid ${gb['US']:.0f} for its gas; the average home paid ${eb['US']:.0f} for electricity",
         "titleLines": 3, "source": src,
         "rows": [{"label": a, "value": round(b, 2), "display": f"${b:.0f}", "tone": t, "tick": True, "name": n} for a, b, t, n in rw],
         "yMax": 420, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "January 2026 bill:"},
         "tickerIn": True,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.2)},
         "facts": {"question": "q290", "gas_bill": {s: round(gb[s], 3) for s in ["US"] + sts}, "el_bill": {s: round(eb[s], 3) for s in ["US"] + sts}}})
    og = sorted(sts, key=lambda s: (-abs(gap[s]), s))   # by size, either sign: blue states light up within five seconds
    put({"id": "gbill_gap_map", "kind": "tiles",
         "title": "In January 2026 a home's gas bill was bigger than its state's average electricity bill in 24 states and DC",
         "titleLines": 3, "source": src + " Grey: no January gas price.",
         "ticker": {"prefix": "", "decimals": 0, "suffix": "", "series": 0, "words": "a home with gas: its gas bill, more (+)\nor less (-) than the electricity bill, dollars"},
         "cols": 11, "rowsN": 8, "tileMax": round(gap[hi]),
         "tiles": [tile(s, round(gap[s], 2), usd(gap[s])) for s in og],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in missing],
         "summary": {"display": usd(gb["US"] - eb["US"]), "name": "United States"},
         "legend": {"fall": "electricity bigger", "rise": f"gas bigger: darkest +${gap[hi]:.0f} (Mass.)"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q290", "gas_minus_el": {s: round(gap[s], 3) for s in og}}})
    ob = sorted(sts, key=lambda s: (-gb[s], s))
    top = ob[0]
    same("gas bill map: Massachusetts the largest gas bill", top, "MA")
    put({"id": "gbill_map", "kind": "tiles",
         "title": f"What a home with gas paid for it in January 2026: Massachusetts ${gb['MA']:.0f}, Ohio ${gb['OH']:.0f}, the US ${gb['US']:.0f}",
         "titleLines": 3, "source": src + " Grey: no January gas price.",
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "a home's gas bill,\nJanuary 2026"},
         "cols": 11, "rowsN": 8, "tileMax": round(gb[top]),
         "tiles": [tile(s, round(gb[s], 2), f"${gb[s]:.0f}") for s in ob],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in missing],
         "summary": {"display": f"${gb['US']:.0f}", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest ${min(gb[s] for s in sts):.0f}, darkest ${gb[top]:.0f} (Massachusetts)"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q290", "gas_bill": {s: round(gb[s], 3) for s in ob}}})


# ---- Q2: homes against businesses, the price of a kilowatt-hour, 2025 (q297) -------------------------------------------
def home_biz():
    f = F["q297"]
    s_ = defaultdict(float); sp = defaultdict(float); acc = defaultdict(list)
    for r in rows("q297"):
        p = r["role"].split("_")
        if p[0] == "s":
            s_[(p[1], p[2])] += float(r["value"])
        elif p[0] == "c":
            acc[(p[1], p[2])].append(float(r["value"]))
    pr = defaultdict(dict)
    for r in rows("q297"):
        p = r["role"].split("_")
        if p[0] == "p":
            pr[(p[1], p[2])][r["label"]] = float(r["value"])
    sal = defaultdict(dict)
    for r in rows("q297"):
        p = r["role"].split("_")
        if p[0] == "s":
            sal[(p[1], p[2])][r["label"]] = float(r["value"])
    cents = {k: sum(sal[k][m] * pr[k][m] for m in sal[k]) / sum(sal[k].values()) / 10 for k in sal}
    sts = sorted(st for (sec, st) in cents if sec == "RES" and st != "US")
    same("homes and businesses: 50 states and DC", len(sts), 51)
    for (sec, st), c in cents.items():
        check(f"homes and businesses: {sec} {st} as route 1", c, f[f"cents_{sec}_{st}"], tol=1e-9)
    same("homes and businesses: business dearer in no state", sum(1 for st in sts if cents[("COM", st)] > cents[("RES", st)]), 0)
    same("homes and businesses: US 17.2 and 13.4", (round(cents[("RES", "US")], 1), round(cents[("COM", "US")], 1)), (17.2, 13.4))
    same("homes and businesses: OH 16.9 and 11.6", (round(cents[("RES", "OH")], 1), round(cents[("COM", "OH")], 1)), (16.9, 11.6))
    same("homes and businesses: MA 30.4 and 23.1", (round(cents[("RES", "MA")], 1), round(cents[("COM", "MA")], 1)), (30.4, 23.1))
    use = {sec: s_[(sec, "US")] / (sum(acc[(sec, "US")]) / len(acc[(sec, "US")])) for sec in ("RES", "COM")}
    check("homes and businesses: a business account 7.3 times a home's use", round(use["COM"] / use["RES"], 1), 7.3)
    check("homes and businesses: use ratio as route 1", use["COM"] / use["RES"], f["use_com_over_res"], tol=1e-9)
    same("homes and businesses: 77 MWh and 10.5", (round(use["COM"]), round(use["RES"], 1)), (77, 10.5))
    gap = {st: cents[("RES", st)] - cents[("COM", st)] for st in sts}
    pct = {st: (cents[("RES", st)] / cents[("COM", st)] - 1) * 100 for st in sts}
    hi = max(sts, key=gap.get); lo = min(sts, key=gap.get)
    same("homes and businesses: widest gap Massachusetts", hi, "MA"); same("homes and businesses: narrowest Tennessee", lo, "TN")
    hp = max(sts, key=pct.get); lp = min(sts, key=pct.get)
    S.CHECKS.append(f"note homes and businesses: by percent, widest {hp} {pct[hp]:+.0f}%, narrowest {lp} {pct[lp]:+.1f}%; US {(cents[('RES', 'US')] / cents[('COM', 'US')] - 1) * 100:+.0f}%")
    S.CHECKS.append("note homes and businesses map: measure 3, the home price alone, is not drawn: it does not show the comparison")
    src = ("Source: EIA via ERW (eia_retail_sales_monthly, eia_retail_electricity_prices), 2025. Revenue over kWh, every charge inside it. "
           "Businesses: shops, offices, schools, hospitals; factories not counted.")
    rw = [("Business, US", cents[("COM", "US")], "ink", "US businesses"), ("Home, US", cents[("RES", "US")], "cardinal", "US homes"),
          ("Business, Ohio", cents[("COM", "OH")], "ink", "Ohio businesses"), ("Home, Ohio", cents[("RES", "OH")], "cardinal", "Ohio homes"),
          ("Business, Mass.", cents[("COM", "MA")], "ink", "Massachusetts businesses"), ("Home, Mass.", cents[("RES", "MA")], "cardinal", "Massachusetts homes")]
    put({"id": "hvb_bars", "kind": "bars",
         "title": f"In 2025 American homes paid {cents[('RES', 'US')]:.1f} cents for a kilowatt-hour of electricity; businesses paid {cents[('COM', 'US')]:.1f}",
         "titleLines": 3, "source": src,
         "rows": [{"label": a, "value": round(b, 3), "display": f"{b:.1f}", "tone": t, "tick": True, "name": n} for a, b, t, n in rw],
         "yMax": 32, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "cents a kilowatt-hour,\n2025:"},
         "tickerIn": True,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q297", "cents": {f"{sec}_{st}": round(c, 4) for (sec, st), c in cents.items()}, "use_mwh_account": {k: round(x, 3) for k, x in use.items()}}})
    og = sorted(sts, key=lambda s: (-gap[s], s))
    put({"id": "hvb_gap_map", "kind": "tiles",
         "title": "How much more a home paid than a business for a kilowatt-hour in 2025: more in every state",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "+", "decimals": 1, "suffix": "", "series": 0, "words": "cents a kilowatt-hour more\nfor a home than a business"},
         "cols": 11, "rowsN": 8, "tileMax": round(gap[hi], 1),
         "tiles": [tile(s, round(gap[s], 3), f"+{gap[s]:.1f}") for s in og],
         "missing": [],
         "summary": {"display": f"+{cents[('RES', 'US')] - cents[('COM', 'US')]:.1f}", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest +{gap[lo]:.1f} (Tennessee), darkest +{gap[hi]:.1f} (Massachusetts)"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q297", "gap_cents": {s: round(gap[s], 4) for s in og}}})
    op = sorted(sts, key=lambda s: (-pct[s], s))
    put({"id": "hvb_pct_map", "kind": "tiles",
         "title": f"How much more a home paid than a business for a kilowatt-hour in 2025, in percent: {GRID[hp][2]} the most",
         "titleLines": 3, "source": src,
         "ticker": {"prefix": "+", "decimals": 0, "suffix": "%", "series": 0, "words": "more for a home's kilowatt-hour\nthan a business's"},
         "cols": 11, "rowsN": 8, "tileMax": round(pct[hp]),
         "tiles": [tile(s, round(pct[s], 3), f"+{pct[s]:.0f}%") for s in op],
         "missing": [],
         "summary": {"display": f"+{(cents[('RES', 'US')] / cents[('COM', 'US')] - 1) * 100:.0f}%", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest +{pct[lp]:.0f}%, darkest +{pct[hp]:.0f}%"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q297", "gap_pct": {s: round(pct[s], 4) for s in op}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    gas_bill(); home_biz()
    with open(os.path.join(HERE, "specs_check_q.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
