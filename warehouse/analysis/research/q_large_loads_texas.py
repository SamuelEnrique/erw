"""Research answer: how much of the large load ERCOT has approved to energize draws power at its joint peak.

It replaces the question of New York's large-load waits against the time its rules state. The warehouse cannot answer
that one honestly: NYISO's queue is held under a license the ERW does not have (its terms ask for written permission,
and none is recorded), the waits measured from dated copies of its queue are an internal table, and no New York rule
stating a connection time is among the regulators' rules the ERW may show. The nearest question it can answer is
Texas's, from ERCOT's own Large Load Interconnection Status Update (ercot_large_load_status): for each report, the MW
of large loads with ERCOT's approval to energize, and the highest hour of those loads drawing together (the
simultaneous peak). The share is the second over the first. A report that does not state both is not used.
"""

import os
import re

from research_common import NoData, callout, do_file, fmt, read_table, table_line

NAME = "large_loads_texas_peak_share"
TITLE = "HOW MUCH OF TEXAS'S APPROVED LARGE LOAD DRAWS AT ITS PEAK"
ASKS = ("How much of the large load ERCOT has approved to energize was drawing power at its joint peak, in the latest report and a year "
        "before? (It stands in for New York's large-load waits, which the warehouse cannot answer honestly.)")
MATCH = [("large load", "large-load", "data center", "datacenter", "large loads"), ("texas", "ercot", "approved", "energize", "peak", "connect", "wait")]
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = {"texas", "ercot"}
COVERS = {"load"}
TABLES = ["ercot_large_load_status"]
TAKES_QUESTION = True      # chain 840 (the fifth twenty's f09): "observed running" or "approved" in MW leads with the MW
RUNNING = ("observed running", "running", "observed", "operating", "drawing power", "in service")
CSV_NAME = "erw_2026_research_large_loads_texas_peak_share.csv"


def compute(in_dir=None, question=None):
    d = read_table("ercot_large_load_status", in_dir, keep=lambda c: c["variable"].isin(["approved_to_energize_mw", "observed_simultaneous_peak_mw", "observed_nonsimultaneous_peak_mw"]))
    if d.empty:
        raise NoData("no large-load status rows")
    by = {}
    for _, r in d.iterrows():
        by.setdefault(r["ts_utc"][:10], {})[r["variable"]] = (float(r["value"]), r["retrieved_at"], r.get("x_document", ""))
    rows = []
    for day in sorted(by):
        v = by[day]
        if "approved_to_energize_mw" not in v or "observed_simultaneous_peak_mw" not in v:
            continue
        a, s = v["approved_to_energize_mw"][0], v["observed_simultaneous_peak_mw"][0]
        ns = v.get("observed_nonsimultaneous_peak_mw", (None,))[0]
        rows.append({"report_day": day, "approved_to_energize_mw": a, "simultaneous_peak_mw": s, "nonsimultaneous_peak_mw": ns,
                     "simultaneous_share_pct": round(s / a * 100, 4), "table": "ercot_large_load_status",
                     "document": v["approved_to_energize_mw"][2], "read": v["approved_to_energize_mw"][1]})
    q = (question or "").lower()
    mw_asked = ((any(w in q for w in RUNNING) or re.search(r"how (many|much) (mw|megawatts?)\b", q) is not None)
                and not any(w in q for w in ("share", "percent", "%", "proportion", "fraction",
                                             "how much of")))      # session 23096: the card's own EXAMPLE asks a share in these words
    # chain 910 (session 23096, the eleventh thirty's mc05, "How much did the MW of large loads ERCOT had cleared to energize grow over the
    # year to its latest report?", given the share drawn at the peak): a growth asked leads with the approved MW, the latest report against
    # the report about a year before (the same pair the card already reads), and the change in MW and percent
    growth = re.search(r"\b(?:grow|grew|grown|growing|growth|increase[sd]?|increasing|rise|rose|risen|rising|change[sd]?|expand(?:ed)?|"
                       r"added|add|climb(?:ed)?|jump(?:ed)?|fall|fell|fallen|decline[sd]?|shr[ai]nk|shrunk)\b", q) is not None
    # session 23106 (the twelfth thirty's nd04, "How many MW of large loads were observed running in ERCOT in its latest report, against the
    # report a year before?", given the latest alone): the MW observed running asked against a year before leads with that MW in both reports
    # of the pair the card reads; the approved MW asked against a year before is the growth sentence above
    year = re.search(r"\b(?:a|one) year (?:before|earlier|ago|prior)\b|\byear[- ](?:earlier|before|ago)\b|\b(?:previous|prior|last) year\b", q) is not None
    running = any(w in q for w in RUNNING)
    if mw_asked and year and not growth and not running:
        growth = True
    meta = {"tables": [table_line(t, in_dir) for t in TABLES], "mw_asked": mw_asked and not growth, "growth_asked": growth,
            "running_year": bool(mw_asked and year and running and not growth)}
    if meta["running_year"]:
        meta["asks"] = ("How many MW of large load were observed running in ERCOT's latest report held, against the report about a year before it?")
    elif growth:
        meta["asks"] = ("How much did the MW of large load ERCOT had approved to energize change between its latest report held and the report about "
                        "a year before it?")
    elif mw_asked:
        meta["asks"] = "How many MW of large load had ERCOT approved to energize, and how many were observed running, in its latest report held?"
    return rows, meta


