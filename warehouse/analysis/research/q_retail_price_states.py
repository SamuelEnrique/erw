"""Research answer: the states ranked by their average retail electricity price, for one sector, over a year or a month.

Chain 910 (session 23169, the fifteenth thirty's qf02, a manufacturer's "Which state had the lowest average industrial electricity price in
2025, and what was it in cents per kWh?", taken by no answer: the retail power answer reads one place, and leaves a ranking of states to no
card). EIA's electricity retail sales data (Form EIA-861M), as the warehouse holds them: the average retail price (eia_retail_electricity_prices,
USD per MWh; cents per kWh is the same figure divided by ten) and the retail sales (eia_retail_sales_monthly, MWh), each month, by state and
sector. The fifty states and the District of Columbia are ranked (Puerto Rico and the census regions are not in the ranking; the US figure is
given beside it). The sector is the one named (all sectors when none is). The period is a calendar year named, read only when every state holds
its twelve months of price and sales, each state's price the twelve monthly prices weighted by each month's sales (the year's revenue over its
sales, as the retail power answer reads a year); or a month named with its year; or, with neither, the latest month every state holds. The
lowest leads when the question asks for the lowest (cheapest, least expensive), the highest when it asks for the highest (most expensive,
dearest); the five at each end are given. The price is EIA's average revenue per unit sold, not a tariff.
"""

import os
import re

import pandas as pd

from q_generation_mix import CODES, place_name
from research_common import NoData, callout, do_file, fmt, named_month, read_table, table_line

NAME = "retail_price_states"
TITLE = "THE STATES RANKED BY THEIR RETAIL ELECTRICITY PRICE"
ASKS = ("Which state had the lowest (or highest) average retail electricity price, for one sector or all, over a year or a month, in cents "
        "per kWh?")
EXAMPLE = "Which state had the lowest average industrial electricity price in 2025, and what was it in cents per kWh?"
MATCH = [("electricity", "power", "per kwh", "a kwh", "per kilowatt"),
         ("price", "rate", "cost", "pay", "paid", "cheap", "expensive", "dear"),
         ("which state", "what state", "which us state", "what us state", "states ranked", "rank the states", "ranking of states", "state ranking",
          "state with the", "state had the", "state has the", "state paid", "state pays")]
AVOID = ("generat", "wholesale", "spot", " hub", "lmp", "data center", "datacenter", "batter", "storage", "outage", "forecast", "how many states",
         "number of states", "change", "rose", "rise", "fell", "fall", "grew", "growth", "increase", "decrease", "since", " sold", "sales",
         "how many customers", "number of customers", "gasoline", "diesel", "natural gas", " gas price", "heating oil", "propane")
PLACES = set()
COVERS = {"price", "cost", "pay"}
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
TABLES = ["eia_retail_electricity_prices", "eia_retail_sales_monthly"]
READS = {"eia_retail_electricity_prices": ["EIA"], "eia_retail_sales_monthly": ["EIA"]}
SECTORS = {"RES": "residential", "COM": "commercial", "IND": "industrial", "TRA": "transportation", "ALL": "all sectors"}
SECTOR_WORDS = [("residential", "RES"), ("household", "RES"), (" home", "RES"), ("commercial", "COM"), ("business", "COM"),
                ("industrial", "IND"), ("factor", "IND"), ("manufactur", "IND"), ("transportation", "TRA")]
STATES = sorted({c for c in CODES.values() if c != "PR"})      # the fifty states and the District of Columbia
LOW = re.compile(r"\b(lowest|cheapest|least expensive|least costly|lowest-priced|lowest priced|smallest)\b")
HIGH = re.compile(r"\b(highest|most expensive|dearest|costliest|priciest|highest-priced|highest priced|largest)\b")
SHOW = 5
CSV_NAME = "erw_2026_research_retail_price_states.csv"


