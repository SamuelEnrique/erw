"""Chain 910: the tables each Research answer module reads, and whether this machine holds each one and how old its copy is.

    .venv\\Scripts\\python.exe runs\\c910\\module_tables.py [extra_table ...]

Prints one line a table: the modules that read it, whether warehouse/output holds the file, the file's Retrieved day,
its size, and the register's last_run and rows. Extra table names given on the command line are listed too.
Standard library only; no request.
"""
import csv
import importlib
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
R = os.path.join(ROOT, "warehouse", "analysis", "research")
sys.path.insert(0, R)
os.environ["RESEARCH_GENERAL"] = "off"
import engine  # noqa: E402

cov = {}
with open(os.path.join(ROOT, "warehouse", "metadata", "coverage.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        cov[r["table"]] = r

use = {}
for name in engine.MODULES:
    m = importlib.import_module(name)
    for t in m.TABLES:
        use.setdefault(t, []).append(m.NAME)
for t in sys.argv[1:]:
    use.setdefault(t, []).append("(asked)")


def retrieved(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.startswith("#"):
                break
            m = re.search(r"Retrieved:\s*(\d{4})-?(\d{2})-?(\d{2})", line)
            if m:
                return "-".join(m.groups())
    return "?"


missing = []
for t in sorted(use):
    names = [t]
    if "<year>" in t:
        names = sorted(k for k in cov if re.fullmatch(t.replace("<year>", r"\d{4}"), k))
    for n in names:
        p = os.path.join(ROOT, "warehouse", "output", n + ".csv")
        c = cov.get(n, {})
        if os.path.exists(p):
            print(f"here    {n:48s} file read {retrieved(p)} {os.path.getsize(p) / 1e6:8.1f} MB | register last_run {c.get('last_run', '?')[:10]} rows {c.get('n_rows', '?')} "
                  f"{c.get('license', '?')} | {', '.join(use[t])}")
        else:
            missing.append(n)
            print(f"MISSING {n:48s} | register last_run {c.get('last_run', '?')[:10]} rows {c.get('n_rows', '?')} {c.get('license', '?')} | {', '.join(use[t])}")
print()
print("tables read by the modules:", sum(1 for _ in use), "| missing on this machine:", len(missing))
print("missing:", "|".join(missing))
