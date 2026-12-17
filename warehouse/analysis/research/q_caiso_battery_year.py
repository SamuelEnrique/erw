"""Research answer: CAISO's battery fleet over a year: its highest hour of discharge and of charge, the day of each, and the energy
discharged and charged.

Chain 910 (session 23133, the thirteenth thirty's oc01, a battery operator's "What was the most MW CAISO's batteries discharged at one
time in 2025, and on what day?", given no answer: ERCOT's battery answer reads one ERCOT month, and no answer read CAISO's fleet). CAISO's
Today's Outlook gives the fleet's output by fuel every five minutes; the warehouse holds it as each hour's mean of its twelve 5-minute
values, batteries positive when discharging (caiso_fuel_supply_history to 31 May 2025, caiso_fuel_supply from 1 June 2025; where both
hold an hour the newer table's row is read). "At one time" is read as the highest hour: an hour's mean MW is also its MWh, and a single
5-minute value inside it can be higher (CAISO's 5-minute storage table, caiso_battery_storage, is held only from 24 August 2025, so no
whole year of 5-minute values is held). The year is a calendar year named, or the latest past year held, in Pacific standard time
(UTC-8) all year, as the CAISO price answers read it; in the months of daylight saving time the wall clock reads one hour later. A year
is answered when 99 percent of its hours are held; the days lacking hours are named, and no hour is filled. A tie goes to the earlier
hour. When charging alone is asked, the charge leads; when energy (MWh, a total) is asked, the year's MWh lead.
"""

import calendar
import datetime as dt
import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "caiso_battery_year"
TITLE = "CAISO'S BATTERIES OVER A YEAR"
ASKS = ("What was the highest hour of discharge (and of charge) of CAISO's battery fleet over a calendar year, on what day, and how much "
        "energy did it discharge and charge (CAISO's Today's Outlook, hourly means)?")
EXAMPLE = "What was the most MW CAISO's batteries discharged at one time in 2025, and on what day?"
MATCH = [("batter", "storage"), ("caiso", "california"), ("discharg", "charg", "output", "dispatch", "at one time", "at once", " supplied")]
AVOID = ("earn", "revenue", "price", "premium", "capacity", "installed", "how many batter", "carbon", "co2", "emission", "forecast", "dollar",
         "usd", "spread", "which month", "each month", "by month", "every month", "county", "counties", "state", "queue", "curtail")
PLACES = {"caiso", "california"}
COVERS = set()
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["caiso_fuel_supply_history", "caiso_fuel_supply"]
OFFSET = -8
FLOOR = 0.99
CSV_NAME = "erw_2026_research_caiso_battery_year.csv"


def _lead(question):
    q = (question or "").lower()
    if re.search(r"\bmwh\b|\bgwh\b|\btwh\b|\benergy\b|\bin all\b|\bin total\b|\btotal\b", q):
        return "energy"
    if re.search(r"\bcharg", q) and not re.search(r"discharg", q):
        return "charge"
    return "discharge"


