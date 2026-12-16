"""Research answer: the mean day-ahead and real-time price at an ERCOT trading hub over a month or a year, and the gap
between them.

Chain 840 (part D2, the sixty's c07, d04 and s03, refused until now). ERCOT's settlement point prices at its trading hubs,
as the warehouse holds them (ercot_all_hub_prices_history): the day-ahead price each hour (spp_dam) and the real-time price
each 15-minute interval (spp_rtm), USD per MWh, from 2015. The question names the hub (North, Houston, South, West, the hub
average or the bus average; with none, the hub average, which the card says) and a month with its year or a year (with
none, the latest whole month held). The period's hours are ERCOT's own, Central prevailing time (America/Chicago), and a
period is answered only when it is over and at least 99 percent of its day-ahead hours and of its real-time intervals are
held (an hour or interval not held is not filled). The means are plain means over the hours (day-ahead) and the intervals
(real-time), not weighted by load; the gap is the day-ahead mean less the real-time mean.
"""

import os
import re

import pandas as pd

from research_common import HOUR_OF_DAY, NoData, callout, do_file, fmt, named_month, read_table, summer_span, table_line

NAME = "ercot_hub_price"
TITLE = "AN ERCOT HUB'S DAY-AHEAD AND REAL-TIME PRICES"
ASKS = ("What was the mean day-ahead and real-time price at an ERCOT trading hub (North, Houston, South, West or the hub average) "
        "over a month or a year, and the gap between them?")
MATCH = [("ercot", "texas"), ("hub", "real-time", "real time", "day-ahead", "day ahead"), ("price", "usd", "$", "mwh", "gap", "spread",
         # chain 910 (session 23100, the eleventh thirty's mb04, "How much higher or lower was Houston hub real-time power in ERCOT in 2025 than
         # in 2023, in percent?", taken by no answer): a trader's "hub power" is the hub's price; only with the hub named, so that "real-time
         # power" alone (a load) is not read as a price
         "hub real-time power", "hub real time power", "hub day-ahead power", "hub day ahead power", "hub power")]
AVOID = ("forecast", "future", "henry hub", "gas", "premium", "batter", "earn", "carbon", "node", "basis", "retail", "pump", "crude") + HOUR_OF_DAY + ("highest", "lowest", "maximum", "minimum", " peak", "spike", "which month", "what month", "which day", "what day", "storm", " uri ",
                                                    "below usd", "under usd", "less than usd")      # chain 840 (the sixth twenty's h01): a price above a threshold is now counted      # chain 840 (BW30): it gives a period's means, not an hour of the day, an extreme or which month
PLACES = {"ercot", "texas", "houston", "north", "south", "west"}
COVERS = {"price", "cost"}
TAKES_QUESTION = True
ANY_YEAR = True
ANY_MONTH = True
TABLES = ["ercot_all_hub_prices_history"]
HUBS = {"HB_NORTH": ("ERCOT's North hub", (" north ",)), "HB_HOUSTON": ("ERCOT's Houston hub", (" houston ",)),
        "HB_SOUTH": ("ERCOT's South hub", (" south ",)), "HB_WEST": ("ERCOT's West hub", (" west ",)),
        "HB_HUBAVG": ("ERCOT's hub average", (" hub average ", " hub avg ", " hubavg ")), "HB_BUSAVG": ("ERCOT's bus average", (" bus average ", " busavg "))}
TZ = "America/Chicago"
ABOVE_WORDS = re.compile(r"\b(above|over|more than|exceed\w*|higher than)\b")
ABOVE = re.compile(r"\b(?:above|over|more than|exceed\w*|higher than)\s+(?:usd\s*|\$\s*)(\d[\d,]*(?:\.\d+)?)|"
                   r"\b(?:above|over|more than|exceed\w*|higher than)\s+(\d[\d,]*(?:\.\d+)?)\s*(?:usd\s*)?(?:per mwh|/mwh|a mwh|dollars)")


def threshold_of(question):
    """The price threshold a question counts above (USD per MWh), or None. Chain 840 (the sixth twenty's h01)."""
    q = (question or "").lower()
    found = {float((a or b).replace(",", "")) for a, b in ABOVE.findall(q)}
    if len(found) > 1:
        raise NoData("the question names more than one price threshold; this answer counts above one")
    return found.pop() if found else None
CSV_NAME = "erw_2026_research_ercot_hub_price.csv"


