# Energy Research Warehouse (ERW), chain 910 (session 23004): the counts of phase 3 (automated research), read today.
#
#   .venv\Scripts\python.exe runs/c910/phase3_counts.py > docs/state/c910/phase3_counts.txt 2>&1
#
# Standard library only. Reads repository files and git refs already on this machine; writes nothing; calls no model
# and makes no request. One call of node prints the worked decision records as the page computes them
# (site/scripts/c820-decisions-print.mjs, "No server, no network" by its own header). Every section names its files.
import ast
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def p(*a):
    print(*a)
    sys.stdout.flush()


def head(title):
    p("")
    p("=" * 100)
    p(title)
    p("=" * 100)


def rd(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def js(rel):
    return json.loads(rd(rel))


def run(cmd, cwd=None, timeout=120):
    try:
        r = subprocess.run(cmd, cwd=cwd or ROOT, capture_output=True, text=True, timeout=timeout, encoding="utf-8", errors="replace")
        return r.returncode, r.stdout, r.stderr
    except Exception as e:  # said, never hidden
        return 999, "", f"{type(e).__name__}: {e}"


def git(*args):
    code, out, err = run(["git", *args])
    return out.strip() if code == 0 else f"(git {' '.join(args)} failed: {err.strip()[:200]})"


def files(pattern):
    return sorted(glob.glob(os.path.join(ROOT, pattern), recursive=True))


def rel(path):
    return os.path.relpath(path, ROOT).replace("\\", "/")


# ---------------------------------------------------------------------------------------------------------- 0
head("0. When and where this was read")
p("read at (UTC):", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
p("branch:", git("rev-parse", "--abbrev-ref", "HEAD"))
p("HEAD:", git("log", "-1", "--format=%H %cI %s"))
p("origin/main as this machine holds it (no fetch made by this script):", git("log", "-1", "--format=%H %cI %s", "origin/main"))
p("files of HEAD that differ from origin/main:", len([x for x in git("diff", "--name-only", "origin/main", "HEAD").splitlines() if x.strip()]))
for x in git("diff", "--name-only", "origin/main", "HEAD").splitlines():
    p("   ", x)
p("origin/wip/c905-thesis as this machine holds it:", git("log", "-1", "--format=%H %cI %s", "origin/wip/c905-thesis"))
p("origin/wip/c875-thesis as this machine holds it:", git("log", "-1", "--format=%H %cI %s", "origin/wip/c875-thesis"))

# ---------------------------------------------------------------------------------------------------------- 1
head("1. docs/platform-tools.md: the tools by status word")
rows = []
for line in rd("docs/platform-tools.md").splitlines():
    m = re.match(r"^\| (\d+) \| (.+?) \| (.+?) \| (.+)\|\s*$", line)
    if m:
        n, tool, _dep, layer = m.groups()
        w = re.match(r"\s*\*\*(.+?)\*\*", layer)
        word = w.group(1) if w else "(no bold word)"
        first = re.split(r"[ (:]", word)[0]
        rows.append((int(n), tool.split(":")[0][:70], word, first))
by = {}
for n, tool, word, first in rows:
    by.setdefault(first, []).append(n)
    p(f"  {n:>2} | {tool:<70} | {word}")
p("numbered tools:", len(rows))
for k in sorted(by):
    p(f"  status '{k}': {len(by[k])} (tools {', '.join(str(x) for x in by[k])})")

# ---------------------------------------------------------------------------------------------------------- 2
head("2. site/lib/release.ts: live and review today")
src = rd("site/lib/release.ts")
block = src[src.index("export const RELEASE"):src.index("};", src.index("export const RELEASE"))]
REL = dict(re.findall(r'^\s*"([^"]+)":\s*"(live|review)"', block, flags=re.M))
only = re.search(r"const ONLY_ITSELF = \[(.*?)\]", src).group(1)
ONLY = re.findall(r'"([^"]+)"', only)
p("entries:", len(REL), "| live:", sum(1 for v in REL.values() if v == "live"), "| review:", sum(1 for v in REL.values() if v == "review"))
p("live entries:", ", ".join(k for k, v in REL.items() if v == "live"))


def status_of(path):
    """statusOf of site/lib/release.ts, written again: /api/, /internal/ and /_next/ are exempt from the curtain."""
    q = path.split("?")[0].rstrip("/") or "/"
    if q.startswith("/api/") or q.startswith("/internal/") or q.startswith("/_next/") or q == "/in-review":
        return "exempt from the curtain (the route checks the internal token or cookie itself)"
    asked = q
    while True:
        if q in REL and (q == asked or q not in ONLY):
            return REL[q]
        i = q.rfind("/")
        if i <= 0:
            return "review (no entry)"
        q = q[:i]


for a in ["/cost-of-power/battery", "/cost-of-power/seller", "/cost-of-power", "/cost-of-power?view=allgrids", "/cost-of-power?view=grids",
          "/explore/ercot-peak-premium", "/explorer/ercot-peak-premium", "/curtailment", "/battery/customer", "/impact", "/research", "/ask",
          "/thesis", "/internal/decisions", "/internal/research", "/internal/waits", "/demos", "/demos/battery", "/demos/datacenter", "/demos/network"]:
    p(f"  {a:<34} {status_of(a)}")
p("guards read from the route files:")
for relp, pat in [("site/app/internal/decisions/page.tsx", r"if \(!\(await internalRequest\(\)\)\) notFound\(\);"),
                  ("site/app/internal/research/page.tsx", r"if \(want\.length < 24 \|\| !\(await internalOk\(.*?\)\)\) notFound\(\);"),
                  ("site/app/thesis/page.tsx", r"notFound\(\)")]:
    t = rd(relp)
    for i, line in enumerate(t.splitlines(), 1):
        if re.search(pat, line):
            p(f"  {relp}:{i}: {line.strip()[:170]}")
            break
    else:
        p(f"  {relp}: pattern not found ({pat})")

# ---------------------------------------------------------------------------------------------------------- 3
head("3. The worked decision records: site/data/decisions/worked.json (average rate) and worked_marginal.json (marginal rate)")
W = js("site/data/decisions/worked.json")
M = js("site/data/decisions/worked_marginal.json")
for name, d in [("worked.json", W), ("worked_marginal.json", M)]:
    p(f"{name}: records {len(d['records'])}; built {d['built']}; built_by {d['built_by']}")
    p(f"   what: {d['what']}")
p("")


def sgn(x):
    return "+" if x > 0 else ("-" if x < 0 else "0")


turns = []
for i, (a, m) in enumerate(zip(W["records"], M["records"]), 1):
    p(f"--- record {i} (kind {a['kind']}) ---")
    p("question:", a["question"])
    p("same question in the marginal file:", a["question"] == m["question"])
    p("MW:", a.get("mw", "(held on each option)"))
    p("tables named by the record:", ", ".join(a.get("tables", [])))
    if a["kind"] == "battery":
        p(f"hours {a['hours']}, strategy {a['strategy']}, round trip {a['rte']}, cycles {a['cycles']}; check: {a['check']}")
        mw = a["mw"]
        t_avg, t_mar = [], []
        for label, oa, om in zip("AB", a["options"], m["options"]):
            p(f"  option {label}: hub {oa['hub']}; months {oa['months'][0]} to {oa['months'][-1]}")
            p(f"     held: revenue_usd_per_mw_year {oa['revenue_usd_per_mw_year']} (a year's revenue before tax, per MW; the after-tax NPV is not in the file: the page computes it)")
            p(f"     average rate,  held: t_avoided_per_mw {oa['t_avoided_per_mw']} over {oa['days_carbon']} days; t_avoided_counting_left_per_mw {oa['t_avoided_counting_left_per_mw']}")
            p(f"     marginal rate, held: t_avoided_per_mw {om['t_avoided_per_mw']} over {om['days_carbon']} days; t_avoided_counting_left_per_mw {om['t_avoided_counting_left_per_mw']}")
            p(f"     times the record's {mw} MW (arithmetic here): average {oa['t_avoided_per_mw'] * mw:,.1f} t avoided; marginal {om['t_avoided_per_mw'] * mw:,.1f} t avoided (a negative figure is CO2 added)")
            t_avg.append(oa["t_avoided_per_mw"] * mw)
            t_mar.append(om["t_avoided_per_mw"] * mw)
            if sgn(oa["t_avoided_per_mw"]) != sgn(om["t_avoided_per_mw"]):
                turns.append(f"record {i}, option {label} ({oa['hub']}): {oa['t_avoided_per_mw']} t per MW at the average rate, {om['t_avoided_per_mw']} at the marginal rate")
        p(f"  B less A, t avoided (arithmetic here): average {t_avg[1] - t_avg[0]:,.1f}; marginal {t_mar[1] - t_mar[0]:,.1f}")
        if sgn(t_avg[1] - t_avg[0]) != sgn(t_mar[1] - t_mar[0]):
            turns.append(f"record {i}, B less A: {t_avg[1] - t_avg[0]:,.1f} t at the average rate, {t_mar[1] - t_mar[0]:,.1f} t at the marginal rate")
    elif a["kind"] == "flexible":
        p(f"grid {a['grid']}, hub {a['hub']}, months {a['months']}; hours_window {a['hours_window']}, hours_curtailed {a['hours_curtailed']}, hours_kept {a['hours_kept']}, hours_both_held {a['hours_both_held']}, energy_mwh {a['energy_mwh']}")
        p("rule:", a["rule"])
        for label, oa, om in zip("AB", a["options"], m["options"]):
            p(f"  option {label}, average file:  {json.dumps(oa)}")
            p(f"  option {label}, marginal file: {json.dumps(om)}")
        da = [o["cost_usd"] for o in a["options"]]
        ta = [o["t_co2"] for o in a["options"]]
        tm = [o["t_co2"] for o in m["options"]]
        p(f"  B less A (arithmetic here): USD {da[1] - da[0]:,.2f}; t CO2 average {ta[1] - ta[0]:,.1f}; t CO2 marginal {tm[1] - tm[0]:,.1f}")
        if sgn(ta[1] - ta[0]) != sgn(tm[1] - tm[0]):
            turns.append(f"record {i}, B less A: {ta[1] - ta[0]:,.1f} t average, {tm[1] - tm[0]:,.1f} t marginal")
    elif a["kind"] == "load":
        p("  options as the file holds them:", json.dumps(a["options"]))
        p("  the file holds no dollars and no tons for this record: it holds", ", ".join(k for k in a if k not in ("kind", "question", "mw", "options", "tables")),
          "(hourly intensity summed by month); the page computes the dollars (lib/datacenter.ts) and the tons (lib/decisionworked.ts)")
    elif a["kind"] == "gas":
        pl = a["plant"]
        p(f"  plant: {pl['technology']}, {pl['size_mw']} MW a unit, heat rate {pl['heat_rate_btu_per_kwh']} Btu/kWh, variable O&M {pl['vom_usd_per_mwh']}, fixed O&M {pl['fom_usd_per_kw_year']}, overnight {pl['overnight_usd_per_kw']} (Texas {pl['overnight_tx_usd_per_kw']}) USD/kW, {pl['dollars']}")
        p(f"  beside: {json.dumps(pl['beside'])}")
        p(f"  fleet heat rate choice: {pl.get('fleet', {}).get('heat_rate_btu_per_kwh')} ({pl.get('fleet', {}).get('what')})")
        p(f"  co2: {a['co2']['kg_per_mmbtu']} kg per MMBtu ({a['co2']['basis']})")
        p("  the file holds no dollars and no tons for this record: the page computes them from these inputs, Henry Hub's monthly means and record 2's option A")
    p("")
p("Signs that turn between the two files, where both files hold the tons (records 1 and 3):")
for t in turns:
    p("  ", t)
if not turns:
    p("   none among the figures the files hold")
p("")
p("The same records as /internal/decisions computes them (average rate), by site/scripts/c820-decisions-print.mjs:")
code, out, err = run(["node", "--import", "./scripts/alias-register.mjs", "scripts/c820-decisions-print.mjs"], cwd=os.path.join(ROOT, "site"), timeout=180)
p(f"node exit code: {code}")
for line in out.splitlines():
    if line.strip().startswith("citation:") or line.strip().startswith("tables:"):
        continue  # long lines; the tables are printed above from the file
    p("   " + line[:520])
if err.strip():
    p("   stderr (first 600 characters):", err.strip()[:600])
p("")
p("Where a browser-made record is kept (site/lib/decisionrecord.ts):")
for i, line in enumerate(rd("site/lib/decisionrecord.ts").splitlines(), 1):
    if "export const STORE" in line or "localStorage" in line:
        p(f"   {i}: {line.strip()[:200]}")

# ---------------------------------------------------------------------------------------------------------- 4
head("4. Research by typed question: modules, stored answers, test sets")
mods = files("warehouse/analysis/research/q_*.py")
p("question modules (warehouse/analysis/research/q_*.py):", len(mods))
p("   " + ", ".join(os.path.basename(x)[:-3] for x in mods))
A = js("site/data/research/answers.json")
cards = A["cards"]
ans = [c for c in cards if not c.get("refusal")]
ref = [c for c in cards if c.get("refusal")]
p("")
p(f"site/data/research/answers.json: built_by {A['built_by']}; computed_at {A['computed_at']}; cards {len(cards)}: answers {len(ans)}, refusals {len(ref)}")
for n, c in enumerate(ans, 1):
    hdr = " ".join(c.get("csv_header") or [])
    mod = re.search(r"by (warehouse/analysis/research/q_\w+\.py)", hdr)
    rep = c.get("reproduced") or {}
    py = rep.get("python") or []
    matched = sum(1 for x in py if x.get("matched"))
    first = (c.get("callouts") or [{}])[0]
    p(f"  {n}. id {c['id']}")
    p(f"     question: {c['question']}")
    p(f"     module: {mod.group(1) if mod else '(not named in the CSV header)'}")
    p(f"     sentence (subtitle): {c.get('subtitle')}")
    p(f"     first callout: {json.dumps(first)}")
    p(f"     tables: {', '.join(c.get('tables') or [])}")
    p(f"     reproduced: keys {sorted(k for k in rep)}; python numbers matched {matched} of {len(py)}; python_all_matched {rep.get('python_all_matched')}; stata {json.dumps(rep.get('stata'))[:160]}")
    p(f"     stored in the card: csv_text {len(c.get('csv_text') or '')} characters ({c.get('csv_name')}), python_file {len(c.get('python_file') or '')}, do_file {len(c.get('do_file') or '')}; rows_count {c.get('rows_count')}")
for c in ref:
    p(f"  refusal: {c['question']}")
p("")
p("The sixty (questions file warehouse/analysis/research/sixty_c840.json; outcomes site/data/research/sixty_c840.json):")
q60 = js("warehouse/analysis/research/sixty_c840.json")
p("   questions in the questions file:", len(q60["questions"]), "| expect:", {e: sum(1 for q in q60["questions"] if q.get("expect") == e) for e in sorted({q.get("expect") for q in q60["questions"]})})
p("   _about:", q60["_about"][:400])
raw = rd("site/data/research/sixty_c840.json")
s = raw.index('"summary"')
b = raw.index("{", s)
depth, e = 0, b
for e in range(b, len(raw)):
    if raw[e] == "{":
        depth += 1
    elif raw[e] == "}":
        depth -= 1
        if depth == 0:
            break
p("   the summary block of site/data/research/sixty_c840.json, as the file holds it:")
p(raw[s:e + 1])
S = js("site/data/research/sixty_c840.json")
rows60 = S["rows"]
p("   rows:", len(rows60), "| asked:", sum(1 for r in rows60 if r.get("asked")), "| by outcome:", {o: sum(1 for r in rows60 if r.get("outcome") == o) for o in sorted({str(r.get("outcome")) for r in rows60})})
p("   by how:", {o: sum(1 for r in rows60 if r.get("how") == o) for o in sorted({str(r.get("how")) for r in rows60})})
p("   asked, by expect and outcome:", {f"{x}/{o}": sum(1 for r in rows60 if r.get("asked") and r.get("expect") == x and r.get("outcome") == o)
                                        for x in sorted({str(r.get("expect")) for r in rows60}) for o in sorted({str(r.get("outcome")) for r in rows60})})
ch = js("warehouse/analysis/research/sixty_c840_checks.json")["checks"]
p("   hand checks (sixty_c840_checks.json):", len(ch), "| by verdict:", {v: sum(1 for x in ch.values() if x.get("verdict") == v) for v in sorted({x.get("verdict") for x in ch.values()})})
p("")
p("The sets of twenty (warehouse/analysis/research/twenty_c840*.json and their results files):")
for qf in files("warehouse/analysis/research/twenty_c840*.json"):
    if qf.endswith("_results.json"):
        continue
    q = json.load(open(qf, encoding="utf-8"))
    exp = {e: sum(1 for x in q["questions"] if x.get("expect") == e) for e in sorted({str(x.get("expect")) for x in q["questions"]})}
    rf = qf[:-5] + "_results.json"
    p(f"   {rel(qf)}: questions {len(q['questions'])}, expect {exp}")
    if os.path.exists(rf):
        r = json.load(open(rf, encoding="utf-8"))
        rows_ = r["rows"]
        oc = {o: sum(1 for x in rows_ if x.get("outcome") == o) for o in sorted({str(x.get("outcome")) for x in rows_})}
        p(f"      {rel(rf)}: asked_on {r.get('asked_on')}; summary {json.dumps(r['summary'])}")
        p(f"      rows {len(rows_)}; by outcome (counted here) {oc}; reproduced true {sum(1 for x in rows_ if x.get('reproduced') is True)}")
    else:
        p(f"      {rel(rf)}: no such file in this checkout")
t20 = js("site/data/research/twenty_c840.json")
p(f"   site/data/research/twenty_c840.json (the copy the page reads): asked_on {t20.get('asked_on')}; summary {json.dumps(t20['summary'])}; rows {len(t20['rows'])}")
p("")
p("The general path's cap and switch (warehouse/analysis/research/engine.py):")
for i, line in enumerate(rd("warehouse/analysis/research/engine.py").splitlines(), 1):
    if "RESEARCH_GENERAL" in line:
        p(f"   {i}: {line.strip()[:220]}")
p("The planner the general path calls (warehouse/analysis/research/general.py):")
for i, line in enumerate(rd("warehouse/analysis/research/general.py").splitlines(), 1):
    if i <= 20 and ("live set" in line or "planner is" in line or "ASK_HOLD" in line):
        p(f"   {i}: {line.strip()[:220]}")
for relp in ["docs/state/spend_c840.csv"]:
    if os.path.exists(os.path.join(ROOT, relp)):
        lines = rd(relp).splitlines()
        p(f"{relp}: {len(lines)} lines; header: {lines[0][:200]}")
        p(f"   last line: {lines[-1][:300]}")

# ---------------------------------------------------------------------------------------------------------- 5
head("5. Thesis Builder: modules, stored outputs, reports and verdicts")
p("warehouse/thesis/ in this checkout:")
for x in sorted(os.listdir(os.path.join(ROOT, "warehouse/thesis"))):
    if x != "__pycache__":
        full = os.path.join(ROOT, "warehouse/thesis", x)
        if os.path.isdir(full):
            p(f"   {x}/: " + ", ".join(sorted(y for y in os.listdir(full) if y != "__pycache__")))
        else:
            p(f"   {x}" + (f" ({len(rd('warehouse/thesis/' + x).splitlines())} lines)" if x.endswith(".py") else ""))
for br in ["origin/wip/c875-thesis", "origin/wip/c905-thesis"]:
    t = git("ls-tree", "--name-only", br, "warehouse/thesis/")
    p(f"warehouse/thesis/ on {br} (a branch, not main): " + ", ".join(os.path.basename(x) for x in t.splitlines()))
    p(f"   {br} is an ancestor of origin/main: {run(['git', 'merge-base', '--is-ancestor', br, 'origin/main'])[0] == 0}")
xl = files("docs/thesis/*")
p("docs/thesis/:", len(xl), "files")
for x in xl:
    p(f"   {os.path.basename(x)} ({os.path.getsize(x):,} bytes)")
sc = rd("site/lib/thesis/showcase.ts")
entries = re.findall(r'\{ run_id: "([^"]+)", niche: "([^"]+)", minutes: ([\d.]+), usd: ([\d.]+), drawn: (\d+), sources: (\d+)(, internalOnly: true)? \}', sc)
p("site/lib/thesis/showcase.ts SHOWCASE:", len(entries), "reports; marked internalOnly:", sum(1 for x in entries if x[6]), "; shown to a reviewer:", sum(1 for x in entries if not x[6]))
for x in entries:
    p(f"   {x[0]} | {x[1]} | {x[2]} minutes | USD {x[3]} | {x[4]} charts | {x[5]} sources | {'internalOnly' if x[6] else 'reviewer too'}")
p("Reports and second readers' verdicts kept in docs/state/ (the first line of each verdict file's first twelve that gives a score of 10):")
total_r = total_v = not_yet = seven = unread = 0
for d in ["docs/state/c825/reports", "docs/state/c845/reports", "docs/state/c875/reports", "docs/state/c905/reports"]:      # c905 added at 14:10 UTC, when main held it
    fs_ = files(d + "/*.md")
    reps = [x for x in fs_ if "_verdict_" not in x]
    vers = [x for x in fs_ if "_verdict_" in x]
    total_r += len(reps)
    total_v += len(vers)
    scores = []
    p(f"   {d}: {len(reps)} reports, {len(vers)} verdicts")
    for v in vers:
        first12 = open(v, encoding="utf-8").read().splitlines()[:12]
        hit = None
        for line in first12:
            m = re.search(r"(\d+)\s*(?:out of|of|/)\s*10\b", line)
            if m:
                hit = (line.strip().strip("*")[:90], int(m.group(1)))
                break
        if hit is None:
            unread += 1
            p(f"      {os.path.basename(v)}: (no score of 10 in its first twelve lines)")
            continue
        scores.append(hit[1])
        if "NOT YET" in hit[0]:
            not_yet += 1
        if hit[1] >= 7:
            seven += 1
        p(f"      {os.path.basename(v)}: {hit[0]}")
    if scores:
        p(f"      scores in this folder: lowest {min(scores)}, highest {max(scores)}")
p(f"   in all: {total_r} reports, {total_v} verdicts; verdict lines that say NOT YET: {not_yet}; verdicts scoring 7 or more of 10: {seven}; verdict files with no score line read: {unread}")
p("Spending limits in warehouse/thesis/run.py and build.py (as this checkout holds them):")
for relp in ["warehouse/thesis/run.py", "warehouse/thesis/build.py"]:
    for i, line in enumerate(rd(relp).splitlines(), 1):
        if re.match(r"^(RUN_USD|DAY_USD|MARKET_USD|COMPANY_SEARCH|STAGE_USD)\s*=", line) or "--max-usd" in line:
            p(f"   {relp}:{i}: {line.strip()[:200]}")

# ---------------------------------------------------------------------------------------------------------- 6
head("6. The finding cards (Automated Analysis)")
rf_src = rd("warehouse/analysis/findings/run_finding.py")
names = []
for node in ast.walk(ast.parse(rf_src)):
    if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "FINDINGS" for t in node.targets):
        names += [e.value for e in node.value.elts]
    elif isinstance(node, ast.AugAssign) and getattr(node.target, "id", "") == "FINDINGS":
        names += [e.value for e in node.value.elts]
    elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Call) and getattr(node.value.func, "attr", "") == "append" and getattr(node.value.func.value, "id", "") == "FINDINGS":
        names.append(node.value.args[0].value)
