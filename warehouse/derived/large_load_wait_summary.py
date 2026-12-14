#!/usr/bin/env python3
"""How long large loads waited, by publisher and interval: the summary of large_load_waits that names no request
(session 7008, chain 301, goal 2).

Energy Research Warehouse (ERW). Reads warehouse/output/large_load_waits.csv (internal: one row a request and stage
interval, with its range of days between dated copies and its label) and writes large_load_wait_summary (series shape,
one row a publisher, interval and figure). No request, no model call. Method: docs/methods/large_load_waits.md,
"The public summary".

For each publisher and interval (request to energized, request to a stage, and the publisher's other intervals):

  requests            the requests with a row for the interval
  measured            those labeled measured (both ends between dated copies)
  lower_bounds        those still waiting, or seen in two copies only: counted apart, never in a median
  upper_bounds        those whose end had come by the first copy that holds them
  median_at_least, median_at_most
                      in months of 30.4375 days (the standard's unit month), the days in x_days; over the measured requests only: the median of the shorter end of each range, and the median of
                      the longer end (a range of medians, never a midpoint); written only where five or more are
                      measured (the method's rule: a figure on fewer than five requests is its values, and a value would
                      describe a request)

No request is named, no megawatt is given, nothing is filled in. Each row carries its publisher's license verdict in
x_license, and x_terms the words of the publisher's terms it rests on: public only where those terms allow derived
statistics; internal where they do not or are unclear (then the question is the owner's, the default internal). The
table's license is the strictest of its rows (internal while any row is).

    python warehouse/derived/large_load_wait_summary.py            # the table (data lock)
    python warehouse/derived/large_load_wait_summary.py --out-dir D
"""
import argparse
import csv
import datetime as dt
import os
import re
import statistics
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import iso_prices as ip  # noqa: E402

NAME = "large_load_wait_summary"
SOURCE = "erw:large_load_wait_summary"
METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/large_load_waits.md"
MIN_MEDIAN = 5
# Each publisher's verdict for derived statistics, from its terms as docs/methods/large_load_waits.md and
# docs/accelerator/large_load_waits.md quote them word for word (re-read and checked by session 7008's --terms run).
VERDICTS = {
    "New York ISO": ("internal", "US-NY",
                     "NYISO's legal notice confers no license (session 149): no word of it allows the reuse of its "
                     "workbook's contents or of statistics made from them"),
    "Grant County Public Utility District": ("internal", "US-WA",
                     "\"All information collected at this Web site or through this Service becomes a public record that may "
                     "be subject to inspection by the public unless an exemption in law exists.\" and \"Public Utility District "
                     "No. 2 of Grant County, WA, All Rights Reserved\": unclear for derived statistics; the owner's question"),
    "Bonneville Power Administration": ("internal", "US",
                     "an agency of the United States government whose site states no terms of use for its documents (its "
                     "privacy page only: \"When you visit our website to read pages or download information, we "
                     "automatically collect and store the following information only:\"); unclear; held internal until a "
                     "person rules, as the method says"),
    "Alberta Electric System Operator (Canada)": ("internal", "CA-AB",
                     "\"The material may be used and copied for non-commercial, personal or educational purposes, provided "
                     "that the material is not modified and that copyright notices are not deleted.\" and \"Any other use of "
                     "this material without the AESO's written permission is prohibited.\": not for the ERW's use without "
                     "permission"),
}
# Chain 870, session 17070 (Samuel's part B of 11 December 2026): Texas beside New York and Bonneville. ERCOT names no
# request in anything it publishes, and the monthly report Protocol 3.2.7 asks of it (NPRR1267: requests aggregated by load
# zone, TSP, type, submission quarter, requested energization quarter, size and status, at least five customers a
# category) is not in effect: ERCOT's list of approved NPRRs gives it no effective date. So no ERCOT wait is measured
# request by request, and the counts large_load_waits keeps for the other publishers cannot be made. What ERCOT states in
# aggregate, in dated documents, is read here by code from the documents as saved (warehouse/raw/large_load_statements,
# passes S308 and S870), each figure from its sentence, with its page, and nothing else:
#   the pause cohort: 17 large loads that "have finished all ERCOT processes except have not received ERCOT's approval to
#     energize" (TAC, 26 August 2026), approvals paused by Market Notice M-A080326-01 of 3 August 2026: they had waited
#     at least the 23 days between the two dates for that approval alone (a lower bound: every one is still waiting);
#   ERCOT's own condition for lifting it ("would not approve any authorization to energize data center Large Loads until
#     the Batch Zero Verification was complete") and the day it filed the verification's results (10 December 2026), and
#     its approved total, 9,456 MW in both its July and its October 2026 overviews: in the note, not as a bound;
#   two QSA cohorts and the quarter ERCOT projects for their energization: an EXPECTED interval, from the QSA's date to
#     the projected quarter's first and last day, never a measured one;
#   Batch Zero: the loads qualified in the verification (10 December 2026) and the day ERCOT was required to publish its study.
ERCOT_PUB = "ERCOT"
ERCOT_TERMS = ("ERCOT's terms (https://www.ercot.com/help/terms): \"raw data provided in public portions of this website may be used, "
               "reproduced, and redistributed in compilations, charts, and analyses without maintaining such notices.\"")
