"""Research answer: how much working gas is in US storage in the latest week, against a year before and the five-year average.

EIA's Weekly Natural Gas Storage Report, as the warehouse holds it (eia_gas_storage_weekly), gives working gas in
underground storage in the Lower 48 states (series NW2_EPG0_SWO_R48_BCF, billion cubic feet) for each report week. The
latest week held is compared with the same week one year before (364 days earlier, the same weekday) and with the plain
mean of the same week in each of the five years before it (364, 728, 1,092, 1,456 and 1,820 days earlier). A week the
table does not hold is not filled: the average then names the weeks it lacks and is not given. EIA's own five-year
average is computed by EIA and can differ slightly where report weeks shift between years.

Chain 840 (D2, window 2's row BW20): a question may name a week, as "the first (second, third, fourth, last) week of
November 2025" (the report weeks dated in that month, in order) or by the report's own date ("the week of 7 November
2025"); that week is then read the same way, against the same week of the years before it. A date that is not a report
week held is refused, naming the nearest held.

Chain 840 (D2, window 2's row BW35): the table also holds EIA's regions (East, Midwest, South Central, Mountain, Pacific,
and South Central's salt and nonsalt fields); a question naming one reads that region's series. The week's net change is
the week's level less the report week before it (7 days earlier), as EIA reports it: a fall is a net withdrawal, a rise a
net injection. It is always computed, and leads the card when the question asks for it.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line, pct_of

NAME = "gas_storage_week"
TITLE = "US GAS IN STORAGE, THIS WEEK AGAINST THE PAST"
ASKS = "How much working gas is in US storage in the latest week, against a year before and the five-year average?"
MATCH = [("gas",), ("storage", "stored", "inventor", "stocks")]
AVOID = ("gasoline", "propane", "distillate", "diesel", "jet fuel")      # chain 840 (BW38): "gasoline" holds the letters of "gas"
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = {"lower 48", "south central", "midwest", "east", "mountain", "pacific", "salt", "nonsalt"}
COVERS = set()
TAKES_QUESTION = True
ANY_MONTH = True
ANY_DAY = True
ANY_YEAR = True
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
ORD = {"first": 0, "second": 1, "third": 2, "fourth": 3, "last": -1}


def week_asked(question, held):
    """The report week a question names, or None for the latest; NoData when it names one not held."""
    q = re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())
    mon = "|".join(MONTHS)
    m = re.search(rf"\b(first|second|third|fourth|last) week (?:of|in) ({mon}) ((?:19|20)\d\d)\b", q)
    if m:
        key = f"{m.group(3)}-{MONTHS.index(m.group(2)) + 1:02d}"
        wk = sorted(d for d in held if d[:7] == key)
        if not wk or (ORD[m.group(1)] >= 0 and ORD[m.group(1)] >= len(wk)):
            raise NoData(f"no {m.group(1)} report week of {m.group(2).title()} {m.group(3)} is held")
        return wk[ORD[m.group(1)]]
    days = [(int(a), MONTHS.index(b) + 1, int(c)) for a, b, c in re.findall(rf"\b(\d{{1,2}})(?:st|nd|rd|th)? (?:of )?({mon}) ((?:19|20)\d\d)\b", q)]
    days += [(int(b), MONTHS.index(a) + 1, int(c)) for a, b, c in re.findall(rf"\b({mon}) (\d{{1,2}})(?:st|nd|rd|th)? ((?:19|20)\d\d)\b", q)]
    if days:
        if len(set(days)) > 1:
            raise NoData("the question names more than one day; this answer reads one report week")
        a, b, c = days[0]
        try:
            day = pd.Timestamp(year=c, month=b, day=a).strftime("%Y-%m-%d")
        except ValueError:
            raise NoData("the question names a day that does not exist")
        if day not in held:
            near = [x for x in (max((d for d in held if d < day), default=None), min((d for d in held if d > day), default=None)) if x]
            raise NoData(f"{day} is not a report week held (EIA dates each week by its last day" + (f"; the nearest held are {' and '.join(near)})" if near else ")"))
        return day
    if re.search(rf"\b({mon})\b|\b(19|20)\d\d\b", q):
        raise NoData("the question names a month or a year, not a week; this answer reads one report week (\"the first week of November 2025\", or the week's date)")
    return None
TABLES = ["eia_gas_storage_weekly"]
ENTITY = "eia:NW2_EPG0_SWO_R48_BCF"
# chain 840 (BW35): the regions the table holds, longest name first so that "south central nonsalt" is not read as South Central
REGIONS = [("south central nonsalt", "eia:NW2_EPG0_SNO_R33_BCF", "South Central nonsalt"),
           ("south central non salt", "eia:NW2_EPG0_SNO_R33_BCF", "South Central nonsalt"),
           ("south central salt", "eia:NW2_EPG0_SSO_R33_BCF", "South Central salt"),
           ("south central", "eia:NW2_EPG0_SWO_R33_BCF", "South Central"), ("midwest", "eia:NW2_EPG0_SWO_R32_BCF", "Midwest"),
           ("mountain", "eia:NW2_EPG0_SWO_R34_BCF", "Mountain"), ("pacific", "eia:NW2_EPG0_SWO_R35_BCF", "Pacific"),
           ("east", "eia:NW2_EPG0_SWO_R31_BCF", "East")]
CHANGE = re.compile(r"\b(withdr[a-z]*|inject[a-z]*|net change|change[ds]?|added|drawn|draw|build|pulled|put into)\b")
# chain 910 (session 23105, the twelfth thirty's ne05, "How much did Lower 48 working gas in storage change over the last four weeks
# reported?", given the latest week alone): a change over the last N report weeks is the level of the week read less the level N weeks
# (N times 7 days) before it, both held
NUM = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}
SPAN = re.compile(r"\b(?:last|past|previous|latest|over|across)\s+(\d{1,2}|" + "|".join(NUM) + r")\s+(?:report\s+|reported\s+)?weeks\b")


def weeks_span(question):
    """The N of "the last N weeks", or None; one week is the week's own change."""
    m = SPAN.search((question or "").lower())
    if not m:
        return None
    k = int(m.group(1)) if m.group(1).isdigit() else NUM[m.group(1)]
    if k > 52:
        raise NoData("the question asks for a change over more than 52 report weeks; this answer reads a span of up to a year of weeks")
    return k if k > 1 else None