def compute(in_dir=None, question=None):
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", question or "")))
    if len(years) > 1:
        raise NoData(f"the question names {' and '.join(years)}; this answer reads one calendar year, asked one year at a time")
    parts = []
    for t_ in TABLES:      # the newer table last, so its row is kept where both hold an hour
        p = read_table(t_, in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                       keep=lambda c: (c["entity"] == "caiso:ISO") & (c["variable"] == "batteries_mw"))
        parts.append(p.assign(table=t_))
    d = pd.concat(parts, ignore_index=True).drop_duplicates("ts_utc", keep="last")
    if d.empty:
        raise NoData("no CAISO battery output rows")
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ")
    d = d.assign(local=t + pd.Timedelta(hours=OFFSET))
    d["year"] = d["local"].dt.year.astype(str)
    held = d.groupby("year")["ts_utc"].nunique().to_dict()

    def need(y):
        return (366 if calendar.isleap(int(y)) else 365) * 24
    if years:
        year, kind = years[0], "the year named"
        if held.get(year, 0) < FLOOR * need(year):
            raise NoData(f"the tables hold {held.get(year, 0):,} of the {need(year):,} hours of {year} of CAISO's battery output, under 99 percent")
    else:
        now = dt.datetime.now(dt.timezone.utc).year
        past = sorted(y for y, c in held.items() if int(y) < now and c >= FLOOR * need(y))
        if not past:
            raise NoData("no past year holds 99 percent of its hours of CAISO's battery output")
        year, kind = past[-1], "no year was named: the latest past year held"
    g = d[d["year"] == year].sort_values("ts_utc")
    rows = [{"hour_utc": r["ts_utc"], "hour_pst": r["local"].strftime("%Y-%m-%d %H:00"), "batteries_mw": float(r["value"]),
             "table": r["table"], "read": r["retrieved_at"]} for _, r in g.iterrows()]
    per_day = g["local"].dt.strftime("%Y-%m-%d").value_counts().to_dict()
    days = pd.date_range(f"{year}-01-01", f"{year}-12-31", freq="D").strftime("%Y-%m-%d")
    lacking = [x for x in days if per_day.get(x, 0) < 24]
    lead = _lead(question)
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "year": year, "kind": kind, "hours_in_year": need(year),
                  "lacking": lacking, "lead": lead,
                  "asks": f"What was the highest hour of discharge (and of charge) of CAISO's battery fleet in {year}, on what day, and how much "
                          f"energy did it discharge and charge? ({kind})"}


def numbers(rows):
    hi = min(rows, key=lambda r: (-r["batteries_mw"], r["hour_utc"]))
    lo = min(rows, key=lambda r: (r["batteries_mw"], r["hour_utc"]))
    return {"hours": len(rows), "max_discharge_mw": hi["batteries_mw"], "max_discharge_hour_utc": hi["hour_utc"],
            "max_charge_mw": round(-lo["batteries_mw"], 6), "max_charge_hour_utc": lo["hour_utc"],
            "discharged_mwh": round(sum(r["batteries_mw"] for r in rows if r["batteries_mw"] > 0), 4),
            "charged_mwh": round(sum(-r["batteries_mw"] for r in rows if r["batteries_mw"] < 0), 4)}


def _when(hour_utc):
    t = pd.Timestamp(hour_utc[:19].replace("Z", "")) + pd.Timedelta(hours=OFFSET)
    h = t.hour
    clock = "midnight" if h == 0 else "noon" if h == 12 else f"{h} a.m." if h < 12 else f"{h - 12} p.m."
    return t.strftime("%d %B %Y").lstrip("0"), clock


