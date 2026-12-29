#!/usr/bin/env python3
"""The requests of Berkeley Lab's queue file with an operation date in its last year, by status (chain 1010, SIT-08).

Energy Research Warehouse (ERW). /queues draws the median years from request to operation of the requests that began
operating in the file's last year, counting the requests the file marks operational. Berkeley Lab's own median for the
same year (its sheet "37. IR to COD - all") is lower: it counts every request that carries an operation date, and some
of those the file marks withdrawn, active or suspended. This script counts them, so that the page can say how many,
and works out both medians from the same rows.

Reads lbnl_interconnection_queue (warehouse/output, or the folder given) and writes site/data/queues_wait.json: counts
and medians only, no request's row. A site file, not a warehouse table: no data lock, no request. Months are days over
30.4375, as interconnection_durations counts them; a request whose operation date is before its request date, or that
has no request date, enters the counts by status and no median.

    python warehouse/derived/queue_wait_statuses.py [--tables <folder>] [--check]

Exit 0 written (or, with --check, the file on disk is the same), 1 differs, 2 bad input.
"""
import collections
import csv
import datetime as dt
import json
import os
import statistics
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = os.path.join(ROOT, "site", "data", "queues_wait.json")
NAME = "lbnl_interconnection_queue"


def day(s):
    try:
        return dt.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None


def build(tables):
    path = os.path.join(tables, NAME + ".csv")
    vintage = retrieved = ""
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(x for x in f if not x.startswith("#")))
    years = [r["on_date"][:4] for r in rows if day(r["on_date"])]
    year = max(years)
    on = [r for r in rows if r["on_date"][:4] == year]
    vintage, retrieved = on[0]["vintage"], max(r["retrieved_at"] for r in on)

    def months(sel):
        ms = [(day(r["on_date"]) - day(r["q_date"])).days / 30.4375 for r in sel if day(r["q_date"]) and day(r["on_date"]) >= day(r["q_date"])]
        return {"dated_in_order": len(ms), "median_months": round(statistics.median(ms), 2) if ms else None}

    by = collections.Counter(r["status"] or "unknown" for r in on)
    return {
        "about": "The requests of Berkeley Lab's Queued Up data file that carry an operation date in the file's last year, by the status the file gives them, and the median months from request to operation over the operational ones (what /queues draws) and over every one (how Berkeley Lab's own sheet counts). Counts and medians only.",
        "table": NAME, "vintage": vintage, "input_retrieved": retrieved, "built_by": "warehouse/derived/queue_wait_statuses.py",
        "year": int(year), "with_operation_date": len(on),
        "by_status": {k: by[k] for k in sorted(by)},
        "not_operational": len(on) - by["operating"],
        "operational": months([r for r in on if r["status"] == "operating"]),
        "every_status": months(on),
    }


def text(d):
    return json.dumps(d, indent=1, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    a = sys.argv[1:]
    tables = a[a.index("--tables") + 1] if "--tables" in a[:-1] else os.path.join(ROOT, "warehouse", "output")
    if not os.path.exists(os.path.join(tables, NAME + ".csv")):
        print("no", NAME, "in", tables)
        sys.exit(2)
    d = build(tables)
    print(d["year"], "with an operation date:", d["with_operation_date"], d["by_status"], "| operational", d["operational"], "| every status", d["every_status"])
    if "--check" in a:
        same = os.path.exists(OUT) and open(OUT, encoding="utf-8").read() == text(d)
        print("same" if same else "differs")
        sys.exit(0 if same else 1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text(d))
    print("wrote", OUT)
