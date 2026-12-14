"""Chain 895, session 17900: every count of docs/architecture/three-phases.md, read from this repository.

No request, no model call, no library outside Python 3. Run from the repository root:
    python docs/architecture/three_phases_count.py
Part 1 reads the registers (coverage.csv, sources.csv, paused_sources.csv), the tests, the tool list and the
finding and research modules. Part 2 is the census of provenance on every row, from
warehouse/metadata/variables/<table>.yaml (one file a table, each column with its missing_cells).
"""
import csv
import glob
import os
import re
import subprocess

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def p(*a):
    print(*a)


def rd(path):
    with open(os.path.join(ROOT, path), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


cov = rd("warehouse/metadata/coverage.csv")
p("coverage.csv tables", len(cov))
lic = {}
rows = {}
for r in cov:
    k = r["license"]
    lic[k] = lic.get(k, 0) + 1
    try:
        n = int(float(r["n_rows"] or 0))
    except ValueError:
        n = 0
    rows[k] = rows.get(k, 0) + n
p("  by license", lic)
p("  rows by license", rows, "total", sum(rows.values()))
pub_t = lic.get("public", 0)
p("  public share of tables %.1f%%" % (100.0 * pub_t / len(cov)))
p("  public share of rows %.1f%%" % (100.0 * rows.get("public", 0) / sum(rows.values())))
tier = {}
for r in cov:
    tier[(r["license"], r["tier"])] = tier.get((r["license"], r["tier"]), 0) + 1
p("  by license and tier", tier)
der = {}
for r in cov:
    der[(r["license"], r["derived"])] = der.get((r["license"], r["derived"]), 0) + 1
p("  by license and derived", der)
vs = {}
for r in cov:
    vs[r["validator_status"]] = vs.get(r["validator_status"], 0) + 1
p("  validator_status", vs)
shapes = {}
for r in cov:
    k = "series" if r["interval"] else "entities or events"
    shapes[(r["license"], k)] = shapes.get((r["license"], k), 0) + 1
p("  with an interval (series) or not", shapes)
srcrep = sum(1 for r in cov if r["license"] == "public" and r["source_report"])
p("  public tables naming a source_report", srcrep)

src = rd("warehouse/metadata/sources.csv")
p("sources.csv sources", len(src))
pubs = {r["publisher"] for r in src}
p("  distinct publishers", len(pubs))
sl = {}
for r in src:
    sl[r["license"]] = sl.get(r["license"], 0) + 1
p("  sources by license", sl)
pub_pubs = {r["publisher"] for r in src if r["license"] == "public"}
p("  publishers with a public source", len(pub_pubs))
nolic = [r["source"] for r in src if not r["license"]]
p("  sources with no license", len(nolic))

paused = rd("warehouse/metadata/paused_sources.csv")
p("paused_sources.csv rows", len(paused), [list(r.values())[0] for r in paused])

tests_py = glob.glob(os.path.join(ROOT, "tests", "test_*.py"))
p("tests/test_*.py files", len(tests_py))
n_fn = 0
for f in tests_py:
    with open(f, encoding="utf-8", errors="replace") as h:
        n_fn += len(re.findall(r"^\s*def test_", h.read(), flags=re.M))
p("  def test_ functions", n_fn)

tools = open(os.path.join(ROOT, "docs/platform-tools.md"), encoding="utf-8").read()
trows = re.findall(r"^\| (\d+) \|.*$", tools, flags=re.M)
p("platform-tools.md tool rows", len(set(trows)))
status = {}
for line in tools.splitlines():
    m = re.match(r"^\| (\d+) \|", line)
    if not m:
        continue
    cells = line.split("|")
    s = cells[4].strip().lower() if len(cells) > 4 else ""
    k = "yes" if s.startswith("**yes") else "partial" if s.startswith("**partial") else "no" if s.startswith("**no") else "planned" if "planned" in s[:20] else s[:20]
    status[k] = status.get(k, 0) + 1
p("  status", status)

finds = [f for f in glob.glob(os.path.join(ROOT, "warehouse", "analysis", "findings", "*.py")) if not os.path.basename(f).startswith("_")]
p("warehouse/analysis/findings modules", len(finds))
qmods = glob.glob(os.path.join(ROOT, "warehouse", "analysis", "research", "q_*.py"))
p("warehouse/analysis/research question modules (q_*.py)", len(qmods))
ptests = glob.glob(os.path.join(ROOT, "package", "tests", "test_*.py"))
n_pfn = 0
for f in ptests:
    with open(f, encoding="utf-8", errors="replace") as h:
        n_pfn += len(re.findall(r"^\s*def test_", h.read(), flags=re.M))
p("package/tests test files", len(ptests), "def test_ functions", n_pfn)
rel = open(os.path.join(ROOT, "site", "lib", "release.ts"), encoding="utf-8").read()
st = re.findall(r'^\s*"(/[^"]*)":\s*"(live|review)"', rel, flags=re.M)
p("site/lib/release.ts addresses", len(st), "live:", [a for a, s in st if s == "live"])
conn = glob.glob(os.path.join(ROOT, "warehouse", "connectors", "*.py"))
p("warehouse/connectors .py files", len(conn))
methods = glob.glob(os.path.join(ROOT, "docs", "methods", "*.md"))
p("docs/methods notes", len(methods))
out = glob.glob(os.path.join(ROOT, "warehouse", "output", "*.csv"))
p("warehouse/output csv files on this machine", len(out))
head = subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%h %ci", "--", "warehouse/metadata/coverage.csv"],
                      capture_output=True, text=True).stdout.strip()