p("run_finding.FINDINGS (the registered findings):", len(names))
p("   " + ", ".join(names))
p("   each has its module file:", all(os.path.exists(os.path.join(ROOT, "warehouse/analysis/findings", n + ".py")) for n in names))
allpy = [x for x in files("warehouse/analysis/findings/*.py") if not x.endswith("__init__.py")]
p("python files in warehouse/analysis/findings/ (not __init__):", len(allpy), "of which registered findings:", len(names), "and others:", len(allpy) - len(names))
p("   others: " + ", ".join(os.path.basename(x)[:-3] for x in allpy if os.path.basename(x)[:-3] not in names))
deep = [x for x in files("warehouse/analysis/findings/deep/*.py") if not x.endswith("__init__.py")]
p("python files in warehouse/analysis/findings/deep/ (not __init__):", len(deep))
cj = [x for x in files("site/data/findings/*.json")]
p("site/data/findings/*.json:", len(cj), "(" + ", ".join(os.path.basename(x) for x in cj) + ")")
ext = {}
for x in files("site/public/findings/*"):
    if os.path.isfile(x):
        ext[os.path.splitext(x)[1]] = ext.get(os.path.splitext(x)[1], 0) + 1
p("site/public/findings/ by extension:", dict(sorted(ext.items())))
dm = files("docs/findings/**/*.md")
p("docs/findings/**/*.md (the deep hunt's drafts and their folders' notes):", len(dm))