def region_of(question):
    q = " " + re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower()) + " "
    if re.search(r" non ?salt ", q):      # salt and nonsalt fields are South Central's alone, wherever the words stand
        return "eia:NW2_EPG0_SNO_R33_BCF", "South Central nonsalt"
    if " salt " in q:
        return "eia:NW2_EPG0_SSO_R33_BCF", "South Central salt"
    for words, ent, label in REGIONS:
        if f" {words} " in q:
            return ent, label
    return ENTITY, "Lower 48"
CSV_NAME = "erw_2026_research_gas_storage_week.csv"


def compute(in_dir=None, question=None):
    ent, region = region_of(question)
    d = read_table("eia_gas_storage_weekly", in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "working_gas"))
    if d.empty:
        raise NoData(f"no {region} working gas rows")
    d["day"] = d["ts_utc"].str[:10]
    by = {r["day"]: (float(r["value"]), r["retrieved_at"]) for _, r in d.iterrows()}
    asked = week_asked(question, set(by))
    last = asked or max(by)
    t = pd.Timestamp(last)
    rows = [{"role": "latest", "week": last, "years_before": 0, "working_gas_bcf": by[last][0], "table": TABLES[0], "read": by[last][1]}]
    prev = (t - pd.Timedelta(days=7)).strftime("%Y-%m-%d")
    if prev not in by:
        raise NoData(f"the report week before {last} ({prev}) is not held, so the week's change is not given")
    rows.append({"role": "week_before", "week": prev, "years_before": None, "working_gas_bcf": by[prev][0], "table": TABLES[0], "read": by[prev][1]})
    span = weeks_span(question)
    if span:
        first = (t - pd.Timedelta(days=7 * span)).strftime("%Y-%m-%d")
        if first not in by:
            raise NoData(f"the report week {span} weeks before {last} ({first}) is not held, so the change over {span} weeks is not given")
        rows.append({"role": "span_start", "week": first, "years_before": None, "working_gas_bcf": by[first][0], "table": TABLES[0], "read": by[first][1]})
    for k in range(1, 6):
        wk = (t - pd.Timedelta(days=364 * k)).strftime("%Y-%m-%d")
        v = by.get(wk)
        rows.append({"role": "same_week_before", "week": wk, "years_before": k, "working_gas_bcf": None if v is None else v[0],
                     "table": TABLES[0], "read": None if v is None else v[1]})
    for w in sorted(x for x in by if x > (t - pd.Timedelta(days=364 * 2)).strftime("%Y-%m-%d") and x < last):      # the chart's two years
        rows.append({"role": "chart", "week": w, "years_before": None, "working_gas_bcf": by[w][0], "table": TABLES[0], "read": by[w][1]})
    for r in rows:
        r["region"] = region
    change = bool(CHANGE.search((question or "").lower()))
    where = "Lower 48 storage" if region == "Lower 48" else f"storage in EIA's {region} region"
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "asked": asked, "region": region, "where": where, "change": change, "span": span,
                  "asks": (f"How much did working gas in {where} change over the {span} report weeks to {last}?" if span else
                           f"How much working gas was in {where} in the report week of {asked}, and how much did it change that week, against a year before and the five-year average?"
                           if asked else (ASKS if region == "Lower 48" and not change else
                                          f"How much working gas is in {where} in the latest week, and how much did it change that week, against a year before and the five-year average?"))}