ORDINAL = {"second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8, "ninth": 9, "tenth": 10}
ORD_WORDS = {v: k for k, v in ORDINAL.items()}
RANK = re.compile(r"\b(second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|(\d+)(?:st|nd|rd|th))[- ](?:lowest|highest|cheapest|most expensive)\b")


def rank_of(question):
    """2 for "the second-lowest" (or the second-highest), None when no rank is named: the place from the end the question leads with."""
    m = RANK.search((question or "").lower())
    if not m:
        return None
    return int(m.group(2)) if m.group(2) else ORDINAL[m.group(1)]


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    sectors = sorted({c for w, c in SECTOR_WORDS if w in q})
    if len(sectors) > 1:
        raise NoData("the question names more than one sector; this answer ranks the states for one sector, or for all sectors together")
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer ranks the states over one year or one month")
    rank = rank_of(question)
    if rank and rank > SHOW:
        raise NoData(f"the question asks for the state ranked {rank} from one end; this answer gives the {SHOW} states at each end of the ranking")
    if re.search(r" (?:last|past|previous|this) year | year to date | so far | last (?:twelve|12) months ", q):
        raise NoData("the question names a year in progress, or a span ending now, without a year; this answer reads a calendar year named, a "
                     "month named with its year, or the latest month held")
    low, high = bool(LOW.search(q)), bool(HIGH.search(q))
    lead = "high" if high and not low else "low" if low and not high else "both"
    return (sectors[0] if sectors else "ALL"), (years[0] if years else None), lead


def compute(in_dir=None, question=None):
    sector, year, lead = read_question(question)
    month = named_month(question)
    places = STATES + ["US"]
    ents = {}
    for p in places:
        ents[f"eia:retail_price:{p}:{sector}"] = (p, "price_usd_mwh")
        ents[f"eia:retail_sales:{p}:{sector}"] = (p, "sales_mwh")
    parts = [read_table(t, in_dir, keep=lambda c: c["entity"].isin(list(ents))) for t in TABLES]
    d = pd.concat(parts, ignore_index=True)
    if d.empty:
        raise NoData(f"no retail price rows for the {SECTORS[sector]} sector")
    d["month"] = d["ts_utc"].str[:7]
    d["place"] = d["entity"].map(lambda e: ents[e][0])
    d["what"] = d["entity"].map(lambda e: ents[e][1])
    d["table"] = d["entity"].map(lambda e: TABLES[0] if ":retail_price:" in e else TABLES[1])
    d = d.drop_duplicates(["place", "what", "month"])
    held = {(p, m) for (p, m), g in d.groupby(["place", "month"]) if g["what"].nunique() == 2}
    every = sorted(m for m in {m for _, m in held} if all((p, m) in held for p in places))
    if year is not None and month is None:
        span = [f"{year}-{k:02d}" for k in range(1, 13)]
        short = sorted({p for p in places for m in span if (p, m) not in held})
        if short:
            raise NoData(f"the tables do not hold {year} whole for every state, {SECTORS[sector]} sector (not whole for "
                         f"{', '.join(place_name(p) for p in short[:5])}{' and others' if len(short) > 5 else ''})")
        label, kind = year, "the year named: each state's price is its twelve monthly prices weighted by each month's sales"
    elif month is not None:
        if month not in every:
            raise NoData(f"the tables do not hold {pd.Period(month, 'M').strftime('%B %Y')} for every state, {SECTORS[sector]} sector"
                         + (f" (the latest month every state holds is {every[-1]})" if every else ""))
        span, label, kind = [month], pd.Period(month, "M").strftime("%B %Y"), "the month named"
    else:
        if not every:
            raise NoData(f"no month holds the price and the sales of every state, {SECTORS[sector]} sector")
        span = [every[-1]]
        label, kind = pd.Period(every[-1], "M").strftime("%B %Y"), "no year or month was named: the latest month every state holds"
    g = d[d["month"].isin(span)].sort_values(["place", "month", "what"])
    rows = [{"place": r["place"], "is_state": int(r["place"] != "US"), "sector": sector, "month": r["month"], "what": r["what"],
             "value": float(r["value"]), "table": r["table"], "read": r["retrieved_at"]} for _, r in g.iterrows()]
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "sector": sector, "label": label, "kind": kind, "lead": lead, "rank": rank_of(question),
                  "asks": f"Which state had the {'highest' if lead == 'high' else 'lowest'} average {'all-sector' if sector == 'ALL' else SECTORS[sector]} retail electricity price in "
                          f"{label}, in cents per kWh, of the fifty states and the District of Columbia? ({kind})"}


def _prices(rows):
    val = {}
    for r in rows:
        val.setdefault(r["place"], {}).setdefault(r["month"], {})[r["what"]] = r["value"]
    out = {}
    for p, ms in val.items():
        sales = sum(v["sales_mwh"] for v in ms.values())
        out[p] = (sum(v["price_usd_mwh"] * v["sales_mwh"] for v in ms.values()) / sales) if sales else None
    return out


