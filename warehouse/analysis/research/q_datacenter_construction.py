"""Research answer: how fast US private spending on data center construction is growing.

The Census Bureau's construction spending survey (C30), as the warehouse holds it (census_c30_construction_monthly), gives
the value of private construction put in place on data centers each month since January 2014 (entity
census_c30:private:data_center, variable value_put_in_place, not seasonally adjusted, USD). The twelve months that end
with the latest month held are added and compared with the twelve months before them; each whole calendar year is
added for the chart. A month the table does not hold is not filled: a window that lacks one is named and not compared.
The Census Bureau revises recent months.
"""

import os

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "datacenter_construction_growth"
TITLE = "US SPENDING ON DATA CENTER CONSTRUCTION"
ASKS = "How fast is US private spending on data center construction growing?"
MATCH = [("data center", "datacenter", "data centre"), ("construction", "spending", "spend", "spent", "build", "built")]
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = set()
COVERS = {"cost", "spend"}
TABLES = ["census_c30_construction_monthly"]
ENTITY = "census_c30:private:data_center"
CSV_NAME = "erw_2026_research_datacenter_construction_growth.csv"


def months_back(ym, k):
    y, m = int(ym[:4]), int(ym[5:7]) - k
    while m <= 0:
        m += 12
        y -= 1
    return f"{y:04d}-{m:02d}"


def compute(in_dir=None):
    d = read_table("census_c30_construction_monthly", in_dir, keep=lambda c: (c["entity"] == ENTITY) & (c["variable"] == "value_put_in_place"))
    if d.empty:
        raise NoData("no data center construction rows")
    held = {r["ts_utc"][:7]: (float(r["value"]), r["retrieved_at"]) for _, r in d.iterrows()}
    last = max(held)
    later = [months_back(last, k) for k in range(11, -1, -1)]
    earlier = [months_back(m, 12) for m in later]
    rows = []
    for m in sorted(held):
        window = "later" if m in later else ("earlier" if m in earlier else "")
        rows.append({"month": m, "window": window, "usd": held[m][0], "table": TABLES[0], "read": held[m][1]})
    for w, ms in (("later", later), ("earlier", earlier)):
        for m in ms:
            if m not in held:
                rows.append({"month": m, "window": w, "usd": None, "table": TABLES[0], "read": None})
    return sorted(rows, key=lambda r: r["month"]), {"tables": [table_line(t, in_dir) for t in TABLES]}


def numbers(rows):
    out = {}
    for w in ("later", "earlier"):
        part = [r for r in rows if r["window"] == w]
        whole = len(part) == 12 and all(r["usd"] is not None for r in part)
        out[f"{w}_usd"] = round(sum(r["usd"] for r in part), 6) if whole else None
        out[f"{w}_from"], out[f"{w}_to"] = part[0]["month"], part[-1]["month"]
    a, b = out["earlier_usd"], out["later_usd"]
    out["growth_pct"] = round((b - a) / a * 100, 6) if a and b is not None else None
    years = sorted({r["month"][:4] for r in rows})
    full = [y for y in years if sum(1 for r in rows if r["month"][:4] == y and r["usd"] is not None) == 12]
    first, lastfull = full[0], full[-1]
    out["first_year"], out["first_year_usd"] = int(first), round(sum(r["usd"] for r in rows if r["month"][:4] == first), 6)
    out["last_full_year"], out["last_full_year_usd"] = int(lastfull), round(sum(r["usd"] for r in rows if r["month"][:4] == lastfull), 6)
    return out


def card(rows, meta, n):
    sub = (f"US private spending on data center construction was USD {fmt(n['later_usd'] / 1e9, 1)} billion in the twelve months to {n['later_to']}, "
           f"{fmt(n['growth_pct'], 0)}% more than the USD {fmt(n['earlier_usd'] / 1e9, 1)} billion of the twelve months before")
    why = (f"Census Bureau, construction spending (C30), private data centers, value put in place, not seasonally adjusted: {n['later_from']} to "
           f"{n['later_to']} USD {fmt(n['later_usd'] / 1e9, 2)} billion against {n['earlier_from']} to {n['earlier_to']} USD {fmt(n['earlier_usd'] / 1e9, 2)} billion. "
           f"Whole years: USD {fmt(n['first_year_usd'] / 1e9, 2)} billion in {n['first_year']}, USD {fmt(n['last_full_year_usd'] / 1e9, 2)} billion in "
           f"{n['last_full_year']}. Spending put in place is not capacity built; the Census Bureau revises recent months.")
    years = sorted({r["month"][:4] for r in rows if sum(1 for x in rows if x["month"][:4] == r["month"][:4] and x["usd"] is not None) == 12})
    chart = {"kind": "bars_free", "x": years, "x_label": "Year",
             "series": [{"name": "Private data center construction put in place, USD billion", "type": "bar", "unit": "USD billion",
                         "values": [round(sum(r["usd"] for r in rows if r["month"][:4] == y) / 1e9, 2) for y in years]}],
             "y_left_label": "USD billion", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Twelve months put in place", n["earlier_to"], f"USD {fmt(n['earlier_usd'] / 1e9, 1)} bn", n["later_to"], f"USD {fmt(n['later_usd'] / 1e9, 1)} bn"),
                         callout("Whole years", str(n["first_year"]), f"USD {fmt(n['first_year_usd'] / 1e9, 1)} bn", str(n["last_full_year"]), f"USD {fmt(n['last_full_year_usd'] / 1e9, 1)} bn")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, datacenter_construction_growth). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, keep_default_na=False, na_values=[""], dtype={"month": str})
