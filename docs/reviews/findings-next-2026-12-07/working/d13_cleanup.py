"""Part D, third run (chain 805): remove the extracts d13_extract.py made, each by its own name.

Only the files d13_spec.EXTRACT names under runs/c805/partd/d13_work/_extracts/ are removed, one by one; no
wildcard. d13_extract.py makes them again in under a minute.

Run: python d13_cleanup.py > d13_cleanup.out 2>&1
"""
import datetime
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d13_spec as S  # noqa: E402


def main():
    print(f"# d13_cleanup.py, {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}")
    freed, n = 0, 0
    for table in S.EXTRACT:
        p = S.extract_path(table)
        assert p.startswith(S.EXTRACTS + "/"), p
        n += 1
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
    print(f"extracts removed: {n}; bytes freed: {freed:,}")


if __name__ == "__main__":
    main()
