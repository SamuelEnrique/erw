"""D6 scanner (chain 805, part D): do the daily scanner's own runs hold flags and drafts on a held grid's rows?

Reads C:/Users/Shared/Documents/erw/runs/scanner/<day>/{flags,drafts,scan_summary}.json (read only) and
warehouse/metadata/license_status.csv of this worktree. Prints counts, table names and entity prefixes: never a value.
"""
import collections
import csv
import datetime as dt
import json
import os
import re

W2 = "C:/Users/Shared/Documents/erw-w2"
RUNS = "C:/Users/Shared/Documents/erw/runs/scanner"
TODAY = dt.datetime.now(dt.timezone.utc).date().isoformat()
HELD = {"nyiso", "isone", "miso", "spp"}

with open(W2 + "/warehouse/metadata/license_status.csv", encoding="utf-8", newline="") as f:
    needed = {r["table"] for r in csv.DictReader(f) if r["status"] == "license needed" and TODAY >= r["from"]}


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def items(o):
    if isinstance(o, list):
        return o
    if isinstance(o, dict):
        for k in ("flags", "drafts", "items", "rows"):
            if isinstance(o.get(k), list):
                return o[k]
    return []


def grid_of_entity(e):
    return str(e).split(":")[0].lower()


days = sorted(d for d in os.listdir(RUNS) if re.match(r"\d{4}-\d{2}-\d{2}$", d))
print("d6_scanner.py, run", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "| run days on disk:", len(days), days[0], "to", days[-1])
last = days[-1]
for name in ("flags.json", "drafts.json", "scan_summary.json"):
    o = load(f"{RUNS}/{last}/{name}")
    it = items(o)
    print(f"shape of {last}/{name}: {type(o).__name__}; top keys {sorted(o)[:14] if isinstance(o, dict) else '-'}; items {len(it)}; "
          f"first item's keys {sorted(it[0])[:16] if it and isinstance(it[0], dict) else '-'}")

print("\nper run day from 2026-11-26: flags, and those on a license-needed table or a held grid's entity (entity prefix nyiso, isone, miso, spp)")
tot = collections.Counter()
tables_hit = collections.Counter()
prefix_hit = collections.Counter()
for d in days:
    if d < "2026-11-26":
        continue
    fp = f"{RUNS}/{d}/flags.json"
    if not os.path.exists(fp):
        print(d, "no flags.json")
        continue
    fl = items(load(fp))
    n_t = n_e = n_both = 0
    for x in fl:
        t = x.get("table", "")
        ent = (x.get("series") or {}).get("entity", "") if isinstance(x.get("series"), dict) else ""
        xt = (x.get("compared") or {}).get("x_table", "") if isinstance(x.get("compared"), dict) else ""
        on_t = t in needed or (xt in needed)
        on_e = grid_of_entity(ent) in HELD
        n_t += on_t
        n_e += on_e
        n_both += on_t and on_e
        if on_t:
            tables_hit[t if t in needed else xt] += 1
        if on_e:
            prefix_hit[(t, grid_of_entity(ent))] += 1
    dr = items(load(f"{RUNS}/{d}/drafts.json")) if os.path.exists(f"{RUNS}/{d}/drafts.json") else []
    dtxt = [json.dumps(x, ensure_ascii=False) for x in dr]
    d_e = sum(1 for s in dtxt if re.search(r'"entity": "(nyiso|isone|miso|spp):', s))
    d_t = sum(1 for x in dr if isinstance(x, dict) and (x.get("table") in needed or any(t in needed for t in (x.get("tables") or []))))
    print(f"{d}: flags {len(fl)}; on a license-needed table {n_t}; on a held grid's entity {n_e}; both {n_both} | drafts {len(dr)}; drafts on a held grid's entity {d_e}; drafts naming a license-needed table {d_t}")
    tot["flags"] += len(fl)
    tot["on_table"] += n_t
    tot["on_entity"] += n_e
    tot["drafts"] += len(dr)
    tot["drafts_entity"] += d_e
    tot["drafts_table"] += d_t
print("totals over those days:", dict(tot))
print("flags on a license-needed table, by table:", dict(tables_hit.most_common(20)))
print("flags on a held grid's entity, by (table, grid):", {f"{t}|{g}": n for (t, g), n in prefix_hit.most_common(30)})

ss = load(f"{RUNS}/{last}/scan_summary.json")
scanned = None
for k in ("scanned", "tables", "scan", "tables_scanned"):
    v = ss.get(k) if isinstance(ss, dict) else None
    if isinstance(v, list):
        scanned = [x.get("table") if isinstance(x, dict) else (x[0] if isinstance(x, (list, tuple)) else x) for x in v]
        print(f"\n{last}/scan_summary.json: key {k!r}, {len(scanned)} entries")
        break
if scanned is None:
    print(f"\n{last}/scan_summary.json: no list of scanned tables found under the keys tried; top keys {sorted(ss)[:20] if isinstance(ss, dict) else '-'}")
else:
    hit = sorted(t for t in scanned if t in needed)
    print("   scanned tables that are license needed today:", len(hit), hit)
    print("   scanned tables named for one held grid:", sorted(t for t in scanned if isinstance(t, str) and re.match(r"(nyiso|isone|miso|spp)_", t)))
