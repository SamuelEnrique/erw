"""Research answer: the share of a grid's available wind or solar output it curtailed, over a span of months, a part of a year, a month or a year.

Chain 910 (session 23170, the fifteenth thirty's qd01, a venture investor's "What share of CAISO's solar output was curtailed from March to May
2025?", taken by no answer: the curtailment answers give MWh and leave a share to none, and the wind and solar share answer reads generation and
leaves curtailment out). The ERW's monthly curtailment table (iso_curtailment_monthly, docs/methods/curtailment.md), with the share as that
method defines it for every grid that has one: curtailed MWh over curtailed plus produced MWh, the operator's figures on both sides for CAISO.
For CAISO one fuel is read from its own monthly figures (curtailed_solar_mwh over itself plus solar_generation_mwh; wind the same), held to
December 2025 (CAISO's Production sheet); wind and solar together from the method's share variables (share_curtailed_mwh, share_output_mwh),
held into 2026. For the Southwest Power Pool only wind and solar together are held as a share (its output is EIA-930's); one fuel is refused by
name. The period's share is the period's curtailed MWh over its curtailed plus produced MWh (the months added, never their shares averaged),
read only when every one of its months holds both figures. ERCOT's curtailment is not held as CAISO's and SPP's are, and is refused by name.
"""

import os
import re

import pandas as pd

from q_spot_price import PART_RE, PARTS
from research_common import NoData, callout, do_file, fmt, month_span, named_month, read_table, table_line

NAME = "curtailment_share"
TITLE = "THE SHARE OF A GRID'S WIND AND SOLAR OUTPUT CURTAILED"
ASKS = ("What share of CAISO's (or the Southwest Power Pool's) available wind or solar output was curtailed over a span of months, a part of a "
        "year, a month or a year?")
EXAMPLE = "What share of CAISO's solar output was curtailed from March to May 2025?"
MATCH = [("curtail",), ("caiso", "california", "spp", "southwest power pool", "ercot", "texas"),
         ("share", "percent", "proportion", "fraction", "what part", "how much of", "rate of curtailment", "curtailment rate")]
AVOID = ("price", "batter", " paid", " pay ", " cost", "dollar", "co2", "carbon", "emission", "forecast", "rise fastest", "fastest", "hours",
         " hour ", "hour of", "days", " day ", "local", "system-wide", "reason", "economic", "manual", "redispatch", "share of days",
         "percent of days", "share of the days")
PLACES = {"caiso", "california", "spp", "southwest power pool", "ercot", "texas"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
TABLES = ["iso_curtailment_monthly"]
GRIDS = {"caiso:ISO": ("CAISO", (" caiso ", " california ")), "spp:SPP": ("the Southwest Power Pool", (" spp ", " southwest power pool "))}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
PART_WORDS = {"h1": "first half", "h2": "second half", "q1": "first quarter", "q2": "second quarter", "q3": "third quarter", "q4": "fourth quarter"}
CSV_NAME = "erw_2026_research_curtailment_share.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    if re.search(r" (?:ercot|texas) ", q):
        raise NoData("ERCOT's curtailment is not held as CAISO's and the Southwest Power Pool's are: the ERW holds an estimate of ERCOT's output "
                     "below its resources' limits, not a curtailment figure of ERCOT's, and gives no share of it here")
    grids = [e for e, (_, words) in GRIDS.items() if any(w in q for w in words)]
    if len(grids) != 1:
        raise NoData("the question names no grid this answer reads (CAISO or the Southwest Power Pool), or more than one")
    fuels = [f for f in ("solar", "wind") if f" {f} " in q]
    fuel = fuels[0] if len(fuels) == 1 else "both"
    if grids[0] == "spp:SPP" and fuel != "both":
        raise NoData(f"the Southwest Power Pool's share is held for wind and solar together (its output is EIA-930's), not for {fuel} alone")
    return grids[0], fuel


def period_of(question):
    """([months 'YYYY-MM'], words), or None when no period is named."""
    low = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower()))
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", low)))
    parts = list(PART_RE.finditer(low))
    if parts:
        if len(parts) > 1:
            raise NoData("the question names more than one part of a year; this answer reads one period")
        m = parts[0]
        y = m.group(2) or (years[0] if len(years) == 1 else None)
        if not y:
            raise NoData(f"the question names the {m.group(1)} without one year it belongs to")
        a, b = PARTS[m.group(1)]
        return [f"{y}-{k:02d}" for k in range(a, b + 1)], f"the {PART_WORDS.get(m.group(1), m.group(1))} of {y}"
    span = month_span(question)
    if span:
        first, last, months, words = span
        return list(months), words
    month = named_month(question)
    if month:
        return [month], pd.Period(month, "M").strftime("%B %Y")
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one period")
    if years:
        return [f"{years[0]}-{k:02d}" for k in range(1, 13)], years[0]
    return None