ERCOT_DOCS = {
    "deck": ("S308", "ercot__Batch_Zero_Update_TAC_08262026.pptx.raw.txt", "2026-08-26",
             "ERCOT, Batch Zero Update, Technical Advisory Committee, 26 August 2026 (Batch_Zero_Update_TAC_08262026.pptx in 10.-Large-Load-Issues.zip)",
             "https://www.ercot.com/files/docs/2026/08/25/10.-Large-Load-Issues.zip", "slide"),
    "audit": ("S870", "ercot__Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf.txt", "2026-12-10",
              "ERCOT, Batch Zero Eligibility Verification and Audit Report, 10 December 2026",
              "https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf", "page"),
    "jul": ("S870", "ercot__ERCOT-Monthly-Operational-Overview-July-2026.pdf.txt", "2026-08-17",
            "ERCOT, Monthly Operational Overview, July 2026", "https://www.ercot.com/files/docs/2026/08/17/ERCOT-Monthly-Operational-Overview-July-2026.pdf", "page"),
    "oct": ("S870", "ercot__ERCOT-Monthly-Operational-Overview-October-2026.pdf.txt", "2026-11-17",
            "ERCOT, Monthly Operational Overview, October 2026", "https://www.ercot.com/files/docs/2026/11/17/ERCOT-Monthly-Operational-Overview-October-2026.pdf", "page"),
}
MONTHS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September",
                                       "October", "November", "December"], 1)}
COLS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "source", "source_url", "retrieved_at",
        "x_publisher", "x_interval", "x_days", "x_license", "x_terms", "x_note"]
MONTH_DAYS = 30.4375   # the unit month of the data standard (interconnection_durations writes its waits so)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _find(pages, pattern, what):
    """(match, page number) of the first page whose text, its white space made single, matches; raises if none does."""
    rx = re.compile(pattern)
    for i, p in enumerate(pages, 1):
        m = rx.search(" ".join(p.split()))
        if m:
            return m, i
    raise ValueError(f"ERCOT: {what}: the sentence is not in the saved document")


def words(d):
    """A day in words, as the ERW writes one: 3 August 2026."""
    return f"{d.day} {d:%B %Y}"


def _date(words):
    m = re.match(r"(" + "|".join(MONTHS) + r") (\d{1,2}), (\d{4})", words)
    return dt.date(int(m.group(3)), MONTHS[m.group(1)], int(m.group(2)))


