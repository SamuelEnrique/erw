"""Chain 910, session 23015: third file of the cold reader's checks: license_reads.csv by outcome class,
and the rows of the tables whose verdict is not public. Reads only.
Run: .venv\\Scripts\\python.exe runs\\c910\\cold_read_checks3.py
"""
import csv
import os
import re
from collections import Counter

csv.field_size_limit(10 ** 9)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def rd(path):
    with open(os.path.join(ROOT, path), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


lr = rd("warehouse/metadata/license_reads.csv")
exact = [r for r in lr if r["outcome"].strip() == "read"]
readq = [r for r in lr if r["outcome"].startswith("read:")]
notasked = [r for r in lr if r["outcome"].startswith("not asked")]
rest = [r for r in lr if r not in exact and r not in readq and r not in notasked]
print("rows", len(lr), "| outcome 'read'", len(exact), "| begins 'read:'", len(readq), "| 'not asked'", len(notasked), "| other", len(rest))
robots = [r for r in lr if "robots" in (r["url"] or "").lower()]
print("rows whose address holds 'robots':", len(robots), "| of them begin 'read:'", sum(1 for r in robots if r["outcome"].startswith("read:")),
      "| outcome 'read'", sum(1 for r in robots if r["outcome"].strip() == "read"))
base = Counter()
for r in lr:
    b = re.split(r",? (current terms|robots|\(session|session \d)", r["publisher"])[0].strip().rstrip(",")
    base[b] += 1
print("publisher labels", len({r["publisher"] for r in lr}), "| labels with the part after ', current terms', 'robots' or a session cut off:", len(base))
print("labels holding 'current terms':", sum(1 for r in lr if "current terms" in r["publisher"]),
      "| holding 'robots':", sum(1 for r in lr if "robots" in r["publisher"].lower()))
print("a few rows that begin 'read:':")
for r in readq[:8]:
    print("   ", r["publisher"][:60], "|", (r["url"] or "")[:60], "|", r["outcome"][:50])
print("a few 'other' outcomes:", Counter(r["outcome"][:40] for r in rest).most_common(6))

lv = rd("warehouse/metadata/license_verdicts.csv")
print("\nlicense_verdicts.csv rows", len(lv), "| columns", list(lv[0].keys())[:8])
src = rd("warehouse/metadata/sources.csv")
print("sources.csv distinct publishers", len({r["publisher"] for r in src}))
