"""Research answer: how much US nuclear capacity was out of service on a day named, against the same day a year before.

Chain 840 (part D2, the sixty's i08, which the planner had answered). EIA's daily status of US nuclear power plants, as the
warehouse holds it (eia_nuclear_outages_daily): each day the fleet's capacity (MW) and the capacity in outage (MW), planned
and unplanned together. The question names the day with its month and year; that day is read, and the same date a year
before beside it. A day the table does not hold is not filled: the question is refused, naming the nearest days held.
This answer takes a question only when it names a month (MATCH); with no day it is refused, and the year answer
(nuclear_outage_year) is the one for this year.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "nuclear_outage_day"
TITLE = "US NUCLEAR CAPACITY OUT OF SERVICE ON A DAY"
ASKS = "How much US nuclear capacity was out of service on a day named, against the same day a year before?"
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
MATCH = [("nuclear", "reactor"), ("outage", "out of service", "offline", "off line", "down", "refuel"), tuple(MONTHS) + (
    "latest day", "most recent day", "last day held", "newest day", "yesterday", "today") + tuple(f"-{m:02d}-" for m in range(1, 13))]
# chain 840 (BW36): the words for each plant EIA lists, and the start of its name in the table's node column
PLANTS = [(("arkansas nuclear one", "arkansas nuclear"), "Arkansas Nuclear One"), (("beaver valley",), "Beaver Valley"), (("braidwood",), "Braidwood"),
          (("browns ferry",), "Browns Ferry"), (("brunswick nuclear", "brunswick plant", "brunswick reactor", "brunswick station"), "Brunswick"),
          (("byron station", "byron generating", "byron nuclear", "byron reactor"), "Byron"), (("callaway",), "Callaway"), (("calvert cliffs",), "Calvert Cliffs"),
          (("catawba",), "Catawba"), (("clinton power", "clinton station", "clinton nuclear", "clinton reactor"), "Clinton"),
          (("columbia generating", "columbia nuclear", "columbia reactor"), "Columbia Generating"), (("comanche peak",), "Comanche Peak"),
          (("cooper nuclear", "cooper station", "cooper reactor"), "Cooper"), (("davis besse", "davis-besse"), "Davis Besse"), (("diablo canyon",), "Diablo Canyon"),
          (("d c cook", "donald c cook", "cook nuclear", "cook plant", "cook reactor"), "Donald C Cook"), (("dresden",), "Dresden"),
          (("hatch",), "Edwin I Hatch"), (("fermi 2", "fermi nuclear", "fermi reactor", "fermi plant"), "Fermi"), (("grand gulf",), "Grand Gulf"),
          (("robinson",), "H B Robinson"), (("shearon harris", "harris nuclear", "harris plant", "harris reactor"), "Harris"),
          (("fitzpatrick",), "James A Fitzpatrick"), (("farley",), "Joseph M Farley"), (("lasalle", "la salle"), "LaSalle"), (("limerick",), "Limerick"),
          (("mcguire",), "McGuire"), (("millstone",), "Millstone"), (("monticello",), "Monticello"), (("nine mile point",), "Nine Mile Point"),
          (("north anna",), "North Anna"), (("oconee",), "Oconee"), (("susquehanna",), "PPL Susquehanna"), (("hope creek",), "PSEG Hope Creek"),
          (("salem nuclear", "salem generating", "salem reactor", "salem plant"), "PSEG Salem"), (("palisades",), "Palisades"), (("palo verde",), "Palo Verde"),
          (("peach bottom",), "Peach Bottom"), (("perry nuclear", "perry plant", "perry reactor", "perry station"), "Perry"), (("point beach",), "Point Beach"),
          (("prairie island",), "Prairie Island"), (("quad cities",), "Quad Cities"), (("ginna",), "R. E. Ginna"), (("river bend",), "River Bend"),
          (("seabrook",), "Seabrook"), (("sequoyah",), "Sequoyah"), (("st lucie", "saint lucie"), "St Lucie"),
          (("surry nuclear", "surry plant", "surry reactor", "surry power"), "Surry"), (("turkey point",), "Turkey Point"),
          (("v c summer", "vc summer", "summer nuclear"), "V C Summer"), (("vogtle",), "Vogtle"), (("waterford",), "Waterford"), (("watts bar",), "Watts Bar"),
          (("wolf creek",), "Wolf Creek")]
PLANT_WORDS = tuple(w for ws, _ in PLANTS for w in ws)
AVOID = ("average", "this year", "worst", "forecast") + PLANT_WORDS      # chain 840 (BW36): a plant named is nuclear_reactors_day's
PLACES = set()
COVERS = set()
TAKES_QUESTION = True
ANY_MONTH = True
ANY_DAY = True
TABLES = ["eia_nuclear_outages_daily"]
ENTITY = "eia_nuclear_outages:US"
CSV_NAME = "erw_2026_research_nuclear_outage_day.csv"


LATEST = ("latest day", "most recent day", "last day held", "newest day")
DAY_WORDS = LATEST + ("yesterday", "today") + tuple(f"-{m:02d}-" for m in range(1, 13))      # chain 840 (BW70, BW71): MATCH's day group


def latest_whole_day(in_dir=None, table="eia_nuclear_outages_daily"):
    """The latest day a table holds both the outage and the capacity for (chain 840, window 2's row BW70): the US table's, or
    the reactors' table's (whose days run later)."""
    d = read_table(table, in_dir, keep=lambda c: ((c["entity"] == ENTITY) if table == "eia_nuclear_outages_daily" else c["entity"].notna())
                   & c["variable"].isin(["capacity", "outage"]))
    held = d.groupby(d["ts_utc"].str[:10])["variable"].nunique()
    return pd.Timestamp(held[held == 2].index.max())


def named_day(question, in_dir=None, table="eia_nuclear_outages_daily"):
    """The day a question names: "4 July 2026", "July 4, 2026", "2026-07-04" (chain 840, BW71), or "the latest day held" (BW70)."""
    low = (question or "").lower()
    iso = {tuple(map(int, x)) for x in re.findall(r"\b((?:19|20)\d\d)-(\d\d)-(\d\d)\b", low)}
    if re.search(r"\b(yesterday|today)\b", low):
        raise NoData(f"the table's latest day held is {latest_whole_day(in_dir, table).strftime('%Y-%m-%d')}; a day is read when it is named, or as the latest day held")
    if any(w in low for w in LATEST) and not iso:
        return latest_whole_day(in_dir, table)
    if len(iso) == 1 and not re.search(r"\b(january|february|march|april|june|july|august|september|october|november|december)\b", low):
        c, b, a = next(iter(iso))
        try:
            return pd.Timestamp(year=c, month=b, day=a)
        except ValueError:
            raise NoData("the question names a day that does not exist")
    q = re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())
    mon = "|".join(MONTHS)
    found = [(int(a), MONTHS.index(b) + 1, int(c)) for a, b, c in re.findall(rf"\b(\d{{1,2}})(?:st|nd|rd|th)? (?:of )?({mon}) ((?:19|20)\d\d)\b", q)]
    found += [(int(b), MONTHS.index(a) + 1, int(c)) for a, b, c in re.findall(rf"\b({mon}) (\d{{1,2}})(?:st|nd|rd|th)? ((?:19|20)\d\d)\b", q)]
    if len(set(found)) != 1:
        raise NoData("the question names no day with its month and year, or more than one; this answer reads one day")
    a, b, c = found[0]
    try:
        return pd.Timestamp(year=c, month=b, day=a)
    except ValueError:
        raise NoData("the question names a day that does not exist")


def compute(in_dir=None, question=None):
    day = named_day(question, in_dir)
    d = read_table("eia_nuclear_outages_daily", in_dir, keep=lambda c: (c["entity"] == ENTITY) & c["variable"].isin(["capacity", "outage"]))
    if d.empty:
        raise NoData("no US nuclear outage rows")
    d["day"] = d["ts_utc"].str[:10]
    held = {}
    for _, r in d.iterrows():
        held.setdefault(r["day"], {})[r["variable"]] = (float(r["value"]), r["retrieved_at"])
    whole = sorted(k for k, v in held.items() if "outage" in v and "capacity" in v)
    want = day.strftime("%Y-%m-%d")
    if want not in whole:
        near = [x for x in (max((k for k in whole if k < want), default=None), min((k for k in whole if k > want), default=None)) if x]
        raise NoData(f"the table holds no outage and capacity for {want}" + (f" (the nearest held: {' and '.join(near)})" if near else ""))
    rows = []
    for role, k in (("day", want), ("year_before", (day - pd.DateOffset(years=1)).strftime("%Y-%m-%d"))):
        if k in whole:
            v = held[k]
            rows.append({"role": role, "day": k, "capacity_mw": v["capacity"][0], "outage_mw": v["outage"][0], "table": TABLES[0],
                         "read": max(v["capacity"][1], v["outage"][1])})
    return rows, {"tables": [table_line(t, in_dir) for t in TABLES], "asks": f"How much US nuclear capacity was out of service on {want}, against a year before?"}


def numbers(rows):
    a = next(r for r in rows if r["role"] == "day")
    b = next((r for r in rows if r["role"] == "year_before"), None)
    out = {"day": a["day"], "outage_mw": a["outage_mw"], "capacity_mw": a["capacity_mw"], "share_pct": round(a["outage_mw"] / a["capacity_mw"] * 100, 6)}
    if b:
        out.update({"year_before_day": b["day"], "year_before_outage_mw": b["outage_mw"],
                    "year_before_share_pct": round(b["outage_mw"] / b["capacity_mw"] * 100, 6)})
    return out


def card(rows, meta, n):
    day = pd.Timestamp(n["day"]).strftime("%d %B %Y").lstrip("0")
    sub = (f"On {day}, {fmt(n['outage_mw'], 0)} MW of US nuclear capacity was out of service, {fmt(n['share_pct'], 1)}% of the fleet's "
           f"{fmt(n['capacity_mw'], 0)} MW")
    if "year_before_day" in n:
        sub += f"; a year before, on {pd.Timestamp(n['year_before_day']).strftime('%d %B %Y').lstrip('0')}, {fmt(n['year_before_outage_mw'], 0)} MW ({fmt(n['year_before_share_pct'], 1)}%)"
    why = ("EIA's daily status of US nuclear power plants, the fleet's capacity and the capacity in outage that day, planned and unplanned together "
           "(refuelling outages are most of it in spring and autumn). A day not held is not filled.")
    chart = {"kind": "bars_free", "x": [r["day"] for r in rows][::-1], "x_label": "Day",
             "series": [{"name": "Capacity out of service, MW", "type": "bar", "unit": "MW", "values": [round(r["outage_mw"], 0) for r in rows][::-1]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("US nuclear out of service", n.get("year_before_day", "a year before"),
                                 f"{fmt(n['year_before_outage_mw'], 0)} MW" if "year_before_day" in n else "not held", n["day"], f"{fmt(n['outage_mw'], 0)} MW")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, nuclear_outage_day). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
a = d[d["role"] == "day"].iloc[0]
print("outage_mw=%%.3f" %% a["outage_mw"])
print("share_pct=%%.6f" %% (a["outage_mw"] / a["capacity_mw"] * 100))
b = d[d["role"] == "year_before"]
if len(b):
    print("year_before_outage_mw=%%.3f" %% b["outage_mw"].iloc[0])
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, nuclear_outage_day: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring outage_mw capacity_mw, replace force",
        'summarize outage_mw if role == "day"',
        'display "outage_mw=" %12.3f r(mean)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = "How much US nuclear capacity was out of service on 4 July 2026, against the same day a year before?"


# chain 910 (session 23018): a condition the engine's list (engine.CONDITION) holds since the fourth twenty, which this answer reads
CONDITIONS_READ = (r"summers?",)      # V C Summer is a plant