def numbers(rows):
    last = rows[-1]
    import datetime as dt
    cut = (dt.date.fromisoformat(last["report_day"]) - dt.timedelta(days=330)).isoformat()
    before = next((r for r in reversed(rows) if r["report_day"] <= cut), rows[0])
    return {"latest_report": last["report_day"], "approved_latest_mw": last["approved_to_energize_mw"], "peak_latest_mw": last["simultaneous_peak_mw"],
            "share_latest_pct": round(last["simultaneous_share_pct"], 6), "earlier_report": before["report_day"],
            "approved_earlier_mw": before["approved_to_energize_mw"], "peak_earlier_mw": before["simultaneous_peak_mw"],
            "share_earlier_pct": round(before["simultaneous_share_pct"], 6), "reports": len(rows),
            # session 23096: the approved MW's change between the two reports, and the days between them
            "approved_change_mw": round(last["approved_to_energize_mw"] - before["approved_to_energize_mw"], 6),
            "approved_change_pct": (round((last["approved_to_energize_mw"] - before["approved_to_energize_mw"]) / before["approved_to_energize_mw"] * 100, 6)
                                    if before["approved_to_energize_mw"] else None),
            "days_between": (dt.date.fromisoformat(last["report_day"]) - dt.date.fromisoformat(before["report_day"])).days,
            **({"nonsimultaneous_latest_mw": last["nonsimultaneous_peak_mw"]} if last.get("nonsimultaneous_peak_mw") is not None else {}),
            # session 23106: the MW observed running in both reports, and its change
            **({"nonsimultaneous_earlier_mw": before["nonsimultaneous_peak_mw"],
                "observed_change_mw": round(last["nonsimultaneous_peak_mw"] - before["nonsimultaneous_peak_mw"], 6)}
               if last.get("nonsimultaneous_peak_mw") is not None and before.get("nonsimultaneous_peak_mw") is not None else {})}


