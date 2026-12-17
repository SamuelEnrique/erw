"""Research answer: how a US Treasury yield (2, 10 or 30 years, constant maturity) moved over a whole year: its first and last business day,
the change in percentage points, the year's mean, and its highest and lowest day.

Chain 910 (session 23088, the tenth thirty's lb07, "How far did the ten-year Treasury yield move over 2025?", given no answer). The Federal
Reserve Board's H.15 market yields on US Treasury securities at constant maturity, quoted on an investment basis, percent a year, as the
warehouse holds them (frb_treasury_yields, variable yield): the 2-, 10- and 30-year series, one value a business day. The question names one
maturity and at most one year; with no year, the latest whole year held, said so. A year is read only when it is over in the table (a
business day after it is held) and holds business days in each of its twelve months. How far the yield moved is the last business day's
yield less the first's, in percentage points and in basis points (a hundredth of a point); the year's highest and lowest day are given
beside it, a tie going to the earliest day, with the count of days that share it. A business day the Board lists with no value (a market
holiday) is not in the table and is not filled. The FRED copy of the same series (fred_treasury_yields) is not read: FRED's terms forbid
storing its content, and it was retired on the owner's ruling of 12 October 2026. A Treasury yield is not a rate a lender charges on a loan.
"""

import os
import re

import pandas as pd

from research_common import MONTH_SPAN, NoData, callout, do_file, fmt, month_span, read_table, refuse_part_of_year, table_line

NAME = "treasury_yield_year"
TITLE = "A TREASURY YIELD OVER A YEAR"
ASKS = ("How did the 2-, 10- or 30-year US Treasury yield move over a whole year: its first and last business day, the change in percentage "
        "points, its mean, and its highest and lowest day?")
EXAMPLE = "How far did the ten-year Treasury yield move over 2025?"
MATCH = [("treasury", "treasuries", "t note", "t-note", "t bond", "t-bond"), ("yield", "rate")]
AVOID = ("forecast", "future", "predict", "expect", "mortgage", "loan", "corporate", "municipal", "muni ", "tips", "inflation-protected",
         "inflation protected", "real yield", "breakeven", "auction", "etf", "fund", "price of the bond", "bond price", "duration")
PLACES = set()
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["frb_treasury_yields"]
CSV_NAME = "erw_2026_research_treasury_yield_year.csv"
MATURITY = {"frb:tcm_2y": ("the 2-year Treasury yield", "2-year", (" 2 year ", " two year ", " 2 yr ", " 2y ")),
            "frb:tcm_10y": ("the 10-year Treasury yield", "10-year", (" 10 year ", " ten year ", " 10 yr ", " 10y ")),
            "frb:tcm_30y": ("the 30-year Treasury yield", "30-year", (" 30 year ", " thirty year ", " 30 yr ", " 30y "))}
NOT_HELD = re.compile(r" (?:(?:1|one|3|three|6|six) month|(?:1|one|3|three|5|five|7|seven|20|twenty) year|t bill|treasury bills?|bills?) ")
MONTHS = re.compile(r"\b(january|february|march|april|june|july|august|september|october|november|december|may (?:19|20)\d\d)\b")