def compute(in_dir=None, question=None):
    grid, fuel = read_question(question)
    name = GRIDS[grid][0]
    cur, out = ((f"curtailed_{fuel}_mwh", f"{fuel}_generation_mwh") if fuel != "both" else ("share_curtailed_mwh", "share_output_mwh"))
    d = read_table(TABLES[0], in_dir, keep=lambda c: (c["entity"] == grid) & c["variable"].isin([cur, out]))
    if d.empty:
        raise NoData(f"no rows of {name}'s {cur} and {out}")
    d["month"] = d["ts_utc"].str[:7]
    d = d.drop_duplicates(["variable", "month"])
    val = {(r["variable"], r["month"]): (float(r["value"]), r["retrieved_at"]) for _, r in d.iterrows()}
    both = sorted(m for m in {m for _, m in val} if (cur, m) in val and (out, m) in val)
    per = period_of(question)
    if per is None:
        years = sorted({m[:4] for m in both if all(f"{m[:4]}-{k:02d}" in both for k in range(1, 13))})
        if not years:
            raise NoData(f"no whole year holds {name}'s curtailed and produced {fuel if fuel != 'both' else 'wind and solar'} MWh")
        months, label, kind = [f"{years[-1]}-{k:02d}" for k in range(1, 13)], years[-1], "no period was named: the latest whole year held"
    else:
        months, label = per
        kind = "the period named"
    lack = [m for m in months if m not in both]
    if lack:
        what = f"{fuel} " if fuel != "both" else "wind and solar "
        raise NoData((f"{name}'s curtailed and produced {what}MWh are not both held for {label}" if len(months) == 1 else f"{name}'s curtailed and produced {what}MWh are not both held for every month of {label} (not for "
                     f"{', '.join(pd.Period(m, 'M').strftime('%B %Y') for m in lack[:4])}{' and others' if len(lack) > 4 else ''})")
                     + ("; CAISO's own output by fuel is held to December 2025, and wind and solar together after it" if grid == "caiso:ISO" and fuel != "both" else ""))
    rows = [{"grid": name, "month": m, "fuel": fuel, "curtailed_mwh": val[(cur, m)][0], "output_mwh": val[(out, m)][0],
             "curtailed_variable": cur, "output_variable": out, "table": TABLES[0], "read": max(val[(cur, m)][1], val[(out, m)][1])} for m in months]
    what = "solar" if fuel == "solar" else "wind" if fuel == "wind" else "wind and solar"
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "grid": grid, "name": name, "fuel": fuel, "what": what, "label": label, "kind": kind,
                  "asks": f"What share of {name}'s available {what} output (curtailed plus produced) was curtailed over {label}? ({kind})"}


def numbers(rows):
    c = sum(r["curtailed_mwh"] for r in rows)
    o = sum(r["output_mwh"] for r in rows)
    shares = [(r["curtailed_mwh"] / (r["curtailed_mwh"] + r["output_mwh"]) * 100 if r["curtailed_mwh"] + r["output_mwh"] else 0.0, r["month"]) for r in rows]
    hi = max(shares, key=lambda x: x[0])      # a tie goes to the earliest month
    return {"months": len(rows), "curtailed_mwh": round(c, 6), "output_mwh": round(o, 6), "share_pct": round(c / (c + o) * 100, 6) if c + o else None,
            "share_of_output_pct": round(c / o * 100, 6) if o else None, "top_month": hi[1], "top_month_share_pct": round(hi[0], 6)}


def card(rows, meta, n):
    name = meta["name"][0].upper() + meta["name"][1:]
    sub = (f"{name} curtailed {fmt(n['share_pct'], 1)}% of its available {meta['what']} output over {meta['label']}: {fmt(n['curtailed_mwh'] / 1e6, 2)} "
           f"million MWh curtailed against {fmt(n['output_mwh'] / 1e6, 2)} million MWh produced"
           + (f". The highest month was {pd.Period(n['top_month'], 'M').strftime('%B %Y')}, at {fmt(n['top_month_share_pct'], 1)}%" if n["months"] > 1 else ""))
    src = ("CAISO's own figures on both sides" if meta["grid"] == "caiso:ISO" else "SPP's curtailment over EIA-930's hourly wind and solar net "
           "generation for SPP in the same hours")
    why = (f"The ERW's monthly curtailment table ({TABLES[0]}, docs/methods/curtailment.md): {src}. The share is curtailed MWh over curtailed plus "
           f"produced MWh, the method's own definition: the output that could have been produced. Over the produced MWh alone it would be "
           f"{fmt(n['share_of_output_pct'], 1)}%. The period's share is its months' curtailed MWh over their curtailed plus produced MWh, not their "
           "shares averaged, and every month of the period holds both figures; none is filled. Curtailment here is every reason together (local "
           "and system).")
    if meta["grid"] == "caiso:ISO" and meta["fuel"] != "both":
        why += f" The {meta['fuel']} output is CAISO's Production sheet, five-minute, summed by month; CAISO does not count curtailed energy in it."
    chart = {"kind": "bars_free", "x": [r["month"] for r in rows], "x_label": f"Month, {meta['name']}, {meta['what']}",
             "series": [{"name": "Share of available output curtailed, %", "type": "bar", "unit": "%",
                         "values": [round(r["curtailed_mwh"] / (r["curtailed_mwh"] + r["output_mwh"]) * 100, 2) if r["curtailed_mwh"] + r["output_mwh"] else 0
                                    for r in rows]}],
             "y_left_label": "percent", "decimals": 1}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{name}, {meta['what']}, {meta['label']}", "curtailed, million MWh", fmt(n["curtailed_mwh"] / 1e6, 2),
                                 "share of available output", f"{fmt(n['share_pct'], 1)}%")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_share). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
c, o = d["curtailed_mwh"].sum(), d["output_mwh"].sum()
print("months=%%d" %% len(d))
print("curtailed_mwh=%%.3f" %% c)
print("output_mwh=%%.3f" %% o)
print("share_pct=%%.6f" %% (c / (c + o) * 100))
print("share_of_output_pct=%%.6f" %% (c / o * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, curtailment_share: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring curtailed_mwh output_mwh, replace force",
        "collapse (sum) curtailed_mwh output_mwh",
        'display "share_pct=" %12.6f 100 * curtailed_mwh[1] / (curtailed_mwh[1] + output_mwh[1])',
    ])


SOURCE_PATH = os.path.abspath(__file__)
