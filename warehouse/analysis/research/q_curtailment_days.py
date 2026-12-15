"""Research answer: on how many days of a year (or a month, or a year so far) a grid curtailed wind or solar, above an amount if named.

Chain 910 (session 23055, 15 December 2026, the seventh thirty's ia03, a developer's question). "On how many days of 2025 did CAISO
curtail more than 10,000 MWh of wind and solar?" was given the year's total MWh by the yearly answer on the landing branch, and refused
as a condition not applied on the working branch. The days are held: the operators' own daily figures, CAISO's
(caiso_curtailment_daily: curtailed_solar_mwh and curtailed_wind_mwh, each CAISO operating day, Pacific, stamped at 00:00Z) and the
Southwest Power Pool's (spp_curtailment_daily: the same two variables for the whole of SPP, entity spp:SPP, each Central day).

A day is counted when the MWh curtailed on it, of the fuels read (solar, wind, or both summed), is above zero, or above the amount
named ("more than 10,000 MWh"; "at least" counts a day equal to it). A period is read only when every one of its days holds every fuel
read; no day is filled. A threshold in MW is refused by name: a day's curtailment is held in MWh, and an hour's MW is the hours
answer's (q_caiso_curtailment_hours). A threshold below an amount is refused by name. ERCOT's curtailment is not in these tables.
"""

import datetime as dt
import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, refuse_part_of_year, table_line

NAME = "curtailment_days"
TITLE = "THE DAYS A GRID CURTAILED WIND OR SOLAR"
ASKS = ("On how many days of a year (or of a month, or of a year so far) did CAISO or the Southwest Power Pool curtail wind, solar or both, "
        "at all or above an amount in MWh named, how many MWh on those days, and which day the most?")
EXAMPLE = "On how many days of 2025 did CAISO curtail more than 10,000 MWh of wind and solar?"
DAY_WORDS = ("how many days", "number of days", "count of days", "which day", "what day", "how many of the days", "share of days",
             "share of the days", "percent of days", "percent of the days", "days of 20", "days in 20", "days did", "days was", "days were",
             "days saw", "days had", "days with", "days when", "days on which", "on how many")
# chain 910 (session 23075, the ninth thirty's ka07): "What was CAISO's largest single day of wind curtailment in 2024?" was given the
# year and its largest month by the yearly answer; the day is this answer's, and the card leads with it as for "which day"
TOP_DAY_WORDS = ("single day", "largest day", "biggest day", "worst day", "record day", "highest day", "heaviest day", "peak day",
                 "most in a day", "most in one day", "day with the most", "day of the most")