# ---------------------------------------------------------------------------------------------------------- 7
head("7. Replication files in the repository")
for x in files("site/public/**/*replication*"):
    if "__pycache__" not in x:
        p(f"   {rel(x)} ({os.path.getsize(x):,} bytes)")
rp = sorted(x for x in os.listdir(os.path.join(ROOT, "replication")) if os.path.isdir(os.path.join(ROOT, "replication", x)))
p("replication/ folders:", len(rp))
for name in ["battery", "generator", "datacenter", "battery_customer", "ercot_peak_premium", "curtailment", "impact", "analysis"]:
    full = os.path.join(ROOT, "replication", name)
    p(f"   replication/{name}/: " + (", ".join(sorted(os.listdir(full))) if os.path.isdir(full) else "no such folder"))
p("Lines that say a Stata file was not run:")
for relp, pat in [("docs/methods/research_typed_questions.md", r"not run"), ("site/app/internal/research/page.tsx", r"not run"),
                  ("docs/methods/datacenter_pays_algorithm.md", r"never been run|has not been run"),
                  ("docs/methods/automated_analysis_findings.md", r"do-files have not been run")]:
    for i, line in enumerate(rd(relp).splitlines(), 1):
        for m in re.finditer(pat, line):
            a0, b0 = max(0, m.start() - 150), min(len(line), m.end() + 60)
            p(f"   {relp}:{i}: ...{line[a0:b0].strip()}...")