def card(rows, meta, n):
    sub = (f"In ERCOT's report of {n['latest_report']}, large loads approved to energize drew {fmt(n['share_latest_pct'], 1)}% of their approved "
           f"{fmt(n['approved_latest_mw'], 0)} MW at their highest hour together, against {fmt(n['share_earlier_pct'], 1)}% in the report of {n['earlier_report']}")
    if meta.get("mw_asked"):
        if n.get("nonsimultaneous_latest_mw") is None:
            raise NoData(f"ERCOT's report of {n['latest_report']} as the table holds it states no figure for the load observed running, each load's own peak summed")
        sub = (f"In ERCOT's report of {n['latest_report']}, the newest the ERW holds, {fmt(n['approved_latest_mw'], 0)} MW of large load was approved to energize "
               f"and {fmt(n['nonsimultaneous_latest_mw'], 0)} MW was observed running (each load's own highest hour, summed); together, at their highest hour, "
               f"{fmt(n['peak_latest_mw'], 0)} MW")
    if meta.get("running_year"):      # session 23106: the MW observed running, one report against the one about a year before
        if n.get("observed_change_mw") is None:
            raise NoData(f"ERCOT's reports of {n['earlier_report']} and {n['latest_report']} as the table holds them do not both state the load "
                         "observed running, each load's own peak summed")
        oc = n["observed_change_mw"]
        way = "up" if oc > 0 else "down" if oc < 0 else "unchanged"
        sub = (f"In ERCOT's report of {n['latest_report']}, the newest the ERW holds, {fmt(n['nonsimultaneous_latest_mw'], 0)} MW of large load was "
               f"observed running (each load's own highest hour, summed), {way}" + (f" {fmt(abs(oc), 0)} MW" if oc else "")
               + f" from {fmt(n['nonsimultaneous_earlier_mw'], 0)} MW in the report of {n['earlier_report']}, {n['days_between']} days before; "
               f"together, at their highest hour, {fmt(n['peak_latest_mw'], 0)} MW against {fmt(n['peak_earlier_mw'], 0)} MW; approved to energize, "
               f"{fmt(n['approved_latest_mw'], 0)} MW against {fmt(n['approved_earlier_mw'], 0)} MW")
    if meta.get("growth_asked"):      # session 23096: the approved MW, one report against the one about a year before
        way = "up" if n["approved_change_mw"] > 0 else "down" if n["approved_change_mw"] < 0 else "unchanged"
        pct = (f" ({fmt(abs(n['approved_change_pct']), 1)}%)" if n["approved_change_pct"] is not None and way != "unchanged" else "")
        sub = (f"In ERCOT's report of {n['latest_report']}, the newest the ERW holds, {fmt(n['approved_latest_mw'], 0)} MW of large load was approved "
               f"to energize, {way}" + (f" {fmt(abs(n['approved_change_mw']), 0)} MW{pct}" if way != "unchanged" else "")
               + f" from {fmt(n['approved_earlier_mw'], 0)} MW in the report of {n['earlier_report']}, {n['days_between']} days before")
    why = (f"ERCOT counted {fmt(n['approved_latest_mw'], 0)} MW of large loads with its approval to energize in the report of {n['latest_report']}; "
           f"their highest hour drawing together was {fmt(n['peak_latest_mw'], 0)} MW. In the report of {n['earlier_report']} the figures were "
           f"{fmt(n['approved_earlier_mw'], 0)} MW and {fmt(n['peak_earlier_mw'], 0)} MW. The warehouse holds {n['reports']} reports with both figures; "
           "the last it holds is the one above, and later reports are not in it. This stands in for New York's large-load waits against its rules, "
           "which the warehouse cannot answer honestly: NYISO's queue is held under a license the ERW does not have, and no New York rule stating "
           "a connection time is among the rules it may show.")
    chart = {"kind": "lines", "x": [r["report_day"] for r in rows], "x_label": "ERCOT report",
             "series": [{"name": "Approved to energize, MW", "type": "line", "unit": "MW", "values": [r["approved_to_energize_mw"] for r in rows]},
                        {"name": "Highest hour drawing together, MW", "type": "line", "unit": "MW", "values": [r["simultaneous_peak_mw"] for r in rows]}],
             "y_left_label": "MW", "decimals": 0}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Approved to energize", n["earlier_report"], f"{fmt(n['approved_earlier_mw'], 0)} MW", n["latest_report"], f"{fmt(n['approved_latest_mw'], 0)} MW"),
                         callout("Highest hour together", n["earlier_report"], f"{fmt(n['peak_earlier_mw'], 0)} MW", n["latest_report"], f"{fmt(n['peak_latest_mw'], 0)} MW"),
                         callout("Share drawn at the peak", n["earlier_report"], f"{fmt(n['share_earlier_pct'], 1)}%", n["latest_report"], f"{fmt(n['share_latest_pct'], 1)}%")]}


PY = '''"""Reproduces the card's numbers from its CSV (ERW Research, large_loads_texas_peak_share). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip).sort_values("report_day")
last = d.iloc[-1]
cut = (pd.Timestamp(last["report_day"]) - pd.Timedelta(days=330)).strftime("%%Y-%%m-%%d")
before = d[d["report_day"] <= cut].iloc[-1] if (d["report_day"] <= cut).any() else d.iloc[0]
print("approved_latest_mw=%%.1f" %% last["approved_to_energize_mw"])
print("peak_latest_mw=%%.1f" %% last["simultaneous_peak_mw"])
print("share_latest_pct=%%.6f" %% (last["simultaneous_peak_mw"] / last["approved_to_energize_mw"] * 100))
print("share_earlier_pct=%%.6f" %% (before["simultaneous_peak_mw"] / before["approved_to_energize_mw"] * 100))
print("reports=%%d" %% len(d))
print("approved_change_mw=%%.6f" %% (last["approved_to_energize_mw"] - before["approved_to_energize_mw"]))
print("approved_change_pct=%%.6f" %% ((last["approved_to_energize_mw"] - before["approved_to_energize_mw"]) / before["approved_to_energize_mw"] * 100))
print("days_between=%%d" %% (pd.Timestamp(last["report_day"]) - pd.Timestamp(before["report_day"])).days)
if pd.notna(last.get("nonsimultaneous_peak_mw")):
    print("nonsimultaneous_latest_mw=%%.1f" %% last["nonsimultaneous_peak_mw"])
    if pd.notna(before.get("nonsimultaneous_peak_mw")):
        print("nonsimultaneous_earlier_mw=%%.1f" %% before["nonsimultaneous_peak_mw"])
        print("observed_change_mw=%%.6f" %% (last["nonsimultaneous_peak_mw"] - before["nonsimultaneous_peak_mw"]))
''' % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, large_loads_texas_peak_share: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring approved_to_energize_mw simultaneous_peak_mw, replace force",
        "gen double day = date(report_day, \"YMD\")",
        "sort day",
        "gen double share = simultaneous_peak_mw / approved_to_energize_mw * 100",
        "display \"approved_latest_mw=\" %9.1f approved_to_energize_mw[_N]",
        "display \"share_latest_pct=\" %9.2f share[_N]",
        "gen long order = _n",
        "quietly summarize order if day <= day[_N] - 330",
        "local b = cond(r(N) > 0, r(max), 1)",
        "display \"share_earlier_pct=\" %9.2f share[`b']",
        "display \"reports=\" _N",
    ])


