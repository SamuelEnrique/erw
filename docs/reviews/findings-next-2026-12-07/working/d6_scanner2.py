"""D6 scanner, second read: is the zero of d6_scanner.py real? The entity prefixes of the newest run's flags, the
series keys that name a held grid in any field, and what scan_summary.json says under 'paused' and 'not_scanned'.
Read only; names and counts, never a value."""
import collections
import json
import re

RUNS = "C:/Users/Shared/Documents/erw/runs/scanner"
DAY = "2026-12-06"
HELD = re.compile(r"(?<![a-z])(nyiso|isone|iso-ne|miso|spp|nyis|isne|swpp)(?![a-z])", re.I)

fl = json.load(open(f"{RUNS}/{DAY}/flags.json", encoding="utf-8"))
print("flags", len(fl), "| with a table key:", sum(1 for x in fl if x.get("table")), "| with series.entity:", sum(1 for x in fl if isinstance(x.get("series"), dict) and x["series"].get("entity")))
print("series keys of the first flag:", sorted(fl[0]["series"]) if isinstance(fl[0].get("series"), dict) else type(fl[0].get("series")).__name__)
pre = collections.Counter(str((x.get("series") or {}).get("entity", "")).split(":")[0].lower() for x in fl)
print("entity prefixes:", dict(pre.most_common(40)))
hit = collections.Counter()
for x in fl:
    for k in ("series_key", "label", "table"):
        v = str(x.get(k, ""))
        for w in {m.lower() for m in HELD.findall(v.replace("_", " ").replace("|", " ").replace(":", " ").replace("=", " "))}:
            hit[(k, w, x.get("table", ""))] += 1
print("flags whose series_key, label or table names a held grid or its EIA code (field, word, table):")
for (k, w, t), n in sorted(hit.items()):
    print(f"   {n:3d}  {k} names {w} | table {t}")

import os

SPLIT = re.compile(r"[_|:=]")
print("every run day from 2026-11-26: flags and drafts whose series_key or label names a held grid or its EIA code (this word list), by word")
for d in sorted(os.listdir(RUNS)):
    if not re.match(r"\d{4}-\d{2}-\d{2}$", d) or d < "2026-11-26":
        continue
    f2 = json.load(open(f"{RUNS}/{d}/flags.json", encoding="utf-8"))
    c = collections.Counter()
    for x in f2:
        ws = {m.lower() for m in HELD.findall(SPLIT.sub(" ", str(x.get("series_key", "")) + " " + str(x.get("label", ""))))}
        for w in ws:
            c[w] += 1
    dp = f"{RUNS}/{d}/drafts.json"
    dr = json.load(open(dp, encoding="utf-8")) if os.path.exists(dp) else []
    dc = collections.Counter()
    for x in dr:
        ws = {m.lower() for m in HELD.findall(SPLIT.sub(" ", str(x.get("series_key", "")) + " " + str(x.get("table_name", ""))))}
        for w in ws:
            dc[w] += 1
    print(f"   {d}: flags {len(f2)}, naming {dict(sorted(c.items()))}; drafts {len(dr)}, naming {dict(sorted(dc.items()))}")

ss = json.load(open(f"{RUNS}/{DAY}/scan_summary.json", encoding="utf-8"))
print("scan_summary keys:", sorted(ss))
p = ss.get("paused")
print("paused:", (json.dumps(p, ensure_ascii=False)[:600] if p is not None else None))
ns = ss.get("not_scanned")
if isinstance(ns, list):
    why = collections.Counter()
    for x in ns:
        r = x.get("reason") if isinstance(x, dict) else (x[1] if isinstance(x, (list, tuple)) and len(x) > 1 else str(x))
        why[re.sub(r"\d+", "N", str(r))[:90]] += 1
    print("not_scanned:", len(ns), "| reasons:")
    for r, n in why.most_common(12):
        print(f"   {n:3d}  {r}")
    print("   reasons that name a license or a hold:", sum(n for r, n in why.items() if re.search(r"licen|held|hold", r, re.I)))
