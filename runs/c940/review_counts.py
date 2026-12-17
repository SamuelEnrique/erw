"""Chain 940 (session 26018): every figure the review page (docs/reviews/review-2026-12-17-large-load.md) gives, counted
again from the CSV files alone, by code: docs/state/c940/review_counts.csv (figure, value, how). No request, no table
read but through its CSV. Never a sum across utilities, stages or filings: a figure here is a count of rows or one
row's MW.
    python -I runs/c940/review_counts.py --table runs/c940/tableN
"""
import collections
import csv
import os
import re
import sys

csv.field_size_limit(10 ** 8)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STATE = os.path.join(ROOT, "docs", "state", "c940")
STAGES = ("asked", "in study", "under agreement", "in service", "not stated")


def rows(p):
    return [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))] if os.path.exists(p) else []


def main():
    a = sys.argv[1:]
    tdir = a[a.index("--table") + 1]
    out = []

    def add(name, value, how):
        out.append(dict(figure=name, value=value, how=how))

    t = rows(os.path.join(tdir, "large_load_utility_filings.csv"))
    tn = os.path.relpath(tdir, ROOT).replace("\\", "/")
    add("table rows", len(t), f"rows of {tn}/large_load_utility_filings.csv")
    for k in STAGES + ("none named",):
        add(f"table rows, status {k}", sum(1 for r in t if r["status"] == k), "by status")
    figs = [r for r in t if r["status"] != "none named"]
    add("utilities named in rows with a figure", len({r["parties"] for r in figs}), "distinct parties of rows whose status is not 'none named'")
    add("parents with rows", len({r["x_slug"] for r in figs}), "distinct x_slug of those rows")
    add("rows filed 2022 or 2023", sum(1 for r in figs if r["event_date"][:4] in ("2022", "2023")), "event_date's year")
    add("rows filed 2024 to 2026", sum(1 for r in figs if r["event_date"][:4] in ("2024", "2025", "2026")), "event_date's year")
    gen = [r for r in t if r["x_reader"].startswith("runs/c925/large_load_rows.py")]
    add("rows of the generic reader", len(gen), "x_reader starts with runs/c925/large_load_rows.py")
    add("rows found again: yes", sum(1 for r in t if r["x_found_again"] == "yes"), "x_found_again == yes")
    vo = os.path.join(ROOT, tn + ".verify.out")
    if os.path.exists(vo):
        m = re.search(r"found again: (\d+); failed: (\d+)", open(vo, encoding="utf-8").read())
        add("generic reader's rows found again in the kept text", m.group(1) if m else "", f"{tn}.verify.out (verify_rows.py)")
        add("generic reader's rows not found again", m.group(2) if m else "", f"{tn}.verify.out (verify_rows.py)")
    cov = rows(os.path.join(tdir, "coverage.csv"))
    for k, v in sorted(collections.Counter(c["state"] for c in cov).items()):
        add(f"parents, coverage state {k}", v, "coverage.csv by state")
    add("parents with quarters listed and not read", sum(1 for c in cov if c["periodic_periods_not_read"]), "coverage.csv periodic_periods_not_read not empty")
    add("documents read", sum(int(c["documents_read"]) for c in cov), "coverage.csv documents_read, added over parents (a count of documents)")
    nt = rows(os.path.join(tdir, "not_taken.csv"))
    add("figures not taken", len(nt), "rows of not_taken.csv")
    # the three largest parents of the list (EIA-861 retail sales), each stage's latest filing's largest single figure
    ul = rows(os.path.join(ROOT, "docs", "state", "c925", "utility_list.csv"))
    for u in ul[:3]:
        own = [r for r in figs if r["x_slug"] == u["slug"] and r["x_whose"].startswith("the company's") and not r["x_load_kind"].startswith("not data centers")]
        for k in STAGES:
            rr = [r for r in own if r["status"] == k]
            if not rr:
                add(f"{u['parent']}: {k}", "none", "no row of the company's own of this stage")
                continue
            last = max(r["event_date"] for r in rr)
            top = max((r for r in rr if r["event_date"] == last), key=lambda r: float(r["mw"]))
            add(f"{u['parent']}: {k}", f"{float(top['mw']):g} MW, filed {last}, {top['parties']}", f"the latest filing's largest single figure of this stage; {top['source_url']}")
    # the eye reads
    for d in sorted(x for x in os.listdir(HERE) if re.fullmatch(r"eye\d*", x)):
        for fn, what in (("kept_60.csv", "kept rows right"), ("dropped_60.csv", "dropped sentences right")):
            rr = rows(os.path.join(HERE, d, fn))
            if rr and all(r.get("verdict") for r in rr):
                judged = [r for r in rr if r["verdict"] != "not judged"]
                add(f"{d}: {what}", f"{sum(1 for r in judged if r['verdict'] == 'right')} of {len(judged)}", f"runs/c940/{d}/{fn}, verdict == right, of those judged")
    # Part B
    mf = rows(os.path.join(HERE, "partb", "missed_filings.csv"))
    add("Part B: filings from 2024 not in chain 925's work list", len(mf), "rows of runs/c940/partb/missed_filings.csv")
    wb = rows(os.path.join(HERE, "partb", "worklist_b.csv"))
    for k, v in sorted(collections.Counter((w["slug"] == "cenhud", w["kind"]) for w in wb).items()):
        add(f"Part B: second work list, {'Fortis for Central Hudson' if k[0] else 'the parents'}, kind {k[1]}", v, "rows of runs/c940/partb/worklist_b.csv")
    fo = open(os.path.join(HERE, "partb", "fetch_b.out"), encoding="utf-8").read()
    m = re.search(r"requests this run: (\d+); (\d+) s", fo)
    add("Part B: requests to the SEC", m.group(1) if m else "", "runs/c940/partb/fetch_b.out's last line")
    # Part D
    wd = rows(os.path.join(HERE, "partd", "worklist_d.csv"))
    add("Part D: filings of 2022 and 2023 listed", len(wd), "rows of runs/c940/partd/worklist_d.csv")
    add("Part D: parents with filings listed", len({w["slug"] for w in wd}), "distinct slug")
    fd = os.path.join(HERE, "partd", "fetch_d.out")
    if os.path.exists(fd):
        m = re.search(r"requests this run: (\d+); (\d+) s", open(fd, encoding="utf-8").read())
        add("Part D: requests to the SEC", m.group(1) if m else "", "runs/c940/partd/fetch_d.out's last line")
    first = rows(os.path.join(STATE, "part_d_first.csv"))
    for k, v in sorted(collections.Counter(f["first_named_filed"][:4] for f in first if f["first_named_filed"]).items()):
        add(f"Part D: parents whose first filing naming data centers or large load is of {k}", v, "docs/state/c940/part_d_first.csv")
    for k, v in sorted(collections.Counter(f["first_figure_filed"][:4] for f in first if f["first_figure_filed"]).items()):
        add(f"Part D: parents whose first figure is of {k}", v, "docs/state/c940/part_d_first.csv")
    # Part E
    sites = rows(os.path.join(STATE, "part_e_sites.csv"))
    for k, v in sorted(collections.Counter(s["decision"].split(";")[0] for s in sites).items()):
        add(f"Part E: commissions, {k}", v, "docs/state/c940/part_e_sites.csv decision")
    cf = rows(os.path.join(STATE, "part_e_commission_facts.csv"))
    add("Part E: commission figures", len(cf), "rows of docs/state/c940/part_e_commission_facts.csv")
    for k, v in sorted(collections.Counter(c["state"] for c in cf).items()):
        add(f"Part E: commission figures, {k}", v, "by state")
    for k, v in sorted(collections.Counter(c["result"] for c in cf).items()):
        add(f"Part E: beside the SEC table, {k}", v, "by result")
    # Part F
    cs = rows(os.path.join(STATE, "part_f_check_sheet.csv"))
    add("Part F: checks", len(cs), "rows of docs/state/c940/part_f_check_sheet.csv")
    for k, v in sorted(collections.Counter((c["check"].split(",")[0].split(":")[0], c["result"]) for c in cs).items()):
        add(f"Part F: {k[0]}, {k[1]}", v, "by check and result")
    # tests
    tt = open(os.path.join(HERE, "tests_final.out"), encoding="utf-8").read() if os.path.exists(os.path.join(HERE, "tests_final.out")) else ""
    m = re.search(r"(\d+) passed", tt)
    add("tests passed (chain 925's and 940's)", int(m.group(1)) if m else 0, "runs/c940/tests_final.out")
    with open(os.path.join(STATE, "review_counts.csv"), "w", newline="", encoding="utf-8") as f:
        f.write("# Chain 940: every figure of docs/reviews/review-2026-12-17-large-load.md, counted again from CSV files by runs/c940/review_counts.py; 'how' names the file and the count.\n")
        w = csv.DictWriter(f, fieldnames=["figure", "value", "how"], lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    for r in out:
        print(f"{str(r['value']):>40}  {r['figure']}")


if __name__ == "__main__":
    main()
