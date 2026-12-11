"""Chain 875 (lab-desktop window 2, 11 December 2026): ERCOT's Large Load Interconnection Status Update was last given
to TAC on 19 June 2026 (the TAC and LLWG decks of July to November 2026, saved by the connector's run of 11 December
18:20 UTC, carry none of its figures: runs/c875/ercot_decks.out). Since July ERCOT states the same sentences ("Of the
9,456 MW that have received Approval to Energize, ERCOT has observed a non-simultaneous monthly peak consumption of
5,115 MW in October 2026") in its Monthly Operational Overview, posted under /files/docs/ (a path ercot.com's robots
file allows, read 11 December 2026) and listed on https://www.ercot.com/committees/board.

This script reads the overviews named below with the connector's own functions (pages_of, report_date, figures,
rows_of), keeps each response's bytes under runs/c875/raw_ercot/, and writes a copy of the warehouse's table with the
new rows to runs/c875/tables/ercot_large_load_status.csv, for Thesis Builder's runs only (THESIS_TABLE_OVER), as chain
825 did for its corrected tables. It writes nothing under warehouse/output. Five requests, five seconds apart.
"""
import csv
import datetime as dt
import hashlib
import importlib.util
import io
import os
import sys
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
spec = importlib.util.spec_from_file_location("lls", os.path.join(ROOT, "warehouse", "connectors", "ercot_large_load_status.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

MAIN = sys.argv[1]                       # the warehouse's table, read only
OUT = os.path.join(HERE, "tables", "ercot_large_load_status.csv")
RAW = os.path.join(HERE, "raw_ercot")
SOURCE = "ercot:monthly_operational_overview"
URLS = [
    "https://www.ercot.com/files/docs/2026/07/17/ERCOT-Monthly-Operational-Overview-June-2026.pdf",
    "https://www.ercot.com/files/docs/2026/08/17/ERCOT-Monthly-Operational-Overview-July-2026.pdf",
    "https://www.ercot.com/files/docs/2026/09/16/ERCOT-Monthly-Operational-Overview-August-2026.pdf",
    "https://www.ercot.com/files/docs/2026/10/16/ERCOT-Monthly-Operational-Overview-September.pdf",
    "https://www.ercot.com/files/docs/2026/11/17/ERCOT-Monthly-Operational-Overview-October-2026.pdf",
]

os.makedirs(RAW, exist_ok=True)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
retrieved = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
docs, manifest = [], []
for n, url in enumerate(URLS):
    if n:
        time.sleep(5)
    r = requests.get(url, headers=m.UA, timeout=180)
    print(f"{url}: HTTP {r.status_code}, {len(r.content)} bytes, {r.headers.get('content-type', '')}")
    if r.status_code != 200 or not r.content.startswith(b"%PDF"):
        print("  not a PDF; not read")
        continue
    sha = hashlib.sha256(r.content).hexdigest()
    open(os.path.join(RAW, sha + ".pdf"), "wb").write(r.content)
    manifest.append((retrieved, url, sha, len(r.content)))
    name = url.rsplit("/", 1)[-1]
    pages = m.pages_of(name, r.content)
    print(f"  {len(pages)} pages; first page: {(pages[0] if pages else '')[:120]!r}")
    docs.append((url, name, pages))

with open(os.path.join(RAW, "manifest.csv"), "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    for row in manifest:
        w.writerow(row)

rows, notes = m.rows_of(docs, retrieved)
for x in rows:
    x["source"] = SOURCE
for note in notes:
    print("  note:", note)
for x in rows:
    print(f"  {x['ts_utc'][:10]} {x['variable']} {x['value']:g} (month as written: {x['x_month_as_written'] or '-'}) {x['x_document']}")

# the warehouse's table: its header lines counted, never read with a comment character (a row may hold '#')
lines = open(MAIN, encoding="utf-8").read().splitlines()
head = [ln for ln in lines if ln.startswith("#")]
body = lines[len(head):]
old = list(csv.DictReader(io.StringIO("\n".join(body))))
fields = list(old[0].keys())
have = {(x["entity"], x["variable"], x["ts_utc"]) for x in old}
new = [x for x in rows if (x["entity"], x["variable"], x["ts_utc"]) not in have]
added = [{k: ("" if x.get(k) is None else (f"{x[k]:g}" if isinstance(x.get(k), float) else str(x[k]))) for k in fields} for x in new]
allrows = sorted(old + added, key=lambda x: (x["variable"], x["ts_utc"]))
note = [
    "# Chain 875 (lab-desktop window 2, 11 December 2026): a COPY for Thesis Builder's runs only (THESIS_TABLE_OVER), not the warehouse's table.",
    f"# Added: {len(added)} rows from ERCOT's Monthly Operational Overviews of June to October 2026 ({SOURCE}), retrieved {retrieved} by runs/c875/ercot_overviews.py with the connector's own functions;",
    "# the status update was last given to TAC on 19 June 2026, and the overviews state the same sentences since. Each added row's source_url is its overview.",
]
with open(OUT, "w", newline="", encoding="utf-8") as f:
    f.write("\n".join(head + note) + "\n")
    w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
    w.writeheader()
    w.writerows(allrows)
print(f"{OUT}: {len(old)} rows kept, {len(added)} added, {len(allrows)} in all")
