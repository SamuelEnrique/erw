"""Chain 900, part E (session 21036): FirstEnergy's data-center demand as each quarter's "Strategic & Financial
Highlights" deck (Form 8-K Item 2.02, exhibit 99.2) prints it, from the decks sec_slides.py saved under
runs/c900/raw_firstenergy/ (filed 8 February 2024 to 27 October 2026; the 8-Ks of 29 October 2024 and 26 February 2025
carry no exhibit 99.2). No request.

Two kinds of row, each with the words it was read from:
  table      the deck's state table "Cumulative Data Center Demand (MW)": for OH, PA, MD, WV, NJ and FE, Contracted,
             Pipeline and Total at three horizon years (2026F, 2031F, and 2035F or 2036F, as the deck heads them).
             Pipeline's first column prints "-" (none); it is kept as printed. Total is checked against Contracted plus
             Pipeline and the check is written in x_check.
  statement  a figure stated in words (load studies, contracted and pipeline demand in the decks before the table).
The measure is the deck's own; nothing is carried from one deck to another.
    python -I runs/c900/sec_pipe/fe_pipeline.py [--csv OUT]
"""
import csv
import datetime as dt
import html
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
RAW = os.path.join(ROOT, "runs", "c900", "raw_firstenergy")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # -I ignores PYTHONIOENCODING
NUM = r"(-|[\d,]+)"
STATES = ["OH", "PA", "MD", "WV", "NJ", "FE"]
# (measure, unit, pattern, group, bound)
STATEMENTS = [
    ("active or contracted demand in the 2025-2029 plan", "GW", r"2025-2029 plan includes ([\d.]+) ?GW of active or contracted demand", 1, "as stated"),
    ("large load studies since January 2024 (over 100 studies), at 31 March 2025", "GW", r"Over 100 large load studies since January 2024; representing (\d+)\+ GW at 3/31/25", 1, "more than"),
    ("large load studies since January 2024, at 31 December 2024 (as the deck of April 2025 states it)", "GW", r"representing \d+\+ GW at 3/31/25 vs\. (\d+)\+ GW at 12/31/24", 1, "more than"),
    ("long-term pipeline demand, beyond 2029F", "MW", r"Long-term pipeline demand \(beyond 2029F\) increased by 80%\+ since February 2025 \(([\d,]+) MW vs\. [\d,]+ MW\)", 1, "as stated"),
    ("long-term pipeline demand, beyond 2029F, February 2025 (as the deck of July 2025 states it)", "MW", r"\(([\d,]+) MW vs\. ([\d,]+) MW\) . Contracted", 2, "as stated"),
    ("contracted demand in 2029F", "MW", r"Contracted demand in 2029F increased by ~25% since February 2025 \(([\d,]+) MW vs\. [\d,]+ MW\)", 1, "as stated"),
    ("contracted demand in 2029F, February 2025 (as the deck of July 2025 states it)", "MW", r"Contracted demand in 2029F increased by ~25% since February 2025 \([\d,]+ MW vs\. ([\d,]+) MW\)", 1, "as stated"),
    ("new large load studies received in 2025 (count, to the deck's date)", "studies", r"In 2025, received over (\d+) new large load studies", 1, "more than"),
    ("long-term pipeline demand", "GW", r"FE.s long-term Pipeline demand of ([\d.]+) GW has nearly doubled since February 2025", 1, "as stated"),
    ("long-term contracted demand", "GW", r"FE.s long-term Contracted demand of ([\d.]+) GWs has increased", 1, "as stated"),
    ("large load studies received in 2025, not in the pipeline", "GW", r"In 2025, received large load studies representing (\d+) GWs", 1, "as stated"),
    ("load studies over 500 MW, not contracted or in the pipeline (potential additions)", "GW",
     r"Potential Additions \(Not in Pipeline\) Load Studies \(GW\) \(\d\) (\d+)", 1, "as stated"),
    ("load studies over 500 MW, not contracted or in the pipeline (potential additions), trailing twelve months", "GW",
     r"Potential Additions \(Not in Pipeline\) Load Studies \(\d\) (\d+) GW", 1, "as stated"),
]


def text_of(p):
    s = open(p, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s.replace("’", "'"))


def quarter_reported(filed):
    y, m = int(filed[:4]), int(filed[5:7])
    q = (m - 1) // 3
    return f"Q4 {y - 1}" if q == 0 else f"Q{q} {y}"


def n(v):
    return None if v == "-" else int(v.replace(",", ""))


