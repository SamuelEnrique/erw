"""Chain 900, part E (session 21014): ERCOT's large-load figures from dated documents the warehouse's table does not
read, written to an INTERNAL table (warehouse/output/analysis_internal/ercot_large_load_overview.csv): outside
coverage, the live set and every release, read by no page. Texas's large-load figures stay in the warehouse and the
internal view (chain 900's line); the public table ercot_large_load_status is not touched.

Two kinds of document, each read with the connector's own functions (warehouse/connectors/ercot_large_load_status.py:
pages_of, report_date, figures), so a figure is taken only from a sentence in ERCOT's words:
  - ERCOT's Monthly Operational Overviews of June to October 2026 (posted under /files/docs/ and listed on
    https://www.ercot.com/committees/board): since July 2026 they state the status update's sentences (chain 875's
    finding, row C875-2 of docs/state/landing_request_window2.md, for window 1 to write).
  - ERCOT's "LLI Queue Status Update" decks of 2022 to 2024 under /files/docs/, which the connector never reaches (it
    reads this year's and last year's meeting pages only). A deck that states no figure in words gives no row and is
    named.
ercot.com's robots file was read first (14 December 2026 12:07 UTC): /files/docs/ is not disallowed; it names no AI
agent and sets no crawl delay. One request a document, five seconds apart; each response's bytes kept under
runs/c900/raw_ercot/ with a manifest. Run under the data lock:

    python warehouse/lock.py run --task "c900 ercot overviews" -- <python> runs/c900/ercot_overviews.py
"""
import csv
import datetime as dt
import hashlib
import importlib.util
import os
import re
import sys
import time

