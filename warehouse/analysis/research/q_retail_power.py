"""Research answer: what electricity cost retail customers, how much was sold and to how many, by state and sector.

Chain 840 (part D2, the twenty's p03 and p06). EIA's electricity retail sales data (Form EIA-861M), as the warehouse holds
it: the average retail price (eia_retail_electricity_prices, USD per MWh; cents per kWh is the same figure divided by ten)
and the retail sales and customer counts (eia_retail_sales_monthly, MWh and accounts), each month, for every state, the
census regions and the US, by sector (residential, commercial, industrial, transportation, all sectors). The question
names the place (a state, or the US when it names none), the sector (all sectors when it names none) and the period: the
latest month held when it names no year, or a calendar year the tables hold whole. For a year, sales are the sum of the
twelve months, customers their monthly mean, and the price the twelve monthly prices weighted by each month's sales (a
month's price is EIA's revenue over its sales, so the weighted mean is the year's revenue over its sales). A month or a
year not held is not filled: it is not answered. Chain 840 (part D2, the sixty's c02): a month named with its year is read too.
Chain 910 (session 23016, the thirty's b04): "over the last twelve months" is read too: the last N months held (2 to 36),
consecutive, summed as a year is; the span ends with the latest month held, which the first sentence names.
"""

import os
import re

import pandas as pd

from engine_places import ALL_STATES
from q_generation_mix import CODES, place_name, states_in
from research_common import NoData, callout, do_file, fmt, read_table, table_line, named_month

NAME = "retail_power"
TITLE = "WHAT ELECTRICITY COST RETAIL CUSTOMERS"
ASKS = ("What did electricity cost retail customers, how much was sold and to how many, in a state or the US, in the latest month held, a whole "
        "year, or the last months held (two to 36)?")
MATCH = [("electricity", "power"), ("retail", "residential", "commercial", "industrial", "customer", " sold", "sales", "household", " home", "business")]
AVOID = ("generat", "wholesale", "spot", " hub", "lmp", "data center", "datacenter", "batter", "storage", "outage", "forecast",
         "interconnect", " queue", "power pool", "commercial operation")      # chain 840 (D2, t02): "Southwest Power Pool" is not retail power
PLACES = set(ALL_STATES) | {"district of columbia", "washington dc", "washington d c", "puerto rico"}      # chain 840 (BW62)
COVERS = {"price", "cost", "pay"}
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True      # chain 840 (D2, c02): a month named with its year
TABLES = ["eia_retail_electricity_prices", "eia_retail_sales_monthly"]
SECTORS = {"RES": "residential", "COM": "commercial", "IND": "industrial", "TRA": "transportation", "ALL": "all sectors"}
SECTOR_WORDS = [("residential", "RES"), ("household", "RES"), (" home", "RES"), ("commercial", "COM"), ("business", "COM"),
                ("industrial", "IND"), ("factor", "IND"), ("transportation", "TRA")]
CSV_NAME = "erw_2026_research_retail_power.csv"


ROLL = re.compile(r" (?:last|past|previous|trailing|latest|recent) (\d+|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|eighteen|twenty four) months? ")
NUMBER = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "eighteen": 18,
          "twenty four": 24}
NUMBER_WORD = {**{v: k for k, v in NUMBER.items()}, 24: "twenty-four"}


