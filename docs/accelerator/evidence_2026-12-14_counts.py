"""Chain 910, session 23000: the counts of docs/accelerator/evidence_2026-12-14.md that
docs/architecture/three_phases_count.py does not print. Standard library only. No request, no model call.

Run from the repository root:
    .venv\\Scripts\\python.exe docs\\accelerator\\evidence_2026-12-14_counts.py

Each printed line starts with a label (C1, L1, ...) that the document cites.

Rules, so that anyone can redo them:
- C (being current), the rule of docs/reviews/accelerator-2026-12-10/difference.md section 8: a table holds daily
  or finer data when the first interval the register gives for it is a day or shorter (PT... or P1D); its age is
  the whole days from its newest observation (ts_max) to the day counted to. Counted to 14 December 2026 (today)
  and to the day of the newest last_run the register holds, public tables only.
- L (licenses): warehouse/metadata/license_verdicts.csv, license_status.csv, license_reads.csv,
  license_confirmations.csv as committed, and the lines of docs/licenses.md "Read these first".
- R (the daily run): the commits on origin/main whose subject begins "Daily prices", by day.
- K (the package): package/pyproject.toml, package/src/erw, package/llms.txt, package/tests.
- V (the validator): the files under tests/ that name erw_validate.
"""
import csv
import datetime as dt
import glob
import json
import os
import re
import subprocess
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TODAY = dt.date(2026, 12, 14)
REGISTER_DAY = None  # set below from the register: the day of its newest last_run


def rd(path):
    with open(os.path.join(ROOT, path), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def git(*args):
    return subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stdout.strip()


def day(s):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", s or "")
    return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def fine(interval):
    first = (interval or "").split(";")[0].strip()
    return first.startswith("PT") or first == "P1D"


print("counted on", TODAY.isoformat(), "| HEAD", git("rev-parse", "--short", "HEAD"),
      "| origin/main", git("rev-parse", "--short", "origin/main"))
print("coverage.csv last commit:", git("log", "-1", "--format=%h %cI", "origin/main", "--",
                                         "warehouse/metadata/coverage.csv"))

cov = rd("warehouse/metadata/coverage.csv")
pub = [r for r in cov if r["license"] == "public"]

# ---- C: being current
print()
print("C0 tables", len(cov), "| public", len(pub), "| internal", len(cov) - len(pub))
fp = [r for r in pub if fine(r["interval"])]
print("C1 public tables of daily or finer data:", len(fp))
REGISTER_DAY = day(max((r["last_run"] or "") for r in cov))
for label, ref in (("C2 to 14 December 2026", TODAY), ("C3 to " + REGISTER_DAY.isoformat() + ", the day of the newest last_run in the register", REGISTER_DAY)):
    ages = []
    nodate = 0
    for r in fp:
        d = day(r["ts_max"])
        if d is None:
            nodate += 1
            continue
        ages.append((ref - d).days)
    w7 = sum(1 for a in ages if a <= 7)
    w2 = sum(1 for a in ages if a <= 2)
    ahead = sum(1 for a in ages if a < 0)
    mid = sum(1 for a in ages if 8 <= a <= 330)
    old = sum(1 for a in ages if a > 330)
    print(label + ": no older than 7 days", w7, "| no older than 2 days", w2,
          "| newest observation ahead of the day counted to", ahead,
          "| 8 to 330 days", mid, "| more than 330 days", old, "| no date", nodate)
ends = Counter(str(day(r["ts_max"])) for r in fp)
print("C4 the ten most common newest days among them:", ends.most_common(10))
oct_ = sum(1 for r in fp if day(r["ts_max"]) and dt.date(2026, 10, 21) <= day(r["ts_max"]) <= dt.date(2026, 10, 23))
print("C5 of them ending 21 to 23 October 2026:", oct_)
lr = Counter((r["last_run"] or "")[:10] for r in cov)
print("C6 tables by the day of their last run (the ten most common):", lr.most_common(10))
newest_run = max((r["last_run"] or "") for r in cov)
print("C7 newest last_run in the register:", newest_run)
print("C8 public tables last run on 2026-12-11:", sum(1 for r in pub if (r["last_run"] or "").startswith("2026-12-11")),
      "| on or after 2026-12-07:", sum(1 for r in pub if (r["last_run"] or "")[:10] >= "2026-12-07"))
tiers = Counter((r["license"], r["tier"]) for r in cov)
print("C9 by license and tier:", dict(tiers))
vs = Counter(r["validator_status"] for r in cov)
print("C10 validator_status:", dict(vs))
print("C11 tables with a warning:", [r["table"] for r in cov if "warn" in r["validator_status"]])
rows = sum(int(r["n_rows"] or 0) for r in cov)
prow = sum(int(r["n_rows"] or 0) for r in pub)
print("C12 rows", rows, "| public", prow, "| internal", rows - prow)
me = [r for r in cov if r["tier"] == "model_extracted"]
print("C13 model_extracted tables:", len(me), "| public", sum(1 for r in me if r["license"] == "public"),
      "| rows", sum(int(r["n_rows"] or 0) for r in me))
iso = Counter(r["iso"] for r in pub)
print("C14 public tables by the register's iso column (the twelve most common):", iso.most_common(12))

# ---- R: the daily run
print()
log = git("log", "origin/main", "--since=2026-11-27", "--format=%cI|%s")
days = {}
for line in log.splitlines():
    when, _, subj = line.partition("|")
    m = re.match(r"Daily prices (\d{4}-\d{2}-\d{2})", subj)
    if m and "2026-11-28" <= m.group(1) <= TODAY.isoformat():      # the span only (the cold read: the log also reaches the commit of 27 November)
        days.setdefault(m.group(1), []).append(when)
d = dt.date(2026, 11, 28)
missing = []
while d <= TODAY:
    if d.isoformat() not in days:
        missing.append(d.isoformat())
    d += dt.timedelta(days=1)
print("R1 days from 28 November to 14 December 2026 with a 'Daily prices' commit on origin/main:", len(days),
      "| newest:", max(days) if days else None)
print("R2 days in that span without one:", missing)
try:
    rs = rd("warehouse/metadata/run_status.csv")
    ids = sorted({r["run_id"] for r in rs})
    print("R3 run_status.csv rows", len(rs), "| distinct run ids", len(ids), "| newest run id", ids[-1])
    last = [r for r in rs if r["run_id"][:8] >= "20261211"]
    print("R4 rows of runs from 11 December 2026 on, by run id prefix day, runner and status:",
          dict(Counter((r["run_id"][:8], r["runner"], r["status"]) for r in last)))
except Exception as e:  # the register must not stop the other counts
    print("R3 run_status.csv could not be read:", repr(e))

# ---- L: licenses
print()
lv = rd("warehouse/metadata/license_verdicts.csv")
print("L1 license_verdicts.csv publishers with a verdict row:", len(lv))
print("L2 verdict, as the ERW is today:", dict(Counter(r["verdict"] for r in lv)))
print("L3 verdict, if the ERW sells anything:", dict(Counter(r["if_commercial"] for r in lv)))
ls = rd("warehouse/metadata/license_status.csv")
print("L4 license_status.csv rows:", len(ls), "| by status:", dict(Counter(r["status"] for r in ls)))
pubs = Counter()
for r in ls:
    for p in r["publishers"].split(";"):
        if p.strip():
            pubs[p.strip()] += 1
print("L5 license-needed tables by publisher (a table can be under several):", pubs.most_common(8))
lr_ = rd("warehouse/metadata/license_reads.csv")
print("L6 license_reads.csv rows:", len(lr_))
try:
    lc = rd("warehouse/metadata/license_confirmations.csv")
    print("L7 license_confirmations.csv rows:", len(lc))
except Exception as e:
    print("L7 license_confirmations.csv could not be read:", repr(e))
with open(os.path.join(ROOT, "docs/licenses.md"), encoding="utf-8") as f:
    lic_md = f.read()
sec = lic_md.split("## Read these first", 1)[1].split("\n## ", 1)[0]
for i, line in enumerate([x for x in sec.splitlines() if x.startswith("- ")], 1):
    print("L8." + str(i), "docs/licenses.md:", line[:330])
print("L9 docs/licenses.md last commit:", git("log", "-1", "--format=%h %cI", "origin/main", "--", "docs/licenses.md"))
ps = rd("warehouse/metadata/paused_sources.csv")
print("L10 paused_sources.csv:", [(r.get("key") or r.get("publisher") or list(r.values())[0]) for r in ps])

# ---- K: the package
print()
with open(os.path.join(ROOT, "package/pyproject.toml"), encoding="utf-8") as f:
    py = f.read()
print("K1 package name and version:", re.search(r'^name = "(.*)"', py, re.M).group(1),
      re.search(r'^version = "(.*)"', py, re.M).group(1))
mods = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "package/src/erw/*.py")))
print("K2 modules of package/src/erw:", mods)
tfiles = sorted(glob.glob(os.path.join(ROOT, "package/tests/test_*.py")))
n = 0
for p in tfiles:
    with open(p, encoding="utf-8") as f:
        n += len(re.findall(r"^\s*def test_", f.read(), re.M))
