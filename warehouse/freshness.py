#!/usr/bin/env python3
"""Is each public table level with its publisher? (session 30103, chain 970, 25 December 2026)

Energy Research Warehouse (ERW). The labs test of 24 December 2026 found questions the warehouse answered with October's
pull while the publisher had two newer months: a session had built the table once, and nothing asked its publisher again.
warehouse/metadata/rhythms.csv now says, for every public table, how often its publisher posts, how long after a period
begins it posts that period, and which of our schedules asks. This script does the arithmetic on it:

    python warehouse/freshness.py                 # the counts, and every table behind, worst first
    python warehouse/freshness.py --gate          # the health gate's half: exit 1 when a table is behind by more than its rhythm allows
    python warehouse/freshness.py --table NAME    # one table's working
    python warehouse/freshness.py --today 2027-01-04 --gate    # what the gate will say on a day, if nothing is asked before it

It reads warehouse/metadata only (rhythms.csv, coverage.csv, refresh_status.csv, run_status.csv): no request, no table. So GitHub's
runner, the data machine and a code machine give the same answer from the same commit.

The rule, for a table of periods (basis "period"). The publisher should have posted the period after our newest on

    due = the start of our newest period + one period + the publisher's usual lag

and the table may stand behind for one period of its publisher's rhythm, never less than 4 days and never more than 45:
hourly and daily 4, weekly 7, monthly 31, quarterly, semiannual, annual and irregular 45. For a list, a snapshot, an
edition or a forecast (basis "ask") there is no period to count: due is our last ask plus one period, at most 45 days.
A table named for a year (..._2026) is finished when it holds that year's 31 December, and is judged no more.
Where the connector names one edition's file (basis "read"), asking for that file again proves nothing, so only a reading
of the publisher's page counts: due is the last reading plus one period, at most 45 days.

What moves "due":
  a reading    a person or a session read the publisher's own page (read_on, publisher_newest). Level then: the publisher
               had nothing newer, so due is no earlier than that day. Newer then: the table is behind, whatever we asked.
  an ask       our own schedule asked and the publisher had nothing newer (coverage's last_run; the refresh's record,
               refresh_status.csv; the daily run's, run_status.csv).
               Believed for one more period only: a feed that looks in the wrong place also finds nothing newer.

States (rhythms.csv, state): "live" is judged. "closed" never moves again (a past year, an old study, an ended series).
"barred" is behind by a rule we keep: its publisher bars automated readers, or a ruling of the owner's stopped it; the
note names which. "held" is kept from visitors by its license. These three are counted and never close the gate.
"""

import argparse
import csv
import datetime as dt
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
METADATA = os.path.join(HERE, "metadata")
RHYTHMS = os.path.join(METADATA, "rhythms.csv")
COVERAGE = os.path.join(METADATA, "coverage.csv")
ASKED = os.path.join(METADATA, "refresh_status.csv")
RUNS = os.path.join(METADATA, "run_status.csv")

COLUMNS = ["table", "basis", "rhythm", "lag_days", "state", "asked_by", "publisher_newest", "read_on", "next_release",
           "read_at", "note"]
PERIOD = {"hourly": 1, "daily": 1, "weekly": 7, "monthly": 31, "quarterly": 92, "semiannual": 184, "annual": 366,
          "irregular": 366}
FLOOR, CAP = 4, 45
BASES = ("period", "ask", "read")
STATES = ("live", "closed", "barred", "held")
ASKED_BY = ("daily run", "data machine", "refresh", "")
OK = ("ok", "nothing newer")   # refresh_status.csv: outcomes that are an answer from the publisher


def allowed(rhythm):
    """Days a table may stand behind its publisher: one period, never less than 4 nor more than 45."""
    return min(CAP, max(FLOOR, PERIOD[rhythm]))


def day(text):
    """The day a date or a timestamp names, or None."""
    try:
        return dt.date.fromisoformat(str(text or "").strip()[:10])
    except ValueError:
        return None


