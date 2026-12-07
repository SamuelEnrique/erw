#!/usr/bin/env python3
"""D3, parts 3 and 4: persistence of the latest day's flags over the earlier days held, the tables with the most
flags, and the flags suppressed by known faults.

Reads only C:/Users/Shared/Documents/erw/runs/scanner/<day>/{flags,suppressed,scan_summary}.json.
Writes: d3_persist_by_day.csv beside this script, and its own stdout. No value of a series is printed here: counts,
tables, rules and dates only.
"""
import collections
import csv
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "C:/Users/Shared/Documents/erw/runs/scanner"


def load(day, name):
    with open(os.path.join(BASE, day, name), encoding="utf-8") as f:
        return json.load(f)


def k_full(fl):
    """rule, table and the whole series key (the scanner's own flag_key)."""
    return fl["flag_key"]


def k_ev(fl):
    """rule, table, entity, variable: the key the task names."""
    return (fl["rule"], fl["table"], fl["series"].get("entity", ""), fl["series"].get("variable", ""))


def k_series(fl):
    return (fl["table"], fl["series_key"])


def main():
    days = sorted(d for d in os.listdir(BASE) if os.path.isdir(os.path.join(BASE, d)))
    flags = {d: load(d, "flags.json") for d in days}
    latest = days[-1]
    L = flags[latest]
    print("PART 3: persistence")
    print(f"latest day {latest}: {len(L)} flags; distinct flag_key {len({k_full(f) for f in L})}; distinct (rule, table, entity, variable) {len({k_ev(f) for f in L})}; "
          f"distinct series (table, series_key) {len({k_series(f) for f in L})}; distinct ids {len({f['id'] for f in L})}")
    two = collections.Counter(k_series(f) for f in L)
    print(f"  series of the latest day carrying more than one flag: {sum(1 for v in two.values() if v > 1)}")
    same_ev = collections.Counter(k_ev(f) for f in L)
    print(f"  (rule, table, entity, variable) keys shared by more than one flag of the latest day: {sum(1 for v in same_ev.values() if v > 1)} (they differ in node, market, freq or an extra key column)")
    print(f"  flags of the latest day marked draft: {sum(1 for f in L if f.get('draft'))}")
    print()
    Lfull, Lev, Lid = {k_full(f) for f in L}, {k_ev(f) for f in L}, {f["id"] for f in L}
    rows = []
    print("of the latest day's flags, how many were also flagged on each earlier day")
    print("  day         flags_that_day  same flag_key  same (rule,table,entity,variable)  same id (same date too)  share of latest (flag_key)")
    for d in days:
        F = flags[d]
        a, b, c = {k_full(f) for f in F}, {k_ev(f) for f in F}, {f["id"] for f in F}
        r = {"day": d, "flags_that_day": len(F), "latest_also_by_flag_key": len(Lfull & a), "latest_also_by_rule_table_entity_variable": len(Lev & b),
             "latest_also_by_id": len(Lid & c), "share_of_latest_by_flag_key": round(len(Lfull & a) / len(Lfull), 4)}
        rows.append(r)
        print(f"  {d}  {len(F):>14}  {r['latest_also_by_flag_key']:>13}  {r['latest_also_by_rule_table_entity_variable']:>33}  {r['latest_also_by_id']:>23}  {r['share_of_latest_by_flag_key']:.3f}")
    with open(os.path.join(HERE, "d3_persist_by_day.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print()
    print("flagged on every day of a window (same flag_key; the same count by (rule, table, entity, variable) in brackets; same id, that is the same flagged date, in braces)")
    for label, sel in (("all 56 days held", days), ("the days from 2026-10-22 (first day over 170 flags)", [d for d in days if d >= "2026-10-22"]),
                       ("the days from 2026-11-08 (first day near 200 flags)", [d for d in days if d >= "2026-11-08"]),
                       ("the last 30 days held", days[-30:]), ("the last 14 days held", days[-14:]), ("the last 7 days held", days[-7:]), ("the last 5 days held", days[-5:]),
                       ("the last 2 days held", days[-2:])):
        s_full = set.intersection(*[{k_full(f) for f in flags[d]} for d in sel])
        s_ev = set.intersection(*[{k_ev(f) for f in flags[d]} for d in sel])
        s_id = set.intersection(*[{f["id"] for f in flags[d]} for d in sel])
        s_ser = set.intersection(*[{k_series(f) for f in flags[d]} for d in sel])
        print(f"  {label} ({len(sel)} days, {sel[0]} to {sel[-1]}): {len(s_full)} [{len(s_ev)}] {{{len(s_id)}}}; distinct series {len(s_ser)}; of the latest day's {len(Lfull)} flag keys: {100 * len(s_full) / len(Lfull):.1f} percent")
    print()
    # how many of the held days each of the latest flags appears on, and when it was first seen
    n_days = {k: sum(1 for d in days if k in {k_full(f) for f in flags[d]}) for k in Lfull}
    keysets = {d: {k_full(f) for f in flags[d]} for d in days}
    idsets = {d: {f["id"] for f in flags[d]} for d in days}
    first_seen = {k: next(d for d in days if k in keysets[d]) for k in Lfull}
    vals = sorted(n_days.values())
    print(f"days (of {len(days)}) on which each of the latest day's {len(Lfull)} flag keys was flagged: min {vals[0]}, median {statistics.median(vals)}, max {vals[-1]}")
    hist = collections.Counter((v - 1) // 10 * 10 + 1 for v in vals)
    for lo in sorted(hist):
        print(f"  {lo} to {lo + 9} days: {hist[lo]}")
    print("first held day on which each of the latest day's flag keys was flagged:")
    fs = collections.Counter(first_seen.values())
    for d in sorted(fs):
        print(f"  {d}: {fs[d]}")
    print()
    print("new each day: flag ids and flag keys not seen on any earlier held day (the first day has no earlier day)")
    seen_id, seen_key = set(), set()
    print("  day         flags  new ids  new flag_keys  new by rule (ids)")
    news = []
    for d in days:
        F = flags[d]
        new_id = [f for f in F if f["id"] not in seen_id]
        new_key = {k_full(f) for f in F} - seen_key
        by = collections.Counter(f["rule"] for f in new_id)
        news.append((d, len(F), len(new_id), len(new_key)))
        print(f"  {d}  {len(F):>5}  {len(new_id):>7}  {len(new_key):>13}  {dict(by)}")
        seen_id |= {f["id"] for f in F}
        seen_key |= {k_full(f) for f in F}
    sel = [n for n in news if n[0] >= "2026-11-30"]
    print(f"  the days of 463 tables ({sel[0][0]} to {sel[-1][0]}, {len(sel)} days): new ids a day {[n[2] for n in sel]}, sum {sum(n[2] for n in sel)}")
    sel = [n for n in news if n[0] >= "2026-11-08"]
    print(f"  the days from 2026-11-08 ({len(sel)} days): new ids a day min {min(n[2] for n in sel)}, median {statistics.median(n[2] for n in sel)}, max {max(n[2] for n in sel)}, sum {sum(n[2] for n in sel)}")
    print(f"  distinct flag ids over all {len(days)} days: {len(seen_id)}; distinct flag keys: {len(seen_key)}")
    print()
    print("the latest day's flags by the month (or day) of the flagged point ('date'), with the scan date", latest)
    by_date = collections.Counter((f["date"][:7], f["statistic"] if f["rule"] != "weekly" else "weekly change", f["rule"]) for f in L)
    for k in sorted(by_date):
        print(f"  {k[0]}  {k[2]:<7} {k[1]:<16} {by_date[k]}")
    print("  direction:", dict(collections.Counter(f["direction"] for f in L)))
    hp = sorted(f["history"]["points"] for f in L if f["rule"] == "record" and f["statistic"] == "monthly value")
    print(f"  history points of the {len(hp)} monthly record flags ('history.points'): min {hp[0]}, lower quartile {hp[len(hp) // 4]}, median {statistics.median(hp)}, upper quartile {hp[3 * len(hp) // 4]}, max {hp[-1]}")
    ms = sorted(f["compared"]["margin_sigmas"] for f in L if f["rule"] == "record")
    print(f"  margin in robust standard deviations of the {len(ms)} record flags ('compared.margin_sigmas'): min {ms[0]}, lower quartile {ms[len(ms) // 4]}, median {statistics.median(ms)}, upper quartile {ms[3 * len(ms) // 4]}, max {ms[-1]}")
    for a, b in ((0.5, 1), (1, 2), (2, 5), (5, 50), (50, float("inf"))):
        print(f"    margin_sigmas from {a} to under {b}: {sum(1 for v in ms if a <= v < b)}")
    st = sorted(f["compared"]["stood_points"] for f in L if f["rule"] == "record")
    print(f"  points the old record stood ('compared.stood_points'): min {st[0]}, median {statistics.median(st)}, max {st[-1]}")
    print(f"  record flags with a 'held_record' beside the record until now (a fresh point before had already beaten the held record): {sum(1 for f in L if f['rule'] == 'record' and 'held_record' in f['compared'])}")
    print()
    sm = load(latest, "scan_summary.json")
    scanned = {t["table"]: t for t in sm["tables"]}
    by_table = collections.Counter(f["table"] for f in L)
    print(f"tables with the most flags on {latest} (flags.json 'table'; series scanned from scan_summary.json 'tables[].scanned')")
    print(f"  tables with at least one flag: {len(by_table)} of {sm['tables_scanned']} scanned; tables with series scanned > 0: {sum(1 for t in sm['tables'] if t['scanned'] > 0)}")
    print("  rank  table                                              flags  share of the day's flags  cumulative  series scanned  flags per 1,000 scanned  rules")
    cum = 0
    for i, (t, n) in enumerate(by_table.most_common(), 1):
        cum += n
        rules = dict(collections.Counter(f["rule"] for f in L if f["table"] == t))
        sc = scanned[t]["scanned"]
        if i <= 10 or n >= 3:
            print(f"  {i:>4}  {t:<50} {n:>5}  {100 * n / len(L):>23.1f}%  {100 * cum / len(L):>9.1f}%  {sc:>14}  {1000 * n / sc:>23.2f}  {rules}")
    print(f"  the flag counts by table in full: {by_table.most_common()}")
    chk = [(t, by_table[t], scanned[t]["flags"]) for t in by_table if by_table[t] != scanned[t]["flags"]]
    print(f"  tables whose count in flags.json differs from scan_summary.json 'tables[].flags' (the summary counts before repeats and suppression): {chk}")
    print()
    pref = collections.Counter(f["table"].split("_")[0] for f in L)
    print("  by the first word of the table's name:", pref.most_common())
    src = collections.Counter(f.get("source", "").split(":")[0] for f in L)
    print("  by the publisher prefix of the flag's 'source':", src.most_common())
    geo = collections.Counter(bool(f.get("geo")) for f in L)
    print("  flags with a 'geo' value:", dict(geo))

    print()
    print("=" * 110)
    print("PART 4: the flags suppressed by known faults (suppressed.json)")
    S = load(latest, "suppressed.json")
    print(f"{latest}: {len(S)} suppressed flags")
    by_reason = collections.defaultdict(list)
    for f in S:
        by_reason[f.get("suppressed_by", "(no suppressed_by)")].append(f)
    for reason, fs_ in sorted(by_reason.items(), key=lambda kv: -len(kv[1])):
        print(f"  {reason}: {len(fs_)}")
        for (t, r), n in sorted(collections.Counter((f["table"], f["rule"]) for f in fs_).items()):
            print(f"      {t} ({r}): {n}")
        ents = collections.Counter(f["series"].get("entity", "") for f in fs_)
        print(f"      entities: {dict(ents)}")
        print(f"      flagged dates: {dict(collections.Counter(f['date'] for f in fs_))}")
    print(f"  by rule: {dict(collections.Counter(f['rule'] for f in S))}; by table: {dict(collections.Counter(f['table'] for f in S))}")
    print()
    print("over all days held: suppressed by reason, days on which the reason appears, and its tables")
    allr = collections.defaultdict(lambda: {"days": set(), "n": 0, "tables": collections.Counter(), "rules": collections.Counter(), "keys": set()})
    per_day = {}
    for d in days:
        Sd = load(d, "suppressed.json")
        per_day[d] = len(Sd)
        for f in Sd:
            a = allr[f.get("suppressed_by", "(no suppressed_by)")]
            a["days"].add(d)
            a["n"] += 1
            a["tables"][f["table"]] += 1
            a["rules"][f["rule"]] += 1
            a["keys"].add(k_full(f))
    for reason, a in sorted(allr.items(), key=lambda kv: -kv[1]["n"]):
        ds = sorted(a["days"])
        print(f"  {reason}: {a['n']} flag-days on {len(ds)} days ({ds[0]} to {ds[-1]}); distinct flag keys {len(a['keys'])}; rules {dict(a['rules'])}")
        print(f"      tables (flag-days): {dict(a['tables'])}")
    Sfull = {k_full(f) for f in S}
    every = set.intersection(*[{k_full(f) for f in load(d, 'suppressed.json')} for d in days])
    print(f"  suppressed flag keys present on every one of the {len(days)} days: {len(every)}; of the latest day's {len(Sfull)} suppressed keys, on every day: {len(Sfull & every)}")
    print(f"  suppressed a day: min {min(per_day.values())}, median {statistics.median(per_day.values())}, max {max(per_day.values())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
