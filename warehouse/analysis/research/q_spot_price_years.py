"""Research answer: what WTI crude, Brent crude or Henry Hub natural gas averaged in each of the last whole years, and the largest change from one year to the next.

Chain 910 (session 23012, the thirty's l04, which the one-day spot card had answered with the latest day). EIA's daily spot
prices as the warehouse holds them (eia_fuel_spot_prices, variable spot_price): WTI at Cushing (RWTC) and Brent (RBRTE) in
USD per barrel, Henry Hub natural gas (RNGWHHD) in USD per MMBtu, each trading day. The question names the price (WTI when
it names crude without Brent) and the years: the last N whole years (N from two to ten), every whole year since a year
named, or a span of years named ("2019 to 2025"); with none, the five latest whole years, said so. A year's figure is the
plain mean of its trading days. A year is read only when it is over in the table (a trading day after it is held) and
holds trading days in each of its twelve months, the one-day card's rule; a year in progress is not in the answer. The
change from one year to the next is taken between the unrounded means of consecutive years: the largest in dollars, and
the largest in percent when that is another pair of years. A day EIA lists without a value is not in the table and is not
filled. A spot price at the hub is not a delivered price: no transport, basis or distribution charge is in it.
"""

import os
import re

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "spot_price_years"
TITLE = "THE SPOT PRICE, YEAR BY YEAR"
ASKS = ("What did WTI crude, Brent crude or Henry Hub natural gas average in each of the last whole years (two to ten, or since a year named), "
        "and what was the largest change from one year to the next?")
EXAMPLE = "What did Henry Hub average in each of the last five whole years, and what was the largest change from one year to the next?"
PRODUCTS = ("propane", "jet fuel", "kerosene", "heating oil", "diesel", "gasoline", "ulsd", "rbob")      # the one-day card's refined products
MATCH = [("wti", "brent", "henry hub", "crude", "natural gas", "west texas") + PRODUCTS,
         # a benchmark named is a spot price, as the one-day card reads it; a product by year is taken, and refused by name (read_question)
         ("spot", "henry hub", "wti", "brent", "west texas", "mont belvieu", "gulf coast", "harbor"),
         ("each of the last", "each of the past", "each of the latest", "each of the years", "by year", "year by year", "each year", "every year",
          "each whole year", "each full year", "each calendar year", "one year to the next", "since 19", "since 20")
         # session 23082 (the tenth thirty's lb04, "by what percent did Henry Hub gas prices rise or fall from 2023 to 2025?", refused by the
         # one-day card as two years not one apart): a span of years named is this answer's too
         + tuple(f"{y} to 20" for y in range(1986, 2031)) + tuple(f"{y} through 20" for y in range(1986, 2031))
         + tuple(f"between {y} and 20" for y in range(1986, 2031))]
AVOID = ("forecast", "future", "storage", "stock", "import", "export", "median", "percentile", "quartile", "volatil", "deviation", "retail", "pump",
         " month", " week", " quarter", " daily ", "day by day", " each day")
PLACES = {"west texas", "oklahoma", "louisiana", "los angeles", "new york"}      # West Texas Intermediate, Cushing, Henry Hub; the product markets
COVERS = {"price", "cost"}
TAKES_QUESTION = True
ANY_YEAR = True
SPANS = True      # "since 2019" and "over the last five years, by year" are this answer's own span
TABLES = ["eia_fuel_spot_prices"]
WHICH = {"eia:wti_cushing": ("WTI crude at Cushing", "USD per barrel", "RWTC"), "eia:brent": ("Brent crude", "USD per barrel", "RBRTE"),
         "eia:henry_hub": ("Henry Hub natural gas", "USD per MMBtu", "RNGWHHD")}
WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
CSV_NAME = "erw_2026_research_spot_price_years.csv"


