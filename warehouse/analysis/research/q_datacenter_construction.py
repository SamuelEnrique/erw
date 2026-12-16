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


# chain 910 (session 23177, the sixteenth thirty's rc03, a growth investor's "What was US data center construction spending in the latest
# month held, against the same month two years before?", given the twelve months against the twelve before). One month is set against the
# same month some years before: the latest month held, or a month named with its year, against the same month a number of years before
# (said in words or as a second year named; "the year before" or "a year earlier" is one). The value put in place in each month, not
# seasonally adjusted: the same month of two years has the same season, and the card says so. A month the table does not hold is named
SAME_MONTH_177 = re.compile(r"\bsame month\b|\bmonth\b.*\byear[- ](?:over|on)[- ]year\b|\byear[- ]ago month\b")
MONTH_NAMED_177 = re.compile(r"\b(january|february|march|april|may|june|july|august|september|october|november|december),? (?:of )?((?:19|20)\d\d)\b")
MONTH_NUM_177 = {m: i + 1 for i, m in enumerate(("january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
                                                  "november", "december"))}
YEARS_WORD_177 = {"a": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
YEARS_BACK_177 = re.compile(r"\b(a|one|two|three|four|five|six|seven|eight|nine|ten|\d{1,2}) years? (?:before|earlier|ago|prior|back)\b")
ONE_YEAR_177 = re.compile(r"\b(?:the )?(?:year before|previous year|prior year|last year|year earlier)\b|\byear[- ](?:over|on)[- ]year\b|\byear[- ]ago\b")
_compute_177 = compute
_numbers_177 = numbers
_card_177 = card


def compute(in_dir=None, question=None):      # noqa: F811
    ql = (question or "").lower()
    if not SAME_MONTH_177.search(ql):
        return _compute_177(in_dir, question)
    if SAAR_ASKED.search(ql):
        raise NoData("the question sets one month against the same month of another year at the seasonally adjusted annual rate; this answer "
                     "sets the value put in place in the two months, not seasonally adjusted (the same month of two years has the same season)")
    d = read_table("census_c30_construction_monthly", in_dir, keep=lambda c: (c["entity"] == ENTITY) & (c["variable"] == "value_put_in_place"))
    if d.empty:
        raise NoData("no data center construction rows")
    held = {r["ts_utc"][:7]: (float(r["value"]), r["retrieved_at"]) for _, r in d.iterrows()}
    named = MONTH_NAMED_177.search(ql)
    later = f"{int(named.group(2)):04d}-{MONTH_NUM_177[named.group(1)]:02d}" if named else max(held)
    other = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", ql)} - {int(later[:4])})
    back = YEARS_BACK_177.search(ql)
    if back:
        k = int(back.group(1)) if back.group(1).isdigit() else YEARS_WORD_177[back.group(1)]
    elif len(other) == 1 and other[0] < int(later[:4]):
        k = int(later[:4]) - other[0]
    elif ONE_YEAR_177.search(ql):
        k = 1
    else:
        raise NoData("the question sets a month against the same month of another year but names no year to set it against")
    if not 1 <= k <= 10:
        raise NoData(f"the question sets a month against the same month {k} years before; this answer reads one to ten years back")
    earlier = months_back(later, 12 * k)
    for m in (later, earlier):
        if m not in held:
            raise NoData(f"the table does not hold {m} (it runs from {min(held)} to {max(held)}); this answer sets one month held against the same "
                         "month of another year")
    rows = [{"month": m, "window": "later" if m == later else "earlier" if m == earlier else "", "usd": v, "table": TABLES[0], "read": r}
            for m, (v, r) in sorted(held.items())]
    import pandas as _pd
    name = lambda ym: _pd.Timestamp(ym + "-01").strftime("%B %Y")      # noqa: E731
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "pair": (earlier, later, k), "latest": not named,
                  "asks": f"How much US private spending on data center construction was put in place in {name(later)}, against {name(earlier)}?"}