p("coverage.csv last commit", head)


print()
print("part 2: provenance on every row")
COLS = ["source", "source_url", "retrieved_at", "vintage", "license"]


def parse(path):
    meta = {"license": "", "rows": None, "read_date": "", "cols": {}}
    in_cols = in_read = False
    cur = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if re.match(r"^[a-z_]+:", line):
                key = line.split(":", 1)[0]
                in_cols = key == "columns"
                in_read = key == "read"
                if key == "license":
                    meta["license"] = line.split(":", 1)[1].strip()
                continue
            if in_read:
                m = re.match(r"^  rows: (\d+)", line)
                if m:
                    meta["rows"] = int(m.group(1))
                m = re.match(r"^  date: '?([0-9-]+)", line)
                if m:
                    meta["read_date"] = m.group(1)
            if in_cols:
                m = re.match(r"^- name: (\S+)", line)
                if m:
                    cur = m.group(1)
                    meta["cols"][cur] = None
                    continue
                m = re.match(r"^  missing_cells: (\d+)", line)
                if m and cur is not None:
                    meta["cols"][cur] = int(m.group(1))
    return meta


tables = {}
for path in sorted(glob.glob(os.path.join(ROOT, "warehouse", "metadata", "variables", "*.yaml"))):
    name = os.path.basename(path)[:-5]
    if name.startswith("_"):
        continue
    tables[name] = parse(path)

for scope in ("public", "all"):
    sel = {k: v for k, v in tables.items() if scope == "all" or v["license"] == "public"}
    rows_all = sum(v["rows"] or 0 for v in sel.values())
    print("scope", scope, "tables", len(sel), "rows", rows_all)
    for c in COLS:
        has = [k for k, v in sel.items() if c in v["cols"]]
        full = [k for k in has if sel[k]["cols"][c] == 0 and (sel[k]["rows"] or 0) > 0]
        part = [k for k in has if sel[k]["cols"][c] not in (0, None) and sel[k]["cols"][c] < (sel[k]["rows"] or 0)]
        empty = [k for k in has if sel[k]["rows"] and sel[k]["cols"][c] is not None and sel[k]["cols"][c] >= sel[k]["rows"]]
        unk = [k for k in has if sel[k]["cols"][c] is None]
        rows_full = sum(sel[k]["rows"] or 0 for k in full)
        print("  %-13s column present %3d | filled on every row %3d (%5.1f%% of rows) | partly %3d | empty %3d | no count %d"
              % (c, len(has), len(full), 100.0 * rows_full / rows_all if rows_all else 0, len(part), len(empty), len(unk)))
    four = [k for k, v in sel.items() if all(c in v["cols"] and v["cols"][c] == 0 for c in COLS[:4]) and (v["rows"] or 0) > 0]
    three = [k for k, v in sel.items() if all(c in v["cols"] and v["cols"][c] == 0 for c in COLS[:3]) and (v["rows"] or 0) > 0]
    print("  source, source_url and retrieved_at all filled on every row: %d tables, %.1f%% of rows"
          % (len(three), 100.0 * sum(sel[k]["rows"] or 0 for k in three) / rows_all))
    print("  those three and vintage all filled on every row: %d tables, %.1f%% of rows"
          % (len(four), 100.0 * sum(sel[k]["rows"] or 0 for k in four) / rows_all))
    if scope == "public":
        miss = sorted(((v["rows"] or 0, k) for k, v in sel.items() if "retrieved_at" not in v["cols"]), reverse=True)
        print("  largest public tables with no retrieved_at column:", ", ".join("%s (%d)" % (k, r) for r, k in miss[:6]))
        print("  rows of the public tables with no retrieved_at column: %d (%.1f%%)"
              % (sum(r for r, _ in miss), 100.0 * sum(r for r, _ in miss) / rows_all))
    dates = sorted(v["read_date"] for v in sel.values() if v["read_date"])
    print("  read dates of the metadata files: earliest", dates[0] if dates else "", "latest", dates[-1] if dates else "")
