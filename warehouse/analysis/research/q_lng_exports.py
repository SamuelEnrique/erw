"""Research answer: how much liquefied natural gas the United States exported in a month (the one named, else the latest held), and from where.

Chain 840 (part D2, the twenty's o04). EIA's natural gas imports and exports, as the warehouse holds them
(eia_gas_trade_monthly): U.S. liquefied natural gas exports (series N9133US2, million cubic feet, each month; EIA's own
total, which includes small-scale exports beside the large terminals) and the LNG exports at each point of exit
(NGM_EPG0_ENG_Y<terminal>-Z00_MMCF, the point named in the row's node). The latest month of the total is set against the
same month a year before, and the terminals of that month are ranked. A day's rate is the month's volume over its days.
A month not held is not filled; the terminals' sum is not used for the total, which EIA gives.
"""

import calendar
import re
import os

import pandas as pd

from research_common import NoData, callout, do_file, fmt, named_month, read_table, table_line, pct_of

NAME = "lng_exports_month"
TITLE = "US LNG EXPORTS IN A MONTH"
ASKS = "How much liquefied natural gas did the United States export in a month (the one named, else the latest held), against a year before, and from which terminals?"
MATCH = [("lng", "liquefied natural gas", "liquefied gas"), ("export", "ship", "sent abroad")]
AVOID = ("application", "approv", "permit", "forecast", "capacity")
PLACES = set()
COVERS = set()
TAKES_QUESTION = True
ANY_MONTH = True      # chain 840 (D2, the sixty's i12): a month named with its year
ANY_YEAR = True       # chain 840 (the fifth twenty's f08): a year alone reads the year's twelve months against the year before
TABLES = ["eia_gas_trade_monthly"]
TOTAL = "eia:N9133US2"
TERMINAL = "eia:NGM_EPG0_ENG_Y"
CSV_NAME = "erw_2026_research_lng_exports_month.csv"


def days(month):
    y, m = int(month[:4]), int(month[5:7])
    return calendar.monthrange(y, m)[1]


DESTINATIONS = ("japan", "china", "korea", "taiwan", "india", "europe", "european", "united kingdom", " uk ", "britain", "france", "germany",
                "netherlands", "spain", "italy", "poland", "turkey", "egypt", "brazil", "chile", "mexico", "argentina", "asia",
                "which countr", "what countr", "destination", "where did", "where do", "where does", "where was", "where were")


