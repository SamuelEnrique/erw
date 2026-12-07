"""Part D, item D4 (chain 805): remove the extracts d4_extract.py made, each by its own name.

They are copies of rows of the warehouse's tables (two of them rows of held grids) and 443 MB on a drive that is
98 percent full. Only files this item created under runs/c805/partd/d4_work/_extracts/ are removed, one by one, by
the names d4_spec.py gives; no wildcard. d4_extract.py makes them again in about a minute.

Run: python d4_cleanup.py > d4_cleanup.out 2>&1
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d4_spec as S  # noqa: E402


def main():
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print(f"# d4_cleanup.py, {now}")
    seen, freed = set(), 0
    for n, entries in S.SPEC.items():
        for table, label, flt in entries:
            if label is None:
                continue
            p = S.extract_path(table, label)
            if p in seen:
                continue
            seen.add(p)
            assert p.startswith(S.EXTRACTS + "/"), p
            for q in (p, p + ".done"):
                if os.path.exists(q):
                    size = os.path.getsize(q)
                    note = open(q, encoding="utf-8").read().strip() if q.endswith(".done") else ""
                    os.remove(q)
                    freed += size
                    print(f"removed {q} ({size:,} bytes)" + (f": {note}" if note else ""))
    left = os.listdir(S.EXTRACTS) if os.path.isdir(S.EXTRACTS) else []
    if os.path.isdir(S.EXTRACTS) and not left:
        os.rmdir(S.EXTRACTS)
        print(f"removed the empty folder {S.EXTRACTS}")
    else:
        print(f"left in {S.EXTRACTS}: {left}")
    print(f"extracts removed: {len(seen)}; bytes freed: {freed:,}")


if __name__ == "__main__":
    main()