def months_back(question):
    """N when the question asks for the last N months (chain 910, session 23016), None when it names no such span; an N outside 2 to 36 is NoData."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    m = ROLL.search(q)
    if m is None:
        return None
    n = int(m.group(1)) if m.group(1).isdigit() else NUMBER[m.group(1)]
    if not 2 <= n <= 36:
        raise NoData(f"the question asks for the last {n} months; this answer sums a span of 2 to 36 months ending with the latest month held")
    return n


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    states = states_in(q)      # chain 840 (BW62)
    if "west virginia" in states and "virginia" in states and q.count(" virginia ") == q.count(" west virginia "):
        states.remove("virginia")
    if len(states) > 1:
        raise NoData("the question names more than one state; this answer reads one place")
    sectors = sorted({c for w, c in SECTOR_WORDS if w in q})
    if len(sectors) > 1:
        raise NoData("the question names more than one sector; this answer reads one")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one period")
    # chain 910 (session 23014, the thirty's b04): a span of months ending now ("over the last twelve months") was given the latest
    # month alone, a neighbouring figure, and was then refused by name. Session 23016: it is read (months_back, summed in compute);
    # beside a year named it is two periods, and refused
    if months_back(question) is not None and years:
        raise NoData("the question names a span of months ending now and a year; this answer reads one period")
    each = re.search(r" (?:each|every) (?:of the |one of the )?(?:last |past |previous )?(?:\w+ )?months? | month by month | by month ", q)
    if each:      # session 23016: "in each of the last twelve months" was given the twelve months' one mean
        raise NoData(f"the question asks for {each.group(0).strip()}; this answer gives one figure for its period (a month, a year, or the last "
                     "months held together), not a figure for each month")
    # chain 910 (session 23013; found by the side-by-side build): "last year" and "over the past year" were given the latest month
    # alone, and "West Texas" was read as Texas. A year not named and a part of a state are refused by name
    loose = re.search(r" (?:last|past|previous|prior) year | (?:the|a) year (?:before|earlier|ago) | this year | year to date | so far ", q)
    if loose and not years:
        raise NoData(f"the question says \"{loose.group(0).strip()}\" without naming the year; this answer reads the latest month held, a month named with "
                     "its year, or a calendar year named and held whole")
    part = re.search(r" (?:west|east|north|south|central|northern|southern|eastern|western|upstate|downstate|coastal) (" + "|".join(sorted(CODES, key=len, reverse=True)) + r") ", q)
    if part and f"{part.group(0).strip()}" not in CODES:      # "west virginia", "north dakota" and the like are states of their own
        raise NoData(f"the question names {part.group(0).strip()}, a part of a state; EIA's retail figures are held by state, and a part of a state is not held")
    measure = "price" if re.search(r"\b(price|cost|pay|paid|rate)", q) else "customers" if "customer" in q and re.search(r"\bhow many\b", q) else \
        "sales" if re.search(r"\b(sold|sales|consum|use|used)\b", q) else "price"
    return (CODES[states[0]] if states else "US"), (sectors[0] if sectors else "ALL"), (years[0] if years else None), measure


def compute(in_dir=None, question=None):
    place, sector, year, measure = read_question(question)
    month = named_month(question)
    ents = {f"eia:retail_price:{place}:{sector}": "price_usd_mwh", f"eia:retail_sales:{place}:{sector}": "sales_mwh",
            f"eia:customers:{place}:{sector}": "customers"}
    parts = [read_table(t, in_dir, keep=lambda c: c["entity"].isin(list(ents))) for t in TABLES]
    d = pd.concat(parts, ignore_index=True)
    if d.empty:
        raise NoData(f"no retail rows for {place}, {SECTORS[sector]}")
    d["month"] = d["ts_utc"].str[:7]
    d["what"] = d["entity"].map(ents)
    d["table"] = d["entity"].map(lambda e: TABLES[0] if ":retail_price:" in e else TABLES[1])
    full = sorted(m for m, g in d.groupby("month") if g["what"].nunique() == 3)
    if not full:
        raise NoData(f"no month holds the price, the sales and the customers of {place}, {SECTORS[sector]}")
    back = months_back(question)
    if back is not None:      # chain 910 (session 23016): the last N months held, consecutive; a missing month is not filled
        if month is not None:
            raise NoData("the question names a span of months ending now and a month; this answer reads one period")
        span = full[-back:]
        if len(span) < back:
            raise NoData(f"the tables hold {len(full)} months for {place}, {SECTORS[sector]}, fewer than the {back} asked")
        if len(pd.period_range(span[0], span[-1], freq="M")) != back:
            raise NoData(f"the last {back} months held for {place}, {SECTORS[sector]} are not consecutive ({span[0]} to {span[-1]}); a month not held "
                         "is not filled")
        label = f"the {NUMBER_WORD.get(back, back)} months to {pd.Period(span[-1], 'M').strftime('%B %Y')}"
        kind = f"the last {back} months held: the span ends with the latest month held, not with today"
    elif month is not None:
        if month not in full:
            raise NoData(f"the tables do not hold {pd.Period(month, 'M').strftime('%B %Y')} for {place}, {SECTORS[sector]} (the latest month held is {full[-1]})")
        span = [month]
        label, kind = pd.Period(month, "M").strftime("%B %Y"), "the month named"
    elif year is not None:
        span = [m for m in full if m[:4] == year]
        if len(span) != 12:
            raise NoData(f"the tables do not hold {year} whole for {place}, {SECTORS[sector]}" + (f" ({span[0]} to {span[-1]})" if span else ""))
        label, kind = year, "the year named"
    else:
        span = [full[-1]]
        label, kind = pd.Period(full[-1], "M").strftime("%B %Y"), "no year was named: the latest month held"
    g = d[d["month"].isin(span)].sort_values(["month", "what"])
    rows = [{"place": place, "sector": sector, "month": r["month"], "what": r["what"], "value": float(r["value"]), "table": r["table"],
             "read": r["retrieved_at"]} for _, r in g.iterrows()]
    where = place_name(place)
    asks = (f"What did electricity cost {cust_words(SECTORS[sector])} in {where}, how much was sold and to how many, in {label}? ({kind})")
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "asks": asks, "where": where, "sector": sector, "label": label,
                  "kind": kind, "measure": measure, "back": back}


def cust_words(who):
    """ "residential customers", and for every sector together "customers of all sectors" (chain 840, not "all sectors customers")."""
    return "customers of all sectors" if who == "all sectors" else f"{who} customers"


def numbers(rows):
    months = sorted({r["month"] for r in rows})
    val = {(r["month"], r["what"]): r["value"] for r in rows}
    sales = sum(val[(m, "sales_mwh")] for m in months)
    price = sum(val[(m, "price_usd_mwh")] * val[(m, "sales_mwh")] for m in months) / sales if sales else None
    cust = sum(val[(m, "customers")] for m in months) / len(months)
    return {"months": len(months), "first_month": months[0], "last_month": months[-1], "price_usd_mwh": round(price, 6) if price is not None else None,      # chain 840 (BW56): kept to six places, printed once
            "price_cents_kwh": round(price / 10, 6) if price is not None else None, "sales_mwh": round(sales, 6), "customers": round(cust, 1)}


def card(rows, meta, n):
    who, where, label = SECTORS[meta["sector"]], meta["where"], meta["label"]
    price = f"{fmt(n['price_cents_kwh'], 2)} cents per kWh (USD {fmt(n['price_usd_mwh'], 1)} per MWh)"
    sold = f"{fmt(n['sales_mwh'] / 1e6, 2)} million MWh" if n["sales_mwh"] >= 1e6 else f"{fmt(n['sales_mwh'], 0)} MWh"   # a small sector is not "0.00 million"
    cust = f"{fmt(n['customers'], 0)} customer accounts" + (" on average" if n["months"] > 1 else "")
    none_ = not n["customers"]      # chain 840 (window 2's row BW63): EIA gives no customer count before 2008; the table holds 0 there
    if none_ and meta["measure"] == "customers":
        raise NoData(f"EIA's retail sales data give no customer count for {label} (its counts begin in 2008); a zero there is not a count")
    if none_ and meta["measure"] == "sales":
        sub = f"In {label}, {sold} of electricity was sold to {cust_words(who)} in {where}, at an average {price}"
    elif none_:
        sub = f"In {label}, {cust_words(who)} in {where} paid an average {price}, on {sold} sold"
    elif meta["measure"] == "sales":
        sub = f"In {label}, {sold} of electricity was sold to {cust_words(who)} in {where}, {cust}, at an average {price}"
    elif meta["measure"] == "customers":
        sub = f"In {label}, {where} had {cust} in the {who} sector, buying {sold} at an average {price}"
    else:
        sub = f"In {label}, {cust_words(who)} in {where} paid an average {price}, on {sold} sold to {cust}"
    why = (f"EIA's retail sales data (Form EIA-861M), {who}, {where}: {n['months']} month{'s' if n['months'] != 1 else ''}, {n['first_month']} to "
           f"{n['last_month']} ({meta['kind']}). "
           + ((f"The {'period' if meta.get('back') else 'year'}'s price is the monthly prices weighted by each month's sales, which is the "
               f"{'period' if meta.get('back') else 'year'}'s revenue over its sales; customers are the monthly mean. ") if n["months"] > 1 else "")
           + "The price is EIA's average revenue per unit sold, taxes as EIA reports them; it is not a tariff."
           + (" EIA gives no customer count before 2008 (the table holds a zero), so no count is shown." if none_ else ""))
    pr = sorted({r["month"] for r in rows})
    val = {(r["month"], r["what"]): r["value"] for r in rows}
    chart = {"kind": "bars_free", "x": pr, "x_label": f"Month, {where}, {who}",
             "series": [{"name": "Average retail price, cents per kWh", "type": "bar", "unit": "cents/kWh", "values": [round(val[(m, 'price_usd_mwh')] / 10, 2) for m in pr]}],
             "y_left_label": "cents per kWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Average retail price", who, f"{fmt(n['price_cents_kwh'], 2)} cents/kWh", label, f"USD {fmt(n['price_usd_mwh'], 1)}/MWh"),
                         callout("Sold", label, sold, "customers", "not given" if none_ else fmt(n["customers"], 0))]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, retail_power). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
w = d.pivot_table(index="month", columns="what", values="value", aggfunc="first")
sales = w["sales_mwh"].sum()
price = (w["price_usd_mwh"] * w["sales_mwh"]).sum() / sales
print("price_usd_mwh=%%.6f" %% price)
print("price_cents_kwh=%%.6f" %% (price / 10))
print("sales_mwh=%%.3f" %% sales)
print("customers=%%.1f" %% w["customers"].mean())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, retail_power: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring value, replace force",
        "keep month what value",
        "reshape wide value, i(month) j(what) string",
        "egen sales = total(valuesales_mwh)",
        "egen rev = total(valueprice_usd_mwh * valuesales_mwh)",
        "egen cust = mean(valuecustomers)",
        'display "price_usd_mwh=" %12.3f rev[1] / sales[1]',
        'display "sales_mwh=" %16.3f sales[1]',
        'display "customers=" %14.1f cust[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW39: one place, not a ranking of states
AVOID = tuple(globals().get("AVOID", ())) + ("cheapest", "most expensive", "lowest", "highest", "which state", "what state")
# chain 910 (session 23044, the sixth thirty's hc03): "what did commercial customers pay per kWh in Texas" names neither electricity nor
# power; a price per kWh paid by a class of customer is this answer's
MATCH = [tuple(MATCH[0]) + ("per kwh", "a kwh", "per kilowatt")] + list(MATCH[1:])


# chain 910 (session 23014): side by side (engine.side_by_side). The states are this answer's interchangeable entities
# (Washington is left out: the word is also the District's, which this answer reads from two words). The one number the
# states are compared on is the measure the question asks for, as the single answer reads it: the average price, the MWh
# sold or the customer accounts, over the one period the answer reads
SIDES = tuple(sorted(ALL_STATES - {"washington"}))


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    who, label = cust_words(SECTORS[meta["sector"]]), meta["label"]
    if meta["measure"] == "sales":
        return ("sales_mwh", f"Electricity sold to {who} in {label}", "MWh", 0)
    if meta["measure"] == "customers":
        return ("customers", f"Customer accounts, {SECTORS[meta['sector']]}, in {label}" + (" (the monthly mean)" if n["months"] > 1 else ""), "accounts", 0)
    return ("price_cents_kwh", f"Average retail price paid by {who} in {label}", "{} cents per kWh", 2)


# chain 910 (session 23024): this answer reads one year at a time, so a question that sets one year against another ("in 2025, against
# 2024") is asked once a year and given one card (engine.sides_named, after the entity sides)
YEAR_SIDES = True


# chain 910 (session 23154, the fourteenth thirty's pc01, an analyst's "How many million MWh did US industrial customers buy from utilities in
# 2025, against 2023?", given no answer: it names neither electricity nor power). MWh, kWh, GWh and TWh and electricity bought "from
# utilities" are this answer's first words too; and electricity bought (buy, bought, purchased) or a count of MWh asked is the sales, where
# it was read as the price. Two years are side by side as before (YEAR_SIDES)
MATCH = [tuple(MATCH[0]) + (" mwh", " kwh", " gwh", " twh", "megawatt-hours", "megawatt hours", "kilowatt-hours", "kilowatt hours",
                            "from utilities", "from their utilit", "from a utility", "from utility")] + list(MATCH[1:])
_BOUGHT_154 = re.compile(r"\b(?:buy|buys|bought|buying|purchas\w*)\b|\bhow (?:many|much) (?:million |billion |thousand )?(?:mwh|kwh|gwh|twh|"
                         r"megawatt[- ]hours|kilowatt[- ]hours)\b|\bhow much electricity\b")
_PRICE_154 = re.compile(r"\b(price|cost|pay|paid|rate)")
_read_question_154 = read_question


def read_question(question):      # noqa: F811
    place, sector, year, measure = _read_question_154(question)
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    count = re.search(r" how (?:many|much) (?:million |billion |thousand )?(?:mwh|kwh|gwh|twh|megawatt hours|kilowatt hours) ", q)
    if not _PRICE_154.search(q) and (count or (measure == "price" and _BOUGHT_154.search(q))):
        measure = "sales"      # "how many million MWh did ... customers buy" counts MWh, not customers
    return place, sector, year, measure


# chain 910 (session 23182, the sixteenth thirty's rb03, "Which rose faster from 2022 to 2025 in percent, the average residential electricity
# price in Florida or in Georgia?", refused: each state's side named two years). A change from one whole year to another ("from 2022 to
# 2025", "between 2022 and 2025", with a word of change) is read for one place: the measure asked in each year as the one-year answer reads
# it (the price weighted by each month's sales), and the change in its unit and in percent. Side by side, the states are set against each
# other on the change in percent. One state alone with a change was already a year card (engine._year_change), and stays so
SPAN_182 = re.compile(r"\b(?:from|between) ((?:19|20)\d\d) (?:to|and|through|until) ((?:19|20)\d\d)\b")
CHANGE_182 = re.compile(r"\b(?:change[ds]?|changing|r[io]se|risen|rising|f[ae]ll|fallen|falling|increase[ds]?|increasing|decrease[ds]?|grow|grew|grown|"
                        r"growing|growth|drop(?:ped|s)?|climb(?:ed)?|jump(?:ed)?|faster|slower|went up|go up|went down|go down)\b")
_compute_182 = compute
_numbers_182 = numbers
_card_182 = card
_side_number_182 = SIDE_NUMBER


def compute(in_dir=None, question=None):      # noqa: F811
    q = (question or "").lower()
    m = SPAN_182.search(q)
    if not (m and CHANGE_182.search(q)):
        return _compute_182(in_dir, question)
    y1, y2 = sorted((m.group(1), m.group(2)))
    if y1 == y2 or len(set(re.findall(r"\b(?:19|20)\d\d\b", q))) != 2:
        raise NoData("the question names a change between years and more or fewer than two years; this answer reads one whole year against another")
    out, meta = [], None
    for y, part in ((y1, "earlier"), (y2, "later")):
        rows, meta_y = _compute_182(in_dir, question[:m.start()] + f" in {y} " + question[m.end():])
        out += [dict(r, period=part) for r in rows]
        meta = meta_y if part == "later" else meta
        if part == "earlier":
            first = meta_y
    meta.update({"change": (y1, y2), "label": f"{y1} to {y2}", "kind": "a change from one whole year to another",
                 "asks": f"How much did the {('average price paid by ' + cust_words(SECTORS[meta['sector']])) if meta['measure'] == 'price' else meta['measure']} "
                         f"in {meta['where']} change from {y1} to {y2}?"})
    del first
    return out, meta


def numbers(rows):      # noqa: F811
    if not rows or "period" not in rows[0]:
        return _numbers_182(rows)
    later = _numbers_182([r for r in rows if r["period"] == "later"])
    earlier = _numbers_182([r for r in rows if r["period"] == "earlier"])
    out = dict(later)
    for k in ("price_usd_mwh", "price_cents_kwh", "sales_mwh", "customers"):
        a, b = earlier[k], later[k]
        out[f"earlier_{k}"] = a
        out[f"{k}_change"] = round(b - a, 6) if a is not None and b is not None else None
        out[f"{k}_change_pct"] = round((b - a) / a * 100, 6) if a and b is not None else None
    out["earlier_first_month"], out["earlier_last_month"] = earlier["first_month"], earlier["last_month"]
    return out


def card(rows, meta, n):      # noqa: F811
    if not meta.get("change"):
        return _card_182(rows, meta, n)
    out = _card_182([r for r in rows if r["period"] == "later"], dict(meta, label=meta["change"][1]), n)
    y1, y2 = meta["change"]
    who, where = cust_words(SECTORS[meta["sector"]]), meta["where"]
    key = {"price": "price_cents_kwh", "sales": "sales_mwh", "customers": "customers"}[meta["measure"]]
    pct = n[f"{key}_change_pct"]
    way = "rose" if pct > 0 else "fell" if pct < 0 else "was unchanged"
    if meta["measure"] == "price":
        what, a, b = (f"the average retail price paid by {who} in {where}", f"{fmt(n['earlier_price_cents_kwh'], 2)} cents per kWh",
                      f"{fmt(n['price_cents_kwh'], 2)}")
    elif meta["measure"] == "sales":
        what, a, b = (f"the electricity sold to {who} in {where}", f"{fmt(n['earlier_sales_mwh'] / 1e6, 2)} million MWh", f"{fmt(n['sales_mwh'] / 1e6, 2)}")
    else:
        what, a, b = (f"the {SECTORS[meta['sector']]} customer accounts in {where} (the monthly mean)", fmt(n["earlier_customers"], 0), fmt(n["customers"], 0))
    out["subtitle"] = f"From {y1} to {y2}, {what} {way}" + (f" {fmt(abs(pct), 1)}%" if pct else "") + f", from {a} in {y1} to {b} in {y2}"
    out["why"] = (f"Each year is read whole, as the one-year answer reads it: {y1} ({n['earlier_first_month']} to {n['earlier_last_month']}) and {y2} "
                  f"({n['first_month']} to {n['last_month']}). " + out["why"].split(". ", 1)[1])
    return out


def SIDE_NUMBER(question, meta, n):      # noqa: F811, N802
    if not meta.get("change"):
        return _side_number_182(question, meta, n)
    y1, y2 = meta["change"]
    who = cust_words(SECTORS[meta["sector"]])
    key, what = {"price": ("price_cents_kwh_change_pct", f"Change in the average retail price paid by {who}"),
                 "sales": ("sales_mwh_change_pct", f"Change in the electricity sold to {who}"),
                 "customers": ("customers_change_pct", f"Change in the {SECTORS[meta['sector']]} customer accounts")}[meta["measure"]]
    return (key, f"{what}, {y1} to {y2}, in percent", "{}%", 1)


PY = PY.replace('''d = pd.read_csv(path, skiprows=skip)
''', '''d = pd.read_csv(path, skiprows=skip)
if "period" in d.columns:      # session 23182: a change from one whole year to another; the later year's figures, then the change
    e = d[d["period"] == "earlier"].pivot_table(index="month", columns="what", values="value", aggfunc="first")
    d = d[d["period"] == "later"]
    es = e["sales_mwh"].sum()
    ep = (e["price_usd_mwh"] * e["sales_mwh"]).sum() / es
    lw = d.pivot_table(index="month", columns="what", values="value", aggfunc="first")
    ls = lw["sales_mwh"].sum()
    lp = (lw["price_usd_mwh"] * lw["sales_mwh"]).sum() / ls
    print("earlier_price_cents_kwh=%.6f" % (ep / 10))
    print("price_cents_kwh_change_pct=%.6f" % ((lp - ep) / ep * 100))
    print("sales_mwh_change_pct=%.6f" % ((ls - es) / es * 100))
''', 1)
