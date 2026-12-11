"""Research answer: how the price of a California carbon allowance moved at auction over the last year.

The California Air Resources Board's joint auction results with Quebec, as the warehouse holds them
(carb_auction_allowance_prices), give each quarterly auction's settlement price for current-vintage allowances (entity
carb:current_auction, USD per metric ton of CO2) and the allowances offered and sold. The latest auction held is compared
with the auction four quarters before it; the highest and lowest settlement since the first auction held are named. The
share sold is the allowances sold over those offered at the latest auction. An auction the table does not hold is not
filled. Chain 840 (part D2, the sixty's s09): an auction named by its month and year is read as the latest, against the auction
four quarters before it; the high and low are then those up to it, and the card names the auction asked.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, named_month, read_table, table_line, pct_of

NAME = "carb_allowance_price"
TITLE = "CALIFORNIA CARBON ALLOWANCE PRICE AT AUCTION"
ASKS = "How did the price of a California carbon allowance move at auction over the last year?"
MATCH = [("carbon", "allowance", "cap-and-trade", "cap and trade", "co2", " carb "), ("california", "carb", "auction")]
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = {"california", "quebec"}
COVERS = {"price", "cost", "pay"}
TAKES_QUESTION = True
ANY_MONTH = True      # chain 840 (D2, s09): an auction named by its month and year
TABLES = ["carb_auction_allowance_prices"]
ENTITY = "carb:current_auction"
CSV_NAME = "erw_2026_research_carb_allowance_price.csv"


MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]


def asked_month(question):
    """chain 840 (D2, the fourth twenty's y04): the same month of two years a year apart reads the later, against the
    auction four quarters before it, which is the earlier; else the one month named, as named_month gives it."""
    q = (question or "").lower()
    pairs = sorted({(int(y), MONTHS.index(m) + 1) for m, y in re.findall(r"\b(" + "|".join(MONTHS) + r") ((?:19|20)\d\d)\b", q)})
    if len(pairs) == 2 and pairs[0][1] == pairs[1][1] and pairs[1][0] - pairs[0][0] == 1:
        return f"{pairs[1][0]}-{pairs[1][1]:02d}"
    return named_month(question)


def compute(in_dir=None, question=None):
    if re.search(r"\b(reserve price|auction reserve|floor price|price floor|ceiling price|price ceiling|price containment)\b", (question or "").lower()):
        # chain 840 (window 2's row BW49): the table holds no reserve price; the settlement price is not given in its place
        raise NoData("CARB's auction table as held gives the settlement price and the allowances offered and sold; no reserve price is held")
    asked = asked_month(question)
    # chain 840 (window 2's row BW51): the advance auction, when asked, from its own rows of the same table
    vint = "advance" if re.search(r"\badvance\b", (question or "").lower()) else "current"
    ent = "carb:advance_auction" if vint == "advance" else ENTITY
    d = read_table("carb_auction_allowance_prices", in_dir, keep=lambda c: c["entity"] == ent)
    if d.empty:
        raise NoData(f"no {vint}-vintage auction rows")
    held = {}
    for _, r in d.iterrows():
        held.setdefault(r["ts_utc"][:7], {})[r["variable"]] = (float(r["value"]), r["retrieved_at"])
    rows = []
    for m in sorted(held):
        v = held[m]
        if "settlement_price" not in v:
            continue
        rows.append({"auction": m, "settlement_usd_t": v["settlement_price"][0],
                     "offered": v.get("allowances_offered", (None,))[0], "sold": v.get("allowances_sold", (None,))[0],
                     "table": TABLES[0], "read": max(x[1] for x in v.values())})
    if asked:
        held_m = [r["auction"] for r in rows]
        if asked not in held_m:
            near = [m for m in held_m if abs((pd.Period(m, "M") - pd.Period(asked, "M")).n) <= 2]
            raise NoData(f"no auction of {pd.Period(asked, 'M').strftime('%B %Y')} is held" + (f" (the nearest held: {', '.join(near)})" if near else ""))
        rows = rows[:held_m.index(asked) + 1]
    if len(rows) < 5:
        raise NoData("fewer than five auctions are held up to the one asked, so none four quarters before it")
    return rows, {"vintage": vint, "tables": [table_line(t, in_dir) for t in TABLES], "asked": bool(asked),
                  "asks": (f"What did a California carbon allowance settle at in the {asked} auction, against four auctions before?" if asked else ASKS)}


def numbers(rows):
    last, prior = rows[-1], rows[-5]
    hi = max(rows, key=lambda r: r["settlement_usd_t"])
    lo = min(rows, key=lambda r: r["settlement_usd_t"])
    return {"latest_auction": last["auction"], "latest_usd_t": last["settlement_usd_t"], "year_before_auction": prior["auction"],
            "year_before_usd_t": prior["settlement_usd_t"], "change_usd_t": round(last["settlement_usd_t"] - prior["settlement_usd_t"], 6),
            "change_pct": round((last["settlement_usd_t"] - prior["settlement_usd_t"]) / prior["settlement_usd_t"] * 100, 6),
            "high_auction": hi["auction"], "high_usd_t": hi["settlement_usd_t"], "low_auction": lo["auction"], "low_usd_t": lo["settlement_usd_t"],
            "first_auction": rows[0]["auction"], "auctions": len(rows),
            "latest_sold_pct": round(last["sold"] / last["offered"] * 100, 6) if last["offered"] and last["sold"] is not None else None}


def card(rows, meta, n):
    way = "rose" if n["change_usd_t"] > 0 else "fell"
    sub = (f"A{'n' if meta.get('vintage') == 'advance' else ''} {meta.get('vintage', 'current')}-vintage California allowance settled at USD {fmt(n['latest_usd_t'], 2)} per ton at the {n['latest_auction']} auction; it {way} "
           f"{fmt(abs(pct_of(n['latest_usd_t'], n['year_before_usd_t'])), 1)}% from USD {fmt(n['year_before_usd_t'], 2)} four auctions before")
    why = (f"CARB's joint auction results, {meta.get('vintage', 'current')}-vintage settlement price, {n['auctions']} auctions from {n['first_auction']} to {n['latest_auction']}: "
           f"USD {fmt(n['year_before_usd_t'], 2)} in {n['year_before_auction']}, USD {fmt(n['latest_usd_t'], 2)} in {n['latest_auction']}. The highest was "
           f"USD {fmt(n['high_usd_t'], 2)} ({n['high_auction']}), the lowest USD {fmt(n['low_usd_t'], 2)} ({n['low_auction']}). "
           + (f"{fmt(n['latest_sold_pct'], 1)}% of the allowances offered sold at the {'auction asked' if meta.get('asked') else 'latest auction'}. "
              if n["latest_sold_pct"] is not None else "")
           + ("The highest and lowest are of the auctions up to the one asked. " if meta.get("asked") else "")
           + "An auction's price is not the secondary market's.")
    chart = {"kind": "bars_free", "x": [r["auction"] for r in rows], "x_label": "Auction",
             "series": [{"name": f"Settlement price, {meta.get('vintage', 'current')} vintage, USD per ton CO2", "type": "line", "unit": "USD/t", "values": [r["settlement_usd_t"] for r in rows]}],
             "y_left_label": "USD per ton", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Settlement price, per ton", n["year_before_auction"], f"USD {fmt(n['year_before_usd_t'], 2)}", n["latest_auction"], f"USD {fmt(n['latest_usd_t'], 2)}"),
                         callout("Range since the first auction held", n["low_auction"], f"USD {fmt(n['low_usd_t'], 2)}", n["high_auction"], f"USD {fmt(n['high_usd_t'], 2)}")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, carb_allowance_price). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip).sort_values("auction")
last, prior = d.iloc[-1], d.iloc[-5]
print("latest_usd_t=%%.3f" %% last["settlement_usd_t"])
print("year_before_usd_t=%%.3f" %% prior["settlement_usd_t"])
print("change_pct=%%.6f" %% ((last["settlement_usd_t"] - prior["settlement_usd_t"]) / prior["settlement_usd_t"] * 100))
print("high_usd_t=%%.3f" %% d["settlement_usd_t"].max())
print("low_usd_t=%%.3f" %% d["settlement_usd_t"].min())
print("auctions=%%d" %% len(d))
print("latest_sold_pct=%%.6f" %% (last["sold"] / last["offered"] * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, carb_allowance_price: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring settlement_usd_t offered sold, replace force",
        "sort auction",
        'display "auctions=" _N',
        'display "latest_usd_t=" %9.3f settlement_usd_t[_N]',
        'display "year_before_usd_t=" %9.3f settlement_usd_t[_N-4]',
        'display "change_pct=" %9.6f (settlement_usd_t[_N] - settlement_usd_t[_N-4]) / settlement_usd_t[_N-4] * 100',
        'display "latest_sold_pct=" %9.6f sold[_N] / offered[_N] * 100',
        "summarize settlement_usd_t",
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW37 (8): the price, not how many were sold
AVOID = tuple(globals().get("AVOID", ())) + ("how many", " sold", "volume", "quantity")
