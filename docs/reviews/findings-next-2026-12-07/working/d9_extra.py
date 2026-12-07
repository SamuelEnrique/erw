"""Part D, second run (chain 805): counts over d9_result.csv for the report. Reads only; prints only.

Run: python d9_extra.py > d9_extra.out 2>&1
"""
import csv
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d9_spec as S  # noqa: E402


def main():
    print(f"# d9_extra.py, {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}")
    res = f"{S.PARTD}/d9_result.csv"
    R = list(csv.DictReader([ln for ln in open(res, encoding="utf-8").read().splitlines() if not ln.startswith("#")]))
    print(f"{res}: {len(R)} rows")
    for key in ("outcome", "on_disk", "expected_equal_6_decimals", "table_written_after_draft", "ran_on", "control", "newer_full_year", "same_figure_other_observations"):
        c = {}
        for r in R:
            c[r[key]] = c.get(r[key], 0) + 1
        print(f"{key}: {c}")
    kinds = {}
    for r in R:
        w = r["full_year_rule"]
        k = "twelve months" if w.startswith("the script prints a year only") else ("ninety percent" if w.startswith("at least 90") else w)
        kinds.setdefault(k, []).append(r["order"])
    for k, v in kinds.items():
        print(f"full-year rule [{k}]: {len(v)} drafts: {', '.join(v)}")
    last = {}
    for r in R:
        y = re.match(r"(\d{4}):", r["sentence_figures"]).group(1)
        last.setdefault(y, []).append(r)
    for y in sorted(last):
        L = last[y]
        print(f"sentence's last year {y}: {len(L)} drafts; of them today's run prints a later year in {sum(1 for r in L if r['later_years_not_full'] != 'none' or r['newer_full_year'] != 'none')}: "
              + "; ".join(f"{r['order']} [{r['later_years_not_full']}] rule: {r['full_year_rule'][:40]}" for r in L if r["later_years_not_full"] != "none" or r["newer_full_year"] != "none")[:1500])
        if y < "2025":
            print(f"   no later year printed today: {', '.join(r['order'] + ' (' + r['tables'].split(';')[0] + ', file ' + r['table_file_date_utc'][:10] + ')' for r in L if r['later_years_not_full'] == 'none' and r['newer_full_year'] == 'none')}")
    ch = [r for r in R if r["years_differ_from_draft_csv"] not in ("none", "not compared")]
    print(f"a year differs from the draft's csv: {len(ch)} drafts: " + "; ".join(f"{r['order']}: {r['years_differ_from_draft_csv']}" for r in ch))
    after = [r for r in R if r["table_written_after_draft"] == "yes"]
    print(f"table file written after the draft: {len(after)}: {', '.join(r['order'] for r in after)}")
    print("  of them no year differs: " + ", ".join(r["order"] for r in after if r not in ch))
    print("  a year differs and the table file is older than the draft: " + (", ".join(r["order"] for r in ch if r not in after) or "none"))
    tabs = sorted(set(t.strip() for r in R for t in r["tables"].split(";")))
    print(f"distinct tables: {len(tabs)}; on disk: {sum(os.path.exists(S.table_path(t)) for t in tabs)}; over 100 MB: {[t for t in tabs if os.path.getsize(S.table_path(t)) > S.BIG_BYTES]}")
    print("ties in rounding: " + (", ".join(r["order"] for r in R if "a tie in rounding" in r["note"]) or "none"))
    fy = sorted(int(r["full_years"]) for r in R)
    print(f"full years in the drafts' csv: lowest {fy[0]}, highest {fy[-1]}; under eight: {[(r['order'], r['full_years']) for r in R if int(r['full_years']) < 8]}")
    print(f"seconds summed {sum(float(r['seconds']) for r in R):.1f}")
    for r in R:
        if r["year_window"]:
            print(f"year window, order {r['order']} ({r['slug']}): {r['year_window']} // newer_full_year: {r['newer_full_year']}")
    # the queue table's own header on what it holds, and the regions it names (names only, no figure of a region)
    q = S.table_path("lbnl_interconnection_queue")
    head, skip = [], 0
    with open(q, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            skip += 1
            if re.search(r"through|Edition|edition", line):
                head.append(line.strip())
    for h in head:
        print(f"lbnl_interconnection_queue header: {h[:400]}")
    import pandas as pd
    d = pd.read_csv(q, skiprows=skip, dtype=str, usecols=["region", "vintage"])
    print(f"lbnl_interconnection_queue: {len(d)} rows; column region holds: {sorted(d['region'].dropna().unique())}; column vintage holds: {sorted(d['vintage'].dropna().unique())}")
    for o in (54, 55, 64, 74, 111):
        p = f"{S.WORK}/{o}/window_lifted.out.txt"
        if os.path.exists(p):
            rows = [ln.split() for ln in open(p, encoding="utf-8").read().splitlines() if ln and not ln.startswith("#")]
            print(f"variant, order {o}: last three years (year, figure, rows): " + "; ".join(" ".join(x) for x in rows[-3:]))
    size = 0
    for name in S.EXTRACT:
        p = S.extract_path(name)
        if os.path.exists(p):
            size += os.path.getsize(p)
    print(f"extracts on disk now: {size:,} bytes")


if __name__ == "__main__":
    main()
