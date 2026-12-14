"""Chain 910, session 23015: a cold reader's checks of docs/accelerator/evidence_2026-12-14.md.
Standard library only. Reads registers; writes nothing; no request, no model call.
Run: .venv\\Scripts\\python.exe runs\\c910\\cold_read_checks.py
"""
import csv
import os
import sys
from collections import Counter

csv.field_size_limit(10 ** 9)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def rd(path):
    with open(os.path.join(ROOT, path), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


cov = rd("warehouse/metadata/coverage.csv")
print("coverage columns:", list(cov[0].keys()))
by = {r["table"]: r for r in cov}


def show(t, cols=("license", "tier", "n_rows", "last_run", "ts_max", "interval", "iso", "validator_status")):
    r = by.get(t)
    if not r:
        print("  ", t, ": NOT IN coverage.csv")
        return
    print("  ", t, "|", " | ".join(c + "=" + str(r.get(c, "?"))[:70] for c in cols))


print("\n1. the tables the document names")
for t in ("energy_deals", "datacenter_projects", "policy_actions", "datacenter_facilities",
          "ercot_node_prices_hourly", "ercot_rtm_node_prices", "generation_outages_hourly",
          "census_county_population", "census_metro_population", "generator_pipeline_by_grid",
          "iso_queue_snapshot_summary", "deal_counterparties", "large_load_waits"):
    show(t)
print("   policy_actions source_report:", (by.get("policy_actions") or {}).get("source_report", "")[:600])
for k in ("sources", "source", "publisher", "publishers"):
    if k in by.get("policy_actions", {}):
        print("   policy_actions", k, ":", by["policy_actions"][k][:400])

print("\n2. model_extracted tables")
me = [r for r in cov if r["tier"] == "model_extracted"]
for r in sorted(me, key=lambda r: r["table"]):
    print("  ", r["table"], r["license"], r["n_rows"], (r["last_run"] or "")[:10])

print("\n3. tables whose name holds 'node' or 'nodal'")
for r in cov:
    if "node" in r["table"] or "nodal" in r["table"]:
        show(r["table"], ("license", "tier", "n_rows", "last_run", "ts_max"))

print("\n4. public tables by grid named in the iso column")
pub = [r for r in cov if r["license"] == "public"]
ls = rd("warehouse/metadata/license_status.csv")
held = {r["table"] for r in ls}
print("   license_status rows", len(ls), "| of them flagged public in coverage:", sum(1 for t in held if by.get(t, {}).get("license") == "public"),
      "| internal:", sum(1 for t in held if by.get(t, {}).get("license") == "internal"), "| not in coverage:", sum(1 for t in held if t not in by))
for g in ("PJM", "NYISO", "ISO-NE", "MISO", "ERCOT", "CAISO", "SPP"):
    named = [r for r in pub if g in [x.strip() for x in r["iso"].split(";")]]
    print("   public tables naming", g, ":", len(named), "| of them in license_status (held):", sum(1 for r in named if r["table"] in held),
          "| not held:", sum(1 for r in named if r["table"] not in held))
seven = [r for r in pub if r["iso"] == "CAISO;ERCOT;ISO-NE;MISO;NYISO;PJM;SPP"]
print("   public tables whose iso is all seven:", len(seven), "| held:", sum(1 for r in seven if r["table"] in held))
print("   by tier:", dict(Counter(r["tier"] for r in seven)))
for r in seven[:60]:
    print("      ", r["table"], "| held" if r["table"] in held else "| not held", "|", r["tier"], "|", (r.get("source_report") or "")[:80])
pjm_only = [r for r in cov if "PJM" in [x.strip() for x in r["iso"].split(";")]]
print("   all tables naming PJM:", len(pjm_only), dict(Counter(r["license"] for r in pjm_only)))
pjm_named = [r for r in cov if "pjm" in r["table"]]
print("   tables with pjm in the name:", len(pjm_named), dict(Counter(r["license"] for r in pjm_named)))
for r in pjm_named:
    if r["license"] == "public":
        print("      public:", r["table"], "| held" if r["table"] in held else "| not held")

print("\n5. C2 again: the tables ahead of the day counted to, and those within 2 days")
import datetime as dt
import re


def day(s):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", s or "")
    return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def fine(interval):
    first = (interval or "").split(";")[0].strip()
    return first.startswith("PT") or first == "P1D"


fp = [r for r in pub if fine(r["interval"])]
today = dt.date(2026, 12, 14)
ahead = [r for r in fp if day(r["ts_max"]) and (today - day(r["ts_max"])).days < 0]
print("   daily or finer public:", len(fp), "| ahead of 14 December:", len(ahead))
for r in ahead:
    print("      ", r["table"], r["ts_max"], "| held" if r["table"] in held else "")
w7 = [r for r in fp if day(r["ts_max"]) and (today - day(r["ts_max"])).days <= 7]
w2 = [r for r in fp if day(r["ts_max"]) and (today - day(r["ts_max"])).days <= 2]
print("   within 7 days:", len(w7), "| of them held (license needed):", sum(1 for r in w7 if r["table"] in held),
      "| by tier:", dict(Counter(r["tier"] for r in w7)))
print("   within 2 days:", len(w2), "| of them held:", sum(1 for r in w2 if r["table"] in held), "| ahead:", sum(1 for r in w2 if (today - day(r["ts_max"])).days < 0))
print("   daily or finer public tables in license_status (held):", sum(1 for r in fp if r["table"] in held))

print("\n6. license_reads.csv")
lr = rd("warehouse/metadata/license_reads.csv")
print("   columns:", list(lr[0].keys()))
for k in ("publisher", "publisher_key", "key"):
    if k in lr[0]:
        print("   rows", len(lr), "| distinct", k, ":", len({r[k] for r in lr}))
for k in ("outcome", "status"):
    if k in lr[0]:
        c = Counter((r[k] or "").split(":")[0] for r in lr)
        print("   by", k, ":", c.most_common(6))

print("\n7. sources.csv")
src = rd("warehouse/metadata/sources.csv")
print("   columns:", list(src[0].keys()))
for r in src:
    blob = " ".join(str(v) for v in r.values()).lower()
    if "policy_actions" in blob:
        print("   names policy_actions:", {k: (v or "")[:60] for k, v in list(r.items())[:6]})

print("\n8. public rows of tables in license_status, and of the 542")
hrows = sum(int(by[t]["n_rows"] or 0) for t in held if t in by)
print("   rows of the", len(held), "license-needed tables:", hrows)
prow = sum(int(r["n_rows"] or 0) for r in pub)
print("   public-flag rows:", prow, "| less the license-needed tables:", prow - hrows)
sys.exit(0)
