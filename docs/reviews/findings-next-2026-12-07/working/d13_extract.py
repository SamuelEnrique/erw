"""Part D, third run (chain 805): the extracts of the tables over 100 MB that the 27 new scripts read.

Reads each such table of C:/Users/Shared/Documents/erw/warehouse/output (read only) once, in chunks of text, and
copies the rows d13_spec.EXTRACT names, with every column, to
runs/c805/partd/d13_work/_extracts/<table>__<label>.csv. Nothing else is written. No request, no lock, no import
of the warehouse's code. The leading '#' lines are counted and skipped by count. An extract with a '.done' file
beside it is left alone. The total size is printed (to stay under 500 MB).

Run: python d13_extract.py > d13_extract.out 2>&1
"""
import csv
import datetime
import os
import sys
import time

import pandas as pd

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d13_spec as S  # noqa: E402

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


def main():
    os.makedirs(S.EXTRACTS, exist_ok=True)
    print(f"# d13_extract.py, started {now()}; tables to read: {len(S.EXTRACT)}")
    for table, (label, mask, words) in S.EXTRACT.items():
        src, p = S.table_path(table), S.extract_path(table)
        if os.path.exists(p + ".done"):
            print(f"{now()} {table}: extract already made, left alone")
            continue
        t0 = time.time()
        skip = header_skip(src)
        allcols = list(pd.read_csv(src, skiprows=skip, nrows=0, dtype=str).columns)
        for q in (p, p + ".done"):
            if os.path.exists(q):
                os.remove(q)
        with open(p, "w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerow(allcols)
        total, count = 0, 0
        for ch in pd.read_csv(src, skiprows=skip, dtype=str, keep_default_na=False, chunksize=CHUNK):
            total += len(ch)
            m = mask(ch)
            k = int(m.sum())
            if k:
                ch.loc[m, allcols].to_csv(p, mode="a", header=False, index=False, lineterminator="\n", encoding="utf-8")
                count += k
        mt = datetime.datetime.fromtimestamp(os.path.getmtime(src), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with open(p + ".done", "w", encoding="utf-8") as f:
            f.write(f"{table} {label} rows={count} of {total}; source file date {mt}; made {now()}\n")
        print(f"{now()} {table} [{label}] rows passing ({words}); columns all {len(allcols)}: {count} rows of {total}; {os.path.getsize(p):,} bytes "
              f"(source {os.path.getsize(src):,} bytes, {skip} '#' lines, file date {mt}); {time.time() - t0:.0f} s")
        sys.stdout.flush()
    size = sum(os.path.getsize(S.extract_path(t)) for t in S.EXTRACT if os.path.exists(S.extract_path(t)))
    print(f"# extracts on disk now: {size:,} bytes in all (limit 500,000,000)")
    print(f"# finished {now()}")


if __name__ == "__main__":
    main()