def read_question(question):
    """(entity, ("last", N) or ("since", Y) or ("span", Y1, Y2) or ("default", 5))."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    product = [p for p in PRODUCTS if p in q]
    if product:
        raise NoData(f"the question names {product[0]}; this answer reads the years of WTI crude, Brent crude and Henry Hub natural gas, and a refined "
                     "product's spot price is held for a day, a month or one year (the one-day spot card)")
    named = [e for e, words in (("eia:brent", (" brent ",)), ("eia:wti_cushing", (" wti ", " west texas ")),
                                ("eia:henry_hub", (" henry hub ", " natural gas "))) if any(w in q for w in words)]
    if len(named) > 1:
        raise NoData("the question names more than one spot price; this answer reads one")
    ent = named[0] if named else "eia:wti_cushing"
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", q)})
    since = re.search(r"\bsince (?:the (?:start|beginning) of )?((?:19|20)\d\d)\b", q)
    last = re.search(r"\b(?:last|past|latest|previous) ([a-z0-9]+) (?:(?:whole|full|complete|calendar|completed) )*years\b", q)
    if last and not (last.group(1).isdigit() or last.group(1) in WORDS):
        raise NoData(f"the question asks for the last {last.group(1)} years; this answer reads a number of whole years from two to ten, or the whole "
                     "years since a year named")
    span = re.search(r"\b((?:19|20)\d\d) (?:to|through|until|and) ((?:19|20)\d\d)\b", q)
    if re.search(r"\b(?:last|past|latest) (?:(?:whole|full|complete|calendar) )*year\b", q) and not (last or since or span):
        raise NoData("the question asks for one year; this answer reads two to ten whole years, each beside the next (the one-day spot card reads one year)")
    if sum(bool(x) for x in (since, last, span)) > 1:
        raise NoData("the question names its years more than one way; this answer reads the last N whole years, the whole years since a year, or one span of years")
    if last:
        if years:
            raise NoData("the question names a year beside the last years; this answer reads the last N whole years, or the whole years since a year named")
        n = int(last.group(1)) if last.group(1).isdigit() else WORDS[last.group(1)]
        if not 2 <= n <= 10:
            raise NoData(f"this answer reads the last two to ten whole years, not {n}; for more, name the first year (\"since 2010\")")
        return ent, ("last", n)
    if since:
        if years != [int(since.group(1))]:
            raise NoData("the question names a year since and another; this answer reads one span")
        return ent, ("since", years[0])
    if span:
        a, b = int(span.group(1)), int(span.group(2))
        if years != sorted({a, b}) or b <= a:
            raise NoData("the question names years that are not one span from an earlier year to a later; this answer reads one span")
        return ent, ("span", a, b)
    if years:
        raise NoData("the question names a year without a span; this answer reads the last N whole years, the whole years since a year named, or a "
                     "span such as 2019 to 2025 (the one-day spot card reads one year)")
    return ent, ("default", 5)


SPAN_CHANGE = re.compile(r"\b(?:change[ds]?|r[io]se|risen|f[ae]ll|fallen|increase[ds]?|decrease[ds]?|grow|grew|grown|drop(?:ped|s)?|move[ds]?|"
                         r"went up|went down|percent|per cent|differ\w*|difference)\b")


# chain 910 (the second twenty, m04): "each of the last five winters" was given calendar years. A season, a quarter or a month is not a year
NOT_A_YEAR = re.compile(r"\b(winters?|summers?|springs?|autumns?|heating seasons?|injection seasons?|quarters?|q[1-4]|months?|weeks?|january|february|march|april|"
                        r"june|july|august|september|october|november|december)\b")


def compute(in_dir=None, question=None):
    part = NOT_A_YEAR.search((question or "").lower())
    if part:
        raise NoData(f"the question asks about {part.group(1)}; this answer reads whole calendar years, each the plain mean of its trading days")
    ent, how = read_question(question)
    name = WHICH[ent][0]
    d = read_table(TABLES[0], in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "spot_price"))
    if d.empty:
        raise NoData(f"no rows of {name}")
    d["day"] = d["ts_utc"].str[:10]
    d = d.sort_values("day")
    last_day = d["day"].iloc[-1]
    months = {}
    for x in d["day"]:
        months.setdefault(int(x[:4]), set()).add(x[5:7])
    whole = sorted(y for y, m in months.items() if len(m) == 12 and last_day > f"{y}-12-31")
    if len(whole) < 2:
        raise NoData(f"fewer than two whole years of {name} are held")

    def lacking(y):
        if y not in months:
            return f"{y} is not held (the table's trading days run from {d['day'].iloc[0]} to {last_day})"
        if last_day <= f"{y}-12-31":
            return f"{y} is not over in the table (its latest trading day held is {last_day})"
        return f"{y} holds trading days in {len(months[y])} of its twelve months"
    if how[0] in ("last", "default"):
        years = whole[-how[1]:]
        if len(years) < how[1] or years != list(range(years[0], years[0] + how[1])):
            miss = next(y for y in range(whole[-1], whole[-1] - how[1], -1) if y not in whole)
            raise NoData(f"the last {how[1]} whole years of {name} are not all held: {lacking(miss)}")
        kind = f"the last {how[1]} whole years held" if how[0] == "last" else "no number of years was named: the five latest whole years held"
    else:
        a, b = (how[1], whole[-1]) if how[0] == "since" else (how[1], how[2])
        if how[0] == "since" and a >= whole[-1]:
            raise NoData(f"no two whole years from {a} are held: the latest whole year of {name} is {whole[-1]}")
        years = list(range(a, b + 1))
        miss = [y for y in years if y not in whole]
        if miss:
            raise NoData(f"not every year from {a} to {b} is whole in the table: {lacking(miss[0])}; the whole years held run from "
                         f"{min(y for y in whole if all(z in whole for z in range(y, whole[-1] + 1)))} to {whole[-1]}")
        kind = f"every whole year since {a}" if how[0] == "since" else "the years named"
    want = {str(y) for y in years}
    g = d[d["day"].str[:4].isin(want)]
    rows = [{"year": int(r["day"][:4]), "day": r["day"], "usd": float(r["value"]), "series": WHICH[ent][2], "table": TABLES[0], "read": r["retrieved_at"]}
            for _, r in g.iterrows()]
    after = sorted(y for y in months if y > years[-1])
    # session 23082: a span with a word of change ("rise or fall from 2023 to 2025") leads with its first year against its last
    span_change = how[0] == "span" and bool(SPAN_CHANGE.search(" " + (question or "").lower() + " "))
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "entity": ent, "kind": kind, "last_day": last_day, "span_change": span_change,
                  "span": how[0] == "span",
                  "not_in": [y for y in after if last_day <= f"{y}-12-31"],
                  "asks": (f"What did {name} average in each whole year from {years[0]} to {years[-1]}, and what was the largest change from one "
                           f"year to the next? ({kind})")}


def numbers(rows):
    by = {}
    for r in rows:
        by.setdefault(int(r["year"]), []).append(float(r["usd"]))
    ys = sorted(by)
    mean = {y: sum(by[y]) / len(by[y]) for y in ys}      # kept unrounded: a sentence rounds each figure once, a change is taken from the means
    out = {"years": len(ys), "first_year": ys[0], "last_year": ys[-1], "mean_last_usd": mean[ys[-1]]}
    for y in ys:
        out[f"mean_{y}"] = mean[y]
        out[f"days_{y}"] = len(by[y])
    steps = [(a, b, mean[b] - mean[a], (mean[b] - mean[a]) / mean[a] * 100 if mean[a] > 0 else None) for a, b in zip(ys, ys[1:])]
    big = max(steps, key=lambda s: abs(s[2]))
    out.update({"largest_change_from": big[0], "largest_change_to": big[1], "largest_change_usd": round(big[2], 6),
                "largest_change_pct": round(big[3], 6) if big[3] is not None else None})
    pcts = [s for s in steps if s[3] is not None]
    if pcts:
        p = max(pcts, key=lambda s: abs(s[3]))
        out.update({"largest_pct_from": p[0], "largest_pct_to": p[1], "largest_pct_change_pct": round(p[3], 6), "largest_pct_change_usd": round(p[2], 6)})
    hi, lo = max(ys, key=lambda y: mean[y]), min(ys, key=lambda y: mean[y])
    out.update({"highest_year": hi, "highest_usd": mean[hi], "lowest_year": lo, "lowest_usd": mean[lo]})
    return out


def card(rows, meta, n):
    name, unit, sid = WHICH[meta["entity"]]
    u = unit[4:]
    ys = list(range(n["first_year"], n["last_year"] + 1))

    def moved(usd, pct):
        return (f"a {'rise' if usd > 0 else 'fall'} of USD {fmt(abs(usd), 2)}" + (f" ({fmt(abs(pct), 1)}%)" if pct is not None else "")) if usd else "no change"
    sub = (f"{name} averaged USD {fmt(n['mean_last_usd'], 2)} {u} in {n['last_year']}, the latest of the whole years {n['first_year']} to {n['last_year']}; "
           f"the largest change from one year to the next was {moved(n['largest_change_usd'], n['largest_change_pct'])} from {n['largest_change_from']} "
           f"to {n['largest_change_to']}")
    if meta.get("span_change"):
        # session 23082: the first year of the span against its last, taken between the unrounded means as every change of this card is
        a, b = n["first_year"], n["last_year"]
        ma, mb = n[f"mean_{a}"], n[f"mean_{b}"]
        sub = (f"{name} averaged USD {fmt(ma, 2)} {u} in {a} and USD {fmt(mb, 2)} in {b}: {moved(mb - ma, (mb - ma) / ma * 100 if ma > 0 else None)} "
               f"from {a} to {b}"
               + (f"; the largest change from one year to the next was {moved(n['largest_change_usd'], n['largest_change_pct'])} from "
                  f"{n['largest_change_from']} to {n['largest_change_to']}" if b - a > 1 else ""))
    elif meta.get("span"):
        # session 23082: a span named with no word of change ("Brent's average price from 2021 to 2025") leads with each of its years
        sub = (f"{name} averaged, by whole year from {n['first_year']} to {n['last_year']}, " + "; ".join(f"{y} USD {fmt(n[f'mean_{y}'], 2)}" for y in ys)
               + f" {u}; the largest change from one year to the next was {moved(n['largest_change_usd'], n['largest_change_pct'])} from "
               f"{n['largest_change_from']} to {n['largest_change_to']}")
    other = ""
    if "largest_pct_from" in n and (n["largest_pct_from"], n["largest_pct_to"]) != (n["largest_change_from"], n["largest_change_to"]):
        other = (f" In percent the largest change was another: {moved(n['largest_pct_change_usd'], n['largest_pct_change_pct'])} from "
                 f"{n['largest_pct_from']} to {n['largest_pct_to']}.")
    each = "; ".join(f"{y}: USD {fmt(n[f'mean_{y}'], 2)} over {n[f'days_{y}']} trading days" for y in ys)
    not_in = (f" {' and '.join(str(y) for y in meta['not_in'])} is not over in the table (its latest trading day held is {meta['last_day']}) and is not in it."
              if meta.get("not_in") else "")
    why = (f"EIA's daily spot price, series {sid}, {unit}, as the warehouse holds it (eia_fuel_spot_prices, variable spot_price): the plain mean of each "
           f"calendar year's trading days ({meta['kind']}). {each}. A year is read only when it is over in the table and holds trading days in each of "
           f"its twelve months.{not_in} The change from one year to the next is taken between the unrounded means of consecutive years.{other} The "
           f"highest of these years was {n['highest_year']} and the lowest {n['lowest_year']}. Days without a published value are not in the table and "
           "are not filled. Left out: a spot price at the hub is not a delivered price (no transport, basis or distribution charge), and prices are "
           "in each year's own dollars.")
    chart = {"kind": "bars_free", "x": [str(y) for y in ys], "x_label": "Calendar year (each whole in the table)",
             "series": [{"name": f"{name}, mean of the year's trading days, {unit}", "type": "bar", "unit": unit, "values": [round(n[f"mean_{y}"], 4) for y in ys]}],
             "y_left_label": unit, "decimals": 2}
    a, b = n["largest_change_from"], n["largest_change_to"]
    calls = [callout(f"{name}, the largest change from one year to the next", str(a), f"USD {fmt(n[f'mean_{a}'], 2)}", str(b), f"USD {fmt(n[f'mean_{b}'], 2)}", u)]
    if other:
        a, b = n["largest_pct_from"], n["largest_pct_to"]
        calls.append(callout(f"{name}, the largest change in percent", str(a), f"USD {fmt(n[f'mean_{a}'], 2)}", str(b), f"USD {fmt(n[f'mean_{b}'], 2)}", u))
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart, "callouts": calls}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, spot_price_years). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
m = d.groupby("year")["usd"].mean().sort_index()      # the plain mean of each year's trading days
n = d.groupby("year")["usd"].size().sort_index()
print("years=%%d" %% len(m))
print("first_year=%%d" %% m.index[0])
print("last_year=%%d" %% m.index[-1])
print("mean_last_usd=%%.6f" %% m.iloc[-1])
for y in m.index:
    print("mean_%%d=%%.6f" %% (y, m[y]))
    print("days_%%d=%%d" %% (y, n[y]))
step = m.diff().dropna()      # each year less the year before
pct = (m.diff() / m.shift(1) * 100).dropna()
big = step.abs().idxmax()
print("largest_change_from=%%d" %% (big - 1))
print("largest_change_to=%%d" %% big)
print("largest_change_usd=%%.6f" %% step[big])
print("largest_change_pct=%%.6f" %% pct[big])
p = pct.abs().idxmax()
print("largest_pct_from=%%d" %% (p - 1))
print("largest_pct_to=%%d" %% p)
print("largest_pct_change_pct=%%.6f" %% pct[p])
print("largest_pct_change_usd=%%.6f" %% step[p])
print("highest_year=%%d" %% m.idxmax())
print("highest_usd=%%.6f" %% m.max())
print("lowest_year=%%d" %% m.idxmin())
print("lowest_usd=%%.6f" %% m.min())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, spot_price_years: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring year usd, replace force",
        "* the plain mean of each year's trading days, and the days behind it",
        "collapse (mean) mean_usd = usd (count) days = usd, by(year)",
        "sort year",
        "generate double change_usd = mean_usd - mean_usd[_n - 1]",
        "generate double change_pct = change_usd / mean_usd[_n - 1] * 100",
        "generate double abs_usd = abs(change_usd)",
        "generate double abs_pct = abs(change_pct)",
        "format mean_usd change_usd change_pct %12.6f",
        "list year mean_usd days change_usd change_pct, noobs",
        "summarize abs_usd",
        'list year change_usd change_pct if abs_usd == r(max), noobs',
        "summarize abs_pct",
        'list year change_usd change_pct if abs_pct == r(max), noobs',
        "summarize mean_usd",
        'display "highest_usd=" %12.6f r(max)',
        'display "lowest_usd=" %12.6f r(min)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23018): a condition the engine's list (engine.CONDITION) holds since the fourth twenty, which this answer reads
CONDITIONS_READ = (r"summers?", r"winters?", r"springs?", r"autumns?")      # refused by name in compute (NOT_A_YEAR)