def numbers(rows):
    latest = next(r for r in rows if r["role"] == "latest")
    before = sorted((r for r in rows if r["role"] == "same_week_before"), key=lambda r: r["years_before"])
    out = {"latest_week": latest["week"], "latest_bcf": latest["working_gas_bcf"], "year_before_week": before[0]["week"],
           "year_before_bcf": before[0]["working_gas_bcf"]}
    wb = next((r for r in rows if r["role"] == "week_before"), None)
    if wb is not None:
        out["week_before_bcf"] = wb["working_gas_bcf"]
        out["week_change_bcf"] = round(latest["working_gas_bcf"] - wb["working_gas_bcf"], 6)
    a = out["year_before_bcf"]
    out["vs_year_before_bcf"] = round(out["latest_bcf"] - a, 6) if a is not None else None
    out["vs_year_before_pct"] = round((out["latest_bcf"] - a) / a * 100, 6) if a else None
    vals = [r["working_gas_bcf"] for r in before]
    out["five_year_avg_bcf"] = round(sum(vals) / 5, 6) if all(v is not None for v in vals) else None
    f = out["five_year_avg_bcf"]
    out["vs_five_year_bcf"] = round(out["latest_bcf"] - f, 6) if f is not None else None
    out["vs_five_year_pct"] = round((out["latest_bcf"] - f) / f * 100, 6) if f else None
    ss = next((r for r in rows if r["role"] == "span_start"), None)
    if ss is not None:      # session 23105: the change over the last N report weeks
        out["span_start_week"] = ss["week"]
        out["span_start_bcf"] = ss["working_gas_bcf"]
        out["span_change_bcf"] = round(latest["working_gas_bcf"] - ss["working_gas_bcf"], 6)
    return out


def card(rows, meta, n):
    above = lambda x: "above" if x >= 0 else "below"      # noqa: E731
    where = meta.get("where", "Lower 48 storage")
    wc = n.get("week_change_bcf")
    moved = (f"a net withdrawal of {fmt(abs(wc), 0)} Bcf" if wc < 0 else f"a net injection of {fmt(wc, 0)} Bcf" if wc > 0 else "no net change") if wc is not None else None
    if meta.get("span"):      # session 23105: the change over the last N report weeks leads, the latest week's after it
        sc = n["span_change_bcf"]
        net = (f"a net withdrawal of {fmt(abs(sc), 0)} Bcf" if sc < 0 else f"a net injection of {fmt(sc, 0)} Bcf" if sc > 0 else "no net change")
        sub = (f"Over the {meta['span']} report weeks to {n['latest_week']}, working gas in {where} {'fell' if sc < 0 else 'rose' if sc > 0 else 'held'} "
               f"from {fmt(n['span_start_bcf'], 0)} billion cubic feet in the week of {n['span_start_week']} to {fmt(n['latest_bcf'], 0)}, {net}"
               + (f"; in the latest week alone, {moved}" if moved else ""))
    elif meta.get("change") and moved:
        sub = (f"In the week of {n['latest_week']}, working gas in {where} fell from {fmt(n['week_before_bcf'], 0)} to {fmt(n['latest_bcf'], 0)} billion cubic feet, "
               f"{moved}" if wc < 0 else
               f"In the week of {n['latest_week']}, working gas in {where} went from {fmt(n['week_before_bcf'], 0)} to {fmt(n['latest_bcf'], 0)} billion cubic feet, {moved}")
    else:
        sub = (f"Working gas in {where} was {fmt(n['latest_bcf'], 0)} billion cubic feet in the week of {n['latest_week']}, "
               f"{fmt(abs(pct_of(n['latest_bcf'], n['year_before_bcf'])), 1)}% {above(n['vs_year_before_pct'])} a year before and "
               f"{fmt(abs(pct_of(n['latest_bcf'], n['five_year_avg_bcf'])), 1)}% {above(n['vs_five_year_pct'])} the five-year average")
    why = (f"EIA's weekly storage report: {fmt(n['latest_bcf'], 0)} Bcf on {n['latest_week']}, {fmt(n['year_before_bcf'], 0)} Bcf on "
           f"{n['year_before_week']} ({fmt(n['vs_year_before_bcf'], 0)} Bcf), and a five-year average of {fmt(n['five_year_avg_bcf'], 0)} Bcf for "
           f"the same week of the five years before ({fmt(n['vs_five_year_bcf'], 0)} Bcf). The average is the plain mean of those five weeks "
           "as the table holds them; EIA computes its own, which can differ slightly."
           + (f" The week's change is the level less the report week before ({fmt(n['week_before_bcf'], 0)} Bcf): {moved}." if moved else "")
           + ("" if where == "Lower 48 storage" else f" The region is EIA's {meta['region']} region, one series of the same report."))
    ch = sorted([r for r in rows if r["role"] in ("chart", "latest")], key=lambda r: r["week"])
    ch = ch[::-1][::8][::-1]     # chain 840 (row BW1): every eighth week back from the latest, so the axis labels do not touch
    chart = {"kind": "bars_free", "x": [r["week"] for r in ch], "x_label": "Report week",
             "series": [{"name": f"Working gas in {where}, Bcf", "type": "line", "unit": "Bcf", "values": [r["working_gas_bcf"] for r in ch]}],
             "y_left_label": "billion cubic feet", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Working gas, the same week", n["year_before_week"], f"{fmt(n['year_before_bcf'], 0)} Bcf", n["latest_week"], f"{fmt(n['latest_bcf'], 0)} Bcf"),
                         callout("Against the five-year average", "five-year average", f"{fmt(n['five_year_avg_bcf'], 0)} Bcf", n["latest_week"],
                                 f"{fmt(n['vs_five_year_pct'], 1)}%")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, gas_storage_week). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
