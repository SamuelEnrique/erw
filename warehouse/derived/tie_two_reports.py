#!/usr/bin/env python3
"""Both ends' reports of the PJM and MISO tie over each event's days (chain 1010, item ECO-12).

Energy Research Warehouse (ERW). Both ends of a tie report it to EIA on Form EIA-930, and the two reports need not
agree. The event pages' table of power between regions and the network's stories draw one report of each tie. This
script writes the two reports of the largest tie that disagrees, PJM's and MISO's, side by side, so that the pages
can say how far apart they stood over the days they draw.

    python warehouse/derived/tie_two_reports.py --in-dir <the folder of the ERW's tables> [--site-dir site]

It only READS the yearly tables of hourly interchange (eia930_ba_interchange_hourly_<year>, each side's report its
own row, as EIA's six-month files hold them) and the nine event files of the site (for each event's first and last
day), and writes one small file, site/data/tie_two_reports.json. No request, no model, no table written.

The rule: an event's days are EIA's own, Eastern time: from midnight of the first day to the midnight after the last
day (America/New_York). PJM's report is the mean of its hourly flow to MISO (positive: PJM sends); MISO's report of
the same tie is turned to the same direction. Each mean is over the hours that side reported; nothing is filled, and
nothing is netted or made to agree.
"""

import argparse
import datetime as dt
import glob
import json
import os
import sys
import zoneinfo

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
A, B = "PJM", "MISO"
CLOCK = "America/New_York"
TABLE = "eia930_ba_interchange_hourly_{year}"
OUT_NAME = "tie_two_reports.json"


def utc(day, tz):
    """Midnight of a local day, as the UTC text the tables hold."""
    return dt.datetime.combine(day, dt.time(0), tzinfo=tz).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def events(site):
    """Each event's first and last day, from the site's own event files (the days the pages name)."""
    out = {}
    for p in sorted(glob.glob(os.path.join(site, "data", "regions", "events", "*.json"))):
        with open(p, encoding="utf-8") as f:
            e = json.load(f)
        if e.get("fixture"):
            continue
        out[e["event"]] = (dt.date.fromisoformat(e["start"]), dt.date.fromisoformat(e["end"]))
    if not out:
        sys.exit("tie_two_reports: the site holds no event file; nothing is written")
    return out


def reports(folder, year):
    """The two sides' hourly reports of the tie in one year's table: {reporting side: {ts_utc: MW}}."""
    path = os.path.join(folder, TABLE.format(year=year) + ".csv")
    if not os.path.exists(path):
        sys.exit(f"tie_two_reports: {path} is not held; nothing is written")
    got = {A: {}, B: {}}
    prefix = {f"eia930:{A}-{B},interchange_mw,": A, f"eia930:{B}-{A},interchange_mw,": B}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("eia930:" + A + "-" + B) and not line.startswith("eia930:" + B + "-" + A):
                continue
            for p, side in prefix.items():
                if line.startswith(p):
                    c = line.split(",", 4)
                    if c[3] != "":
                        got[side][c[2]] = float(c[3])
    return got


def work(folder, site):
    tz = zoneinfo.ZoneInfo(CLOCK)
    days = events(site)
    years = {}
    out = {}
    for event, (first, last) in sorted(days.items()):
        start, end = utc(first, tz), utc(last + dt.timedelta(days=1), tz)
        a, b = {}, {}
        for y in range(int(start[:4]), int(end[:4]) + 1):
            if y not in years:
                years[y] = reports(folder, y)
            a.update({t: v for t, v in years[y][A].items() if start <= t < end})
            b.update({t: v for t, v in years[y][B].items() if start <= t < end})
        hours = int((dt.datetime.fromisoformat(end[:-1]) - dt.datetime.fromisoformat(start[:-1])).total_seconds() // 3600)
        if not a or not b:
            continue  # a side with no hour: the event is left out, never one report alone
        out[event] = {
            "first_day": first.isoformat(), "last_day": last.isoformat(), "start": start, "end": end, "hours": hours,
            "a_hours": len(a), "b_hours": len(b),
            "a_reports_to_b_mw": round(sum(a.values()) / len(a), 1),
            "b_reports_from_a_mw": round(-sum(b.values()) / len(b), 1),
        }
    if not out:
        sys.exit("tie_two_reports: no event holds an hour of both reports; nothing is written")
    return {"tie": {"a": A, "b": B}, "clock": CLOCK, "events": out}


def document(figures):
    return {
        "what": "the two reports of the PJM and MISO tie, each side's own, as the mean MW over each event's days",
        "written_by": "warehouse/derived/tie_two_reports.py (chain 1010, ECO-12)",
        "tables": [TABLE.format(year="<year>")],
        "source": "U.S. Energy Information Administration, Form EIA-930, hourly interchange between balancing authorities, each side's report (the six-month files of the Hourly Electric Grid Monitor)",
        "license": "public",
        "rule": "An event's days are Eastern days, from midnight of the first to the midnight after the last. a_reports_to_b_mw is the mean of the first side's "
                "hourly report of its flow to the second; b_reports_from_a_mw is the second side's report of the same tie, turned to the same direction. Each is "
                "over the hours that side reported. Nothing is filled, netted or made to agree.",
        **figures,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in-dir", required=True, help="the folder that holds the yearly interchange tables (they are only read)")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    a = ap.parse_args()
    out = document(work(a.in_dir, a.site_dir))
    path = os.path.join(a.site_dir, "data", OUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"wrote {path}: " + "; ".join(f"{k} {v['a_reports_to_b_mw']} and {v['b_reports_from_a_mw']}" for k, v in out["events"].items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