DAY_WORDS = DAY_WORDS + TOP_DAY_WORDS
MATCH = [("curtail",), ("caiso", "california", "spp", "southwest power pool"), DAY_WORDS]
# an hour is the hours answer's; a price, a battery or a CO2 rate is another answer's; a forecast is refused by the engine
AVOID = ("hours", " hour ", "price", "batter", " paid", " pay ", " cost", "dollar", "co2", "carbon", "emission", "forecast", "rise fastest")
PLACES = {"caiso", "california", "spp", "southwest power pool"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
# the count of days and the threshold are this card's own (engine.CONDITION would otherwise refuse "how many days", "greater than" and
# "at least"), matched on the question as engine.words pads it ("10,000" is "10 000" there)
CONDITIONS_READ = (r" how many days ", r" (?:larger|bigger|greater) than [\d ]+(?:mwh|gwh|megawatt hours?|gigawatt hours?) ",
                   r" at least [\d ]+(?:mwh|gwh|megawatt hours?|gigawatt hours?) ")
GRIDS = {"caiso:ISO": ("CAISO", (" caiso ", " california "), "caiso_curtailment_daily", "CAISO's operating day (Pacific)"),
         "spp:SPP": ("the Southwest Power Pool", (" spp ", " southwest power pool "), "spp_curtailment_daily", "the Central day")}
TABLES = ["caiso_curtailment_daily", "spp_curtailment_daily"]
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
UNIT = r"(mwh|megawatt[ -]hours?|gwh|gigawatt[ -]hours?|mw|megawatts?|gw|gigawatts?)"
NUM = r"(\d+(?:\.\d+)?)"
CSV_NAME = "erw_2026_research_curtailment_days.csv"


def read_question(question):
    """(entity, fuels, threshold or None, period): threshold {"mwh", "at_least", "words"}; period ("year", Y), ("month", "YYYY-MM"),
    ("ytd", Y or None) or ("latest", None)."""
    t = re.sub(r"(?<=\d),(?=\d)", "", (question or "").lower())
    # chain 910 (session 23068): a quarter, a half or a season is refused by name; the year to date is read (below)
    refuse_part_of_year(re.sub(r"year[- ]to[- ]date|so far", " ", t), "a whole calendar year, one month named, or the year to date")
    if re.search(rf"\b(?:less than|below|under|smaller than|at most|no more than|fewer than)\s+{NUM}\s*{UNIT}\b", t):
        raise NoData("the question asks for the days below an amount; this answer counts the days above zero, or above an amount in MWh")
    m = re.search(rf"\b(more than|above|over|greater than|larger than|bigger than|exceed(?:ed|ing|s)?|in excess of|at least|no less than)\s+{NUM}\s*{UNIT}", t)
    m2 = re.search(rf"\b{NUM}\s*{UNIT}\s+or (?:more|larger|greater|above)\b", t)
    thr = None
    if m or m2:
        value, unit = (m.group(2), m.group(3)) if m else (m2.group(1), m2.group(2))
        if not (unit.endswith("h") or "hour" in unit):
            raise NoData("the question names an amount in MW; a day's curtailment is held in MWh, and the MW of an hour are the hours answer's "
                         "(\"In how many hours of 2025 did CAISO curtail more than 1,000 MWh of solar?\")")
        at_least = bool(m2) or m.group(1) in ("at least", "no less than")
        x = float(value) * (1000 if unit.startswith("g") else 1)
        shown = f"{x:,.0f}" if x == int(x) else f"{x:,}"
        thr = {"mwh": x, "at_least": int(at_least), "words": f"{'at least' if at_least else 'more than'} {shown} MWh"}
        t = t.replace((m or m2).group(0), " ")      # the amount's number is not a year
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", t)) + " "
    grids = [e for e, g in GRIDS.items() if any(w in q for w in g[1])]
    if len(grids) != 1:
        raise NoData("the question names no grid this answer reads (CAISO or the Southwest Power Pool), or more than one")
    if any(k in q for k in (" consecutive ", " in a row ", " streak ", " longest run ")):
        raise NoData("the question asks for a run of days in a row; this answer counts the days of a period, not runs of them")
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
        return grids[0], fuels, thr, ("month", months[0])
    if re.search(r"\b(?:so far|to date|year to date|ytd|this year)\b", q):
        return grids[0], fuels, thr, ("ytd", years[0] if years else None)
    return grids[0], fuels, thr, (("year", years[0]) if years else ("latest", None))


def _days(a, b):
    """The days from a to b, both included, as YYYY-MM-DD."""
    return [x.strftime("%Y-%m-%d") for x in pd.date_range(a, b, freq="D")]


def compute(in_dir=None, question=None):
    ent, fuels, thr, per = read_question(question)
    name, _, table, clock = GRIDS[ent]
    what = " and ".join(reversed(fuels)) if len(fuels) == 2 else fuels[0]      # "wind and solar"
    vars_ = [f"curtailed_{f}_mwh" for f in fuels]
    d = read_table(table, in_dir, keep=lambda c: (c["entity"] == ent) & c["variable"].isin(vars_))
    if d.empty:
        raise NoData(f"no day of {name}'s {what} curtailment is held")
    d = d[d["value"].astype(str).str.strip() != ""].copy()
    d["day"] = d["ts_utc"].str[:10]
    d["v"] = pd.to_numeric(d["value"], errors="coerce")
    d = d[d["v"].notna()]
    by = {}
    for _, r in d.iterrows():
        by.setdefault(r["day"], {})[r["variable"]] = (float(r["v"]), r["retrieved_at"])
    held = {k for k, v in by.items() if all(x in v for x in vars_)}
    if not held:
        raise NoData(f"no day of {name}'s {what} curtailment is held")
    first, last = min(held), max(held)
    y0, y1 = int(first[:4]), int(last[:4])

    def lacking(a, b):
        return [x for x in _days(a, b) if x not in held]
    whole = [y for y in range(y0, y1 + 1) if not lacking(f"{y}-01-01", f"{y}-12-31")]
    held_words = f"the table holds {first} to {last}" + (f"; whole years held: {whole[0]} to {whole[-1]}" if whole else "")
    kind, val = per
    if kind == "latest":
        if not whole:
            raise NoData(f"no whole year of {name}'s {what} curtailment is held ({held_words})")
        a, b, label, said = f"{whole[-1]}-01-01", f"{whole[-1]}-12-31", str(whole[-1]), "no period was named: the latest whole year held"
    elif kind == "year":
        a, b, label, said = f"{val}-01-01", f"{val}-12-31", str(val), "the year named"
    elif kind == "month":
        y, mo = int(val[:4]), int(val[5:])
        end = (dt.date(y + 1, 1, 1) if mo == 12 else dt.date(y, mo + 1, 1)) - dt.timedelta(days=1)
        a, b, label, said = f"{val}-01", end.strftime("%Y-%m-%d"), f"{MONTHS[mo - 1].title()} {y}", "the month named"
    else:
        y = val if val is not None else y1
        if y in whole:
            a, b, label, said = f"{y}-01-01", f"{y}-12-31", str(y), "the year named, held whole"
        else:
            in_y = sorted(x for x in held if x[:4] == str(y))
            if not in_y:
                raise NoData(f"no day of {y} is held for {name}'s {what} curtailment ({held_words})")
            a, b = f"{y}-01-01", in_y[-1]
            label, said = f"1 January to {dt.date.fromisoformat(b).day} {MONTHS[int(b[5:7]) - 1].title()} {y}", "the year so far, to the latest day held"
    miss = lacking(a, b)
    if miss:
        raise NoData(f"{name}'s {what} curtailment is not held for every day of {label}: {len(miss)} of its days are not held (the first "
                     f"{miss[0]}); {held_words}")
    rows = []
    for k in _days(a, b):
        v = by[k]
        total = sum(v[x][0] for x in vars_)
        on = (total >= thr["mwh"] if thr["at_least"] else total > thr["mwh"]) if thr else total > 0
        row = {"grid": name, "day": k}
        for f, x in zip(fuels, vars_):
            row[f"{f}_mwh"] = v[x][0]
        row.update({"mwh": total, "counted": int(on), "table": table, "read": max(v[x][1] for x in vars_)})
        rows.append(row)
    # any curtailment of two fuels is curtailment of either; an amount is of their sum
    either = " or ".join(reversed(fuels)) if len(fuels) == 2 else fuels[0]
    cond = f"{thr['words']} of {what}" if thr else f"any {either}"
    low = (question or "").lower()
    which = bool(re.search(r"\b(?:which|what) day\b", low)) and not re.search(r"\bhow many\b|\bnumber of\b", low)
    # session 23075: the largest day named leads too, and "how many MWh" asks the day's amount, not a count of days
    if any(w in " ".join(re.sub(r"[^a-z0-9 ]+", " ", low).split()) for w in TOP_DAY_WORDS):
        which = not re.search(r"\b(?:how many|number of|count of|share of|percent of)(?: the)? days\b|\bon how many\b", low)
    return rows, {"tables": [table_line(table, in_dir)], "name": name, "label": label, "said": said, "what": what, "either": either, "clock": clock,
                  "thr": thr, "first": a, "last": b, "year": label, "which": which,
                  "asks": (f"On which day of {label} did {name} curtail the most {what}, and on how many days did it curtail {cond}? ({said})" if which
                           else f"On how many days of {label} did {name} curtail {cond}? ({said})")}


def numbers(rows):
    on = [r for r in rows if r["counted"] == 1]
    top = max(rows, key=lambda r: r["mwh"])
    return {"days": len(on), "days_period": len(rows), "mwh_on_days": round(sum(r["mwh"] for r in on), 6),
            "mwh_period": round(sum(r["mwh"] for r in rows), 6), "top_day": top["day"], "top_day_mwh": round(top["mwh"], 6),
            "days_share_pct": round(len(on) / len(rows) * 100, 6)}


def _date(day):
    y, mo, d_ = int(day[:4]), int(day[5:7]), int(day[8:10])
    return f"{d_} {MONTHS[mo - 1].title()} {y}"


def card(rows, meta, n):
    cond = f"curtailed {meta['thr']['words']} of {meta['what']}" if meta["thr"] else f"curtailed some {meta['either']}"
    share = n["mwh_on_days"] / n["mwh_period"] * 100 if n["mwh_period"] else None
    sub = (f"On {fmt(n['days'], 0)} of the {fmt(n['days_period'], 0)} days of {meta['label']}, {meta['name']} {cond}"
           + (f"; on those days it curtailed {fmt(n['mwh_on_days'], 0)} MWh" + (f", {fmt(share, 1)}% of the {fmt(n['mwh_period'], 0)} MWh of the period"
                                                                              if share is not None and meta["thr"] else "")
              if n["days"] else "")
           + (f". The most in a day was {fmt(n['top_day_mwh'], 0)} MWh, on {_date(n['top_day'])}" if n["top_day_mwh"] > 0 else ""))
    if meta.get("which"):      # "on which day": the day first, then the count
        sub = (f"{meta['name'][0].upper() + meta['name'][1:]} curtailed the most {meta['what']} in a day of {meta['label']} on {_date(n['top_day'])}: "
               f"{fmt(n['top_day_mwh'], 0)} MWh. It {cond} on {fmt(n['days'], 0)} of the {fmt(n['days_period'], 0)} days"
               if n["top_day_mwh"] > 0 else f"{meta['name'][0].upper() + meta['name'][1:]} curtailed no {meta['what']} on any day of {meta['label']}")
    why = (f"{meta['name'][0].upper() + meta['name'][1:]}'s own daily curtailment figures, as the ERW holds them ({meta['tables'][0]['table']}): each day is {meta['clock']}, and "
           f"its {meta['what']} curtailed is the sum of the day's figures for {('each fuel' if ' and ' in meta['what'] else 'that fuel')}. A day is counted when "
           + (f"that sum is {meta['thr']['words']}" + (" (a day equal to it counts)" if meta["thr"]["at_least"] else " (a day equal to it does not count)")
              if meta["thr"] else "it is above zero")
           + f". The period is {meta['label']} ({meta['said']}), and every one of its days is held: no day is filled or scaled. "
           "Curtailment here is every reason together (local and system); ERCOT's is not in these tables.")
    by = {}
    for r in rows:
        k = r["day"][:7]
        by[k] = by.get(k, 0) + r["counted"]
    ms = sorted(by)
    chart = {"kind": "bars_free", "x": ms, "x_label": f"Month, {meta['name']}",
             "series": [{"name": f"Days counted ({'curtailed ' + meta['thr']['words'] if meta['thr'] else 'any curtailment'})", "type": "bar",
                         "unit": "days", "values": [by[m] for m in ms]}],
             "y_left_label": "days", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{meta['name']}, days counted", "days in the period", fmt(n["days_period"], 0), "days counted", fmt(n["days"], 0))]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, curtailment_days). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
on = d[d["counted"] == 1]
print("days=%%d" %% len(on))
print("days_period=%%d" %% len(d))
print("mwh_on_days=%%.3f" %% on["mwh"].sum())
print("mwh_period=%%.3f" %% d["mwh"].sum())
print("top_day_mwh=%%.3f" %% d["mwh"].max())
print("days_share_pct=%%.6f" %% (len(on) / len(d) * 100))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, curtailment_days: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring mwh counted, replace force",
        "count if counted == 1",
        'display "days=" r(N)',
        "count",
        'display "days_period=" r(N)',
        "summarize mwh if counted == 1",
        'display "mwh_on_days=" %16.3f r(sum)',
        "summarize mwh",
        'display "mwh_period=" %16.3f r(sum)',
        'display "top_day_mwh=" %16.3f r(max)',
    ])