def ercot_rows(raw_root, now):
    """Texas's rows, from ERCOT's dated documents as saved (see ERCOT_DOCS). Raises if a document or a sentence is not
    there: nothing is filled in."""
    pages = {}
    for k, (pas, name, _, _, _, _) in ERCOT_DOCS.items():
        with open(os.path.join(raw_root, pas, "text", name), encoding="utf-8") as f:
            pages[k] = f.read().split("\f")
    cite = lambda k, n: f"{ERCOT_DOCS[k][3]}, {ERCOT_DOCS[k][5]} {n}, {ERCOT_DOCS[k][4]}"
    m_p, pg_p = _find(pages["deck"], r"(\w+ \d{1,2}, \d{4}) . Issued a Market Notice pausing the Batch Zero study process", "the pause's day")
    paused = _date(m_p.group(1))
    m_c, pg_c = _find(pages["deck"], r"(\d+) large loads \(([\d,]+) MW total peak demand over 5 years\) These large loads have finished all ERCOT processes except have not received ERCOT.s approval to energize", "the pause cohort")
    deck_day = dt.date.fromisoformat(ERCOT_DOCS["deck"][2])
    m_cond, pg_cond = _find(pages["audit"], r"would not approve any authorization to energize data center Large Loads until the Batch Zero Verification was complete", "ERCOT's condition")
    _find(pages["audit"], r"This report fulfills ERCOT.s commitment to compile the results of the Batch Zero Verification", "the verification's results")
    m_q, pg_q = _find(pages["audit"], r"Total (\d+) ([\d,]+) (\d+) ([\d,]+)", "the loads qualified")
    m_due, pg_due = _find(pages["audit"], r"publish on (\w+ \d{1,2}, \d{4})", "the study report's day")
    a2e = {}
    for k in ("jul", "oct"):
        m, pg = _find(pages[k], r"Of the ([\d,]+) MW that have received Approval to Energize, ERCOT has observed a non-simultaneous monthly peak consumption of ([\d,]+) MW in (\w+ \d{4})", "the approved total")
        a2e[k] = (int(m.group(1).replace(",", "")), m.group(3), pg)
    audit_day = dt.date.fromisoformat(ERCOT_DOCS["audit"][2])
    base = dict(freq="", geo="US-TX", source=SOURCE, source_url=METHOD_URL, retrieved_at=now, x_publisher=ERCOT_PUB,
                x_license="public", x_terms=ERCOT_TERMS, x_note="", x_days="")
    out = []
    # 1. the pause cohort: a lower bound for every load in it
    ent = "llwaitsum:ercot:approval_to_energize_paused"
    n = int(m_c.group(1))
    waited = (deck_day - paused).days
    note = (f"ERCOT states the count, not the loads: {cite('deck', pg_c)}; paused since {words(paused)} ({cite('deck', pg_p)}). "
            f"Every one is still waiting at the deck's date, so each wait is a lower bound and no median is made. ERCOT would approve "
            f"none of them until its Batch Zero Verification was complete ({cite('audit', pg_cond)}) and filed the verification's "
            f"results on {words(audit_day)}, {(audit_day - paused).days} days after the pause began; its approved total was "
            f"{a2e['jul'][0]:,} MW in {a2e['jul'][1]} and {a2e['oct'][0]:,} MW in {a2e['oct'][1]} ({cite('jul', a2e['jul'][2])}; "
            f"{cite('oct', a2e['oct'][2])})")
    b = dict(base, ts_utc=f"{deck_day}T00:00:00Z", x_interval="approval to energize, held by the pause (finished every other ERCOT process)")
    for var, val in (("requests", n), ("measured", 0), ("lower_bounds", n), ("upper_bounds", 0)):
        out.append(dict(b, entity=ent, variable=var, value=str(val), unit="count", x_note=note))
    out.append(dict(b, entity=ent, variable="waited_at_least", value=round(waited / MONTH_DAYS, 2), unit="month", x_days=waited,
                    x_note=f"from the pause ({paused}) to the deck that still counts them waiting ({deck_day}); " + note))
    # 2. the QSA cohorts: ERCOT's projected quarter, an expected interval
    for m in re.finditer(r"(\d+) large loads representing approximately ([\d,]+) MW are (?:expected in|potentially eligible for) the (\w+ \d{1,2}) QSA \(projected energization Q(\d) (\d{4})\)",
                         " ".join(" ".join(pages["deck"]).split())):
        qsa = _date(f"{m.group(3)}, {paused.year}")
        q, y = int(m.group(4)), int(m.group(5))
        first = dt.date(y, 3 * q - 2, 1)
        last = (dt.date(y + (q == 4), (3 * q) % 12 + 1, 1) - dt.timedelta(days=1))
        _, pg = _find(pages["deck"], re.escape(m.group(0)), "a QSA cohort")
        ent = f"llwaitsum:ercot:qsa_{qsa:%Y_%m}_to_projected_energization"
        b = dict(base, ts_utc=f"{deck_day}T00:00:00Z", x_interval=f"the {words(qsa)} QSA to the projected energization quarter (Q{q} {y}): expected, not measured")
        note = f"ERCOT's projection, not a measured wait: {cite('deck', pg)}. ERCOT: QSA inclusion does not by itself authorize energization."
        out.append(dict(b, entity=ent, variable="requests", value=str(int(m.group(1))), unit="count", x_note=note))
        for var, day in (("expected_at_least", first), ("expected_at_most", last)):
            d = (day - qsa).days
            out.append(dict(b, entity=ent, variable=var, value=round(d / MONTH_DAYS, 2), unit="month", x_days=d,
                            x_note=f"from the QSA ({qsa}) to the {'first' if var.endswith('least') else 'last'} day of Q{q} {y} ({day}); " + note))
    if not any(r["entity"].startswith("llwaitsum:ercot:qsa_") for r in out):
        raise ValueError("ERCOT: no QSA cohort in the saved deck")
    # 3. Batch Zero: the loads qualified on the verification, and the day the study's report is due
    ent = "llwaitsum:ercot:batch_zero_qualified"
    due = _date(m_due.group(1))
    out.append(dict(base, ts_utc=f"{audit_day}T00:00:00Z", entity=ent, variable="requests", value=str(int(m_q.group(1))), unit="count",
                    x_interval="Batch Zero, qualified on the verification; waiting on the Batch Zero study",
                    x_note=(f"{cite('audit', pg_q)} (the table's total; {int(m_q.group(3))} disqualified). ERCOT was required to publish the "
                            f"Batch Zero study's report on {words(due)} ({cite('audit', pg_due)}), {(due - audit_day).days} days after the "
                            "verification's report; no energization date is stated for these loads")))
    return out


