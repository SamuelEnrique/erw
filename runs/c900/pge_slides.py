"""Chain 900, part E (session 21018): PG&E's data-center pipeline by stage, as each quarter's earnings slides (filed in
the same Form 8-K as the release, an HTML exhibit named "...earningspresentation...") print it. Through
warehouse/connectors/sec_edgar.py's client; the 8-K list is runs/c900/raw_pge/filings.json (sec_queue_sentences.py).
    python runs/c900/pge_slides.py fetch     the slides of each 8-K filed from 2024, once
    python runs/c900/pge_slides.py read      no request: the slide's words around "Data Center Pipeline", printed
"""
import html
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RAW = os.path.join(ROOT, "runs", "c900", "raw_pge")
CIK = 1004980


def fetch():
    spec = importlib.util.spec_from_file_location("sec_c900", os.path.join(ROOT, "warehouse", "connectors", "sec_edgar.py"))
    sec = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sec)
    c = sec.Client(print)
    fl = json.load(open(os.path.join(RAW, "filings.json")))
    for x in fl:
        if x["filed"] < "2024-01-01" or x.get("slides"):
            continue
        base = f"https://www.sec.gov/Archives/edgar/data/{CIK}/{x['accession'].replace('-', '')}"
        ix = c.get(base + "/index.json")
        names = [i["name"] for i in ix.json().get("directory", {}).get("item", [])] if ix.status_code == 200 else []
        sl = [n for n in names if re.search(r"presentation", n, re.I) and n.lower().endswith((".htm", ".html"))]
        if not sl:
            print(f"{x['filed']}: no presentation in {names}")
            continue
        x["slides"] = f"{base}/{sl[0]}"
        r = c.get(x["slides"])
        print(f"{x['filed']}: {sl[0]} HTTP {r.status_code}, {len(r.content)} bytes")
        if r.status_code == 200:
            open(os.path.join(RAW, x["accession"] + "_slides.htm"), "wb").write(r.content)
    json.dump(fl, open(os.path.join(RAW, "filings.json"), "w"), indent=1)
    print(f"requests this run: {c.n}")


def read():
    fl = json.load(open(os.path.join(RAW, "filings.json")))
    for x in sorted(fl, key=lambda y: y["filed"]):
        p = os.path.join(RAW, x["accession"] + "_slides.htm")
        if not os.path.exists(p):
            continue
        s = open(p, encoding="utf-8", errors="replace").read()
        s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))
        print(f"== filed {x['filed']} {x['slides']}")
        for m in re.finditer(r"Data Center Pipeline|data center pipeline|Pipeline Highlights", t):
            print("   " + t[max(0, m.start() - 100): m.start() + 700])
            break


MON = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September",
                                   "October", "November", "December"], 1)}
MON.update({"Sept": 9})
STAGES = ["Total", "Application & Preliminary Engineering", "Intake & Preliminary Engineering", "Final Engineering",
          "Interconnection Construction Agreement", "Construction"]


def text_of(p):
    s = open(p, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))


def month_end(label):
    m = re.match(r"(\w+)\s+(\d{4})", label)
    mo, y = MON[m.group(1)], int(m.group(2))
    import calendar
    return f"{y}-{mo:02d}-{calendar.monthrange(y, mo)[1]:02d}"