def rows():
    out = []
    for x in sorted(json.load(open(os.path.join(RAW, "slides.json"))), key=lambda y: y["filed"]):
        base = dict(deck_filed=x["filed"], quarter_reported=quarter_reported(x["filed"]), source_url=x.get("url", ""))
        if x.get("file") in (None, "none"):
            out.append(dict(base, kind="none", scope="", measure="(the 8-K carries no exhibit 99.2)", horizon="", value="", unit="", bound="", x_check="", x_words=""))
            continue
        t = text_of(os.path.join(RAW, x["file"]))
        k = 0
        m = re.search(r"(20\d\dF) (20\d\dF) (20\d\dF) OH Contracted", t)
        if m:
            years = m.group(1, 2, 3)
            seg = t[m.start(): m.start() + 900]
            for st in STATES:
                mm = re.search(rf"\b{st} Contracted {NUM} {NUM} {NUM} Pipeline {NUM} {NUM} {NUM} Total {NUM} {NUM} {NUM}", seg)
                if not mm:
                    out.append(dict(base, kind="table", scope=st, measure="(row not read)", horizon="", value="", unit="MW", bound="", x_check="", x_words=""))
                    continue
                v = [n(g) for g in mm.groups()]
                for j, yr in enumerate(years):
                    c, p, tot = v[j], v[3 + j], v[6 + j]
                    chk = "Total = Contracted + Pipeline" if tot == (c or 0) + (p or 0) else f"Total {tot} is not Contracted + Pipeline {(c or 0) + (p or 0)}"
                    for meas, val, raw in (("contracted", c, mm.group(1 + j)), ("pipeline", p, mm.group(4 + j)), ("total", tot, mm.group(7 + j))):
                        k += 1
                        out.append(dict(base, kind="table", scope=st, measure=meas, horizon=yr, value="" if val is None else val, unit="MW",
                                        bound="as printed" if val is not None else "printed as -", x_check=chk, x_words=mm.group(0)))
        for meas, unit, pat, g, bound in STATEMENTS:
            mm = re.search(pat, t)
            if mm:
                k += 1
                out.append(dict(base, kind="statement", scope="FE", measure=meas, horizon="", value=mm.group(g).replace(",", ""), unit=unit,
                                bound=bound, x_check="", x_words=mm.group(0)))
        if not k:
            out.append(dict(base, kind="none", scope="", measure="(no data-center demand figure in the deck's text)", horizon="", value="", unit="", bound="", x_check="", x_words=""))
    return out


if __name__ == "__main__":
    rs = rows()
    for r in rs:
        if r["kind"] == "table" and r["scope"] != "FE":
            continue
        print(f"{r['deck_filed']} ({r['quarter_reported']}) {r['kind']:<9} {r['scope']:<3} {r['horizon']:<6} {str(r['value']):>7} {r['unit']:<7} {r['measure']}  {r['x_check'][:40]}")
    bad = [r for r in rs if r["x_check"].startswith("Total ") and "is not" in r["x_check"]]
    print(f"{len(rs)} rows from {len({r['deck_filed'] for r in rs})} decks; state rows read: {sum(1 for r in rs if r['kind'] == 'table')}; "
          f"totals not equal to contracted plus pipeline: {len(bad)}")
    for r in bad:
        print("   ", r["deck_filed"], r["scope"], r["horizon"], r["x_check"])
    if "--csv" in sys.argv:
        p = sys.argv[sys.argv.index("--csv") + 1]
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        head = ["# Energy Research Warehouse (ERW): FirstEnergy's data-center demand, contracted and pipeline, and its large-load studies, as its quarterly decks print them (INTERNAL: outside coverage, the live set and every release; read by no page)",
                "# Shape: one row a figure and deck. kind table: the deck's state table (MW, cumulative, at three horizon years as the deck heads them); kind statement: a figure in the deck's words. Nothing is carried from one deck to another.",
                f"# Retrieved: {now} (UTC) by runs/c900/sec_pipe/fe_pipeline.py (chain 900, session 21036) from the decks saved under runs/c900/raw_firstenergy/ by runs/c900/sec_slides.py (fetched 2026-12-15 06:19 UTC), through warehouse/connectors/sec_edgar.py's client",
                "# Source: sec:edgar FirstEnergy Corp., Form 8-K (Item 2.02) exhibit 99.2, Strategic & Financial Highlights, https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001031296",
                "# License: public (the SEC's Website Dissemination sentence, the license record's read of the publisher)."]
        with open(p, "w", newline="", encoding="utf-8") as f:
            f.write("\n".join(head) + "\n")
            w = csv.DictWriter(f, fieldnames=["deck_filed", "quarter_reported", "kind", "scope", "measure", "horizon", "value", "unit", "bound", "x_check", "source_url", "x_words"], lineterminator="\n")
            w.writeheader()
            w.writerows(rs)
        print(f"{p}: {len(rs)} rows")