def summarize(rows, now):
    """The summary rows from the waits table's rows (dicts)."""
    by = {}
    for r in rows:
        by.setdefault((r["entity"], r["interval"]), []).append(r)
    last = {}
    for r in rows:
        last[r["entity"]] = max(last.get(r["entity"], ""), r.get("last_copy_date", ""))
    out = []
    for (pub, interval), g in sorted(by.items()):
        lic, geo, terms = VERDICTS.get(pub, ("internal", "", "no verdict written for this publisher: internal by default"))
        ids = {r["request_id"] for r in g}
        measured = [r for r in g if r["label"] == "measured"]
        lower = [r for r in g if r["label"] in ("lower bound", "two copies only")]
        upper = [r for r in g if r["label"] == "upper bound"]
        base = dict(ts_utc=f"{last[pub]}T00:00:00Z" if last.get(pub) else "", freq="", geo=geo, source=SOURCE,
                    source_url=METHOD_URL, retrieved_at=now, x_publisher=pub, x_interval=interval, x_license=lic,
                    x_terms=terms, x_note="", x_days="")
        ent = f"llwaitsum:{slug(pub)}:{slug(interval)}"
        for var, val in (("requests", len(ids)), ("measured", len({r['request_id'] for r in measured})),
                         ("lower_bounds", len({r['request_id'] for r in lower})),
                         ("upper_bounds", len({r['request_id'] for r in upper}))):
            out.append(dict(base, entity=ent, variable=var, value=str(int(val)), unit="count"))
        lo = [num(r["days_at_least"]) for r in measured if num(r["days_at_least"]) is not None]
        hi = [num(r["days_at_most"]) for r in measured if num(r["days_at_most"]) is not None]
        if len(lo) >= MIN_MEDIAN and len(hi) >= MIN_MEDIAN:
            m_lo, m_hi = statistics.median(lo), statistics.median(hi)
            out.append(dict(base, entity=ent, variable="median_at_least", value=round(m_lo / MONTH_DAYS, 2), unit="month",
                            x_days=m_lo, x_note=f"median of the shorter end over {len(lo)} measured requests, {m_lo:g} days"))
            out.append(dict(base, entity=ent, variable="median_at_most", value=round(m_hi / MONTH_DAYS, 2), unit="month",
                            x_days=m_hi, x_note=f"median of the longer end over {len(hi)} measured requests, {m_hi:g} days"))
    return pd.DataFrame(out, columns=COLS)