# ---------------------------------------------------------------------------------------------------------- 8
head("8. Test files that name each tool (a grep, counted here)")
pools = {
    "tests/**/test_*.py": [x for x in files("tests/**/test_*.py")],
    "package/tests/test_*.py": [x for x in files("package/tests/test_*.py")],
    "site/scripts/test-*.mjs and check-*.mjs": [x for x in files("site/scripts/test-*.mjs")] + [x for x in files("site/scripts/check-*.mjs")],
}
texts = {}
for pool, fl in pools.items():
    for x in fl:
        try:
            texts[x] = open(x, encoding="utf-8", errors="replace").read()
        except OSError as ex:
            texts[x] = ""
            p("could not read", rel(x), ex)
p("files searched:", {k: len(v) for k, v in pools.items()})
GREPS = [
    ("the battery tab", r"cost-of-power/battery"),
    ("the battery model", r"battery_stack|batterystack"),
    ("the battery's and generator's CO2", r"battery_carbon|generator_carbon|epa_avert"),
    ("the after-tax panel", r"aftertax|after_tax"),
    ("the generator tab", r"cost-of-power/seller"),
    ("the generator model", r"merchant_revenue|lib/merchant|capture_price"),
    ("the datacenter cost page", r"datacenter_pays|datacenter_cost|lib/datacenter|datacenter_page"),
    ("the All grids view", r"allgrids|AllGrids|lib/siting"),
    ("the decision record", r"internal/decisions|decision_record|decisionworked|decisionrecord"),
    ("Research by typed question", r"internal/research|analysis/research|research_typed"),
    ("the general path", r"research_general|research-general|general\.py"),
    ("Thesis Builder", r"(?i)thesis"),
    ("the finding cards", r"analysis/findings|run_finding|findings_common"),
    ("the editor's standard and film check", r"research_editor|check_post_film"),
    ("the ERCOT peak-premium explorer", r"ercot-peak-premium|ercot_peak_premium"),
    ("the curtailment page", r"/curtailment|iso_curtailment_monthly"),
    ("large-load waits", r"large_load_waits|internal/waits"),
    ("what a battery saves a customer", r"battery/customer|customerbattery"),
    ("the economic impact tool", r"/impact\b|nlr_jedi|impact_tax_rules"),
]
for label, pat in GREPS:
    rx = re.compile(pat)
    counts = {k: sum(1 for x in fl if rx.search(texts[x])) for k, fl in pools.items()}
    p(f"   {label:<40} /{pat}/  -> {sum(counts.values())} files {list(counts.values())}")