SOURCE_PATH = os.path.abspath(__file__)


# chain 840 (window 2's rows BW37 and BW39): one word turned; BW37 (4, 5): the part not drawing, or a count of projects
AVOID = tuple(globals().get("AVOID", ())) + ("not yet", "not drawing", "projects", "number of", "how many large load")


# chain 840 (window 2's row BW53, p20: money spent is not the load drawn)
AVOID = tuple(globals().get("AVOID", ())) + ("spend", "spent", "spending", "investment", "invested", "dollars", "usd", "construction")


# chain 840 (window 2's row BW60): the question the refusal offers for this card, answered as typed (ASKS lists its choices)
EXAMPLE = 'How much of the large load ERCOT has approved to energize was drawing power at its joint peak, in the latest report and a year before?'


# chain 910 (session 23018, the fourth twenty's p18): "how much of the large load ... is data centers" was given the share drawing power
AVOID = tuple(globals().get("AVOID", ())) + ("is data center", "are data center", "is datacenter", "are datacenter", "from data center", "crypto",
                                             "bitcoin", "by type", "by kind", "by customer")


# chain 910 (session 23152, the fourteenth thirty's pf04, a utility planner's "Between ERCOT's large-load reports of mid-2025 and mid-2026, how
# many MW were newly approved to energize?", refused for naming 2025). Two times named are two reports: "mid-2025" (the middle of 2025) is the
# report nearest 1 July of that year, within 45 days, and a month named with its year ("June 2026") is the report of that month; the card names
# each report read and the nearest one passed over. The approved MW of the later report less the earlier's is the change asked; the report
# gives the approved total, not each load, so the change is new approvals less any taken off the list, and the card says so. A year named in
# any other way stays refused by name: the card reads the latest report and the one about a year before, or two reports named so
ANY_YEAR = True
ANY_MONTH = True
_MONTHS_152 =("january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december")
_TIME_152 = re.compile(r"\b(?:mid-?|the middle of |middle of )((?:19|20)\d\d)\b|\b(" + "|".join(_MONTHS_152) + r") ((?:19|20)\d\d)\b", re.IGNORECASE)
_compute_152 = compute
_card_152 = card


def _pick_152(rows, m):
    import datetime as dt
    if m.group(1):
        aim = dt.date(int(m.group(1)), 7, 1)
        near = sorted(rows, key=lambda r: (abs((dt.date.fromisoformat(r["report_day"]) - aim).days), r["report_day"]))
        if not near or abs((dt.date.fromisoformat(near[0]["report_day"]) - aim).days) > 45:
            raise NoData(f"no report of ERCOT's held lies within 45 days of 1 July {m.group(1)}, the middle of the year named")
        other = near[1] if len(near) > 1 and abs((dt.date.fromisoformat(near[1]["report_day"]) - aim).days) <= 45 else None
        return near[0], f"the middle of {m.group(1)}", other
    mon = f"{m.group(3)}-{_MONTHS_152.index(m.group(2).lower()) + 1:02d}"
    inmon = [r for r in rows if r["report_day"].startswith(mon)]
    if len(inmon) != 1:
        raise NoData(f"the table holds {len(inmon)} reports of ERCOT's dated in {m.group(2).title()} {m.group(3)}; this answer reads one report for a month named")
    return inmon[0], f"{m.group(2).title()} {m.group(3)}", None


