"""Research answer: in how many clock hours of a year CAISO was curtailing solar, wind or both, and how many MWh it curtailed in those hours.

Chain 910 (session 23012, the thirty's b06, which the yearly curtailment card had answered with the year's MWh alone).
CAISO's own curtailment record at the finest interval it publishes, as the warehouse holds it (caiso_curtailment_intervals,
docs/methods/caiso_curtailment_intervals.md): to 31 December 2025 every five-minute interval CAISO lists with a
curtailment, in MW (an interval's energy is MW x 5/60 MWh); from 1 January 2026 its Daily Renewable Report's hourly MWh by
fuel. The rows are summed into clock hours of Pacific standard time (UTC-8 all year, no daylight saving shift), and an
hour counts when its curtailed energy is above zero, or above a threshold the question names in MWh or MW (an hour's
MWh is its mean MW). CAISO lists only intervals with a curtailment, so an hour with no row had none. Every reason is
counted together (local congestion and system oversupply; economic dispatch, self-schedule cuts and operator
instructions). The period is a year, a month named with its year, or a year so far (January to its latest whole month),
and is answered only when the table's day rows hold every Pacific day the period touches; with no period named, the latest
whole year held. On the autumn day the clocks go back CAISO's workbook does not say which of the two 01:00 hours an
interval is in, and the table dates it the first. CAISO publishes one figure for its whole system: nothing says where on
the grid a curtailment was.
"""

import datetime as dt
import os
import re

import pandas as pd

from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, read_table, table_line

NAME = "caiso_curtailment_hours"
TITLE = "THE HOURS IN WHICH CAISO CURTAILED WIND OR SOLAR"
ASKS = ("In how many clock hours of a year (or a month, or a year so far) was CAISO curtailing solar, wind or both, how many MWh did it curtail in "
        "those hours, and what share of the period's hours were they (above a threshold in MWh or MW if named)?")
EXAMPLE = "In how many hours of 2025 was CAISO curtailing solar, and how many MWh did it curtail in those hours?"
MATCH = [("curtail",), ("caiso", "california", "spp", "southwest power pool"), ("hours",),      # SPP's hours are taken and refused by name
         ("how many hours", "how many clock hours", "how many of the hours", "in how many", "number of hours", "number of clock hours", "count of hours",
          "count the hours", "count of clock hours", "count the clock hours", "hours in which", "hours when", "hours with", "hours did", "hours was",
          "hours were", "hours had", "hours saw", "share of hours", "share of the hours", "percent of hours", "percent of the hours",
          "fraction of hours", "fraction of the hours", "hours of 20", "hours of the year", "hours of curtail")]
AVOID = ("forecast", "which hour", "what hour") + HOUR_OF_DAY      # an hour of the day is not this card's count
# what a question about the hours of curtailment may also ask and this card does not give: taken and refused by name (read_question),
# so that the yearly card, which holds the same words, does not answer it with the year's MWh
NOT_GIVEN = (((" local", "congestion", "system wide", "systemwide", "oversupply", "economic", "self schedule", "operator instruction", "by reason"),
              "the question names a reason for the curtailment; this answer counts every reason together (local and system; economic, self-schedule "
              "and operator instruction), and the reasons by month are on the ERW's curtailment page"),
             (("consecutive", "in a row", "longest", "streak", " per day", " a day ", " each day", "daily"),
              "the question asks for a run of hours or for hours a day; this answer counts the clock hours of a year, a month or a year so far"),
             ((" price", "batter", "charg", "worth", "value", "negative", "below zero", "of generation", "of output", "of production"),
              "the question asks for more than the count of hours (prices, batteries, what the energy was worth, or a share of output); this answer "
              "gives the clock hours with curtailment and the MWh curtailed in them"),
             # chain 910 (session 23044, the sixth thirty's hd02): "while its grid was dirtier than 200 kg of CO2 per MWh" was given every hour
             ((" co2 ", " carbon ", "emission", " dirtier ", " cleaner ", " dirtiest ", " cleanest ", " kg ", " kilograms ", " intensity "),
              "the question sets the hours of curtailment beside the grid's CO2 rate; this answer counts the clock hours with curtailment and reads "
              "no CO2 rate, and no answer counts the hours above or below a rate. Held: the grid's average CO2 rate in the hours CAISO curtailed "
              "against the other hours (\"In the hours CAISO curtailed solar or wind in 2025, what was the day-ahead price and the grid's CO2 "
              "rate, against the other hours?\")"),
             ((" spp ", " southwest power pool "),
              "the Southwest Power Pool's curtailment is held by day, not by hour, in the tables an answer may read (its hourly table is internal "
              "until it is matched against SPP's market monitor); this answer counts CAISO's hours"))
