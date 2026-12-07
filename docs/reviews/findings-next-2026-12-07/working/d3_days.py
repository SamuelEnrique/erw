#!/usr/bin/env python3
"""D3, parts 1 and 2: every held day of the daily scanner, its counts, its flags by rule and per 1,000 series scanned,
beside the rates the audit of 26 November measured on simulated series (finding 10, a6.out.txt).

Reads only:
  C:/Users/Shared/Documents/erw/runs/scanner/<day>/{scan_summary,flags,suppressed,drafts}.json
  C:/Users/Shared/Documents/erw/runs/findings_worker.log
  C:/Users/Shared/Documents/erw/warehouse/metadata/coverage.csv           (the table's interval, for the grain split)
  C:/Users/Shared/Documents/erw-w2/docs/reviews/analysis-model-audit-2026-11-26/a6.out.txt
Writes: d3_days.csv beside this script (one row a day) and its own stdout. Nothing else.
"""
import csv
import json
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "C:/Users/Shared/Documents/erw/runs/scanner"
LOG = "C:/Users/Shared/Documents/erw/runs/findings_worker.log"
COVERAGE = "C:/Users/Shared/Documents/erw/warehouse/metadata/coverage.csv"
A6 = "C:/Users/Shared/Documents/erw-w2/docs/reviews/analysis-model-audit-2026-11-26/a6.out.txt"
RULES = ("record", "negative", "spike", "weekly", "pair")
DONE = re.compile(r"done: scan of (\d{4}-\d{2}-\d{2}): (\d+) tables, (\d+) series, (\d+) flags, (\d+) suppressed by known faults, (\d+) drafts, (\d+) added, ([0-9.]+) s")