p("   (the three numbers in brackets: tests/, package/tests/, site/scripts/)")

# ---------------------------------------------------------------------------------------------------------- 9
head("9. Held and paused publishers, as the registers hold them")
ls_ = rd("warehouse/metadata/license_status.csv").splitlines()
p("warehouse/metadata/license_status.csv:", len(ls_) - 1, "rows; header:", ls_[0])
pubs = {}
import csv as _csv
for row in _csv.DictReader(ls_):
    if row.get("status") == "license needed":
        for x in (row.get("publishers") or "").split(";"):
            if x.strip():
                pubs[x.strip()] = pubs.get(x.strip(), 0) + 1
p("   publishers named on rows with status 'license needed' (tables each):", dict(sorted(pubs.items())))
ps = list(_csv.DictReader(rd("warehouse/metadata/paused_sources.csv").splitlines()))
p("warehouse/metadata/paused_sources.csv:", len(ps), "rows:", ", ".join(f"{r['scope']} since {r['paused_on']}" for r in ps))
ep = rd("warehouse/analysis/research/engine_places.py")
held = sorted(set(re.findall(r'": "(NYISO|ISO-NE|MISO|SPP|PJM)"', ep[ep.index("HELD = {"):ep.index("}", ep.index("HELD = {"))])))
p("warehouse/analysis/research/engine_places.py HELD names the grids:", ", ".join(held))
p("   NOT_HELD names pjm:", '"pjm"' in ep[ep.index("NOT_HELD = {"):])