def main(argv=None):
    ap = argparse.ArgumentParser(description="The summary of large_load_waits that names no request")
    ap.add_argument("--out-dir")
    ap.add_argument("--in-dir", default=None)
    ap.add_argument("--raw-root", default=os.path.join(ROOT, "warehouse", "raw", "large_load_statements"),
                    help="the folder that holds the statements' passes (S308, S870) with ERCOT's saved texts")
    a = ap.parse_args(argv)
    src = os.path.join(a.in_dir or ip.OUT_DIR, "large_load_waits.csv")
    if a.out_dir:
        ip.set_out_dir(a.out_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    now = f"{run_id[:4]}-{run_id[4:6]}-{run_id[6:8]}T{run_id[9:11]}:{run_id[11:13]}:{run_id[13:15]}Z"
    log = ip.Log(os.path.join(ip.LOG_DIR, f"{NAME}_{run_id}.log"))
    with open(src, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(ln for ln in f if not ln.startswith("#")))
    with open(src, encoding="utf-8") as f:
        retrieved = next((ln.strip("# \n") for ln in f if ln.startswith("# Retrieved")), "")
    s = summarize(rows, now)
    # chain 870 (part B): Texas, from ERCOT's dated documents in aggregate (ercot_rows); fails loudly if one is not saved
    tx = ercot_rows(a.raw_root, now)
    s = pd.concat([s, pd.DataFrame(tx, columns=COLS)], ignore_index=True)
    if not len(s):
        print(f"{NAME} FAILED: no rows in {src}; nothing written")
        return 1
    pubs = s.drop_duplicates("x_publisher")
    header = [
        f"Energy Research Warehouse (ERW): how long large loads waited, by publisher and interval, from dated copies of their queues; no request named, no megawatt given (session 7008, chain 301)",
        "Shape: series (docs/datastandard.md v0). entity llwaitsum:<publisher>:<interval>; variable requests, measured, lower_bounds, upper_bounds (count) and, where five or more are measured, median_at_least and median_at_most (unit month, 30.4375 days, with the median in whole days in x_days: the median of the shorter and of the longer end of the measured ranges, never a midpoint); for ERCOT, waited_at_least (a lower bound) and expected_at_least, expected_at_most (ERCOT's projection), in months with days in x_days; ts_utc the publisher's latest dated copy (ERCOT: the document's date); x_license and x_terms each publisher's verdict for derived statistics and the words it rests on.",
        "Derived from: large_load_waits",
        "Texas (chain 870): ERCOT names no request and its Protocol 3.2.7 report (NPRR1267) is not in effect, so no ERCOT wait is measured request by request. "
        "Texas's rows are ERCOT's own aggregates from its dated documents (llwaitsum:ercot:*): a count and a lower bound for the loads held by the pause of "
        "3 August 2026; ERCOT's projected energization quarter for two QSA cohorts, marked expected_at_least and expected_at_most (expected, never measured); "
        "the loads qualified in Batch Zero. Each row's x_note names the document, its page and its address.",
        f"Input: large_load_waits, {len(rows):,} rows ({retrieved})",
        f"Retrieved: {run_id} (UTC) by warehouse/derived/large_load_wait_summary.py; no request, no model call",
        f"Method: {METHOD_URL} (\"The public summary\")",
        "Source: erw:large_load_wait_summary, the ERW's summary of large_load_waits (each publisher's dated copies in that table's header)",
        "License: internal. " + "; ".join(f"{r.x_publisher}: {r.x_license}" for r in pubs.itertuples())
        + ". A publisher's rows become public only when its terms allow derived statistics (a person's ruling for the unclear ones).",
    ]
    path = os.path.join(ip.OUT_DIR, NAME + ".csv")
    if os.path.exists(path):
        os.remove(path)   # written whole from large_load_waits each run
    ip.write_snapshot(s, NAME, header, log, cols=COLS)
    if not a.out_dir:
        ip.update_sources([dict(source=SOURCE, publisher="Energy Research Warehouse (ERW), derived",
                                report="How long large loads waited, by publisher and interval (docs/methods/large_load_waits.md)",
                                report_url=METHOD_URL, document_list="docs/methods/large_load_waits.md", license="internal",
                                tables=[NAME])])
    print(f"{NAME}: {len(s)} rows, {s['x_publisher'].nunique()} publishers, {s['entity'].nunique()} publisher and interval cells")
    log.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