def read_question(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    q = re.sub(r" (north|houston|south|west) hub (average|avg) ", r" \1 hub ", q)      # chain 840 (BW40): "the Houston hub average in 2024" is the Houston hub's
    hubs = [h for h, (_, words) in HUBS.items() if any(w in q for w in words)]
    if len(hubs) > 1:
        raise NoData("the question names more than one hub; this answer reads one")
    if " this month " in q or " this year " in q:
        raise NoData("the period named is not over; this answer reads a whole month or year")
    month = named_month(question)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if not month and len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one")
    lead = "gap" if any(w in q for w in (" gap ", " spread ", " difference ", " between day ahead and real time ")) else \
        "rtm" if (" real time " in q and " day ahead " not in q) else "dam" if (" day ahead " in q and " real time " not in q) else "both"
    return (hubs[0] if hubs else "HB_HUBAVG"), bool(hubs), month, (years[0] if years and not month else None), lead


def _not_read(question):
    """NoData for what the question asks and this answer does not give, read from the question alone, before any table."""
    ql = (question or "").lower()
    # chain 910 (session 23021, the fifth twenty's e05 to e07): one period's figures are not a figure for each month, the second-highest
    # price is not the highest, and a count of how often something happened needs a level in USD per MWh
    # session 23146: "each day-ahead hour" is not "each day" (the fourteenth thirty's pb03 was refused for it)
    each = re.search(r"\b(?:each|every) (?:month|day(?![- ]ahead)|week|hour|quarter)\b|\bmonth by month\b|\bby month\b|\bmonthly\b|\bdaily\b|\bday by day\b", ql)
    if each:
        raise NoData(f"the question asks for \"{each.group(0)}\"; this answer gives one period's figures (a month or a year), not a figure for each "
                     "part of it")
    rank = re.search(r"\b(second|third|fourth|fifth|\d+(?:st|nd|rd|th))[- ](?:highest|largest|dearest|lowest|smallest|cheapest)\b|"
                     r"\b(?:top|bottom) (?:\d+|two|three|five|ten)\b", ql)      # session 23087: the second-lowest as the second-highest
    if rank:
        raise NoData(f"the question asks for \"{rank.group(0)}\"; this answer holds a period's highest and lowest price and their times, and no other rank")
    if re.search(r"\b(how often|how many times)\b", ql) and threshold_of(question) is None and not re.search(
            r"below zero|negative|under zero|less than zero", ql):
        raise NoData("the question counts how often something happened to the price and names no level in USD per MWh; this answer counts the "
                     "intervals and hours above a level named in dollars, or below zero")


# chain 910 (session 23046): "the summer of 2025" is read as June, July and August of that year, whole, in Central prevailing time, as the
# CAISO hub answer reads it since session 23039, and the card says so each time. One season only: a winter straddles two years and the
# question does not say which, so winter, spring and autumn are refused by name here (and by the engine's list of conditions, where it is)
SUMMER_MONTHS = (6, 7, 8)
SUMMER_WORDS = "June, July and August"
CONDITIONS_READ = (r"\bsummers?\b",)


def summer_asked(question):
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", (question or "").lower())) + " "
    other = re.search(r" (winter|spring|autumn)s? ", q)
    if other:
        raise NoData(f"the question names a season this answer does not read ({other.group(1)}); it reads a whole month or year, or the summer of a "
                     f"year named, as {SUMMER_WORDS} of that year")
    if not re.search(r" summers? ", q):
        return False
    if re.search(r" (?:last|this|next|past|each|every) summers? | summers (?:of|since|from) | summer (?:peak|months? of (?!june)) ", q):
        raise NoData("the question names a summer this answer does not read (last, this, each summer, or a part of one); it reads the summer of a year "
                     f"named, as {SUMMER_WORDS} of that year")
    return True


def compute(in_dir=None, question=None):
    question = summer_span(question)      # session 23085: "June to August 2025" is the summer of 2025
    _not_read(question)
    summer = summer_asked(question)
    hub, named, month, year, lead = read_question(question)
    if summer and month:
        raise NoData(f"the question names a summer and a month; this answer reads one month, one year, or the summer of a year as {SUMMER_WORDS}")
    if summer and not year:
        raise NoData(f"the question names a summer and no year; this answer reads the summer of a year named, as {SUMMER_WORDS} of that year")
    d = read_table("ercot_all_hub_prices_history", in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: c["entity"] == f"ercot:{hub}")
    if d.empty:
        raise NoData(f"no prices of {HUBS[hub][0]} are held")
    t = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    d = d.assign(t=t, local=t.dt.tz_convert(TZ)).drop_duplicates(["variable", "ts_utc"])
    dam, rtm = d[d["variable"] == "spp_dam"], d[d["variable"] == "spp_rtm"]

    def span(p):
        a = pd.Timestamp(p.start_time).tz_localize(TZ)
        b = pd.Timestamp((p + 1).start_time).tz_localize(TZ)
        return a, b

    def whole_between(a, b):
        hours = (b - a) / pd.Timedelta(hours=1)
        nd = ((dam["local"] >= a) & (dam["local"] < b)).sum()
        nr = ((rtm["local"] >= a) & (rtm["local"] < b)).sum()
        return nd >= 0.99 * hours and nr >= 0.99 * hours * 4, int(nd), int(nr), int(hours)

    def whole(p):
        return whole_between(*span(p))

    newest = min(dam["local"].max(), rtm["local"].max())
    per = None
    if summer:      # session 23046: the season's own hours are what must be held
        a = pd.Timestamp(f"{year}-{SUMMER_MONTHS[0]:02d}-01", tz=TZ)
        b = pd.Timestamp(f"{year}-{SUMMER_MONTHS[-1] + 1:02d}-01", tz=TZ)
        if b > newest:
            raise NoData(f"the summer of {year} ({SUMMER_WORDS}) is not over in the table (its newest interval held is "
                         f"{newest.strftime('%Y-%m-%d %H:%M')} Central)")
        ok, nd, nr, hours = whole_between(a, b)
        if not ok:
            raise NoData(f"the table holds {nd:,} day-ahead hours and {nr:,} real-time intervals of the {hours:,} hours of {SUMMER_WORDS} {year}, "
                         "under 99 percent")
        kind = f"the summer of the year named, read as {SUMMER_WORDS}"
    elif month or year:
        per = pd.Period(month, "M") if month else pd.Period(year, "Y")
        if span(per)[1] > newest:
            raise NoData(f"{per.strftime('%B %Y') if month else year} is not over in the table (its newest interval held is {newest.strftime('%Y-%m-%d %H:%M')} Central)")
        ok, nd, nr, hours = whole(per)
        if not ok:
            raise NoData(f"the table holds {nd:,} day-ahead hours and {nr:,} real-time intervals of the {hours:,} hours of {per}, under 99 percent")
        kind = "the month named" if month else "the year named"
    else:
        per = pd.Period(newest.tz_localize(None), "M") - 1
        while not whole(per)[0]:
            per -= 1
            if per.year < 2015:
                raise NoData("the table holds no whole month")
        kind = "no period was named: the latest whole month held"
    if summer:
        is_month, label = False, f"the summer of {year} ({SUMMER_WORDS})"
    else:
        a, b = span(per)
        is_month = per.freqstr.startswith("M")
        label = per.strftime("%B %Y") if is_month else str(per.year)
    rows = []
    for var, g in (("dam", dam), ("rtm", rtm)):
        g = g[(g["local"] >= a) & (g["local"] < b)].sort_values("t")
        rows += [{"hub": hub, "market": "day-ahead" if var == "dam" else "real-time", "interval_start_utc": r["ts_utc"], "usd_mwh": float(r["value"]),
                  "table": TABLES[0], "read": r["retrieved_at"]} for _, r in g.iterrows()]
    words = HUBS[hub][0] + ("" if named else " (no hub was named)")
    # chain 910 (session 23020, the second thirty's n02): the period's highest price, asked for, leads the card. A day asked for any
    # other reason ("on which day was it lowest") is not found by this answer, and is refused by name
    ql = (question or "").lower()
    highest = bool(re.search(r"\b(highest|maximum|max)\b", ql))
    # session 23087 (the tenth thirty's la05, "the lowest single-hour day-ahead price at ERCOT's South hub in 2025, and when did it fall?"):
    # the period's lowest price and its time are read as the highest are
    lowest = bool(re.search(r"\b(lowest|minimum|min)\b", ql))
    if re.search(r"\b(which|what) day\b", ql) and not (highest or lowest):
        raise NoData("the question asks for a day; this answer gives a period's mean prices and the time of its highest and lowest price, and finds "
                     "no other day")
    negative = bool(re.search(r"below zero|negative|under zero|less than zero", (question or "").lower()))
    above = threshold_of(question)
    if above is None and ABOVE_WORDS.search((question or "").lower()) and re.search(r"\b(hours?|intervals?|how often|how many times)\b", (question or "").lower()):
        raise NoData("the question counts hours above a price this answer could not read as USD per MWh")
    for r in rows:
        r["threshold_usd"] = above
    return rows, {"tables": [table_line(t_, in_dir) for t_ in TABLES], "hub": hub, "words": words, "label": label, "kind": kind, "lead": lead, "is_month": is_month,
                  "negative": negative, "above": above, "highest": highest, "lowest": lowest,
                  "asks": f"What were the mean day-ahead and real-time prices at {words} over {label}, and the gap between them? ({kind})"}


def numbers(rows):
    d = [r for r in rows if r["market"] == "day-ahead"]
    r_ = [r for r in rows if r["market"] == "real-time"]
    md = sum(x["usd_mwh"] for x in d) / len(d)
    mr = sum(x["usd_mwh"] for x in r_) / len(r_)
    hi = max(r_, key=lambda x: x["usd_mwh"])
    hd = max(d, key=lambda x: x["usd_mwh"])      # session 23020: the highest day-ahead hour, beside the highest real-time interval
    lo, ld = min(r_, key=lambda x: x["usd_mwh"]), min(d, key=lambda x: x["usd_mwh"])      # session 23087: the lowest of each (a tie: the earliest)
    # chain 840 (window 2's row BW54, the same fault here): the means and their gap unrounded, each printed once
    return {"dam_hours": len(d), "rtm_intervals": len(r_), "dam_mean_usd": md, "rtm_mean_usd": mr,
            "gap_usd": md - mr, "rtm_max_usd": hi["usd_mwh"], "rtm_max_interval_utc": hi["interval_start_utc"],
            "dam_max_usd": hd["usd_mwh"], "dam_max_hour_utc": hd["interval_start_utc"],
            "rtm_min_usd": lo["usd_mwh"], "rtm_min_interval_utc": lo["interval_start_utc"],
            "dam_min_usd": ld["usd_mwh"], "dam_min_hour_utc": ld["interval_start_utc"],
            # the hours and intervals at the lowest price: a card that names one says how many share it (North's day-ahead 2025: five at 0.00)
            "rtm_min_count": sum(1 for x in r_ if x["usd_mwh"] == lo["usd_mwh"]), "dam_min_count": sum(1 for x in d if x["usd_mwh"] == ld["usd_mwh"]),
            "rtm_negative_intervals": sum(1 for x in r_ if x["usd_mwh"] < 0),
            # chain 840 (D2, window 2's row BW23): hours below zero said three ways, never as intervals added as fractions of an hour
            "rtm_hours_any_negative": len({x["interval_start_utc"][:13] for x in r_ if x["usd_mwh"] < 0}),
            "rtm_hours_mean_negative": sum(1 for v in hour_means(r_).values() if v < 0),
            "dam_hours_negative": sum(1 for x in d if x["usd_mwh"] < 0),
            **above_counts(d, r_)}


def above_counts(d, r_):
    """Chain 840 (the sixth twenty's h01): counts above the question's threshold, said the same three ways as below zero."""
    x = d[0].get("threshold_usd") if d else None
    if x is None:
        return {}
    return {"threshold_usd": x, "rtm_intervals_above": sum(1 for v in r_ if v["usd_mwh"] > x),
            "rtm_hours_any_above": len({v["interval_start_utc"][:13] for v in r_ if v["usd_mwh"] > x}),
            "rtm_hours_mean_above": sum(1 for v in hour_means(r_).values() if v > x),
            "dam_hours_above": sum(1 for v in d if v["usd_mwh"] > x)}


def hour_means(r_):
    """The mean of each clock hour's 15-minute real-time prices (Central offsets are whole hours, so a UTC hour is a Central hour)."""
    by = {}
    for x in r_:
        s_, c = by.get(x["interval_start_utc"][:13], (0.0, 0))
        by[x["interval_start_utc"][:13]] = (s_ + x["usd_mwh"], c + 1)
    return {k: v[0] / v[1] for k, v in by.items()}


def card(rows, meta, n):
    w, lab = meta["words"], meta["label"]
    if meta.get("negative"):
        sub = (f"In {lab}, the real-time price at {w} was below zero in {fmt(n['rtm_negative_intervals'], 0)} of its {fmt(n['rtm_intervals'], 0)} "
               f"15-minute intervals: {fmt(n['rtm_hours_any_negative'], 0)} clock hours held at least one such interval, and in "
               f"{fmt(n['rtm_hours_mean_negative'], 0)} the hour's mean was below zero; the day-ahead price was below zero in "
               f"{fmt(n['dam_hours_negative'], 0)} of {fmt(n['dam_hours'], 0)} hours")
    elif meta.get("above") is not None:
        x = fmt(meta["above"], 0 if float(meta["above"]).is_integer() else 2)
        sub = (f"In {lab}, the real-time price at {w} was above USD {x} per MWh in {fmt(n['rtm_intervals_above'], 0)} of its {fmt(n['rtm_intervals'], 0)} "
               f"15-minute intervals: {fmt(n['rtm_hours_any_above'], 0)} clock hours held at least one such interval, and in "
               f"{fmt(n['rtm_hours_mean_above'], 0)} the hour's mean was above it; the day-ahead price was above it in "
               f"{fmt(n['dam_hours_above'], 0)} of {fmt(n['dam_hours'], 0)} hours")
    elif meta["lead"] == "rtm":
        sub = f"The real-time price at {w} averaged USD {fmt(n['rtm_mean_usd'], 2)} per MWh over {lab}; the day-ahead price averaged USD {fmt(n['dam_mean_usd'], 2)}"
    elif meta["lead"] == "dam":
        sub = f"The day-ahead price at {w} averaged USD {fmt(n['dam_mean_usd'], 2)} per MWh over {lab}; the real-time price averaged USD {fmt(n['rtm_mean_usd'], 2)}"
    else:
        sub = (f"Over {lab}, the day-ahead price at {w} averaged USD {fmt(n['dam_mean_usd'], 2)} per MWh and the real-time price USD "
               f"{fmt(n['rtm_mean_usd'], 2)}")
    way = "above" if n["gap_usd"] > 0 else "below" if n["gap_usd"] < 0 else "level with"
    if not meta.get("negative") and meta.get("above") is None:
        sub += (f", so day-ahead ran USD {fmt(abs(n['gap_usd']), 2)} {way} real-time" if n["gap_usd"] else ", level with each other")
    max_local = pd.Timestamp(n["rtm_max_interval_utc"]).tz_convert(TZ).strftime("%d %B %Y, %H:%M").lstrip("0")

    def local(ts):
        return pd.Timestamp(ts).tz_convert(TZ).strftime("%d %B %Y, %H:%M").lstrip("0")
    asked = [k for k in ("highest", "lowest") if meta.get(k)]      # session 23087: the lowest price asked for, as the highest is (23020)
    if asked and not meta.get("negative") and meta.get("above") is None:      # session 23020 (n02): the highest price asked for
        parts = []
        for k in asked:
            key = "max" if k == "highest" else "min"
            rt_n, da_n = (n["rtm_min_count"], n["dam_min_count"]) if key == "min" else (1, 1)
            rt = (f"the {k} real-time price at {w} was USD {fmt(n[f'rtm_{key}_usd'], 2)} per MWh, in the 15-minute interval beginning "
                  f"{local(n[f'rtm_{key}_interval_utc'])} Central" + (f" (the earliest of {fmt(rt_n, 0)} intervals at that price)" if rt_n > 1 else ""))
            da = (f"the {k} day-ahead price at {w} was USD {fmt(n[f'dam_{key}_usd'], 2)} per MWh, in the hour beginning {local(n[f'dam_{key}_hour_utc'])} Central"
                  + (f" (the earliest of {fmt(da_n, 0)} hours at that price)" if da_n > 1 else ""))
            parts += [da, rt] if meta["lead"] == "dam" else [rt, da]
        sub = f"In {lab}, " + "; ".join([parts[0]] + [p.replace(" at " + w, "", 1) for p in parts[1:]])
    low = (f" The lowest real-time interval was USD {fmt(n['rtm_min_usd'], 2)}, beginning {local(n['rtm_min_interval_utc'])} Central; a tie goes to the earliest."
           if meta.get("lowest") else "")
    why = (f"ERCOT's settlement point prices at the hub ({meta['hub']}), as the warehouse holds them: the plain mean of the {fmt(n['dam_hours'], 0)} day-ahead "
           f"hours and of the {fmt(n['rtm_intervals'], 0)} real-time 15-minute intervals of {lab} in Central prevailing time ({meta['kind']}); not weighted "
           f"by load. The highest real-time interval was USD {fmt(n['rtm_max_usd'], 2)}, beginning {max_local} Central; "
           f"{fmt(n['rtm_negative_intervals'], 0)} intervals were below zero.{low}")
    by = {}
    for r in rows:
        k = pd.Timestamp(r["interval_start_utc"]).tz_convert(TZ).strftime("%Y-%m-%d" if meta["is_month"] else "%Y-%m")
        s, c = by.get((k, r["market"]), (0.0, 0))
        by[(k, r["market"])] = (s + r["usd_mwh"], c + 1)
    ks = sorted({k for k, _ in by})
    chart = {"kind": "bars_free", "x": ks, "x_label": f"{'Day' if meta['is_month'] else 'Month'} of {lab}, {w} (Central prevailing time)",
             "series": [{"name": f"{m.title()} mean, USD per MWh", "type": "line", "unit": "USD/MWh",
                         "values": [round(by[(k, m)][0] / by[(k, m)][1], 2) if (k, m) in by else None for k in ks]} for m in ("day-ahead", "real-time")],
             "y_left_label": "USD per MWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(w, "day-ahead", f"USD {fmt(n['dam_mean_usd'], 2)}", "real-time", f"USD {fmt(n['rtm_mean_usd'], 2)}", "per MWh")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, ercot_hub_price). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
da = d.loc[d["market"] == "day-ahead", "usd_mwh"]
rt = d.loc[d["market"] == "real-time", "usd_mwh"]
print("dam_hours=%%d" %% len(da))
print("rtm_intervals=%%d" %% len(rt))
print("dam_mean_usd=%%.3f" %% da.mean())
print("rtm_mean_usd=%%.3f" %% rt.mean())
print("gap_usd=%%.3f" %% (da.mean() - rt.mean()))
print("rtm_max_usd=%%.3f" %% rt.max())
print("dam_max_usd=%%.3f" %% da.max())
print("rtm_min_usd=%%.3f" %% rt.min())
print("dam_min_usd=%%.3f" %% da.min())
print("rtm_min_count=%%d" %% (rt == rt.min()).sum())
print("dam_min_count=%%d" %% (da == da.min()).sum())
print("rtm_negative_intervals=%%d" %% (rt < 0).sum())
r = d[d["market"] == "real-time"].assign(h=lambda x: x["interval_start_utc"].str[:13])
print("rtm_hours_any_negative=%%d" %% r.loc[r["usd_mwh"] < 0, "h"].nunique())
print("rtm_hours_mean_negative=%%d" %% (r.groupby("h")["usd_mwh"].mean() < 0).sum())
print("dam_hours_negative=%%d" %% (da < 0).sum())
if "threshold_usd" in d.columns and d["threshold_usd"].notna().any():
    x = float(d["threshold_usd"].dropna().iloc[0])
    print("rtm_intervals_above=%%d" %% (rt > x).sum())
    print("rtm_hours_any_above=%%d" %% r.loc[r["usd_mwh"] > x, "h"].nunique())
    print("rtm_hours_mean_above=%%d" %% (r.groupby("h")["usd_mwh"].mean() > x).sum())
    print("dam_hours_above=%%d" %% (da > x).sum())
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, ercot_hub_price: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring usd_mwh, replace force",
        'summarize usd_mwh if market == "day-ahead"',
        "scalar da = r(mean)",
        'display "dam_mean_usd=" %12.3f da',
        'display "dam_min_usd=" %12.3f r(min)',
        'summarize usd_mwh if market == "real-time"',
        'display "rtm_mean_usd=" %12.3f r(mean)',
        'display "rtm_max_usd=" %12.3f r(max)',
        'display "rtm_min_usd=" %12.3f r(min)',
        'display "gap_usd=" %12.3f round(da, 0.001) - round(r(mean), 0.001)',
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (the sixth twenty): a median, or a size threshold, is not the card's figure
AVOID = tuple(globals().get("AVOID", ())) + ("median", "percentile", "quartile")
# chain 910 (session 23020): the highest price and its day are read (compute, card); the lowest, a peak and a spike stay not taken
AVOID = tuple(a for a in AVOID if a not in ("highest", "maximum", "which day", "what day"))
# chain 910 (session 23087, la05): the lowest price and its time are read now too; a peak and a spike stay not taken
AVOID = tuple(a for a in AVOID if a not in ("lowest", "minimum"))


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = "What was the mean day-ahead and real-time price at ERCOT's North hub over 2025, and the gap between them?"


# chain 910 (session 23014): side by side (engine.side_by_side). The four hubs a question names by one word are this answer's
# interchangeable entities (the hub average and the bus average are not: they are read from two words). The one number the
# hubs are compared on depends on the question: the count below zero or above its threshold when it counts hours (the
# day-ahead hours when it names day-ahead alone; else the clock hours whose mean real-time price was below zero or above
# it: ERCOT's real-time price is one of 15-minute intervals, and of the card's three counts the hour's mean is the one that
# is a price of an hour), the day-ahead mean, the real-time mean or the gap when it names one; and no card when it names none
SIDES = ("north", "houston", "south", "west")


def SIDE_PLACE(meta):      # noqa: N802
    """Chain 910 (session 23100): the hub, named beside the figure when the sides are years (engine.side_by_side)."""
    return HUBS[meta["hub"]][0]


def SIDE_NUMBER(question, meta, n):      # noqa: N802
    lab, dam = meta["label"], meta["lead"] == "dam"
    if meta.get("negative"):
        return (("dam_hours_negative", f"Hours of {lab} with a day-ahead price below zero", "hours", 0) if dam else
                ("rtm_hours_mean_negative", f"Clock hours of {lab} whose mean real-time price was below zero", "hours", 0))
    if meta.get("above") is not None:
        x = fmt(meta["above"], 0 if float(meta["above"]).is_integer() else 2)
        return (("dam_hours_above", f"Hours of {lab} with a day-ahead price above USD {x} per MWh", "hours", 0) if dam else
                ("rtm_hours_mean_above", f"Clock hours of {lab} whose mean real-time price was above USD {x} per MWh", "hours", 0))
    if meta.get("highest"):      # session 23020: the highest price of the period, the day-ahead hour when day-ahead alone is named
        return (("dam_max_usd", f"Highest hourly day-ahead price of {lab}", "USD {} per MWh", 2) if dam else
                ("rtm_max_usd", f"Highest 15-minute real-time price of {lab}", "USD {} per MWh", 2))
    if meta.get("lowest"):      # session 23087: the lowest, as the highest
        return (("dam_min_usd", f"Lowest hourly day-ahead price of {lab}", "USD {} per MWh", 2) if dam else
                ("rtm_min_usd", f"Lowest 15-minute real-time price of {lab}", "USD {} per MWh", 2))
    if meta["lead"] == "both":
        raise NoData("the question does not say which figure to set side by side: the day-ahead mean, the real-time mean or the gap between them")
    return {"dam": ("dam_mean_usd", f"Mean day-ahead price over {lab}", "USD {} per MWh", 2),
            "rtm": ("rtm_mean_usd", f"Mean real-time price over {lab}", "USD {} per MWh", 2),
            "gap": ("gap_usd", f"Day-ahead mean less real-time mean over {lab}", "USD {} per MWh", 2)}[meta["lead"]]


# chain 910 (session 23021, the fifth twenty's e07): a price cap is not a level this answer reads
AVOID = tuple(globals().get("AVOID", ())) + ("price cap", "offer cap", " the cap", "ceiling", "scarcity", "ordc")
# chain 910 (session 23061, the seventh thirty's id06): "which grid" sets grids against each other; this answer reads ERCOT's hubs alone
AVOID = AVOID + ("which grid", "what grid", "which market", "what market")


# chain 910 (session 23024): this answer reads one year at a time, so a question that sets one year against another ("in 2025, against
# 2024") is asked once a year and given one card (engine.sides_named, after the entity sides)
YEAR_SIDES = True


# chain 910 (session 23036, the fifth thirty's ga01): "how much cheaper was day-ahead power at the West hub than at the North hub" names a price
# by its comparative; the engine sets the two hubs side by side on the mean the question names (engine.THAN)
MATCH = MATCH[:2] + [tuple(MATCH[2]) + ("cheaper", "dearer", "more expensive", "less expensive", "costlier", "pricier")]


# chain 910 (session 23110, the twelfth thirty's nf05): a load zone is the zone price answer's (q_ercot_zone_price); this answer reads hubs
AVOID = tuple(AVOID) + ("load zone", "load-zone", " zones ")


# chain 910 (session 23111, the twelfth thirty's na02, a battery operator's "On how many days of 2025 did the day-ahead price at ERCOT's South
# hub go above $250/MWh in at least one hour?", refused at the pick for "how many days"): the days are counted when the question names a
# level in dollars, or below zero. A day is a Central prevailing day (the operating day) holding at least one day-ahead hour, or one
# real-time 15-minute interval, past the level; the days of the period held are counted beside. A count of days with no level is refused
CONDITIONS_READ = tuple(CONDITIONS_READ) + (r"how many days", r"number of days")
DAYS_ASKED = re.compile(r"\b(?:on )?how many (?:separate |calendar |operating )?days\b|\bnumber of days\b|\bhow many of the days\b")
_compute_one = compute
_numbers_one = numbers
_card_one = card


def _day(utc):
    return pd.Timestamp(utc).tz_convert(TZ).strftime("%Y-%m-%d")


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_one(in_dir, question)
    meta["days"] = bool(DAYS_ASKED.search((question or "").lower()))
    if meta["days"] and meta.get("above") is None and not meta.get("negative"):
        raise NoData("the question counts days and names no level in USD per MWh; this answer counts the days with a price above a level named in "
                     "dollars, or below zero")
    if meta["days"]:
        for r in rows:
            r["day_central"] = _day(r["interval_start_utc"])
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_one(rows)
    if rows and "day_central" in rows[0]:
        x = rows[0].get("threshold_usd")

        def past(v):
            return v > x if x is not None else v < 0
        d = [r for r in rows if r["market"] == "day-ahead"]
        r_ = [r for r in rows if r["market"] == "real-time"]
        out.update({"days_held": len({r["day_central"] for r in d}),
                    "dam_days_past": len({r["day_central"] for r in d if past(r["usd_mwh"])}),
                    "rtm_days_past": len({r["day_central"] for r in r_ if past(r["usd_mwh"])})})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_one(rows, meta, n)
    if meta.get("days"):
        lvl = (f"above USD {fmt(meta['above'], 0 if float(meta['above']).is_integer() else 2)} per MWh" if meta.get("above") is not None else "below zero")
        hours = n["dam_hours_above"] if meta.get("above") is not None else n["dam_hours_negative"]
        first = (f"In {meta['label']}, the day-ahead price at {meta['words']} was {lvl} in at least one hour on {fmt(n['dam_days_past'], 0)} of the "
                 f"{fmt(n['days_held'], 0)} days held ({fmt(hours, 0)} hours in all), and the real-time price in at least one 15-minute interval on "
                 f"{fmt(n['rtm_days_past'], 0)} day{'' if n['rtm_days_past'] == 1 else 's'}")
        if meta.get("lead") == "rtm":
            first = (f"In {meta['label']}, the real-time price at {meta['words']} was {lvl} in at least one 15-minute interval on "
                     f"{fmt(n['rtm_days_past'], 0)} of the {fmt(n['days_held'], 0)} days held, and the day-ahead price in at least one hour on "
                     f"{fmt(n['dam_days_past'], 0)} day{'' if n['dam_days_past'] == 1 else 's'}")
        out["subtitle"] = first
        out["why"] = ("A day is ERCOT's operating day on Central prevailing time; it is counted when it holds at least one price past the level. "
                      + out["why"])
    return out


PY = PY + '''if "day_central" in d.columns:
    x = float(d["threshold_usd"].dropna().iloc[0]) if "threshold_usd" in d.columns and d["threshold_usd"].notna().any() else None
    past = (d["usd_mwh"] > x) if x is not None else (d["usd_mwh"] < 0)
    print("days_held=%d" % d.loc[d["market"] == "day-ahead", "day_central"].nunique())
    print("dam_days_past=%d" % d.loc[past & (d["market"] == "day-ahead"), "day_central"].nunique())
    print("rtm_days_past=%d" % d.loc[past & (d["market"] == "real-time"), "day_central"].nunique())
'''


# chain 910 (session 23111, the eleventh thirty's ma08 and the same question of na02 in hours): a count of hours below zero or above a level,
# asked of the day-ahead price alone, led with the real-time counts and gave the day-ahead count last. It now leads with the day-ahead count
_card_two = card


def card(rows, meta, n):      # noqa: F811
    out = _card_two(rows, meta, n)
    if meta.get("days") or meta.get("lead") != "dam" or not (meta.get("negative") or meta.get("above") is not None):
        return out
    w, lab = meta["words"], meta["label"]
    if meta.get("negative"):
        lvl, dh, ri, rh, rm = ("below zero", n["dam_hours_negative"], n["rtm_negative_intervals"], n["rtm_hours_any_negative"], n["rtm_hours_mean_negative"])
        it = "below zero"
    else:
        x = fmt(meta["above"], 0 if float(meta["above"]).is_integer() else 2)
        lvl, dh, ri, rh, rm = (f"above USD {x} per MWh", n["dam_hours_above"], n["rtm_intervals_above"], n["rtm_hours_any_above"], n["rtm_hours_mean_above"])
        it = "above it"
    out["subtitle"] = (f"In {lab}, the day-ahead price at {w} was {lvl} in {fmt(dh, 0)} of its {fmt(n['dam_hours'], 0)} hours; the real-time price was "
                       f"{it} in {fmt(ri, 0)} of its {fmt(n['rtm_intervals'], 0)} 15-minute intervals: {fmt(rh, 0)} clock hours held at least one such "
                       f"interval, and in {fmt(rm, 0)} the hour's mean was {it}")
    return out


# chain 910 (session 23123, the thirteenth thirty's oa02, a battery operator's "In 2025, how many hours at ERCOT's South hub had a real-time
# price below zero while the day-ahead price for that hour was above $20/MWh?", given the year's hours below zero with the day-ahead
# condition left out). Real time below zero joined to the same hour's day-ahead price above a level ("while", "when", "and", "with", "as",
# "but", "yet", in either order) is counted as joined: the clock hours whose day-ahead price was above the level and whose real-time mean was
# below zero, and those holding at least one 15-minute interval below zero. The count leads; the period's sentence follows
JOINT = re.compile(r"real[- ]?time[^.?]{0,60}?(?:below zero|negative|under zero|less than zero)[^.?]{0,30}?\b(?:while|when|whereas|and|with|as|but|yet)\b"
                   r"[^.?]{0,40}?day[- ]?ahead[^.?]{0,40}?\b(?:above|over|more than|higher than|exceed\w*)\s+(?:usd\s*|\$\s*)?(\d[\d,]*(?:\.\d+)?)|"
                   r"day[- ]?ahead[^.?]{0,40}?\b(?:above|over|more than|higher than|exceed\w*)\s+(?:usd\s*|\$\s*)?(\d[\d,]*(?:\.\d+)?)[^.?]{0,40}?"
                   r"\b(?:while|when|whereas|and|with|as|but|yet)\b[^.?]{0,40}?real[- ]?time[^.?]{0,60}?(?:below zero|negative|under zero|less than zero)")
_compute_123 = compute
_numbers_123 = numbers
_card_123 = card


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_123(in_dir, question)
    m = JOINT.search((question or "").lower())
    if m:
        x = float((m.group(1) or m.group(2)).replace(",", ""))
        for r in rows:
            r["joint_dam_above_usd"] = x
        meta["joint"] = x
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_123(rows)
    if rows and rows[0].get("joint_dam_above_usd") is not None:
        x = rows[0]["joint_dam_above_usd"]
        dam_above = {r["interval_start_utc"][:13] for r in rows if r["market"] == "day-ahead" and r["usd_mwh"] > x}
        r_ = [r for r in rows if r["market"] == "real-time"]
        means = hour_means(r_)
        out.update({"joint_dam_above_usd": x, "joint_dam_hours_above": len(dam_above),
                    "joint_hours_mean_negative": sum(1 for h in dam_above if means.get(h, 0) < 0),
                    "joint_hours_any_negative": len({r["interval_start_utc"][:13] for r in r_ if r["usd_mwh"] < 0} & dam_above)})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_123(rows, meta, n)
    if meta.get("joint") is None or "joint_hours_mean_negative" not in n:
        return out
    x = fmt(n["joint_dam_above_usd"], 2)
    lead = (f"In {meta['label']}, at {meta['words']}, the real-time price averaged below zero in {fmt(n['joint_hours_mean_negative'], 0)} clock "
            f"hour{'' if n['joint_hours_mean_negative'] == 1 else 's'} whose day-ahead price was above USD {x} per MWh, and fell below zero in at "
            f"least one 15-minute interval in {fmt(n['joint_hours_any_negative'], 0)}, of the {fmt(n['joint_dam_hours_above'], 0)} hours priced "
            f"above USD {x} day-ahead. ")
    out["subtitle"] = lead + out["subtitle"][0].upper() + out["subtitle"][1:]
    out["why"] += (" Joined hours: an hour counts when its day-ahead price, for the hour beginning at that time, was above the level named and "
                   "its four 15-minute real-time prices averaged below zero (or, the second count, one of them was below zero).")
    return out


PY = PY + '''if "joint_dam_above_usd" in d.columns and d["joint_dam_above_usd"].notna().any():      # session 23123: hours joined across the markets
    x = float(d["joint_dam_above_usd"].dropna().iloc[0])
    h = d["interval_start_utc"].str[:13]
    up = set(h[(d["market"] == "day-ahead") & (d["usd_mwh"] > x)])
    rt = d[d["market"] == "real-time"].assign(h=h)
    m = rt.groupby("h")["usd_mwh"].mean()
    print("joint_dam_hours_above=%d" % len(up))
    print("joint_hours_mean_negative=%d" % sum(1 for k in up if m.get(k, 0) < 0))
    print("joint_hours_any_negative=%d" % len(set(rt.loc[rt["usd_mwh"] < 0, "h"]) & up))
'''


# chain 910 (session 23125, the thirteenth thirty's oe03, a bank power trader's "How did the Houston hub's average day-ahead price in the
# third quarter of 2025 compare with the third quarter of 2024?", given no answer: the Houston hub was not one of this answer's words without
# "ERCOT", and a quarter was not a period it read). "Houston hub" and the hubs' own codes are this answer's words. A quarter or a half of a
# year named with its year (q_spot_price.PART_RE), or a span of months named with its year (research_common.month_span; June to August is the
# summer, read as before), is read as the year is, cut to its months in Central prevailing time; the span must hold 99 percent of its
# day-ahead hours and real-time intervals. One quarter set against another is two such periods side by side (YEAR_SIDES)
from q_spot_price import PART_RE as _PART_RE_125, PARTS as _PARTS_125
from research_common import MONTH_SPAN as _MONTH_SPAN_125, month_span

MATCH = [tuple(MATCH[0]) + ("houston hub", "hb_houston", "hb_north", "hb_south", "hb_west", "hb_busavg", "hb_hubavg")] + list(MATCH[1:])
_compute_125 = compute
_PART_WORDS_125 = {"h1": "first half", "h2": "second half", "q1": "first quarter", "q2": "second quarter", "q3": "third quarter", "q4": "fourth quarter"}


def _span_125(question):
    """(question for the whole year, [months 'YYYY-MM'], words) for a part of a year or a span of months named, or None."""
    low = (question or "").lower()
    if summer_span(question) != question or re.search(r"\bsummers?\b", low):
        return None
    clean = re.sub(r"[^a-z0-9 ]+", " ", low)
    parts = list(_PART_RE_125.finditer(clean))
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", clean)))
    if parts:
        if len(parts) > 1:
            raise NoData("the question names more than one part of a year; this answer reads one period")
        m = parts[0]
        y = m.group(2) or (years[0] if len(years) == 1 else None)
        if not y:
            raise NoData(f"the question names the {m.group(1)} without one year it belongs to; this answer reads a part of a year it can date")
        a, b = _PARTS_125[m.group(1)]
        words = f"the {_PART_WORDS_125.get(m.group(1), m.group(1))} of {y}"
        rest = re.sub(r"\b(?:" + "|".join(sorted(_PARTS_125, key=len, reverse=True)) + r")\b(?: of(?: the year)?)?(?: (?:19|20)\d\d)?",
                      f" in {y} ", question, count=1, flags=re.IGNORECASE)
        return rest, [f"{y}-{k:02d}" for k in range(a, b + 1)], words
    span = month_span(question)
    if span:
        first, last, months, words = span
        if first[:4] != last[:4]:
            raise NoData(f"the question names a span of months across two years ({words}); this answer reads months of one year")
        rest = _MONTH_SPAN_125.sub(f" in {first[:4]} ", question, count=1)
        return rest, list(months), words
    return None


def compute(in_dir=None, question=None):      # noqa: F811
    sp = _span_125(question)
    if sp is None:
        return _compute_125(in_dir, question)
    rest, months, words = sp
    try:
        rows, meta = _compute_125(in_dir, rest)
    except NoData:
        # the year is not over or not whole in the table: each month of the span is read alone (one read of the table a month), its rows
        # joined; a month not over or not whole is refused by name as a month is
        rows, meta = [], None
        y = months[0][:4]
        for m in months:
            mrows, mmeta = _compute_125(in_dir, re.sub(rf"\bin {y}\b", f"in {pd.Timestamp(m + '-01').strftime('%B')} {y}", rest, count=1))
            rows += mrows
            meta = meta or mmeta
    a = pd.Timestamp(months[0] + "-01").tz_localize(TZ)
    b = pd.Timestamp((pd.Period(months[-1], "M") + 1).start_time).tz_localize(TZ)
    hours = int((b - a) / pd.Timedelta(hours=1))

    def local(u):
        return pd.Timestamp(u).tz_convert(TZ)
    rows = [r for r in rows if a <= local(r["interval_start_utc"]) < b]
    nd = sum(1 for r in rows if r["market"] == "day-ahead")
    nr = sum(1 for r in rows if r["market"] == "real-time")
    if nd < 0.99 * hours or nr < 0.99 * hours * 4:
        raise NoData(f"the table holds {nd:,} day-ahead hours and {nr:,} real-time intervals of the {hours:,} hours of {words}, under 99 percent")
    names = [pd.Timestamp(m + "-01").strftime("%B") for m in months]
    said = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
    label = words if words.startswith("the ") else words
    meta.update({"label": label, "kind": f"the months named, {said} {months[0][:4]}", "is_month": False,
                 "asks": meta["asks"].replace(f"over {meta['label']}", f"over {label}")})
    return rows, meta


# chain 910 (session 23126, the thirteenth thirty's of04, a data center developer's "Across July and August 2025, what was the average
# day-ahead price at ERCOT's West hub between 2 p.m. and 7 p.m. Central?", given no answer: clock words were in AVOID). A daily window
# between two whole clock hours, read as the flat-load answer reads one (q_flat_load_dollars_tons._window), keeps the day-ahead hours and
# real-time intervals that start inside it, in Central prevailing time (the clock ERCOT keeps); the window must hold 99 percent of its hours
# over the period. Its words are taken out of the question before the period is read. Clock words with no window of two clock hours are
# refused by name (_window); "hour of the day" questions stay the hour answer's (q_ercot_hub_hour)
from q_flat_load_dollars_tons import _window as _window_126, _CLOCK as _CLOCK_126

AVOID = tuple(a for a in AVOID if a not in (" am ", " pm ", "pm ", " a m ", " p m ", "noon", "midnight"))
_C126 = _CLOCK_126.pattern.replace("(?<![a-z0-9:.])", "(?<![A-Za-z0-9:.])")
WINDOW_WORDS = re.compile(rf"(?:\b(?:between|from)\s+)?(?:{_C126})\s*(?:to|until|till|through|and|-)\s*(?:{_C126})"
                          r"(?:\s+(?:central|ct|cpt|cst|cdt)(?: prevailing)?(?: time)?)?(?:,?\s+(?:each|every) day)?", re.IGNORECASE)
_compute_126 = compute
_card_126 = card


def compute(in_dir=None, question=None):      # noqa: F811
    w = _window_126(question)
    if not w:
        return _compute_126(in_dir, question)
    rest = WINDOW_WORDS.sub(" ", question, count=1)
    rows, meta = _compute_126(in_dir, rest)
    rows = [r for r in rows if pd.Timestamp(r["interval_start_utc"]).tz_convert(TZ).hour in w["hours"]]
    days = {pd.Timestamp(r["interval_start_utc"]).tz_convert(TZ).date() for r in rows if r["market"] == "day-ahead"}
    nd = sum(1 for r in rows if r["market"] == "day-ahead")
    nr = sum(1 for r in rows if r["market"] == "real-time")
    if not days:
        raise NoData(f"no day-ahead hour {w['words']} is held for {meta['label']}")
    first, last = min(days), max(days)
    need = ((last - first).days + 1) * len(w["hours"])
    if nd < 0.99 * need or nr < 0.99 * need * 4:
        raise NoData(f"{meta['label']} holds {nd:,} day-ahead hours and {nr:,} real-time intervals {w['words']}, of {need:,} hours, under 99 "
                     "percent")
    meta.update({"window": w["words"], "window_hours": len(w["hours"]),
                 "asks": meta["asks"].replace(f"over {meta['label']}", f"{w['words']} Central each day, over {meta['label']}")})
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_126(rows, meta, n)
    if not meta.get("window"):
        return out
    lab = meta["label"]
    out["subtitle"] = out["subtitle"].replace(f" over {lab}", f" {meta['window']} each day, Central prevailing time, over {lab}", 1)
    out["why"] += (f" Only the day-ahead hours and real-time intervals that start {meta['window']}, Central prevailing time, are read: "
                   f"{fmt(meta['window_hours'], 0)} hours a day.")
    return out


# chain 910 (session 23134, the thirteenth thirty's oa04, a battery operator's "In which month of 2025 did the Houston hub's daily average
# real-time price swing most between its highest and lowest day?", given no answer: "which month" was this answer's AVOID, and "daily" its
# refusal). The months of the period asked are ranked: by the swing between their highest and lowest daily mean (the widest leads, or the
# narrowest when that is asked), or by their mean (the highest and the lowest). A day's mean is the plain mean of its intervals (real-time
# 15-minute, day-ahead hourly) over ERCOT's operating day on Central prevailing time, counted when 99 percent of its intervals are held; a
# month is ranked when every one of its days is; a tie goes to the earlier month. The market asked leads and the other follows. The words
# of the month asked are taken out of the question the earlier reads see, so "daily" does not refuse it; a year (or a summer) must be named
import calendar  # noqa: E402

MONTH_ASKED = re.compile(r"\b(?:in )?(?:which|what) months?\b|\b(?:dearest|cheapest|costliest|priciest|highest|lowest|most expensive|"
                         r"least expensive|most volatile|calmest|widest|narrowest) months?\b")
SWING = re.compile(r"\bswing\w*\b|\bswung\b|\bvolatil\w*\b|\brange\b|\b(?:gap|spread|difference) between (?:its |the )?(?:highest|dearest|top) "
                   r"and (?:its |the )?(?:lowest|cheapest|bottom) days?\b|\bbetween (?:its |the )?(?:highest|dearest) and (?:its |the )?"
                   r"(?:lowest|cheapest) days?\b")
NARROW = re.compile(r"\b(?:least|narrowest|smallest|calmest|fewest)\b")
LOW_134 = re.compile(r"\b(?:lowest|cheapest|least expensive|least)\b")
AVOID = tuple(a for a in AVOID if a not in ("which month", "what month"))
_compute_134 = compute
_numbers_134 = numbers
_card_134 = card


def _strip_134(question):
    q = question or ""
    for p in (MONTH_ASKED.pattern, SWING.pattern, r"\bdaily\b"):
        q = re.sub(p, " ", q, flags=re.I)
    return re.sub(r"\s+", " ", q).strip()


def compute(in_dir=None, question=None):      # noqa: F811
    ql = (question or "").lower()
    if not MONTH_ASKED.search(ql):
        return _compute_134(in_dir, question)
    if named_month(question):
        raise NoData("the question names a month and asks which month; this answer ranks the months of a year named")
    swing = bool(SWING.search(ql))
    rows, meta = _compute_134(in_dir, _strip_134(question))
    if meta.get("is_month"):
        raise NoData("the question asks which month and names no year; this answer ranks the months of a year named (or of a summer)")
    for r in rows:
        r["day_local"] = pd.Timestamp(r["interval_start_utc"]).tz_convert(TZ).strftime("%Y-%m-%d")
    meta["month_rank"] = {"measure": "swing" if swing else "mean",
                          "end": ("min" if NARROW.search(SWING.sub(" ", ql)) else "max") if swing else ("min" if LOW_134.search(ql) and not
                                                                                       re.search(r"\b(?:highest|dearest|costliest|priciest|most expensive)\b", ql)
                                                                                       else "max")}
    return rows, meta


def _hours_134(day):
    a = pd.Timestamp(day).tz_localize(TZ)
    return (pd.Timestamp(day) + pd.Timedelta(days=1)).tz_localize(TZ).tz_convert("UTC") - a.tz_convert("UTC")


def numbers(rows):      # noqa: F811
    out = _numbers_134(rows)
    if not rows or "day_local" not in rows[0]:
        return out
    for mk, tag, per in (("day-ahead", "dam", 1), ("real-time", "rtm", 4)):
        by, msum = {}, {}
        for r in rows:
            if r["market"] != mk:
                continue
            s, c = by.get(r["day_local"], (0.0, 0))
            by[r["day_local"]] = (s + r["usd_mwh"], c + 1)
            s, c = msum.get(r["day_local"][:7], (0.0, 0))
            msum[r["day_local"][:7]] = (s + r["usd_mwh"], c + 1)
        held = {d: s / c for d, (s, c) in by.items() if c >= 0.99 * _hours_134(d) / pd.Timedelta(hours=1) * per}
        months = {}
        for d, v in held.items():
            months.setdefault(d[:7], {})[d] = v
        ranked = sorted(m for m in months if len(months[m]) == calendar.monthrange(int(m[:4]), int(m[5:]))[1])
        if not ranked:
            continue
        swing = {m: max(months[m].values()) - min(months[m].values()) for m in ranked}
        mean = {m: msum[m][0] / msum[m][1] for m in ranked}
        out[f"{tag}_months_ranked"] = len(ranked)
        for end, key in (("widest", lambda m: (-round(swing[m], 6), m)), ("narrowest", lambda m: (round(swing[m], 6), m))):
            m = min(ranked, key=key)
            hi = min(months[m], key=lambda d: (-months[m][d], d))
            lo = min(months[m], key=lambda d: (months[m][d], d))
            out.update({f"{tag}_swing_{end}_month": m, f"{tag}_swing_{end}_usd": round(swing[m], 6), f"{tag}_swing_{end}_high_day": hi,
                        f"{tag}_swing_{end}_high_usd": round(months[m][hi], 6), f"{tag}_swing_{end}_low_day": lo,
                        f"{tag}_swing_{end}_low_usd": round(months[m][lo], 6)})
        hi_m = min(ranked, key=lambda m: (-round(mean[m], 6), m))
        lo_m = min(ranked, key=lambda m: (round(mean[m], 6), m))
        out.update({f"{tag}_month_mean_max": hi_m, f"{tag}_month_mean_max_usd": round(mean[hi_m], 6),
                    f"{tag}_month_mean_min": lo_m, f"{tag}_month_mean_min_usd": round(mean[lo_m], 6)})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_134(rows, meta, n)
    mr = meta.get("month_rank")
    if not mr:
        return out
    first = ["rtm", "dam"] if meta.get("lead") == "rtm" else ["dam", "rtm"]
    names = {"rtm": "real-time", "dam": "day-ahead"}

    def mon(m):
        return pd.Timestamp(m + "-01").strftime("%B %Y")

    def day(d):
        return pd.Timestamp(d).strftime("%d %B").lstrip("0")
    parts = []
    for i, tag in enumerate(first):
        if f"{tag}_months_ranked" not in n:
            parts.append(f"no month of the {names[tag]} price has every day held")
            continue
        if mr["measure"] == "swing":
            end = "widest" if mr["end"] == "max" else "narrowest"
            k = f"{tag}_swing_{end}"
            if i == 0:
                parts.append(f"In {meta['label']}, the month in which the daily mean {names[tag]} price at {meta['words']} swung "
                             f"{'most' if end == 'widest' else 'least'} between its highest and lowest day was {mon(n[k + '_month'])}: from "
                             f"USD {fmt(n[k + '_low_usd'], 2)} per MWh on {day(n[k + '_low_day'])} to USD {fmt(n[k + '_high_usd'], 2)} on "
                             f"{day(n[k + '_high_day'])}, USD {fmt(n[k + '_usd'], 2)} apart ({fmt(n[tag + '_months_ranked'], 0)} months ranked)")
            else:
                parts.append(f"the {names[tag]} price's {end} month was {mon(n[k + '_month'])}, USD {fmt(n[k + '_usd'], 2)} apart")
        else:
            a, b = ("max", "min") if mr["end"] == "max" else ("min", "max")
            w = {"max": "highest", "min": "lowest"}
            if i == 0:
                parts.append(f"In {meta['label']}, the month with the {w[a]} mean {names[tag]} price at {meta['words']} was "
                             f"{mon(n[f'{tag}_month_mean_{a}'])}, USD {fmt(n[f'{tag}_month_mean_{a}_usd'], 2)} per MWh, and the {w[b]} "
                             f"{mon(n[f'{tag}_month_mean_{b}'])}, USD {fmt(n[f'{tag}_month_mean_{b}_usd'], 2)} ({fmt(n[tag + '_months_ranked'], 0)} "
                             "months ranked)")
            else:
                parts.append(f"for the {names[tag]} price, {mon(n[f'{tag}_month_mean_{a}'])} ({w[a]}, USD "
                             f"{fmt(n[f'{tag}_month_mean_{a}_usd'], 2)}) and {mon(n[f'{tag}_month_mean_{b}'])} ({w[b]}, USD "
                             f"{fmt(n[f'{tag}_month_mean_{b}_usd'], 2)})")
    out["subtitle"] = "; ".join(parts) + ". " + out["subtitle"]
    out["why"] += (" A day's mean is the plain mean of its intervals (real-time 15-minute, day-ahead hourly) over ERCOT's operating day on Central "
                   "prevailing time, counted when 99 percent of its intervals are held; a month is ranked when every one of its days is, and a "
                   "month's mean is of its intervals; a tie goes to the earlier month.")
    return out


PY = PY + '''if "day_local" in d.columns:      # session 23134: the months ranked by the swing of their daily means, and by their mean
    import calendar
    for mk, tag, per in (("day-ahead", "dam", 1), ("real-time", "rtm", 4)):
        p = d[d["market"] == mk]
        g = p.groupby("day_local")["usd_mwh"].agg(["mean", "count"])
        need = pd.Series([((pd.Timestamp(x) + pd.Timedelta(days=1)).tz_localize("America/Chicago") - pd.Timestamp(x).tz_localize("America/Chicago"))
                          / pd.Timedelta(hours=1) * per for x in g.index], index=g.index)
        g = g[g["count"] >= 0.99 * need]
        g["month"] = g.index.str[:7]
        full = g.groupby("month")["mean"].agg(["max", "min", "count"])
        full = full[[c == calendar.monthrange(int(m[:4]), int(m[5:]))[1] for m, c in zip(full.index, full["count"])]]
        if not len(full):
            continue
        sw = full["max"] - full["min"]
        mm = p.assign(month=p["day_local"].str[:7]).groupby("month")["usd_mwh"].mean().loc[full.index]
        print("%s_months_ranked=%d" % (tag, len(full)))
        print("%s_swing_widest_usd=%.6f" % (tag, sw.max()))
        print("%s_swing_narrowest_usd=%.6f" % (tag, sw.min()))
        print("%s_month_mean_max_usd=%.6f" % (tag, mm.max()))
        print("%s_month_mean_min_usd=%.6f" % (tag, mm.min()))
'''


# chain 910 (session 23141, the fourteenth thirty's pa01, a battery operator's "On how many days of 2025 did the real-time price at ERCOT's hub
# average swing more than $200/MWh between the day's highest and lowest 15-minute interval?", given the days with an interval above $200).
# A count of days whose swing within the day passed a level in dollars is read: each day's highest price less its lowest, over ERCOT's
# operating day on Central prevailing time (real-time 15-minute intervals, day-ahead hours), on the days with 99 percent of their intervals
# held; the widest day is named. The market asked leads. A swing within the day asked with no level is refused by name
DAY_SWING = re.compile(r"\b(?:swing\w*|swung|spread|range|gap|difference)\b")
INTRADAY = re.compile(r"\b(?:the|each|a|that) day'?s (?:highest|dearest|top|maximum|max|peak)\b|\bwithin (?:the|a|each|one) day\b|\bintra-?day\b|"
                      r"\b(?:highest|dearest|top) and (?:lowest|cheapest|bottom) (?:15-minute |five-minute )?(?:intervals?|hours?|prices?) "
                      r"(?:of|in) (?:the|each|a|that) day\b")
_compute_141 = compute
_numbers_141 = numbers
_card_141 = card


def compute(in_dir=None, question=None):      # noqa: F811
    ql = (question or "").lower()
    try:
        rows, meta = _compute_141(in_dir, question)
    except NoData as e:
        if "names no level in USD per MWh" in str(e) and DAY_SWING.search(ql) and INTRADAY.search(ql):
            raise NoData("the question counts the days whose price swung within the day and names no swing in USD per MWh; this answer counts "
                         "the days whose highest price less their lowest passed a level named in dollars") from e
        raise
    if meta.get("days") and DAY_SWING.search(ql) and INTRADAY.search(ql):
        if meta.get("above") is None:
            raise NoData("the question counts the days whose price swung within the day and names no swing in USD per MWh; this answer counts "
                         "the days whose highest price less their lowest passed a level named in dollars")
        for r in rows:
            r["day_swing"] = True
        meta["day_swing"] = True
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_141(rows)
    if not rows or "day_swing" not in rows[0]:
        return out
    x = rows[0]["threshold_usd"]
    for mk, tag, per in (("day-ahead", "dam", 1), ("real-time", "rtm", 4)):
        by = {}
        for r in rows:
            if r["market"] == mk:
                by.setdefault(r["day_central"], []).append(r["usd_mwh"])
        held = {d: max(v) - min(v) for d, v in by.items() if len(v) >= 0.99 * _hours_134(d) / pd.Timedelta(hours=1) * per}
        if not held:
            continue
        w = min(held, key=lambda d: (-round(held[d], 6), d))
        out.update({f"{tag}_swing_days_held": len(held), f"{tag}_swing_days_past": sum(1 for v in held.values() if v > x),
                    f"{tag}_swing_widest_day": w, f"{tag}_swing_widest_usd": round(held[w], 6),
                    f"{tag}_swing_mean_usd": round(sum(held.values()) / len(held), 6)})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_141(rows, meta, n)
    if not meta.get("day_swing"):
        return out
    lvl = f"more than USD {fmt(meta['above'], 0 if float(meta['above']).is_integer() else 2)} per MWh"
    unit = {"rtm": "15-minute interval", "dam": "hour"}
    names = {"rtm": "real-time", "dam": "day-ahead"}
    first = ["rtm", "dam"] if meta.get("lead") == "rtm" else ["dam", "rtm"]
    parts = []
    for i, tag in enumerate(first):
        if f"{tag}_swing_days_held" not in n:
            parts.append(f"no day of the {names[tag]} price is held whole")
            continue
        wd = pd.Timestamp(n[f"{tag}_swing_widest_day"]).strftime("%d %B").lstrip("0")
        if i == 0:
            parts.append(f"In {meta['label']}, the {names[tag]} price at {meta['words']} swung {lvl} between the day's highest and lowest "
                         f"{unit[tag]} on {fmt(n[f'{tag}_swing_days_past'], 0)} of the {fmt(n[f'{tag}_swing_days_held'], 0)} days held (widest "
                         f"{wd}, USD {fmt(n[f'{tag}_swing_widest_usd'], 2)}; USD {fmt(n[f'{tag}_swing_mean_usd'], 2)} on an average day)")
        else:
            k = n[f"{tag}_swing_days_past"]
            parts.append(f"the {names[tag]} price, between its highest and lowest {unit[tag]}, on {fmt(k, 0)} day{'' if k == 1 else 's'} "
                         f"(widest {wd}, USD {fmt(n[f'{tag}_swing_widest_usd'], 2)})")
    out["subtitle"] = "; ".join(parts)
    out["why"] = ("A day's swing is its highest price less its lowest, over ERCOT's operating day on Central prevailing time (real-time "
                  "15-minute intervals, day-ahead hours), on the days with 99 percent of their intervals held; a day is counted when its swing "
                  "is above the level. " + out["why"].replace("A day is ERCOT's operating day on Central prevailing time; it is counted when "
                                                                    "it holds at least one price past the level. ", ""))
    return out


PY = PY + '''if "day_swing" in d.columns:      # session 23141: the days whose swing within the day passed the level
    x = float(d["threshold_usd"].dropna().iloc[0])
    for mk, tag, per in (("day-ahead", "dam", 1), ("real-time", "rtm", 4)):
        p = d[d["market"] == mk]
        g = p.groupby("day_central")["usd_mwh"].agg(["max", "min", "count"])
        need = pd.Series([((pd.Timestamp(i) + pd.Timedelta(days=1)).tz_localize("America/Chicago") - pd.Timestamp(i).tz_localize("America/Chicago"))
                          / pd.Timedelta(hours=1) * per for i in g.index], index=g.index)
        g = g[g["count"] >= 0.99 * need]
        if not len(g):
            continue
        s = (g["max"] - g["min"]).round(6)
        print("%s_swing_days_held=%d" % (tag, len(s)))
        print("%s_swing_days_past=%d" % (tag, (s > x).sum()))
        w = s[s == s.max()].index.min()
        print("%s_swing_widest_day=%s" % (tag, w))
        print("%s_swing_widest_usd=%.4f" % (tag, s.max()))
        print("%s_swing_mean_usd=%.4f" % (tag, s.mean()))
'''


# chain 910 (session 23143, the fourteenth thirty's pa03, a data center developer's "From 6 p.m. to 9 p.m. Central in September 2025, what did
# real-time power average at ERCOT's South hub, and how many tons of CO2 per MWh did the grid emit on average in those hours?", given the
# price without the CO2). When the question asks for CO2 or emissions, the grid's average CO2 rate over the same day-ahead hours is given
# beside the price: ERCOT's balancing authority in EIA-930 (carbon_intensity_hourly, intensity_demand, kg per MWh), the rate the flat-load
# answer reads, each hour once (the plain mean, not weighted by demand), in tonnes per MWh and kilograms. It is given when the rate is held in
# 95 percent of the hours read (the flat-load answer's floor); under it, the count is said and no rate is given. No missing hour is filled
from q_flat_load_dollars_tons import _rate_rows as _rate_rows_143, CI_TABLE as _CI_143, FLOOR as _FLOOR_143      # noqa: E402

CO2_ASKED = re.compile(r"\bco2\b|\bco₂\b|\bemit\w*|\bemission\w*|\bemitted\b")
COVERS = set(COVERS) | {"emission"}      # the engine's measure check: emissions asked beside the price are given (compute)
_compute_143 = compute
_numbers_143 = numbers
_card_143 = card


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_143(in_dir, question)
    if not CO2_ASKED.search((question or "").lower()):
        return rows, meta
    hrs = sorted({pd.Timestamp(r["interval_start_utc"]) for r in rows if r["market"] == "day-ahead"})
    if not hrs:
        return rows, meta
    z = "%Y-%m-%dT%H:%M:%SZ"
    ci = _rate_rows_143("ERCOT", in_dir, hrs[0].strftime(z), (hrs[-1] + pd.Timedelta(hours=1)).strftime(z))
    rate = {pd.Timestamp(t): float(v) for t, v in zip(ci["ts_utc"], ci["value"])}
    for r in rows:
        r["co2_kg_mwh"] = rate.get(pd.Timestamp(r["interval_start_utc"])) if r["market"] == "day-ahead" else None
    meta["co2"] = True
    meta["tables"] = list(meta.get("tables") or []) + [table_line(_CI_143, in_dir)]
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_143(rows)
    if not rows or "co2_kg_mwh" not in rows[0]:
        return out
    d = [r for r in rows if r["market"] == "day-ahead"]
    held = [r["co2_kg_mwh"] for r in d if r["co2_kg_mwh"] is not None]
    out.update({"co2_hours": len(d), "co2_hours_held": len(held)})
    if held and len(held) >= _FLOOR_143 * len(d):
        out["co2_kg_mwh_mean"] = round(sum(held) / len(held), 6)
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_143(rows, meta, n)
    if not meta.get("co2"):
        return out
    h, k = n["co2_hours"], n["co2_hours_held"]
    if "co2_kg_mwh_mean" in n:
        kg = n["co2_kg_mwh_mean"]
        out["subtitle"] += (f". In those hours ERCOT's grid emitted {fmt(kg / 1000, 2)} tonnes of CO2 per MWh on average ({fmt(kg, 0)} kg, the plain "
                            f"mean of the {fmt(k, 0)} hours whose rate is held, of {fmt(h, 0)})")
        out["why"] += (" The CO2 rate is EIA-930's CO2 of the electricity consumed over demand for ERCOT's balancing authority "
                       "(carbon_intensity_hourly, intensity_demand), in the same day-ahead hours as the price, each hour once, not weighted by "
                       "demand; it is the grid's average, not the marginal plant's, and a load added in those hours would not change emissions by it.")
    else:
        out["subtitle"] += (f". The CO2 rate is not given: ERCOT's hourly rate is held in {fmt(k, 0)} of the {fmt(h, 0)} hours read, under the 95 "
                            "percent this answer needs, and no missing hour is filled")
    return out


PY = PY + '''if "co2_kg_mwh" in d.columns:      # session 23143: the grid's average CO2 rate in the same day-ahead hours
    c = d.loc[d["market"] == "day-ahead", "co2_kg_mwh"]
    print("co2_hours=%d" % len(c))
    print("co2_hours_held=%d" % c.notna().sum())
    if c.notna().sum() >= 0.95 * len(c) and c.notna().any():
        print("co2_kg_mwh_mean=%.6f" % c.mean())
'''


# chain 910 (session 23146, the fourteenth thirty's pb03, a solar developer's "Weighting each day-ahead hour by ERCOT's solar output, what price
# did solar capture at the West hub in 2025, against the plain average?", refused for "each day", read in "each day-ahead hour"). A price
# weighted by ERCOT's solar or wind output is read: each day-ahead hour's price (and each real-time interval's) times ERCOT's system-wide
# output in that hour (ercot_wind_solar_output_hourly, ERCOT PG7-126-M, hour starts in UTC), summed and over the output summed, beside the
# plain mean of the same hours. The output must be held in 99 percent of the period's hours. The weight is ERCOT's whole fleet, not a plant at
# the hub, and the figure is not what any plant was paid (curtailment, location and contracts are not in it)
WEIGHTED = re.compile(r"\bweight\w*|\bcaptur\w*|\b(?:solar|wind)[- ]weighted\b")
WEIGHT_FUEL = re.compile(r"\b(solar|wind)\b")
OUTPUT_TABLE = "ercot_wind_solar_output_hourly"
_compute_146 = compute
_numbers_146 = numbers
_card_146 = card


def compute(in_dir=None, question=None):      # noqa: F811
    ql = (question or "").lower()
    fuels = set(WEIGHT_FUEL.findall(ql))
    if not (WEIGHTED.search(ql) and fuels):
        return _compute_146(in_dir, question)
    if len(fuels) > 1:
        raise NoData("the question names solar and wind; this answer weights the price by one fleet's output at a time")
    fuel = fuels.pop()
    rows, meta = _compute_146(in_dir, question)
    var = f"{fuel}_generation_mw"
    hrs = sorted({pd.Timestamp(r["interval_start_utc"]).floor("h") for r in rows})
    if not hrs:
        return rows, meta
    z = "%Y-%m-%dT%H:%M:%SZ"
    lo, hi = hrs[0].strftime(z), (hrs[-1] + pd.Timedelta(hours=1)).strftime(z)
    w = read_table(OUTPUT_TABLE, in_dir, usecols=["entity", "variable", "ts_utc", "value", "retrieved_at"],
                   keep=lambda c: (c["entity"] == "ercot:system") & (c["variable"] == var) & (c["ts_utc"] >= lo) & (c["ts_utc"] < hi))
    mw = {pd.Timestamp(t): float(v) for t, v in zip(w["ts_utc"], w["value"])}
    held = sum(1 for h in hrs if h in mw)
    if held < 0.99 * len(hrs):
        raise NoData(f"ERCOT's hourly {fuel} output is held in {held:,} of the {len(hrs):,} hours of {meta['label']} ({OUTPUT_TABLE} holds "
                     f"ERCOT's yearly workbooks, 2023 to 2025), under 99 percent")
    for r in rows:
        r["weight_mw"] = mw.get(pd.Timestamp(r["interval_start_utc"]).floor("h"))
    meta.update({"weight": fuel, "tables": list(meta.get("tables") or []) + [table_line(OUTPUT_TABLE, in_dir)]})
    return rows, meta


def numbers(rows):      # noqa: F811
    out = _numbers_146(rows)
    if not rows or "weight_mw" not in rows[0]:
        return out
    for mk, tag in (("day-ahead", "dam"), ("real-time", "rtm")):
        p = [(r["usd_mwh"], r["weight_mw"]) for r in rows if r["market"] == mk and r["weight_mw"] is not None]
        if not p:
            continue
        sw = sum(x for _, x in p)
        out.update({f"{tag}_weighted_usd": round(sum(v * x for v, x in p) / sw, 6) if sw else None,
                    f"{tag}_weighted_plain_usd": round(sum(v for v, _ in p) / len(p), 6), f"{tag}_weighted_count": len(p)})
    return out


def card(rows, meta, n):      # noqa: F811
    out = _card_146(rows, meta, n)
    fuel = meta.get("weight")
    if not fuel:
        return out
    names = {"dam": ("day-ahead", "hours"), "rtm": ("real-time", "15-minute intervals")}
    order = ["rtm", "dam"] if meta.get("lead") == "rtm" else ["dam", "rtm"]
    parts = []
    for i, tag in enumerate(order):
        if n.get(f"{tag}_weighted_usd") is None:
            continue
        wv, pv = n[f"{tag}_weighted_usd"], n[f"{tag}_weighted_plain_usd"]
        ratio = wv / pv * 100 if pv else None
        if i == 0:
            parts.append(f"Weighted by ERCOT's {fuel} output in each hour, the {names[tag][0]} price at {meta['words']} over {meta['label']} was USD "
                         f"{fmt(wv, 2)} per MWh, against a plain average of USD {fmt(pv, 2)} over the same {fmt(n[f'{tag}_weighted_count'], 0)} "
                         f"{names[tag][1]}" + (f": {fuel}'s hours captured {fmt(ratio, 1)}% of the average" if ratio is not None else ""))
        else:
            parts.append(f"the {names[tag][0]} price, weighted the same way, USD {fmt(wv, 2)} against USD {fmt(pv, 2)}")
    out["subtitle"] = "; ".join(parts)
    out["why"] = (f"Each price is weighted by ERCOT's system-wide {fuel} output in its hour (ERCOT PG7-126-M, Hourly Aggregated Wind and Solar "
                  f"Output, {OUTPUT_TABLE}, {fuel}_generation_mw, MW, hour starts in UTC; a real-time interval takes its hour's output): the sum "
                  f"of price times MW over the sum of MW. The plain average is the unweighted mean of the same hours. The weight is ERCOT's whole "
                  f"{fuel} fleet, not a plant at the hub, and the figure is not what any plant was paid: curtailment, a plant's location and its "
                  "contracts are not in it. " + out["why"])
    return out


PY = PY + '''if "weight_mw" in d.columns:      # session 23146: the price weighted by ERCOT's solar or wind output in each hour
    for mk, tag in (("day-ahead", "dam"), ("real-time", "rtm")):
        p = d[(d["market"] == mk) & d["weight_mw"].notna()]
        if len(p):
            print("%s_weighted_usd=%.6f" % (tag, (p["usd_mwh"] * p["weight_mw"]).sum() / p["weight_mw"].sum()))
            print("%s_weighted_plain_usd=%.6f" % (tag, p["usd_mwh"].mean()))
            print("%s_weighted_count=%d" % (tag, len(p)))
'''


# chain 910 (session 23150, the fourteenth thirty's pe01, a trader's "What was ERCOT North's average day-ahead on-peak price, weekdays from
# 7 a.m. to 10 p.m. Central, in the fourth quarter of 2025?", refused for asking on-peak). Weekdays (Monday to Friday) or weekends (Saturday
# and Sunday), named, keep the day-ahead hours and real-time intervals of those days on Central prevailing time, with the clock window, if
# one is named, read as before (session 23126); the days kept must hold 99 percent of their hours. On-peak is read only as the question
# defines it, with its days and its clock hours both named; on-peak with either missing, and off-peak, are refused by name, because the
# tables hold no definition of their own. A weekday holiday is a weekday here, and the card says so
DOW_WORDS = re.compile(r"\b(?:on |only on |on the )?(?:weekdays?|weekends?|week-?days?|week-?ends?|business days|working days|"
                       r"mondays? (?:to|through|thru|-) fridays?|saturdays? and sundays?)(?: only)?\b,?", re.IGNORECASE)
ONPEAK = re.compile(r"\bon[- ]?peak\b", re.IGNORECASE)
OFFPEAK = re.compile(r"\boff[- ]?peak\b", re.IGNORECASE)
# on-peak passes the engine's list only beside weekdays or weekends named (test 15806 keeps "on-peak hours" alone refused there)
CONDITIONS_READ = tuple(CONDITIONS_READ) + (r"\bweekdays?\b", r"\bweekends?\b", r"\bbusiness days\b",
                                            r"\bon[- ]peak\b(?=.*\b(?:weekdays?|weekends?)\b)|\b(?:weekdays?|weekends?)\b.*\bon[- ]peak\b")
_compute_150 = compute
_card_150 = card


def _days_150(question):
    m = DOW_WORDS.search(question or "")
    if not m:
        return None
    t = m.group(0).lower()
    return "weekends" if ("weekend" in t or "week-end" in t or "saturday" in t) else "weekdays"


def compute(in_dir=None, question=None):      # noqa: F811
    q = question or ""
    if OFFPEAK.search(q):
        raise NoData("the question asks for off-peak hours; the tables hold no definition of ERCOT's off-peak, and this answer reads the days and "
                     "clock hours a question names (as \"weekdays from 7 a.m. to 10 p.m. Central\")")
    days = _days_150(q)
    onpeak = bool(ONPEAK.search(q))
    if onpeak and not (days and _window_126(q)):
        raise NoData("the question asks for on-peak and does not name both its days and its clock hours; the tables hold no definition of ERCOT's "
                     "on-peak, and this answer reads on-peak as the question defines it (as \"weekdays from 7 a.m. to 10 p.m. Central\")")
    if not days:
        return _compute_150(in_dir, question)
    q2 = ONPEAK.sub(" ", DOW_WORDS.sub(" ", q, count=1))
    rows, meta = _compute_150(in_dir, q2)
    if meta.get("days") or meta.get("month_rank") or meta.get("day_swing"):
        raise NoData(f"the question names {days} and a figure of days or months; this answer reads {days} for a period's mean prices and counts")
    keep = (0, 1, 2, 3, 4) if days == "weekdays" else (5, 6)
    local = {r["interval_start_utc"]: pd.Timestamp(r["interval_start_utc"]).tz_convert(TZ) for r in rows}
    alld = sorted({local[r["interval_start_utc"]].date() for r in rows if r["market"] == "day-ahead"})
    if not alld:
        raise NoData(f"no day-ahead hour is held for {meta['label']}")
    span = pd.date_range(alld[0], alld[-1], freq="D")
    kept = [d for d in span if d.weekday() in keep]
    rows = [r for r in rows if local[r["interval_start_utc"]].weekday() in keep]
    per = meta.get("window_hours") or 24
    nd = sum(1 for r in rows if r["market"] == "day-ahead")
    nr = sum(1 for r in rows if r["market"] == "real-time")
    need = len(kept) * per      # a change of clock falls on a Sunday: a weekday has its 24 hours
    if not kept or nd < 0.99 * need or nr < 0.99 * need * 4:
        raise NoData(f"{meta['label']} holds {nd:,} day-ahead hours and {nr:,} real-time intervals on its {len(kept)} {days}, of {need:,} hours, under "
                     "99 percent")
    words = "weekdays (Monday to Friday)" if days == "weekdays" else "weekends (Saturday and Sunday)"
    meta.update({"dow": days, "dow_words": words, "dow_days": len(kept), "onpeak": onpeak,
                 "asks": meta["asks"].replace(f"over {meta['label']}", f"on {words}, over {meta['label']}", 1)})
    return rows, meta


def card(rows, meta, n):      # noqa: F811
    out = _card_150(rows, meta, n)
    if not meta.get("dow"):
        return out
    words, lab = meta["dow_words"], meta["label"]
    if meta.get("window") and f" {meta['window']} each day," in out["subtitle"]:
        out["subtitle"] = out["subtitle"].replace(f" {meta['window']} each day,", f" {meta['window']} on {words},", 1)
    else:
        out["subtitle"] = out["subtitle"].replace(f" over {lab}", f" on {words} over {lab}", 1)
    if meta.get("onpeak"):
        out["subtitle"] = out["subtitle"].replace(" day-ahead price at ", " on-peak day-ahead price at ", 1)
    out["why"] += (f" Only {words} on Central prevailing time are read: {fmt(meta['dow_days'], 0)} days of {lab}; a holiday that falls on a "
                   f"{'weekday is a weekday here' if meta['dow'] == 'weekdays' else 'weekday is not read'}." +
                   (" On-peak is read as the question defines it, the days and the clock hours it names; the tables hold no definition of "
                    "their own." if meta.get("onpeak") else ""))
    return out


# chain 910 (session 23168, the fifteenth thirty's qe01, a trader's "In 2025, in how many hours did the day-ahead price at ERCOT's Houston hub
# exceed the West hub's by more than $20/MWh?", refused for naming two hubs). Two of the four hubs named with a margin between them ("exceed
# ... by more than $20", "more than $20 above") are read hour by hour: the day-ahead hours (or, with real-time named, the 15-minute intervals)
# of the year or month named, Central prevailing time, in which the first hub's price less the second's passed the margin; the hours paired
# are those both hubs hold, each hub holding 99 percent of the period's. With the hours above at all, the mean gap, each hub's mean and the
# largest gap. A margin below ("more than $20 below") counts the other way round. "At least" counts a gap equal to the margin
_HUB_WORD_168 = {"HB_NORTH": "north", "HB_HOUSTON": "houston", "HB_SOUTH": "south", "HB_WEST": "west"}
_NUM_168 = r"(?:usd\s*|\$\s*)?(\d[\d,]*(?:\.\d+)?)\s*(?:usd|dollars|\$)?(?:\s*(?:/|per|a)\s*mwh)?"
MARGIN_168 = re.compile(rf"\bby\s+(more than|over|at least|upwards of|no less than)\s+{_NUM_168}|"
                        rf"\b(more than|over|at least|no less than)\s+{_NUM_168}\s+(above|over|higher than|more than|below|under|lower than|less than)\b",
                        re.IGNORECASE)
_compute_168 = compute
_numbers_168 = numbers
_card_168 = card


def _two_hubs_168(question):
    """(first hub, second hub, margin USD, at_least, market) when two hubs and a margin between them are named, else None."""
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9$./ ]+", " ", (question or "").lower())) + " "
    m = MARGIN_168.search(q)
    if not m:
        return None
    pos = sorted((q.find(f" {w} "), h) for h, w in _HUB_WORD_168.items() if f" {w} " in q)
    if len(pos) != 2:
        return None
    word = (m.group(1) or m.group(3)).lower()
    value = float((m.group(2) or m.group(4)).replace(",", ""))
    below = bool(m.group(5)) and m.group(5).lower() in ("below", "under", "lower than", "less than")
    below = below or bool(re.search(r"\b(?:fell|was|were|ran|traded|sat)\s+below\b|\bbelow\b[^.?]{0,40}\bby\b", q)) and not m.group(5)
    a, b = pos[0][1], pos[1][1]
    if below:
        a, b = b, a
    market = "rtm" if re.search(r"\breal[- ]?time\b", q) and not re.search(r"\bday[- ]?ahead\b", q) else "dam"
    if re.search(r"\breal[- ]?time\b", q) and re.search(r"\bday[- ]?ahead\b", q):
        raise NoData("the question names both markets with two hubs; this answer sets two hubs against each other in one market at a time")
    return a, b, value, word in ("at least", "no less than"), market


def compute(in_dir=None, question=None):      # noqa: F811
    two = _two_hubs_168(question)
    if two is None:
        return _compute_168(in_dir, question)
    a, b, margin, at_least, market = two
    q = (question or "").lower()
    month = named_month(question)
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if month:
        start = pd.Timestamp(month + "-01", tz=TZ)
        end, label = start + pd.DateOffset(months=1), start.strftime("%B %Y")
    elif len(years) == 1:
        start, end, label = pd.Timestamp(f"{years[0]}-01-01", tz=TZ), pd.Timestamp(f"{int(years[0]) + 1}-01-01", tz=TZ), years[0]
    else:
        raise NoData("the question sets two hubs against each other and names no single year or month (with its year); this answer reads one")
    var = "spp_dam" if market == "dam" else "spp_rtm"
    step = pd.Timedelta(hours=1) if market == "dam" else pd.Timedelta(minutes=15)
    ents = {f"ercot:{a}", f"ercot:{b}"}
    d = read_table(TABLES[0], in_dir, keep=lambda c: c["entity"].isin(ents) & (c["variable"] == var))
    if d.empty:
        raise NoData(f"no {var} rows of the two hubs named")
    d["t"] = pd.to_datetime(d["ts_utc"], utc=True)
    s_utc, e_utc = start.tz_convert("UTC"), end.tz_convert("UTC")
    if d["t"].max() < e_utc:
        raise NoData(f"{label} is not over in the table (its newest {'hour' if market == 'dam' else 'interval'} held is "
                     f"{d['t'].max().tz_convert(TZ).strftime('%Y-%m-%d %H:%M')} Central)")
    d = d[(d["t"] >= s_utc) & (d["t"] < e_utc)].drop_duplicates(["entity", "t"])
    slots = int((e_utc - s_utc) / step)
    by = {e: g.set_index("t")["value"].astype(float) for e, g in d.groupby("entity")}
    for h in (a, b):
        held = len(by.get(f"ercot:{h}", ()))
        if held < 0.99 * slots:
            raise NoData(f"{HUBS[h][0]} holds {held:,} of the {slots:,} {'day-ahead hours' if market == 'dam' else 'real-time intervals'} of {label}, "
                         "under the 99 percent this answer reads")
    j = pd.concat([by[f"ercot:{a}"].rename("a"), by[f"ercot:{b}"].rename("b")], axis=1, join="inner").sort_index()
    read = d["retrieved_at"].max()
    # the columns the single-hub lines of the reproducing script read are kept, the market named so that those lines read no row
    rows = [{"ts_utc": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "interval_start_utc": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "usd_mwh": va,
             "time_central": t.tz_convert(TZ).strftime("%Y-%m-%d %H:%M"), "market": "two hubs, " + ("day-ahead" if market == "dam" else "real-time"),
             "hub_a": a, "hub_b": b, "hub_a_usd": va, "hub_b_usd": vb, "gap_usd": round(va - vb, 6), "margin_usd": margin, "at_least": int(at_least),
             "slots_period": slots, "table": TABLES[0], "read": read} for t, va, vb in zip(j.index, j["a"], j["b"])]
    what = "day-ahead hours" if market == "dam" else "real-time intervals"
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "two_hubs": (a, b), "margin": margin, "at_least": at_least, "market": market,
                  "label": label, "slots": slots, "what": what,
                  "asks": f"In how many {what} of {label} was the {'day-ahead' if market == 'dam' else 'real-time'} price at {HUBS[a][0]} "
                          f"{'at least' if at_least else 'more than'} USD {fmt(margin, 2)} per MWh above {HUBS[b][0]}'s (Central prevailing time)?"}