latest = d.loc[d["role"] == "latest", "working_gas_bcf"].iloc[0]
before = d[d["role"] == "same_week_before"].sort_values("years_before")
year = before["working_gas_bcf"].iloc[0]
avg = before["working_gas_bcf"].mean()
print("latest_bcf=%%.3f" %% latest)
print("year_before_bcf=%%.3f" %% year)
print("vs_year_before_pct=%%.6f" %% ((latest - year) / year * 100))
print("five_year_avg_bcf=%%.3f" %% avg)
print("vs_five_year_pct=%%.6f" %% ((latest - avg) / avg * 100))
wb = d.loc[d["role"] == "week_before", "working_gas_bcf"].iloc[0]
print("week_before_bcf=%%.3f" %% wb)
print("week_change_bcf=%%.3f" %% (latest - wb))
ss = d.loc[d["role"] == "span_start", "working_gas_bcf"]
if len(ss):      # the change over the last N report weeks, when asked
    print("span_start_bcf=%%.3f" %% ss.iloc[0])
    print("span_change_bcf=%%.3f" %% (latest - ss.iloc[0]))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, gas_storage_week: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring working_gas_bcf years_before, replace force",
        'summarize working_gas_bcf if role == "latest"',
        "scalar latest = r(mean)",
        'summarize working_gas_bcf if role == "same_week_before" & years_before == 1',
        "scalar year = r(mean)",
        'summarize working_gas_bcf if role == "same_week_before"',
        "scalar avg5 = r(mean)",
        'display "latest_bcf=" %12.3f latest',
        'display "vs_year_before_pct=" %9.6f (latest - year) / year * 100',
        'display "five_year_avg_bcf=" %12.3f avg5',
        'display "vs_five_year_pct=" %9.6f (latest - avg5) / avg5 * 100',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23167, the fifteenth thirty's qc03, a gas buyer's "How much working gas was in storage in the Lower 48 at the end of October
# 2025, against a year earlier?", refused as a month, not a week). The end (or close) of a month named with its year is read as the month's
# last report week (EIA dates each week by its last day), the start (or beginning) of one as its first; the end of a year alone as the last
# report week of its December. The card says which week was read. The year before and the five-year average are of that week, as before
_MON_167 = "|".join(MONTHS)
EDGE_167 = re.compile(rf"\b(?:the\s+)?(end|close|start|beginning|outset)\s+of\s+(?:(?:the\s+)?month\s+of\s+)?({_MON_167})[\s,]+((?:19|20)\d\d)\b"
                      rf"|\b(?:the\s+)?(end|close)\s+of\s+(?:the\s+year\s+)?((?:19|20)\d\d)\b", re.IGNORECASE)