PLACES = {"caiso", "california", "spp", "southwest power pool"}      # SPP is named so that its question is refused here, by name
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
# a threshold the card applies (engine.CONDITION would otherwise refuse "greater than", "at least" and "MW or more")
CONDITIONS_READ = (r"(?:larger|bigger|greater) than [\d ]+(?:mwh|mw|megawatt|gwh|gw|gigawatt)", r"at least [\d ]+(?:mwh|mw|megawatt|gwh|gw|gigawatt)",
                   r"[\d ]+(?:mw|megawatts?) or (?:more|larger)")
TABLES = ["caiso_curtailment_intervals"]
ENTITY = "caiso:ISO"
COLS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "retrieved_at"]
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
UNIT = r"(mwh|mw|megawatt[ -]hours?|megawatts?|gwh|gw|gigawatt[ -]hours?|gigawatts?)"
NUM = r"(\d+(?:\.\d+)?)"
CSV_NAME = "erw_2026_research_caiso_curtailment_hours.csv"


def read_question(question):
    """(fuels, threshold or None, period): threshold {"mwh", "at_least", "words"}; period ("year", Y), ("month", "YYYY-MM"),
    ("ytd", Y or None) or ("latest", None)."""
    t = re.sub(r"(?<=\d),(?=\d)", "", (question or "").lower())
    if re.search(rf"\b(?:less than|below|under|smaller than|at most|no more than|fewer than)\s+{NUM}\s*{UNIT}\b", t):
        raise NoData("the question asks for the hours below a threshold; this answer counts the hours above zero, or above a threshold in MWh or MW")
    m = re.search(rf"\b(more than|above|over|greater than|larger than|bigger than|exceed(?:ed|ing|s)?|in excess of|at least|no less than)\s+{NUM}\s*{UNIT}\b", t)
    m2 = re.search(rf"\b{NUM}\s*{UNIT}\s+or (?:more|larger|greater|above)\b", t)
    thr = None
    if m or m2:
        value, unit = (m.group(2), m.group(3)) if m else (m2.group(1), m2.group(2))
        at_least = bool(m2) or m.group(1) in ("at least", "no less than")
        x = float(value) * (1000 if unit.startswith("g") else 1)
        power = not (unit.endswith("h") or "hour" in unit)
        shown = f"{x:,.0f}" if x == int(x) else f"{x:,}"
        thr = {"mwh": x, "at_least": int(at_least), "power": power, "words": f"{'at least' if at_least else 'more than'} {shown} MWh"}
        t = t.replace((m or m2).group(0), " ")      # the threshold's number is not a year
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", t)) + " "
    for keys, why in NOT_GIVEN:
        if any(k in q for k in keys):
            raise NoData(why)
    solar, wind = " solar " in q or "photovoltaic" in q, " wind " in q
    fuels = ["solar"] if solar and not wind else ["wind"] if wind and not solar else ["solar", "wind"]
    mon = "|".join(MONTHS)
    months = sorted({f"{y}-{MONTHS.index(mo) + 1:02d}" for mo, y in re.findall(rf"\b({mon}) ((?:19|20)\d\d)\b", q)})
    bare = [x for x in re.findall(rf"\b({mon})\b(?! (?:19|20)\d\d)", q) if x != "may"]
    years = sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", q)})
    if len(months) > 1 or (months and bare):
        raise NoData("the question names more than one month; this answer reads one month, one year or a year so far")
    if bare:
        raise NoData("the question names a month without its year; this answer reads a month it can date")
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one year, one month or a year so far")
    if months:
        return fuels, thr, ("month", months[0])
    if re.search(r"\b(?:so far|to date|year to date|ytd|this year)\b", q):
        return fuels, thr, ("ytd", years[0] if years else None)
    return fuels, thr, (("year", years[0]) if years else ("latest", None))