# ---------------------------------------------------------------------------------------------------------- 10
head("10. The tons the battery and generator tabs read, as their files hold them")


def default_cell(case):
    s = case.get("summary")
    if isinstance(s, dict) and "86|1" in s:
        return s["86|1"]
    cells = case.get("cells")
    if isinstance(cells, dict) and "86|1" in cells and isinstance(cells["86|1"], dict):
        return cells["86|1"].get("summary", cells["86|1"])
    return s


for relp in ["site/data/battery_carbon.json", "site/data/battery_carbon_marginal.json"]:
    d = js(relp)
    p(f"{relp}: built {d.get('built')}; built_by {d.get('built_by')}; cases {len(d.get('cases', {}))}: {', '.join(sorted(d.get('cases', {})))}")
    for k in ["ercot|foresight|4", "ercot|foresight|2", "ercot|foresight|8", "caiso|foresight|4"]:
        c = d.get("cases", {}).get(k)
        if c is None:
            p(f"   {k}: not in the file")
            continue
        s = default_cell(c)
        if isinstance(s, dict):
            keep = {kk: vv for kk, vv in s.items() if not isinstance(vv, (list, dict))}
            p(f"   {k}, cell 86|1 (the default): {json.dumps(keep)[:600]}")
        else:
            p(f"   {k}: summary not read (keys {sorted(c)[:12]})")