def numbers(rows):      # noqa: F811
    out = _numbers_177(rows)
    pair = {r["window"]: r for r in rows if r["window"] in ("later", "earlier")}
    if len(pair) == 2 and sum(1 for r in rows if r["window"] == "later") == 1:      # session 23177: one month against the same month before
        a, b = pair["earlier"]["usd"], pair["later"]["usd"]
        out.update({"earlier_usd": round(a, 6), "later_usd": round(b, 6), "growth_pct": round((b - a) / a * 100, 6) if a else None,
                    "earlier_month": pair["earlier"]["month"], "later_month": pair["later"]["month"],
                    "years_apart": int(pair["later"]["month"][:4]) - int(pair["earlier"]["month"][:4])})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_177(rows, meta, n)
    if not meta.get("pair"):
        return out
    import pandas as _pd
    name = lambda ym: _pd.Timestamp(ym + "-01").strftime("%B %Y")      # noqa: E731
    k = n["years_apart"]
    ch = n["later_usd"] - n["earlier_usd"]
    way = "more" if ch > 0 else "less"
    apart = {1: "a year", 2: "two years", 3: "three years", 4: "four years", 5: "five years"}.get(k, f"{k} years")
    out["subtitle"] = (f"US private spending on data center construction was USD {fmt(n['later_usd'] / 1e9, 2)} billion put in place in "
                       f"{name(n['later_month'])}" + (" (the latest month held)" if meta["latest"] else "")
                       + f", USD {fmt(abs(ch) / 1e9, 2)} billion ({fmt(abs(n['growth_pct']), 1)}%) {way} than the USD {fmt(n['earlier_usd'] / 1e9, 2)} "
                       f"billion of {name(n['earlier_month'])}, {apart} before")
    out["why"] = (f"Census Bureau, construction spending (C30), private data centers, value put in place in the month, not seasonally adjusted: "
                  f"{name(n['later_month'])} USD {fmt(n['later_usd'] / 1e9, 3)} billion against {name(n['earlier_month'])} USD "
                  f"{fmt(n['earlier_usd'] / 1e9, 3)} billion. The same month of two years has the same season, so the months are compared as put in "
                  "place. Spending put in place is not capacity built; the Census Bureau revises recent months.")
    out["callouts"] = [callout("One month put in place", name(n["earlier_month"]), f"USD {fmt(n['earlier_usd'] / 1e9, 2)} bn",
                               name(n["later_month"]), f"USD {fmt(n['later_usd'] / 1e9, 2)} bn")] + out["callouts"][1:]
    return out
# session 23177: a month named passes the engine's span check here (ANY_MONTH) and is read only as one month against the same month of another
# year; a month named in any other question is refused by name (the whole years and the latest twelve months do not read a month)
ANY_MONTH = True
MONTH_WORD_177 = re.compile(r"\b(?:january|february|march|april|june|july|august|september|october|november|december)\b|\bmay,? (?:of )?(?:19|20)\d\d\b")
_compute_177b = compute


def compute(in_dir=None, question=None):      # noqa: F811
    ql = (question or "").lower()
    m = MONTH_WORD_177.search(ql)
    if m and not SAME_MONTH_177.search(ql):
        raise NoData(f"the question names {m.group(0)[0].upper() + m.group(0)[1:]}; this answer reads a month only against the same month of another year (it otherwise "
                     "reads whole calendar years, the months of one year ranked, or the latest twelve months)")
    return _compute_177b(in_dir, question)


# chain 910 (session 23196, the seventeenth thirty's sc03, a growth investor's "How did US data center construction spending over January to
# August 2026 compare with the same months of 2025, in percent?", refused for naming January). A span of months named with its year is set
# against the same months of an earlier year: a second year named, a number of years back, or "the year before" (one). The value put in place
# in the months summed, not seasonally adjusted: the same months of two years have the same seasons. Each month must be held; a span of more
# than twelve months is refused (research_common.month_span), and so is one asked at the seasonally adjusted annual rate
from research_common import month_span  # noqa: E402

SAME_SPAN_196 = re.compile(r"\bsame (?:months|period|span|stretch|part of the year)\b|\byear[- ](?:over|on)[- ]year\b|\bthe year before\b|"
                           r"\b(?:a|one|two|three|four|five|\d{1,2}) years? (?:before|earlier|ago|prior|back)\b|\bagainst\b|\bcompared?\b|\bversus\b|\bvs\b")
_compute_196 = compute
_numbers_196 = numbers
_card_196 = card