SOURCE_PATH = os.path.abspath(__file__)

# side by side (engine.side_by_side): the two grids, each by either of its names; the one number compared is the days counted
SIDES = (("spp", "southwest power pool"), ("caiso", "california"))
YEAR_SIDES = True      # session 23059: one year against another, asked once a year (engine.sides_named)


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    cond = f" {meta['thr']['words']} of" if meta["thr"] else ""
    return ("days", f"Days of {meta['label']} with{cond} {meta['what']} curtailed", "days", 0)


# chain 910 (session 23163, the fifteenth thirty's qd02, an early-stage investor's "Which day of 2025 saw CAISO's largest curtailment of
# renewables, and how did it compare with that month's daily average?", given the day without the comparison). When the question sets the
# day against its month's (or the period's) daily average, the mean MWh a day of the top day's month is given (that month's days in the
# period, each held), and how many times it the top day was; the period's own daily mean beside it
VS_MONTH_163 = re.compile(r"\b(?:that|its|the) month'?s?\b[a-z ,'-]{0,30}\b(?:average|mean|typical)\b|\b(?:average|mean|typical) day of (?:that|its|the) "
                          r"month\b|\bmonthly (?:daily )?(?:average|mean)\b|\bdaily (?:average|mean)\b", re.IGNORECASE)