def compute(in_dir=None, question=None):
    q = " " + " ".join((question or "").lower().split()) + " "
    hit = next((w.strip() for w in DESTINATIONS if w in q), None)
    if hit:
        # chain 840 (D2, window 2's row BW29): exports are held by terminal, not by destination
        raise NoData("US LNG exports are held in total and by terminal, not by destination country")
    d = read_table("eia_gas_trade_monthly", in_dir,
                   keep=lambda c: (c["variable"] == "export_volume") & ((c["entity"] == TOTAL) | c["entity"].str.startswith(TERMINAL)))
    tot = d[d["entity"] == TOTAL]
    if tot.empty:
        raise NoData("no rows of U.S. liquefied natural gas exports (N9133US2)")
    tot = tot.assign(month=tot["ts_utc"].str[:7])
    # chain 840 (window 2's row BW48): a terminal named is given its own figure, not only the country's total
    tq = " " + re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower()) + " "
    known = {}
    for _, r in d[d["entity"].str.startswith(TERMINAL)].drop_duplicates("entity").iterrows():
        nm = str(r.get("node") or "").replace(" Liquefied Natural Gas Exports to All Countries", "").replace(" Liquefied Natural Gas Exports", "")
        key = re.sub(r"[^a-z0-9 ]+", " ", nm.split(",")[0].lower()).strip()
        if key and f" {key} " in " " + " ".join(tq.split()) + " ":
            known[r["entity"]] = nm
    if len(known) > 1:
        raise NoData("the question names more than one terminal; this answer reads one, beside the US total")
    asked = named_month(question)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if not asked and not years and re.search(r"\b(?:latest|most recent|newest) (?:whole |full |calendar )?year\b|\blast (?:whole |full |calendar )?year held\b|\blast (?:whole|full) year\b", (question or "").lower()):
        # chain 840 (window 2's row BW70): "the latest year held" is the latest whole year, not the latest month
        whole_ = sorted(y for y in set(tot["month"].str[:4]) if (tot["month"].str[:4] == y).sum() == 12)
        if not whole_:
            raise NoData("no whole year of US LNG exports is held")
        years = [whole_[-1]]
    if not asked and years:
        if len(years) == 2 and int(years[1]) - int(years[0]) == 1:
            # chain 910 (session 23019, the second thirty's w02): "in 2025, against 2024" is the later year against the year before,
            # which is what this answer gives; it was refused as two years
            years = [years[1]]
        if len(years) > 1:
            raise NoData("the question names more than one year; this answer reads one, against the year before")
        y = int(years[0])
        rows = []
        for yy, role in ((y, "year"), (y - 1, "year_before")):
            g = tot[tot["month"].str[:4] == str(yy)]
            if len(g) != 12 and role == "year_before":      # chain 840 (window 2's row BW66): the year given, the change left out
                break
            if len(g) != 12:
                raise NoData(f"EIA's LNG exports for {yy} are not held for all twelve months ({len(g)} held)")
            for _, r in g.sort_values("month").iterrows():
                rows.append({"role": role, "month": r["month"], "entity": TOTAL, "where": "United States (EIA's total)", "mmcf": float(r["value"]),
                             "table": TABLES[0], "read": r["retrieved_at"]})
        if known:
            raise NoData("a terminal's exports are read for a month, not a year; the year is given for the US total only")
        return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "kind": "the year named", "year": y,
                      "asks": f"How much liquefied natural gas did the United States export in {y}, against {y - 1}?"}
    month = asked or tot["month"].max()
    if asked and asked not in set(tot["month"]):
        raise NoData(f"EIA's LNG exports for {pd.Period(asked, 'M').strftime('%B %Y')} are not held (the latest held is {pd.Period(tot['month'].max(), 'M').strftime('%B %Y')})")
    before = str(pd.Period(month, "M") - 12)
    yb = tot[tot["month"] == before]
    rows = []      # chain 840 (window 2's row BW66): a month whose year before is not held is given without the change
    for m, g in ((month, tot[tot["month"] == month]), (before, yb)) if not yb.empty else ((month, tot[tot["month"] == month]),):
        r = g.iloc[0]
        rows.append({"role": "total", "month": m, "entity": TOTAL, "where": "United States (EIA's total)", "mmcf": float(r["value"]), "table": TABLES[0],
                     "read": r["retrieved_at"]})
    t = d[d["entity"].str.startswith(TERMINAL) & (d["ts_utc"].str[:7] == month)]
    for _, r in t.iterrows():
        node = r.get("node") or r["entity"].split(":", 1)[1]      # the point's name as EIA gives it, else its series code
        where = str(node).replace(" Liquefied Natural Gas Exports to All Countries", "").replace(" Liquefied Natural Gas Exports", "")
        rows.append({"role": "terminal", "month": month, "entity": r["entity"], "where": where, "mmcf": float(r["value"]), "table": TABLES[0],
                     "read": r["retrieved_at"], "named": int(r["entity"] in known)})
    if known and not any(r.get("named") for r in rows):
        raise NoData(f"{next(iter(known.values()))} has no export figure held for {pd.Period(month, 'M').strftime('%B %Y')}")
    kind = "the month named" if asked else "no month was named: the latest month held"
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "kind": kind,
                  "asks": f"How much liquefied natural gas did the United States export in {pd.Period(month, 'M').strftime('%B %Y')}, against a year before, and from which terminals? ({kind})"}