def numbers(rows):
    pr = _prices(rows)
    st = sorted(((p, v) for p, v in pr.items() if p != "US" and v is not None), key=lambda x: (x[1], x[0]))
    out = {"states": len(st), "months": len({r["month"] for r in rows}), "us_cents_kwh": round(pr["US"] / 10, 6) if pr.get("US") else None}
    for k, (p, v) in enumerate(st[:SHOW], 1):
        out[f"low{k}_state"], out[f"low{k}_cents_kwh"] = p, round(v / 10, 6)
    for k, (p, v) in enumerate(st[::-1][:SHOW], 1):
        out[f"high{k}_state"], out[f"high{k}_cents_kwh"] = p, round(v / 10, 6)
    out["lowest_ties"] = sum(1 for _, v in st if round(v, 6) == round(st[0][1], 6))
    out["highest_ties"] = sum(1 for _, v in st if round(v, 6) == round(st[-1][1], 6))
    return out


def _list(n, side):
    return ", ".join(f"{place_name(n[f'{side}{k}_state'])} {fmt(n[f'{side}{k}_cents_kwh'], 2)}" for k in range(2, SHOW + 1) if f"{side}{k}_state" in n)


def card(rows, meta, n):
    who, label = SECTORS[meta["sector"]], meta["label"]
    what = f"{'all-sector' if meta['sector'] == 'ALL' else who} retail electricity price"
    of = "of the fifty states and the District of Columbia" if n["states"] == 51 else f"of the {fmt(n['states'], 0)} states and the District of Columbia held"
    lo = f"{place_name(n['low1_state'])} had the lowest average {what} in {label} {of}: {fmt(n['low1_cents_kwh'], 2)} cents per kWh"
    hi = f"{place_name(n['high1_state'])} had the highest average {what} in {label} {of}: {fmt(n['high1_cents_kwh'], 2)} cents per kWh"
    us = f"The US average was {fmt(n['us_cents_kwh'], 2)}" if n.get("us_cents_kwh") is not None else ""
    if meta["lead"] == "high":
        sub = f"{hi}. Next: {_list(n, 'high')}. The lowest was {place_name(n['low1_state'])}, {fmt(n['low1_cents_kwh'], 2)}. {us}"
    elif meta["lead"] == "low":
        sub = f"{lo}. Next: {_list(n, 'low')}. The highest was {place_name(n['high1_state'])}, {fmt(n['high1_cents_kwh'], 2)}. {us}"
    else:
        sub = f"{lo}; the highest was {place_name(n['high1_state'])}, {fmt(n['high1_cents_kwh'], 2)}. {us}"
    k = meta.get("rank")
    if k and meta["lead"] in ("low", "high"):      # "the second-lowest": that place leads, the order to it after
        side, word = meta["lead"], "lowest" if meta["lead"] == "low" else "highest"
        order = ", ".join(f"{place_name(n[f'{side}{j}_state'])} {fmt(n[f'{side}{j}_cents_kwh'], 2)}" for j in range(1, SHOW + 1) if f"{side}{j}_state" in n)
        sub = (f"{place_name(n[f'{side}{k}_state'])} had the {ORD_WORDS[k]}-{word} average {what} in {label} {of}: {fmt(n[f'{side}{k}_cents_kwh'], 2)} "
               f"cents per kWh. The five {word}, in order: {order}. {us}")
    sub = sub.strip().rstrip(".")
    lead_ties = n["highest_ties"] if meta["lead"] == "high" else n["lowest_ties"]
    why = (f"EIA's retail sales data (Form EIA-861M), the {who} sector, {n['months']} month{'s' if n['months'] != 1 else ''} ({meta['kind']}). "
           + ("A state's price over the year is its monthly prices weighted by each month's sales, which is its revenue over its sales; the US figure "
              "is read the same way from EIA's own US rows. " if n["months"] > 1 else "")
           + "The ranking is of the fifty states and the District of Columbia; Puerto Rico and the census regions are not in it. "
           + "The price is EIA's average revenue per unit sold, taxes as EIA reports them; it is not a tariff, and a state's price is an average "
           "over very different customers."
           + (f" {fmt(lead_ties, 0)} states share the first place at that price; the first by its code is named." if lead_ties > 1 else ""))
    side = "high" if meta["lead"] == "high" else "low"
    xs = [place_name(n[f"{side}{k}_state"]) for k in range(1, SHOW + 1) if f"{side}{k}_state" in n]
    chart = {"kind": "bars_free", "x": xs, "x_label": f"The {'highest' if side == 'high' else 'lowest'} five, {who}, {label}",
             "series": [{"name": "Average retail price, cents per kWh", "type": "bar", "unit": "cents/kWh",
                         "values": [round(n[f"{side}{k}_cents_kwh"], 2) for k in range(1, len(xs) + 1)]}],
             "y_left_label": "cents per kWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"Average {who} retail price, {label}", f"lowest, {place_name(n['low1_state'])}", f"{fmt(n['low1_cents_kwh'], 2)} cents/kWh",
                                 f"highest, {place_name(n['high1_state'])}", f"{fmt(n['high1_cents_kwh'], 2)} cents/kWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, retail_price_states). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
w = d.pivot_table(index=["place", "month"], columns="what", values="value", aggfunc="first").reset_index()
w["rev"] = w["price_usd_mwh"] * w["sales_mwh"]
g = w.groupby("place")[["rev", "sales_mwh"]].sum()
p = (g["rev"] / g["sales_mwh"]).rename("usd_mwh").reset_index()
us = p.loc[p["place"] == "US", "usd_mwh"]
s = p[p["place"] != "US"].sort_values(["usd_mwh", "place"])
print("states=%%d" %% len(s))
print("us_cents_kwh=%%.6f" %% (us.iloc[0] / 10))
print("low1_cents_kwh=%%.6f" %% (s["usd_mwh"].iloc[0] / 10))
print("high1_cents_kwh=%%.6f" %% (s["usd_mwh"].max() / 10))
print("low2_cents_kwh=%%.6f" %% (s["usd_mwh"].iloc[1] / 10))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, retail_price_states: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring value, replace force",
        "keep place month what value",
        "reshape wide value, i(place month) j(what) string",
        "generate rev = valueprice_usd_mwh * valuesales_mwh",
        "collapse (sum) rev valuesales_mwh, by(place)",
        "generate cents = rev / valuesales_mwh / 10",
        "drop if place == \"US\"",
        "sort cents place",
        'display "states=" _N',
        'display "low1_cents_kwh=" %12.6f cents[1]',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23188, the sixteenth thirty's rf02, "Which five states had the highest average commercial electricity price in 2025, in
# cents per kWh?", taken by no answer: its third group named one state). A number of states asked ("which five states", "the three states
# with the highest", "top five states") is read: the card gives that many from the end asked, in order, up to the five this answer gives at
# each end; more than five is refused by name
COUNT_WORDS_188 = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "twenty": 20}
COUNT_188 = re.compile(r"\b(two|three|four|five|six|seven|eight|nine|ten|twenty|\d{1,2})\s+(?:us\s+)?states\b", re.IGNORECASE)
MATCH = MATCH[:2] + [tuple(MATCH[2]) + ("which states", "what states", "which us states", "what us states", "states had the", "states have the",
                                        "states with the", "states paid", "states pay")
                     + tuple(f"{w} states" for w in ("two", "three", "four", "five", "2", "3", "4", "5", "six", "seven", "eight", "nine", "ten",
                                                     "6", "7", "8", "9", "10", "twenty", "20"))]