a = d.loc[d["window"] == "earlier", "usd"].sum()
b = d.loc[d["window"] == "later", "usd"].sum()
print("earlier_usd=%%.3f" %% a)
print("later_usd=%%.3f" %% b)
print("growth_pct=%%.6f" %% ((b - a) / a * 100))
d["year"] = d["month"].str[:4]
full = d.dropna(subset=["usd"]).groupby("year")["usd"].agg(["count", "sum"])
full = full[full["count"] == 12]
print("first_year_usd=%%.3f" %% full["sum"].iloc[0])
print("last_full_year_usd=%%.3f" %% full["sum"].iloc[-1])
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, datacenter_construction_growth: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring usd, replace force",
        'summarize usd if window == "earlier"',
        "scalar a = r(sum)",
        'summarize usd if window == "later"',
        "scalar b = r(sum)",
        'display "earlier_usd=" %18.3f a',
        'display "later_usd=" %18.3f b',
        'display "growth_pct=" %9.6f (b - a) / a * 100',
        "gen year = substr(month, 1, 4)",
        "collapse (sum) usd (count) n=usd, by(year)",
        "list year usd if n == 12, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23018, the fourth twenty's p17): "in each of the last three years" was given the latest twelve months
AVOID = tuple(globals().get("AVOID", ())) + ("each of the last", "each year", "every year", "year by year", "by year")


# chain 910 (session 23116, the twelfth thirty's nc03, a growth investor's "How much did US data center construction spending grow from 2024
# to 2025, in dollars and percent?", refused for naming 2024): calendar years are read. Two years named are set one against the other (the
# later against the earlier); one year named is set against the year before it. Each year is read only when the table holds its twelve
# months; the dollars and the percent are both given. With no year named the answer reads the latest twelve months, as before
import re  # noqa: E402

TAKES_QUESTION = True
ANY_YEAR = True
_compute_latest = compute
_card_latest = card


def compute(in_dir=None, question=None):      # noqa: F811
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", question or "")})
    if not years:
        return _compute_latest(in_dir)
    if len(years) > 2:
        raise NoData("the question names more than two years; this answer sets one calendar year against another")
    a, b = (years[0] - 1, years[0]) if len(years) == 1 else (years[0], years[1])
    d = read_table("census_c30_construction_monthly", in_dir, keep=lambda c: (c["entity"] == ENTITY) & (c["variable"] == "value_put_in_place"))
    if d.empty:
        raise NoData("no data center construction rows")
    held = {r["ts_utc"][:7]: (float(r["value"]), r["retrieved_at"]) for _, r in d.iterrows()}
    for y in (a, b):
        got = sum(1 for m in held if m[:4] == str(y))
        if got < 12:
            raise NoData(f"the table holds {got} of {y}'s twelve months (it runs from {min(held)} to {max(held)}); this answer sets whole years "
                         "one against the other")
    rows = [{"month": m, "window": "later" if m[:4] == str(b) else "earlier" if m[:4] == str(a) else "", "usd": v, "table": TABLES[0], "read": r}
            for m, (v, r) in sorted(held.items())]
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "years": (a, b), "one_year": len(years) == 1,
                  "asks": f"How much did US private spending on data center construction change from {a} to {b}, in dollars and percent?"}


def card(rows, meta, n):      # noqa: F811
    out = _card_latest(rows, meta, n)
    if not meta.get("years"):
        return out
    a, b = meta["years"]
    ch = n["later_usd"] - n["earlier_usd"]
    way = "more" if ch > 0 else "less"
    out["subtitle"] = (f"US private spending on data center construction was USD {fmt(n['later_usd'] / 1e9, 1)} billion in {b}, USD "
                       f"{fmt(abs(ch) / 1e9, 1)} billion ({fmt(abs(n['growth_pct']), 1)}%) {way} than the USD {fmt(n['earlier_usd'] / 1e9, 1)} billion of {a}"
                       + (f" (the question names {b} alone, so it is set against the year before)" if meta["one_year"] else ""))
    out["why"] = out["why"].replace(f"{n['later_from']} to {n['later_to']} USD", f"the calendar year {b} ({n['later_from']} to {n['later_to']}) USD", 1)
    return out