def read_question(question):
    """(entity, year or None)."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    other = NOT_HELD.search(q)
    if other:
        raise NoData(f"the question names a maturity not held ({other.group(0).strip()}); the warehouse holds the 2-, 10- and 30-year Treasury yields")
    named = [e for e, (_, _, words) in MATURITY.items() if any(w in q for w in words)]
    if not named:
        raise NoData("the question names no maturity; this answer reads the 2-, 10- or 30-year Treasury yield, one at a time")
    if len(named) > 1:
        raise NoData("the question names more than one maturity; this answer reads one yield, and the spread between two is not given")
    refuse_part_of_year(question, "a whole calendar year")
    month = MONTHS.search(q)
    if month:
        raise NoData(f"the question names a month ({month.group(1)}); this answer reads a whole calendar year")
    if re.search(r" (?:this|current) year | year to date | ytd | last 12 months | last twelve months | past 12 months | past twelve months ", q):
        raise NoData("the question asks for a year in progress or the last twelve months; this answer reads a whole calendar year")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one whole year")
    return named[0], (int(years[0]) if years else None)


def compute(in_dir=None, question=None):
    ent, year = read_question(question)
    name, short, _ = MATURITY[ent]
    d = read_table(TABLES[0], in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "yield"))
    if d.empty:
        raise NoData(f"no rows of {name}")
    d["day"] = d["ts_utc"].str[:10]
    d = d.drop_duplicates("day").sort_values("day")
    last_held = d["day"].iloc[-1]
    months = {}
    for x in d["day"]:
        months.setdefault(int(x[:4]), set()).add(x[5:7])
    whole = sorted(y for y, m in months.items() if len(m) == 12 and last_held > f"{y}-12-31")
    if year is None:
        if not whole:
            raise NoData(f"no whole year of {name} is held")
        year, kind = whole[-1], f"no year was named: the latest whole year held, {whole[-1]}"
    else:
        kind = f"the year named, {year}"
        if year not in months:
            raise NoData(f"{year} is not held: the table's business days run from {d['day'].iloc[0]} to {last_held}")
        if last_held <= f"{year}-12-31":
            raise NoData(f"{year} is not over in the table (its latest business day held is {last_held}); this answer reads a whole calendar year")
        if len(months[year]) < 12:
            raise NoData(f"{year} holds business days in {len(months[year])} of its twelve months; this answer reads a whole year")
    g = d[d["day"].str[:4] == str(year)]
    rows = [{"day": r["day"], "pct": float(r["value"]), "maturity": short, "series": r.get("node", ""), "table": TABLES[0], "read": r["retrieved_at"]}
            for _, r in g.iterrows()]
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "entity": ent, "year": year, "kind": kind,
                  "asks": f"How did {name} move over {year}: its first and last business day, the change, its mean, and its highest and lowest day? ({kind})"}


def numbers(rows):
    rs = sorted(rows, key=lambda r: r["day"])
    v = [r["pct"] for r in rs]
    hi, lo = max(v), min(v)
    hi_day = next(r["day"] for r in rs if r["pct"] == hi)      # a tie goes to the earliest day
    lo_day = next(r["day"] for r in rs if r["pct"] == lo)
    change = round(v[-1] - v[0], 6)
    return {"days": len(v), "first_day": rs[0]["day"], "first_pct": v[0], "last_day": rs[-1]["day"], "last_pct": v[-1],
            "change_pp": change, "change_bp": round(change * 100, 4), "mean_pct": sum(v) / len(v),
            "high_pct": hi, "high_day": hi_day, "high_count": v.count(hi), "low_pct": lo, "low_day": lo_day, "low_count": v.count(lo),
            "range_pp": round(hi - lo, 6)}


def _day(x, year=True):
    t = pd.Timestamp(x)
    return f"{t.day} {t.strftime('%B')}" + (f" {t.year}" if year else "")


def card(rows, meta, n):
    name, short, _ = MATURITY[meta["entity"]]
    y = meta["year"]
    ch = n["change_pp"]
    moved = (f"a {'rise' if ch > 0 else 'fall'} of {fmt(abs(ch), 2)} percentage point{'' if abs(ch) == 1 else 's'} ({fmt(abs(n['change_bp']), 0)} basis "
             f"point{'' if round(abs(n['change_bp'])) == 1 else 's'})" if ch else "no change")

    def ties(k):
        return f" (the earliest of {fmt(n[k], 0)} days at that yield)" if n[k] > 1 else ""
    sub = (f"{name[0].upper() + name[1:]} was {fmt(n['first_pct'], 2)}% on {_day(n['first_day'])}, the first business day of {y}, and "
           f"{fmt(n['last_pct'], 2)}% on {_day(n['last_day'], False)}, the last: {moved} over the year. Its highest day was {fmt(n['high_pct'], 2)}% "
           f"on {_day(n['high_day'], False)}{ties('high_count')} and its lowest {fmt(n['low_pct'], 2)}% on {_day(n['low_day'], False)}"
           f"{ties('low_count')}; it averaged {fmt(n['mean_pct'], 2)}% over the year's {fmt(n['days'], 0)} business days")
    series = rows[0]["series"] if rows else ""
    why = (f"The Federal Reserve Board's H.15 market yield on US Treasury securities at {short} constant maturity (series {series}), quoted on an "
           f"investment basis in percent a year, as the warehouse holds it (frb_treasury_yields, variable yield): one value a business day; "
           f"{meta['kind']}. A year is read only when it is over in the table and holds business days in each of its twelve months. How far the "
           "yield moved is the last business day's yield less the first's; a basis point is a hundredth of a percentage point. A tie for the highest "
           "or lowest day goes to the earliest. Business days the Board lists with no value (market holidays) are not in the table and are not "
           "filled. Left out: a Treasury yield is not a rate a lender charges on a loan, and the FRED copy of the series is not read (its terms "
           "forbid storing it).")
    by = {}
    for r in rows:
        s_, c = by.get(r["day"][:7], (0.0, 0))
        by[r["day"][:7]] = (s_ + r["pct"], c + 1)
    ks = sorted(by)
    chart = {"kind": "bars_free", "x": ks, "x_label": f"Month of {y}",
             "series": [{"name": f"{short} Treasury yield, mean of the month's business days, percent", "type": "line", "unit": "pct",
                         "values": [round(by[k][0] / by[k][1], 4) for k in ks]}],
             "y_left_label": "Percent a year", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{short} Treasury yield, {y}", "first business day", f"{fmt(n['first_pct'], 2)}%", "last business day",
                                 f"{fmt(n['last_pct'], 2)}%", "percent a year")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, treasury_yield_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip).sort_values("day")
v = d["pct"]
print("days=%%d" %% len(v))
print("first_pct=%%.4f" %% v.iloc[0])
print("last_pct=%%.4f" %% v.iloc[-1])
print("change_pp=%%.4f" %% (v.iloc[-1] - v.iloc[0]))      # the last business day less the first, in percentage points
print("change_bp=%%.2f" %% ((v.iloc[-1] - v.iloc[0]) * 100))
print("mean_pct=%%.6f" %% v.mean())
print("high_pct=%%.4f" %% v.max())
print("low_pct=%%.4f" %% v.min())
print("high_count=%%d" %% (v == v.max()).sum())
print("low_count=%%d" %% (v == v.min()).sum())
print("range_pp=%%.4f" %% (v.max() - v.min()))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, treasury_yield_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring pct, replace force",
        "sort day",
        'display "days=" _N',
        'display "first_pct=" %9.4f pct[1]',
        'display "last_pct=" %9.4f pct[_N]',
        'display "change_pp=" %9.4f pct[_N] - pct[1]',
        "summarize pct",
        'display "mean_pct=" %12.6f r(mean)',
        'display "high_pct=" %9.4f r(max)',
        'display "low_pct=" %9.4f r(min)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23112, the twelfth thirty's nb01, a private credit lender's "What was the average 10-year Treasury yield over July to
# September 2025?", refused for naming July): a span of two to twelve whole months named with its year ("July to September 2025") is read
# as a year is: its business days, the mean first (a span is asked for its average more than for its move), then its first and last day,
# the change, and its highest and lowest day. The span is read only when it is over in the table (a business day after it is held) and
# holds business days in each of its months. A single month is still refused, by name
ANY_MONTH = True
_compute_year = compute
_card_year = card


def compute(in_dir=None, question=None):      # noqa: F811
    span = month_span(question)
    if span is None:
        return _compute_year(in_dir, question)
    first, last, months, words = span
    rest = re.sub(r"\s+", " ", MONTH_SPAN.sub(" ", question or ""))
    ent, _ = read_question(rest)
    name, short, _ = MATURITY[ent]
    d = read_table(TABLES[0], in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "yield"))
    if d.empty:
        raise NoData(f"no rows of {name}")
    d["day"] = d["ts_utc"].str[:10]
    d = d.drop_duplicates("day").sort_values("day")
    last_held = d["day"].iloc[-1]
    if last_held <= f"{last}-31":
        raise NoData(f"{words} is not over in the table (its latest business day held is {last_held})")
    g = d[d["day"].str[:7].isin(months)]
    empty = [m for m in months if m not in set(g["day"].str[:7])]
    if empty:
        raise NoData(f"{words} holds no business day in {', '.join(empty)}; this answer reads every month of the span")
    rows = [{"day": r["day"], "pct": float(r["value"]), "maturity": short, "series": r.get("node", ""), "table": TABLES[0], "read": r["retrieved_at"]}
            for _, r in g.iterrows()]
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "entity": ent, "year": words, "span": words,
                  "kind": f"the months named, {words}",
                  "asks": f"What was {name}'s mean over {words}, and how did it move: its first and last business day, the change, and its highest "
                          f"and lowest day? (the months named, {words})"}


def card(rows, meta, n):      # noqa: F811
    out = _card_year(rows, meta, n)
    if not meta.get("span"):
        return out
    name, short, _ = MATURITY[meta["entity"]]
    w = meta["span"]
    ch = n["change_pp"]
    moved = (f"a {'rise' if ch > 0 else 'fall'} of {fmt(abs(ch), 2)} percentage point{'' if abs(ch) == 1 else 's'} ({fmt(abs(n['change_bp']), 0)} basis "
             f"point{'' if round(abs(n['change_bp'])) == 1 else 's'})" if ch else "no change")

    def ties(k):
        return f" (the earliest of {fmt(n[k], 0)} days at that yield)" if n[k] > 1 else ""
    out["subtitle"] = (f"{name[0].upper() + name[1:]} averaged {fmt(n['mean_pct'], 2)}% over the {fmt(n['days'], 0)} business days of {w}. It was "
                       f"{fmt(n['first_pct'], 2)}% on {_day(n['first_day'])}, the first, and {fmt(n['last_pct'], 2)}% on {_day(n['last_day'], False)}, "
                       f"the last: {moved}. Its highest day was {fmt(n['high_pct'], 2)}% on {_day(n['high_day'], False)}{ties('high_count')} and its "
                       f"lowest {fmt(n['low_pct'], 2)}% on {_day(n['low_day'], False)}{ties('low_count')}")
    out["why"] = out["why"].replace("A year is read only when it is over in the table and holds business days in each of its twelve months.",
                                    "A span of months is read only when it is over in the table and holds business days in each of its months; the "
                                    "mean is the plain mean of its business days.")
    return out


# chain 910 (session 23121, the thirteenth thirty's ob01, a private credit lender's "Which month of 2025 had the lowest average 2-year
# Treasury yield, and what was it?", given the year's first and last day). "Which month" asked of a whole year leads with the month whose
# business days' mean was lowest (or highest, as asked), and the other end beside it; the year's sentence follows. Every month of the year
# is ranked: the year is read only with business days in each of its twelve months
WHICH_MONTH = re.compile(r"\b(?:which|what|in which) (?:calendar )?month\b|\bmonth of (?:19|20)\d\d (?:had|saw|was|with)\b")
LOW_WORDS = re.compile(r"\b(?:lowest|least|smallest|bottom|cheapest|weakest|minimum)\b")
_compute_121 = compute
_numbers_121 = numbers
_card_121 = card


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_121(in_dir, question)
    q = (question or "").lower()
    if not meta.get("span") and WHICH_MONTH.search(q):
        meta["which_month"] = "min" if LOW_WORDS.search(q) else "max"
        for r in rows:
            r["month"] = r["day"][:7]
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_121(rows)
    if rows and "month" in rows[0]:
        by = {}
        for r in rows:
            by.setdefault(r["month"], []).append(r["pct"])
        means = {m: sum(v) / len(v) for m, v in by.items()}
        lo = min(means, key=lambda m: (means[m], m))
        hi = min(means, key=lambda m: (-means[m], m))      # a tie goes to the earlier month, as for the lowest
        out.update({"months_ranked": len(means), "month_low": lo, "month_low_pct": means[lo], "month_low_days": len(by[lo]),
                    "month_high": hi, "month_high_pct": means[hi], "month_high_days": len(by[hi])})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_121(rows, meta, n)
    if not meta.get("which_month") or "month_low" not in n:
        return out
    name = MATURITY[meta["entity"]][0]

    def mon(k):
        return pd.Timestamp(n[k] + "-01").strftime("%B %Y")
    a, b = ("low", "high") if meta["which_month"] == "min" else ("high", "low")
    word = {"low": "lowest", "high": "highest"}
    lead = (f"Of the {fmt(n['months_ranked'], 0)} months of {meta['year']}, {name}'s monthly average was {word[a]} in {mon('month_' + a)}, "
            f"{fmt(n['month_' + a + '_pct'], 2)}% (the mean of its {fmt(n['month_' + a + '_days'], 0)} business days), and {word[b]} in "
            f"{pd.Timestamp(n['month_' + b] + '-01').strftime('%B')}, {fmt(n['month_' + b + '_pct'], 2)}%. ")
    out["subtitle"] = lead + out["subtitle"]
    out["why"] += (" A month's average is the plain mean of its business days; the months are ranked by it, a tie going to the earlier month.")
    return out


PY = PY + '''if "month" in d.columns:      # session 23121: each month's mean of its business days, the lowest and the highest
    m = d.groupby("month")["pct"].mean()
    print("months_ranked=%d" % len(m))
    print("month_low_pct=%.6f" % m.min())
    print("month_high_pct=%.6f" % m.max())
'''


# chain 910 (session 23145, the fourteenth thirty's pb01, a lender's "Over 2025, what was the average gap between the 10-year and the 2-year
# Treasury yield, in basis points?", refused for naming two maturities). Two maturities named with a word of the gap between them (gap,
# spread, difference, curve, less, minus, over, above, below) are read on the business days both are held, each day the longer maturity's
# yield less the shorter's, in percentage points and basis points; the period is read as for one yield (a whole year, a span of months, or
# the latest whole year), each maturity's own floor applied. The gap's mean leads, then its widest and narrowest day, the days it was below
# zero (the curve inverted), and its first and last day. A day one series holds and the other does not is left out, said, and not filled
GAP_WORDS = re.compile(r"\b(?:gap|spread|difference|differential|curve|less|minus|over|above|below|between)\b")
_compute_145 = compute
_numbers_145 = numbers
_card_145 = card
_ORDER = ["frb:tcm_2y", "frb:tcm_10y", "frb:tcm_30y"]


def _two_maturities(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    named = [e for e, (_, _, words) in MATURITY.items() if any(w in q for w in words)]
    if len(named) != 2 or not GAP_WORDS.search(q):
        return None
    return q, sorted(named, key=_ORDER.index)


def compute(in_dir=None, question=None):      # noqa: F811
    two = _two_maturities(question)
    if two is None:
        return _compute_145(in_dir, question)
    q, (short_e, long_e) = two
    got = {}
    for keep, drop in ((short_e, long_e), (long_e, short_e)):
        qq = q
        for w in MATURITY[drop][2]:
            qq = qq.replace(w, " ")
        rows, meta = _compute_145(in_dir, qq)
        got[keep] = ({r["day"]: r for r in rows}, meta)
    s_rows, meta = got[short_e]
    l_rows, lmeta = got[long_e]
    if meta["year"] != lmeta["year"]:
        raise NoData(f"the two yields are read over different periods ({lmeta['year']} and {meta['year']}); this answer sets them on the same days")
    days = sorted(set(s_rows) & set(l_rows))
    if not days:
        raise NoData(f"no business day of {meta['year']} holds both yields")
    one = sorted(set(s_rows) ^ set(l_rows))
    rows = [{"day": x, "pct": round(l_rows[x]["pct"] - s_rows[x]["pct"], 6), "long_pct": l_rows[x]["pct"], "short_pct": s_rows[x]["pct"],
             "maturity": f"{MATURITY[long_e][1]} less {MATURITY[short_e][1]}", "series": f"{l_rows[x]['series']} less {s_rows[x]['series']}",
             "gap": True, "table": TABLES[0], "read": max(l_rows[x]["read"], s_rows[x]["read"])} for x in days]
    ln, sn = MATURITY[long_e][0], MATURITY[short_e][0]
    return rows, {"tables": meta["tables"], "entity": long_e, "short_entity": short_e, "year": meta["year"], "kind": meta["kind"],
                  "span": meta.get("span"), "gap": True, "one_only": one,
                  "asks": f"What was the gap between {ln} and {sn} over {meta['year']}, on average and at its widest and narrowest, in basis points?"}


def numbers(rows):      # noqa: F811
    out = _numbers_145(rows)
    if rows and rows[0].get("gap"):
        out["inverted_days"] = sum(1 for r in rows if r["pct"] < 0)
    return out


def card(rows, meta, n):      # noqa: F811
    if not meta.get("gap"):
        return _card_145(rows, meta, n)
    ln, ls = MATURITY[meta["entity"]][0], MATURITY[meta["entity"]][1]
    sn, ss = MATURITY[meta["short_entity"]][0], MATURITY[meta["short_entity"]][1]
    per = meta["year"]

    def bp(v):
        return f"{fmt(abs(v) * 100, 0)} basis point{'' if round(abs(v) * 100) == 1 else 's'}"

    def side(v):
        return "above" if v > 0 else "below" if v < 0 else "level with"
    m = n["mean_pct"]
    inv = n["inverted_days"]
    sub = (f"Over {per}, {ln} was on average {bp(m)} ({fmt(abs(m), 2)} percentage points) {side(m)} {sn}, the plain mean of the daily gap on "
           f"the {fmt(n['days'], 0)} business days both are held. The {ls} stood highest against the {ss} on {_day(n['high_day'])}, "
           f"{bp(n['high_pct'])} {side(n['high_pct'])}, and lowest on {_day(n['low_day'])}, {bp(n['low_pct'])} {side(n['low_pct'])}; "
           + (f"the {ls} was below the {ss} (the curve inverted) on {fmt(inv, 0)} day{'' if inv == 1 else 's'}" if inv else
              f"the {ls} was below the {ss} (the curve inverted) on no day")
           + f". It was {bp(n['first_pct'])} {side(n['first_pct'])} on the first business day and "
           f"{bp(n['last_pct'])} {side(n['last_pct'])} on the last")
    one = meta.get("one_only") or []
    why = (f"The Federal Reserve Board's H.15 market yields on US Treasury securities at {ls} and {ss} constant maturity, investment basis, percent "
           f"a year (frb_treasury_yields, variable yield); {meta['kind']}. Each business day's gap is the {ls} yield less the {ss}, the longer "
           "maturity less the shorter whatever order the question names them in; a basis point is a hundredth of a percentage point. The mean is "
           "the plain mean of the daily gaps; a tie for the highest or lowest day goes to the earliest. "
           + (f"{fmt(len(one), 0)} business day{'' if len(one) == 1 else 's'} held for one yield only {'is' if len(one) == 1 else 'are'} left out. "
              if one else "Every business day is held for both yields. ")
           + "Days the Board lists with no value (market holidays) are not in the table and are not filled. Left out: a Treasury yield is not a "
           "rate a lender charges on a loan.")
    by = {}
    for r in rows:
        s_, c = by.get(r["day"][:7], (0.0, 0))
        by[r["day"][:7]] = (s_ + r["pct"] * 100, c + 1)
    ks = sorted(by)
    chart = {"kind": "bars_free", "x": ks, "x_label": "Month",
             "series": [{"name": f"{ls} less {ss} Treasury yield, mean of the month's business days, basis points", "type": "line", "unit": "bp",
                         "values": [round(by[k][0] / by[k][1], 2) for k in ks]}],
             "y_left_label": "Basis points", "decimals": 0}
    return {"title": "THE GAP BETWEEN TWO TREASURY YIELDS", "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{ls} less {ss}, {per}", "mean", f"{fmt(m * 100, 0)} bp", "inverted days", fmt(inv, 0), "basis points")]}


PY = PY + '''if "gap" in d.columns:      # session 23145: each day's gap, the longer maturity less the shorter
    print("inverted_days=%d" % (d["pct"] < 0).sum())
'''


# chain 910 (session 23164, the fifteenth thirty's qb01, a private credit lender's "What did the 30-year Treasury yield average in the first half
# of 2025, against the second half?", refused as a part of a year). A half or a quarter of a year named ("the first half of 2025", "Q3 2025") is
# read as its span of months (session 23112's reading: its business days, the mean first). Two parts named are set against each other: each
# part's mean over its business days, and the second less the first in percentage points and basis points; a part with no year of its own
# takes the one year the question names. Each part is read only when it is over in the table and holds business days in each of its months
from q_spot_price import PART_RE as _PART_RE_164, PARTS as _PARTS_164
_MONTH_NAMES_164 = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
_PART_WORDS_164 = {"h1": "first half", "h2": "second half", "q1": "first quarter", "q2": "second quarter", "q3": "third quarter", "q4": "fourth quarter"}
_compute_164 = compute
_numbers_164 = numbers
_card_164 = card


def _parts_164(question):
    """[(part words, months words such as "January to June 2025")] for the parts of a year the question names, in order."""
    low = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower()))
    found = list(_PART_RE_164.finditer(low))
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", low)))
    out = []
    for m in found:
        y = m.group(2) or (years[0] if len(years) == 1 else None)
        if not y:
            raise NoData(f"the question names the {m.group(1)} without one year it belongs to; this answer reads a part of a year it can date")
        a, b = _PARTS_164[m.group(1)]
        out.append((f"the {_PART_WORDS_164.get(m.group(1), m.group(1))} of {y}", f"{_MONTH_NAMES_164[a - 1]} to {_MONTH_NAMES_164[b - 1]} {y}"))
    return out


def _without_parts_164(question):
    q = re.sub(r"\b(?:" + "|".join(sorted(_PARTS_164, key=len, reverse=True)) + r")\b(?: of(?: the year)?)?(?: (?:19|20)\d\d)?", " ", question or "",
               flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", re.sub(r"\b(?:19|20)\d\d\b", " ", q))


def compute(in_dir=None, question=None):      # noqa: F811
    parts = _parts_164(question)
    if not parts:
        return _compute_164(in_dir, question)
    if len(parts) > 2:
        raise NoData("the question names more than two parts of a year; this answer reads one, or sets two against each other")
    base = _without_parts_164(question)
    read = []
    for words, months in parts:
        rows, meta = _compute_164(in_dir, f"{base} over {months}")
        meta.update({"span": words, "year": words, "kind": f"the part of a year named, {words} ({months})"})
        read.append((words, rows, meta))
    if len(read) == 1:
        words, rows, meta = read[0]
        meta["asks"] = meta["asks"].replace(f"over {parts[0][1]}", f"over {words}")
        return rows, meta
    read.sort(key=lambda x: min(r["day"] for r in x[1]))      # the earlier part first: the difference is the later less the earlier
    (wa, ra, ma), (wb, rb, mb) = read
    if wa == wb:
        raise NoData(f"the question names {wa} twice; this answer sets two different parts of a year against each other")
    rows = [dict(r, period="a", period_words=wa) for r in ra] + [dict(r, period="b", period_words=wb) for r in rb]
    name = MATURITY[ma["entity"]][0]
    ma.update({"parts": (wa, wb), "kind": f"two parts of a year named, {wa} and {wb}",
               "asks": f"What did {name} average over {wa}, against {wb}?"})
    return rows, ma


def numbers(rows):      # noqa: F811
    if not rows or "period" not in rows[0]:
        return _numbers_164(rows)
    out = {}
    for p in ("a", "b"):
        v = [r["pct"] for r in rows if r["period"] == p]
        out[f"days_{p}"], out[f"mean_pct_{p}"] = len(v), sum(v) / len(v)
    out["mean_change_pp"] = round(out["mean_pct_b"] - out["mean_pct_a"], 6)
    out["mean_change_bp"] = round(out["mean_change_pp"] * 100, 4)
    return out


def card(rows, meta, n):      # noqa: F811
    if not meta.get("parts"):
        out = _card_164(rows, meta, n)
        if meta.get("kind", "").startswith("the part of a year named"):
            out["why"] += f" The part of a year is read as its months: {meta['kind'][len('the part of a year named, '):]}."
        return out
    wa, wb = meta["parts"]
    name, short, _ = MATURITY[meta["entity"]]
    ch = n["mean_change_pp"]
    bp = abs(n['mean_change_bp'])
    moved = (f"{fmt(bp, 1)} basis point{'' if round(bp, 1) == 1 else 's'} {'higher' if ch > 0 else 'lower'} in {wb} than in {wa} ({fmt(abs(ch), 3)} percentage points)" if ch else f"the same in both")
    sub = (f"{name[0].upper() + name[1:]} averaged {fmt(n['mean_pct_a'], 2)}% over the {fmt(n['days_a'], 0)} business days of {wa}, and "
           f"{fmt(n['mean_pct_b'], 2)}% over the {fmt(n['days_b'], 0)} of {wb}: {moved}")
    why = (f"The Federal Reserve Board's H.15 daily Treasury constant-maturity yields ({short}, frb_treasury_yields), each part of the year read "
           f"as its months ({meta['kind'][len('two parts of a year named, '):]}): the plain mean of its business days. Each part is read only when it "
           "is over in the table and holds business days in each of its months; no day is filled. The difference is the second part's mean less "
           "the first's.")
    chart = {"kind": "bars_free", "x": [wa, wb], "x_label": f"{short} Treasury yield", "y_left_label": "percent", "decimals": 2,
             "series": [{"name": "Mean yield, percent", "type": "bar", "unit": "%", "values": [round(n["mean_pct_a"], 4), round(n["mean_pct_b"], 4)]}]}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{short} Treasury yield", wa, f"{fmt(n['mean_pct_a'], 2)}%", wb, f"{fmt(n['mean_pct_b'], 2)}%")]}


PY = PY + '''if "period" in d.columns:      # session 23164: two parts of a year, each part's mean
    for p in ("a", "b"):
        v = d.loc[d["period"] == p, "pct"]
        print("days_%s=%d" % (p, len(v)))
        print("mean_pct_%s=%.6f" % (p, v.mean()))
    print("mean_change_pp=%.6f" % (d.loc[d["period"] == "b", "pct"].mean() - d.loc[d["period"] == "a", "pct"].mean()))
'''