def card(rows, meta, n):
    year, total = meta["year"], meta["hours_in_year"]
    dd, dc = _when(n["max_discharge_hour_utc"])
    cd, cc_ = _when(n["max_charge_hour_utc"])
    dis = (f"CAISO's batteries discharged most in the hour beginning {dc} on {dd}, {fmt(n['max_discharge_mw'], 0)} MW on average over the hour")
    chg = f"they charged most in the hour beginning {cc_} on {cd}, {fmt(n['max_charge_mw'], 0)} MW"
    energy = (f"over the year they discharged {fmt(n['discharged_mwh'] / 1e6, 2)} million MWh and charged {fmt(n['charged_mwh'] / 1e6, 2)} "
              "million MWh")
    span = f"all {fmt(total, 0)} hours" if n["hours"] == total else f"the {fmt(n['hours'], 0)} of {fmt(total, 0)} hours held"
    dis_they = dis.replace("CAISO's batteries", "they")
    if meta["lead"] == "energy":
        sub =f"In {year}, CAISO's batteries discharged {fmt(n['discharged_mwh'] / 1e6, 2)} million MWh and charged {fmt(n['charged_mwh'] / 1e6, 2)} million MWh over {span}; {dis_they}; {chg}"
    elif meta["lead"] == "charge":
        sub = (f"In {year}, CAISO's batteries charged most in the hour beginning {cc_} on {cd}, {fmt(n['max_charge_mw'], 0)} MW on average over "
               f"the hour; they discharged most in the hour beginning {dc} on {dd}, {fmt(n['max_discharge_mw'], 0)} MW; {energy}")
    else:
        sub = f"In {year}, {dis}; {chg}; {energy}"
    gap = "" if n["hours"] == total else (f" The tables lack {fmt(total - n['hours'], 0)} hours of {year}, on "
                                         f"{', '.join(pd.Timestamp(x).strftime('%d %B').lstrip('0') for x in meta['lacking'][:8])}"
                                         f"{' and other days' if len(meta['lacking']) > 8 else ''}; an hour not held is not filled.")
    why = ("CAISO's Today's Outlook, supply by fuel source: the battery fleet's output, each hour the mean of its twelve 5-minute values "
           "(caiso_fuel_supply_history to 31 May 2025, caiso_fuel_supply from 1 June 2025), positive when discharging. An hour's mean MW is also "
           "its MWh; a single 5-minute value inside the hour can be higher, and CAISO's 5-minute storage table is held only from 24 August 2025. "
           f"Hours of {year} ({meta['kind']}) in Pacific standard time (UTC-8) all year; in the months of daylight saving time the wall clock "
           f"reads one hour later. Over {span}; a tie goes to the earlier hour." + gap)
    months = sorted({r["hour_pst"][:7] for r in rows})
    chart = {"kind": "bars_free", "x": months, "x_label": f"Month of {year} (Pacific standard time)",
             "series": [{"name": "Highest hour of discharge in the month, MW", "type": "bar", "unit": "MW",
                         "values": [round(max(r["batteries_mw"] for r in rows if r["hour_pst"][:7] == m), 1) for m in months]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("CAISO batteries, highest hour", f"discharge, {dd}", f"{fmt(n['max_discharge_mw'], 0)} MW",
                                 f"charge, {cd}", f"{fmt(n['max_charge_mw'], 0)} MW")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, caiso_battery_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
v = d["batteries_mw"]
print("hours=%%d" %% len(v))
print("max_discharge_mw=%%.4f" %% v.max())
print("max_charge_mw=%%.4f" %% -v.min())
print("discharged_mwh=%%.4f" %% v[v > 0].sum())
print("charged_mwh=%%.4f" %% -v[v < 0].sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, caiso_battery_year: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring batteries_mw, replace force",
        "gen double dis = cond(batteries_mw > 0, batteries_mw, 0)",
        "gen double chg = cond(batteries_mw < 0, -batteries_mw, 0)",
        "collapse (count) hours=batteries_mw (max) max_discharge_mw=batteries_mw (min) min_mw=batteries_mw (sum) discharged_mwh=dis charged_mwh=chg",
        "gen double max_charge_mw = -min_mw",
        "format *_mw *_mwh %20.4f",
        "list hours max_discharge_mw max_charge_mw discharged_mwh charged_mwh, noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 910 (session 23156, the fourteenth thirty's pd01, a storage developer's "In the summer of 2025, what share of CAISO's load did batteries
# supply in the hour beginning 7 p.m., on average?", given no answer: "supply" was not this answer's word). A share of load at one clock hour
# is each day's battery output in that hour (Today's Outlook, the hour's mean MW) over CAISO's own load in the same hour (caiso_area_load_hourly,
# caiso:system, OASIS's actual integrated load), on the wall clock of California (Pacific prevailing time: 7 p.m. in summer is 02:00 UTC);
# the mean of the daily shares leads, the ratio of the summed MWh beside it. The period is the summer of a year named (June, July and August)
# or a calendar year named; 99 percent of its days must hold both figures in that hour. Two clock hours (a window), or a share of something
# other than load, are refused by name. The two figures come from different CAISO sources, and the card says so
MATCH = MATCH[:2] + [tuple(MATCH[2]) + ("supply", "supplies", "supplied", "share of", "percent of", "met ")]
CONDITIONS_READ = (r"\bsummers?\b",)
COVERS = set(COVERS) | {"load"}      # load is read as a share's denominator only; load asked otherwise is refused in compute
LOAD_TABLE = "caiso_area_load_hourly"
SHARE_156 = re.compile(r"\b(?:share|percent(?:age)?|proportion|fraction)\b", re.IGNORECASE)
CLOCK_156 = re.compile(r"\b(?:hour (?:beginning|starting|ending) (?:at )?)?(\d{1,2})(?::00)?\s*(a\.?\s?m\b\.?|p\.?\s?m\b\.?)", re.IGNORECASE)
TZ_156 = "America/Los_Angeles"
_compute_156 = compute
_numbers_156 = numbers
_card_156 = card


def _hour_156(question):
    found = list(CLOCK_156.finditer(question or ""))
    if len(found) != 1:
        raise NoData("the question names " + ("no clock hour" if not found else "more than one clock hour")
                     + "; this answer reads batteries' share of load in one hour of the day, as \"the hour beginning 7 p.m.\"")
    m = found[0]
    h = int(m.group(1)) % 12 + (12 if m.group(2).lower().startswith("p") else 0)
    if not 1 <= int(m.group(1)) <= 12:
        raise NoData(f"{m.group(0)} is not a clock hour")
    if "ending" in m.group(0).lower():
        h = (h - 1) % 24
    return h


def compute(in_dir=None, question=None):      # noqa: F811
    q = question or ""
    loads = re.search(r"\bload\b|\bdemand\b", q, re.IGNORECASE) is not None
    if loads and not SHARE_156.search(q):
        raise NoData("the question asks for CAISO's load; this answer gives its batteries' own output, or their share of load in one hour of the day")
    if not loads:
        return _compute_156(in_dir, question)
    h = _hour_156(q)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if len(years) != 1:
        raise NoData("the question names " + ("no year" if not years else "more than one year") + "; this answer reads batteries' share of load over "
                     "the summer of a year named, or a calendar year named")
    year = years[0]
    summer = re.search(r"\bsummer\b", q, re.IGNORECASE) is not None
    first, last = (f"{year}-06-01", f"{year}-08-31") if summer else (f"{year}-01-01", f"{year}-12-31")
    parts = []
    for t_ in TABLES:
        p = read_table(t_, in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                       keep=lambda c: (c["entity"] == "caiso:ISO") & (c["variable"] == "batteries_mw"))
        parts.append(p.assign(table=t_))
    b = pd.concat(parts, ignore_index=True).drop_duplicates("ts_utc", keep="last").set_index("ts_utc")
    ld = read_table(LOAD_TABLE, in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                    keep=lambda c: (c["entity"] == "caiso:system") & (c["variable"] == "load")).drop_duplicates("ts_utc", keep="last").set_index("ts_utc")
    days = pd.date_range(first, last, freq="D")
    rows, lacking = [], []
    for d in days:
        loc = pd.Timestamp(d.year, d.month, d.day, h).tz_localize(TZ_156, nonexistent="NaT", ambiguous=False)
        if pd.isna(loc):
            lacking.append(d.strftime("%Y-%m-%d"))
            continue
        ts = loc.tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ")
        if ts not in b.index or ts not in ld.index or float(ld.loc[ts, "value"]) <= 0:
            lacking.append(d.strftime("%Y-%m-%d"))
            continue
        bv, lv = float(b.loc[ts, "value"]), float(ld.loc[ts, "value"])
        rows.append({"day_local": d.strftime("%Y-%m-%d"), "hour_utc": ts, "hour_pst": (pd.Timestamp(ts[:19]) + pd.Timedelta(hours=OFFSET)).strftime("%Y-%m-%d %H:00"),
                     "batteries_mw": bv, "load_mw": lv, "share_pct": bv / lv * 100, "table": f"{b.loc[ts, 'table']}; {LOAD_TABLE}",
                     "read": max(str(b.loc[ts, "retrieved_at"]), str(ld.loc[ts, "retrieved_at"]))})
    when = f"the summer of {year} (June, July and August)" if summer else year
    if len(rows) < FLOOR * len(days):
        raise NoData(f"{when} holds both CAISO's battery output and its load in that hour on {len(rows)} of its {len(days)} days, under 99 percent")
    clock = "midnight" if h == 0 else "noon" if h == 12 else f"{h} a.m." if h < 12 else f"{h - 12} p.m."
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES + [LOAD_TABLE]], "year": year, "kind": "the period named", "share": True,
                  "clock": clock, "when": when, "lacking": lacking, "n_days": len(days), "hours_in_year": len(days), "lead": "discharge",
                  "asks": f"What share of CAISO's load did its batteries supply in the hour beginning {clock} (Pacific prevailing time), on average "
                          f"over the days of {when}?"}


def numbers(rows):      # noqa: F811
    if rows and "share_pct" in rows[0]:      # the year's discharge and charge figures are not this card's: only the share's are given
        s = [r["share_pct"] for r in rows]
        hi = min(rows, key=lambda r: (-r["share_pct"], r["day_local"]))
        lo = min(rows, key=lambda r: (r["share_pct"], r["day_local"]))
        out = {}
        out.update({"days": len(rows), "mean_share_pct": round(sum(s) / len(s), 6),
                    "ratio_share_pct": round(sum(r["batteries_mw"] for r in rows) / sum(r["load_mw"] for r in rows) * 100, 6),
                    "batteries_mean_mw": round(sum(r["batteries_mw"] for r in rows) / len(rows), 4), "load_mean_mw": round(sum(r["load_mw"] for r in rows) / len(rows), 4),
                    "high_share_pct": round(hi["share_pct"], 6), "high_day": hi["day_local"], "low_share_pct": round(lo["share_pct"], 6), "low_day": lo["day_local"],
                    "charging_days": sum(1 for r in rows if r["batteries_mw"] < 0)})
        return out
    return _numbers_156(rows)


def card(rows, meta, n):      # noqa: F811
    if not meta.get("share"):
        return _card_156(rows, meta, n)

    def day(x):
        return pd.Timestamp(x).strftime("%d %B").lstrip("0")
    sub = (f"In {meta['when']}, CAISO's batteries supplied on average {fmt(n['mean_share_pct'], 1)}% of its load in the hour beginning {meta['clock']}, "
           f"Pacific time: {fmt(n['batteries_mean_mw'], 0)} MW of a {fmt(n['load_mean_mw'], 0)} MW load, the means of {fmt(n['days'], 0)} days "
           f"({fmt(n['ratio_share_pct'], 1)}% as the ratio of the summed MWh); the share was highest on {day(n['high_day'])}, "
           f"{fmt(n['high_share_pct'], 1)}%, and lowest on {day(n['low_day'])}, {fmt(n['low_share_pct'], 1)}%")
    if n["charging_days"]:
        sub += f"; on {fmt(n['charging_days'], 0)} days the fleet was charging in that hour, a share below zero"
    gap = (f" Days without both figures in that hour ({len(meta['lacking'])}): {', '.join(meta['lacking'][:10])}." if meta["lacking"] else "")
    why = (f"Each day's battery output in the hour beginning {meta['clock']} on California's wall clock (Pacific prevailing time; daylight time in "
           "summer) is CAISO's Today's Outlook, the hour's mean of its twelve 5-minute values, discharge positive (caiso_fuel_supply, "
           "caiso_fuel_supply_history before June 2025); the load is CAISO's own actual integrated load for the hour (OASIS, caiso_area_load_hourly, "
           "the CA ISO-TAC total). The two come from different CAISO sources and are set side by side as published. The figure first given is the "
           f"mean of the daily shares; the ratio divides the summed battery MWh by the summed load MWh.{gap}")
    chart = {"kind": "line", "x_time": True, "x": [r["day_local"] + "T00:00:00Z" for r in rows], "y_label": "%",
             "series": [{"name": f"Batteries' share of load, hour beginning {meta['clock']}", "values": [round(r["share_pct"], 2) for r in rows]}]}
    return {"title": "CAISO'S BATTERIES AS A SHARE OF LOAD IN ONE HOUR", "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"Batteries' share of load, {meta['clock']}", meta["when"], f"{fmt(n['mean_share_pct'], 1)}%", "mean MW",
                                 f"{fmt(n['batteries_mean_mw'], 0)} of {fmt(n['load_mean_mw'], 0)}")]}


PY = PY + '''if "share_pct" in d.columns:      # session 23156: batteries' share of load in one hour, each day
    print("days=%d" % len(d))
    print("mean_share_pct=%.6f" % (d["batteries_mw"] / d["load_mw"] * 100).mean())
    print("ratio_share_pct=%.6f" % (d["batteries_mw"].sum() / d["load_mw"].sum() * 100))
    print("batteries_mean_mw=%.4f" % d["batteries_mw"].mean())
    print("load_mean_mw=%.4f" % d["load_mw"].mean())
    print("charging_days=%d" % (d["batteries_mw"] < 0).sum())
'''
