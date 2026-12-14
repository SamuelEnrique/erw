"""Research answer: how much electricity a state or the US generated from each fuel, in a year or the latest month held.

Chain 840 (part D2, the twenty's p01, p02, p04, p08 and p09). The ERW's generation mix by state (state_generation_mix_monthly,
derived from EIA Form EIA-923 by docs/methods/generation_mix.md): net generation, all sectors, in MWh, by fuel group, each
month, for every state and the US. The question names the place (a state, or the US when it names none), the fuel (or none:
then the fuels are ranked) and the period: a calendar year the table holds whole (all twelve months), the latest month held,
or, when it names neither, the latest whole calendar year held, which the card says. A year the table does not hold whole is
not answered; nothing is filled. Solar is utility scale only (EIA's SUN), small-scale rooftop solar is not in it; hydro is
conventional hydroelectric; the table's "oil and other" group joins petroleum with other gases, pumped storage and other
sources, so a question about oil alone is not answered from it. The total is the sum of every group the table holds for
the place and month, EIA's own unassigned part ("not itemized") included.
"""

import os
import re

import pandas as pd

from engine_places import ALL_STATES
from research_common import NoData, callout, do_file, fmt, named_month, read_table, table_line

NAME = "generation_mix"
TITLE = "WHAT GENERATED THE ELECTRICITY"
ASKS = "How much electricity did a state or the US generate from each fuel, in a whole year or the latest month held?"
MATCH = [("generat",), ("wind", "solar", "gas", "coal", "nuclear", "hydro", "fuel", "oil", "renewable", "source"),
         ("electricity", "power", "mwh", "twh", "gwh")]
AVOID = ("outage", "out of service", "offline", "capacity", "curtail", "forecast", "emission", "carbon",
         " ercot", " caiso", " spp ", "southwest power pool")      # chain 840 (D2, i03): a grid is not a state; the grid share answer reads it
PLACES = set(ALL_STATES) | {"district of columbia", "washington dc", "washington d c", "puerto rico"}      # chain 840 (BW62)
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True       # a named year is read by the module (engine.pick lets it through)
ANY_MONTH = True      # chain 840 (window 2's row BW69): a month named with its year is read too, the latest held among them
TABLES = ["state_generation_mix_monthly"]
CSV_NAME = "erw_2026_research_generation_mix.csv"
CODES = {"alabama": "AL", "alaska": "AK", "arizona": "AZ", "arkansas": "AR", "california": "CA", "colorado": "CO", "connecticut": "CT",
         "delaware": "DE", "florida": "FL", "georgia": "GA", "hawaii": "HI", "idaho": "ID", "illinois": "IL", "indiana": "IN", "iowa": "IA",
         "kansas": "KS", "kentucky": "KY", "louisiana": "LA", "maine": "ME", "maryland": "MD", "massachusetts": "MA", "michigan": "MI",
         "minnesota": "MN", "mississippi": "MS", "missouri": "MO", "montana": "MT", "nebraska": "NE", "nevada": "NV", "new hampshire": "NH",
         "new jersey": "NJ", "new mexico": "NM", "new york": "NY", "north carolina": "NC", "north dakota": "ND", "ohio": "OH", "oklahoma": "OK",
         "oregon": "OR", "pennsylvania": "PA", "rhode island": "RI", "south carolina": "SC", "south dakota": "SD", "tennessee": "TN",
         "texas": "TX", "utah": "UT", "vermont": "VT", "virginia": "VA", "washington": "WA", "west virginia": "WV", "wisconsin": "WI",
         "wyoming": "WY"}
# chain 840 (window 2's row BW62): EIA's state tables hold the District of Columbia and Puerto Rico too; a name the list did
# not hold was dropped and the US answered. "Washington DC" is read before Washington state
CODES.update({"district of columbia": "DC", "washington dc": "DC", "washington d c": "DC", "puerto rico": "PR"})
SHOWN = {"DC": "the District of Columbia", "PR": "Puerto Rico"}


def states_in(q):
    """The state names in a question padded and lower-cased, Washington DC and West Virginia read whole."""
    states = [s for s in CODES if f" {s} " in q]
    if any(CODES[s] == "DC" for s in states) and "washington" in states and q.count(" washington ") == sum(q.count(f" {s} ") for s in ("washington dc", "washington d c")):
        states.remove("washington")
    if "west virginia" in states and "virginia" in states and q.count(" virginia ") == q.count(" west virginia "):
        states.remove("virginia")
    codes = []
    for s in states:      # two names of one place are one place
        if CODES[s] not in [CODES[x] for x in codes]:
            codes.append(s)
    return codes


def place_name(code):
    return "the US" if code == "US" else SHOWN.get(code) or next(s.title() for s, c in CODES.items() if c == code)