def numbers(rows):      # noqa: F811
    if not rows or "gap_usd" not in rows[0]:
        return _numbers_168(rows)
    m, al = rows[0]["margin_usd"], rows[0]["at_least"]
    gaps = [r["gap_usd"] for r in rows]
    top = max(rows, key=lambda r: r["gap_usd"])
    return {"paired": len(rows), "slots_period": rows[0]["slots_period"],
            "above_margin": sum(1 for g in gaps if (g >= m if al else g > m)), "above_zero": sum(1 for g in gaps if g > 0),
            "below_zero": sum(1 for g in gaps if g < 0), "gap_mean_usd": round(sum(gaps) / len(gaps), 6),
            "hub_a_mean_usd": round(sum(r["hub_a_usd"] for r in rows) / len(rows), 6), "hub_b_mean_usd": round(sum(r["hub_b_usd"] for r in rows) / len(rows), 6),
            "gap_max_usd": top["gap_usd"], "gap_max_time": top["time_central"]}


def card(rows, meta, n):      # noqa: F811
    if not meta.get("two_hubs"):
        return _card_168(rows, meta, n)
    a, b = meta["two_hubs"]
    an, bn = HUBS[a][0].replace("ERCOT's ", ""), HUBS[b][0].replace("ERCOT's ", "")
    mk = "day-ahead" if meta["market"] == "dam" else "real-time"
    unit = "hours" if meta["market"] == "dam" else "intervals"
    sub = (f"In {meta['label']}, ERCOT's {mk} price at the {an} was {'at least' if meta['at_least'] else 'more than'} ${fmt(meta['margin'], 0 if meta['margin'] == round(meta['margin']) else 2)} per MWh "
           f"above the {bn}'s in {fmt(n['above_margin'], 0)} of the {fmt(n['paired'], 0)} {unit} both hubs hold ({fmt(n['above_margin'] / n['paired'] * 100, 1)}%; "
           f"the period has {fmt(n['slots_period'], 0)}). The {an} was above the {bn} at all in {fmt(n['above_zero'], 0)} {unit} and below it in "
           f"{fmt(n['below_zero'], 0)}; on average it was ${fmt(abs(n['gap_mean_usd']), 2)} {'above' if n['gap_mean_usd'] >= 0 else 'below'} "
           f"(${fmt(n['hub_a_mean_usd'], 2)} against ${fmt(n['hub_b_mean_usd'], 2)}), and the widest gap was ${fmt(n['gap_max_usd'], 2)}, in the "
           f"{'hour' if meta['market'] == 'dam' else 'interval'} beginning {n['gap_max_time']} Central")
    why = (f"ERCOT's settlement point prices at its trading hubs (ercot_all_hub_prices_history, {'spp_dam, each hour' if meta['market'] == 'dam' else 'spp_rtm, each 15-minute interval'}): "
           f"for each {unit[:-1]} of {meta['label']} in Central prevailing time that both hubs hold, the {an}'s price less the {bn}'s. {'An hour' if unit == 'hours' else 'An interval'} is counted "
           f"when that gap is {'at least' if meta['at_least'] else 'more than'} the margin asked"
           + (" (a gap equal to it counts)" if meta["at_least"] else " (a gap equal to it does not)")
           + f". Each hub holds at least 99 percent of the period's {unit}; none is filled. The gap is between two hubs' prices, not a cost of moving "
           "power between them.")
    chart = {"kind": "bars_free", "x": [f"over ${fmt(meta['margin'], 0)}", "above at all", "below"], "x_label": f"{an} against the {bn}, {meta['label']}",
             "series": [{"name": unit.title(), "type": "bar", "unit": unit, "values": [n["above_margin"], n["above_zero"], n["below_zero"]]}],
             "y_left_label": unit, "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout(f"{an} over the {bn}", f"{unit} paired", fmt(n["paired"], 0), f"{unit} over ${fmt(meta['margin'], 0)}", fmt(n["above_margin"], 0))]}


PY = PY + '''if "gap_usd" in d.columns:      # session 23168: two hubs' prices, hour by hour, and the gap counted against a margin
    m, al = d["margin_usd"].iloc[0], d["at_least"].iloc[0]
    print("paired=%d" % len(d))
    print("above_margin=%d" % ((d["gap_usd"] >= m) if al else (d["gap_usd"] > m)).sum())
    print("above_zero=%d" % (d["gap_usd"] > 0).sum())
    print("below_zero=%d" % (d["gap_usd"] < 0).sum())
    print("gap_mean_usd=%.6f" % d["gap_usd"].mean())
    print("hub_a_mean_usd=%.6f" % d["hub_a_usd"].mean())
    print("hub_b_mean_usd=%.6f" % d["hub_b_usd"].mean())
    print("gap_max_usd=%.6f" % d["gap_usd"].max())
'''
# session 23168: "at least $25 above the West hub's" (or "by at least $25") is a margin between two hubs this answer now reads (engine: words)
CONDITIONS_READ = tuple(CONDITIONS_READ) + (r"\bat least \d[\d .]*(?:usd |dollars )?(?:(?:per |a )?mwh )?(?:above|over|higher than|more than|below|under|"
                                            r"lower than|less than)\b", r"\bby at least \d")
# chain 910 (session 23175, the sixteenth thirty's ra04, "In which month of 2025 was ERCOT's grid CO2 rate highest on average ... and what did
# the North hub's day-ahead price average that month?", given the month of the highest price here): a month ranked by the CO2 rate is the
# rate answer's (q_grid_co2_rate ranks the months and gives a hub's price in the month asked); this answer ranks months by price
AVOID = tuple(AVOID) + ("co2 rate highest", "co2 rate lowest", "co2 rate was highest", "co2 rate was lowest", "carbon intensity highest",
                        "carbon intensity lowest", "carbon intensity was highest", "carbon intensity was lowest", "cleanest month", "dirtiest month",
                        "grid cleanest", "grid dirtiest", "grid was cleanest", "grid was dirtiest")


# chain 910 (session 23181, the sixteenth thirty's ra01, "On how many days of 2025 did the real-time price at ERCOT's South hub top $1,000/MWh in
# at least one 15-minute interval?", refused as naming no level): "top", "surpass", "break (through)", "go past" and "cross" before a level in
# dollars name it as "above" does (a level in dollars must follow, so "the top hubs" is no level). ABOVE_WORDS, which refuses a count of hours
# whose level could not be read, keeps its words: "the top ten hours" names no level and is not refused for one
_PAST_VERBS_181 = r"top|tops|topped|topping|surpass\w*|break|breaks|broke|breaking|(?:break|breaks|broke|breaking) (?:through|above)|" \
                  r"(?:go|goes|went|gone|going) (?:past|beyond)|cross|crosses|crossed|crossing"
ABOVE = re.compile(r"\b(?:above|over|more than|exceed\w*|higher than|" + _PAST_VERBS_181 + r")\s+(?:usd\s*|\$\s*)(\d[\d,]*(?:\.\d+)?)|"
                   r"\b(?:above|over|more than|exceed\w*|higher than|" + _PAST_VERBS_181 + r")\s+(\d[\d,]*(?:\.\d+)?)\s*(?:usd\s*)?"
                   r"(?:per mwh|/mwh|a mwh|dollars)")


# chain 910 (session 23187, the sixteenth thirty's re01, "In 2025, what share of the 15-minute real-time intervals at ERCOT's West hub settled
# below zero?", taken by no answer: it names no word of the price group). Below zero at a hub is a price this answer counts (chain 840), so
# "below zero", "negative" and "under zero" join the third group, beside ERCOT and a hub or a market. The counts below zero are given as a
# share of the period's intervals and hours too, and a question that asks for a share (share, percent, proportion, fraction) is led by it
MATCH = MATCH[:2] + [tuple(MATCH[2]) + ("below zero", "under zero", "less than zero", "negative")]
SHARE_187 = re.compile(r"\b(share|percent(?:age)?|proportion|fraction|what part|how much of)\b|%", re.IGNORECASE)
_compute_187 = compute
_numbers_187 = numbers
_card_187 = card


def compute(in_dir=None, question=None):      # noqa: F811
    rows, meta = _compute_187(in_dir, question)
    meta["share"] = bool(meta.get("negative") and SHARE_187.search(question or ""))
    ql = (question or "").lower()
    meta["share_dam"] = bool(re.search(r"\bday[- ]ahead\b", ql) and not re.search(r"\breal[- ]time\b", ql))
    return rows, meta


def numbers(rows):      # noqa: F811
    n = _numbers_187(rows)
    if "rtm_negative_intervals" in n and n.get("rtm_intervals"):
        n["rtm_negative_share_pct"] = round(100.0 * n["rtm_negative_intervals"] / n["rtm_intervals"], 4)
    if "dam_hours_negative" in n and n.get("dam_hours"):
        n["dam_negative_share_pct"] = round(100.0 * n["dam_hours_negative"] / n["dam_hours"], 4)
    return n


def card(rows, meta, n):      # noqa: F811
    out = _card_187(rows, meta, n)
    if not meta.get("share") or "rtm_negative_share_pct" not in n:
        return out
    rn = f"{fmt(n['rtm_negative_intervals'], 0)} of {fmt(n['rtm_intervals'], 0)}"
    da = (f"{fmt(n['dam_negative_share_pct'], 2)}% of its hours, {fmt(n['dam_hours_negative'], 0)} of {fmt(n['dam_hours'], 0)}")
    if meta.get("share_dam"):      # day-ahead named and real time not: the day-ahead share leads
        out["subtitle"] = (f"In {meta['label']}, the day-ahead price at {meta['words']} was below zero in {da}; the real-time price was below zero "
                           f"in {fmt(n['rtm_negative_share_pct'], 2)}% of its 15-minute intervals, {rn}")
    else:
        rt = f"{fmt(n['rtm_negative_share_pct'], 2)}% of the real-time 15-minute intervals at {meta['words']} settled below zero, {rn}"
        out["subtitle"] = (f"In {meta['label']}, {rt}: {fmt(n['rtm_hours_any_negative'], 0)} clock hours held at least one such interval, and in "
                           f"{fmt(n['rtm_hours_mean_negative'], 0)} the hour's mean was below zero; the day-ahead price was below zero in {da}")
    return out


PY = PY.replace('''print("dam_hours_negative=%d" % (da < 0).sum())
''', '''print("dam_hours_negative=%d" % (da < 0).sum())
print("rtm_negative_share_pct=%.4f" % (100.0 * (rt < 0).sum() / len(rt)))      # session 23187
print("dam_negative_share_pct=%.4f" % (100.0 * (da < 0).sum() / len(da)))
''', 1)


# chain 910 (session 23199, the seventeenth thirty's se01, a trader's "Through June, July and August of 2025, how far did ERCOT North's
# day-ahead price sit above or below South's on average?", refused for naming two hubs). Two of the four hubs named with no margin, asked how
# far one sat above or below the other (or the spread, difference, gap or basis between them), are read as session 23168 reads them, hour by
# hour (or, with real-time named, interval by interval) in Central prevailing time, over the hours both hold: the mean gap leads, with each
# hub's mean, the hours above and below and the widest gap either way. The period is a year, a month, a span of months ("June to August 2025",
# "June, July and August of 2025") or the summer of a year, each hub holding 99 percent of its hours. With no market named, day-ahead is read
# and the card says so; both markets named are refused as in session 23168
GAP_199 = re.compile(r"\babove or below\b|\bbelow or above\b|\bhigher or lower\b|\blower or higher\b|\bhow far (?:above|below|apart)\b|"
                     r"\bhow far did\b|\bspread\b|\bdifference\b|\bgap\b|\bbasis\b|\bpremium (?:to|over)\b|\bdiscount (?:to|from)\b|\bhow much (?:above|below|higher|lower|more|less)\b",
                     re.IGNORECASE)
_MONTHS_199 = ("january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december")
LIST_199 = re.compile(r"\b((?:" + "|".join(_MONTHS_199) + r")(?:,? (?:and )?(?:" + "|".join(_MONTHS_199) + r"))+),? (?:of )?((?:19|20)\d\d)\b",
                      re.IGNORECASE)
_compute_199 = compute
_card_199 = card


def _period_199(question):
    """(start, end, label) in Central time for the period a two-hub gap question names."""
    q = re.sub(r"\s+", " ", (question or "").lower())
    lst = LIST_199.search(q)
    if lst:
        ms = [_MONTHS_199.index(w) + 1 for w in re.findall("|".join(_MONTHS_199), lst.group(1))]
        if ms != list(range(ms[0], ms[0] + len(ms))):
            raise NoData("the question names months that do not follow one another; this answer reads a run of months")
        y = int(lst.group(2))
        start = pd.Timestamp(year=y, month=ms[0], day=1, tz=TZ)
        label = f"{calendar.month_name[ms[0]]} to {calendar.month_name[ms[-1]]} {y}"
        return start, start + pd.DateOffset(months=len(ms)), label
    sp = month_span(question)
    if sp:
        start = pd.Timestamp(sp[0] + "-01", tz=TZ)
        return start, pd.Timestamp(sp[1] + "-01", tz=TZ) + pd.DateOffset(months=1), sp[3]
    years = sorted(set(re.findall(r"\b((?:19|20)\d\d)\b", q)))
    if summer_asked(question):
        if len(years) != 1:
            raise NoData(f"the question names a summer and not one year; this answer reads the summer of a year named, as {SUMMER_WORDS}")
        start = pd.Timestamp(f"{years[0]}-06-01", tz=TZ)
        return start, start + pd.DateOffset(months=3), f"the summer of {years[0]} ({SUMMER_WORDS})"
    month = named_month(question)
    if month:
        start = pd.Timestamp(month + "-01", tz=TZ)
        return start, start + pd.DateOffset(months=1), start.strftime("%B %Y")
    if len(years) == 1:
        return pd.Timestamp(f"{years[0]}-01-01", tz=TZ), pd.Timestamp(f"{int(years[0]) + 1}-01-01", tz=TZ), years[0]
    raise NoData("the question sets two hubs against each other and names no single year, month, run of months or summer; this answer reads one")


def compute(in_dir=None, question=None):      # noqa: F811
    q = " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9$./ ]+", " ", (question or "").lower())) + " "
    pos = sorted((q.find(f" {w} "), h) for h, w in _HUB_WORD_168.items() if f" {w} " in q)
    if len(pos) != 2 or _two_hubs_168(question) is not None or not GAP_199.search(question or ""):
        return _compute_199(in_dir, question)
    a, b = pos[0][1], pos[1][1]
    rt, da = bool(re.search(r"\breal[- ]?time\b", q)), bool(re.search(r"\bday[- ]?ahead\b", q))
    if rt and da:
        raise NoData("the question names both markets with two hubs; this answer sets two hubs against each other in one market at a time")
    market = "rtm" if rt else "dam"
    start, end, label = _period_199(question)
    var = "spp_dam" if market == "dam" else "spp_rtm"
    step = pd.Timedelta(hours=1) if market == "dam" else pd.Timedelta(minutes=15)
    ents = {f"ercot:{a}", f"ercot:{b}"}
    d = read_table(TABLES[0], in_dir, keep=lambda c: c["entity"].isin(ents) & (c["variable"] == var))
    if d.empty:
        raise NoData(f"no {var} rows of the two hubs named")
    d["t"] = pd.to_datetime(d["ts_utc"], utc=True)
    s_utc, e_utc = start.tz_convert("UTC"), end.tz_convert("UTC")
    if d["t"].max() + step < e_utc:
        raise NoData(f"{label} is not over in the table (its newest {'hour' if market == 'dam' else 'interval'} held is "
                     f"{d['t'].max().tz_convert(TZ).strftime('%Y-%m-%d %H:%M')} Central)")
    d = d[(d["t"] >= s_utc) & (d["t"] < e_utc)].drop_duplicates(["entity", "t"])
    slots = int((e_utc - s_utc) / step)
    by = {e: g.set_index("t")["value"].astype(float) for e, g in d.groupby("entity")}
    for h in (a, b):
        held = len(by.get(f"ercot:{h}", ()))
        if held < 0.99 * slots:
            raise NoData(f"{HUBS[h][0]} holds {held:,} of the {slots:,} {'day-ahead hours' if market == 'dam' else 'real-time intervals'} of {label}, "
                         "under the 99 percent this answer reads")
    j = pd.concat([by[f"ercot:{a}"].rename("a"), by[f"ercot:{b}"].rename("b")], axis=1, join="inner").sort_index()
    read = d["retrieved_at"].max()
    rows = [{"ts_utc": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "interval_start_utc": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "usd_mwh": va,
             "time_central": t.tz_convert(TZ).strftime("%Y-%m-%d %H:%M"), "market": "two hubs, " + ("day-ahead" if market == "dam" else "real-time"),
             "hub_a": a, "hub_b": b, "hub_a_usd": va, "hub_b_usd": vb, "gap_usd": round(va - vb, 6), "margin_usd": 0.0, "at_least": 0,
             "slots_period": slots, "table": TABLES[0], "read": read} for t, va, vb in zip(j.index, j["a"], j["b"])]
    what = "day-ahead hours" if market == "dam" else "real-time intervals"
    return rows, {"tables": [table_line(TABLES[0], in_dir)], "two_hubs": (a, b), "margin": 0.0, "at_least": False, "market": market,
                  "label": label, "slots": slots, "what": what, "mean_gap": True, "market_named": rt or da,
                  "asks": f"How far did the {'day-ahead' if market == 'dam' else 'real-time'} price at {HUBS[a][0]} sit above or below {HUBS[b][0]}'s "
                          f"on average over {label}, hour by hour (Central prevailing time)?"}


