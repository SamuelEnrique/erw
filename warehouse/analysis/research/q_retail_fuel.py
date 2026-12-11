"""Research answer: the US retail price of regular gasoline and of diesel in the latest week, or in a month named (the mean of its weeks), against a year before.

Chain 840 (part D2, the twenty's o03 and o08; the sixty's c08 had been refused because the planner reads only the live
set). EIA's Gasoline and Diesel Fuel Update, as the warehouse holds it (eia_retail_fuel_prices): U.S. regular gasoline, all
formulations (series EMM_EPMR_PTE_NUS_DPG), and U.S. No. 2 diesel (EMD_EPD2D_PTE_NUS_DPG), dollars per gallon, each
Monday. The latest week held is set against the same week a year before (364 days earlier, the same weekday). A week not
held is not filled.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, named_month, read_table, table_line

NAME = "retail_fuel_week"
TITLE = "US PUMP PRICES, THIS WEEK AGAINST A YEAR BEFORE"
ASKS = "What did regular gasoline and diesel cost at the pump in the US in the latest week (or in a month named, the mean of its weeks), against a year before?"
MATCH = [("gasoline", "diesel", "pump"), ("price", "cost", "pay")]
AVOID = ("spot", "harbor", "gulf coast", "mont belvieu", "rbob", "ulsd")      # chain 840 (D2): a product spot price is spot_price_day's
PLACES = set()
COVERS = {"price", "cost", "pay"}
TAKES_QUESTION = True
ANY_MONTH = True      # chain 840 (D2, the sixty's c08): a month named with its year, read as the mean of its weekly prices
TABLES = ["eia_retail_fuel_prices"]
FUELS = {"eia:EMM_EPMR_PTE_NUS_DPG": "regular gasoline", "eia:EMD_EPD2D_PTE_NUS_DPG": "diesel"}
CSV_NAME = "erw_2026_research_retail_fuel_week.csv"


def compute(in_dir=None, question=None):
    grade = re.search(r"\b(premium|mid ?grade|mid-grade|plus)\b", (question or "").lower())
    if grade and "gasoline" in (question or "").lower() or grade and grade.group(1) == "premium":
        # chain 840 (D2, window 2's row BW28): a grade the table does not hold is refused, not answered with regular
        raise NoData(f"no {grade.group(1)} gasoline series is held; the table holds US regular gasoline, all grades together, and diesel")
    asked = named_month(question)
    d = read_table("eia_retail_fuel_prices", in_dir, keep=lambda c: c["entity"].isin(list(FUELS)) & (c["variable"] == "retail_price"))
    if d.empty:
        raise NoData("no rows of US regular gasoline or diesel retail prices")
    d["day"] = d["ts_utc"].str[:10]
    rows = []
    # chain 840 (window 2's row BW68): a month named reads the fuel the question names (both when it names both or neither), and a
    # month whose year before is not held is given without the change; the latest week reads both fuels, as before
    ql = (question or "").lower()
    named_ = [e for e, f in FUELS.items() if (("gasoline" in ql or "petrol" in ql) if f == "regular gasoline" else "diesel" in ql)]
    use = {e: f for e, f in FUELS.items() if not asked or not named_ or e in named_}
    for ent, fuel in use.items():
        g = d[d["entity"] == ent]
        if g.empty:
            raise NoData(f"no rows of {fuel}")
        by = {r["day"]: (float(r["value"]), r["retrieved_at"]) for _, r in g.iterrows()}
        if asked:      # every week EIA gives in the month named, and in the same month a year before
            before = str(pd.Period(asked, "M") - 12)
            for role, m in (("latest", asked), ("year_before", before)):
                wks = sorted(w for w in by if w[:7] == m)
                if not wks and role == "year_before":
                    continue
                if not wks:
                    raise NoData(f"no weekly {fuel} price is held for {pd.Period(m, 'M').strftime('%B %Y')} (the weekly {fuel} prices held begin "
                                 f"{min(by)})")
                rows += [{"role": role, "fuel": fuel, "week": w, "usd_per_gal": by[w][0], "table": TABLES[0], "read": by[w][1]} for w in wks]
            continue
        last = max(by)
        t = pd.Timestamp(last)
        wk = (t - pd.Timedelta(days=364)).strftime("%Y-%m-%d")
        rows.append({"role": "latest", "fuel": fuel, "week": last, "usd_per_gal": by[last][0], "table": TABLES[0], "read": by[last][1]})
        v = by.get(wk)
        rows.append({"role": "year_before", "fuel": fuel, "week": wk, "usd_per_gal": None if v is None else v[0], "table": TABLES[0],
                     "read": None if v is None else v[1]})
        for w in sorted(x for x in by if x > (t - pd.Timedelta(days=364 * 2)).strftime("%Y-%m-%d") and x != last):
            rows.append({"role": "chart", "fuel": fuel, "week": w, "usd_per_gal": by[w][0], "table": TABLES[0], "read": by[w][1]})
    if asked:
        name = pd.Period(asked, "M").strftime("%B %Y")
        what = " and ".join(use.values())
        return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "month": name, "month_key": asked,
                      "asks": f"What did {what} cost at the pump in the US in {name} (the mean of its weekly prices), against a year before?"}
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES]}


def numbers(rows):
    out = {}
    for key, fuel in (("gasoline", "regular gasoline"), ("diesel", "diesel")):
        a = [r for r in rows if r["role"] == "latest" and r["fuel"] == fuel]
        b = [r for r in rows if r["role"] == "year_before" and r["fuel"] == fuel]
        if not a:      # chain 840 (BW68): a fuel the question did not ask for
            continue
        av = sum(r["usd_per_gal"] for r in a) / len(a)      # one week, or the mean of a month's weeks (chain 840, D2)
        bv = None if not b or any(r["usd_per_gal"] is None for r in b) else sum(r["usd_per_gal"] for r in b) / len(b)
        out[f"{key}_week"], out[f"{key}_usd"], out[f"{key}_weeks"] = a[-1]["week"], round(av, 4), len(a)
        out[f"{key}_year_before_week"], out[f"{key}_year_before_usd"], out[f"{key}_year_before_weeks"] = (b[-1]["week"] if b else None), None if bv is None else round(bv, 4), len(b)
        out[f"{key}_change_usd"] = float(f"{round(av, 4) - round(bv, 4):.3f}") if bv is not None else None      # the steps the Python file takes
    return out


def card(rows, meta, n):
    way = lambda x: "up" if x > 0 else "down" if x < 0 else "unchanged"    # noqa: E731
    if meta.get("month"):
        return month_card(rows, meta, n, way)
    if n["gasoline_change_usd"] is None or n["diesel_change_usd"] is None:
        raise NoData("the same week a year before is not held for both fuels")
    sub = (f"In the week of {n['gasoline_week']}, regular gasoline cost USD {fmt(n['gasoline_usd'], 3)} a gallon at US pumps, {way(n['gasoline_change_usd'])} "
           f"USD {fmt(abs(n['gasoline_change_usd']), 3)} on a year before; diesel USD {fmt(n['diesel_usd'], 3)}, {way(n['diesel_change_usd'])} "
           f"USD {fmt(abs(n['diesel_change_usd']), 3)}")
    why = (f"EIA's weekly retail prices, all formulations, the US average: regular gasoline USD {fmt(n['gasoline_usd'], 3)} on {n['gasoline_week']} against "
           f"USD {fmt(n['gasoline_year_before_usd'], 3)} on {n['gasoline_year_before_week']}; No. 2 diesel USD {fmt(n['diesel_usd'], 3)} on {n['diesel_week']} "
           f"against USD {fmt(n['diesel_year_before_usd'], 3)} on {n['diesel_year_before_week']}. Prices include taxes, as EIA publishes them.")
    weeks = sorted({r["week"] for r in rows if r["role"] in ("chart", "latest") and r["fuel"] == "regular gasoline"})
    weeks = weeks[::-1][::8][::-1]     # every eighth week back from the latest, so the frozen card's axis labels do not touch (row BW1)
    val = {(r["fuel"], r["week"]): r["usd_per_gal"] for r in rows if r["role"] in ("chart", "latest")}
    chart = {"kind": "bars_free", "x": weeks, "x_label": "Week (every eighth)",
             "series": [{"name": f"US {f}, USD per gallon", "type": "line", "unit": "USD/gal", "values": [val.get((f, w)) for w in weeks]}
                        for f in ("regular gasoline", "diesel")],
             "y_left_label": "USD per gallon", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Regular gasoline", n["gasoline_year_before_week"], f"USD {fmt(n['gasoline_year_before_usd'], 3)}", n["gasoline_week"], f"USD {fmt(n['gasoline_usd'], 3)}", "per gallon"),
                         callout("Diesel", n["diesel_year_before_week"], f"USD {fmt(n['diesel_year_before_usd'], 3)}", n["diesel_week"], f"USD {fmt(n['diesel_usd'], 3)}", "per gallon")]}


def month_card(rows, meta, n, way):
    """Chain 840 (D2): a month named, each fuel the mean of EIA's weekly prices in it, against the same month a year before."""
    m = meta["month"]
    yb = (pd.Period(meta["month_key"], "M") - 12).strftime("%B %Y")
    have = [(k, f) for k, f in (("gasoline", "regular gasoline"), ("diesel", "diesel")) if f"{k}_usd" in n]      # chain 840 (BW68)

    def part(k, f, first):
        price = f"USD {fmt(n[f'{k}_usd'], 3)}" + (" a gallon at US pumps on average" if first else "")
        if n[f"{k}_change_usd"] is None:
            return f"{f} cost {price} ({yb} is not held, so no change is given)" if first else f"{f} {price} ({yb} is not held)"
        return (f"{f} cost {price}, {way(n[f'{k}_change_usd'])} USD {fmt(abs(n[f'{k}_change_usd']), 3)} on {yb}" if first else
                f"{f} {price}, {way(n[f'{k}_change_usd'])} USD {fmt(abs(n[f'{k}_change_usd']), 3)}")
    sub = f"In {m}, " + "; ".join(part(k, f, i == 0) for i, (k, f) in enumerate(have))
    k0 = have[0][0]
    why = (f"The mean of EIA's weekly retail prices, all formulations, the US average, over the {n[f'{k0}_weeks']} weeks EIA gives in {m} "
           + (f"({n[f'{k0}_year_before_weeks']} in {yb})" if n[f"{k0}_year_before_weeks"] else f"({yb} is not held)")
           + "; EIA's own monthly averages are made from its weekly prices in the same way. "
           + "; ".join(f"{'No. 2 diesel' if k == 'diesel' else 'Regular gasoline'} USD {fmt(n[f'{k}_usd'], 3)}"
                       + (f" against USD {fmt(n[f'{k}_year_before_usd'], 3)}" if n[f"{k}_year_before_usd"] is not None else "") for k, f in have)
           + ". Prices include taxes, as EIA publishes them.")
    weeks = sorted({r["week"] for r in rows if r["fuel"] == have[0][1]})
    val = {(r["fuel"], r["week"]): r["usd_per_gal"] for r in rows}
    chart = {"kind": "bars_free", "x": weeks, "x_label": f"Week, {yb} and {m}" if n[f"{k0}_year_before_weeks"] else f"Week, {m}",
             "series": [{"name": f"US {f}, USD per gallon", "type": "bar", "unit": "USD/gal", "values": [val.get((f, w)) for w in weeks]}
                        for k, f in have],
             "y_left_label": "USD per gallon", "decimals": 2}
    return {"title": "US PUMP PRICES IN A MONTH, AGAINST A YEAR BEFORE", "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Regular gasoline" if k == "gasoline" else "Diesel", yb,
                                 f"USD {fmt(n[f'{k}_year_before_usd'], 3)}" if n[f"{k}_year_before_usd"] is not None else "not held",
                                 m, f"USD {fmt(n[f'{k}_usd'], 3)}", "per gallon, the month's mean") for k, f in have]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, retail_fuel_week). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
