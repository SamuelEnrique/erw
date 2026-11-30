#!/usr/bin/env python3
"""ERW, ERCOT peak premium: every row of the two derived tables recomputed from the 15-minute hub prices
(session 7507, chain 304).

replicate.py traces every figure of /explore/ercot-peak-premium to a row of ercot_peak_premium_annual or
ercot_peak_premium_monthly. This file traces those rows to their source: ERCOT's real-time settlement point prices at
the six trading hubs, every 15-minute interval since 2015, as the warehouse holds them (docs/methods/ercot_peak_premium.md,
"Input" and "Where the input is now"):

  - ercot_all_hub_prices_history.csv, the rows whose market is ercot_rtm (the yearly history, NP6-785-ER);
  - iso_rtm_hub_prices.csv, the rows whose market is ercot_rtm (the live window, NP6-905-CD).

It is written from the note alone, not from warehouse/derived/ercot_peak_premium.py: the local (America/Chicago) year,
month and clock hour in which an interval starts; the three blocks by that hour; minimum, quartiles, median and maximum
by linear interpolation at position (n - 1) * p / 100 of the sorted prices; the 99.9th percentile; the counts; six
decimals. No interval is left out and none is capped. The tables were computed up to their header's "Last input
interval": intervals after it are not used here either, so the partial year and month are recomputed on the same
intervals (--cutoff changes it).

    python replication/ercot_peak_premium/from_hourly.py [--in-dir DIR] [--cutoff 2026-09-28T04:45:00Z] [--means]

Since chain 795 (29 November 2026) the tables also hold the plain means, the traded block and the mean weighted by
ERCOT's system load (the note, section 11); they are recomputed where the tables hold them, the weighted mean only where
ercot_zone_load_hourly.csv is in the folder too.

--means also prints, for the cross-check of the note (section "Beside published figures"), each hub's plain mean of all intervals of each year, and of its peak block. They are printed, never written to a
table. Exit 0 when every row of both tables equals its recomputed value at six decimals, 1 when one does not or a row
is on one side only, 2 when an input cannot be read. Standard library only (zoneinfo needs the tzdata package on Windows).
"""
import argparse
import array
import csv
import datetime
import math
import os
import sys
import zoneinfo

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
ANNUAL, MONTHLY = "ercot_peak_premium_annual", "ercot_peak_premium_monthly"
INPUTS = ["ercot_all_hub_prices_history", "iso_rtm_hub_prices"]
CHICAGO = zoneinfo.ZoneInfo("America/Chicago")
UTC = datetime.timezone.utc
BLOCKS = ("overnight", "midday", "peak")
TOL = 0.0000005 + 1e-9      # the tables hold six decimals


def default_dir():
    for d in (os.environ.get("ERW_OUTPUT_DIR"), os.path.join(ROOT, "warehouse", "output")):
        if d and os.path.isdir(d):
            return d
    return os.path.join(ROOT, "warehouse", "output")


def data_lines(path):
    with open(path, encoding="utf-8", newline="") as f:
        for line in f:
            if not line.startswith("#"):
                yield line


def header_value(path, start):
    """The first comment line of a table that begins with `start`, without it."""
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                return None
            if line[1:].strip().startswith(start):
                return line[1:].strip()[len(start):].strip()
    return None


def block_of(h):
    """The note's table: overnight h >= 21 or h < 12, midday 12 <= h < 16, peak 16 <= h < 21."""
    if 12 <= h < 16:
        return 1
    if 16 <= h < 21:
        return 2
    return 0


def local_of(ts, cache={}):
    """(year, month, block) of the local hour in which the interval that starts at ts (UTC, ISO) starts."""
    key = ts[:13]
    got = cache.get(key)
    if got is None:
        t = datetime.datetime(int(ts[0:4]), int(ts[5:7]), int(ts[8:10]), int(ts[11:13]), tzinfo=UTC).astimezone(CHICAGO)
        got = cache[key] = (t.year, t.month, block_of(t.hour))
    return got


def percentile(x, p):
    """numpy's default (linear): the sorted values interpolated at position (n - 1) * p / 100."""
    pos = (len(x) - 1) * p / 100.0
    lo = math.floor(pos)
    hi = min(lo + 1, len(x) - 1)
    return x[lo] + (x[hi] - x[lo]) * (pos - lo)