_compute_188 = compute
_card_188 = card


def compute(in_dir=None, question=None):      # noqa: F811
    m = COUNT_188.search(question or "")
    k = None
    if m:
        k = int(m.group(1)) if m.group(1).isdigit() else COUNT_WORDS_188[m.group(1).lower()]
        if k > SHOW:
            raise NoData(f"the question asks for {k} states; this answer gives the {SHOW} states at each end of the ranking")
    rows, meta = _compute_188(in_dir, question)
    meta["count"] = k if k and k > 1 else None
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_188(rows, meta, n)
    k = meta.get("count")
    if not k or meta.get("rank") or meta["lead"] not in ("low", "high"):
        return out
    side, word = meta["lead"], "lowest" if meta["lead"] == "low" else "highest"
    other, oword = ("high", "highest") if side == "low" else ("low", "lowest")
    who = SECTORS[meta["sector"]]
    what = f"{'all-sector' if meta['sector'] == 'ALL' else who} retail electricity price"
    order = ", ".join(f"{place_name(n[f'{side}{j}_state'])} {fmt(n[f'{side}{j}_cents_kwh'], 2)}" for j in range(1, k + 1) if f"{side}{j}_state" in n)
    us = f". The US average was {fmt(n['us_cents_kwh'], 2)}" if n.get("us_cents_kwh") is not None else ""
    words = {2: "two", 3: "three", 4: "four", 5: "five"}
    out["subtitle"] = (f"The {words[k]} states with the {word} average {what} in {meta['label']}, in cents per kWh: {order}. The {oword} was "
                       f"{place_name(n[f'{other}1_state'])}, {fmt(n[f'{other}1_cents_kwh'], 2)}{us}")
    return out


