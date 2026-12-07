#!/usr/bin/env python3
"""D3, a supplementary measurement, SIMULATED (no warehouse data in it): the record rule on monthly series with
nothing in them. This is this review's own addition, not a figure of the audit.

Why: the audit's a6 simulated DAILY series (2,100 days). d3_days.out shows that on the latest real day 200 of 203
flags are records of MONTHLY series, for which a6 holds no rate. This script runs the same three kinds of series as
a6 (the same generators and parameters, read from docs/reviews/analysis-model-audit-2026-11-26/a6_scanner_null.py)
at monthly grain through the copied settled() and rule_record() of d3_reproduce.py, for a scan dated 2026-12-06.

Part 1 checks the copy: a6's own daily design with a6's own seed (102041) and draw order must give a6's record and
weekly shares (a6.out.txt lines 3, 5, 7, 9, 11, 13). The spike rule is not copied here.
Part 2: monthly series with `hist` points before the fresh window (61, 114, 138, 306: the minimum, median, upper
quartile and maximum of 'history.points' of the 200 monthly record flags of 2026-12-06, d3_persist.out) whose newest
month is July, September or November 2026 (1, 3 or 5 fresh months at a scan of 2026-12-06). 3,000 series a cell.
Seasonal series are NOT simulated. Reads scanner.yaml only. Writes its own stdout.
"""
import datetime as dt
import os
import sys

import numpy as np
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d3_reproduce as rp  # noqa: E402

N_SERIES = 3000
A6_OUT = "C:/Users/Shared/Documents/erw-w2/docs/reviews/analysis-model-audit-2026-11-26/a6.out.txt"


class S:
    pass


def make(kind, n, rng):
    """a6_scanner_null.py's make(), with the length as an argument."""
    if kind == "iid":
        return np.exp(0.3 * rng.standard_normal(n)) * 100
    if kind == "ar":
        x = np.zeros(n)
        e = 0.3 * rng.standard_normal(n)
        for i in range(1, n):
            x[i] = 0.9 * x[i - 1] + e[i]
        return np.exp(x) * 100
    return np.clip(100 + 15 * rng.standard_t(3, n), 1, None)


def series(v, days, grain, table="audit_sim"):
    s = S()
    s.table, s.key, s.days, s.v, s.lo, s.hi, s.unit, s.grain, s.sub, s.source = table, {"entity": "sim", "variable": "x"}, days, v, v, v, "MW", grain, False, "sim"
    return s