LOAD = "ercot_zone_load_hourly"
WEIGHTED = ("all_mean_load_weighted", "n_load_weighted")
MEAN_VARIABLES = tuple(f"{b}_mean" for b in BLOCKS + ("all",)) + ("traded_median", "traded_mean") + WEIGHTED
EXTRA, YTD_EXTRA = {}, {}   # chain 795: (hub, year, month), and (hub, year) to date -> what the means need beside the blocks


def traded_of(ts, cache={}):
    """The note, section 11: whether the interval starts Monday to Friday from 06:00 to 22:00 local, holidays included."""
    key = ts[:13]
    got = cache.get(key)
    if got is None:
        t = datetime.datetime(int(ts[0:4]), int(ts[5:7]), int(ts[8:10]), int(ts[11:13]), tzinfo=UTC).astimezone(CHICAGO)
        got = cache[key] = t.weekday() < 5 and 6 <= t.hour < 22
    return got


def read_load(in_dir):
    """{UTC hour: ERCOT's system load, MW}, or nothing when the table is not in the folder."""
    path = os.path.join(in_dir, LOAD + ".csv")
    if not os.path.exists(path):
        return {}
    rd = csv.reader(data_lines(path))
    ix = {k: i for i, k in enumerate(next(rd))}
    return {r[ix["ts_utc"]][:13]: float(r[ix["value"]]) for r in rd if r[ix["entity"]] == "ercot:system" and r[ix["value"]] != ""}


def add_extra(x, ts, price, load):
    if traded_of(ts):
        x["traded"].append(price)
    mw = load.get(ts[:13])
    if mw is not None and mw > 0:
        x["cost"] += price * mw
        x["mw"] += mw
        x["n"] += 1


def new_extra():
    return {"traded": array.array("d"), "cost": 0.0, "mw": 0.0, "n": 0}


def means(blocks, x):
    """The note, section 11: the plain means, the traded block and the load-weighted mean of one hub and one period."""
    out = {}
    if x is None:
        return out
    for i, name in enumerate(BLOCKS):
        if len(blocks[i]):
            out[f"{name}_mean"] = math.fsum(blocks[i]) / len(blocks[i])
    out["all_mean"] = math.fsum(v for b in blocks for v in b) / sum(len(b) for b in blocks)
    if len(x["traded"]):
        s = sorted(x["traded"])
        out["traded_median"], out["traded_mean"] = percentile(s, 50), math.fsum(s) / len(s)
    if x["n"]:
        out["all_mean_load_weighted"], out["n_load_weighted"] = x["cost"] / x["mw"], x["n"]
    return out


def metrics(blocks):
    """The note's "Metrics" for one hub and one period, from the prices of its three blocks."""
    sets = {name: sorted(blocks[i]) for i, name in enumerate(BLOCKS)}
    sets["all"] = sorted(sets["overnight"] + sets["midday"] + sets["peak"])
    out = {}
    for name, x in sets.items():
        if not x:
            continue
        out[f"{name}_min"], out[f"{name}_max"] = x[0], x[-1]
        out[f"{name}_q1"], out[f"{name}_median"], out[f"{name}_q3"] = percentile(x, 25), percentile(x, 50), percentile(x, 75)
    a = sets["all"]
    out["all_p999"] = percentile(a, 99.9)
    if "peak_q3" in out:
        out["peak_iqr"] = out["peak_q3"] - out["peak_q1"]
    out["all_iqr"] = out["all_q3"] - out["all_q1"]
    if out["all_median"] != 0:
        out["worst_interval_multiple"] = out["all_p999"] / out["all_median"]
    if "peak_median" in out and "midday_median" in out:
        out["peak_minus_midday_median"] = out["peak_median"] - out["midday_median"]
    out["n_scarcity"] = sum(1 for v in a if v >= 1000)
    out["n_negative"] = sum(1 for v in a if v <= 0)
    out["n_intervals"] = len(a)
    return out


YTD = {}   # session 7020 (chain 301): (hub, year) -> [overnight, midday, peak], the intervals to the cutoff's local day and time