# chain 910 (session 23202, the seventeenth thirty's sf02, a retail energy buyer's "In which three states did commercial customers pay the
# least for electricity in 2024, in cents per kWh?", refused whole because Rhode Island's November 2024 sales are not held). A state not
# whole in the year is left out of the ranking, and the card says so, only when it cannot be among the states asked: its price over the
# year is its monthly prices weighted by sales, so it lies between its lowest and its highest monthly price, and every monthly price must be
# held; asked for the lowest, its lowest month must be above the last state given (the third lowest, asked for three), and asked for the
# highest its highest month below it. Otherwise the year stays refused as before. "Pay (paid) the least" and "the most" name the ends
LOW = re.compile(LOW.pattern[:-3] + r"|pa(?:y|ys|id|ying) the least|cost the least|pa(?:y|ys|id|ying) less)\b")
HIGH = re.compile(HIGH.pattern[:-3] + r"|pa(?:y|ys|id|ying) the most|cost the most|pa(?:y|ys|id|ying) more)\b")
_compute_202 = compute
_card_202 = card


def compute(in_dir=None, question=None):      # noqa: F811
    global STATES
    try:
        return _compute_202(in_dir, question)
    except NoData as e:
        first = e
    if "not whole for" not in str(first):
        raise first
    sector, year, lead = read_question(question)
    months = [f"{year}-{k:02d}" for k in range(1, 13)]
    want = {f"eia:retail_price:{p}:{sector}": (p, "price") for p in STATES + ["US"]}
    want.update({f"eia:retail_sales:{p}:{sector}": (p, "sales") for p in STATES + ["US"]})
    d = pd.concat([read_table(t, in_dir, keep=lambda c: c["entity"].isin(list(want)) & (c["ts_utc"].str[:4] == year)) for t in TABLES], ignore_index=True)
    have = {}
    for r in d.itertuples():
        p, what = want[r.entity]
        have.setdefault(p, {}).setdefault(what, {})[r.ts_utc[:7]] = float(r.value)
    short = {}
    for p in STATES + ["US"]:
        gone = {w: [m for m in months if m not in have.get(p, {}).get(w, {})] for w in ("price", "sales")}
        if gone["price"] or gone["sales"]:
            if p == "US" or gone["price"]:
                raise first
            short[p] = (gone["sales"], min(have[p]["price"].values()) / 10, max(have[p]["price"].values()) / 10)
    keep = STATES
    STATES = [s for s in keep if s not in short]
    try:
        rows, meta = _compute_202(in_dir, question)
    finally:
        STATES = keep
    n = numbers(rows)
    k = meta.get("count") or meta.get("rank") or 1
    k_low, k_high = (k if lead == "low" else 1), (k if lead == "high" else 1)      # every card names the other end's first too
    for p, (gone, lo, hi) in short.items():
        if not (lo > n[f"low{k_low}_cents_kwh"] and hi < n[f"high{k_high}_cents_kwh"]):
            raise first
    meta["left_out"] = [(p, gone, lo, hi) for p, (gone, lo, hi) in sorted(short.items())]
    meta["left_k"] = (k_low, k_high)
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_202(rows, meta, n)
    if not meta.get("left_out"):
        return out
    (k_low, k_high), lead = meta["left_k"], meta["lead"]
    out["subtitle"] = out["subtitle"].replace(f"of the {fmt(n['states'], 0)} states and the District of Columbia held",
                                              "of the fifty states and the District of Columbia ranked", 1)
    names = [place_name(p) for p, *_ in meta["left_out"]]
    out["subtitle"] += f"; {' and '.join(names)} {'is' if len(names) == 1 else 'are'} not ranked (a month's sales are not held)"
    for p, gone, lo, hi in meta["left_out"]:
        ms = ", ".join(pd.Period(m, "M").strftime("%B %Y") for m in gone)
        bound = [f"its lowest monthly price, {fmt(lo, 2)} cents per kWh, is above the {'lowest' if k_low == 1 else ORD_WORDS.get(k_low, str(k_low)) + '-lowest'} "
                 f"state's year, {fmt(n[f'low{k_low}_cents_kwh'], 2)}",
                 f"its highest, {fmt(hi, 2)}, is below the {'highest' if k_high == 1 else ORD_WORDS.get(k_high, str(k_high)) + '-highest'} "
                 f"state's year, {fmt(n[f'high{k_high}_cents_kwh'], 2)}"]
        out["why"] += (f" {place_name(p)} is not ranked: its {SECTORS[meta["sector"]]} sales of {ms} are not held, so its price over the year is not "
                       f"read; that price lies between its lowest and highest monthly price (all twelve held), and {' and '.join(bound)}, so it is "
                       "not among the states given.")
    return out
