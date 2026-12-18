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
    sv = list(csv.DictReader(open(os.path.join(STATE, "settled_verdicts.csv"), encoding="utf-8"))) if os.path.exists(os.path.join(STATE, "settled_verdicts.csv")) else []
    if sv:  # session 26023 (C940-297 to C940-301): one verdict for each kept row the eye reads drew
        gid = {r["event_id"] for r in gen}
        add("settled verdicts: rows", len(sv), "rows of docs/state/c940/settled_verdicts.csv")
        add("settled verdicts: rows of the generic reader in the table", sum(1 for r in sv if r["event_id"] in gid), "of those, event_id among the table's generic rows")
        add("settled verdicts: rows read at least twice", sum(1 for r in sv if len(re.findall(r"eye\d+:", r["eye_reads"])) >= 2), "eye_reads names two or more eye reads (eyeN:)")
        for v in ("right", "known limits", "not sure", "not right"):
            add(f"settled verdicts: {v}", sum(1 for r in sv if r["verdict"] == v), f"verdict == {v}")
    sd = list(csv.DictReader(open(os.path.join(STATE, "settled_dropped.csv"), encoding="utf-8"))) if os.path.exists(os.path.join(STATE, "settled_dropped.csv")) else []
    if sd:  # C940-321: one verdict for each dropped sentence the eye reads drew (runs/c940/settle_dropped.py)
        add("settled dropped sentences: sentences", len(sd), "rows of docs/state/c940/settled_dropped.csv")
        for v in ("right", "known limits", "mended", "a row now", "not sure", "wrong", "not right"):
            add(f"settled dropped sentences: {v}", sum(1 for r in sd if r["verdict"] == v), f"verdict == {v}")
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
        for fn, what in (("kept_60.csv", "kept rows right"), ("dropped_60.csv", "dropped sentences right"),
                         ("kept_c900.csv", "chain 900's readers' rows right"),  # session 26023: reads 17 to 19
                         ("not_taken_60.csv", "figures not taken rightly left out")):  # session 26023: read 21
            rr = rows(os.path.join(HERE, d, fn))
            if rr and all(r.get("verdict") for r in rr):
                judged = [r for r in rr if r["verdict"] != "not judged"]
                add(f"{d}: {what}", f"{sum(1 for r in judged if r['verdict'] == 'right')} of {len(judged)}", f"runs/c940/{d}/{fn}, verdict == right, of those judged")
    # Part B
    mf = rows(os.path.join(HERE, "partb", "missed_filings.csv"))
    add("Part B: filings from 2024 not in chain 925's work list", len(mf), "rows of runs/c940/partb/missed_filings.csv")
    wb = rows(os.path.join(HERE, "partb", "worklist_b.csv"))
    add("Part B: second work list, filings", len(wb), "rows of runs/c940/partb/worklist_b.csv")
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
        add("Part D: requests to the SEC", f"{m.group(1)} in {m.group(2)} s" if m else "", "runs/c940/partd/fetch_d.out's last line")
    first = rows(os.path.join(STATE, "part_d_first.csv"))
    for k, v in sorted(collections.Counter(f["first_named_filed"][:4] for f in first if f["first_named_filed"]).items()):
        add(f"Part D: parents whose first filing naming data centers or large load is of {k}", v, "docs/state/c940/part_d_first.csv")
    for k, v in sorted(collections.Counter(f["first_figure_filed"][:4] for f in first if f["first_figure_filed"]).items()):
        add(f"Part D: parents whose first figure is of {k}", v, "docs/state/c940/part_d_first.csv")
    # Part E
    sites = rows(os.path.join(STATE, "part_e_sites.csv"))
    for k, v in sorted(collections.Counter(s["decision"].split(";")[0] for s in sites).items()):
        add(f"Part E: commissions, {k}", v, "docs/state/c940/part_e_sites.csv decision")
    # moved out of git on 18 December (chain 900's held_public find): it quotes the internal large-load table
    cf = rows(os.path.join(os.path.dirname(os.path.abspath(__file__)), "held", "part_e_commission_facts.csv"))
    add("Part E: commission figures", len(cf), "rows of runs/c940/held/part_e_commission_facts.csv (untracked)")
    for k, v in sorted(collections.Counter(c["state"] for c in cf).items()):
        add(f"Part E: commission figures, {k}", v, "by state")
    for k, v in sorted(collections.Counter(c["result"] for c in cf).items()):
        add(f"Part E: beside the SEC table, {k}", v, "by result")
    # Part F
    cs = rows(os.path.join(STATE, "part_f_check_sheet.csv"))
    add("Part F: checks", len(cs), "rows of docs/state/c940/part_f_check_sheet.csv")
    for k, v in sorted(collections.Counter((c["check"].split(",")[0].split(":")[0], c["result"]) for c in cs).items()):
        add(f"Part F: {k[0]}, {k[1]}", v, "by check and result")
    # session 26022: the review page's other figures
    add("rows of Exelon's 'high probability load', status not stated", sum(1 for r in t if "high probability" in (r["x_measure_words"] + r["x_stage_words"] + r["x_text"]).lower() and r["status"] == "not stated"),
        "the table, those words in measure, stage or text")
    for r in t:
        if r["x_slug"] == "aep" and r["mw"] in ("10400", "800") and r["event_date"].startswith("2026-10-28"):
            add(f"AEP's Piketon campus figure {r['mw']} MW", r["status"], r["source_url"])
    rnd = sorted({int(re.search(r"mend_reader(\d+)", f).group(1)) for f in os.listdir(HERE) if re.fullmatch(r"mend_reader\d+[a-z]?\.py", f)} | {1})
    add("rounds of mends to the reader (mend_reader.py is round 1)", len(rnd), "runs/c940/mend_reader*.py, a letter suffix the same round")
    add("rounds of mends before table11", sum(1 for n in rnd if n <= 12), "rounds 1 to 12")
    nk = sorted({int(re.search(r"mend_reader(\d+)", f).group(1)) for f in os.listdir(HERE) if re.fullmatch(r"mend_reader\d+[a-z]?\.py", f)
                 and re.search(r"^NOT KEPT", open(os.path.join(HERE, f), encoding="utf-8").read().split('"""')[1], re.M)})  # session 26023: a docstring line
    add("rounds of mends not kept (the reader restored)", len(nk), "rounds " + ", ".join(map(str, nk)) + ": a docstring line begins NOT KEPT")
    pq = rows(os.path.join(STATE, "part_d_by_quarter.csv"))
    add("Part D: Southern's under agreement by quarter filed", " ".join(f"{q['quarter']}:{float(q['largest_single_mw']):g}" for q in pq if q["slug"] == "southern" and q["stage"] == "under agreement"),
        "docs/state/c940/part_d_by_quarter.csv")
    for f in first:
        if f["first_figure_filed"][:4] == "2022":
            add(f"Part D: {f['parent']}'s first figure", f"{f['first_figure_mw']} MW, {f['first_figure_stage']}, filed {f['first_figure_filed']}", f["first_figure_link"])
    for c in cs:
        if c["result"] in ("agrees", "disagrees") and not c["check"].startswith("datacenter"):
            add(f"Part F: {c['utility']} {c['stage']} {c['filed_mw']} MW ({c['filed']}) beside {c['erw_table']}", f"{c['erw_figure']} as of {c['erw_as_of']}: {c['result']}", c["erw_link"])

    def keyset(p):
        return {(r["x_slug"], r["event_date"], r["mw"], r["status"], r["x_measure_words"]) for r in rows(p)}
    for a_, b_, what in (("table12", "table13", "mend 14: rows of table12 not in table13"),
                         ("table14", "table15", "mend 15: rows of table14 not in table15"),
                         ("table15", "table16", "mend 16: rows of table15 not in table16"),
                         ("table16", "table17", "mend 17: rows of table16 not in table17"),
                         ("table18", "table17", "mend 18: rows of table18 not in table17 (rows it added)"),
                         ("table18", "table19", "mend 19: rows of table18 not in table19"),
                         ("table19", "table20", "mend 20: rows of table19 not in table20"),
                         ("table20", "table21", "mend 21: rows of table20 not in table21 (rows it changed)"),
                         ("table21", "table22", "mend 22: rows of table21 not in table22"),
                         ("table22", "table23", "mend 23: rows of table22 not in table23"),
                         ("table23", "table24", "mend 24: rows of table23 not in table24"),
                         ("table24", "table25", "mend 25: rows of table24 not in table25"),
                         ("table25", "table26", "mend 26: rows of table25 not in table26"),
                         ("table26", "table27", "mend 27: rows of table26 not in table27"),
                         ("table27", "table28", "mend 28: rows of table27 not in table28"),
                         ("table28", "table29", "mend 29: rows of table28 not in table29"),
                         ("table29", "table30", "mend 30: rows of table29 not in table30"),
                         ("table30", "table31", "mend 31: rows of table30 not in table31"),
                         ("table31", "table32", "mend 32: rows of table31 not in table32"),
                         ("table32", "table33", "mend 33: rows of table32 not in table33"),
                         ("table33", "table34", "mend 34: rows of table33 not in table34"),
                         ("table34", "table35", "mend 35: rows of table34 not in table35"),
                         ("table35", "table36", "mend 36: rows of table35 not in table36"),
                         ("table36", "table37", "mend 37: rows of table36 not in table37"),
                         ("table37", "table38", "mend 38: rows of table37 not in table38"),
                         ("table38", "table39", "mend 39: rows of table38 not in table39"),
                         ("table39", "table40", "mend 40: rows of table39 not in table40"),
                         ("table40", "table41", "mend 41: rows of table40 not in table41"),
                         ("table41", "table42", "mend 42: rows of table41 not in table42"),
                         ("table42", "table43", "mend 43: rows of table42 not in table43"),
                         ("table43", "table44", "mend 44: rows of table43 not in table44"),
                         ("table44", "table45", "mend 45: rows of table44 not in table45"),
                         ("table45", "table46", "mend 46: rows of table45 not in table46"),
                         ("table46", "table48", "mend 48: rows of table46 not in table48"),
                         ("table48", "table49", "mend 49: rows of table48 not in table49"),
                         ("table49", "table50", "mend 50: rows of table49 not in table50"),
                         ("table50", "table51", "mend 51: rows of table50 not in table51"),
                         ("table51", "table52", "mend 52: rows of table51 not in table52"),
                         ("table52", "table53", "mend 53: rows of table52 not in table53"),
                         ("table53", "table55", "mend 55: rows of table53 not in table55 (mend 54 not kept)"),
                         ("table55", "table56", "mend 56: rows of table55 not in table56"),
                         ("table56", "table57", "mend 57: rows of table56 not in table57"),
                         ("table57", "table58", "mend 58: rows of table57 not in table58"),
                         ("table58", "table59", "mend 59: rows of table58 not in table59"),
                         ("table59", "table60", "mend 60: rows of table59 not in table60"),
                         ("table60", "table64", "mend 64: rows of table60 not in table64"),
                         ("table64", "table65", "mend 65: rows of table64 not in table65"),
                         ("table65", "table66", "mend 66: rows of table65 not in table66"),
                         ("table66", "table67", "mend 67: rows of table66 not in table67"),
                         ("table67", "table69", "mend 69: rows of table67 not in table69 (mend 68 not kept)"),
                         ("table69", "table70", "mend 70: rows of table69 not in table70"),
                         ("table70", "table71", "mend 71: rows of table70 not in table71"),
                         ("table71", "table72", "mend 72: rows of table71 not in table72"),
                         ("table72", "table73", "mend 73: rows of table72 not in table73"),
                         ("table73", "table74", "mend 74: rows of table73 not in table74"),
                         ("table74", "table76", "mend 76: rows of table74 not in table76 (mend 75 not kept)"),
                         ("table76", "table77", "mend 77: rows of table76 not in table77"),
                         ("table77", "table78", "mend 78: rows of table77 not in table78"),
                         ("table78", "table79", "mend 79: rows of table78 not in table79"),
                         ("table79", "table80", "mend 80: rows of table79 not in table80"),
                         ("table80", "table81", "mend 81: rows of table80 not in table81"),
                         ("table81", "table82", "mend 82: rows of table81 not in table82"),
                         ("table82", "table83", "mend 83: rows of table82 not in table83"),
                         ("table83", "table84", "mend 84: rows of table83 not in table84"),
                         ("table84", "table85", "mend 85: rows of table84 not in table85"),
                         ("table85", "table86", "mend 86: rows of table85 not in table86"),
                         ("table86", "table87", "mend 87: rows of table86 not in table87"),
                         ("table87", "table88", "mend 88: rows of table87 not in table88"),
                         ("table88", "table89", "mend 89: rows of table88 not in table89"),
                         ("table89", "table90", "mend 90: rows of table89 not in table90"),
                         ("table90", "table91", "mend 91: rows of table90 not in table91"),
                         ("table91", "table92", "mend 92: rows of table91 not in table92"),
                         ("table92", "table93", "mend 93: rows of table92 not in table93"),
                         ("table93", "table94", "mend 94: rows of table93 not in table94"),
                         ("table94", "table95", "mend 95: rows of table94 not in table95"),
                         ("table95", "table96", "mend 96: rows of table95 not in table96"),
                         ("table96", "table97", "mend 97: rows of table96 not in table97"),
                         ("table97", "table98", "mend 98: rows of table97 not in table98"),
                         ("table98", "table99", "mend 99: rows of table98 not in table99"),
                         ("table99", "table100", "mend 100: rows of table99 not in table100"),
                         ("table100", "table101", "mend 101: rows of table100 not in table101"),
                         ("table101", "table102", "mend 102: rows of table101 not in table102"),
                         ("table102", "table103", "mend 103: rows of table102 not in table103"),
                         ("table103", "table104", "mend 104: rows of table103 not in table104"),
                         ("table104", "table105", "mend 105: rows of table104 not in table105"),
                         ("table105", "table106", "mend 106: rows of table105 not in table106"),
                         ("table106", "table107", "mend 107: rows of table106 not in table107"),
                         ("table107", "table108", "mend 108: rows of table107 not in table108"),
                         ("table108", "table109", "mend 109: rows of table108 not in table109"),
                         ("table109", "table110", "mend 110: rows of table109 not in table110"),
                         ("table110", "table111", "mend 111: rows of table110 not in table111"),
                         ("table111", "table112", "mend 112: rows of table111 not in table112"),
                         ("table112", "table113", "mend 113: rows of table112 not in table113"),
                         ("table113", "table114", "mend 114: rows of table113 not in table114"),
                         ("table114", "table115", "mend 115: rows of table114 not in table115"),
                         ("table115", "table116", "mend 116: rows of table115 not in table116"),
                         ("table116", "table117", "mend 117: rows of table116 not in table117"),
                         ("table117", "table118", "mend 118: rows of table117 not in table118"),
                         ("table118", "table119", "mend 119: rows of table118 not in table119"),
                         ("table119", "table120", "mend 120: rows of table119 not in table120"),
                         ("table120", "table121", "mend 121: rows of table120 not in table121"),
                         ("table121", "table122", "mend 122: rows of table121 not in table122"),
                         ("table122", "table123", "mend 123: rows of table122 not in table123"),
                         ("table123", "table124", "mend 124: rows of table123 not in table124"),
                         ("table124", "table125", "mend 125: rows of table124 not in table125"),
                         ("table125", "table126", "mend 126: rows of table125 not in table126"),
                         ("table126", "table128", "mends 127 and 128: rows of table126 not in table128"),
                         ("table128", "table129", "mend 129: rows of table128 not in table129"),
                         ("table129", "table130", "mend 130: rows of table129 not in table130"),
                         ("table130", "table131", "mend 131: rows of table130 not in table131"),
                         ("table131", "table132", "mend 132: rows of table131 not in table132"),
                         ("table132", "table133", "mend 133: rows of table132 not in table133"),
                         ("table133", "table134", "mend 134: rows of table133 not in table134"),
                         ("table134", "table135", "mend 135: rows of table134 not in table135"),
                         ("table135", "table136", "mend 136: rows of table135 not in table136"),
                         ("table136", "table137", "mend 137: rows of table136 not in table137"),
                         ("table137", "table138", "mend 138: rows of table137 not in table138")):
        pa, pb = (os.path.join(HERE, x, "large_load_utility_filings.csv") for x in (a_, b_))
        if os.path.exists(pa) and os.path.exists(pb):
            ka, kb = keyset(pa), keyset(pb)
            add(what, len(kb - ka) if what.startswith("Part B") else len(ka - kb), f"runs/c940/{a_} and {b_} (not in git), rows by parent, date, MW, status and measure words")
    import hashlib
    ids = collections.Counter("c925:" + hashlib.sha1("|".join([r["source_url"], r["x_measure_words"], r["x_value_as_written"], r["x_state"], r["x_service_date_words"]]).encode()).hexdigest()[:16]
                              for r in t if not r["x_reader"].startswith("runs/c925/large_load_rows.py"))
    add("rows of chain 900's readers whose first id repeats (the validator's block)", sum(v for v in ids.values() if v > 1), "the id rule before session 26019, recomputed")
    for slug in ("cenhud", "epe", "txnm", "entergy", "xcel"):
        for c in cov:
            if c["slug"] == slug:
                add(f"coverage state of {c['parent']}", c["state"], "coverage.csv")
    k6 = rows(os.path.join(HERE, "eye6", "kept_60.csv"))
    add("eye6: kept rows that are load", sum(1 for r in k6 if "not load" not in r["note"]), "runs/c940/eye6/kept_60.csv, notes without 'not load'")
    for tf in ("test_session26020_c940_mend13.py",):
        src = open(os.path.join(ROOT, "tests", tf), encoding="utf-8").read()
        a13 = src.split("class TestMendFourteen")[0].count("def test_")
        add("tests of mend 13", a13, f"tests/{tf}, class TestMendThirteen")
        a14 = src.split("class TestMendFifteen")[0].count("def test_") - a13
        add("tests of mend 14", a14, f"tests/{tf}, class TestMendFourteen")
        a15 = src.split("class TestMendSixteen")[0].count("def test_") - a13 - a14
        add("tests of mend 15", a15, f"tests/{tf}, class TestMendFifteen")
        a16 = src.split("class TestMendSeventeen")[0].count("def test_") - a13 - a14 - a15
        add("tests of mend 16", a16, f"tests/{tf}, class TestMendSixteen")
        a17 = src.split("class TestMendEighteen")[0].count("def test_") - a13 - a14 - a15 - a16
        add("tests of mend 17", a17, f"tests/{tf}, class TestMendSeventeen")
        a18 = src.split("class TestMendNineteen")[0].count("def test_") - a13 - a14 - a15 - a16 - a17
        add("tests of mend 18", a18, f"tests/{tf}, class TestMendEighteen")
        a19 = src.split("class TestMendTwenty")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18
        add("tests of mend 19", a19, f"tests/{tf}, class TestMendNineteen")
        a20 = src.split("class TestMendTwentyOne")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19
        add("tests of mend 20", a20, f"tests/{tf}, class TestMendTwenty")
        a21 = src.split("class TestMendTwentyTwo")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20
        add("tests of mend 21", a21, f"tests/{tf}, class TestMendTwentyOne")
        a22 = src.split("class TestMendTwentyThree")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21
        add("tests of mend 22", a22, f"tests/{tf}, class TestMendTwentyTwo")
        a23 = src.split("class TestMendTwentyFour")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22
        add("tests of mend 23", a23, f"tests/{tf}, class TestMendTwentyThree")
        a24 = src.split("class TestMendTwentyFive")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23
        add("tests of mend 24", a24, f"tests/{tf}, class TestMendTwentyFour")
        a25 = src.split("class TestMendTwentySix")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24
        add("tests of mend 25", a25, f"tests/{tf}, class TestMendTwentyFive")
        a26 = src.split("class TestMendTwentySeven")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25
        add("tests of mend 26", a26, f"tests/{tf}, class TestMendTwentySix")
        a27 = src.split("class TestMendTwentyEight")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26
        add("tests of mend 27", a27, f"tests/{tf}, class TestMendTwentySeven")
        a28 = src.split("class TestMendTwentyNine")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27
        add("tests of mend 28", a28, f"tests/{tf}, class TestMendTwentyEight")
        a29 = src.split("class TestMendThirty")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28
        add("tests of mend 29", a29, f"tests/{tf}, class TestMendTwentyNine")
        a30 = src.split("class TestMendThirtyOne")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29
        add("tests of mend 30", a30, f"tests/{tf}, class TestMendThirty")
        a31 = src.split("class TestMendThirtyTwo")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30
        add("tests of mend 31", a31, f"tests/{tf}, class TestMendThirtyOne")
        a32 = src.split("class TestMendThirtyThree")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31
        add("tests of mend 32", a32, f"tests/{tf}, class TestMendThirtyTwo")
        a33 = src.split("class TestMendThirtyFour")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32
        add("tests of mend 33", a33, f"tests/{tf}, class TestMendThirtyThree")
        a34 = src.split("class TestMendThirtyFive")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33
        add("tests of mend 34", a34, f"tests/{tf}, class TestMendThirtyFour")
        a35 = src.split("class TestMendThirtySix")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34
        add("tests of mend 35", a35, f"tests/{tf}, class TestMendThirtyFive")
        a36 = src.split("class TestMendThirtySeven")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35
        add("tests of mend 36", a36, f"tests/{tf}, class TestMendThirtySix")
        a37 = src.split("class TestMendThirtyEight")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36
        add("tests of mend 37", a37, f"tests/{tf}, class TestMendThirtySeven")
        a38 = src.split("class TestMendThirtyNine")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37
        add("tests of mend 38", a38, f"tests/{tf}, class TestMendThirtyEight")
        a39 = src.split("class TestMendForty")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38
        add("tests of mend 39", a39, f"tests/{tf}, class TestMendThirtyNine")
        a40 = src.split("class TestMendFortyOne")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39
        add("tests of mend 40", a40, f"tests/{tf}, class TestMendForty")
        a41 = src.split("class TestMendFortyTwo")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40
        add("tests of mend 41", a41, f"tests/{tf}, class TestMendFortyOne")
        a42 = src.split("class TestMendFortyThree")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41
        add("tests of mend 42", a42, f"tests/{tf}, class TestMendFortyTwo")
        a43 = src.split("class TestMendFortyFour")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42
        add("tests of mend 43", a43, f"tests/{tf}, class TestMendFortyThree")
        a44 = src.split("class TestMendFortyFive")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43
        add("tests of mend 44", a44, f"tests/{tf}, class TestMendFortyFour")
        a45 = src.split("class TestMendFortySix")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44
        add("tests of mend 45", a45, f"tests/{tf}, class TestMendFortyFive")
        a46 = src.split("class TestMendFortyEight")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45
        add("tests of mend 46", a46, f"tests/{tf}, class TestMendFortySix")
        a48 = src.split("class TestMendFortyNine")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46
        add("tests of mend 48 (mend 47 not kept)", a48, f"tests/{tf}, class TestMendFortyEight")
        a49 = src.split("class TestMendFifty")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48
        add("tests of mend 49", a49, f"tests/{tf}, class TestMendFortyNine")
        a50 = src.split("class TestMendFiftyOne")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49
        add("tests of mend 50", a50, f"tests/{tf}, class TestMendFifty")
        a51 = src.split("class TestMendFiftyTwo")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50
        add("tests of mend 51", a51, f"tests/{tf}, class TestMendFiftyOne")
        a52 = src.split("class TestMendFiftyThree")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51
        add("tests of mend 52", a52, f"tests/{tf}, class TestMendFiftyTwo")
        a53 = src.split("class TestMendFiftyFive")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52
        add("tests of mend 53", a53, f"tests/{tf}, class TestMendFiftyThree")
        a55 = src.split("class TestMendFiftySix")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53
        add("tests of mend 55 (mend 54 not kept)", a55, f"tests/{tf}, class TestMendFiftyFive")
        a56 = src.split("class TestMendFiftySeven")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55
        add("tests of mend 56", a56, f"tests/{tf}, class TestMendFiftySix")
        a57 = src.split("class TestMendFiftyEight")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56
        add("tests of mend 57", a57, f"tests/{tf}, class TestMendFiftySeven")
        a58 = src.split("class TestMendFiftyNine")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57
        add("tests of mend 58", a58, f"tests/{tf}, class TestMendFiftyEight")
        a59 = src.split("class TestMendSixty")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58
        add("tests of mend 59", a59, f"tests/{tf}, class TestMendFiftyNine")
        a60 = src.split("class TestMendSixtyFour")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59
        add("tests of mend 60", a60, f"tests/{tf}, class TestMendSixty")
        a64 = src.split("class TestMendSixtyFive")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60
        add("tests of mend 64", a64, f"tests/{tf}, class TestMendSixtyFour")
        a65 = src.split("class TestMendSixtySix")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64
        add("tests of mend 65", a65, f"tests/{tf}, class TestMendSixtyFive")
        a66 = src.split("class TestMendSixtySeven")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64
        add("tests of mend 66", a66 - a65, f"tests/{tf}, class TestMendSixtySix")
        a67 = src.split("class TestMendSixtyNine")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64
        add("tests of mend 67", a67 - a66, f"tests/{tf}, class TestMendSixtySeven")
        a69 = src.split("class TestMendSeventy(")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67
        add("tests of mend 69 (mend 68 not kept)", a69, f"tests/{tf}, class TestMendSixtyNine")
        a70 = src.split("class TestMendSeventyOne")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69
        add("tests of mend 70", a70, f"tests/{tf}, class TestMendSeventy")
        a71 = src.split("class TestMendSeventyTwo")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70
        add("tests of mend 71", a71, f"tests/{tf}, class TestMendSeventyOne")
        a72 = src.split("class TestMendSeventyThree")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71
        add("tests of mend 72", a72, f"tests/{tf}, class TestMendSeventyTwo")
        a73 = src.split("class TestMendSeventyFour")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72
        add("tests of mend 73", a73, f"tests/{tf}, class TestMendSeventyThree")
        a74 = src.split("class TestMendSeventySix")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73
        add("tests of mend 74", a74, f"tests/{tf}, class TestMendSeventyFour")
        a76 = src.split("class TestMendSeventySeven")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74
        add("tests of mend 76", a76, f"tests/{tf}, class TestMendSeventySix")
        a77 = src.split("class TestMendSeventyEight")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76
        add("tests of mend 77", a77, f"tests/{tf}, class TestMendSeventySeven")
        a78 = src.split("class TestMendSeventyNine")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77
        add("tests of mend 78", a78, f"tests/{tf}, class TestMendSeventyEight")
        a79 = src.split("class TestMendEighty")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78
        add("tests of mend 79", a79, f"tests/{tf}, class TestMendSeventyNine")
        a80 = src.split("class TestMendEightyOne")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79
        add("tests of mend 80", a80, f"tests/{tf}, class TestMendEighty")
        a81 = src.split("class TestMendEightyTwo")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80
        add("tests of mend 81", a81, f"tests/{tf}, class TestMendEightyOne")
        a82 = src.split("class TestMendEightyThree")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81
        add("tests of mend 82", a82, f"tests/{tf}, class TestMendEightyTwo")
        a83 = src.split("class TestMendEightyFour")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82
        add("tests of mend 83", a83, f"tests/{tf}, class TestMendEightyThree")
        a84 = src.split("class TestMendEightyFive")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83
        add("tests of mend 84", a84, f"tests/{tf}, class TestMendEightyFour")
        a85 = src.split("class TestMendEightySix")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84
        add("tests of mend 85", a85, f"tests/{tf}, class TestMendEightyFive")
        a86 = src.split("class TestMendEightySeven")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85
        add("tests of mend 86", a86, f"tests/{tf}, class TestMendEightySix")
        a87 = src.split("class TestMendEightyEight")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86
        add("tests of mend 87", a87, f"tests/{tf}, class TestMendEightySeven")
        a88 = src.split("class TestMendEightyNine")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87
        add("tests of mend 88", a88, f"tests/{tf}, class TestMendEightyEight")
        a89 = src.split("class TestMendNinety")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88
        add("tests of mend 89", a89, f"tests/{tf}, class TestMendEightyNine")
        a90 = src.split("class TestMendNinetyOne")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89
        add("tests of mend 90", a90, f"tests/{tf}, class TestMendNinety")
        a91 = src.split("class TestMendNinetyTwo")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90
        add("tests of mend 91", a91, f"tests/{tf}, class TestMendNinetyOne")
        a92 = src.split("class TestMendNinetyThree")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91
        add("tests of mend 92", a92, f"tests/{tf}, class TestMendNinetyTwo")
        a93 = src.split("class TestMendNinetyFour")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92
        add("tests of mend 93", a93, f"tests/{tf}, class TestMendNinetyThree")
        a94 = src.split("class TestMendNinetyFive")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93
        add("tests of mend 94", a94, f"tests/{tf}, class TestMendNinetyFour")
        a95 = src.split("class TestMendNinetySix")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94
        add("tests of mend 95", a95, f"tests/{tf}, class TestMendNinetyFive")
        a96 = src.split("class TestMendNinetySeven")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95
        a97 = src.split("class TestMendNinetyEight")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95
        add("tests of mend 96", a96, f"tests/{tf}, class TestMendNinetySix")
        add("tests of mend 97", a97 - a96, f"tests/{tf}, class TestMendNinetySeven")
        a98 = src.split("class TestMendNinetyNine")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97
        add("tests of mend 98", a98, f"tests/{tf}, class TestMendNinetyEight")
        a99 = src.split("class TestMendHundred(")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98
        a100 = src.split("class TestMendHundredOne")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98
        a101 = src.split("class TestMendHundredTwo")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98
        add("tests of mend 99", a99, f"tests/{tf}, class TestMendNinetyNine")
        add("tests of mend 100", a100 - a99, f"tests/{tf}, class TestMendHundred")
        add("tests of mend 101", a101 - a100, f"tests/{tf}, class TestMendHundredOne")
        a102 = src.split("class TestMendHundredThree")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101
        add("tests of mend 102", a102, f"tests/{tf}, class TestMendHundredTwo")
        a103 = src.split("class TestMendHundredFour")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102
        add("tests of mend 103", a103, f"tests/{tf}, class TestMendHundredThree")
        a104 = src.split("class TestMendHundredFive")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103
        add("tests of mend 104", a104, f"tests/{tf}, class TestMendHundredFour")
        a105 = src.split("class TestMendHundredSix")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104
        add("tests of mend 105", a105, f"tests/{tf}, class TestMendHundredFive")
        a106 = src.split("class TestMendHundredSeven")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105
        add("tests of mend 106", a106, f"tests/{tf}, class TestMendHundredSix")
        a107 = src.split("class TestMendHundredEight")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106
        add("tests of mend 107", a107, f"tests/{tf}, class TestMendHundredSeven")
        a108 = src.split("class TestMendHundredNine")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107
        add("tests of mend 108", a108, f"tests/{tf}, class TestMendHundredEight")
        a109 = src.split("class TestMendHundredTen")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108
        add("tests of mend 109", a109, f"tests/{tf}, class TestMendHundredNine")
        a110 = src.split("class TestMendHundredEleven")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109
        add("tests of mend 110", a110, f"tests/{tf}, class TestMendHundredTen")
        a111 = src.split("class TestMendHundredTwelve")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110
        add("tests of mend 111", a111, f"tests/{tf}, class TestMendHundredEleven")
        a112 = src.split("class TestMendHundredThirteen")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111
        add("tests of mend 112", a112, f"tests/{tf}, class TestMendHundredTwelve")
        a113 = src.split("class TestMendHundredFourteen")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112
        add("tests of mend 113", a113, f"tests/{tf}, class TestMendHundredThirteen")
        a114 = src.split("class TestMendHundredFifteen")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113
        add("tests of mend 114", a114, f"tests/{tf}, class TestMendHundredFourteen")
        a115 = src.split("class TestMendHundredSixteen")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114
        add("tests of mend 115", a115, f"tests/{tf}, class TestMendHundredFifteen")
        a116 = src.split("class TestMendHundredSeventeen")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115
        add("tests of mend 116", a116, f"tests/{tf}, class TestMendHundredSixteen")
        a117 = src.split("class TestMendHundredEighteen")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116
        add("tests of mend 117", a117, f"tests/{tf}, class TestMendHundredSeventeen")
        a118 = src.split("class TestMendHundredNineteen")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117
        add("tests of mend 118", a118, f"tests/{tf}, class TestMendHundredEighteen")
        a119 = src.split("class TestMendHundredTwenty")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118
        add("tests of mend 119", a119, f"tests/{tf}, class TestMendHundredNineteen")
        a120 = src.split("class TestMendHundredTwentyOne")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119
        add("tests of mend 120", a120, f"tests/{tf}, class TestMendHundredTwenty")
        a121 = src.split("class TestMendHundredTwentyTwo")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120
        add("tests of mend 121", a121, f"tests/{tf}, class TestMendHundredTwentyOne")
        a122 = src.split("class TestMendHundredTwentyThree")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121
        add("tests of mend 122", a122, f"tests/{tf}, class TestMendHundredTwentyTwo")
        a123 = src.split("class TestMendHundredTwentyFour")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122
        add("tests of mend 123", a123, f"tests/{tf}, class TestMendHundredTwentyThree")
        a124 = src.split("class TestMendHundredTwentyFive")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122 - a123
        add("tests of mend 124", a124, f"tests/{tf}, class TestMendHundredTwentyFour")
        a125 = src.split("class TestMendHundredTwentySix")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122 - a123 - a124
        add("tests of mend 125", a125, f"tests/{tf}, class TestMendHundredTwentyFive")
        a126 = src.split("class TestMendHundredTwentySeven")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122 - a123 - a124 - a125
        add("tests of mend 126", a126, f"tests/{tf}, class TestMendHundredTwentySix")
        a127 = src.split("class TestMendHundredTwentyEight")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122 - a123 - a124 - a125 - a126
        add("tests of mend 127", a127, f"tests/{tf}, class TestMendHundredTwentySeven")
        a128 = src.split("class TestMendHundredTwentyNine")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122 - a123 - a124 - a125 - a126 - a127
        add("tests of mend 128", a128, f"tests/{tf}, class TestMendHundredTwentyEight")
        a129 = src.split("class TestMendHundredThirty")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122 - a123 - a124 - a125 - a126 - a127 - a128
        add("tests of mend 129", a129, f"tests/{tf}, class TestMendHundredTwentyNine")
        a130 = src.split("class TestMendHundredThirtyOne")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122 - a123 - a124 - a125 - a126 - a127 - a128 - a129
        add("tests of mend 130", a130, f"tests/{tf}, class TestMendHundredThirty")
        a131 = src.split("class TestMendHundredThirtyTwo")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122 - a123 - a124 - a125 - a126 - a127 - a128 - a129 - a130
        add("tests of mend 131", a131, f"tests/{tf}, class TestMendHundredThirtyOne")
        a132 = src.split("class TestMendHundredThirtyThree")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122 - a123 - a124 - a125 - a126 - a127 - a128 - a129 - a130 - a131
        add("tests of mend 132", a132, f"tests/{tf}, class TestMendHundredThirtyTwo")
        add("tests of mend 133", src.split("class TestMendHundredThirtyFive")[0].count("def test_") - a13 - a14 - a15 - a16 - a17 - a18 - a19 - a20 - a21 - a22 - a23 - a24 - a25 - a26 - a27 - a28 - a29 - a30 - a31 - a32 - a33 - a34 - a35 - a36 - a37 - a38 - a39 - a40 - a41 - a42 - a43 - a44 - a45 - a46 - a48 - a49 - a50 - a51 - a52 - a53 - a55 - a56 - a57 - a58 - a59 - a60 - a64 - a67 - a69 - a70 - a71 - a72 - a73 - a74 - a76 - a77 - a78 - a79 - a80 - a81 - a82 - a83 - a84 - a85 - a86 - a87 - a88 - a89 - a90 - a91 - a92 - a93 - a94 - a95 - a97 - a98 - a101 - a102 - a103 - a104 - a105 - a106 - a107 - a108 - a109 - a110 - a111 - a112 - a113 - a114 - a115 - a116 - a117 - a118 - a119 - a120 - a121 - a122 - a123 - a124 - a125 - a126 - a127 - a128 - a129 - a130 - a131 - a132, f"tests/{tf}, class TestMendHundredThirtyThree")
        add("tests of mend 135", src.split("class TestMendHundredThirtyFive")[1].count("def test_") if "class TestMendHundredThirtyFive" in src else 0, f"tests/{tf}, class TestMendHundredThirtyFive")
    t925 = os.path.join(ROOT, "tests", "test_session24115_c925_table.py")  # mend 134's test is in chain 925's table test
    add("tests of mend 134", open(t925, encoding="utf-8").read().count("def test_index_not_answered_is_failed") if os.path.exists(t925) else 0,
        "tests/test_session24115_c925_table.py, test_index_not_answered_is_failed")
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
