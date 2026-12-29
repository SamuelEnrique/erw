#!/usr/bin/env python3
"""The ERW forecast's band on the coldest days (chain 1010, item FOR-11).

Energy Research Warehouse (ERW). The band around the demand forecast is the 10th and 90th percentile of the method's
own past errors at the same local hour over a year, so it is as wide on a calm day as before a cold front. This script
measures what that costs in Texas: over the two years of the backtest table, how often what happened fell inside the
band on all hours, and on the coldest twentieth of days.

    python warehouse/predict/band_cold_days.py --in-dir <the folder of the ERW's tables> [--site-dir site]

It only READS three tables and one page file, and writes one small file, site/data/predict_band_cold.json. No
request, no model, no table written.

- predict_demand_backtest: the walk-forward backtest of the last 730 days, each hour's forecast with its band
  (x_lo, x_hi), for region-tex, the method the ERW forecast used on every one of those days (regression_recent; the
  script stops if the score file says the ERW forecast and that method did not score the same over the two years).
- eia930_region_hourly: the region's demand, hour by hour (Form EIA-930).
- region_weather_hourly: the region's temperature, its stations weighted by county population, written only for an
  hour every station holds, so many days hold fewer than 24 hours and some none.

The rule: a day is the place's own (America/Chicago). A day is ranked when all 24 hours of its temperature are held,
by the mean of them; the coldest twentieth is the coldest 5 percent of the ranked days, rounded to a whole day. The
share inside the band is over the hours of those days that hold a forecast, its band and the demand. Other readings
of "the coldest twentieth" are written beside it (`readings`), because the figure moves with the reading.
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
PLACE, ENTITY, NAME, TZ = "region-tex", "eia930:TEX", "Texas", "America/Chicago"
METHOD = "regression_recent"
SHARE = 0.05
TABLES = ["predict_demand_backtest", "eia930_region_hourly", "region_weather_hourly"]


def rows(folder, table, prefix):
    """The rows of a table that begin with `prefix`, as lists (the tables are read line by line, never whole)."""
    path = os.path.join(folder, f"{table}.csv")
    if not os.path.exists(path):
        sys.exit(f"band_cold_days: {path} is not held; nothing is written")
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith(prefix):
                yield line.rstrip("\n").split(",")


def check_method(site):
    """Stop unless the ERW forecast and METHOD scored the same over the last two years (so the table's band is the ERW's)."""
    with open(os.path.join(site, "data", "predict", "scores.json"), encoding="utf-8") as f:
        s = json.load(f)
    c = {n: i for i, n in enumerate(s["rows_columns"])}
    got = {r[c["method"]]: r[c["mae"]] for r in s["rows"] if r[c["place"]] == PLACE and r[c["series"]] == "demand" and r[c["cut"]] == "last_2_years"}
    if got.get("erw") is None or got.get("erw") != got.get(METHOD):
        sys.exit(f"band_cold_days: the score file's ERW forecast ({got.get('erw')}) and {METHOD} ({got.get(METHOD)}) differ over the last two years; nothing is written")


def work(folder):
    tz = zoneinfo.ZoneInfo(TZ)

    def day_of(ts):
        return dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(tz).date()

    band = {}
    for r in rows(folder, "predict_demand_backtest", f"{ENTITY},demand_forecast_{METHOD}_mw,"):
        if r[10] == PLACE and r[14] != "" and r[15] != "":
            band[r[2]] = (float(r[3]), float(r[14]), float(r[15]))
    actual = {r[2]: float(r[3]) for r in rows(folder, "eia930_region_hourly", f"{ENTITY},demand_mw,") if r[3] != ""}
    temps = collections.defaultdict(list)
    first = min(band) if band else ""
    for r in rows(folder, "region_weather_hourly", f"{ENTITY},temperature_f,"):
        if r[2] >= first[:7] and r[3] != "":
            temps[day_of(r[2])].append(float(r[3]))
    per_day = collections.defaultdict(list)   # day -> [(inside, width over the forecast)]
    for ts, (fc, lo, hi) in band.items():
        if ts in actual:
            per_day[day_of(ts)].append((lo <= actual[ts] <= hi, (hi - lo) / fc))
    if not per_day:
        sys.exit("band_cold_days: no hour holds a forecast, its band and the demand; nothing is written")
    days = sorted(per_day)

    def part(of):
        cells = [x for d in of for x in per_day[d]]
        return {"days": len(of), "hours": len(cells), "inside_pct": round(100 * sum(1 for x in cells if x[0]) / len(cells), 1),
                "width_pct": round(100 * statistics.mean(x[1] for x in cells), 1)}

    def coldest(need, how, of_all=False):
        key = {d: how(temps[d]) for d in days if len(temps.get(d, [])) >= need}
        ranked = sorted(key, key=lambda d: (key[d], d))
        n = round((len(days) if of_all else len(ranked)) * SHARE)
        return ranked[:n], len(ranked), key

    cold, ranked, key = coldest(24, statistics.mean)
    if not cold:
        sys.exit("band_cold_days: no day holds 24 hours of temperature; nothing is written")
    readings = []
    for label, need, how, of_all in (
            ("the day's lowest hour in place of its mean", 24, min, False),
            ("days with 20 hours of temperature or more", 20, statistics.mean, False),
            ("days with any hour of temperature", 1, statistics.mean, False),
            ("a twentieth of every day of the two years, the coldest ranked", 24, statistics.mean, True)):
        c, n, _ = coldest(need, how, of_all)
        readings.append({"reading": label, "ranked_days": n, **part(c)})
    return {
        "place": PLACE, "name": NAME, "time": TZ, "method": METHOD, "share": SHARE,
        "first_day": days[0].isoformat(), "last_day": days[-1].isoformat(),
        "all": part(days),
        "temperature": {"ranked_days": ranked, "days": len(days), "rule": "a day is ranked when all 24 hours of the region's temperature are held, by their mean"},
        "cold": {**part(cold), "warmest_mean_f": round(max(key[d] for d in cold), 1)},
        "other_days": part([d for d in days if d not in set(cold)]),
        "readings": readings,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in-dir", required=True, help="the folder that holds the three tables (they are only read)")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    a = ap.parse_args()
    check_method(a.site_dir)
    out = {
        "what": "how often what happened fell inside the band of the ERW forecast of demand: every hour, and the coldest twentieth of days",
        "written_by": "warehouse/predict/band_cold_days.py (chain 1010, FOR-11)",
        "tables": TABLES,
        "source": "erw:predict the ERW's own forecast and band; U.S. Energy Information Administration, Form EIA-930 (demand); NOAA hourly observations weighted by county population (temperature)",
        "license": "public",
        **work(a.in_dir),
    }
    path = os.path.join(a.site_dir, "data", "predict_band_cold.json")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"wrote {path}: all {out['all']}, cold {out['cold']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