def card(rows, meta, n):      # noqa: F811
    out = _card_199(rows, meta, n)
    if not meta.get("mean_gap"):
        return out
    a, b = meta["two_hubs"]
    an, bn = HUBS[a][0].replace("ERCOT's ", ""), HUBS[b][0].replace("ERCOT's ", "")
    mk = "day-ahead" if meta["market"] == "dam" else "real-time"
    unit, one = ("hours", "hour") if meta["market"] == "dam" else ("intervals", "interval")
    g = n["gap_mean_usd"]
    low = min(rows, key=lambda r: (r["gap_usd"], r["ts_utc"]))
    way = "above" if g > 0 else "below" if g < 0 else "level with"
    out["subtitle"] = (f"Over {meta['label']}, ERCOT's {mk} price at the {an} sat on average USD {fmt(abs(g), 2)} per MWh {way} the {bn}'s "
                       f"(USD {fmt(n['hub_a_mean_usd'], 2)} against USD {fmt(n['hub_b_mean_usd'], 2)}, over the {fmt(n['paired'], 0)} {unit} both hubs "
                       f"hold); the {an} was above in {fmt(n['above_zero'], 0)} {unit} and below in {fmt(n['below_zero'], 0)}"
                       + ", ".join([""] + ([f"its widest lead USD {fmt(n['gap_max_usd'], 2)} ({one} beginning {n['gap_max_time']} Central)"]
                                           if n["above_zero"] else [])
                                   + ([f"its widest shortfall USD {fmt(abs(low['gap_usd']), 2)} ({one} beginning {low['time_central']} Central)"]
                                      if n["below_zero"] else []))
                       + ("" if meta.get("market_named") else "; the question names no market, so day-ahead is read"))
    out["why"] = (f"ERCOT's settlement point prices at its trading hubs (ercot_all_hub_prices_history, {'spp_dam, each hour' if meta['market'] == 'dam' else 'spp_rtm, each 15-minute interval'}): "
                  f"for each {one} of {meta['label']} in Central prevailing time that both hubs hold, the {an}'s price less the {bn}'s, and the mean "
                  f"of those gaps (the same as the difference of the two means over the {unit} paired). Each hub holds at least 99 percent of the "
                  f"period's {fmt(meta['slots'], 0)} {unit}; none is filled. The gap is between two hubs' prices, not a cost of moving power between them.")
    out["chart"] = {"kind": "bars_free", "x": [f"{an} above", f"{an} below"], "x_label": f"{an} against the {bn}, {meta['label']}",
                    "series": [{"name": unit.title(), "type": "bar", "unit": unit, "values": [n["above_zero"], n["below_zero"]]}],
                    "y_left_label": unit, "decimals": 0}
    out["callouts"] = [callout(f"{an} against the {bn}", f"mean {mk} gap", f"USD {fmt(g, 2)}", f"{unit} paired", fmt(n["paired"], 0), "per MWh")]
    return out