print("K3 package/tests test files", len(tfiles), "| def test_ functions", n)
with open(os.path.join(ROOT, "package/llms.txt"), encoding="utf-8") as f:
    ll = f.read()
print("K4 package/llms.txt lines", ll.count("\n"), "| characters", len(ll))
cb = os.path.join(ROOT, "package/src/erw/data/codebook.json")
if os.path.exists(cb):
    with open(cb, encoding="utf-8") as f:
        j = json.load(f)
    tabs = j.get("tables", j)
    ncol = 0
    if isinstance(tabs, dict):
        for v in tabs.values():
            cols = v.get("columns") if isinstance(v, dict) else None
            if isinstance(cols, (list, dict)):
                ncol += len(cols)
    print("K5 codebook.json in the package: top-level keys", list(j.keys())[:8] if isinstance(j, dict) else type(j),
          "| tables", len(tabs) if hasattr(tabs, "__len__") else "?", "| columns", ncol)
else:
    print("K5 no package/src/erw/data/codebook.json")
print("K6 files of package/src/erw/data:", sorted(os.listdir(os.path.join(ROOT, "package/src/erw/data")))[:20])

# ---- V: the validator and the tests
print()
tests = glob.glob(os.path.join(ROOT, "tests", "test_*.py"))
named = 0
fn = 0
for p in tests:
    with open(p, encoding="utf-8", errors="replace") as f:
        s = f.read()
    fn += len(re.findall(r"^\s*def test_", s, re.M))
    if "erw_validate" in s:
        named += 1
print("V1 tests/test_*.py files", len(tests), "| def test_ functions", fn, "| files that name erw_validate", named)
with open(os.path.join(ROOT, "warehouse/validate/erw_validate.py"), encoding="utf-8") as f:
    v = f.read()
print("V2 warehouse/validate/erw_validate.py lines", v.count("\n"))
print("V3 method notes in docs/methods:", len(glob.glob(os.path.join(ROOT, "docs/methods/*.md"))))
