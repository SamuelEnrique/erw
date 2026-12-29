#!/usr/bin/env python3
"""How early EIA's hourly solar for California stands, day by day (chain 1010, item LIB-10).

Energy Research Warehouse (ERW). The energy mix page draws California's generation from EIA's file (Form EIA-930)
for most months. In its early years EIA's value for an hour is not the mean of that hour: it fits what CAISO's own
supply shows some tens of minutes later, so the day's solar stands early on the page. This script measures by how
many minutes, each Pacific day, and writes the result so that the page can say it from a file.

    python warehouse/derived/caiso_solar_clock.py --in-dir <the folder of the ERW's tables> [--site-dir site]

It only READS two tables, EIA's hourly wind and solar by balancing authority (eia930_ba_wind_solar_hourly, CISO's
solar) and CAISO's own supply by fuel by hour (caiso_fuel_supply_history, solar: the mean of the hour's twelve
five-minute values), and writes one small file, site/data/caiso_solar_clock.json. No request, no model, no table
written.

The rule. For a Pacific day and a shift of m minutes (STEP apart, from LOW to HIGH), CAISO's hour moved by m is the
mean of its sixty minutes from m after the hour's start, made from the two hourly means it lies across (20 minutes
of one and 40 of the next for m = 40). The day's shift is the m at which that stands closest to EIA's value, by the
mean absolute gap over the hours EIA's solar is above FLOOR MW; a day with fewer than HOURS such hours, or a hour
CAISO's table does not hold, is not measured. A day is early when its shift is EARLY minutes or more. The last
early day is the day that splits the measured days with the fewest on the wrong side (early days after it, other
days up to it), the earliest such day. Nothing is filled.

What EIA's value holds is centred half an hour after the shifted hour's start: for a shift of 40 minutes, ten
minutes after the end of the hour EIA stamps. The table of hourly means cannot say whether that is one reading or a
mean; CAISO's five-minute files fit a single reading ten minutes after the hour about as closely (the method note).
"""

import argparse
import collections
import datetime as dt
import json
import os
import statistics
import sys
import zoneinfo

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
EIA_TABLE, EIA_ROWS = "eia930_ba_wind_solar_hourly", "eia930:CISO,net_generation_solar_mw,"
OWN_TABLE, OWN_ROWS = "caiso_fuel_supply_history", "caiso:ISO,solar_mw,"
CLOCK = "America/Los_Angeles"
LOW, HIGH, STEP = -60, 120, 5     # the shifts tried, minutes
FLOOR, HOURS = 200.0, 8           # a day is measured on at least HOURS hours with EIA's solar above FLOOR MW
EARLY = 20                        # a day is early when its shift is this many minutes or more
OUT_NAME = "caiso_solar_clock.json"
STAMP = "%Y-%m-%dT%H:%M:%SZ"


def read(folder, table, prefix):
    """{hour start (UTC): MW} of one series of a table, and the table's own header lines on where it came from."""
    path = os.path.join(folder, table + ".csv")
    if not os.path.exists(path):
        sys.exit(f"caiso_solar_clock: {path} is not held; nothing is written")
    out, said = {}, []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                if line.startswith("# Retrieved:") or line.startswith("# Source:"):
                    said.append(line[2:].strip())
            elif line.startswith(prefix):
                c = line.split(",", 4)
                if c[3] != "":
                    out[dt.datetime.strptime(c[2], STAMP)] = float(c[3])
    if not out:
        sys.exit(f"caiso_solar_clock: {table} holds no row of {prefix}; nothing is written")
    return out, said[:2]


def shift_of(day, eia, own, tz):
    """The shift of one Pacific day, minutes, or None when the day is not measured."""
    start = dt.datetime.combine(day, dt.time(0), tzinfo=tz).astimezone(dt.timezone.utc).replace(tzinfo=None)
    hours = [h for h in (start + dt.timedelta(hours=i) for i in range(24)) if eia.get(h, 0.0) > FLOOR]
    if len(hours) < HOURS:
        return None
    best = None
    for m in range(LOW, HIGH + STEP, STEP):
        whole, part = divmod(m, 60)
        gaps = []
        for h in hours:
            a, b = own.get(h + dt.timedelta(hours=whole)), own.get(h + dt.timedelta(hours=whole + 1))
            if a is None or b is None:
                return None
            gaps.append(abs(eia[h] - ((60 - part) * a + part * b) / 60))
        gap = statistics.mean(gaps)
        if best is None or gap < best[1]:
            best = (m, gap)
    return best[0]