def main():
    with open(rp.CONFIG, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    print("PART 1: the copy checked against the audit's a6 (daily series, a6's seed and draw order)")
    a6 = {}
    with open(A6_OUT, encoding="utf-8") as f:
        for i, ln in enumerate(f, 1):
            p = ln.strip().split(",")
            if len(p) == 4 and p[0] in ("iid", "ar", "t3"):
                a6[(p[0], p[1])] = (p[2], i)
    rng = np.random.default_rng(102041)
    n_days = 2100
    start = np.datetime64("2020-01-01", "D")
    days = start + np.arange(n_days).astype("timedelta64[D]")
    scan_date = str((days[-1] + np.timedelta64(int(cfg["settle_days_default"]), "D")).astype(dt.date))
    ok = True
    for kind in ("iid", "ar", "t3"):
        hits = {"record": 0, "weekly": 0}
        for _ in range(N_SERIES):
            s = series(make(kind, n_days, rng), days, "daily")
            n, f = rp.settled(s, cfg, scan_date)
            if rp.rule_record(s, cfg, scan_date, n, f):
                hits["record"] += 1
            if rp.rule_weekly(s, cfg, scan_date, n, f):
                hits["weekly"] += 1
        for rule in ("record", "weekly"):
            mine = f"{hits[rule] / N_SERIES:.4f}"
            theirs, line = a6[(kind, rule)]
            ok &= mine == theirs
            print(f"  {kind:<4} {rule:<7} my copy {mine} ({hits[rule]} of {N_SERIES}); a6.out.txt line {line}: {theirs}; {'same' if mine == theirs else 'DIFFERENT'}")
    print(f"  scan date {scan_date}; the copied rule_record and rule_weekly give a6's shares: {ok}")

    print()
    print("PART 2: monthly series with nothing in them, the record rule, one scan dated 2026-12-06 (SIMULATED; this review's addition)")
    print(f"  thresholds: record_min_points monthly {cfg['record_min_points']['monthly']}, record_stood_points monthly {cfg['record_stood_points']['monthly']}, "
          f"record_min_margin_sigmas {cfg['record_min_margin_sigmas']}, fresh_days monthly {cfg['fresh_days']['monthly']}, settle days {cfg['settle_days_default']}")
    scan = "2026-12-06"
    rng = np.random.default_rng(80503)
    print("  kind  history points  newest month  fresh months  series  flagged  per 1,000  (binomial standard error per 1,000)  high  low")
    rows = []
    for last in ("2026-07", "2026-09", "2026-11"):
        for hist in (61, 114, 138, 306):
            for kind in ("iid", "ar", "t3"):
                # the month starts ending at `last`; the fresh count is what settled() itself returns
                probe = np.arange(np.datetime64(last, "M") - 400, np.datetime64(last, "M") + 1).astype("datetime64[D]")
                sp = series(np.arange(len(probe), dtype=float), probe, "monthly")
                n0, f0 = rp.settled(sp, cfg, scan)
                k = n0 - f0
                months = np.arange(np.datetime64(last, "M") - (hist + k - 1), np.datetime64(last, "M") + 1).astype("datetime64[D]")
                flagged = hi = lo = 0
                for _ in range(N_SERIES):
                    s = series(make(kind, len(months), rng), months, "monthly")
                    n, f = rp.settled(s, cfg, scan)
                    assert f == hist and n == len(months), (n, f, hist)
                    got = rp.rule_record(s, cfg, scan, n, f)
                    flagged += bool(got)
                    hi += any(g["direction"] == "high" for g in got)
                    lo += any(g["direction"] == "low" for g in got)
                p = flagged / N_SERIES
                se = (p * (1 - p) / N_SERIES) ** 0.5
                rows.append((kind, hist, last, k, p))
                print(f"  {kind:<4}  {hist:>14}  {last:>12}  {k:>12}  {N_SERIES:>6}  {flagged:>7}  {1000 * p:>9.1f}  ({1000 * se:.1f})  {hi:>4}  {lo:>4}")
    print()
    vals = [1000 * r[4] for r in rows]
    print(f"  over the {len(rows)} cells: min {min(vals):.1f}, max {max(vals):.1f} per 1,000 series")
    for kind in ("iid", "ar", "t3"):
        v = [1000 * r[4] for r in rows if r[0] == kind]
        print(f"    {kind}: min {min(v):.1f}, max {max(v):.1f}")
    for last in ("2026-07", "2026-09", "2026-11"):
        v = [1000 * r[4] for r in rows if r[2] == last]
        print(f"    newest month {last}: min {min(v):.1f}, max {max(v):.1f}")
    v = [1000 * r[4] for r in rows if r[1] == 114 and r[2] == "2026-09"]
    print(f"    the cell nearest the real flags' median (114 history points, newest month September): {dict(zip(('iid', 'ar', 't3'), [round(x, 1) for x in v]))}")
    real = 1000 * 199 / 37863
    print(f"  the real rate to set beside it (d3_days.out, 2026-12-06): 199 record flags over 37,863 series scanned in tables whose interval is P1M = {real:.3f} per 1,000")
    print(f"    real over simulated, that cell: {dict(zip(('iid', 'ar', 't3'), [round(real / x, 2) for x in v]))}")
    print(f"    real over simulated, the lowest cell ({min(vals):.1f}): {real / min(vals):.2f}; the highest cell ({max(vals):.1f}): {real / max(vals):.2f}")
    below = sum(1 for x in vals if x < real)
    print(f"    cells whose simulated rate is under the real rate: {below} of {len(vals)}; at or over it: {len(vals) - below}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