def table():
    """Rows: one a stage, a column date and a deck. Two-column decks ("MWs <Month Year> <Month Year>" then each stage
    label followed by its two values) are read pair by pair. The deck of February 2025 prints one column
    ("2/4/2025 MWs Total 5,500 Intake & Preliminary Engineering 4,050 Final Engineering Construction 50 ... 1,400"):
    its Final Engineering value stands apart from its label, so it is taken only if Total less the other two equals
    it, and marked so."""
    import csv
    import datetime as dt
    fl = json.load(open(os.path.join(RAW, "filings.json")))
    rows = []
    for x in sorted(fl, key=lambda y: y["filed"]):
        p = os.path.join(RAW, x["accession"] + "_slides.htm")
        if not os.path.exists(p):
            continue
        t = text_of(p)
        m = re.search(r"MWs\s+((?:" + "|".join(MON) + r")\s+\d{4})\d?\s+((?:" + "|".join(MON) + r")\s+\d{4})\d?\s+Total", t)
        if m:
            cols = [m.group(1), m.group(2)]
            seg = t[m.end() - len("Total"): m.end() + 400]
            for st in STAGES:
                mm = re.search(re.escape(st) + r"\s+([\d,]+)\s+([\d,]+)", seg)
                if st == "Construction":
                    mm = re.search(r"(?<!Interconnection )(?<!Agreement )\bConstruction\s+([\d,]+)\s+([\d,]+)", seg)
                if not mm:
                    continue
                for k in (0, 1):
                    rows.append(dict(stage=st, as_of=month_end(cols[k]), as_of_label=cols[k], mw=mm.group(k + 1).replace(",", ""),
                                     deck_filed=x["filed"], source_url=x["slides"], x_note="", x_words=mm.group(0)))
            continue
        m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4}) MWs Total ([\d,]+) Intake & Preliminary Engineering ([\d,]+) Final Engineering Construction ([\d,]+)", t)
        if m:
            d = f"{m.group(3)}-{int(m.group(1)):02d}-{int(m.group(2)):02d}"
            tot, ipe, con = (int(v.replace(",", "")) for v in m.group(4, 5, 6))
            near = t[m.end(): m.end() + 400]
            fe = [int(v.replace(",", "")) for v in re.findall(r"\b(\d{1,2},\d{3})\b", near)]
            for st, v in (("Total", tot), ("Intake & Preliminary Engineering", ipe), ("Construction", con)):
                rows.append(dict(stage=st, as_of=d, as_of_label=f"{m.group(1)}/{m.group(2)}/{m.group(3)}", mw=v, deck_filed=x["filed"],
                                 source_url=x["slides"], x_note="", x_words=m.group(0)))
            if tot - ipe - con in fe:
                rows.append(dict(stage="Final Engineering", as_of=d, as_of_label=f"{m.group(1)}/{m.group(2)}/{m.group(3)}", mw=tot - ipe - con,
                                 deck_filed=x["filed"], source_url=x["slides"],
                                 x_note="the value stands apart from its label in the slide's text; taken because Total less the other two stages equals it",
                                 x_words=m.group(0)))
            for mm in re.finditer(r"Pipeline as of (\w+ \d{4})", t):
                pass
    for r in rows:
        print(f"  {r['as_of']} ({r['as_of_label']}) {r['stage']}: {int(r['mw']):,} MW   [deck filed {r['deck_filed']}]{'  * ' + r['x_note'][:40] if r['x_note'] else ''}")
    if "--write" in sys.argv:
        out = os.path.join(ROOT, "warehouse", "output", "analysis_internal", "pge_data_center_pipeline.csv")
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        head = ["# Energy Research Warehouse (ERW): PG&E's data-center pipeline by stage, as its quarterly earnings slides print it (INTERNAL: outside coverage, the live set and every release; read by no page)",
                "# Shape: one row a stage, column date and deck. A deck prints two columns (the quarter before and the quarter): both are kept, so a quarter can stand twice, as first printed and as restated; nothing is reconciled. The pipeline is \"applications for new data center load requesting 20 MW or more\" (the held row of utility_large_load_queue_totals).",
                f"# Retrieved: {now} (UTC) by runs/c900/pge_slides.py (chain 900, session 21018) from the slides saved under runs/c900/raw_pge/, through warehouse/connectors/sec_edgar.py's client",
                "# Source: sec:edgar PG&E Corporation, Form 8-K (Item 2.02) exhibits, earnings presentations, https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001004980",
                "# License: public (the SEC's Website Dissemination sentence, the license record's read of the publisher)."]
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", newline="", encoding="utf-8") as f:
            f.write("\n".join(head) + "\n")
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"{out}: {len(rows)} rows")


if __name__ == "__main__":
    {"fetch": fetch, "read": read, "table": table}[sys.argv[1]]()
