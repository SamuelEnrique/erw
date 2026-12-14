"""Research answer: how many grid emergency notices CAISO or ERCOT issued in a year or a month, by kind.

Chain 840 (part D2, the sixty's c03 and c10, which the planner had answered). CAISO's Grid Emergencies History Report as
the warehouse holds it (caiso_grid_emergencies: every Flex Alert, Restricted Maintenance Operations notice, Energy
Emergency Alert, stage and transmission emergency, one row per notice type, region, time frame and Pacific day covered),
and ERCOT's notices as the warehouse holds them (ercot_grid_notices: its news releases and operations messages, one row per
notice and Central day covered). The count is of those rows, notice-days, as each table keeps them, with the days on which
any notice stood; a notice that ran three days is three rows. A period is read only when the source covers all of it: up to
the report's revision date (CAISO, from the table's header) or the day the notices were read (ERCOT); a period after that
is refused, never counted as quiet. The question names the grid and a year or a month with its year (else the latest
whole year covered).
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, in_dir_of, named_month, read_table, table_line

NAME = "grid_notices"
TITLE = "GRID EMERGENCY NOTICES IN A PERIOD"
ASKS = "How many grid emergency notices (Flex Alerts, Energy Emergency Alerts, watches and the like) did CAISO or ERCOT issue in a year or a month, by kind?"
MATCH = [("caiso", "california", "ercot", "texas"), ("emergenc", "notice", "alert", "eea", "watch", "conservation appeal", "flex alert"),
         ("how many", "number of", "count")]
AVOID = ("price", "forecast", "outage", "carbon", "batter", "demand response", "how long") + ("hour",)      # chain 840 (BW33): it counts notice-days, not hours in effect
PLACES = {"caiso", "california", "ercot", "texas"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
TABLES = ["caiso_grid_emergencies", "ercot_grid_notices"]
GRIDS = {"CAISO": ((" caiso ", " california "), "caiso_grid_emergencies"), "ERCOT": ((" ercot ", " texas "), "ercot_grid_notices")}
CSV_NAME = "erw_2026_research_grid_notices.csv"
# chain 840 (D2, the fourth twenty's y01, y05, y08): a kind of notice named is counted alone, not answered with every kind
KIND_WORDS = [(("eea watch",), ("eea_watch",), "EEA Watch"),
              (("energy emergency alert", " eea", "eeas"), ("eea1", "eea2", "eea3"), "Energy Emergency Alert"),
              (("flex alert", "power watch"), ("flex_alert",), "Flex Alert"),
              (("restricted maintenance", " rmo"), ("rmo",), "Restricted Maintenance Operations notice"),
              (("transmission emergenc",), ("transmission_emergency",), "transmission emergency"),
              (("conservation appeal",), ("conservation_appeal",), "conservation appeal"),
              (("voluntary conservation",), ("voluntary_conservation",), "voluntary conservation notice"),
              (("weather watch",), ("weather_watch",), "weather watch"),
              (("rotating outage",), ("rotating_outages",), "rotating outage notice")]


def kinds_named(q):
    for words, kinds, label in KIND_WORDS:
        if any(w in q for w in words):
            return kinds, label
    return None, None


def covered_from(table, d, in_dir):
    """The first year the source covers (chain 840, window 2's row BW61): the header's "Coverage: ... from YYYY" where it says
    so (ERCOT's news releases from 2010), else the year of the first notice held (CAISO's report begins in 1998)."""
    with open(os.path.join(in_dir_of(in_dir), table + ".csv"), encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.startswith("#"):
                break
            m = re.match(r"#\s*Coverage:.*?\bfrom ((?:19|20)\d\d)\b", line)
            if m:
                return int(m.group(1))
    return int(str(d["event_date"].dropna().min())[:4]) if len(d) else None


def covered_to(table, d, in_dir):
    """The last day the source covers: CAISO's report revision date in the header, else the newest read of the rows."""
    with open(os.path.join(in_dir_of(in_dir), table + ".csv"), encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.startswith("#"):
                break
            m = re.search(r"revision date (\d{1,2})/(\d{1,2})/(\d{4})", line)
            if m:
                return pd.Timestamp(int(m.group(3)), int(m.group(1)), int(m.group(2)))
            m = re.search(r"Retrieved:\s*(\d{4})-?(\d{2})-?(\d{2})", line)
            if m and "retrieved_at" not in d:
                last = pd.Timestamp(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    if "retrieved_at" in d and d["retrieved_at"].notna().any():
        return pd.Timestamp(d["retrieved_at"].dropna().max()[:10])
    return locals().get("last")


def compute(in_dir=None, question=None):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    grids = [g for g, (words, _) in GRIDS.items() if any(w in q for w in words)]
    if len(grids) != 1:
        raise NoData("the question names no grid this answer reads (CAISO or ERCOT), or both")
    grid = grids[0]
    table = GRIDS[grid][1]
    month = named_month(question)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if not month and len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one period")
    d = read_table(table, in_dir)
    upto = covered_to(table, d, in_dir)
    if upto is None:
        raise NoData("the table does not say to which day its source covers")
    if month:
        per = pd.Period(month, "M")
    elif years:
        per = pd.Period(years[0], "Y")
    else:
        per = pd.Period(str(upto.year - 1 if upto < pd.Timestamp(upto.year, 12, 31) else upto.year), "Y")
    label = per.strftime("%B %Y") if month else str(per.year)
    first = covered_from(table, d, in_dir)
    if first is not None and per.end_time.year < first:
        raise NoData(f"{'CAISO' if grid == 'CAISO' else 'ERCOT'}'s source as held begins in {first}, so {label} is not covered; a year before a source begins is not counted as quiet")
    if per.end_time.normalize() > upto:
        raise NoData(f"the source is covered to {upto.strftime('%d %B %Y').lstrip('0')}, so {label} is not whole in it; a period not covered is not counted as quiet")
    g = d[(d["event_date"] >= per.start_time.strftime("%Y-%m-%d")) & (d["event_date"] <= per.end_time.strftime("%Y-%m-%d"))].sort_values(["event_date", "event_type"])
    kinds, kind_label = kinds_named(q)
    if kinds:
        g = g[g["event_type"].isin(kinds)]
    read = d["retrieved_at"].dropna().max() if "retrieved_at" in d else upto.strftime("%Y-%m-%d")
    rows = [{"grid": grid, "day": r["event_date"], "kind": r["event_type"], "label": r.get("x_label", ""), "region": r.get("x_region", ""),
             "table": table, "read": r["retrieved_at"] if "retrieved_at" in d and isinstance(r.get("retrieved_at"), str) else read} for _, r in g.iterrows()]
    if not rows:
        rows = [{"grid": grid, "day": "", "kind": "none", "label": "", "region": "", "table": table, "read": read}]
    kind = "the period named" if (month or years) else "no period was named: the latest whole year covered"
    return rows, {"tables": [table_line(table, in_dir)], "grid": grid, "label": label, "kind": kind, "upto": upto.strftime("%Y-%m-%d"),
                  "kind_named": kind_label,
                  "asks": (f"How many {kind_label} notice-days did {grid} have in {label}? ({kind})" if kind_label else
                           f"How many grid emergency notices did {grid} issue in {label}, by kind? ({kind})")}


def numbers(rows):
    real = [r for r in rows if r["kind"] != "none"]
    kinds = {}
    for r in real:
        kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
    out = {"notice_days": len(real), "days": len({r["day"] for r in real}), "kinds": len(kinds)}
    for i, (k, v) in enumerate(sorted(kinds.items(), key=lambda x: (-x[1], x[0]))[:3], 1):
        out[f"kind{i}"], out[f"kind{i}_count"] = k, v
    return out


WORDS = {"flex_alert": "Flex Alert", "rmo": "Restricted Maintenance Operations", "transmission_emergency": "transmission emergency", "eea_watch": "EEA Watch",
         "eea1": "Energy Emergency Alert 1", "eea2": "Energy Emergency Alert 2", "eea3": "Energy Emergency Alert 3", "weather_watch": "weather watch",
         "conservation_appeal": "conservation appeal", "voluntary_conservation": "voluntary conservation notice", "rotating_outages": "rotating outages",
         "ocn": "operating condition notice", "ocn_weather": "operating condition notice for weather", "advisory": "advisory", "watch": "watch",
         "power_watch": "power watch", "emergency_notice": "emergency notice", "update": "update", "statement": "statement"}


def card(rows, meta, n):
    src = "CAISO's Grid Emergencies History Report" if meta["grid"] == "CAISO" else "ERCOT's news releases and operations messages"
    if meta.get("kind_named"):
        k = meta["kind_named"]
        sub = (f"{src} {'lists' if meta['grid'] == 'CAISO' else 'list'} no {k} in {meta['label']}" if not n["notice_days"] else
               f"In {meta['label']}, {src} {'gives' if meta['grid'] == 'CAISO' else 'give'} {fmt(n['notice_days'], 0)} {k} notice-day"
               f"{'s' if n['notice_days'] != 1 else ''}, on {fmt(n['days'], 0)} day{'s' if n['days'] != 1 else ''}")
    elif not n["notice_days"]:
        sub = f"{src} {'lists' if meta['grid'] == 'CAISO' else 'list'} no notice in {meta['label']}"
    else:
        top = ", ".join(f"{WORDS.get(n[f'kind{i}'], n[f'kind{i}'].replace('_', ' '))} {n[f'kind{i}_count']}" for i in (1, 2, 3) if f"kind{i}" in n)
        sub = (f"In {meta['label']}, {src} give {fmt(n['notice_days'], 0)} notice-days, on {fmt(n['days'], 0)} days; by kind, {top}"
               + (" and others" if n["kinds"] > 3 else ""))
        if meta["grid"] == "CAISO":
            sub = sub.replace(f"{src} give", f"{src} gives")
    why = (f"Each row of the table is one notice type, region and day covered (a notice that ran three days counts three), {meta['kind']}. "
           f"The source is covered to {meta['upto']}; a period after it is refused, not counted as quiet. An update or statement is a row of its own "
           "in ERCOT's notices.")
    by = {}
    for r in rows:
        if r["kind"] != "none":
            by[r["kind"]] = by.get(r["kind"], 0) + 1
    ks = sorted(by, key=lambda k: -by[k])
    out = {"title": TITLE, "subtitle": sub, "why": why,
           "callouts": [callout(f"{meta['grid']} notices", meta["label"], f"{fmt(n['notice_days'], 0)} notice-days", "days", fmt(n["days"], 0))]}
    if ks:
        out["chart"] = {"kind": "bars_free", "x": [WORDS.get(k, k) for k in ks], "x_label": f"Kind of notice, {meta['grid']}, {meta['label']}",
                        "series": [{"name": "Notice-days", "type": "bar", "unit": "notice-days", "values": [by[k] for k in ks]}], "y_left_label": "notice-days",
                        "decimals": 0}
    return out


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, grid_notices). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
d = d[d["kind"] != "none"]
print("notice_days=%%d" %% len(d))
print("days=%%d" %% d["day"].nunique())
print("kinds=%%d" %% d["kind"].nunique())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, grid_notices: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        'drop if kind == "none"',
        'display "notice_days=" _N',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW39: notices issued, not cancelled
AVOID = tuple(globals().get("AVOID", ())) + ("cancel",)


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'How many grid emergency notices did CAISO issue in 2022, by kind?'


# chain 910 (session 23018): a condition the engine's list (engine.CONDITION) holds since the fourth twenty, which this answer reads
CONDITIONS_READ = (r"how many days",)      # it counts the days on which a notice stood