_compute_163 = compute
_numbers_163 = numbers
_card_163 = card


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_163(in_dir, question)
    if VS_MONTH_163.search(question or ""):
        rows = [dict(r, vs_month=1) for r in rows]
        meta["vs_month"] = True
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_163(rows)
    if rows and rows[0].get("vs_month"):
        m = out["top_day"][:7]
        md = [r["mwh"] for r in rows if r["day"][:7] == m]
        out.update({"top_month": m, "top_month_days": len(md), "top_month_mwh": round(sum(md), 6),
                    "top_month_daily_mean_mwh": round(sum(md) / len(md), 6), "period_daily_mean_mwh": round(out["mwh_period"] / len(rows), 6)})
        out["top_day_vs_month_mean"] = round(out["top_day_mwh"] / out["top_month_daily_mean_mwh"], 6) if out["top_month_daily_mean_mwh"] else None
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_163(rows, meta, n)
    if not meta.get("vs_month") or n["top_day_mwh"] <= 0:
        return out
    month = f"{MONTHS[int(n['top_month'][5:7]) - 1].title()} {n['top_month'][:4]}"
    some = f" (the {fmt(n['top_month_days'], 0)} of its days in the period)" if n["top_month_days"] < pd.Period(n["top_month"], "M").days_in_month else ""
    out["subtitle"] += (f". That was {fmt(n['top_day_vs_month_mean'], 1)} times {month}'s daily average of {fmt(n['top_month_daily_mean_mwh'], 0)} MWh"
                        f"{some}; over all of {meta['label']} the daily average was {fmt(n['period_daily_mean_mwh'], 0)} MWh")
    out["why"] += (f" A month's daily average is its curtailed MWh over its days, every day counted, those with none too ({month}: "
                   f"{fmt(n['top_month_mwh'], 0)} MWh over {fmt(n['top_month_days'], 0)} days).")
    return out


PY = PY + '''if "vs_month" in d.columns:      # session 23163: the top day against its month's daily average
    top = d.loc[d["mwh"].idxmax()]
    md = d[d["day"].str[:7] == top["day"][:7]]["mwh"]
    print("top_month_days=%d" % len(md))
    print("top_month_mwh=%.3f" % md.sum())
    print("top_month_daily_mean_mwh=%.6f" % md.mean())
    print("period_daily_mean_mwh=%.6f" % d["mwh"].mean())
    print("top_day_vs_month_mean=%.6f" % (top["mwh"] / md.mean()))
'''
