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


# chain 910 (session 23142, the fourteenth thirty's pd04, a growth investor's "In which month of 2025 did US data center construction spending
# peak, at its seasonally adjusted annual rate?", given the year's total against the year before). Which month of one named year is read:
# the months of that year ranked, its highest and its lowest named. At the seasonally adjusted annual rate the Census Bureau publishes
# (value_put_in_place_saar) when the question names the rate or the adjustment; otherwise the value put in place in the month, not seasonally
# adjusted, and the card says so. The year must be whole in the table, and the year before it, as the year's answer reads them
WHICH_MONTH = re.compile(r"\b(?:which|what) month\b|\bthe month (?:in which|when|that)\b")
SAAR_ASKED = re.compile(r"\bseasonally adjusted\b|\bannual(?:ized)? rate\b|\bsaar\b")
LOW_ASKED = re.compile(r"\b(?:lowest|least|smallest|bottom|trough|weakest|slowest)\b")
_compute_142 = compute
_numbers_142 = numbers
_card_142 = card


def compute(in_dir=None, question=None):      # noqa: F811
    ql = (question or "").lower()
    try:
        rows, meta = _compute_142(in_dir, question)
    except NoData as e:
        if WHICH_MONTH.search(ql) and "this answer sets whole years one against the other" in str(e):
            raise NoData(str(e).replace("this answer sets whole years one against the other", "this answer ranks the months of a whole year")) from e
        raise
    if not (meta.get("years") and meta.get("one_year") and WHICH_MONTH.search(ql)):
        return rows, meta
    saar = bool(SAAR_ASKED.search(ql))
    if saar:
        s = read_table("census_c30_construction_monthly", in_dir,
                       keep=lambda c: (c["entity"] == ENTITY) & (c["variable"] == "value_put_in_place_saar"))
        held = {r["ts_utc"][:7]: float(r["value"]) for _, r in s.iterrows()}
        y = str(meta["years"][1])
        got = sum(1 for m in held if m[:4] == y)
        if got < 12:
            raise NoData(f"the table holds {got} of {y}'s twelve months at the seasonally adjusted annual rate; this answer ranks a whole year's months")
    for r in rows:
        r["rank_year"] = meta["years"][1] if r["window"] == "later" else None
        r["usd_saar"] = held.get(r["month"]) if saar else None
    meta.update({"month_rank": True, "saar": saar, "low": bool(LOW_ASKED.search(ql)),
                 "asks": f"In which month of {meta['years'][1]} was US private spending on data center construction highest, and lowest"
                         + (", at its seasonally adjusted annual rate?" if saar else ", as put in place in the month?")})
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_142(rows)
    if not rows or "rank_year" not in rows[0]:
        return out
    col = "usd_saar" if any(r.get("usd_saar") is not None for r in rows) else "usd"
    part = {r["month"]: r[col] for r in rows if r["rank_year"] is not None and r[col] is not None}
    hi = min(part, key=lambda m: (-part[m], m))
    lo = min(part, key=lambda m: (part[m], m))
    out.update({"rank_months": len(part), "peak_month": hi, "peak_usd": round(part[hi], 6), "low_month": lo, "low_usd": round(part[lo], 6)})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_142(rows, meta, n)
    if not meta.get("month_rank"):
        return out
    import pandas as _pd
    name = lambda ym: _pd.Timestamp(ym + "-01").strftime("%B")      # noqa: E731
    y = meta["years"][1]
    def at(k, first):
        v = f"USD {fmt(n[k + '_usd'] / 1e9, 1)} billion"
        if not first:
            return f"{name(n[k + '_month'])}, {v}"
        if meta["saar"]:
            return f"{name(n[k + '_month'])}, at a seasonally adjusted annual rate of {v}"
        return f"{name(n[k + '_month'])}, {v} put in place in the month (not seasonally adjusted)"
    if meta["low"]:
        sub = f"In {y}, US private spending on data center construction was lowest in {at('low', True)}; highest in {at('peak', False)}"
    else:
        sub = f"In {y}, US private spending on data center construction peaked in {at('peak', True)}; its lowest month was {at('low', False)}"
    out["subtitle"] = sub + f" ({fmt(n['rank_months'], 0)} months held). Over the whole year it was USD {fmt(n['later_usd'] / 1e9, 1)} billion"
    lead = ("The months are ranked at the seasonally adjusted annual rate the Census Bureau publishes (what a month's pace would come to over "
            "a year, with the seasons taken out); a month's own spending is about a twelfth of it. ") if meta["saar"] else (
            "The months are ranked by the value put in place in each month, not seasonally adjusted, so the seasons are in it; ask for the "
            "seasonally adjusted annual rate to take them out. ")
    out["why"] = lead + out["why"]
    return out


PY = PY + '''if "rank_year" in d.columns:      # session 23142: one year's months ranked
    col = "usd_saar" if d["usd_saar"].notna().any() else "usd"
    p = d[d["rank_year"].notna()].dropna(subset=[col]).sort_values("month")
    print("peak_usd=%.3f" % p[col].max())
    print("low_usd=%.3f" % p[col].min())
    print("peak_month=%s" % p.loc[p[col] == p[col].max(), "month"].iloc[0])
    print("low_month=%s" % p.loc[p[col] == p[col].min(), "month"].iloc[0])
    print("rank_months=%d" % len(p))
'''
