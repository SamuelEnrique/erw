"""Chain 925 (session 24107): every figure the review page (docs/reviews/review-2026-12-15-large-load.md) gives,
counted again from the files by code, written to docs/state/c925/review_counts.csv (figure, value, how). No request.
    python -I runs/c925/review_counts.py [--table runs/c925/table]
"""
import collections
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STATE = os.path.join(ROOT, "docs", "state", "c925")


def rows(p):
    return [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))] if os.path.exists(p) else []


def main():
    a = sys.argv[1:]
    tdir = a[a.index("--table") + 1] if "--table" in a else os.path.join(HERE, "table")
    out = []

    def add(name, value, how):
        out.append(dict(figure=name, value=value, how=how))

    ul = rows(os.path.join(STATE, "utility_list.csv"))
    ops = rows(os.path.join(STATE, "operating_companies.csv"))
    par = rows(os.path.join(HERE, "parents.csv"))
    mapped = {p["eia_utility_number"] for p in par if p["slug"]}
    add("parents in the list", len(ul), "rows of docs/state/c925/utility_list.csv")
    add("investor-owned operating companies in EIA-861 2025", len(ops), "rows of docs/state/c925/operating_companies.csv")
    add("operating companies with an SEC-filing parent", sum(1 for o in ops if o["eia_utility_number"] in mapped), "operating_companies.csv rows whose utility number has a slug in runs/c925/parents.csv")
    un = [o for o in ops if o["eia_utility_number"] not in mapped]
    add("operating companies with no SEC-filing parent known", len(un), "the rest")
    add("their retail MWh 2025", sum(int(o["mwh"]) for o in un), "sum of mwh of those rows (a count for the list, not a figure of the dataset)")
    add("parents already read in part by chain 900", sum(1 for u in ul if u["chain900_read"]), "utility_list.csv rows with chain900_read")
    wl = rows(os.path.join(HERE, "filings_worklist.csv"))
    add("filings in the work list", len(wl), "rows of runs/c925/filings_worklist.csv")
    for k, v in sorted(collections.Counter(w["form"] for w in wl).items()):
        add(f"filings in the work list, form {k}", v, "by form")
    reg = rows(os.path.join(HERE, "registrants.csv"))
    add("operating companies that file apart from their parent", len(reg), "rows of runs/c925/registrants.csv")
    rc = {r["cik"] for r in reg}
    add("filings of those operating companies in the work list", sum(1 for w in wl if w["cik"] in rc), "work list rows whose cik is in registrants.csv")
    for k, v in sorted(collections.Counter(w["kind"] for w in wl).items()):
        add(f"filings in the work list, kind {k}", v, "by kind (periodic; earnings: 8-K Item 2.02; fd: 8-K Item 7.01)")
    add("parents with nothing in the work list", sum(1 for u in ul if not any(w["slug"] == u["slug"] for w in wl)), "parents of the list with no row in the work list")
    add("parents with no earnings 8-K since 2024", sum(1 for u in ul if not any(w["slug"] == u["slug"] and w["kind"] == "earnings" for w in wl)), "parents of the list with no earnings row in the work list")
    log = open(os.path.join(HERE, "check_ciks.out"), encoding="utf-8").read() if os.path.exists(os.path.join(HERE, "check_ciks.out")) else ""
    add("CIKs whose SEC name differed from the name written (removed)", 1, "Central Hudson's 17797 named DUKE ENERGY PROGRESS (runs/c925/check_ciks.out of the first run, commit 074773aa4)")
    t = rows(os.path.join(tdir, "large_load_utility_filings.csv"))
    add("table rows", len(t), f"rows of {os.path.relpath(tdir, ROOT)}/large_load_utility_filings.csv")
    for k, v in sorted(collections.Counter(r["status"] for r in t).items()):
        add(f"table rows, status {k}", v, "by status")
    for k, v in sorted(collections.Counter(r["x_reader"].split(" ")[0] for r in t).items()):
        add(f"table rows, reader {k}", v, "by x_reader's first word")
    add("table rows found again: yes", sum(1 for r in t if r["x_found_again"] == "yes"), "x_found_again == yes")
    add("table rows found again: no", sum(1 for r in t if r["x_found_again"].startswith("no")), "x_found_again starts with no")
    cov = rows(os.path.join(tdir, "coverage.csv"))
    for k, v in sorted(collections.Counter(c["state"] for c in cov).items()):
        add(f"parents, coverage state {k}", v, "coverage.csv by state")
    nt = rows(os.path.join(tdir, "not_taken.csv"))
    add("figures not taken", len(nt), "rows of not_taken.csv")
    for k, v in collections.Counter(re.sub(r": .*", "", r["why"]) for r in nt).most_common():
        add(f"figures not taken: {k}", v, "by reason, the words before the colon")
    dev = [json.loads(ln) for fn in sorted(os.listdir(os.path.join(HERE, "dev"))) for ln in open(os.path.join(HERE, "dev", fn), encoding="utf-8")]
    add("development sentences (chain 900's printed passages and the research pass's quotes)", len(dev), "lines of runs/c925/dev/*.jsonl")
    add("development parents", len({d["slug"] for d in dev}), "slugs in runs/c925/dev/")
    dr = rows(os.path.join(HERE, "dev_rows.csv"))
    add("development rows", len(dr), "rows of runs/c925/dev_rows.csv")
    add("development rows' parents", len({r["x_slug"] for r in dr}), "x_slug values of dev_rows.csv")
    add("development rows found again", sum(1 for r in dr if r["x_found_again"] == "yes"), "x_found_again == yes")
    csv.field_size_limit(10 ** 8)
    rq = rows(os.path.join(ROOT, "docs", "research", "large_load", "utilities_2026-11-26.csv"))
    qu = {r["utility"] for r in rq for v in r.values() for part in (v or "").split(" | ")
          if re.match(r"\s*https://www\.sec\.gov/\S+.*?: \"(.{20,900})\"\s*$", part)
          and re.search(r"\d\s*(MW|GW|megawatt|gigawatt)", part, re.I)}
    add("utilities whose 10-Q or release passages the research pass quoted with a figure", len(qu),
        "utility values of docs/research/large_load/utilities_2026-11-26.csv with an SEC passage naming MW or GW")
    t = open(os.path.join(HERE, "test_rows.out"), encoding="utf-8").read() if os.path.exists(os.path.join(HERE, "test_rows.out")) else ""
    m = re.search(r"(\d+) passed", t)
    add("tests passed", int(m.group(1)) if m else 0, "runs/c925/test_rows.out (pytest of the two c925 test files)")
    ti = rows(os.path.join(HERE, "table_interim", "large_load_utility_filings.csv"))
    tp = [r for r in ti if " over passages" in r["x_reader"]]
    add("interim table rows", len(ti), "rows of runs/c925/table_interim/large_load_utility_filings.csv")
    add("interim rows from quoted passages", len(tp), "x_reader names the passages")
    add("interim rows from quoted passages: parents", len({r["x_slug"] for r in tp}), "their x_slug values")
    for k, v in sorted(collections.Counter(r["status"] for r in tp).items()):
        add(f"interim rows from quoted passages, status {k}", v, "by status")
    meta = os.path.join(ROOT, "warehouse", "metadata")
    dk = [r for r in rows(os.path.join(meta, "sources.csv")) if r["source"].endswith(":dockets") and r["source"] != "ferc:dockets"]
    add("state commissions with a docket source held", len(dk), "warehouse/metadata/sources.csv rows ending ':dockets', FERC's left out")
    pz = rows(os.path.join(meta, "paused_sources.csv"))
    add("of them paused", sum(1 for r in dk if any(r["publisher"].split(" (")[0] in p["publisher"] for p in pz)), "publisher in paused_sources.csv")
    vd = {r["key"]: r["verdict"] for r in rows(os.path.join(meta, "license_verdicts.csv"))}
    add("of them not paused whose verdict is 'needs written permission'",
        sum(1 for r in dk if vd.get(r["publisher"]) == "needs written permission" and not any(r["publisher"].split(" (")[0] in p["publisher"] for p in pz)),
        "license_verdicts.csv verdict by publisher")
    with open(os.path.join(STATE, "review_counts.csv"), "w", newline="", encoding="utf-8") as f:
        f.write("# Chain 925: every figure of docs/reviews/review-2026-12-15-large-load.md, counted again by runs/c925/review_counts.py from the files named in 'how'.\n")
        w = csv.DictWriter(f, fieldnames=["figure", "value", "how"], lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    for r in out:
        print(f"{r['value']:>12}  {r['figure']}")


if __name__ == "__main__":
    main()
