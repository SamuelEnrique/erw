"""Part D, item D4 (chain 805): the extracts of the large tables.

Reads each large table of C:/Users/Shared/Documents/erw/warehouse/output (read only) once, in chunks of text, and
copies the rows that pass a reproduce.py's own first row filter, with every column, to
runs/c805/partd/d4_work/_extracts/<table>__<label>.csv. Nothing else is written. No request, no lock, no import of
the warehouse's code.

The leading '#' lines are counted and skipped by count (never comment='#').
A table whose extracts all have a '.done' file beside them is left alone, so the script can be run again after a
stop.

Run: python d4_extract.py > d4_extract.out 2>&1
"""
import csv
import datetime
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d4_spec as S  # noqa: E402

CHUNK = 300_000


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def header_skip(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return n


def mask(ch, flt):
    m = np.ones(len(ch), dtype=bool)
    for col, vals in flt.items():
        if col.endswith("#part2"):
            c = col.split("#")[0]
            m &= ch[c].str.split(":").str[2].isin(vals).values
        else:
            m &= ch[col].isin(vals).values
    return m


def main():
    os.makedirs(S.EXTRACTS, exist_ok=True)
    jobs = {}
    for n, entries in S.SPEC.items():
        for table, label, flt in entries:
            if label is not None:
                jobs.setdefault(table, {})[label] = flt
    print(f"# d4_extract.py, started {now()}; tables to read: {len(jobs)}; extracts: {sum(len(v) for v in jobs.values())}")
    for table, labels in jobs.items():
        src = S.table_path(table)
        outs = {lab: S.extract_path(table, lab) for lab in labels}
        if all(os.path.exists(p + ".done") for p in outs.values()):
            print(f"{now()} {table}: extracts already made, left alone")
            continue
        if not os.path.exists(src):
            print(f"{now()} {table}: NOT ON DISK ({src})")
            continue
        t0 = time.time()
        skip = header_skip(src)
        cols = list(pd.read_csv(src, skiprows=skip, nrows=0, dtype=str).columns)
        counts = {lab: 0 for lab in labels}
        for lab, p in outs.items():
            for q in (p, p + ".done"):
                if os.path.exists(q):
                    os.remove(q)
            with open(p, "w", encoding="utf-8", newline="") as f:
                csv.writer(f, lineterminator="\n").writerow(cols)
        total = 0
        for ch in pd.read_csv(src, skiprows=skip, dtype=str, keep_default_na=False, chunksize=CHUNK):
            total += len(ch)
            for lab, flt in labels.items():
                m = mask(ch, flt)
                k = int(m.sum())
                if k:
                    ch[m].to_csv(outs[lab], mode="a", header=False, index=False, lineterminator="\n", encoding="utf-8")
                    counts[lab] += k
        mt = datetime.datetime.fromtimestamp(os.path.getmtime(src), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        for lab, p in outs.items():
            with open(p + ".done", "w", encoding="utf-8") as f:
                f.write(f"{table} {lab} rows={counts[lab]} of {total}; source file date {mt}; made {now()}\n")
            print(f"{now()} {table} [{lab}] filter {labels[lab]}: {counts[lab]} rows of {total} "
                  f"(source {os.path.getsize(src)} bytes, {skip} '#' lines, file date {mt}); {time.time() - t0:.0f} s")
        sys.stdout.flush()
    print(f"# finished {now()}")


if __name__ == "__main__":
    main()