def pacific_days(start, end):
    """The Pacific days (the clock CAISO dates its days by) that a span of Pacific standard time touches, as YYYY-MM-DD."""
    a = (pd.Timestamp(start, tz="UTC") + pd.Timedelta(hours=8)).tz_convert("America/Los_Angeles").date()
    b = (pd.Timestamp(end, tz="UTC") + pd.Timedelta(hours=8) - pd.Timedelta(seconds=1)).tz_convert("America/Los_Angeles").date()
    return [x.strftime("%Y-%m-%d") for x in pd.date_range(a, b, freq="D")]


def month_span(y, m):
    return dt.datetime(y, m, 1), (dt.datetime(y + 1, 1, 1) if m == 12 else dt.datetime(y, m + 1, 1))


def utc(t):
    return (t + dt.timedelta(hours=8)).strftime("%Y-%m-%dT%H:%M:%SZ")


def compute(in_dir=None, question=None):
    fuels, thr, per = read_question(question)
    what = " and ".join(reversed(fuels)) if len(fuels) == 2 else fuels[0]      # "wind and solar"
    days = read_table(TABLES[0], in_dir, usecols=COLS, keep=lambda c: (c["entity"] == ENTITY) & (c["freq"] == "P1D"))
    held = None
    for f in fuels:
        got = set(days.loc[days["variable"] == f"curtailed_{f}_day_mwh", "ts_utc"].str[:10])
        held = got if held is None else held & got
    if not held:
        raise NoData(f"no day of CAISO's {what} curtailment is held")
    first, last = min(held), max(held)

    def lacking(span):
        return [x for x in pacific_days(*span) if x not in held]

    def name(y, m):
        return f"{MONTHS[m - 1].title()} {y}"
    y0, y1 = int(first[:4]), int(last[:4])
    whole = [y for y in range(y0, y1 + 1) if not lacking((dt.datetime(y, 1, 1), dt.datetime(y + 1, 1, 1)))]
    held_words = (f"the table holds {first} to {last}" + (f"; whole years held: {whole[0]} to {whole[-1]}" if whole and whole == list(range(whole[0], whole[-1] + 1))
                                                         else f"; whole years held: {', '.join(map(str, whole))}" if whole else ""))

    def so_far(y):      # January to the latest whole month of a year in progress
        k = 0
        while k < 12 and not lacking(month_span(y, k + 1)):
            k += 1
        return k
    kind = per[0]
    if kind == "latest":
        if not whole:
            raise NoData(f"no whole year of CAISO's {what} curtailment is held ({held_words})")
        kind, per = "year", ("year", whole[-1])
        said = "no period was named: the latest whole year held"
    elif kind == "ytd":
        y = per[1] if per[1] is not None else y1
        if y in whole:
            kind, per, said = "year", ("year", y), "the year named, held whole"
        else:
            k = so_far(y) if y0 <= y <= y1 else 0
            if not k:
                raise NoData(f"no whole month of {y} is held for CAISO's {what} curtailment ({held_words})")
            span, label = (dt.datetime(y, 1, 1), month_span(y, k)[1]), (f"January to {name(y, k)}" if k > 1 else name(y, 1))
            said = f"{y} so far: January to its latest whole month held, {name(y, k)}" if k > 1 else f"{y} so far: its one whole month held"
    else:
        said = "the year named" if kind == "year" else "the month named"
    if kind == "year":
        y = per[1]
        span, label = (dt.datetime(y, 1, 1), dt.datetime(y + 1, 1, 1)), str(y)
        miss = lacking(span)
        if miss:
            k = so_far(y) if y0 <= y <= y1 else 0
            raise NoData(f"CAISO's {what} curtailment is not held for every day of {y}: {len(miss)} of its days are not in the table ({held_words})"
                         + (f"; of {y}, January to {name(y, k)} is whole, and \"{y} so far\" is answered" if k else ""))
    elif kind == "month":
        y, mo = int(per[1][:4]), int(per[1][5:])
        span, label = month_span(y, mo), name(y, mo)
        miss = lacking(span)
        if miss:
            raise NoData(f"CAISO's {what} curtailment is not held for every day of {label}: {len(miss)} of the days it touches are not in the table ({held_words})")
    lo, hi = utc(span[0]), utc(span[1])
    starts = tuple(f"curtailed_{f}_" for f in fuels)
    iv = read_table(TABLES[0], in_dir, usecols=COLS, keep=lambda c: (c["entity"] == ENTITY) & c["freq"].isin(["PT5M", "PT1H"]) & (c["ts_utc"] >= lo)
                    & (c["ts_utc"] < hi) & c["variable"].str.startswith(starts))
    hours_in = int((span[1] - span[0]).total_seconds() // 3600)
    acc = {}
    for r in iv.itertuples(index=False):
        if (r.freq, r.unit) not in (("PT5M", "MW"), ("PT1H", "MWh")):
            raise NoData(f"the table carries a row this answer does not know ({r.variable}, {r.freq}, {r.unit})")
        v = float(r.value) * (5 / 60 if r.freq == "PT5M" else 1)      # a five-minute MW is MW x 5/60 MWh
        if v <= 0:
            continue
        fuel = r.variable.split("_")[1]
        a = acc.setdefault(r.ts_utc[:13], {"mwh": 0.0, "solar": 0.0, "wind": 0.0, "local": 0.0, "system": 0.0, "unspecified": 0.0, "n": 0, "freq": {},
                                           "read": ""})
        if a["freq"].setdefault(fuel, r.freq) != r.freq:
            raise NoData(f"the table holds the hour {r.ts_utc[:13]} both as five-minute and as hourly rows; it is not counted twice, and not answered")
        a["mwh"] += v
        a[fuel] += v
        a["local" if "_local_" in r.variable else "system" if "_system_" in r.variable else "unspecified"] += v
        a["n"] += 1
        a["read"] = max(a["read"], r.retrieved_at)
    if not acc:
        raise NoData(f"CAISO lists no interval with {what} curtailment in {label} (every day of it is held): zero hours, and no rows to show")
    t_mwh, at_least = (thr["mwh"], thr["at_least"]) if thr else (0.0, 0)
    rows = []
    for h in sorted(acc):
        a = acc[h]
        pst = dt.datetime.strptime(h, "%Y-%m-%dT%H") - dt.timedelta(hours=8)
        mwh = round(a["mwh"], 6)
        row = {"hour_pst": pst.strftime("%Y-%m-%d %H:00"), "hour_utc": h + ":00:00Z", "fuel": what, "mwh": mwh}
        if len(fuels) == 2:
            row.update({"solar_mwh": round(a["solar"], 6), "wind_mwh": round(a["wind"], 6)})
        row.update({"local_mwh": round(a["local"], 6), "system_mwh": round(a["system"], 6), "unspecified_mwh": round(a["unspecified"], 6),
                    "rows_behind": a["n"], "basis": "+".join(sorted(set(a["freq"].values()))), "threshold_mwh": t_mwh, "at_least": at_least,
                    "counted": int(mwh >= t_mwh if at_least else mwh > t_mwh), "hours_in_period": hours_in, "table": TABLES[0], "read": a["read"]})
        rows.append(row)
    asked = f"{thr['words']} of {what}" if thr else what
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "what": what, "label": label, "said": said, "thr": thr,
                  "by_day": kind == "month", "start": span[0].strftime("%Y-%m-%d"), "end": span[1].strftime("%Y-%m-%d"),
                  "asks": (f"In how many clock hours of {label} (Pacific standard time) was CAISO curtailing {asked}, how many MWh did it curtail in those "
                           f"hours, and what share of the period's hours were they? ({said})")}