def compute(in_dir=None, question=None):      # noqa: F811
    ql = (question or "").lower()
    span = month_span(question)
    if not span or not SAME_SPAN_196.search(ql) or SAME_MONTH_177.search(ql):
        return _compute_196(in_dir, question)
    if SAAR_ASKED.search(ql):
        raise NoData("the question sets months against the same months of another year at the seasonally adjusted annual rate; this answer sums "
                     "the value put in place in the months, not seasonally adjusted (the same months of two years have the same seasons)")
    first, last, months, words = span
    other = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", ql)} - {int(m[:4]) for m in months})
    back = YEARS_BACK_177.search(ql)
    if back:
        k = int(back.group(1)) if back.group(1).isdigit() else YEARS_WORD_177[back.group(1)]
    elif len(other) == 1 and other[0] < int(last[:4]):
        k = int(last[:4]) - other[0]
    elif len(other) > 1:
        raise NoData("the question names more than one other year; this answer sets a span of months against the same months of one other year")
    elif ONE_YEAR_177.search(ql) or re.search(r"\bthe year before\b", ql):
        k = 1
    else:
        raise NoData("the question sets a span of months against the same months of another year but names no year to set it against")
    if not 1 <= k <= 10:
        raise NoData(f"the question sets months against the same months {k} years before; this answer reads one to ten years back")
    earlier = [months_back(m, 12 * k) for m in months]
    d = read_table("census_c30_construction_monthly", in_dir, keep=lambda c: (c["entity"] == ENTITY) & (c["variable"] == "value_put_in_place"))
    if d.empty:
        raise NoData("no data center construction rows")
    held = {r["ts_utc"][:7]: (float(r["value"]), r["retrieved_at"]) for _, r in d.iterrows()}
    gone = [m for m in months + earlier if m not in held]
    if gone:
        raise NoData(f"the table does not hold {gone[0]} (it runs from {min(held)} to {max(held)}); this answer sets months held against the same "
                     "months of another year")
    rows = [{"month": m, "window": "later" if m in months else "earlier" if m in earlier else "", "usd": v, "table": TABLES[0], "read": r,
             "span": words} for m, (v, r) in sorted(held.items())]
    import pandas as _pd
    t = lambda ym: _pd.Timestamp(ym + "-01")      # noqa: E731
    before = (f"{t(earlier[0]):%B} to {t(earlier[-1]):%B} {earlier[-1][:4]}" if earlier[0][:4] == earlier[-1][:4]
              else f"{t(earlier[0]):%B %Y} to {t(earlier[-1]):%B %Y}")
    return rows, {"tables": [table_line(x, in_dir) for x in TABLES], "span": (words, before, k, len(months)),
                  "asks": f"How much US private spending on data center construction was put in place over {words}, against {before}?"}


def numbers(rows):      # noqa: F811
    out = _numbers_196(rows)
    if not rows or not rows[0].get("span"):
        return out
    a = sum(r["usd"] for r in rows if r["window"] == "earlier")
    b = sum(r["usd"] for r in rows if r["window"] == "later")
    later = [r["month"] for r in rows if r["window"] == "later"]
    earlier = [r["month"] for r in rows if r["window"] == "earlier"]
    out.update({"earlier_usd": round(a, 6), "later_usd": round(b, 6), "growth_pct": round((b - a) / a * 100, 6) if a else None,
                "later_from": later[0], "later_to": later[-1], "earlier_from": earlier[0], "earlier_to": earlier[-1], "span_months": len(later)})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_196(rows, meta, n)
    if not meta.get("span"):
        return out
    words, before, k, count = meta["span"]
    ch = n["later_usd"] - n["earlier_usd"]
    way = "more" if ch > 0 else "less"
    out["subtitle"] = (f"US private spending on data center construction was USD {fmt(n['later_usd'] / 1e9, 1)} billion put in place over {words}, "
                       f"{fmt(abs(n['growth_pct']), 1)}% {way} than the USD {fmt(n['earlier_usd'] / 1e9, 1)} billion of {before} "
                       f"(USD {fmt(abs(ch) / 1e9, 1)} billion {way})")
    out["why"] = (f"Census Bureau, construction spending (C30), private data centers, value put in place in each month, not seasonally adjusted, "
                  f"summed over the {count} months: {words} USD {fmt(n['later_usd'] / 1e9, 3)} billion against {before} USD "
                  f"{fmt(n['earlier_usd'] / 1e9, 3)} billion. The same months of two years have the same seasons, so they are compared as put in "
                  "place. Spending put in place is not capacity built; the Census Bureau revises recent months.")
    out["callouts"] = [callout("Months put in place", before, f"USD {fmt(n['earlier_usd'] / 1e9, 1)} bn", words,
                               f"USD {fmt(n['later_usd'] / 1e9, 1)} bn")] + out["callouts"][1:]
    return out