def load(day, name):
    p = os.path.join(BASE, day, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def flag_grain(fl):
    """The grain of a flag, from the words the scanner wrote in it (statistic, and the series' freq)."""
    st = fl.get("statistic", "")
    if st in ("daily mean", "daily value", "7-day mean residual") or st.startswith("the mean of the newest 7 days"):
        return "daily"
    if st == "weekly value" or st.startswith("the newest week"):
        return "weekly"
    if st == "monthly value":
        return "monthly"
    if st == "yearly value":
        return "yearly"
    if st.startswith("the day's"):
        return "daily"
    return "other:" + st[:30]


def interval_grain(iv):
    f = (iv or "").upper()
    if f.startswith("PT") or f == "P1D":
        return "daily"
    return {"P1W": "weekly", "P7D": "weekly", "P1M": "monthly", "P1Y": "yearly"}.get(f, "other (" + (iv or "blank") + ")")


def read_log():
    out = {}
    with open(LOG, encoding="utf-8", errors="replace") as f:
        for i, ln in enumerate(f, 1):
            m = DONE.search(ln)
            if m:
                d = m.group(1)
                out.setdefault(d, []).append({"line": i, "tables": int(m.group(2)), "series": int(m.group(3)), "flags": int(m.group(4)),
                                              "suppressed": int(m.group(5)), "drafts": int(m.group(6)), "added": int(m.group(7)), "seconds": float(m.group(8))})
    return out


def read_a6():
    """{(kind, rule): (share, the file's line number)} from the audit's a6.out.txt."""
    out = {}
    with open(A6, encoding="utf-8") as f:
        for i, ln in enumerate(f, 1):
            p = ln.strip().split(",")
            if len(p) == 4 and p[0] in ("iid", "ar", "t3"):
                out[(p[0], p[1])] = (float(p[2]), i)
    return out


def rng(vals):
    vals = [v for v in vals if v is not None]
    return f"min {min(vals):g}, median {statistics.median(vals):g}, max {max(vals):g}" if vals else "none"


def main():
    days = sorted(d for d in os.listdir(BASE) if os.path.isdir(os.path.join(BASE, d)))
    log = read_log()
    a6 = read_a6()
    with open(COVERAGE, encoding="utf-8", newline="") as f:
        head = [ln for ln in f if not ln.startswith("#")]
    cov = {r["table"]: r for r in csv.DictReader(head)}

    print("PART 1: every day held")
    print(f"folder {BASE}: {len(days)} days, {days[0]} to {days[-1]}")
    missing_days = []
    import datetime as dt
    d0, d1 = dt.date.fromisoformat(days[0]), dt.date.fromisoformat(days[-1])
    d = d0
    while d <= d1:
        if d.isoformat() not in days:
            missing_days.append(d.isoformat())
        d += dt.timedelta(days=1)
    print(f"calendar days from {days[0]} to {days[-1]} with no folder: {missing_days}")
    print(f"log {LOG}: {sum(len(v) for v in log.values())} 'done: scan of' lines, {len(log)} distinct days; days in the log with no folder: {sorted(set(log) - set(days))}; folder days with no log line: {len(set(days) - set(log))}")
    print()
    rows = []
    hdr = ("day", "computed_at", "tables", "seen", "scanned", "pairs", "flags", "suppr", "drafts", "rec", "neg", "spk", "wk", "pair", "flags/1000", "log_lines", "log_last(t,s,f,sup,d)", "added_sum", "log=file")
    print("  ".join(hdr))
    for day in days:
        sm, fl, su, dr = load(day, "scan_summary.json"), load(day, "flags.json"), load(day, "suppressed.json"), load(day, "drafts.json")
        by = {r: sum(1 for x in fl if x["rule"] == r) for r in RULES}
        other_rules = sorted({x["rule"] for x in fl} - set(RULES))
        assert not other_rules, other_rules
        chk = []
        if sm["flags_raised"] != len(fl):
            chk.append(f"summary flags_raised {sm['flags_raised']} != file {len(fl)}")
        if sm["flags_suppressed_by_known_faults"] != len(su):
            chk.append(f"summary suppressed {sm['flags_suppressed_by_known_faults']} != file {len(su)}")
        if sm["drafts"] != len(dr):
            chk.append(f"summary drafts {sm['drafts']} != file {len(dr)}")
        if sm["by_rule"] != by:
            chk.append(f"summary by_rule {sm['by_rule']} != counted {by}")
        if sm["scan_date"] != day:
            chk.append(f"scan_date {sm['scan_date']} != folder")
        lg = log.get(day, [])
        last = lg[-1] if lg else None
        same = "no log line" if not last else ("yes" if (last["tables"], last["series"], last["flags"], last["suppressed"], last["drafts"]) ==
                                               (sm["tables_scanned"], sm["series_scanned"], len(fl), len(su), len(dr)) else "NO")
        row = {"day": day, "computed_at": sm.get("computed_at", ""), "tables_scanned": sm["tables_scanned"], "series_seen": sm["series_seen"],
               "series_scanned": sm["series_scanned"], "pairs_tested": sm.get("pairs_tested"), "flags": len(fl), "suppressed": len(su), "drafts": len(dr),
               **{"flags_" + r: by[r] for r in RULES},
               "flags_per_1000_scanned": round(1000 * len(fl) / sm["series_scanned"], 3),
               **{f"{r}_per_1000_scanned": round(1000 * by[r] / sm["series_scanned"], 3) for r in RULES},
               "log_lines": len(lg), "log_last_tables": last["tables"] if last else "", "log_last_series": last["series"] if last else "",
               "log_last_flags": last["flags"] if last else "", "log_last_suppressed": last["suppressed"] if last else "",
               "log_last_drafts": last["drafts"] if last else "", "log_added_sum": sum(x["added"] for x in lg) if lg else "",
               "log_matches_files": same, "seconds": sm.get("seconds"), "scanner_version": sm.get("scanner_version"),
               "chance_in_summary": json.dumps(sm.get("flags_expected_by_chance")) if sm.get("flags_expected_by_chance") else "", "checks": "; ".join(chk)}
        rows.append(row)
        print("  ".join(str(x) for x in (day, row["computed_at"], row["tables_scanned"], row["series_seen"], row["series_scanned"], row["pairs_tested"], len(fl), len(su), len(dr),
                                         by["record"], by["negative"], by["spike"], by["weekly"], by["pair"], row["flags_per_1000_scanned"], len(lg),
                                         (f"{last['tables']},{last['series']},{last['flags']},{last['suppressed']},{last['drafts']}" if last else "-"),
                                         row["log_added_sum"] if lg else "-", same)) + (("   CHECK: " + row["checks"]) if chk else ""))
    with open(os.path.join(HERE, "d3_days.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print()
    print("internal checks that failed (summary against its own files):", sum(1 for r in rows if r["checks"]))
    print("scanner versions held:", sorted({r["scanner_version"] for r in rows}))
    print()
    print("ranges over the", len(rows), "days (scan_summary.json and the files' lengths):")
    for k in ("tables_scanned", "series_seen", "series_scanned", "pairs_tested", "flags", "suppressed", "drafts", "flags_per_1000_scanned"):
        print(f"  {k}: {rng([r[k] for r in rows])}")
    added = [(d, x["added"], x["line"]) for d, v in sorted(log.items()) for x in v]
    print(f"  added (the log only; {len(added)} lines): total {sum(a for _, a, _ in added)}; lines with added > 0: {[(d, a, 'log line ' + str(ln)) for d, a, ln in added if a]}")
    print("  days whose log line differs from the files (a later run of the day rewrote the folder):", [r["day"] for r in rows if r["log_matches_files"] == "NO"])
    print("  days with more than one log line:", {d: len(v) for d, v in log.items() if len(v) > 1})
    print()
    for label, sel in (("last 5 days held", rows[-5:]), ("days of 463 tables", [r for r in rows if r["tables_scanned"] == 463]),
                       ("days of 400 tables or more", [r for r in rows if r["tables_scanned"] >= 400]), ("days under 130 tables", [r for r in rows if r["tables_scanned"] < 130])):
        print(f"{label} ({len(sel)} days, {sel[0]['day']} to {sel[-1]['day']}):")
        for k in ("tables_scanned", "series_scanned", "flags", "suppressed", "drafts", "flags_per_1000_scanned"):
            print(f"  {k}: {rng([r[k] for r in sel])}")

    print()
    print("=" * 110)
    print("PART 2: flags by rule, per 1,000 series scanned, beside the audit's simulated rates")
    print(f"the audit's file {A6}:")
    with open(A6, encoding="utf-8") as f:
        for i, ln in enumerate(f, 1):
            print(f"  line {i}: {ln.rstrip()}")
    print("  (share_of_series_flagged: of 3,000 simulated daily series of 2,100 days, one scan each; 0.0000 is 0 of 3,000, so under 0.33 per 1,000)")
    print()
    print("by rule by day, per 1,000 series scanned (flags.json counted by 'rule', over scan_summary.json 'series_scanned'):")
    print("  day         scanned  record  negative  spike  weekly  pair(per 1,000 series)  pair/pairs_tested")
    for r in rows:
        print(f"  {r['day']}  {r['series_scanned']:>7}  {r['record_per_1000_scanned']:>6}  {r['negative_per_1000_scanned']:>8}  {r['spike_per_1000_scanned']:>5}  {r['weekly_per_1000_scanned']:>6}  {r['pair_per_1000_scanned']:>6}"
              f"                 {r['flags_pair']}/{r['pairs_tested']}")
    print()
    kinds = (("iid", "independent lognormal days"), ("ar", "persistent days (log AR(1), rho 0.9)"), ("t3", "fat-tailed days (t, 3 df)"))
    groups = (("all 56 days", rows), ("days of 400 tables or more", [r for r in rows if r["tables_scanned"] >= 400]), ("last 5 days held", rows[-5:]), ("latest day " + rows[-1]["day"], rows[-1:]))
    for label, sel in groups:
        n_ser = sum(r["series_scanned"] for r in sel)
        print(f"{label}: {len(sel)} scans, {n_ser} series-scans in all")
        for rule in RULES + ("any",):
            n_fl = sum(r["flags"] if rule == "any" else r["flags_" + rule] for r in sel)
            real = 1000 * n_fl / n_ser
            per_day = [1000 * (r["flags"] if rule == "any" else r["flags_" + rule]) / r["series_scanned"] for r in sel]
            line = f"  {rule:<8} {n_fl:>6} flags, pooled {real:.3f} per 1,000 series scanned (by day: min {min(per_day):.3f}, median {statistics.median(per_day):.3f}, max {max(per_day):.3f})"
            if (kinds[0][0], rule) in a6:
                parts = []
                for k, _ in kinds:
                    share, ln = a6[(k, rule)]
                    sim = 1000 * share
                    parts.append(f"{k} {sim:.1f} (a6.out.txt line {ln}): " + (f"real/simulated {real / sim:.2f}" if sim > 0 else "simulated 0 of 3,000, ratio not defined"))
                line += "\n             simulated per 1,000: " + "; ".join(parts)
            else:
                line += "\n             simulated: the audit's a6 did not simulate this rule"
            print(line)
        print()
    print("NOTE: 'any' in the audit is the share of series with at least one flag; the real 'any' here is flags over series (a series can carry two flags). See d3_persist.py for series counted once.")

    print()
    print("the latest day's flags by grain (the flag's own 'statistic'), and the series scanned by the table's interval in coverage.csv")
    day = days[-1]
    sm, fl = load(day, "scan_summary.json"), load(day, "flags.json")
    scanned_by, tables_by, no_cov = {}, {}, []
    for t in sm["tables"]:
        c = cov.get(t["table"])
        if c is None:
            no_cov.append(t["table"])
            g = "not in coverage.csv today"
        else:
            g = interval_grain(c.get("interval", ""))
        scanned_by[g] = scanned_by.get(g, 0) + t["scanned"]
        tables_by[g] = tables_by.get(g, 0) + 1
    fl_by = {}
    for x in fl:
        g = flag_grain(x)
        fl_by.setdefault(g, {}).setdefault(x["rule"], 0)
        fl_by[g][x["rule"]] += 1
    # the flags' tables by coverage interval too, so numerator and denominator are split the same way
    fl_by_cov = {}
    mixed = 0
    for x in fl:
        c = cov.get(x["table"])
        g = interval_grain(c.get("interval", "")) if c else "not in coverage.csv today"
        fl_by_cov.setdefault(g, {}).setdefault(x["rule"], 0)
        fl_by_cov[g][x["rule"]] += 1
        if g != flag_grain(x):
            mixed += 1
    print(f"  day {day}: sum of tables[].scanned {sum(t['scanned'] for t in sm['tables'])} against series_scanned {sm['series_scanned']}; tables of the run not in coverage.csv today: {no_cov}")
    print("  flags by the flag's own grain:", json.dumps(fl_by, sort_keys=True))
    print(f"  flags whose own grain differs from their table's interval in coverage.csv: {mixed}")
    print("  grain (table interval)        tables  series scanned  flags by rule                         flags per 1,000 scanned")
    for g in sorted(scanned_by, key=lambda k: -scanned_by[k]):
        n = sum(fl_by_cov.get(g, {}).values())
        rate = f"{1000 * n / scanned_by[g]:.3f}" if scanned_by[g] else "no series"
        print(f"  {g:<28}  {tables_by[g]:>6}  {scanned_by[g]:>14}  {json.dumps(fl_by_cov.get(g, {}), sort_keys=True):<36}  {rate}")
    print()
    print("  the simulated series of a6 are daily (grain 'daily', 2,100 days). Daily-interval tables of the latest day, by rule, against a6:")
    g = "daily"
    for rule in ("record", "spike", "weekly"):
        n = fl_by_cov.get(g, {}).get(rule, 0)
        real = 1000 * n / scanned_by[g]
        parts = []
        for k, _ in kinds:
            share, ln = a6[(k, rule)]
            sim = 1000 * share
            parts.append(f"{k} {sim:.1f} (line {ln}): " + (f"ratio {real / sim:.2f}" if sim > 0 else "simulated 0 of 3,000"))
        print(f"    {rule:<7} {n} flags over {scanned_by[g]} series scanned = {real:.3f} per 1,000; simulated: " + "; ".join(parts))
    if sm.get("flags_expected_by_chance"):
        print()
        print(f"  the run's own scan_summary.json 'flags_expected_by_chance' on {day}: {json.dumps(sm['flags_expected_by_chance'])} against flags raised {sm['flags_raised']}")
        for k, v in sm["flags_expected_by_chance"].items():
            print(f"    {k}: raised/expected {sm['flags_raised'] / v:.2f}")
    first_chance = next((r["day"] for r in rows if r["chance_in_summary"]), None)
    print(f"  first held day whose scan_summary.json carries flags_expected_by_chance: {first_chance}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