GROUPS = {"coal": "coal", "natural_gas": "natural gas", "nuclear": "nuclear", "hydro": "conventional hydroelectric", "wind": "wind",
          "solar": "utility-scale solar", "other_renewables": "other renewables (geothermal, biomass)", "oil_and_other": "oil and other",
          "not_itemized": "not itemized by EIA"}
FUEL_WORDS = [("natural gas", ["natural_gas"]), (" gas", ["natural_gas"]), ("coal", ["coal"]), ("nuclear", ["nuclear"]), ("hydro", ["hydro"]),
              ("wind", ["wind"]), ("solar", ["solar"]), ("geothermal", ["other_renewables"]), ("biomass", ["other_renewables"]),
              ("renewable", ["hydro", "wind", "solar", "other_renewables"])]


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    states = states_in(q)      # chain 840 (BW62)
    if "west virginia" in states and "virginia" in states and q.count(" virginia ") == q.count(" west virginia "):
        states.remove("virginia")      # "virginia" read inside "west virginia" only
    if len(states) > 1:
        raise NoData("the question names more than one state; this answer reads one place")
    place = CODES[states[0]] if states else "US"
    if re.search(r"\boil\b|\bpetroleum\b", q):
        raise NoData("the table's \"oil and other\" group joins petroleum with other gases, pumped storage and other sources; oil alone is not a group of it")
    fuels = []
    for word, gs in FUEL_WORDS:
        if word in q:
            for g in gs:
                if g not in fuels:
                    fuels.append(g)
    month = named_month(question)      # chain 840 (BW69): "September 2026"
    years = [] if month else re.findall(r"\b((?:19|20)\d\d)\b", q)
    if len(set(years)) > 1:
        raise NoData("the question names more than one year; this answer reads one period")
    latest_month = month or bool(re.search(r"\b(latest|last|most recent|this) month\b", q))
    return place, fuels, (years[0] if years else None), latest_month


def each_asked(question, fuels):
    """True when the question names two or more fuels one by one (chain 910, session 23018, the fourth twenty's p12): each is then given, and
    their sum after; "renewable" names one group of several and stays one sum."""
    return len(fuels) > 1 and "renewable" not in (question or "").lower()


def compute(in_dir=None, question=None):
    place, fuels, year, latest_month = read_question(question)
    ent = "eia:" + place
    d = read_table("state_generation_mix_monthly", in_dir, keep=lambda c: c["entity"] == ent)
    if d.empty:
        raise NoData(f"no generation rows for {place}")
    d["month"] = d["ts_utc"].str[:7]
    d["group"] = d["variable"].str.replace("net_generation_", "", regex=False).str.replace("_mwh", "", regex=False)
    months = sorted(d["month"].unique())
    whole = sorted(y for y in {m[:4] for m in months} if sum(m[:4] == y for m in months) == 12)
    if year is not None:
        if year not in whole:
            held = [m for m in months if m[:4] == year]
            raise NoData(f"the table does not hold {year} whole for {place}" + (f" (it holds {held[0]} to {held[-1]})" if held else ""))
        span, label, kind = [m for m in months if m[:4] == year], year, "the year named"
    elif isinstance(latest_month, str):      # chain 840 (BW69): a month named
        if latest_month not in months:
            raise NoData(f"the table holds no {pd.Period(latest_month, 'M').strftime('%B %Y')} for {place} (it holds {months[0]} to {months[-1]})")
        span = [latest_month]
        label, kind = pd.Period(latest_month, "M").strftime("%B %Y"), "the month named"
    elif latest_month:
        span = [months[-1]]
        label, kind = pd.Period(months[-1], "M").strftime("%B %Y"), "the latest month held"
    else:
        if not whole:
            raise NoData(f"the table holds no whole year for {place}")
        span, label, kind = [m for m in months if m[:4] == whole[-1]], whole[-1], "no period was named: the latest whole year held"
    g = d[d["month"].isin(span)]
    rows = [{"place": place, "month": r["month"], "group": r["group"], "mwh": float(r["value"]), "table": TABLES[0], "read": r["retrieved_at"]}
            for _, r in g.sort_values(["month", "group"]).iterrows()]
    where = place_name(place)
    asks = f"How much electricity did {where} generate" + (f" from {' and '.join(GROUPS[f] for f in fuels)}" if fuels else ", and from which fuels,") + \
        f" in {label}? ({kind})"
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "asks": asks, "place": place, "where": where, "fuels": fuels,
                  "label": label, "kind": kind, "each": each_asked(question, fuels)}