import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
spec = importlib.util.spec_from_file_location("lls_c900", os.path.join(ROOT, "warehouse", "connectors", "ercot_large_load_status.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

OUT_DIR = os.path.join(ROOT, "warehouse", "output", "analysis_internal")
OUT = os.path.join(OUT_DIR, "ercot_large_load_overview.csv")
RAW = os.path.join(ROOT, "runs", "c900", "raw_ercot")
HELD = os.path.join(ROOT, "warehouse", "output", "ercot_large_load_status.csv")
OVERVIEW = "ercot:monthly_operational_overview"
DECK = "ercot:lli_queue_status_update"
URLS = [
    (OVERVIEW, "https://www.ercot.com/files/docs/2026/07/17/ERCOT-Monthly-Operational-Overview-June-2026.pdf"),
    (OVERVIEW, "https://www.ercot.com/files/docs/2026/08/17/ERCOT-Monthly-Operational-Overview-July-2026.pdf"),
    (OVERVIEW, "https://www.ercot.com/files/docs/2026/09/16/ERCOT-Monthly-Operational-Overview-August-2026.pdf"),
    (OVERVIEW, "https://www.ercot.com/files/docs/2026/10/16/ERCOT-Monthly-Operational-Overview-September.pdf"),
    (OVERVIEW, "https://www.ercot.com/files/docs/2026/11/17/ERCOT-Monthly-Operational-Overview-October-2026.pdf"),
    (DECK, "https://www.ercot.com/files/docs/2022/09/26/LLI%20Queue%20Status%20Update%20-%202022-09-26.pdf"),
    (DECK, "https://www.ercot.com/files/docs/2022/10/24/LLI%20Queue%20Update%20-%202022-10-24.pdf"),
    (DECK, "https://www.ercot.com/files/docs/2023/05/31/LLI%20Queue%20Status%20Update%20-%202023-05-31.pdf"),
    (DECK, "https://www.ercot.com/files/docs/2023/09/06/LLI%20Queue%20Status%20Update%20-%202023-09-06.pdf"),
    (DECK, "https://www.ercot.com/files/docs/2023/10/20/LLI%20Queue%20Status%20Update%20-%202023-10-23.pdf"),
    (DECK, "https://www.ercot.com/files/docs/2023/12/08/LLI%20Queue%20Status%20Update%20-%202023-12-11.pdf"),
    (DECK, "https://www.ercot.com/files/docs/2024/05/05/LLI%20Queue%20Status%20Update%20-%202024_5_2.pdf"),
    (DECK, "https://www.ercot.com/files/docs/2024/09/05/LLI%20Queue%20Status%20Update%20-%202024-9-6.pdf"),
]
FIELDS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "market", "node", "source", "source_url",
          "retrieved_at", "vintage", "x_month_as_written", "x_document"]


SHORT = {k: i for i, k in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def day_of(first):
    """The connector's report_date, and when it finds none, the same day written with a short month ("Sep 6, 2024", the
    first page of the deck of 6 September 2024): this script's own reading, said so in the row's x_document."""
    d = m.report_date(first)
    if d is not None:
        return d, False
    hit = re.search(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)\.?\s+(\d{1,2}),\s*(\d{4})", first)
    if not hit:
        return None, False
    return dt.date(int(hit.group(3)), SHORT[hit.group(1)[:3]], int(hit.group(2))), True


def held_keys():
    lines = open(HELD, encoding="utf-8").read().splitlines()
    body = [ln for ln in lines if not ln.startswith("#")]  # header lines dropped by their first character only
    return {(r["variable"], r["ts_utc"]) for r in csv.DictReader(body)}


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)
    retrieved = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    docs, manifest, notes = [], [], []
    saved = {}
    if "--from-raw" in sys.argv:  # no request: the bytes saved by the earlier run, by the manifest
        for row in csv.reader(open(os.path.join(RAW, "manifest.csv"), encoding="utf-8")):
            saved[row[1]] = (row[0], row[2])
    for n, (source, url) in enumerate(URLS):
        if url in saved:
            retrieved = saved[url][0]
            content = open(os.path.join(RAW, saved[url][1] + ".pdf"), "rb").read()
            name = url.rsplit("/", 1)[-1].replace("%20", " ")
            docs.append((source, url, name, m.pages_of(name, content)))
            continue
        if saved:
            notes.append(f"{url}: not in the saved run; not read")
            continue
        if n:
            time.sleep(5)
        r = requests.get(url, headers=m.UA, timeout=180, allow_redirects=False)
        print(f"{url}: HTTP {r.status_code}, {len(r.content)} bytes, {r.headers.get('content-type', '')}")
        if r.status_code != 200 or not r.content.startswith(b"%PDF"):
            notes.append(f"{url}: HTTP {r.status_code}, not a PDF; not read")
            continue
        sha = hashlib.sha256(r.content).hexdigest()
        open(os.path.join(RAW, sha + ".pdf"), "wb").write(r.content)
        manifest.append((retrieved, url, sha, len(r.content)))
        name = url.rsplit("/", 1)[-1].replace("%20", " ")
        pages = m.pages_of(name, r.content)
        print(f"  {len(pages)} pages; first page: {(pages[0] if pages else '')[:140]!r}")
        docs.append((source, url, name, pages))
    if manifest:
        with open(os.path.join(RAW, "manifest.csv"), "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(manifest)

    held = held_keys()
    rows = []
    for source, url, name, pages in docs:
        got, why = [], ""
        day, short = day_of(pages[0]) if pages else (None, False)
        try:
            got = m.figures(pages)
        except ValueError as e:
            why = f"a figure stated twice with two values ({e})"
        if day is None:
            notes.append(f"{name}: no day on its first page; not written ({url})")
            continue
        if not got:
            notes.append(f"{name} ({day}): states none of the figures in words{'; ' + why if why else ''}; not written ({url})")
            continue
        for variable, unit, value, month in got:
            ts = f"{day}T00:00:00Z"
            if (variable, ts) in held:
                notes.append(f"{name} ({day}): {variable} is already in ercot_large_load_status; not repeated")
                continue
            rows.append(dict(entity=m.ENTITY, variable=variable, ts_utc=ts, value=f"{value:g}", unit=unit, freq="P1M", geo="US-TX",
                             market="", node="", source=source, source_url=url, retrieved_at=retrieved, vintage=ts,
                             x_month_as_written=month, x_document=name + (" (dated by its first page's short month, this script's reading)" if short else "")))
    rows.sort(key=lambda x: (x["variable"], x["ts_utc"]))
    for note in notes:
        print("  note:", note)
    for x in rows:
        print(f"  {x['ts_utc'][:10]} {x['variable']} {x['value']} (month as written: {x['x_month_as_written'] or '-'}) {x['x_document']}")
    header = [
        "# Energy Research Warehouse (ERW): ERCOT's large-load figures from dated documents beside ercot_large_load_status (INTERNAL: outside coverage, the live set and every release; read by no page)",
        "# Shape: series (docs/datastandard.md v0), as ercot_large_load_status: one row a figure and document, dated the day on the document's first page; the figures and their sentences are that table's (docs/methods/ercot_large_load_status.md).",
        f"# Retrieved: {retrieved} (UTC) by runs/c900/ercot_overviews.py (chain 900, session 21014), with the connector's own functions; raw bytes runs/c900/raw_ercot/ (sha256 named, manifest.csv)",
        f"# Source: {OVERVIEW} ERCOT Monthly Operational Overview, https://www.ercot.com/committees/board; {DECK} ERCOT LLI Queue Status Update decks of 2022 to 2024, https://www.ercot.com/files/docs/",
        "# License: public. ERCOT's terms (https://www.ercot.com/help/terms): raw data \"may be used, reproduced, and redistributed in compilations, charts, and analyses\". Held internal by chain 900's line: Texas's large-load figures stay in the warehouse and the internal view.",
        f"# Documents read: {len(docs)} of {len(URLS)}; rows {len(rows)}; not written: {len(notes)} (see the run's output, runs/c900/ercot_overviews.out).",
    ]
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        f.write("\n".join(header) + "\n")
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{OUT}: {len(rows)} rows from {len(docs)} documents")
    return 0 if docs else 1


if __name__ == "__main__":
    sys.exit(main())