def numbers(rows):
    c = [r for r in rows if int(r["counted"])]
    hours_in = int(rows[0]["hours_in_period"])
    all_mwh = sum(float(r["mwh"]) for r in rows)
    top = max(rows, key=lambda r: float(r["mwh"]))
    out = {"hours": len(c), "mwh": round(sum(float(r["mwh"]) for r in c), 6), "share_hours_pct": round(len(c) / hours_in * 100, 6),
           "hours_in_period": hours_in, "threshold_mwh": float(rows[0]["threshold_mwh"]), "hours_any": len(rows), "mwh_all": round(all_mwh, 6),
           "share_mwh_pct": round(sum(float(r["mwh"]) for r in c) / all_mwh * 100, 6), "hours_over_1_mwh": sum(float(r["mwh"]) > 1 for r in rows),
           "hours_at_most_001_mwh": sum(float(r["mwh"]) <= 0.01 for r in rows),
           "local_mwh": round(sum(float(r["local_mwh"]) for r in c), 6), "system_mwh": round(sum(float(r["system_mwh"]) for r in c), 6),
           "unspecified_mwh": round(sum(float(r["unspecified_mwh"]) for r in c), 6),
           "top_hour_mwh": float(top["mwh"]), "top_hour_pst": top["hour_pst"]}
    if "solar_mwh" in rows[0] and "wind_mwh" in rows[0]:
        out.update({"solar_mwh": round(sum(float(r["solar_mwh"]) for r in c), 6), "wind_mwh": round(sum(float(r["wind_mwh"]) for r in c), 6)})
    return out