def judge(row, ts_max, last_ask, today):
    """One table's verdict: a dict of table, verdict (level, publisher late, behind, closed, barred, unknown), late (days
    past due), allowed, due, why. row: its line of rhythms.csv; ts_max and last_ask: days or None."""
    out = {"table": row["table"], "late": 0, "allowed": 0, "due": None, "why": row.get("note", "")}
    if row["state"] != "live":
        return dict(out, verdict=row["state"])
    year = re.search(r"_(20\d\d)$", row["table"])
    if year and ts_max and ts_max >= dt.date(int(year.group(1)), 12, 31):
        return dict(out, verdict="closed", why="its year is whole")
    period, may = PERIOD[row["rhythm"]], allowed(row["rhythm"])
    out["allowed"] = may
    newest, read_on, release = day(row["publisher_newest"]), day(row["read_on"]), day(row["next_release"])
    if row["basis"] != "period":
        looked = read_on if row["basis"] == "read" else last_ask or read_on
        if looked is None:
            return dict(out, verdict="unknown", why="no day of a last ask is recorded" if row["basis"] == "ask" else "its publisher's page was never read")
        due = looked + dt.timedelta(days=min(period, CAP))
        if release and release > looked:
            due = max(due, release)
        if newest and last_ask and newest > last_ask:
            due = min(due, newest)
            why = f"the publisher posted a newer edition on {newest}; we last asked on {last_ask}"
        else:
            if read_on and read_on > looked:
                due = max(due, read_on)
            why = f"last asked on {looked}; its publisher posts {row['rhythm']}"
            if row["basis"] == "read":
                why = f"its connector names one edition; the publisher's page was last read on {looked}: read it again and write the date in rhythms.csv"
        late = (today - due).days
        return dict(out, due=due, late=late, why=why, verdict="behind" if late > may else "level")
    if ts_max is None:
        return dict(out, verdict="unknown", why="coverage holds no newest period")
    lag = int(float(row["lag_days"] or 0))
    due = ts_max + dt.timedelta(days=period + lag)
    if newest and newest > ts_max:
        due = min(due, read_on or due)
        late = (today - due).days
        why = f"we hold {ts_max}; the publisher had {newest} on {read_on}; we last asked on {last_ask}"
        return dict(out, due=due, late=late, why=why, verdict="behind" if late > may else "level")
    if newest and read_on:
        due = max(due, read_on)
    why, verdict = f"we hold {ts_max}; the next period is due on {due}", "level"
    if last_ask and last_ask > due:
        due = min(last_ask, due + dt.timedelta(days=max(period, may)))
        why, verdict = f"we hold {ts_max}; asked on {last_ask}, and the publisher had nothing newer", "publisher late"
    late = (today - due).days
    if late > may:
        verdict = "behind"
        why += "; read its own page and write the date in rhythms.csv" if last_ask and (today - last_ask).days <= may else f"; last asked on {last_ask}"
    return dict(out, due=due, late=late, why=why, verdict=verdict)


