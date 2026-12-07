#!/usr/bin/env python3
"""D3: the few derived figures the report states that no other script prints, and the by-day table in markdown.

Reads d3_days.csv (written by d3_days.py from the run files), the latest day's scan_summary.json and flags.json, and
C:/Users/Shared/Documents/erw/warehouse/metadata/coverage.csv. Writes its own stdout.
"""
import csv
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "C:/Users/Shared/Documents/erw/runs/scanner"
COVERAGE = "C:/Users/Shared/Documents/erw/warehouse/metadata/coverage.csv"
# findings_scanner.py line 860, CHANCE_SHARE (the audit's a6 'any' shares, to five decimals)
CHANCE_SHARE = {"independent days": 0.00066, "persistent days": 0.00434, "fat-tailed days": 0.00534}


def main():
    with open(os.path.join(HERE, "d3_days.csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    print("the by-day table (markdown), from d3_days.csv")
    print("| Day | Tables scanned | Series scanned | Flags | Record | Spike | Weekly | Flags per 1,000 series | Suppressed | Drafts | Added (log) | Log line against the files |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        added = r["log_added_sum"] if r["log_lines"] != "0" else "no line"
        agree = {"yes": "same", "NO": f"differs (log: {r['log_last_tables']} tables, {r['log_last_series']} series, {r['log_last_flags']} flags, {r['log_last_suppressed']} suppressed, {r['log_last_drafts']} drafts)",
                 "no log line": "no line"}[r["log_matches_files"]]
        print(f"| {r['day']} | {r['tables_scanned']} | {int(r['series_scanned']):,} | {r['flags']} | {r['flags_record']} | {r['flags_spike']} | {r['flags_weekly']} | {float(r['flags_per_1000_scanned']):.2f} | {r['suppressed']} | {r['drafts']} | {added} | {agree} |")
    print()
    print("negative flags over all days:", sum(int(r["flags_negative"]) for r in rows), "; pair flags over all days:", sum(int(r["flags_pair"]) for r in rows))
    print("days:", len(rows), "; days with a log line:", sum(1 for r in rows if r["log_lines"] != "0"), "; days where the last log line equals the files:", sum(1 for r in rows if r["log_matches_files"] == "yes"),
          "; differs:", sum(1 for r in rows if r["log_matches_files"] == "NO"), "; no line:", sum(1 for r in rows if r["log_matches_files"] == "no log line"))
    print("added, summed over the log's lines:", sum(int(r["log_added_sum"]) for r in rows if r["log_lines"] != "0"))
    print("drafts a day (files): sum", sum(int(r["drafts"]) for r in rows), "draft-days")
    print()
    latest = rows[-1]["day"]
    with open(os.path.join(BASE, latest, "scan_summary.json"), encoding="utf-8") as f:
        sm = json.load(f)
    with open(os.path.join(BASE, latest, "flags.json"), encoding="utf-8") as f:
        fl = json.load(f)
    with open(COVERAGE, encoding="utf-8", newline="") as f:
        cov = {r["table"]: r for r in csv.DictReader(ln for ln in f if not ln.startswith("#"))}
    monthly = sum(t["scanned"] for t in sm["tables"] if cov[t["table"]]["interval"].upper() == "P1M")
    daily = sum(t["scanned"] for t in sm["tables"] if cov[t["table"]]["interval"].upper().startswith("PT") or cov[t["table"]]["interval"].upper() == "P1D")
    tot = sm["series_scanned"]
    print(f"{latest}: series scanned {tot}; in tables of interval P1M {monthly} ({100 * monthly / tot:.1f} percent); in tables of a daily or sub-daily interval {daily} ({100 * daily / tot:.1f} percent); other {tot - monthly - daily} ({100 * (tot - monthly - daily) / tot:.1f} percent)")
    print(f"  series seen {sm['series_seen']}; stale {sm['stale']}; too short or nearly constant {sm['too_short']}; no grain {sm['no_grain']}; paused {sm['paused']}; source change {sm['source_change']}; key incomplete {sm['key_incomplete']}; "
          f"projected rows left out {sm.get('projected_rows')}; repeats of a source table {sm['repeats_of_a_source_table']}; repeats by lineage {len(sm['repeats_by_lineage'])}; pairs tested {sm['pairs_tested']}")
    print(f"  tables not scanned {len(sm['not_scanned'])}; public tables that are not series {len(sm['public_tables_not_series'])}; tables scanned with at least one series scanned {sum(1 for t in sm['tables'] if t['scanned'] > 0)} of {sm['tables_scanned']}")
    print(f"  the run's own flags_expected_by_chance: {sm['flags_expected_by_chance']}; CHANCE_SHARE x series_scanned: " + str({k: round(v * tot, 1) for k, v in CHANCE_SHARE.items()}))
    print(f"  the same shares on the {daily} series of daily-interval tables: " + str({k: round(v * daily, 1) for k, v in CHANCE_SHARE.items()}) + f"; flags raised in those tables: {sum(1 for x in fl if cov[x['table']]['interval'].upper().startswith('PT') or cov[x['table']]['interval'].upper() == 'P1D')}")
    print(f"  the same shares on the {monthly} series of monthly-interval tables (a6 simulated no monthly series; arithmetic only): " + str({k: round(v * monthly, 1) for k, v in CHANCE_SHARE.items()}) + f"; flags raised in those tables: {sum(1 for x in fl if cov[x['table']]['interval'].upper() == 'P1M')}")
    july = sum(1 for x in fl if x["date"][:7] == "2026-07")
    print(f"  flags dated July 2026: {july} of {len(fl)} ({100 * july / len(fl):.1f} percent); record flags {sum(1 for x in fl if x['rule'] == 'record')}; monthly record flags {sum(1 for x in fl if x['statistic'] == 'monthly value')}")
    print(f"  high {sum(1 for x in fl if x['direction'] == 'high')}, low {sum(1 for x in fl if x['direction'] == 'low')}")
    days = [r["day"] for r in rows]
    keysets = []
    for d in days:
        with open(os.path.join(BASE, d, "flags.json"), encoding="utf-8") as f:
            keysets.append({x["flag_key"] for x in json.load(f)})
    every = set.intersection(*keysets)
    print(f"  flag keys raised on every one of the {len(days)} days: {len(every)}; their table, rule, grain and the flagged date on the latest day (no value printed):")
    for x in sorted((x for x in fl if x["flag_key"] in every), key=lambda x: (x["table"], x["date"])):
        print(f"    {x['table']}, {x['rule']}, {x['statistic']}, flagged date {x['date']}, direction {x['direction']}")
    late = [r for r in rows if r["day"] >= "2026-11-08"]
    print(f"  days from 2026-11-08: {len(late)}; series-scans {sum(int(r['series_scanned']) for r in late)}; flags per 1,000 by day: min {min(float(r['flags_per_1000_scanned']) for r in late)}, median {statistics.median(float(r['flags_per_1000_scanned']) for r in late)}, max {max(float(r['flags_per_1000_scanned']) for r in late)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