for relp in ["site/data/seller/carbon.json", "site/data/seller/carbon_marginal.json"]:
    d = js(relp)
    p(f"{relp}: built {d.get('built')}; built_by {d.get('built_by')}")
    for g, fuels in d.get("cases", {}).items():
        for fuel, c in fuels.items():
            keep = {kk: vv for kk, vv in c.items() if not isinstance(vv, (list, dict))}
            p(f"   {g} {fuel}: {json.dumps(keep)[:300]}")

# ---------------------------------------------------------------------------------------------------------- 11
head("11. Files that are, or are not, in this checkout")
for relp in ["REVIEW_FREEZE", "site/app/cost-of-power/LoadCarbonMarginal.tsx", "site/data/load_carbon_marginal.json", "warehouse/derived/load_carbon_marginal.py",
             "warehouse/thesis/events.py", "warehouse/thesis/fit.py", "warehouse/analysis/research/twenty_c840f_results.json", "docs/state/progress_c905.md",
             "docs/state/c905/niche_fit.md", "site/data/decisions/worked.json", "site/data/decisions/worked_marginal.json", "runs/research_general_spend.csv",
             "site/app/internal/decisions/page.tsx", "site/app/internal/research/page.tsx", "site/app/thesis/page.tsx", ".github/workflows/thesis.yml"]:
    p(f"   {relp}: {'in the checkout' if os.path.exists(os.path.join(ROOT, relp)) else 'not in the checkout'}")
for br, relp in [("origin/wip/c905-thesis", "docs/state/progress_c905.md"), ("origin/wip/c905-thesis", "docs/state/c905/niche_fit.md"),
                 ("origin/wip/c905-thesis", "warehouse/thesis/fit.py"), ("origin/wip/c875-thesis", "warehouse/thesis/events.py")]:
    code, out, err = run(["git", "cat-file", "-e", f"{br}:{relp}"])
    p(f"   {br}:{relp}: {'on that branch' if code == 0 else 'not on that branch'}")
p("")
p("end of counts")
