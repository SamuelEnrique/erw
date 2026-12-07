"""Part D, fourth run (chain 805): the extracts of the two tables over 100 MB that the two ba-co2-intensity scripts read.

Reads each table of C:/Users/Shared/Documents/erw/warehouse/output (read only) once, in chunks of text, and copies
the rows d16_spec.EXTRACT names, with every column, to runs/c805/partd/d16_work/_extracts/<table>__<label>.csv.
Beside the copy, the same pass counts the rows that pass each script's own first filter by a second expression
(entity and variable compared one by one), as a check of the mask. Nothing else is written. No request, no lock.
The extracts are rows of EIA's tables, removed by d16_cleanup.py; no figure of a draft is printed here.

Run: python d16_extract.py > d16_extract.out 2>&1
"""
import csv
import datetime
import os
import sys
import time

import pandas as pd

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d16_spec as S  # noqa: E402

CHUNK = 300_000
VARIABLE = {"eia930_all_emissions": "co2_emissions_generated", "eia930_ba_supply_hourly": "net_generation_mw"}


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
    print(f"# d16_extract.py, started {now()}; tables to read: {len(S.EXTRACT)}")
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
        total, count, second = 0, 0, {a: 0 for a in S.AUTHORITIES}
        for ch in pd.read_csv(src, skiprows=skip, dtype=str, keep_default_na=False, chunksize=CHUNK):
            total += len(ch)
            m = mask(ch)
            k = int(m.sum())
            if k:
                ch.loc[m, allcols].to_csv(p, mode="a", header=False, index=False, lineterminator="\n", encoding="utf-8")
                count += k
            for a in S.AUTHORITIES:
                second[a] += int(((ch["entity"] == a) & (ch["variable"] == VARIABLE[table])).sum())
        mt = datetime.datetime.fromtimestamp(os.path.getmtime(src), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with open(p + ".done", "w", encoding="utf-8") as f:
            f.write(f"{table} {label} rows={count} of {total}; source file date {mt}; made {now()}\n")
        print(f"{now()} {table} [{label}] rows passing ({words}); columns all {len(allcols)}: {count} rows of {total}; {os.path.getsize(p):,} bytes "
              f"(source {os.path.getsize(src):,} bytes, {skip} '#' lines, file date {mt}); {time.time() - t0:.0f} s")
        print(f"    counted a second way, by authority: {second}; their sum equals the extract's rows: {sum(second.values()) == count}")
        sys.stdout.flush()
    size = sum(os.path.getsize(S.extract_path(t)) for t in S.EXTRACT if os.path.exists(S.extract_path(t)))
    print(f"# extracts on disk now: {size:,} bytes in all (limit 500,000,000)")
    print(f"# finished {now()}")


if __name__ == "__main__":
    main()