for key, fuel in (("gasoline", "regular gasoline"), ("diesel", "diesel")):
    a = d.loc[(d["role"] == "latest") & (d["fuel"] == fuel), "usd_per_gal"].mean()      # one week, or a month's weeks
    b = d.loc[(d["role"] == "year_before") & (d["fuel"] == fuel), "usd_per_gal"].mean()
    if pd.isna(a):      # a fuel the question did not ask for
        continue
    print("%%s_usd=%%.3f" %% (key, a))
    if not pd.isna(b):      # the same week or month a year before, when held
        print("%%s_year_before_usd=%%.3f" %% (key, b))
        print("%%s_change_usd=%%.3f" %% (key, round(a, 4) - round(b, 4)))
''' % CSV_NAME


def stata(nhead):
    lines = ["* ERW Research, retail_fuel_week: reproduces the card's numbers from its CSV", "clear all",
             f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
             "destring usd_per_gal, replace force"]
    for key, fuel in (("gasoline", "regular gasoline"), ("diesel", "diesel")):
        lines += [f'summarize usd_per_gal if role == "latest" & fuel == "{fuel}"', "scalar a = r(mean)",
                  f'summarize usd_per_gal if role == "year_before" & fuel == "{fuel}"', "scalar b = r(mean)",
                  f'if !missing(a) display "{key}_usd=" %9.3f a', f'if !missing(a) & !missing(b) display "{key}_change_usd=" %9.3f a - b']
    return do_file(lines)


SOURCE_PATH = os.path.abspath(__file__)