def rows_of(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def last_asks(coverage, asked, runs=()):
    """{table: the last day its publisher answered us}: the run that wrote the table, or a later ask that found nothing."""
    out = {r["table"]: day(r.get("last_run")) for r in coverage}
    seen = [(r["table"], day(r.get("answered_at"))) for r in asked]
    newest = {}
    for r in runs:   # the daily run's record: run_id 20261225T162809Z
        if r.get("status") == "ok" and r["run_id"][:8] > newest.get(r["table"], ""):
            newest[r["table"]] = r["run_id"][:8]
    seen += [(t, day(f"{d[:4]}-{d[4:6]}-{d[6:8]}")) for t, d in newest.items()]
    for t, d in seen:
        if d and (out.get(t) is None or d > out[t]):
            out[t] = d
    return out


def with_new_years(lines, tables):
    """The registry's lines, and one for each year's table that has none yet: 1 January makes ..._2027 before anybody
    writes its line, so it takes the newest other year's, without what was read of that year."""
    named, out = {r["table"] for r in lines}, list(lines)
    siblings = {}
    for r in lines:
        m = re.fullmatch(r"(.+)_(20\d\d)", r["table"])
        if m and m.group(2) > siblings.get(m.group(1), ("", None))[0]:
            siblings[m.group(1)] = (m.group(2), r)
    for t in tables:
        m = re.fullmatch(r"(.+)_(20\d\d)", t)
        if t not in named and m and m.group(1) in siblings:
            out.append(dict(siblings[m.group(1)][1], table=t, publisher_newest="", read_on="", next_release=""))
    return out


def judge_all(today=None, rhythms=RHYTHMS, coverage=COVERAGE, asked=ASKED, runs=RUNS):
    """Every table of rhythms.csv that coverage holds, judged, worst first; and the public tables with no line there."""
    today = today or dt.datetime.now(dt.timezone.utc).date()
    cov = rows_of(coverage)
    by = {r["table"]: r for r in cov}
    asks = last_asks(cov, rows_of(asked), rows_of(runs))
    lines = rows_of(rhythms)
    lines = lines and with_new_years(lines, [r["table"] for r in cov if r.get("license", "").startswith("public")])
    out = [judge(r, day(by[r["table"]].get("ts_max")), asks.get(r["table"]), today) for r in lines if r["table"] in by]
    out.sort(key=lambda v: (v["verdict"] != "behind", -(v["late"] / (v["allowed"] or 1)), v["table"]))
    named = {r["table"] for r in lines}
    missing = sorted(r["table"] for r in cov if r.get("license", "").startswith("public") and r["table"] not in named)
    return out, missing


def gate(today=None, **paths):
    """(open, one line): the health gate's half. Closed while a live table is behind by more than its rhythm allows."""
    out, missing = judge_all(today, **paths)
    if not out:
        return False, "freshness CLOSED: warehouse/metadata/rhythms.csv is missing or names no table of coverage.csv"
    behind = [v for v in out if v["verdict"] == "behind"]
    n = {k: sum(1 for v in out if v["verdict"] == k) for k in ("level", "publisher late", "barred", "closed", "held", "unknown")}
    line = (f"freshness {'CLOSED' if behind else 'OPEN'}: {len(behind)} public tables behind their publisher by more than "
            f"their rhythm allows; {n['level']} level, {n['publisher late']} whose publisher is late, {n['barred']} stopped by a "
            f"rule we keep, {n['closed']} that never move again, {n['held']} held by license")
    if n["unknown"] or missing:
        line += f"; {n['unknown'] + len(missing)} not judged"
    if behind:
        line += ": " + ", ".join(f"{v['table']} ({v['late']} days)" for v in behind[:12])
        line += f" and {len(behind) - 12} more" if len(behind) > 12 else ""
    return not behind, line


def main(argv=None):
    ap = argparse.ArgumentParser(description="Is each public table level with its publisher?")
    ap.add_argument("--gate", action="store_true", help="one line; exit 1 when a table is behind by more than its rhythm allows")
    ap.add_argument("--table", help="one table's working")
    ap.add_argument("--today", help="judge as of this day, YYYY-MM-DD (default: today, UTC)")
    a = ap.parse_args(argv)
    today = day(a.today) if a.today else None
    if a.today and not today:
        ap.error("--today takes YYYY-MM-DD")
    if a.gate:
        is_open, line = gate(today)
        print(line)
        return 0 if is_open else 1
    out, missing = judge_all(today)
    if a.table:
        hit = [v for v in out if v["table"] == a.table]
        if not hit:
            print(f"{a.table}: no line in warehouse/metadata/rhythms.csv that coverage.csv also holds")
            return 2
        for k, v in hit[0].items():
            print(f"{k:8} {v}")
        return 0
    print(gate(today)[1])
    for v in out:
        if v["verdict"] in ("behind", "unknown"):
            print(f"  {v['verdict']:8} {v['late']:4} days past due, {v['allowed']:2} allowed  {v['table']}: {v['why']}")
    for t in missing:
        print(f"  no line in rhythms.csv: {t}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
