"""Chain 920 (session 25001, 17 December 2026): the post specs of round Y62's two kept findings, built from the answer files.

Energy Research Warehouse (ERW). As build_specs.py: every figure a spec draws or says is read, by the csv module alone,
from docs/state/c920/answers/qNN.csv, and each figure said in words is checked against answersBL.json. Nothing else is read.
Round Y62 kept two, in the form the readers' faults left them (round_y62.md):
- Y60 (q1228), kept for every reader: weather was behind 77% of the American customers counted in DOE's emergency reports of
  2025 (4.73 million of 6.15 million); physical attacks came second, 832,003, and 690,000 of those were in three reports of
  14 and 15 October 2025. The comparison with 2016 is left out: DOE's names for the kinds of event changed.
- Y61 (q1224), kept for the trade: Virginia Electric & Power sold 37.9 TWh to businesses from January to July 2026, 45%
  more than in the same months of 2019, the largest rise of the 346 utilities in EIA's monthly sample both years.
No map: OE-417's areas are free text, often several states a report, and a utility is not a place. Each has two charts.
Writes motion/specs/posts/c920/<id>.json and docs/state/c920/posts/specs_check_bl.txt.

    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c920/posts/build_specs_bl.py
    exit 0 every spec written and every check equal; 1 a check differs, or an id another builder makes (nothing is written)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_specs as S  # noqa: E402

J = {a["id"]: a for a in json.load(open(os.path.join(S.ANS, "answersBL.json"), encoding="utf-8"))["answers"]}
F = {k: v.get("figures", {}) for k, v in J.items()}
rows, check, put, REELS = S.rows, S.check, S.put, S.REELS
SQ = {"scale": 1.08}


def same(what, said, figure):
    ok = said == figure
    S.CHECKS.append(f"{'ok  ' if ok else 'DIFF'} {what}: said {said!r}, figure {figure!r}")
    if not ok:
        S.FAIL.append(what)


def half(x, d=0):
    """half up, as the posts round."""
    import decimal
    return float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-d), rounding=decimal.ROUND_HALF_UP))


# ---- Y60: what cut power in 2025 (q1228) -----------------------------------------------------------------------------------
SRC_OE = ("Customers affected as each emergency report gives them, counted under the first kind of event the report lists; one event can be "
          "reported more than once. Source: DOE, Electric Emergency Incident and Disturbance Reports (Form OE-417), 2025, via ERW (doe_oe417_events).")
SHORT = {"weather_or_natural_disaster": "weather or natural disaster", "physical_attack": "physical attack",
         "generator_loss_or_failure_not_due_to_fuel_supply_interruption_or_deficiency_or_transmission_failure": "a generator lost or failing",
         "failure_at_high_voltage_substation_or_switchyard": "a substation failing", "unknown": "unknown"}


def outages():
    f = F["q1228"]
    R = rows("q1228")
    ty = {r["label"][5:]: float(r["value"]) for r in R if r["variable"] == "customers_affected" and r["label"].startswith("2025 ")}
    for t, v in ty.items():
        k = next(k for k in (f"customers_2025_{t}",) + tuple(f"rank{i}_customers_2025" for i in (1, 2, 3)) if k in f and (not k.startswith("rank") or f[k.replace("_customers", "")] == t))
        check(f"outages: {t} as route 1", v, f[k], tol=1e-6)
    tot = sum(ty.values())
    check("outages: all 2025 as route 1", tot, f["customers_all_2025"], tol=1e-6)
    mon = {}
    for r in R:
        if r["variable"] == "customers_affected_month":
            t, m = r["label"].rsplit(" ", 1)
            mon.setdefault(t, {})[m] = float(r["value"])
            check(f"outages: {t} {m} as route 1", float(r["value"]), f[f"month_{t}_{m}"], tol=1e-6)
    rep = sorted((float(r["value"]) for r in R if r["variable"] == "customers_affected_report"), reverse=True)
    w, a = mon["weather_or_natural_disaster"], mon["physical_attack"]
    same("outages: said: weather 4.73 million of 6.15 million (77%) in 426 reports; attacks 832,003 second, 690,000 in three reports of October; 10 attack reports with customers of 57; "
         "weather's month most March 0.91 million, December 0.62; generator 182,320 third",
         (half(ty["weather_or_natural_disaster"] / 1e6, 2), half(tot / 1e6, 2), half(100 * ty["weather_or_natural_disaster"] / tot), f["reports_2025"],
          ty["physical_attack"], sorted(ty, key=lambda t: -ty[t])[1], sum(rep[:3]), a["2025-10"], len(rep), f["attack_reports_2025"],
          max(w, key=w.get), half(w["2025-03"] / 1e6, 2), half(w["2025-12"] / 1e6, 2), ty[sorted(ty, key=lambda t: -ty[t])[2]]),
         (4.73, 6.15, 77.0, 426, 832003.0, "physical_attack", 690000.0, 690000.0, 10, 57, "2025-03", 0.91, 0.62, 182320.0))
    order = sorted(ty, key=lambda t: -ty[t])
    big = [t for t in order if t in SHORT]
    rest = sum(ty[t] for t in order if t not in SHORT)
    brs = [{"label": SHORT[t], "value": round(ty[t] / 1e6, 4), "display": f"{ty[t] / 1e6:.2f}", "tone": "cardinal" if t in ("weather_or_natural_disaster", "physical_attack") else "mark",
            "tick": True, "name": f"{SHORT[t]}, 2025: {ty[t]:,.0f} customers"} for t in big]
    brs.append({"label": "all other kinds", "value": round(rest / 1e6, 4), "display": f"{rest / 1e6:.2f}", "tone": "mark", "tick": True,
                "name": f"all other kinds, 2025: {rest:,.0f} customers"})
    put({"id": "oe417_cause_bars", "kind": "bars",
         "title": "American customers affected in the grid's emergency reports of 2025, by the kind of event",
         "titleLines": 3, "source": SRC_OE,
         "rows": brs, "holdRow": 1, "yMax": 5,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 1, "label": "1"}, {"v": 2, "label": "2"}, {"v": 3, "label": "3"}, {"v": 4, "label": "4"}, {"v": 5, "label": "5 million"}],
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 0, "words": "million customers affected,"},
         "notes": [{"i": 0, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["4.73 million, 77%"]},
                   {"i": 1, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["832,003"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1228", "customers_2025": ty, "reports_2025": f["reports_2025"]}})
    months = [f"2025-{k:02d}" for k in range(1, 13)]
    MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    put({"id": "oe417_month_run", "kind": "run",
         "title": "American customers affected each month of 2025: weather against physical attacks, in the grid's emergency reports",
         "titleLines": 3, "source": SRC_OE + " A month with no such report is 0.",
         "x": months, "xTicks": [{"i": i, "label": MN[i]} for i in range(0, 12, 2)],
         "yMax": 1, "yTicks": [{"v": 0, "label": "0"}, {"v": 0.25, "label": "0.25"}, {"v": 0.5, "label": "0.50"}, {"v": 0.75, "label": "0.75"}, {"v": 1, "label": "1 million"}],
         "series": [{"name": "weather or natural disaster", "tone": "mark", "values": [round(w[m] / 1e6, 4) for m in months], "nameI": 4},
                    {"name": "physical attack", "tone": "cardinal", "values": [round(a[m] / 1e6, 4) for m in months], "nameI": 7}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 2, "suffix": "", "series": 1, "words": "million customers affected by physical attacks,"},
         "notes": [{"i": 9, "dx": -8, "dy": -12, "tone": "cardinal", "series": 1, "anchor": "right", "text": ["October: 690,000,", "three reports of 14 and 15 October"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1228", "weather_by_month": w, "attack_by_month": a, "attack_reports_with_customers": rep}})


# ---- Y61: the utility whose sales to businesses grew most (q1224) -----------------------------------------------------------
SRC_VA = ("Commercial sales (businesses, offices, stores; not factories), January to July of each year, summed over each utility's states; "
          "EIA's 2026 months are early figures. Source: EIA, Form EIA-861M, the utilities of EIA's monthly sample, via ERW (eia861m_utility_sales_monthly).")
UN = {"19876": "Virginia Electric & Power", "803": "Arizona Public Service", "6452": "Florida Power & Light", "14354": "PacifiCorp", "14127": "Omaha Public Power District"}


def vepco():
    f = F["q1224"]
    R = rows("q1224")
    s = {}
    for r in R:
        u, y = r["label"].split()
        s.setdefault(u, {})[y] = float(r["value"])
    for i in range(1, 6):
        u = f[f"rank{i}"]
        check(f"vepco: rank{i} 2019 as route 1", s[u]["2019"], f[f"rank{i}_mwh_2019"], tol=1e-6)
        check(f"vepco: rank{i} 2026 as route 1", s[u]["2026"], f[f"rank{i}_mwh_2026"], tol=1e-6)
    v = s["19876"]
    for y in v:
        check(f"vepco: {y} as route 1", v[y], f[f"rank1_mwh_{y}"], tol=1e-6)
    years = sorted(v)
    gain = {u: s[u]["2026"] - s[u]["2019"] for u in s}
    same("vepco: said: 37.9 TWh 2026, +11.7 (45%) on 26.2 (2019); the largest of 346; APS +4.3 (62%), FPL +3.8 (14%); rose every year from 2020 (25.2); 2017 24.6",
         (half(v["2026"] / 1e6, 1), half(gain["19876"] / 1e6, 1), half(f["rank1_gain_pct"]), half(v["2019"] / 1e6, 1), f["rank1"], f["utilities_both"],
          half(gain["803"] / 1e6, 1), half(f["rank2_gain_pct"]), half(gain["6452"] / 1e6, 1), half(f["rank3_gain_pct"]),
          all(v[str(y)] > v[str(y - 1)] for y in range(2021, 2027)), half(v["2020"] / 1e6, 1), half(v["2017"] / 1e6, 1)),
         (37.9, 11.7, 45.0, 26.2, "19876", 346, 4.3, 62.0, 3.8, 14.0, True, 25.2, 24.6))
    order = sorted(gain, key=lambda u: -gain[u])
    brs = [{"label": UN[u], "value": round(gain[u] / 1e6, 4), "display": f"+{gain[u] / 1e6:.1f}", "tone": "cardinal" if u == "19876" else "mark", "tick": True,
            "name": f"{UN[u]}: {gain[u] / 1e6:.1f} TWh more, January to July 2026 against 2019"} for u in order]
    put({"id": "vepco_rise_bars", "kind": "bars",
         "title": "The five American utilities whose sales to businesses rose the most, January to July 2026 against the same months of 2019",
         "titleLines": 3, "source": SRC_VA,
         "rows": brs, "holdRow": 0, "yMax": 12,
         "yTicks": [{"v": 0, "label": "0"}, {"v": 3, "label": "3"}, {"v": 6, "label": "6"}, {"v": 9, "label": "9"}, {"v": 12, "label": "12 TWh"}],
         "ticker": {"prefix": "+", "decimals": 1, "suffix": "", "series": 0, "words": "TWh more sold to businesses,"},
         "notes": [{"i": 0, "dx": 0, "dy": -10, "tone": "cardinal", "series": 0, "anchor": "center", "text": ["+11.7 TWh, 45%"]}],
         "frames": 300,
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.3), "x": SQ},
         "facts": {"question": "q1224", "gain_twh": {UN[u]: gain[u] / 1e6 for u in order}, "utilities_both": f["utilities_both"]}})
    put({"id": "vepco_sales_run", "kind": "run",
         "title": "Electricity Virginia Electric & Power sold to businesses, January to July of each year, 2017 to 2026",
         "titleLines": 3, "source": SRC_VA,
         "x": years, "xTicks": [{"i": i, "label": y} for i, y in enumerate(years) if int(y) % 2 == 1],
         "yMax": 40, "yTicks": [{"v": 0, "label": "0"}, {"v": 10, "label": "10"}, {"v": 20, "label": "20"}, {"v": 30, "label": "30"}, {"v": 40, "label": "40 TWh"}],
         "series": [{"name": "January to July", "tone": "cardinal", "values": [round(v[y] / 1e6, 4) for y in years], "nameI": 4}],
         "noBand": True,
         "ticker": {"prefix": "", "decimals": 1, "suffix": "", "series": 0, "words": "TWh sold to businesses, January to July,"},
         "notes": [{"i": years.index("2019"), "dx": 0, "dy": 14, "tone": "mark", "series": 0, "anchor": "center", "text": ["2019: 26.2"]},
                   {"i": len(years) - 1, "dx": -8, "dy": -12, "tone": "cardinal", "series": 0, "anchor": "right", "text": ["2026: 37.9, 45% more"]}],
         "shapes": {"ig": dict(REELS["ig"], titleLines=4, scale=1.1)},
         "facts": {"question": "q1224", "twh_jan_jul": {y: v[y] / 1e6 for y in years}}})


def main():
    S.SPECS.clear(); S.CHECKS.clear(); S.FAIL.clear()
    outages()
    vepco()
    with open(os.path.join(HERE, "specs_check_bl.txt"), "w", encoding="utf-8", newline="\n") as fh:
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
        assert "--remake" in sys.argv or not os.path.exists(os.path.join(S.OUT, k + ".json")), k
        open(os.path.join(S.OUT, k + ".json"), "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(f"{len(S.SPECS)} specs written to {S.OUT}; {len(S.CHECKS)} checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
