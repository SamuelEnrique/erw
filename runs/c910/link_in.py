"""Chain 910, part C: one folder of tables for the Research engine's --in-dir, made of hard links (no copy, no disk).

    .venv\\Scripts\\python.exe runs\\c910\\link_in.py

runs/c910/in/<table>.csv is a hard link to warehouse/output/<table>.csv, or, for a table this machine does not hold
there, to runs/archive_restore/<table>.csv (warehouse/archive/restore.py's own output folder). Nothing is written
under warehouse/. A link is made again when its source file is newer or was replaced. Prints what each table links to.
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "warehouse", "output")
ARC = os.path.join(ROOT, "runs", "archive_restore")
IN = os.path.join(ROOT, "runs", "c910", "in")
os.makedirs(IN, exist_ok=True)
# tables whose archive rebuild is to be preferred over the copy in warehouse/output (named on the command line)
prefer = set(sys.argv[1:])
made = {"output": 0, "archive": 0, "kept": 0}
names = {f for f in os.listdir(OUT) if f.endswith(".csv")}
if os.path.isdir(ARC):
    names |= {f for f in os.listdir(ARC) if f.endswith(".csv")}
for f in sorted(names):
    t = f[:-4]
    a, b = os.path.join(OUT, f), os.path.join(ARC, f)
    src, kind = (a, "output") if os.path.exists(a) and not (t in prefer and os.path.exists(b)) else (b, "archive")
    dst = os.path.join(IN, f)
    if os.path.exists(dst):
        try:
            if os.path.samefile(src, dst):
                made["kept"] += 1
                continue
        except OSError:
            pass
        os.remove(dst)      # a link of this script's own making, in runs/c910/in only
    os.link(src, dst)
    made[kind] += 1
    if kind == "archive":
        print("from the archive rebuild:", t)
print(made, "| folder:", IN)