def ytd_key(year, cut):
    """The cutoff's local (month, day, hour, minute) in `year`; 29 February falls back to the 28th in a year without it."""
    mo, d, hh, mm = cut
    if (mo, d) == (2, 29) and not (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
        d = 28
    return (mo, d, hh, mm)


def read_prices(in_dir, cutoff):
    """{(hub, year, month): [overnight, midday, peak] arrays of prices}, and the count of rows read and left out."""
    by = {}
    seen = set()
    used = after = twice = 0
    YTD.clear()
    EXTRA.clear()
    YTD_EXTRA.clear()
    load = read_load(in_dir)
    cut = None
    if cutoff:
        c = datetime.datetime(int(cutoff[0:4]), int(cutoff[5:7]), int(cutoff[8:10]), int(cutoff[11:13]), int(cutoff[14:16]), tzinfo=UTC).astimezone(CHICAGO)
        cut = (c.month, c.day, c.hour, c.minute)
    for name in INPUTS:
        rd = csv.reader(data_lines(os.path.join(in_dir, name + ".csv")))
        ix = {k: i for i, k in enumerate(next(rd))}
        e, v, t, val, mk = ix["entity"], ix["variable"], ix["ts_utc"], ix["value"], ix["market"]
        for r in rd:
            if r[mk] != "ercot_rtm" or r[v] != "spp_rtm":
                continue
            ts = r[t]
            if cutoff and ts > cutoff:
                after += 1
                continue
            # the note: no (hub, interval) appears twice. The history is one row an interval; the live window is small
            if name != INPUTS[0]:
                if (r[e], ts) in seen:
                    twice += 1
                    continue
            if ts >= "2026-08":
                seen.add((r[e], ts))
            y, m, b = local_of(ts)
            g = by.get((r[e], y, m))
            if g is None:
                g = by[(r[e], y, m)] = [array.array("d"), array.array("d"), array.array("d")]
            g[b].append(float(r[val]))
            add_extra(EXTRA.setdefault((r[e], y, m), new_extra()), ts, float(r[val]), load)
            used += 1
            if cut:   # the year to date: the note's "The year to date" (session 7019)
                lt = datetime.datetime(int(ts[0:4]), int(ts[5:7]), int(ts[8:10]), int(ts[11:13]), int(ts[14:16]), tzinfo=UTC).astimezone(CHICAGO)
                if (lt.month, lt.day, lt.hour, lt.minute) <= ytd_key(lt.year, cut):
                    gy = YTD.get((r[e], lt.year))
                    if gy is None:
                        gy = YTD[(r[e], lt.year)] = [array.array("d"), array.array("d"), array.array("d")]
                    gy[b].append(float(r[val]))
                    add_extra(YTD_EXTRA.setdefault((r[e], lt.year), new_extra()), ts, float(r[val]), load)
    return by, used, after, twice


def read_table(path):
    out = {}
    rd = csv.reader(data_lines(path))
    ix = {k: i for i, k in enumerate(next(rd))}
    for r in rd:
        out[(r[ix["entity"]], r[ix["variable"]], r[ix["ts_utc"]])] = float(r[ix["value"]])
    return out


def recompute(by):
    """The two tables' rows, recomputed: {(hub, variable, label)} -> value, for the months and for the years."""
    monthly, annual = {}, {}
    years, extras = {}, {}
    for (hub, y, m), blocks in by.items():
        mx = EXTRA.get((hub, y, m))
        if mx is not None:
            yx = extras.setdefault((hub, y), new_extra())
            yx["traded"].extend(mx["traded"])
            for k in ("cost", "mw", "n"):
                yx[k] += mx[k]
        for k, x in {**metrics(blocks), **means(blocks, mx)}.items():
            monthly[(hub, k, f"{y}-{m:02d}-01T00:00:00Z")] = x
        g = years.setdefault((hub, y), [array.array("d"), array.array("d"), array.array("d")])
        for i in range(3):
            g[i].extend(blocks[i])
    for (hub, y), blocks in years.items():
        for k, x in {**metrics(blocks), **means(blocks, extras.get((hub, y)))}.items():
            annual[(hub, k, f"{y}-01-01T00:00:00Z")] = x
    for (hub, y), blocks in YTD.items():
        if any(len(b) for b in blocks):
            for k, x in {**metrics(blocks), **means(blocks, YTD_EXTRA.get((hub, y)))}.items():
                annual[(hub, f"ytd_{k}", f"{y}-01-01T00:00:00Z")] = x
    return monthly, annual, years


def comparable(table, mine):
    """The rows both sides can hold: a table built before chain 795 has no means, and a folder without ERCOT's load gives
    no weighted mean; those rows are left out of the comparison, and said."""
    base = lambda k: k[1][4:] if k[1].startswith("ytd_") else k[1]
    if not any(base(k) in MEAN_VARIABLES for k in table):
        mine = {k: x for k, x in mine.items() if base(k) not in MEAN_VARIABLES}
        print("the table holds no mean (built before chain 795): the means are not compared")
    elif not any(base(k) in WEIGHTED for k in mine):
        table = {k: x for k, x in table.items() if base(k) not in WEIGHTED}
        print(f"{LOAD} is not in the folder: the load-weighted mean is not compared")
    return table, mine


def compare(name, table, mine):
    same, differ, only_table, only_mine = 0, [], [], []
    for key, v in table.items():
        if key not in mine:
            only_table.append(key)
        elif abs(round(mine[key], 6) - v) <= TOL:
            same += 1
        else:
            differ.append((key, v, mine[key]))
    only_mine = [k for k in mine if k not in table]
    print(f"{name}: {same} of {len(table)} rows equal the value recomputed from the 15-minute prices at six decimals; "
          f"{len(differ)} differ; {len(only_table)} of the table have no interval here; {len(only_mine)} recomputed are not in the table")
    for key, v, x in sorted(differ)[:40]:
        print(f"  DIFFERS {key[0]} {key[1]} {key[2][:7]}: the table {v}, recomputed {round(x, 6)}")
    for key in sorted(only_table)[:10]:
        print(f"  ONLY IN THE TABLE {key}")
    for key in sorted(only_mine)[:10]:
        print(f"  ONLY RECOMPUTED {key}")
    return same, len(differ), len(only_table), len(only_mine)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--in-dir", default=default_dir())
    ap.add_argument("--cutoff", default=None)
    ap.add_argument("--means", action="store_true")
    a = ap.parse_args(argv[1:])
    try:
        annual_path = os.path.join(a.in_dir, ANNUAL + ".csv")
        cutoff = a.cutoff
        if cutoff is None:
            line = header_value(annual_path, "Last input interval:") or ""
            cutoff = line.split(";")[0].strip() or None
        by, used, after, twice = read_prices(a.in_dir, cutoff)
        t_annual, t_monthly = read_table(annual_path), read_table(os.path.join(a.in_dir, MONTHLY + ".csv"))
    except (OSError, KeyError, StopIteration, ValueError) as exc:
        print(f"the inputs could not be read: {exc}")
        return 2
    print(f"ERCOT peak premium, the derived tables from the 15-minute hub prices in {a.in_dir}")
    print(f"intervals used: {used:,} (hub and interval), up to and including {cutoff}; {after:,} later ones left out; {twice} held twice")
    monthly, annual, years = recompute(by)
    t_annual, annual = comparable(t_annual, annual)
    t_monthly, monthly = comparable(t_monthly, monthly)
    ra = compare(ANNUAL, t_annual, annual)
    rm = compare(MONTHLY, t_monthly, monthly)
    total = len(t_annual) + len(t_monthly)
    print(f"{ra[0] + rm[0]} of {total} rows of the two tables recomputed from the 15-minute prices")
    if a.means:
        print("For the cross-check only: hub | year | intervals | mean of all intervals | mean of the peak block | intervals at or above 1,000 | maximum")
        for (hub, y) in sorted(years):
            b = years[(hub, y)]
            n = sum(len(x) for x in b)
            allsum = sum(sum(x) for x in b)
            top = max(max(x) for x in b if len(x))
            sc = sum(1 for x in b for v in x if v >= 1000)
            print(f"  {hub} | {y} | {n} | {allsum / n:.2f} | {sum(b[2]) / len(b[2]):.2f} | {sc} | {top:.2f}")
    bad = ra[1] + ra[2] + ra[3] + rm[1] + rm[2] + rm[3]
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
