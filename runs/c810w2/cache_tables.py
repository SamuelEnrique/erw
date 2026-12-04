"""Chain 810 on window 2 (session 12602), part D: the tables the next seven findings rest on, copied from the data
machine's warehouse (C:/Users/Shared/Documents/erw/warehouse/output, read only) into runs/c810w2/cache/ in the form the
queue's builder reads (<table>.next.csv without the provenance comment lines, and <table>.next.where.txt). The comment
lines are kept in the where file, so each table's source report and retrieval stay with it. Nothing is written in the
warehouse. Usage: python cache_tables.py <table> [<table> ...]"""
import datetime
import sys
from pathlib import Path

SRC = Path("C:/Users/Shared/Documents/erw/warehouse/output")
OUT = Path(__file__).resolve().parent / "cache"
OUT.mkdir(exist_ok=True)
now = datetime.datetime.now(datetime.timezone.utc)
for t in sys.argv[1:]:
    src = SRC / f"{t}.csv"
    head = []
    with open(src, encoding="utf-8", newline="") as f, open(OUT / f"{t}.next.csv", "w", encoding="utf-8", newline="") as g:
        for line in f:
            if line.startswith("#"):
                head.append(line.rstrip("\r\n"))
                continue
            g.write(line)
            break
        for block in iter(lambda: f.read(1 << 22), ""):
            g.write(block)
    mtime = datetime.datetime.fromtimestamp(src.stat().st_mtime, datetime.timezone.utc)
    (OUT / f"{t}.next.where.txt").write_text(
        f"Read {now:%Y-%m-%d} at {now:%H:%M} UTC from the data machine's warehouse table {src} (written {mtime:%Y-%m-%d %H:%M} UTC), "
        "the same table the warehouse publishes; its provenance lines:\n" + "\n".join(head) + "\n", encoding="utf-8")
    print(t, len(head), "comment lines", (OUT / f"{t}.next.csv").stat().st_size)