def card(rows, meta, n):
    what, label, thr = meta["what"], meta["label"], meta.get("thr")
    if thr:
        sub = (f"CAISO curtailed {thr['words']} of {what} in {fmt(n['hours'], 0)} clock hours of {label} (Pacific standard time), and "
               f"{fmt(n['mwh'], 0)} MWh in those hours")
    else:
        sub = (f"CAISO curtailed {what} in {fmt(n['hours'], 0)} clock hours of {label} (Pacific standard time), {fmt(n['share_hours_pct'], 1)}% of its "
               f"hours, and {fmt(n['mwh'], 0)} MWh in those hours")
    basis = {b for r in rows for b in str(r["basis"]).split("+")}
    src = " and ".join(x for b, x in (("PT5M", "every five-minute interval CAISO's Production and curtailments workbook lists with a curtailment, in MW, "
                                               "each counted as MW x 5/60 MWh"),
                                      ("PT1H", "the hourly MWh by fuel of CAISO's Daily Renewable Report")) if b in basis)
    rule = (f"its {what} curtailment is {thr['words']}" + (" (the question's MW is read as the hour's average, the same number of MWh in the hour)"
                                                             if thr.get("power") else "") if thr else f"its {what} curtailment is above zero")
    split = f" (solar {fmt(n['solar_mwh'], 0)} MWh, wind {fmt(n['wind_mwh'], 0)} MWh)" if "solar_mwh" in n else ""
    over = (f" With the threshold, {fmt(n['hours'], 0)} hours count, {fmt(n['share_hours_pct'], 1)}% of the period's hours, and hold "
            f"{fmt(n['share_mwh_pct'], 1)}% of the {fmt(n['mwh_all'], 0)} MWh curtailed in the period; {fmt(n['hours_any'], 0)} hours had any curtailment."
            if thr else
            f" An hour counts however little was curtailed in it: {fmt(n['hours_over_1_mwh'], 0)} of the {fmt(n['hours_any'], 0)} hours held more than 1 MWh "
            f"and {fmt(n['hours_at_most_001_mwh'], 0)} held 0.01 MWh or less. The count above zero depends on how small an amount the source lists, and "
            "CAISO's source changed on 1 January 2026 (its five-minute workbooks before, its daily report's hourly figures after).")
    why = (f"CAISO's own curtailment record as the warehouse holds it (caiso_curtailment_intervals), {label} ({meta['said']}): {src}, summed into clock "
           f"hours of Pacific standard time (UTC-8 all year, no daylight saving shift, so the period has {fmt(n['hours_in_period'], 0)} hours). An hour counts "
           f"when {rule}; CAISO lists only intervals with a curtailment, so an hour with no row had none.{over} The MWh in the hours counted{split}: every "
           f"reason is counted together, local congestion {fmt(n['local_mwh'], 0)} MWh and system oversupply {fmt(n['system_mwh'], 0)} MWh"
           + (f", with {fmt(n['unspecified_mwh'], 0)} MWh for which CAISO published no reason" if n["unspecified_mwh"] else "")
           + "; economic dispatch, self-schedule cuts and operator instructions are not told apart. Every Pacific day the period touches is held (the "
           f"table's day rows). The largest hour was {fmt(n['top_hour_mwh'], 0)} MWh, the hour from {n['top_hour_pst']}. Left out: where on the grid a "
           "curtailment was (CAISO publishes one figure for its whole system), what the energy was worth, and output that was never built or bid.")
    by = {}
    for r in rows:
        if int(r["counted"]):
            k = r["hour_pst"][:10] if meta.get("by_day") else r["hour_pst"][:7]
            by[k] = by.get(k, 0) + 1
    a, b = dt.datetime.strptime(meta["start"], "%Y-%m-%d"), dt.datetime.strptime(meta["end"], "%Y-%m-%d")
    xs = ([x.strftime("%Y-%m-%d") for x in pd.date_range(a, b - dt.timedelta(days=1), freq="D")] if meta.get("by_day")
          else [x.strftime("%Y-%m") for x in pd.period_range(a, b - dt.timedelta(days=1), freq="M")])
    chart = {"kind": "bars_free", "x": xs, "x_label": f"{'Day' if meta.get('by_day') else 'Month'} of {label}, Pacific standard time",
             "series": [{"name": f"Clock hours with {what} curtailment" + (f" of {thr['words']}" if thr else ""), "type": "bar", "unit": "hours",
                         "values": [by.get(x, 0) for x in xs]}],
             "y_left_label": "hours", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"CAISO, {what} curtailed, {label}", "clock hours", fmt(n["hours"], 0), "in those hours", f"{fmt(n['mwh'], 0)} MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, caiso_curtailment_hours). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)      # one row for each clock hour (Pacific standard time) with a curtailment above zero
thr = float(d["threshold_mwh"].iloc[0])
c = d[d["mwh"] >= thr] if int(d["at_least"].iloc[0]) else d[d["mwh"] > thr]      # the hours counted
hours_in = int(d["hours_in_period"].iloc[0])
print("hours=%%d" %% len(c))
print("mwh=%%.3f" %% c["mwh"].sum())
print("share_hours_pct=%%.6f" %% (len(c) / hours_in * 100))
print("hours_in_period=%%d" %% hours_in)
print("threshold_mwh=%%.6f" %% thr)
print("hours_any=%%d" %% len(d))
print("mwh_all=%%.3f" %% d["mwh"].sum())
print("share_mwh_pct=%%.6f" %% (c["mwh"].sum() / d["mwh"].sum() * 100))
print("hours_over_1_mwh=%%d" %% (d["mwh"] > 1).sum())
print("hours_at_most_001_mwh=%%d" %% (d["mwh"] <= 0.01).sum())
print("local_mwh=%%.3f" %% c["local_mwh"].sum())
print("system_mwh=%%.3f" %% c["system_mwh"].sum())
print("unspecified_mwh=%%.3f" %% c["unspecified_mwh"].sum())
print("top_hour_mwh=%%.6f" %% d["mwh"].max())
if "solar_mwh" in d.columns and "wind_mwh" in d.columns:
    print("solar_mwh=%%.3f" %% c["solar_mwh"].sum())
    print("wind_mwh=%%.3f" %% c["wind_mwh"].sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, caiso_curtailment_hours: reproduces the card's numbers from its CSV",
        "* one row for each clock hour (Pacific standard time) with a curtailment above zero",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mwh local_mwh system_mwh unspecified_mwh threshold_mwh at_least counted hours_in_period rows_behind, replace force",
        "* the hours counted: above the threshold, or at or above it when the question said at least",
        "generate byte c = cond(at_least == 1, mwh >= threshold_mwh, mwh > threshold_mwh)",
        "count if c == 1",
        "scalar n_hours = r(N)",
        'display "hours=" n_hours',
        'display "share_hours_pct=" %12.6f n_hours / hours_in_period[1] * 100',
        "summarize mwh if c == 1",
        'display "mwh=" %16.3f r(sum)',
        'display "hours_any=" _N',
        "summarize mwh",
        'display "mwh_all=" %16.3f r(sum)',
        'display "top_hour_mwh=" %16.6f r(max)',
        "count if mwh > 1",
        'display "hours_over_1_mwh=" r(N)',
        "summarize local_mwh if c == 1",
        'display "local_mwh=" %16.3f r(sum)',
        "summarize system_mwh if c == 1",
        'display "system_mwh=" %16.3f r(sum)',
        "summarize unspecified_mwh if c == 1",
        'display "unspecified_mwh=" %16.3f r(sum)',
    ])


SOURCE_PATH = os.path.abspath(__file__)
