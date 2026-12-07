#!/usr/bin/env python3
"""D3, four small additions, each read only:
  A. turnover: the flags that left and entered between consecutive held days, by the month of the flagged point; and
     the last scan date on which a monthly point of July 2026 is still "fresh" by the code's settled().
  B. the latest day's flags on a held grid's series (ISO-NE, MISO, NYISO, SPP) and in tables license_status.csv marks
     "license needed": counts and tables only, no figure.
  C. draft 3's month in its own table: the other "hours" variables of the same entity (ERCOT, not a held grid).
  D. the daily chart: the arithmetic of the audit's finding 8 (the largest of N scores) on the latest day's watch scores.
Imports only this folder's own d3_drafts.py and d3_reproduce.py (their functions; their main() is not run).
"""
import collections
import csv
import json
import math
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d3_drafts as dd  # noqa: E402
import d3_reproduce as rp  # noqa: E402

BASE = dd.BASE
META = dd.META
OUT_DIR = dd.OUT_DIR


def load(day, name):
    with open(os.path.join(BASE, day, name), encoding="utf-8") as f:
        return json.load(f)


def binom_tail(n, k, p):
    """P(at least k of n) with success probability p."""
    return sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k, n + 1))


def main():
    days = sorted(d for d in os.listdir(BASE) if os.path.isdir(os.path.join(BASE, d)))
    latest = days[-1]
    flags = {d: load(d, "flags.json") for d in days}

    print("A. TURNOVER between consecutive held days (flag ids; the month is the flagged point's 'date')")
    print("  from        to          flags_from  flags_to  left  entered  left by month of the flagged point      entered by month")
    for a, b in zip(days, days[1:]):
        A, B = {f["id"]: f for f in flags[a]}, {f["id"]: f for f in flags[b]}
        left, ent = [A[k] for k in A if k not in B], [B[k] for k in B if k not in A]
        if len(left) >= 5 or len(ent) >= 5:
            lm = dict(sorted(collections.Counter(f["date"][:7] for f in left).items()))
            em = dict(sorted(collections.Counter(f["date"][:7] for f in ent).items()))
            print(f"  {a}  {b}  {len(A):>10}  {len(B):>8}  {len(left):>4}  {len(ent):>7}  {lm}   {em}")
            if len(left) >= 5:
                print(f"      left by table: {collections.Counter(f['table'] for f in left).most_common(6)}; by rule {dict(collections.Counter(f['rule'] for f in left))}")
            if len(ent) >= 5:
                print(f"      entered by table: {collections.Counter(f['table'] for f in ent).most_common(6)}; by rule {dict(collections.Counter(f['rule'] for f in ent))}")
    print("  (pairs with fewer than 5 flags leaving and fewer than 5 entering are not listed)")
    print()
    cfg_path = rp.CONFIG
    import yaml
    with open(cfg_path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    class S:
        pass
    s = S()
    s.table, s.grain = "any_monthly_table", "monthly"
    s.days = np.array(["2025-01-01", "2025-02-01", "2026-05-01", "2026-06-01", "2026-07-01"], dtype="datetime64[D]")
    print(f"  by the copied settled() with fresh_days monthly = {cfg['fresh_days']['monthly']} and settle days {rp.settle_days(cfg, s.table)}: a series whose newest month is July 2026")
    last_fresh = None
    for k in range(0, 12):
        scan = str(np.datetime64(latest, "D") + np.timedelta64(k, "D"))
        n, f = rp.settled(s, cfg, scan)
        fresh = f is not None and str(s.days[n - 1]) == "2026-07-01"
        print(f"    scan of {scan}: July 2026 fresh: {fresh}")
        if fresh:
            last_fresh = scan
    L = flags[latest]
    by_month = collections.Counter(f["date"][:7] for f in L if f["statistic"] == "monthly value")
    print(f"  the last scan date on which a July 2026 point is fresh: {last_fresh}; the latest day's monthly record flags by month of the flagged point: {dict(sorted(by_month.items()))}")
    print("  (a series that also holds a later month keeps its fresh window: the rule then looks at the later months only, against a history that now includes July)")
    june = {d: sum(1 for f in flags[d] if f["date"][:7] == "2026-06") for d in ("2026-11-06", "2026-11-07", "2026-11-08", "2026-11-09") if d in flags}
    print(f"  the same step a month earlier: flags dated June 2026 by scan day: {june} (June's period ended 2026-06-30; 130 days later is 2026-11-07)")
    may = {d: sum(1 for f in flags[d] if f["date"][:7] == "2026-05") for d in days[:3]}
    print(f"  flags dated May 2026 on the first held days: {may}")

    print()
    print("=" * 110)
    print(f"B. the latest day's flags on a held grid's series, and in tables marked 'license needed' ({latest}; counts only)")
    cov = {r["table"]: r for r in dd.read_csv_rows(os.path.join(META, "coverage.csv"))}
    lic = {r["table"]: r for r in dd.read_csv_rows(os.path.join(META, "license_status.csv"))}
    hg = []
    for f in L:
        why = dd.held_grid(f["table"], f["series"], f.get("label", ""), cov.get(f["table"], {}).get("iso", ""))
        if why:
            hg.append((f["table"], f["rule"], f["series"].get("entity"), bool(f.get("draft")), why))
    print(f"  flags whose table, key or label names ISO-NE, MISO, NYISO or SPP: {len(hg)} of {len(L)}")
    for x in hg:
        print(f"    table {x[0]}, rule {x[1]}, entity {x[2]}, draft {x[3]} ({x[4]})")
    need = [(f["table"], f["rule"], f["series"].get("entity"), bool(f.get("draft")), lic[f["table"]].get("status"), lic[f["table"]].get("publishers")) for f in L if lic.get(f["table"], {}).get("status") == "license needed"]
    print(f"  flags in a table license_status.csv marks 'license needed': {len(need)}")
    for x in need:
        print(f"    table {x[0]}, rule {x[1]}, entity {x[2]}, draft {x[3]}, status {x[4]!r}, publishers {x[5]!r}")
    st = collections.Counter(lic.get(f["table"], {}).get("status", "(no row in license_status.csv)") for f in L)
    print(f"  the latest day's flags by their table's status in license_status.csv: {dict(st)}")
    S_ = load(latest, "suppressed.json")
    hs = sum(1 for f in S_ if dd.held_grid(f["table"], f["series"], f.get("label", ""), cov.get(f["table"], {}).get("iso", "")))
    print(f"  suppressed flags of the latest day on a held grid's series by the same test: {hs} of {len(S_)}")
    dr = load(latest, "drafts.json")
    print(f"  drafts of the latest day on a held grid's series: {sum(1 for d in dr if dd.held_grid(d['table_name'], d['flag']['series'], d['flag'].get('label', ''), cov.get(d['table_name'], {}).get('iso', '')))} of {len(dr)}; "
          f"drafts in a 'license needed' table: {[d['table_name'] for d in dr if lic.get(d['table_name'], {}).get('status') == 'license needed']}")

    print()
    print("=" * 110)
    print("C. draft 3's month in its own table (merchant_revenue_monthly, entity ercot:HB_HUBAVG, market ercot_rtm; ERCOT is not a held grid)")
    path = os.path.join(OUT_DIR, "merchant_revenue_monthly.csv")
    n_hdr, cols = rp.header_lines(path)
    df = pd.read_csv(path, skiprows=n_hdr, dtype=str, keep_default_na=False, usecols=["entity", "variable", "ts_utc", "value", "unit", "market", "ba"])
    e = df[(df["entity"] == "ercot:HB_HUBAVG") & (df["ts_utc"].str.slice(0, 7).isin(["2026-09", "2026-10", "2026-11"]))]
    hv = e[e["variable"].str.contains("hours")].sort_values(["variable", "ts_utc"])
    print(f"  rows read {len(df)} ({n_hdr} header lines skipped by count); the entity's variables holding 'hours', September to November 2026:")
    for v, g in hv.groupby("variable"):
        print(f"    {v} ({g['unit'].iloc[0]}): " + ", ".join(f"{t[:7]} {val}" for t, val in zip(g["ts_utc"], g["value"])))
    print(f"  hours in November 2026 by the calendar: {30 * 24}; the header's own line: 'File holds 9031 rows, 2018-06-01T00:00:00Z to 2026-11-01T00:00:00Z', retrieved 20261130T055830Z (the table was built on 30 November 05:58 UTC)")
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            if not ln.startswith("#"):
                break
            if ln.startswith("# Inputs per ISO"):
                print("  the header's line on the inputs, its ERCOT part: " + ln.split("; caiso:")[0].strip())
    print(f"  arithmetic only: 22 days of 24 hours plus one hour (the clock change of 1 November 2026) = {22 * 24 + 1}")
    print(f"  other entities' solar_hours in 2026-11 (ERCOT and CAISO only printed; held grids' rows counted, not printed):")
    o = df[(df["variable"] == "solar_hours") & (df["ts_utc"].str.slice(0, 7) == "2026-11")]
    for _, r in o.iterrows():
        if r["entity"].split(":")[0] in ("ercot", "caiso"):
            print(f"    {r['entity']} ({r['market']}): {r['value']}")
    print(f"    rows of other grids not printed: {sum(1 for x in o['entity'] if x.split(':')[0] not in ('ercot', 'caiso'))}")

    print()
    print("=" * 110)
    print("D. the daily chart and the audit's finding 8 (the largest of N scores)")
    for d in days[-5:]:
        p = os.path.join(BASE, d, "daily_chart.json")
        if not os.path.exists(p):
            continue
        c = load(d, "daily_chart.json")["candidates"]
        w = sorted((float(x.get("score", 0)) for x in c if x.get("source") == "watch"), reverse=True)
        sc = [x for x in c if x.get("source") == "scanner"]
        print(f"  {d}: {len(c)} candidates = {len(sc)} scanner + {len(w)} watch; scanner candidates with a plain name: {sum(1 for x in sc if dd.readable(x))}; watch scores {w}")
    c = load(latest, "daily_chart.json")["candidates"]
    w = sorted((float(x.get("score", 0)) for x in c if x.get("source") == "watch"), reverse=True)
    n = len(w)
    print(f"  latest day {latest}: {n} watch scores. Under the audit's assumption in finding 8 (no measure moved more than usual: each score uniform on 0 to 100, independent):")
    print(f"    P(the largest of {n} is at or above {w[0]}) = 1 - {w[0] / 100:.3f}^{n} = {1 - (w[0] / 100) ** n:.3f}")
    for k in (2, 3):
        p = 1 - w[k - 1] / 100
        print(f"    P(at least {k} of {n} are at or above {w[k - 1]}) = {binom_tail(n, k, p):.3f}")
    print("    (the rule shows the largest not shown before; on this day my copy of the rule, without the stories and the dismissed list, reaches the third: see d3_drafts.out)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
