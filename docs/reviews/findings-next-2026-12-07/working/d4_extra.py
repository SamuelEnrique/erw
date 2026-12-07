"""Part D, item D4 (chain 805): two hand checks beside d4_run.py. Reads only; prints only.

1. Draft 18 (the large-load minimum bill): its reproduce.py prints the median, lowest, highest and count, not the
   filings the sentence names (the lowest, the highest, 'effective 2025 to 2027'). Here: the rows of
   utility_large_load_tariffs with variable min_bill_pct, as the disk table holds them, beside the draft's csv.
2. Counts over d4_result.csv for the report: how many drafts rest on a table file written after the draft was
   computed, how many under eight full years, and so on.

Run: python d4_extra.py > d4_extra.out 2>&1
"""
import csv
import datetime
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d4_spec as S  # noqa: E402


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def skip_of(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return n


def main():
    print(f"# d4_extra.py, {now()}")
    print("\n== 1. draft 18: the filings behind the minimum bill")
    p = S.table_path("utility_large_load_tariffs")
    t = pd.read_csv(p, skiprows=skip_of(p), dtype=str, keep_default_na=False)
    print(f"table {p}: {len(t)} rows, columns {list(t.columns)}")
    m = t[t["variable"] == "min_bill_pct"].copy()
    m["v"] = pd.to_numeric(m["value"], errors="coerce")
    m = m.dropna(subset=["v"]).sort_values(["v", "entity"])
    show = [c for c in ("entity", "ts_utc", "value", "unit", "x_utility", "x_utility_name", "utility", "utility_name", "state", "x_state", "status", "x_status", "geo") if c in m.columns]
    print(f"rows with variable min_bill_pct and a number: {len(m)}; columns shown: {show}")
    for _, r in m.iterrows():
        print("  " + " | ".join(str(r[c]) for c in show))
    years = sorted(set(x[:4] for x in m["ts_utc"]))
    print(f"effective years of those rows (ts_utc): {years[0]} to {years[-1]}")
    d = f"{S.ROOT}/docs/findings/large_load/tariff-min-bill-pct.csv"
    lines = [ln for ln in open(d, encoding="utf-8").read().splitlines() if not ln.startswith("#")]
    rows = list(csv.DictReader(lines))
    print(f"the draft's csv {d}: {len(rows)} filings")
    for r in rows:
        print(f"  {r['value']} | {r['filing']}")
    a = sorted((float(r["value"]), r["filing"][-11:-1]) for r in rows)
    b = sorted((float(v), ts[:10]) for v, ts in zip(m["v"], m["ts_utc"]))
    print(f"(value, effective date) pairs of the draft's csv equal to the table's today: {a == b}")

    print("\n== 2. counts over d4_result.csv")
    res = f"{S.PARTD}/d4_result.csv"
    lines = [ln for ln in open(res, encoding="utf-8").read().splitlines() if not ln.startswith("#")]
    R = list(csv.DictReader(lines))
    print(f"{res}: {len(R)} rows")
    for key in ("outcome", "on_disk", "table_written_after_draft", "equal_to_expected_6_decimals", "ran_on", "held_grid"):
        c = {}
        for r in R:
            c[r[key]] = c.get(r[key], 0) + 1
        print(f"{key}: {c}")
    after = [r for r in R if r["table_written_after_draft"] == "yes"]
    print("table file written after the draft was computed: " + ", ".join(r["number"] for r in after))
    print("  of them, a year changed: " + ", ".join(f"{r['number']} ({r['years_changed']})" for r in after if r["years_changed"] not in ("", "none")))
    print("  of them, no year changed: " + ", ".join(r["number"] for r in after if r["years_changed"] in ("", "none")))
    before = [r for r in R if r["table_written_after_draft"] == "no"]
    print("every table file older than the draft: " + ", ".join(r["number"] for r in before))
    print("  of them, a year changed: " + (", ".join(r["number"] for r in before if r["years_changed"] not in ("", "none")) or "none"))
    tabs = sorted(set(t.strip() for r in R for t in r["table"].split(";")))
    print(f"distinct tables the forty's scripts read: {len(tabs)}; on disk: {sum(os.path.exists(S.table_path(x)) for x in tabs)}")
    kinds = {}
    for r in R:
        k = r["compares"].split(" (")[0].split(" over ")[0]
        kinds[k] = kinds.get(k, 0) + 1
    print(f"what the sentence compares: {kinds}")
    fy = [(int(r["number"]), int(r["full_years"])) for r in R if r["full_years"] not in ("", "0")]
    print(f"full years (draft's csv) of the {len(fy)} yearly drafts: lowest {min(v for _, v in fy)}, highest {max(v for _, v in fy)}; under eight: {[x for x in fy if x[1] < 8]}; four to seven: {[x for x in fy if 4 <= x[1] <= 7]}")
    st = [r["number"] for r in R if r["step_or_trend"].startswith("step")]
    tr = [r["number"] for r in R if r["step_or_trend"] == "trend"]
    print(f"step_or_trend on the draft's full years: step {len(st)}: {st}; trend {len(tr)}: {tr}")
    print(f"steps among the drafts under eight full years: {[n for n, v in fy if v < 8 and str(n) in st]}")
    csvs = [f for f in os.listdir(S.TABLES) if f.endswith('.csv')]
    print(f"{S.TABLES}: {len(os.listdir(S.TABLES))} entries, {len(csvs)} of them .csv files")
    secs = sum(float(r["seconds"]) for r in R)
    print(f"time of the forty runs, summed: {secs:.1f} s; slowest: {max(R, key=lambda r: float(r['seconds']))['number']} at {max(float(r['seconds']) for r in R):.1f} s")


if __name__ == "__main__":
    main()
