"""Part D, fourth run (chain 805): remove, each by its own name, the two extracts d16_extract.py made and the byte
copies of the two held area drafts' scripts under d16_work.

Why the two copies go: a script's first line ("# Expected: ...") states the draft's two figures, and this chain's
files repeat no figure of a held area draft. Each copy is removed only after its sha256 is found equal to the
original's under docs/findings (which stays where it is, untouched); d16_run.py makes the copy again.
No wildcard; only files this run made.

Run: python d16_cleanup.py > d16_cleanup.out 2>&1
"""
import datetime
import hashlib
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d16_spec as S  # noqa: E402


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    print(f"# d16_cleanup.py, {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}")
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
    for r in S.the_three():
        if not S.held(r):
            continue
        copy = f"{S.WORK}/{r['order']}/{r['slug']}.reproduce.py"
        orig = f"{S.ROOT}/docs/findings/{r['family']}/{r['slug']}.reproduce.py"
        assert copy.startswith(S.WORK + "/"), copy
        if os.path.exists(copy):
            a, b = sha(copy), sha(orig)
            if a == b:
                os.remove(copy)
                print(f"removed the held area draft's script copy {copy}: sha256 {a}, equal to the original's ({orig}, left as it is)")
            else:
                print(f"NOT removed: {copy} differs from the original (sha256 {a} against {b})")
        else:
            print(f"already gone: {copy}")
        print(f"   left in {S.WORK}/{r['order']}: {sorted(os.listdir(f'{S.WORK}/{r['order']}'))}")


if __name__ == "__main__":
    main()