_compute_167 = compute
_card_167 = card


def compute(in_dir=None, question=None):      # noqa: F811
    m = EDGE_167.search(question or "")
    if not m:
        return _compute_167(in_dir, question)
    if m.group(1):
        which = "last" if m.group(1).lower() in ("end", "close") else "first"
        month, year = m.group(2).lower(), m.group(3)
    else:
        which, month, year = "last", "december", m.group(5)
    said = m.group(0).strip()
    rows, meta = _compute_167(in_dir, question[:m.start()] + f" the {which} week of {month} {year} " + question[m.end():])
    meta["edge"] = (said, which, f"{month.title()} {year}")
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_167(rows, meta, n)
    if meta.get("edge"):
        said, which, month = meta["edge"]
        out["why"] += (f" \"{said[0].upper() + said[1:]}\" is read as the {which} report week dated in {month}, the week ending {n['latest_week']}; "
                       "EIA reports working gas by the week, not on a given day of the month.")
        if n.get("year_before_bcf") is not None and out["subtitle"].startswith("Working gas in"):
            out["subtitle"] = out["subtitle"].replace(" a year before and ", f" a year before ({fmt(n['year_before_bcf'], 0)} Bcf in the week of {n['year_before_week']}) and ", 1)
    return out


# chain 910 (session 23201, the seventeenth thirty's se04, a gas buyer's "By how many Bcf did working gas in Lower 48 storage change over
# October 2025?", refused as a month, not a week). A change over (during, in, across) a month named with its year is read as the change over
# the report weeks dated in that month: from the last report week dated before the month to the last dated in it, through session 23105's
# span of weeks. EIA dates each week by its last day, so the first week read can begin in the month before; the card says which weeks
MONTH_CHANGE_201 = re.compile(rf"\b(?:over|during|in|across|through|for)\s+(?:the\s+month\s+of\s+)?({_MON_167})[\s,]+((?:19|20)\d\d)\b", re.IGNORECASE)
_compute_201 = compute
_card_201 = card


def compute(in_dir=None, question=None):      # noqa: F811
    q = question or ""
    m = MONTH_CHANGE_201.search(q)
    if not m or not CHANGE.search(q.lower()) or EDGE_167.search(q) or re.search(r"\bweeks?\b", q, re.IGNORECASE):
        return _compute_201(in_dir, question)
    month, year = m.group(1).lower(), m.group(2)
    key = f"{year}-{MONTHS.index(month) + 1:02d}"
    ent, region = region_of(question)
    d = read_table("eia_gas_storage_weekly", in_dir, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "working_gas"))
    held = sorted(set(d["ts_utc"].str[:10]))
    weeks = [w for w in held if w[:7] == key]
    if not weeks:
        raise NoData(f"no report week dated in {month.title()} {year} is held")
    after = [w for w in held if w[:7] > key]
    if not after and (pd.Timestamp(weeks[-1]) + pd.Timedelta(days=7)).strftime("%Y-%m") == key:
        raise NoData(f"{month.title()} {year} is not over in the table: its last report week held is {weeks[-1]}, and another week dated in it is to come")
    before = [w for w in held if w < key]
    if not before or (pd.Timestamp(weeks[0]) - pd.Timedelta(days=7)).strftime("%Y-%m-%d") != before[-1]:
        raise NoData(f"the report week before {weeks[0]} is not held, so the change over {month.title()} {year} is not given")
    k = len(weeks)
    rows, meta = _compute_201(in_dir, q[:m.start()] + f" over {k} report weeks to the last week of {month} {year} " + q[m.end():])
    meta["month_change"] = (f"{month.title()} {year}", k, weeks[0], before[-1])
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_201(rows, meta, n)
    if not meta.get("month_change"):
        return out
    label, k, first, start = meta["month_change"]
    out["subtitle"] = out["subtitle"].replace(f"Over the {k} report weeks to {n['latest_week']}",
                                              f"Over {label} (the {k} report weeks dated in it, to {n['latest_week']})", 1).replace(
        "; in the latest week alone,", "; in its last week alone,", 1)
    out["why"] += (f" {label} is read as the {k} report weeks dated in it, the first ending {first} and the last {n['latest_week']}: the change is "
                   f"the level of the last less that of the week before the first ({start}). EIA dates each week by its last day, so the first "
                   "week read began in the days before it.")
    return out