def numbers(rows):
    by = {}
    for r in rows:
        by[r["group"]] = by.get(r["group"], 0.0) + r["mwh"]
    total = sum(by.values())
    rank = sorted(((k, v) for k, v in by.items() if k != "not_itemized"), key=lambda kv: -kv[1])
    out = {"months": len({r["month"] for r in rows}), "total_mwh": round(total, 6), "top_group": rank[0][0], "top_mwh": round(rank[0][1], 6),
           "top_share_pct": round(rank[0][1] / total * 100, 6) if total else None}
    for k, v in by.items():
        out[f"{k}_mwh"] = round(v, 6)
        out[f"{k}_share_pct"] = round(v / total * 100, 6) if total else None
    return out


def twh(v):
    return f"{fmt(v / 1e6, 1 if v >= 1e7 else 2)} TWh"


def card(rows, meta, n):
    fuels, where, label = meta["fuels"], meta["where"], meta["label"]
    rank = sorted(((k, n[f"{k}_mwh"]) for k in GROUPS if f"{k}_mwh" in n and k != "not_itemized"), key=lambda kv: -kv[1])
    lead = f"In {label}, {where} generated {twh(n['total_mwh'])} of electricity (net, all sectors)"
    if fuels:
        missing = [f for f in fuels if f"{f}_mwh" not in n]
        if missing:
            raise NoData(f"the table holds no {', '.join(GROUPS[f] for f in missing)} generation for {meta['place']} in {label}")
        v = sum(n[f"{f}_mwh"] for f in fuels)
        name = " and ".join(GROUPS[f] for f in fuels)
        sub = f"{lead}; {name} {twh(v)}, {fmt(v / n['total_mwh'] * 100, 1)}% of it"
        if meta.get("each"):      # session 23018: each fuel named, then together
            parts = [f"{GROUPS[f]} {twh(n[f + '_mwh'])} ({fmt(n[f + '_share_pct'], 1)}%)" for f in fuels]
            sub = (f"{lead}; " + ", ".join(parts[:-1]) + " and " + parts[-1]
                   + f", together {twh(v)}, {fmt(v / n['total_mwh'] * 100, 1)}% of it")
    else:
        sub = f"{lead}; the most came from {GROUPS[rank[0][0]]}, {twh(rank[0][1])} ({fmt(n[rank[0][0] + '_share_pct'], 1)}%)"
    sub += f". The largest source was {GROUPS[rank[0][0]]}" if fuels and rank[0][0] not in fuels else ""
    why = (f"The ERW's generation mix by state, from EIA Form EIA-923 (net generation, all sectors), summed over {n['months']} "
           f"month{'s' if n['months'] != 1 else ''} ({meta['kind']}). Shares are of the sum of every fuel group the table holds. "
           "Solar is utility scale only: small-scale rooftop solar is not in EIA-923's monthly state figures. "
           + "; ".join(f"{GROUPS[k]} {twh(v)}" for k, v in rank) + ".")
    chart = {"kind": "bars_free", "x": [GROUPS[k] for k, _ in rank], "x_label": f"Fuel, {where}, {label}",
             "series": [{"name": "Net generation, TWh", "type": "bar", "unit": "TWh", "values": [round(v / 1e6, 3) for _, v in rank]}],
             "y_left_label": "TWh", "decimals": 2}
    focus = fuels[0] if fuels else rank[0][0]
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Net generation, all fuels", where, twh(n["total_mwh"]), label, f"{n['months']} months" if n["months"] > 1 else "one month"),
                         callout(GROUPS[focus].capitalize(), "share", f"{fmt(n[focus + '_share_pct'], 1)}%", "amount", twh(n[focus + "_mwh"]))]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, generation_mix). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
by = d.groupby("group")["mwh"].sum()
total = by.sum()
print("total_mwh=%%.3f" %% total)
for g, v in by.items():
    print("%%s_mwh=%%.3f" %% (g, v))
    print("%%s_share_pct=%%.6f" %% (g, v / total * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, generation_mix: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mwh, replace force",
        "egen total = total(mwh)",
        'display "total_mwh=" %16.3f total[1]',
        "collapse (sum) mwh (first) total, by(group)",
        "list group mwh, noobs",
        "generate share_pct = mwh / total * 100",
        "list group share_pct, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's row BW53, p10): a plant named is not a state's or the country's generation
from q_nuclear_outage_day import PLANT_WORDS as _PLANTS  # noqa: E402
AVOID = tuple(globals().get("AVOID", ())) + tuple(_PLANTS) + ("reactor", " plant ", "station")


# chain 910 (session 23025): "which state generated the most electricity from solar" was given the country's total
AVOID = tuple(globals().get("AVOID", ())) + ("which state", "what state", "which states", "what states", "states generated", "top state",
                                             "leading state", "by state", "rank the states", "states ranked")