def compute(in_dir=None, question=None):      # noqa: F811
    q = question or ""
    times = list(_TIME_152.finditer(q))
    years = re.findall(r"\b(?:19|20)\d\d\b", q)
    if not years:
        bare = re.search(r"\b(" + "|".join(m for m in _MONTHS_152 if m != "may") + r")\b", q, re.IGNORECASE)
        if bare:      # ANY_MONTH lets a month through the engine; one with no year is not a report named
            raise NoData(f"the question names {bare.group(1).title()} and no year; this answer reads two reports named by month and year")
        return _compute_152(in_dir, question)
    if len(times) != 2 or len(years) != 2:
        raise NoData("the question names a year; this answer reads ERCOT's latest report and the one about a year before, or two reports named "
                     "by their times (\"mid-2025 and mid-2026\", \"June 2025 and June 2026\")")
    rows, meta = _compute_152(in_dir, _TIME_152.sub(" ", q))
    picked = [_pick_152(rows, m) for m in times]
    (r1, w1, o1), (r2, w2, o2) = sorted(picked, key=lambda p: p[0]["report_day"])
    if r1["report_day"] == r2["report_day"]:
        raise NoData(f"the two times named fall to the same report of ERCOT's ({r1['report_day']}); this answer sets one report against another")
    meta.update({"growth_asked": True, "mw_asked": False, "running_year": False, "two_named": ((w1, o1), (w2, o2)), "held_reports": len(rows),
                 "asks": f"How much did the MW of large load ERCOT had approved to energize change between its report nearest {w1} and its report "
                         f"nearest {w2}?"})
    return [r1, r2], meta


def card(rows, meta, n):      # noqa: F811
    out = _card_152(rows, meta, n)
    if not meta.get("two_named"):
        return out
    (w1, o1), (w2, o2) = meta["two_named"]

    def said(day, w, other):
        tail = f", the nearest to {w}" if w.startswith("the middle") else f", of {w}"
        if other is not None:
            tail += f" (the next nearest, {other['report_day']}, is passed over)"
        return f"{day}{tail}"
    out["subtitle"] = out["subtitle"].replace(", the newest the ERW holds,", ",", 1)
    out["why"] = (f"The two reports are read as the question names them: {said(n['earlier_report'], w1, o1)}, and {said(n['latest_report'], w2, o2)}. "
                  "ERCOT's report gives the total MW approved to energize, not each load, so the change is the loads newly approved less any taken off "
                  "the list between the two reports. " + out["why"].replace(f"The warehouse holds {n['reports']} reports with both figures; the last it "
                                                                          "holds is the one above, and later reports are not in it. ",
                                                                          f"The warehouse holds {meta['held_reports']} reports with both figures. "))
    return out


# chain 910 (session 23180, the sixteenth thirty's rf03, a data center developer's "How many MW of large load had ERCOT approved to energize in
# its earliest report held, against its latest?", given the latest alone). The earliest report held (earliest, first or oldest) is set
# against the latest, as two reports named are: the approved MW of each and the change between them, the change being new approvals less any
# taken off the list
EARLIEST_180 = re.compile(r"\b(?:earliest|first|oldest)\b(?: \w+){0,3} (?:report|update|filing)s?\b|\b(?:report|update|filing)s? (?:\w+ ){0,3}"
                          r"(?:earliest|first|oldest)\b", re.IGNORECASE)
_compute_180 = compute
_card_180 = card


def compute(in_dir=None, question=None):      # noqa: F811
    q = question or ""
    if not EARLIEST_180.search(q) or re.search(r"\b(?:19|20)\d\d\b", q):
        return _compute_180(in_dir, question)
    rows, meta = _compute_180(in_dir, EARLIEST_180.sub(" report ", q))
    if len(rows) < 2:
        raise NoData("the table holds one report of ERCOT's with both figures; this answer sets the earliest against the latest")
    meta.update({"growth_asked": True, "mw_asked": False, "running_year": False, "earliest": True, "held_reports": len(rows),
                 "asks": "How much did the MW of large load ERCOT had approved to energize change between its earliest report held and its latest?"})
    return [rows[0], rows[-1]], meta


def card(rows, meta, n):      # noqa: F811
    out = _card_180(rows, meta, n)
    if not meta.get("earliest"):
        return out
    out["subtitle"] = out["subtitle"].replace(f"in the report of {n['earlier_report']}", f"in the report of {n['earlier_report']}, the earliest it holds", 1)
    out["why"] = (f"The two reports are the earliest and the latest the warehouse holds with both figures, {n['earlier_report']} and "
                  f"{n['latest_report']}, of the {meta['held_reports']} it holds. ERCOT's report gives the total MW approved to energize, not each load, "
                  "so the change is the loads newly approved less any taken off the list between the two reports. "
                  + out["why"].replace(f"The warehouse holds {n['reports']} reports with both figures; the last it holds is the one above, and later "
                                       "reports are not in it. ", ""))
    return out
