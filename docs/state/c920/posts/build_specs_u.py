"""Chain 920 (session 25001, 16 December 2026): the post specs of Part U's kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersU.json. Nothing else is read.
Round Y19 kept two (none survived R0):
- U1: the home energy tax credits, tax year 2023, $10.1 billion (q377); R4 3 of 3, three outsiders would pass it on.
  Mended: the two credits named, not what was bought; dollars of each year; nothing said about claiming now (for Samuel's ruling).
- U2, for the trade: the El Nino index, July to September 2026, +2.16 C, the most for those months since the index began in 1950 (q365);
  every engineer stopped, four pass-ons. Mended: "the El Nino zone of the Pacific", "this summer", "since the index began".
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_u.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_u.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersU.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS, GRID = S.rows, S.check, S.put, S.REELS, S.GRID


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def tile(s, value, display):
    return {"code": s, "name": GRID[s][2], "col": GRID[s][0], "row": GRID[s][1], "value": value, "display": display}


# ---- U1: the home energy tax credits (q377) ------------------------------------------------------------------------------------
def credits():
    f = F["q377"]
    yr = defaultdict(float); n = defaultdict(float)
    amt = defaultdict(float); hi = defaultdict(float); ce = defaultdict(float); hm = defaultdict(list)
    for r in rows("q377"):
        p = r["role"]; x = float(r["value"])
        if p.startswith("samt_"):
            amt[p[5:]] += x
        elif p.startswith("shi_"):
            hi[p[4:]] += x
        elif p.startswith("sce_"):
            ce[p[4:]] += x
        elif p.startswith("sh_"):
            hm[p[3:]].append(x)
        elif p.endswith("_amount_" + p[-4:]) and p[-4:].isdigit():
            yr[int(p[-4:])] += x
        elif "_returns_" in p:
            n[p] = x
    yrs = sorted(yr)
    same("credits: tax years 2015 to 2023", (yrs[0], yrs[-1], len(yrs)), (2015, 2023, 9))
    for y in yrs[:-1]:
        check(f"credits: {y} as route 1", yr[y], f[f"residential_energy_credit_amount_{y}"], tol=0)
    check("credits: 2023 both as route 1", yr[2023], f["usd_2023_both"], tol=1e-6)
    hi_n = n["energy_efficient_home_improvement_credit_returns_2023"]; ce_n = n["residential_clean_energy_credit_returns_2023"]
    hi_a = f["energy_efficient_home_improvement_credit_amount_2023"]; ce_a = f["residential_clean_energy_credit_amount_2023"]
    same("credits: $10.1 billion, 2.6 and 1.5 million, $890 and $5,100", (round(yr[2023] / 1e9, 1), round(hi_n / 1e6, 1), round(ce_n / 1e6, 1), round(hi_a / hi_n, -1), round(ce_a / ce_n, -2)),
         (10.1, 2.6, 1.5, 890.0, 5100.0))
    same("credits: $5.0 billion in 2021, $2.2 billion in 2015", (round(yr[2021] / 1e9, 1), round(yr[2015] / 1e9, 1)), (5.0, 2.2))
    sts = sorted(amt)
    homes = {s: sum(hm[s]) / len(hm[s]) for s in sts}
    uh = {s: amt[s] / homes[s] for s in sts}
    h100 = {s: hi[s] / homes[s] * 100 for s in sts}
    c100 = {s: ce[s] / homes[s] * 100 for s in sts}
    for s in sts:
        check(f"credits: {s} dollars a home as route 1", uh[s], f[f"usd_home_{s}"], tol=1e-9)
    usd_us = yr[2023] / (sum(hm["US"]) / len(hm["US"]))
    check("credits: US dollars a home as route 1", usd_us, f["usd_home_US_2023"], tol=1e-9)
    rk = sorted(sts, key=lambda s: (-uh[s], s))
    same("credits: Hawaii $210, California $152 ... North Dakota $17", [(s, round(uh[s])) for s in rk[:2] + rk[-1:]], [("HI", 210), ("CA", 152), ("ND", 17)])
    same("credits: US $72 a home", round(usd_us), 72)
    rh = sorted(sts, key=lambda s: (-h100[s], s))
    same("credits: New Hampshire 3.1 per 100 homes the most", (rh[0], round(h100[rh[0]], 1)), ("NH", 3.1))
    miss = sorted(set(GRID) - set(sts))
    S.CHECKS.append(f"note credits: states held {len(sts)}; not held {miss}; dollars a home from ${uh[rk[-1]]:.0f} to ${uh[rk[0]]:.0f}; "
                    f"home improvement claims per 100 homes from {h100[rh[-1]]:.2f} ({rh[-1]}) to {h100[rh[0]]:.2f}")
    S.CHECKS.append("note credits map: three measures proposed: (1) both credits' dollars over the state's home accounts, 2023; (2) home improvement credit claims per 100 "
                    "home accounts; (3) clean energy credit claims per 100 home accounts. Drawn: (1) and (2). (1) sums what can be summed (dollars; a return may claim both "
                    "credits, so claims are not summed); (2) is the credit most claimed and the one an outsider asked about (insulation, windows); (3) follows (1) closely "
                    "(the sunny states lead both: Hawaii, Nevada, California)")
    src = ("Source: IRS (Statistics of Income, Historic Table 2) via ERW (irs_soi_energy_credits_annual). The residential energy credits claimed on individual returns, "
           "dollars of each tax year; for 2023 the home improvement credit and the clean energy credit together. 2023 is the newest year the IRS has published.")
    srcm = src.replace("via ERW (irs_soi_energy_credits_annual).", "and EIA (Form EIA-861M) via ERW (irs_soi_energy_credits_annual, eia_retail_sales_monthly).") + \
        " Over the year's average home electricity accounts."
    xs = [str(y) for y in yrs]
    put({"id": "tcred_run", "kind": "run",
         "title": "Home energy tax credits claimed on Americans' tax returns, each tax year from 2015 to 2023",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("2015", "2017", "2019", "2021", "2023")],
         "runYMin": 0, "yMax": 12, "yTicks": [{"v": 0, "label": "0"}, {"v": 5, "label": "$5 bn"}, {"v": 10, "label": "$10 bn"}],
         "series": [{"name": "", "tone": "cardinal", "values": [round(yr[y] / 1e9, 4) for y in yrs]}],
         "ticker": {"prefix": "$", "decimals": 1, "suffix": " bn", "series": 0, "words": "in home energy tax\ncredits, tax year"},
         "endWords": [f"2023: {hi_n / 1e6:.1f} million claims, about ${hi_a / hi_n:,.0f} each,", f"and {ce_n / 1e6:.1f} million, about ${round(ce_a / ce_n, -2):,.0f} each"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q377", "usd": {str(y): yr[y] for y in yrs}, "returns_2023": {"home_improvement": hi_n, "clean_energy": ce_n}}})
    put({"id": "tcred_map", "kind": "tiles",
         "title": f"Home energy tax credits claimed in each state in tax year 2023, in dollars for each home: {GRID[rk[0]][2]} the most",
         "titleLines": 3, "source": srcm,
         "ticker": {"prefix": "$", "decimals": 0, "suffix": "", "series": 0, "words": "in home energy tax credits\nfor each home, tax year 2023"},
         "cols": 11, "rowsN": 8, "tileMax": round(uh[rk[0]], 1),
         "tiles": [tile(s, round(uh[s], 3), f"${uh[s]:.0f}") for s in rk],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"${usd_us:.0f}", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest $0, darkest ${uh[rk[0]]:.0f} ({GRID[rk[0]][2]})"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q377", "usd_a_home_2023": {s: round(uh[s], 4) for s in rk}}})
    put({"id": "tcred_hi_map", "kind": "tiles",
         "title": f"Claims of the home improvement tax credit in each state in tax year 2023, for every 100 homes: {GRID[rh[0]][2]} the most",
         "titleLines": 3, "source": srcm.replace("the home improvement credit and the clean energy credit together", "the home improvement credit alone"),
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "claims of the home improvement\ncredit for every 100 homes, 2023"},
         "cols": 11, "rowsN": 8, "tileMax": round(h100[rh[0]], 2),
         "tiles": [tile(s, round(h100[s], 4), f"{h100[s]:.1f}") for s in rh],
         "missing": [{"code": s, "col": GRID[s][0], "row": GRID[s][1]} for s in miss],
         "summary": {"display": f"{hi_n / (sum(hm['US']) / len(hm['US'])) * 100:.1f}", "name": "United States"},
         "legend": {"fall": "", "rise": f"lightest 0, darkest {h100[rh[0]]:.1f} ({GRID[rh[0]][2]})"},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4)},
         "facts": {"question": "q377", "home_improvement_claims_per_100_homes_2023": {s: round(h100[s], 4) for s in rh}}})


# ---- U2: the El Nino index (q365) ----------------------------------------------------------------------------------------------
def nino():
    f = F["q365"]
    v = {}
    for r in rows("q365"):
        if r["role"] == "same":
            v[int(r["label"][4:])] = float(r["value"])
    yrs = sorted(v)
    same("nino: JAS 1950 to 2026, 77 seasons", (yrs[0], yrs[-1], len(yrs)), (1950, 2026, 77))
    check("nino: 2026 as route 1", v[2026], f["now"], tol=0)
    rk = sorted(yrs, key=lambda y: -v[y])
    same("nino: 2026 the most, 1997 next at 1.79, 2015 1.73", [(y, v[y]) for y in rk[:3]], [(2026, 2.16), (1997, 1.79), (2015, 1.73)])
    same("nino: rank 1 from the top", f["rank_from_highest"], 1)
    S.CHECKS.append(f"note nino: lowest JAS {min(v.values())} ({min(yrs, key=lambda y: v[y])}); seasons at +0.5 or more {sum(1 for y in yrs if v[y] >= 0.5)}, at +1.5 or more {sum(1 for y in yrs if v[y] >= 1.5)}")
    src = ("Source: NOAA (Climate Prediction Center, Oceanic Nino Index) via ERW (noaa_cpc_oni_monthly). The sea's warmth in the El Nino zone of the Pacific "
           "(Nino 3.4) against normal, July to September each year, degrees C. +0.5 or more is El Nino.")
    xs = [str(y) for y in yrs]
    put({"id": "nino_run", "kind": "run",
         "title": "How far above or below normal the El Nino zone of the Pacific ran each July to September, 1950 to 2026",
         "titleLines": 3, "source": src,
         "x": xs, "xTicks": [{"i": i, "label": x} for i, x in enumerate(xs) if x in ("1950", "1970", "1990", "2010", "2026")],
         "runYMin": -2.5, "yMax": 2.5, "yTicks": [{"v": -2, "label": "-2"}, {"v": 0, "label": "0"}, {"v": 2, "label": "+2 C"}],
         "ref": {"v": 0.5, "label": "El Nino"},
         "series": [{"name": "", "tone": "cardinal", "values": [v[y] for y in yrs]}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": " C", "series": 0, "words": "against normal, the El Nino\nzone, July to September"},
         "endWords": [f"2026: +{v[2026]:.2f} C, the most since 1950;", f"next {rk[1]}, +{v[rk[1]]:.2f}"],
         "endAt": {"px": 0.97, "py": 0.95},
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q365", "jas_anomaly_c": {str(y): v[y] for y in yrs}}})
    top = rk[:8]
    put({"id": "nino_bars", "kind": "bars",
         "title": "The eight warmest Julys to Septembers in the El Nino zone of the Pacific since 1950: 2026 the warmest",
         "titleLines": 3, "source": src,
         "rows": [{"label": str(y), "value": v[y], "display": f"+{v[y]:.2f} C", "tone": "cardinal" if y == 2026 else "ink", "tick": True, "name": str(y)} for y in top],
         "yMax": 2.5, "yTicks": [{"v": 0, "label": "0"}],
         "ticker": {"prefix": "+", "decimals": 2, "suffix": " C", "series": 0, "words": "above normal, the El Nino\nzone, July to September:"},
         "tickerIn": False,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q365", "top8_jas_anomaly_c": {str(y): v[y] for y in top}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    credits(); nino()
    with open(os.path.join(HERE, "specs_check_u.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
