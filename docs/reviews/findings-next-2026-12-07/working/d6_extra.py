"""D6 extra (chain 805, part D): three small reads beside d6_census.py. Read-only; names, counts and dates only.

1. Each week's results: the tables a result names that license_status.csv marks 'license needed' today, by template.
2. The gallery's files by ba= value (EIA-930's codes), which the iso= count does not see.
3. Commit dates of the changes named in the report (git log, read only).
"""
import collections
import csv
import datetime as dt
import json
import os
import re
import subprocess

ROOT = "C:/Users/Shared/Documents/erw-w2"
TODAY = dt.datetime.now(dt.timezone.utc).date().isoformat()
GRIDS = {"ISO-NE", "MISO", "NYISO", "PJM", "SPP", "CAISO", "ERCOT"}

with open(ROOT + "/warehouse/metadata/license_status.csv", encoding="utf-8", newline="") as f:
    ls = [r for r in csv.DictReader(f) if r["status"] == "license needed" and TODAY >= r["from"]]
needed = {r["table"]: sorted(set(r["publishers"].split("; ")) & GRIDS) for r in ls}
whole = {r["table"] for r in ls if not set(p for p in r["publishers"].split("; ") if p) <= GRIDS}   # a non-grid publisher decides too
print("d6_extra.py, run", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
print("license needed today:", len(needed), "tables; decided by grid operators alone:", len(needed) - len(whole), "; with another publisher:", len(whole))

print("\n== 1. each week's results: tables named by a result that are 'license needed' today")
for w in sorted(os.listdir(ROOT + "/docs/analysis")):
    p = f"{ROOT}/docs/analysis/{w}/results.json"
    if not re.match(r"\d{4}-W\d{2}$", w) or not os.path.exists(p):
        continue
    o = json.load(open(p, encoding="utf-8"))
    out = []
    for r in o["results"]:
        hit = [t for t in (r.get("tables") or []) if t in needed]
        if hit:
            par = r.get("params") or {}
            out.append(f"{r['template']} (iso={par.get('iso', '-')}, ba={par.get('ba', '-')}): " + ", ".join(f"{t} [{'+'.join(needed[t]) or 'no grid'}{'; held whole' if t in whole else '; held by grid'}]" for t in hit))
    print(f"{w}: results {len(o['results'])}; results naming a license-needed table: {len(out)}")
    for x in out:
        print("    ", x)
    isos = collections.Counter(str((r.get("params") or {}).get("iso", (r.get("params") or {}).get("ba", "-"))).lower() for r in o["results"])
    print("     params.iso or ba of the results:", dict(sorted(isos.items())))

print("\n== 2. the gallery's files by ba= value, docs/analysis/gallery")
ba = collections.Counter()
for d, _, fs in os.walk(ROOT + "/docs/analysis/gallery"):
    for f in fs:
        m = re.search(r"ba=([a-z0-9]+)", f)
        if m:
            ba[(os.path.basename(d), m.group(1))] += 1
print(dict(sorted(ba.items())))
tj = json.load(open(ROOT + "/docs/analysis/templates.json", encoding="utf-8"))["templates"]
fe = next(t for t in tj if t["template"] == "forecast_error")
print("forecast_error in templates.json: tables", fe["tables"], "| public", fe["public"], "| a table of it license needed today:", [t for t in fe["tables"] if t in needed])

print("\n== 3. commits (git log, read only)")
for c in ("582fa1f74", "8fcf85de3", "66d07052c", "3fc0f4ff5", "6649885e1", "db21651f3", "c40c624de", "007c148d1", "4dd518b02"):
    r = subprocess.run(["git", "-C", ROOT, "show", "-s", "--format=%h | author %aI | commit %cI | %s", c], capture_output=True, text=True, encoding="utf-8")
    print("  ", r.stdout.strip()[:250] if r.returncode == 0 else f"{c}: {r.stderr.strip()[:120]}")
for c in ("8fcf85de3", "3fc0f4ff5", "db21651f3", "c40c624de", "4dd518b02"):
    r = subprocess.run(["git", "-C", ROOT, "merge-base", "--is-ancestor", c, "HEAD"], capture_output=True, text=True)
    print(f"   {c} is an ancestor of HEAD: {r.returncode == 0}")
r = subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%h | %cI | %s", "HEAD"], capture_output=True, text=True, encoding="utf-8")
print("   HEAD:", r.stdout.strip()[:200])
for path in ("docs/analysis/gallery/watch_nyiso_reg/.json", "docs/analysis/gallery/watch_spp_regup/.json", "site/public/findings/erw_2026_impact_event_control.csv"):
    r = subprocess.run(["git", "-C", ROOT, "log", "-2", "--format=%h %cI %s", "--", path], capture_output=True, text=True, encoding="utf-8")
    print(f"   last commits of {path}:")
    for x in r.stdout.strip().splitlines():
        print("      ", x[:200])
    t = subprocess.run(["git", "-C", ROOT, "ls-files", "--error-unmatch", path], capture_output=True, text=True)
    print("       tracked in git:", t.returncode == 0)