def ordinal(k):
    return {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth", 10: "tenth"}.get(k, f"{k}th")


def numbers(rows):
    if any(r["role"] == "year" for r in rows):      # chain 840 (f08): a year against the year before
        out = {}
        for role, key in (("year", "year"), ("year_before", "prior")):
            g = [r for r in rows if r["role"] == role]
            if not g:      # chain 840 (BW66): the year before not held whole
                out["prior_label"] = str(int(out["year_label"]) - 1)
                out["change_pct"] = None
                return out
            mm = sum(r["mmcf"] for r in g)
            nd = sum(days(r["month"]) for r in g)
            out[f"{key}_mmcf"], out[f"{key}_bcf_d"], out[f"{key}_label"] = round(mm, 6), round(mm / 1000 / nd, 6), g[0]["month"][:4]
        out["change_pct"] = round((out["year_mmcf"] - out["prior_mmcf"]) / out["prior_mmcf"] * 100, 6) if out["prior_mmcf"] else None
        return out
    tt = sorted((r for r in rows if r["role"] == "total"), key=lambda r: r["month"], reverse=True)
    a, b = tt[0], (tt[1] if len(tt) > 1 else None)
    term = sorted((r for r in rows if r["role"] == "terminal"), key=lambda r: -r["mmcf"])
    out = {"month": a["month"], "total_mmcf": a["mmcf"], "total_bcf_d": round(a["mmcf"] / 1000 / days(a["month"]), 6), "terminals": len(term),
           "year_before_month": str(pd.Period(a["month"], "M") - 12), "change_pct": None}
    if b is not None:
        out.update({"year_before_mmcf": b["mmcf"], "year_before_bcf_d": round(b["mmcf"] / 1000 / days(b["month"]), 6),
                    "change_pct": round((a["mmcf"] - b["mmcf"]) / b["mmcf"] * 100, 6) if b["mmcf"] else None})
    nm = [r for r in term if r.get("named")]
    if nm:
        out["named_where"], out["named_mmcf"] = nm[0]["where"], nm[0]["mmcf"]
        out["named_share_pct"] = round(nm[0]["mmcf"] / a["mmcf"] * 100, 6) if a["mmcf"] else None
        out["named_rank"] = term.index(nm[0]) + 1
    for i, r in enumerate(term[:3], 1):
        out[f"top{i}_where"], out[f"top{i}_mmcf"] = r["where"], r["mmcf"]
        out[f"top{i}_share_pct"] = round(r["mmcf"] / a["mmcf"] * 100, 6) if a["mmcf"] else None
    return out


def card(rows, meta, n):
    if "year_mmcf" in n:      # chain 840 (f08)
        y, yb = n["year_label"], n["prior_label"]
        if "prior_mmcf" not in n:      # chain 840 (BW66)
            sub = (f"In {y} the United States exported {fmt(n['year_mmcf'] / 1000, 1)} billion cubic feet of LNG, {fmt(n['year_bcf_d'], 2)} Bcf a day "
                   f"({yb} is not held whole, so no change is given)")
        else:
            way = "up" if n["change_pct"] > 0 else "down" if n["change_pct"] < 0 else "unchanged"
            sub = (f"In {y} the United States exported {fmt(n['year_mmcf'] / 1000, 0)} billion cubic feet of LNG, {fmt(n['year_bcf_d'], 2)} Bcf a day, "
                   f"{way} {fmt(abs(pct_of(n['year_mmcf'], n['prior_mmcf'])), 1)}% on {yb} ({fmt(n['prior_mmcf'] / 1000, 0)} billion cubic feet, {fmt(n['prior_bcf_d'], 2)} Bcf a day)")
        why = (f"EIA's U.S. liquefied natural gas exports (N9133US2), the twelve months of {y}" + (f" and of {yb}" if "prior_mmcf" in n else "") + " summed; a day's rate is the year's volume "
               "over its days. Terminals are read for a month, not a year, so none is named here.")
        ms = [r for r in rows if r["role"] == "year"]
        chart = {"kind": "bars_free", "x": [r["month"] for r in ms], "x_label": f"Month of {y}",
                 "series": [{"name": "LNG exports, billion cubic feet", "type": "bar", "unit": "Bcf", "values": [round(r["mmcf"] / 1000, 1) for r in ms]}],
                 "y_left_label": "billion cubic feet", "decimals": 0}
        return {"title": "US LNG EXPORTS IN A YEAR", "subtitle": sub, "why": why, "chart": chart,
                "callouts": [callout("US LNG exports, a day", yb, f"{fmt(n['prior_bcf_d'], 2)} Bcf/d" if "prior_bcf_d" in n else "not held", y, f"{fmt(n['year_bcf_d'], 2)} Bcf/d")]}
    if "top1_where" not in n:
        raise NoData(f"no terminal's exports are held for {n['month']}")
    mname = pd.Period(n["month"], "M").strftime("%B %Y")
    yb = pd.Period(n["year_before_month"], "M").strftime("%B %Y")
    top = ", ".join(f"{n[f'top{i}_where']} {fmt(n[f'top{i}_share_pct'], 1)}%" for i in (1, 2, 3) if f"top{i}_where" in n)
    # chain 840 (BW66): a month under one billion cubic feet is given in million cubic feet, not "0.0 billion"
    vol = (f"{fmt(n['total_mmcf'] / 1000, 1)} billion cubic feet of LNG, {fmt(n['total_bcf_d'], 2)} Bcf a day" if n["total_mmcf"] >= 1000 else
           f"{fmt(n['total_mmcf'], 0)} million cubic feet of LNG, {fmt(n['total_bcf_d'] * 1000, 1)} million cubic feet a day")
    if "year_before_mmcf" in n:
        way = "up" if n["total_mmcf"] > n["year_before_mmcf"] else "down" if n["total_mmcf"] < n["year_before_mmcf"] else "unchanged"
        chg = f"{way} {fmt(abs(pct_of(n['total_mmcf'], n['year_before_mmcf'])), 1)}% on {yb}" if n["year_before_mmcf"] else f"against none in {yb}"
        sub = f"In {mname} the United States exported {vol}, {chg}; the largest terminals: {top}"
    else:      # chain 840 (BW66)
        sub = f"In {mname} the United States exported {vol} ({yb} is not held, so no change is given); the largest terminals: {top}"
    if "named_mmcf" in n:
        sub = (f"In {mname}, {n['named_where']} exported {fmt(n['named_mmcf'] / 1000, 1)} billion cubic feet of LNG "
               f"({fmt(n['named_mmcf'], 0)} million cubic feet), {fmt(n['named_share_pct'], 1)}% of the US total of {fmt(n['total_mmcf'] / 1000, 1)} "
               f"billion cubic feet, the {'' if n['named_rank'] == 1 else ordinal(n['named_rank']) + ' '}largest of {n['terminals']} points of exit with a figure")
    why = (f"EIA's U.S. liquefied natural gas exports (N9133US2): {fmt(n['total_mmcf'], 0)} million cubic feet in {mname}"
           + (f", {fmt(n['year_before_mmcf'], 0)} in {yb}. " if "year_before_mmcf" in n else f"; {yb} is not held. ")
           + f"A day's rate is the month's volume over its days. The terminals are EIA's points of exit for {mname} ({n['terminals']} with a figure), each "
           "as a share of EIA's total, which also counts small-scale exports.")
    term = sorted((r for r in rows if r["role"] == "terminal"), key=lambda r: -r["mmcf"])
    chart = {"kind": "bars_free", "x": [r["where"] for r in term], "x_label": f"Point of exit, {mname}",
             "series": [{"name": "LNG exports, billion cubic feet", "type": "bar", "unit": "Bcf", "values": [round(r["mmcf"] / 1000, 2) for r in term]}],
             "y_left_label": "billion cubic feet", "decimals": 1}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("US LNG exports, a day", yb, f"{fmt(n['year_before_bcf_d'], 2)} Bcf/d" if "year_before_bcf_d" in n else "not held", mname, f"{fmt(n['total_bcf_d'], 2)} Bcf/d")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, lng_exports_month). Python 3, pandas."""
import calendar
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype={"month": str})
ndays = lambda m: calendar.monthrange(int(m[:4]), int(m[5:7]))[1]
if (d["role"] == "year").any():      # a year against the year before
    for role, key in (("year", "year"), ("year_before", "prior")):
        g = d[d["role"] == role]
        if g.empty:      # the year before not held whole: no change
            sys.exit(0)
        print("%%s_mmcf=%%.3f" %% (key, g["mmcf"].sum()))
        print("%%s_bcf_d=%%.3f" %% (key, g["mmcf"].sum() / 1000 / sum(ndays(m) for m in g["month"])))
    a, b = d[d["role"] == "year"]["mmcf"].sum(), d[d["role"] == "year_before"]["mmcf"].sum()
    print("change_pct=%%.6f" %% ((a - b) / b * 100))
    sys.exit(0)
t = d[d["role"] == "total"].sort_values("month")
a = t.iloc[-1]
print("total_mmcf=%%.3f" %% a["mmcf"])
print("total_bcf_d=%%.3f" %% (a["mmcf"] / 1000 / ndays(a["month"])))
if len(t) > 1:      # the same month a year before, when held
    b = t.iloc[0]
    print("year_before_mmcf=%%.3f" %% b["mmcf"])
    print("change_pct=%%.6f" %% ((a["mmcf"] - b["mmcf"]) / b["mmcf"] * 100))
c = d[d["role"] == "terminal"].sort_values("mmcf", ascending=False)
for i in range(min(3, len(c))):
    print("top%%d_mmcf=%%.3f" %% (i + 1, c["mmcf"].iloc[i]))
    print("top%%d_share_pct=%%.6f" %% (i + 1, c["mmcf"].iloc[i] / a["mmcf"] * 100))
if "named" in c.columns and (c["named"] == 1).any():
    nm = c[c["named"] == 1].iloc[0]
    print("named_mmcf=%%.3f" %% nm["mmcf"])
    print("named_share_pct=%%.6f" %% (nm["mmcf"] / a["mmcf"] * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, lng_exports_month: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mmcf, replace force",
        'keep if role == "total"',
        "sort month",
        'display "total_mmcf=" %14.3f mmcf[_N]',
        'if _N == 2 display "year_before_mmcf=" %14.3f mmcf[1]',
        'if _N == 2 display "change_pct=" %9.6f (mmcf[2] - mmcf[1]) / mmcf[1] * 100',
    ])


SOURCE_PATH = os.path.abspath(__file__)
