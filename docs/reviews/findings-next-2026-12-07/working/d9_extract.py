"""Part D, second run (chain 805): the extracts of the tables over 100 MB that the reading list's scripts read.

Reads each such table of C:/Users/Shared/Documents/erw/warehouse/output (read only) once, in chunks of text, and
copies the rows d9_spec.EXTRACT names to runs/c805/partd/d9_work/_extracts/<table>__<label>.csv. Nothing else is
written. No request, no lock, no import of the warehouse's code. The leading '#' lines are counted and skipped by
count. An extract with a '.done' file beside it is left alone. The total size is printed (to stay under 500 MB).

Run: python d9_extract.py > d9_extract.out 2>&1
"""
import csv
import datetime
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d9_spec as S  # noqa: E402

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
    by_table = {}
    for name, (table, label, flt, cols) in S.EXTRACT.items():
        by_table.setdefault(table, []).append(name)
    print(f"# d9_extract.py, started {now()}; tables to read: {len(by_table)}; extracts: {len(S.EXTRACT)}")
    for table, names in by_table.items():
        src = S.table_path(table)
        if all(os.path.exists(S.extract_path(n) + ".done") for n in names):
            print(f"{now()} {table}: extracts already made, left alone")
            continue
        t0 = time.time()
        skip = header_skip(src)
        allcols = list(pd.read_csv(src, skiprows=skip, nrows=0, dtype=str).columns)
        keep = {n: (S.EXTRACT[n][3] or allcols) for n in names}
        counts = {n: 0 for n in names}
        for n in names:
            p = S.extract_path(n)
            for q in (p, p + ".done"):
                if os.path.exists(q):
                    os.remove(q)
            with open(p, "w", encoding="utf-8", newline="") as f:
                csv.writer(f, lineterminator="\n").writerow(keep[n])
        total = 0
        for ch in pd.read_csv(src, skiprows=skip, dtype=str, keep_default_na=False, chunksize=CHUNK):
            total += len(ch)
            for n in names:
                m = mask(ch, S.EXTRACT[n][2])
                k = int(m.sum())
                if k:
                    ch.loc[m, keep[n]].to_csv(S.extract_path(n), mode="a", header=False, index=False, lineterminator="\n", encoding="utf-8")
                    counts[n] += k
        mt = datetime.datetime.fromtimestamp(os.path.getmtime(src), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        for n in names:
            p = S.extract_path(n)
            with open(p + ".done", "w", encoding="utf-8") as f:
                f.write(f"{table} {S.EXTRACT[n][1]} rows={counts[n]} of {total}; source file date {mt}; made {now()}\n")
            print(f"{now()} {table} [{S.EXTRACT[n][1]}] filter {S.EXTRACT[n][2]}; columns {'all ' + str(len(allcols)) if S.EXTRACT[n][3] is None else keep[n]}: "
                  f"{counts[n]} rows of {total}; {os.path.getsize(p):,} bytes (source {os.path.getsize(src):,} bytes, {skip} '#' lines, file date {mt}); {time.time() - t0:.0f} s")
        sys.stdout.flush()
    size = sum(os.path.getsize(S.extract_path(n)) for n in S.EXTRACT if os.path.exists(S.extract_path(n)))
    print(f"# extracts on disk now: {size:,} bytes in all (limit 500,000,000)")
    print(f"# finished {now()}")


if __name__ == "__main__":
    main()