def work(folder):
    tz = zoneinfo.ZoneInfo(CLOCK)
    eia, eia_said = read(folder, EIA_TABLE, EIA_ROWS)
    own, own_said = read(folder, OWN_TABLE, OWN_ROWS)
    first = max(min(eia), min(own)).date() + dt.timedelta(days=1)
    last = min(max(eia), max(own)).date() - dt.timedelta(days=1)
    days, d = [], first
    while d <= last:
        m = shift_of(d, eia, own, tz)
        if m is not None:
            days.append((d, m))
        d += dt.timedelta(days=1)
    if len(days) < 100:
        sys.exit(f"caiso_solar_clock: only {len(days)} days could be measured; nothing is written")
    early = [m >= EARLY for _, m in days]
    # the split with the fewest days on the wrong side: other days up to it, early days after it
    wrong_before, wrong_after = 0, sum(early)
    best = None
    for i, e in enumerate(early):
        wrong_before += not e
        wrong_after -= e
        if best is None or wrong_before + wrong_after < best[1]:
            best = (i, wrong_before + wrong_after)
    cut = best[0]
    upto, after = days[:cut + 1], days[cut + 1:]

    def side(part):
        ms = [m for _, m in part]
        common = collections.Counter(ms).most_common(3)
        return {"first_day": part[0][0].isoformat(), "last_day": part[-1][0].isoformat(), "days": len(part), "days_early": sum(m >= EARLY for m in ms),
                "median_minutes": statistics.median(ms), "commonest_minutes": [[m, n] for m, n in common]}

    out = side(upto)
    out["reading_minutes_after_hour"] = out["median_minutes"] - 30
    # the days around the split that lie on the wrong side, each with its shift
    strays = [{"day": d.isoformat(), "minutes": m} for d, m in after if m >= EARLY]
    not_early = [{"day": d.isoformat(), "minutes": m} for d, m in upto if m < EARLY]
    # after the split the file changes once more (the hours one hour late, the register's own entry): the on-time span is read to the first late day
    late = next((i for i, (d, m) in enumerate(after) if m <= -30 and all(x <= -30 for _, x in after[i:i + 7])), len(after))
    return {"early": out, "early_days_after": strays, "other_days_within": not_early, "then": side(after[:late]) if late else None,
            "tables": [{"table": EIA_TABLE, "series": EIA_ROWS.rstrip(","), "said": eia_said}, {"table": OWN_TABLE, "series": OWN_ROWS.rstrip(","), "said": own_said}]}


def document(figures):
    return {
        "file": "caiso_solar_clock",
        "what": "How many minutes early EIA's hourly solar for California stands against CAISO's own supply, by Pacific day: the shift at which CAISO's "
                "hour, moved, stands closest to EIA's value; the last day of the early span, the median shift up to it and after it.",
        "built": dt.datetime.now(dt.timezone.utc).strftime(STAMP),
        "by": "warehouse/derived/caiso_solar_clock.py",
        "tz": CLOCK,
        "rule": {"shifts_minutes": [LOW, HIGH, STEP], "floor_mw": FLOOR, "hours_needed": HOURS, "early_from_minutes": EARLY},
        **figures,
    }


def main():
    ap = argparse.ArgumentParser(description="ERW: how early EIA's hourly solar for California stands, for the energy mix page")
    ap.add_argument("--in-dir", required=True, help="the folder that holds the two tables (they are only read)")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    a = ap.parse_args()
    out = document(work(a.in_dir))
    path = os.path.join(a.site_dir, "data", OUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    e = out["early"]
    print(f"caiso_solar_clock: early to {e['last_day']} ({e['days_early']} of {e['days']} days, median {e['median_minutes']} minutes); {os.path.getsize(path)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
