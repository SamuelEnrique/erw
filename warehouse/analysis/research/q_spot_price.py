"""Research answer: the spot price of WTI crude, Brent crude or Henry Hub natural gas on the latest trading day held.

Chain 840 (part D2, the twenty's o07; the sixty's d12 had been answered by the planner from the same table). EIA's spot
prices, as the warehouse holds them (eia_fuel_spot_prices): WTI at Cushing (RWTC) and Brent (RBRTE) in USD per barrel,
Henry Hub natural gas (RNGWHHD) in USD per MMBtu, each trading day. The question names the price (WTI when it names
crude without Brent). The latest trading day held is set against the trading day a year before (the latest held on or
before the same date a year earlier) and against the mean of the trading days of the last 30 days held. A day EIA lists
without a value is not in the table and is not filled.

Chain 840 (part D2, the sixty's d06, d12, i04, s02, s06): a question may name a day (that day's price, with the same
comparisons, if the day is a trading day held), or a month with its year or a year alone: then the mean over the period's
trading days, its first and last trading day, its highest and lowest, against the same period a year before. A period is
read only once it is over (a trading day after it is held), and a year only with trading days held in each of its months.
Two periods named a year apart ("October 2026 against October 2025", "from 2024 to 2025") read the later against the earlier.

Chain 840 (part D2, the sixty's s12): EIA's refined product spot prices as the warehouse holds them (eia_product_spot_prices),
in USD per gallon, read the same way: propane at Mont Belvieu, jet fuel on the Gulf Coast, heating oil at New York Harbor,
and ultra-low sulfur diesel or regular gasoline when the question says spot and names the place (New York Harbor, the Gulf
Coast or Los Angeles). A diesel or gasoline question without "spot" is the pump price (retail_fuel_week).
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, month_span, read_table, table_line, pct_of

NAME = "spot_price_day"
TITLE = "THE SPOT PRICE, THE LATEST DAY HELD"
ASKS = "What was the spot price of WTI crude, Brent crude or Henry Hub natural gas on the latest trading day held, against a year before?"
MATCH = [("wti", "brent", "henry hub", "crude", "natural gas", "propane", "jet fuel", "kerosene", "heating oil", "diesel", "gasoline", "ulsd", "rbob"),
         ("spot", "henry hub", "wti", "brent", "mont belvieu", "gulf coast", "harbor")]      # chain 840: a benchmark named is a spot price
AVOID = ("forecast", "future", "storage", "stock", "import", "export")
PLACES = {"los angeles", "new york"}      # chain 840: New York Harbor and Los Angeles are product spot markets
COVERS = {"price", "cost"}
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
ANY_DAY = True
TABLES = ["eia_fuel_spot_prices", "eia_product_spot_prices"]
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
WHICH = {"eia:wti_cushing": ("WTI crude at Cushing", "USD per barrel", "RWTC"), "eia:brent": ("Brent crude", "USD per barrel", "RBRTE"),
         "eia:henry_hub": ("Henry Hub natural gas", "USD per MMBtu", "RNGWHHD"),
         "eia:EER_EPLLPA_PF4_Y44MB_DPG": ("Propane at Mont Belvieu", "USD per gallon", "EER_EPLLPA_PF4_Y44MB_DPG"),
         "eia:EER_EPJK_PF4_RGC_DPG": ("Jet fuel on the US Gulf Coast", "USD per gallon", "EER_EPJK_PF4_RGC_DPG"),
         "eia:EER_EPD2F_PF4_Y35NY_DPG": ("No. 2 heating oil at New York Harbor", "USD per gallon", "EER_EPD2F_PF4_Y35NY_DPG"),
         "eia:EER_EPD2DXL0_PF4_Y35NY_DPG": ("Ultra-low sulfur diesel at New York Harbor", "USD per gallon", "EER_EPD2DXL0_PF4_Y35NY_DPG"),
         "eia:EER_EPD2DXL0_PF4_RGC_DPG": ("Ultra-low sulfur diesel on the US Gulf Coast", "USD per gallon", "EER_EPD2DXL0_PF4_RGC_DPG"),
         "eia:EER_EPD2DC_PF4_Y05LA_DPG": ("CARB diesel at Los Angeles", "USD per gallon", "EER_EPD2DC_PF4_Y05LA_DPG"),
         "eia:EER_EPMRU_PF4_Y35NY_DPG": ("Regular gasoline at New York Harbor", "USD per gallon", "EER_EPMRU_PF4_Y35NY_DPG"),
         "eia:EER_EPMRU_PF4_RGC_DPG": ("Regular gasoline on the US Gulf Coast", "USD per gallon", "EER_EPMRU_PF4_RGC_DPG"),
         "eia:EER_EPMRR_PF4_Y05LA_DPG": ("RBOB gasoline at Los Angeles", "USD per gallon", "EER_EPMRR_PF4_Y05LA_DPG")}
PLACE_WORDS = (("ny", ("new york",)), ("gc", ("gulf coast", "gulf")), ("la", ("los angeles",)))
PRODUCTS = {"diesel": {"ny": "eia:EER_EPD2DXL0_PF4_Y35NY_DPG", "gc": "eia:EER_EPD2DXL0_PF4_RGC_DPG", "la": "eia:EER_EPD2DC_PF4_Y05LA_DPG"},
            "gasoline": {"ny": "eia:EER_EPMRU_PF4_Y35NY_DPG", "gc": "eia:EER_EPMRU_PF4_RGC_DPG", "la": "eia:EER_EPMRR_PF4_Y05LA_DPG"}}


def table_of(ent):
    return "eia_product_spot_prices" if ent.startswith("eia:EER_") else "eia_fuel_spot_prices"
CSV_NAME = "erw_2026_research_spot_price_day.csv"


def which(question):
    q = (question or "").lower()
    products = [e for e, words in (("eia:EER_EPLLPA_PF4_Y44MB_DPG", ("propane",)), ("eia:EER_EPJK_PF4_RGC_DPG", ("jet fuel", "kerosene")),
                                   ("eia:EER_EPD2F_PF4_Y35NY_DPG", ("heating oil",))) if any(w in q for w in words)]
    for prod, words in (("diesel", ("diesel", "ulsd")), ("gasoline", ("gasoline", "rbob"))):
        if any(w in q for w in words):
            places = [k for k, ws in PLACE_WORDS if any(w in q for w in ws)]
            if len(places) != 1:
                raise NoData(f"the question asks for a {prod} spot price without naming one market EIA prices it at (New York Harbor, the Gulf Coast or Los Angeles)")
            products.append(PRODUCTS[prod][places[0]])
    if products:
        if len(products) > 1 or any(w in q for w in ("brent", "wti", "west texas", "henry hub")):
            raise NoData("the question names more than one spot price; this answer reads one")
        return products[0]
    named = [e for e, words in (("eia:brent", ("brent",)), ("eia:wti_cushing", ("wti", "west texas")), ("eia:henry_hub", ("henry hub", "natural gas")))
             if any(w in q for w in words)]
    if len(named) > 1:
        raise NoData("the question names more than one spot price; this answer reads one")
    return named[0] if named else "eia:wti_cushing"


def period_of(question):
    """("day", "YYYY-MM-DD") or ("month", "YYYY-MM") or ("year", "YYYY") or None; two periods a year apart give the later."""
    q = re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())
    mon = "|".join(m for m in MONTHS)
    days = [(int(a), MONTHS.index(b) + 1, int(c)) for a, b, c in re.findall(rf"\b(\d{{1,2}})(?:st|nd|rd|th)? (?:of )?({mon}) ((?:19|20)\d\d)\b", q)]
    days += [(int(b), MONTHS.index(a) + 1, int(c)) for a, b, c in re.findall(rf"\b({mon}) (\d{{1,2}})(?:st|nd|rd|th)? ((?:19|20)\d\d)\b", q)]
    if days:
        if len(set(days)) > 1:
            raise NoData("the question names more than one day; this answer reads one")
        a, b, c = days[0]
        try:
            return "day", pd.Timestamp(year=c, month=b, day=a).strftime("%Y-%m-%d")
        except ValueError:
            raise NoData("the question names a day that does not exist")
    # chain 910 (session 23098, the eleventh thirty's mb06, "How did Henry Hub's average price over December 2024 to February 2025 compare
    # with the same months a year earlier?", refused as two months not a year apart): a span of whole months as written
    # (research_common.month_span) is read as one period, its mean against the same months a year before
    span = month_span(question)
    if span:
        return "span", span
    months = sorted({(int(y), MONTHS.index(m) + 1) for m, y in re.findall(rf"\b({mon}) ((?:19|20)\d\d)\b", q)})
    bare = [m for m in re.findall(rf"\b({mon})\b", q) if m != "may"] + re.findall(r"\b(?:in|of|during) may\b(?! (?:19|20)\d\d)", q)
    if months:
        if len(months) == 2 and months[0][1] == months[1][1] and months[1][0] - months[0][0] == 1:
            months = months[1:]
        if len(months) > 1:
            raise NoData("the question names two months that are not the same month a year apart; this answer reads one, against a year before")
        return "month", f"{months[0][0]}-{months[0][1]:02d}"
    if bare:
        raise NoData("the question names a month without its year; this answer reads a month it can date")
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", q)})
    if not years and re.search(r"\b(?:latest|most recent|newest) (?:whole |full |calendar )?year\b|\blast (?:whole |full |calendar )?year held\b|\blast (?:whole|full) year\b", q):      # chain 840 (window 2's row BW70): the latest whole year held
        return "year", "latest"
    if len(years) == 2 and years[1] - years[0] == 1:
        years = years[1:]
    if len(years) > 1:
        raise NoData("the question names years that are not one year apart; this answer reads one, against the year before")
    return ("year", str(years[0])) if years else None


def compute(in_dir=None, question=None):
    ent = which(question)
    tbl = table_of(ent)
    d = read_table(tbl, in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "spot_price"))
    if d.empty:
        raise NoData(f"no rows of {WHICH[ent][0]}")
    d["day"] = d["ts_utc"].str[:10]
    d = d.sort_values("day")
    per = period_of(question)
    if per == ("year", "latest"):      # chain 840 (BW70): the latest calendar year the table holds to its end
        ys = sorted({x[:4] for x in d["day"]})
        over = [y for y in ys if (d["day"] > f"{y}-12-31").any()]
        if not over:
            raise NoData(f"no calendar year of {WHICH[ent][0]} is over in the table")
        per = ("year", over[-1])
    if per and per[0] in ("month", "year", "span"):
        return compute_period(d, ent, per, in_dir, tbl)
    last = d["day"].iloc[-1]
    if per:      # a day named: it must be a trading day held
        if per[1] not in set(d["day"]):
            near = [x for x in (d.loc[d["day"] < per[1], "day"].max(), d.loc[d["day"] > per[1], "day"].min()) if isinstance(x, str)]
            raise NoData(f"no price of {WHICH[ent][0]} on {per[1]} is held (EIA publishes trading days only"
                         + (f"; the nearest held are {' and '.join(near)})" if near else ")"))
        last = per[1]
        d = d[d["day"] <= last]
    t = pd.Timestamp(last)
    before = d[d["day"] <= (t - pd.DateOffset(years=1)).strftime("%Y-%m-%d")]
    if before.empty and not per:
        raise NoData(f"no trading day of {WHICH[ent][0]} a year before {last} is held")
    month = d[d["day"] > (t - pd.Timedelta(days=30)).strftime("%Y-%m-%d")]
    rows = [{"role": "latest", "day": last, "usd": float(d["value"].iloc[-1]), "table": tbl, "read": d["retrieved_at"].iloc[-1]}]
    if not before.empty:      # chain 840 (window 2's row BW68): a day named in the table's first year is given without the change
        rows.append({"role": "year_before", "day": before["day"].iloc[-1], "usd": float(before["value"].iloc[-1]), "table": tbl,
                     "read": before["retrieved_at"].iloc[-1]})
    rows += [{"role": "last_30_days", "day": r["day"], "usd": float(r["value"]), "table": tbl, "read": r["retrieved_at"]} for _, r in month.iterrows()]
    return rows, {"tables": [table_line(tbl, in_dir)], "entity": ent, "day_named": bool(per),
                  "asks": (f"What was the spot price of {WHICH[ent][0]} on {last}, against a year before?" if per else
                           f"What was the spot price of {WHICH[ent][0]} on the latest trading day held, against a year before?")}


def compute_period(d, ent, per, in_dir, tbl="eia_fuel_spot_prices"):
    kind, key = per
    if kind == "span":      # session 23098: the months of a span, from the first day of its first month to the last day of its last
        first, last, months, label = key
        p0, p1 = pd.Period(first, "M"), pd.Period(last, "M")
        start, end = p0.start_time.strftime("%Y-%m-%d"), p1.end_time.strftime("%Y-%m-%d")
        b0, b1 = p0 - 12, p1 - 12
        before_span = (b0.start_time.strftime("%Y-%m-%d"), b1.end_time.strftime("%Y-%m-%d"))
        before = (f"{b0.strftime('%B')} to {b1.strftime('%B %Y')}" if b0.year == b1.year else f"{b0.strftime('%B %Y')} to {b1.strftime('%B %Y')}")
        need = set(months)
    else:
        p = pd.Period(key, "M" if kind == "month" else "Y")
        label = p.strftime("%B %Y") if kind == "month" else key
        start, end = p.start_time.strftime("%Y-%m-%d"), p.end_time.strftime("%Y-%m-%d")
        pb = p - 1 if kind == "year" else p - 12
        before_span = (pb.start_time.strftime("%Y-%m-%d"), pb.end_time.strftime("%Y-%m-%d"))
        before = str(pb) if kind == "year" else pb.strftime("%B %Y")
        need = {f"{key}-{k:02d}" for k in range(1, 13)} if kind == "year" else {key}
    if d["day"].iloc[-1] <= end:
        raise NoData(f"{label} is not over in the table (its latest trading day held is {d['day'].iloc[-1]})")
    rows = []
    for role, (a, b) in (("period", (start, end)), ("period_before", before_span)):
        g = d[(d["day"] >= a) & (d["day"] <= b)]
        rows += [{"role": role, "day": r["day"], "usd": float(r["value"]), "table": tbl, "read": r["retrieved_at"]} for _, r in g.iterrows()]
    held = {r["day"][:7] for r in rows if r["role"] == "period"}
    if not need <= held:
        raise NoData(f"the table holds no trading day of {WHICH[ent][0]} in {', '.join(sorted(need - held))}")
    return rows, {"tables": [table_line(tbl, in_dir)], "entity": ent, "label": label, "before": before,
                  "asks": f"What was the mean spot price of {WHICH[ent][0]} over {label}, how did it move, and against {before}?"}


def numbers(rows):
    if any(r["role"] == "period" for r in rows):
        g = sorted([r for r in rows if r["role"] == "period"], key=lambda r: r["day"])
        b = [r["usd"] for r in rows if r["role"] == "period_before"]
        hi, lo = max(g, key=lambda r: r["usd"]), min(g, key=lambda r: r["usd"])
        m = sum(r["usd"] for r in g) / len(g)
        # chain 840 (window 2's row BW54): the means are kept unrounded, so a sentence rounds each figure once (60.8945 is
        # USD 60.89, not 60.895 then 60.90) and the change is taken from the means themselves
        out = {"days": len(g), "mean_usd": m, "first_day": g[0]["day"], "first_usd": g[0]["usd"], "last_day": g[-1]["day"],
               "last_usd": g[-1]["usd"], "move_usd": round(g[-1]["usd"] - g[0]["usd"], 6), "high_usd": hi["usd"], "high_day": hi["day"],
               "low_usd": lo["usd"], "low_day": lo["day"], "days_before": len(b), "mean_before_usd": sum(b) / len(b) if b else None}
        out["mean_change_pct"] = round((out["mean_usd"] - out["mean_before_usd"]) / out["mean_before_usd"] * 100, 6) if b else None
        return out
    a = next(r for r in rows if r["role"] == "latest")
    b = next((r for r in rows if r["role"] == "year_before"), None)
    m = [r["usd"] for r in rows if r["role"] == "last_30_days"]
    out = {"latest_day": a["day"], "latest_usd": a["usd"], "days_30": len(m), "mean_30_usd": sum(m) / len(m)}
    if b is not None:
        out.update({"year_before_day": b["day"], "year_before_usd": b["usd"], "change_usd": round(a["usd"] - b["usd"], 6),
                    "change_pct": round((a["usd"] - b["usd"]) / b["usd"] * 100, 6) if b["usd"] else None})
    return out


def card(rows, meta, n):
    if "label" in meta:
        return card_period(rows, meta, n)
    name, unit, sid = WHICH[meta["entity"]]
    if "year_before_usd" in n:
        way = "up" if n["change_usd"] > 0 else "down" if n["change_usd"] < 0 else "unchanged"
        vs = f", {way} {fmt(abs(pct_of(n['latest_usd'], n['year_before_usd'])), 1)}% from USD {fmt(n['year_before_usd'], 2)} on {n['year_before_day']}"
    else:      # chain 840 (BW68)
        vs = " (no trading day a year before is held, so no change is given)"
    sub = (f"{name} was USD {fmt(n['latest_usd'], 2)} {unit[4:]} on {n['latest_day']}{vs}"
           + (f"; its mean over the {n['days_30']} trading days of the {'30 days to then' if meta.get('day_named') else 'last 30 days held'} was "
              f"USD {fmt(n['mean_30_usd'], 2)}" if n["days_30"] > 1 else ", the only trading day held in the 30 days to then"))
    why = (f"EIA's daily spot price, series {sid}, {unit}, as the warehouse holds it. The day a year before is the latest trading day held on or "
           "before the same date a year earlier. Days without a published value are not in the table and are not filled.")
    ch = sorted([r for r in rows if r["role"] == "last_30_days"], key=lambda r: r["day"])
    chart = {"kind": "bars_free", "x": [r["day"] for r in ch][::-1][::2][::-1], "x_label": "Trading day, the last 30 days held (every second)",
             "series": [{"name": f"{name}, {unit}", "type": "line", "unit": unit, "values": [r["usd"] for r in ch][::-1][::2][::-1]}],
             "y_left_label": unit, "decimals": 2}
    return {"title": "THE SPOT PRICE ON A DAY" if meta.get("day_named") else TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(name, n.get("year_before_day", "a year before"), f"USD {fmt(n['year_before_usd'], 2)}" if "year_before_usd" in n else "not held",
                                 n["latest_day"], f"USD {fmt(n['latest_usd'], 2)}", unit[4:])]}


def card_period(rows, meta, n):
    name, unit, sid = WHICH[meta["entity"]]
    u = unit[4:]
    way = "rose" if n["move_usd"] > 0 else "fell" if n["move_usd"] < 0 else "ended where it began"
    sub = (f"{name} averaged USD {fmt(n['mean_usd'], 2)} {u} over the {n['days']} trading days of {meta['label']}"
           + (f", {'up' if n['mean_change_pct'] > 0 else 'down'} {fmt(abs(pct_of(n['mean_usd'], n['mean_before_usd'])), 1)}% from USD {fmt(n['mean_before_usd'], 2)} in {meta['before']}"
              if n["mean_before_usd"] is not None else f" ({meta['before']} is not held)")
           + f"; it {way}" + (f" from USD {fmt(n['first_usd'], 2)} on {n['first_day']} to USD {fmt(n['last_usd'], 2)} on {n['last_day']}" if n["move_usd"] else "")
           + f", its highest USD {fmt(n['high_usd'], 2)} on {n['high_day']} and its lowest USD {fmt(n['low_usd'], 2)} on {n['low_day']}")
    why = (f"EIA's daily spot price, series {sid}, {unit}, as the warehouse holds it: the plain mean of the trading days of {meta['label']}, and of "
           f"{meta['before']} ({n['days_before']} trading days). Days without a published value are not in the table and are not filled.")
    g = sorted([r for r in rows if r["role"] == "period"], key=lambda r: r["day"])
    step = max(1, len(g) // 60)
    chart = {"kind": "bars_free", "x": [r["day"] for r in g][::step], "x_label": f"Trading day, {meta['label']}" + (f" (every {step}th)" if step > 1 else ""),
             "series": [{"name": f"{name}, {unit}", "type": "line", "unit": unit, "values": [r["usd"] for r in g][::step]}],
             "y_left_label": unit, "decimals": 2}
    return {"title": "THE SPOT PRICE OVER A MONTH OR A YEAR", "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(name, meta["before"], f"USD {fmt(n['mean_before_usd'], 2)}" if n["mean_before_usd"] is not None else "not held",
                                 meta["label"], f"USD {fmt(n['mean_usd'], 2)}", u)]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, spot_price_day). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
if (d["role"] == "period").any():      # a month or a year: the mean of its trading days, against the period a year before
    g = d[d["role"] == "period"].sort_values("day")
    b = d.loc[d["role"] == "period_before", "usd"]
    print("mean_usd=%%.3f" %% g["usd"].mean())
    print("move_usd=%%.3f" %% (g["usd"].iloc[-1] - g["usd"].iloc[0]))
    print("high_usd=%%.3f" %% g["usd"].max())
    print("low_usd=%%.3f" %% g["usd"].min())
    if len(b):
        print("mean_before_usd=%%.3f" %% b.mean())
        print("mean_change_pct=%%.6f" %% ((g["usd"].mean() - b.mean()) / b.mean() * 100))
    sys.exit(0)
a = d.loc[d["role"] == "latest", "usd"].iloc[0]
print("latest_usd=%%.3f" %% a)
if (d["role"] == "year_before").any():      # a day a year before, when one is held
    b = d.loc[d["role"] == "year_before", "usd"].iloc[0]
    print("year_before_usd=%%.3f" %% b)
    print("change_pct=%%.6f" %% ((a - b) / b * 100))
print("mean_30_usd=%%.3f" %% d.loc[d["role"] == "last_30_days", "usd"].mean())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, spot_price_day: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring usd, replace force",
        'count if role == "period"',
        "if r(N) > 0 {",
        "    * a month or a year: the mean of its trading days, against the period a year before",
        '    summarize usd if role == "period"',
        '    display "mean_usd=" %12.3f r(mean)',
        '    display "high_usd=" %12.3f r(max)',
        '    display "low_usd=" %12.3f r(min)',
        '    summarize usd if role == "period_before"',
        '    display "mean_before_usd=" %12.3f r(mean)',
        "    exit",
        "}",
        'summarize usd if role == "latest"',
        "scalar a = r(mean)",
        'summarize usd if role == "year_before"',
        "scalar b = r(mean)",
        'summarize usd if role == "last_30_days"',
        'display "latest_usd=" %12.3f a',
        'display "mean_30_usd=" %12.3f r(mean)',
        'if !missing(b) display "change_pct=" %9.6f (a - b) / b * 100',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (the sixth twenty): a median, or a size threshold, is not the card's figure
AVOID = tuple(globals().get("AVOID", ())) + ("median", "percentile", "quartile")


# chain 910 (the twenty near neighbours, n20): "in each month of 2025" was given the year's mean; a run of months is not this card's figure
AVOID = tuple(globals().get("AVOID", ())) + ("each month", "every month", "by month", "month by month", "monthly")


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'What was the spot price of Henry Hub natural gas on the latest trading day held, against a year before?'


# chain 910 (session 23107, the twelfth thirty's ne04, a bank power trader's "On average over 2025, how much higher was Brent than WTI, in
# dollars per barrel?", refused for naming two spot prices): the two crudes are sides (engine.sides_named), each read alone, set side by
# side on the period's mean, or the latest day's price when no period is named, in the same unit. Henry Hub and the products are not sides:
# their units differ from a barrel's
SIDES = (("brent",), ("wti", "west texas intermediate", "west texas"))


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    unit = "USD {} " + WHICH[meta["entity"]][1][4:]
    if "mean_usd" in n:
        return ("mean_usd", f"Mean spot price over the trading days of {meta['label']}", unit, 2)
    return ("latest_usd", "Spot price on the latest trading day held", unit, 2)


# chain 910 (session 23120, the thirteenth thirty's oe04, a bank power trader's "What did WTI average in the first half of 2025, against the
# second half?", and oe02, "On how many trading days of 2025 did Henry Hub settle above $4 per MMBtu?", each given the year's mean). A half or a
# quarter of a year is read as a span of its months: two parts of one year named are set the later against the earlier; one part named is set
# against the same part a year before, as a span of months is. A count of trading days asked against a level in dollars ("how many ... days
# ... above $4") is given first, for the period and the period it is set against; the mean follows
PARTS = {"first half": (1, 6), "second half": (7, 12), "h1": (1, 6), "h2": (7, 12), "first quarter": (1, 3), "second quarter": (4, 6),
         "third quarter": (7, 9), "fourth quarter": (10, 12), "q1": (1, 3), "q2": (4, 6), "q3": (7, 9), "q4": (10, 12)}
PART_RE = re.compile(r"\b(" + "|".join(sorted(PARTS, key=len, reverse=True)) + r")\b(?: of(?: the year)?)?(?: ((?:19|20)\d\d))?")
LEVEL_RE = re.compile(r"\b(above|over|more than|higher than|exceed\w*|below|under|less than|lower than)\s+(?:usd\s*|\$\s*)(\d+(?:\.\d+)?)")
COUNT_DAYS = re.compile(r"\bhow many (?:\w+ )?(?:trading )?(?:days|sessions)\b|\bnumber of (?:trading )?days\b")
_period_of_one = period_of
_compute_period_one = compute_period
_numbers_one = numbers
_card_period_one = card_period


def _part_span(year, a, b, words):
    months = [f"{year}-{k:02d}" for k in range(a, b + 1)]
    return (months[0], months[-1], months, f"the {words} of {year}")


def period_of(question):      # noqa: F811
    q = re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())
    found = [(m.group(1), m.group(2)) for m in PART_RE.finditer(q)]
    if not found:
        return _period_of_one(question)
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", q)})
    named = []
    for part, y in found:
        if y:
            named.append((part, int(y)))
        elif len(years) == 1:
            named.append((part, years[0]))
        else:
            raise NoData(f"the question names the {part} without one year it belongs to; this answer reads a part of a year it can date")
    words = {"h1": "first half", "h2": "second half", "q1": "first quarter", "q2": "second quarter", "q3": "third quarter", "q4": "fourth quarter"}
    named = sorted({(y, PARTS[p], words.get(p, p)) for p, y in named})
    if len(named) > 2:
        raise NoData("the question names more than two parts of a year; this answer sets one against another")
    y, (a, b), w = named[-1]
    span = _part_span(y, a, b, w)
    if len(named) == 1:
        return "span", span
    y0, (a0, b0), w0 = named[0]
    return "span", span + (_part_span(y0, a0, b0, w0),)


def compute_period(d, ent, per, in_dir, tbl="eia_fuel_spot_prices"):      # noqa: F811
    kind, key = per
    if kind == "span" and len(key) == 5:      # two parts named: the earlier is what the later is set against
        first, last, months, label, other = key
        rows, meta = _compute_period_one(d, ent, ("span", (first, last, months, label)), in_dir, tbl)
        p0, p1 = pd.Period(other[0], "M"), pd.Period(other[1], "M")
        a, b = p0.start_time.strftime("%Y-%m-%d"), p1.end_time.strftime("%Y-%m-%d")
        g = d[(d["day"] >= a) & (d["day"] <= b)]
        rows = [r for r in rows if r["role"] == "period"] + [{"role": "period_before", "day": r["day"], "usd": float(r["value"]), "table": tbl,
                                                               "read": r["retrieved_at"]} for _, r in g.iterrows()]
        held = {r["day"][:7] for r in rows if r["role"] == "period_before"}
        if not set(other[2]) <= held:
            raise NoData(f"the table holds no trading day of {WHICH[ent][0]} in {', '.join(sorted(set(other[2]) - held))}")
        meta["before"] = other[3]
        meta["asks"] = f"What was the mean spot price of {WHICH[ent][0]} over {label}, how did it move, and against {other[3]}?"
    else:
        rows, meta = _compute_period_one(d, ent, per, in_dir, tbl)
    return rows, meta


_compute_120 = compute


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_120(in_dir, question)
    q = (question or "").lower()
    lv = LEVEL_RE.search(q)
    if "label" in meta and COUNT_DAYS.search(q):
        if not lv:
            raise NoData("the question counts days and names no level in dollars; this answer counts the trading days above or below a level named")
        way = "below" if lv.group(1) in ("below", "under", "less than", "lower than") else "above"
        for r in rows:
            r["level_usd"], r["level_way"] = float(lv.group(2)), way
        meta["level"] = (way, float(lv.group(2)))
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_one(rows)
    if rows and "level_usd" in rows[0] and "days" in out:
        x, way = rows[0]["level_usd"], rows[0]["level_way"]

        def past(v):
            return v > x if way == "above" else v < x
        out["days_past"] = sum(1 for r in rows if r["role"] == "period" and past(r["usd"]))
        out["days_past_before"] = sum(1 for r in rows if r["role"] == "period_before" and past(r["usd"]))
    return out


def card_period(rows, meta, n):      # noqa: F811
    out = _card_period_one(rows, meta, n)
    if meta.get("level"):
        name, unit, _ = WHICH[meta["entity"]]
        way, x = meta["level"]
        lead = (f"{name} settled {way} USD {fmt(x, 2)} {unit[4:]} on {fmt(n['days_past'], 0)} of the {fmt(n['days'], 0)} trading days of {meta['label']}"
                + (f", against {fmt(n['days_past_before'], 0)} of {fmt(n['days_before'], 0)} in {meta['before']}" if n["days_before"] else ""))
        rest = out["subtitle"].split(" averaged ", 1)
        out["subtitle"] = lead + ("; it averaged " + rest[1] if len(rest) == 2 else "")
    return out


PY = PY.replace('''    sys.exit(0)
''', '''    if "level_usd" in d.columns and d["level_usd"].notna().any():      # session 23120: the trading days past a level named
        x, way = float(d["level_usd"].dropna().iloc[0]), d["level_way"].dropna().iloc[0]
        past = (d["usd"] > x) if way == "above" else (d["usd"] < x)
        print("days_past=%d" % (past & (d["role"] == "period")).sum())
        print("days_past_before=%d" % (past & (d["role"] == "period_before")).sum())
    sys.exit(0)
''', 1)


# chain 910 (session 23179, the sixteenth thirty's re04, a power trader's "What was the largest one-day move in the Henry Hub spot price during
# the first quarter of 2025, and on which day did it come?", given the quarter's mean, high and low). A month, a year or a span read by this
# answer gives, when the largest one-day move is asked, the largest change from one trading day of the period to the next (days without a
# published value are skipped, so a Monday is set against the Friday before): the largest either way, with the largest rise and the largest
# fall beside it; a rise or a fall asked leads. A tie goes to the earlier day. The first trading day of the period is not set against the day
# before the period
MOVE_DAY_179 = re.compile(r"\bone[- ]day\b|\bsingle[- ]day\b|\bdaily (?:move|change|swing|jump|rise|gain|increase|fall|drop|decline|decrease)|"
                          r"\bday[- ](?:to|over|on)[- ]day\b|\bin (?:a single|one|a) (?:trading )?day\b|\bfrom one (?:trading )?day to the next\b")
MOVE_BIG_179 = re.compile(r"\b(?:largest|biggest|greatest|sharpest|steepest|widest|most)\b")
MOVE_RISE_179 = re.compile(r"\b(?:rise|rose|gain|increase|jump|spike|climb|up)\b")
MOVE_FALL_179 = re.compile(r"\b(?:fall|fell|drop|decline|decrease|plunge|slide|down)\b")
_compute_179 = compute
_numbers_179 = numbers
_card_period_179 = card_period


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_179(in_dir, question)
    q = (question or "").lower()
    if not (MOVE_DAY_179.search(q) and MOVE_BIG_179.search(q)):
        return rows, meta
    if "label" not in meta:
        raise NoData("the question asks for the largest one-day move and names no month, year or part of a year; this answer reads the moves within "
                     "a period named")
    rise, fall = bool(MOVE_RISE_179.search(q)), bool(MOVE_FALL_179.search(q))
    asked = "rise" if rise and not fall else "fall" if fall and not rise else "move"
    for r in rows:
        r["move_asked"] = asked
    meta["move_asked"] = asked
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_179(rows)
    if not rows or "move_asked" not in rows[0] or "days" not in out:
        return out
    g = sorted([r for r in rows if r["role"] == "period"], key=lambda r: r["day"])
    if len(g) < 2:
        raise NoData("the period holds one trading day, so no one-day move")
    steps = [(g[i]["usd"] - g[i - 1]["usd"], g[i]["day"], g[i - 1]["day"], g[i - 1]["usd"]) for i in range(1, len(g))]
    big = min(steps, key=lambda s: (-abs(s[0]), s[1]))
    up = min(steps, key=lambda s: (-s[0], s[1]))
    dn = min(steps, key=lambda s: (s[0], s[1]))
    for k, s in (("largest_move", big), ("largest_rise", up), ("largest_fall", dn)):
        out.update({f"{k}_usd": round(s[0], 6), f"{k}_day": s[1], f"{k}_from_day": s[2],
                    f"{k}_pct": round(s[0] / s[3] * 100, 6) if s[3] else None})
    out["day_moves"] = len(steps)
    return out


def card_period(rows, meta, n):      # noqa: F811
    out = _card_period_179(rows, meta, n)
    if not meta.get("move_asked"):
        return out
    name, unit, _ = WHICH[meta["entity"]]
    u = unit[4:]

    def said(k):
        way = "a rise" if n[f"{k}_usd"] > 0 else "a fall" if n[f"{k}_usd"] < 0 else "no change"
        pct = f" ({fmt(abs(n[f'{k}_pct']), 1)}%)" if n[f"{k}_pct"] is not None else ""
        return f"{way} of USD {fmt(abs(n[f'{k}_usd']), 2)} {u}{pct} on {n[f'{k}_day']}, from the trading day before, {n[f'{k}_from_day']}"
    first = {"move": "largest_move", "rise": "largest_rise", "fall": "largest_fall"}[meta["move_asked"]]
    what = {"move": "largest one-day move", "rise": "largest one-day rise", "fall": "largest one-day fall"}[meta["move_asked"]]
    lead = f"{name}'s {what} over the {fmt(n['days'], 0)} trading days of {meta['label']} was {said(first)}"
    others = [k for k in ("largest_rise", "largest_fall") if k != first and n[k + "_day"] != n[first + "_day"]]
    if others:
        lead += "; " + "; ".join(f"its {k.replace('_', ' ')} USD {fmt(abs(n[k + '_usd']), 2)}"
                                 + (f" ({fmt(abs(n[k + '_pct']), 1)}%)" if n[k + "_pct"] is not None else "") + f" on {n[k + '_day']}" for k in others)
    rest = out["subtitle"].split(" averaged ", 1)
    out["subtitle"] = lead + ("; it averaged " + rest[1] if len(rest) == 2 else "")
    out["why"] += (f" A one-day move is the change from one trading day of {meta['label']} to the next held ({fmt(n['day_moves'], 0)} moves): a day "
                   "after a weekend or a holiday is set against the last trading day before it, and the first trading day of the period is not set "
                   "against the day before the period.")
    return out


PY = PY.replace('''    sys.exit(0)
''', '''    if "move_asked" in d.columns:      # session 23179: the largest move from one trading day of the period to the next
        s = g["usd"].diff().iloc[1:]
        prev = g["usd"].shift(1).iloc[1:]
        big = s.abs().idxmax()
        print("largest_move_usd=%.3f" % s[big])
        print("largest_rise_usd=%.3f" % s.max())
        print("largest_fall_usd=%.3f" % s.min())
        print("largest_move_pct=%.6f" % (s[big] / prev[big] * 100))
    sys.exit(0)
''', 1)


# chain 910 (session 23194, the seventeenth thirty's se03, a power trader's "On which day of 2024 did Henry Hub's daily spot price peak, and
# at what level?", given the year's mean with the peak at the end). A month, a year or a span read by this answer leads, when the question
# asks on which day (or when) the price peaked or was highest, with that day and its price, then the lowest day and the mean; the lowest
# leads when only it is asked. A tie goes to the earliest day (as the high and low always have)
DAY_ASKED_194 = re.compile(r"\b(?:which|what) (?:trading )?(?:day|date)\b|\bwhen\b|\bthe day (?:it|on which|when)\b")
HIGH_194 = re.compile(r"\b(?:peak|peaked|peaks|highest|high|top|topped|maximum|max|dearest|spiked)\b")
LOW_194 = re.compile(r"\b(?:lowest|low|bottom|bottomed|trough|minimum|min|cheapest)\b")
_card_period_194 = card_period


def card_period(rows, meta, n):      # noqa: F811
    out = _card_period_194(rows, meta, n)
    q = (meta.get("question_194") or "").lower()
    if meta.get("move_asked") or not DAY_ASKED_194.search(q):
        return out
    high, low = bool(HIGH_194.search(q)), bool(LOW_194.search(q))
    if not (high or low):
        return out
    name, unit, _ = WHICH[meta["entity"]]
    u = unit[4:]
    lo = f"USD {fmt(n['low_usd'], 2)} on {n['low_day']}"
    if low and not high:
        lead = f"{name} was at its lowest over the {fmt(n['days'], 0)} trading days of {meta['label']} on {n['low_day']}, USD {fmt(n['low_usd'], 2)} {u}; its highest USD {fmt(n['high_usd'], 2)} on {n['high_day']}"
    else:
        lead = f"{name} peaked over the {fmt(n['days'], 0)} trading days of {meta['label']} on {n['high_day']}, at USD {fmt(n['high_usd'], 2)} {u}; its lowest {lo}"
    rest = out["subtitle"].split(" averaged ", 1)
    tail = rest[1].split(", its highest USD ", 1)[0] if len(rest) == 2 else ""
    tail = tail.replace(f" over the {n['days']} trading days of {meta['label']}", "", 1)
    out["subtitle"] = lead + (f"; it averaged {tail}" if tail else "")
    out["why"] += " The highest and lowest are of the daily prices EIA publishes; a tie goes to the earliest day."
    return out


_compute_194 = compute


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_194(in_dir, question)
    meta["question_194"] = question or ""
    return rows, meta
