"""D6 census (chain 805, part D): where finding 2 of docs/reviews/analysis-model-audit-2026-11-26.md stands today.

Read-only. Prints names, counts and dates; never a value of a held grid. Functions of the repository that this script
needs (hunt.grid_of, hunt.blocked_grids, watch.held_grids, run.held_isos, findings_common.held_grid_codes,
license.ts licenseHeldGrids) are copied here as pure functions, not imported: their modules import pandas, read the
tables' folder or compute lists at import time. warehouse/metadata/license_status.py is not imported either: its
held_grids is restated below from its 12 lines.
"""
import collections
import csv
import datetime as dt
import glob
import json
import os
import re

ROOT = "C:/Users/Shared/Documents/erw-w2"
TODAY = dt.datetime.now(dt.timezone.utc).date().isoformat()
META = ROOT + "/warehouse/metadata"
GRIDS = {"CAISO", "ERCOT", "ISO-NE", "MISO", "NYISO", "PJM", "SPP"}          # license_status.py GRIDS
HELD_WORD = re.compile(r"(?<![a-z])(nyiso|isone|iso-ne|miso|spp|nyis|isne|swpp)(?![a-z])", re.I)   # this script's own word list
PATH_WORD = re.compile(r"nyiso|isone|iso-ne|miso|spp", re.I)                 # the task's five strings, anywhere in a path


def text(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def rows(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def head(s):
    print()
    print("=" * 8, s)


print("d6_census.py, run", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "today (UTC)", TODAY)

# ---------------------------------------------------------------------------------------------------------------------
head("A. Which grids are held, by source")
ls = rows("warehouse/metadata/license_status.csv")
print("license_status.csv: rows", len(ls), "| status counts", dict(collections.Counter(r["status"] for r in ls)),
      "| from values", dict(collections.Counter(r["from"] for r in ls)))
needed = [r for r in ls if r["status"] == "license needed" and TODAY >= r["from"]]
pubs = set()
by_grid = collections.Counter()
for r in needed:
    ps = {p for p in r["publishers"].split("; ") if p}
    pubs |= ps
    for g in ps & GRIDS:
        by_grid[g] += 1
LIC_HELD = pubs & GRIDS
print("A1 license_status.csv, held_grids() restated (publishers of a 'license needed' row today, among the 7 grids):", sorted(LIC_HELD))
print("   tables 'license needed' today that name each grid as a deciding publisher:", dict(sorted(by_grid.items())))
print("   rows naming SPP as a publisher:", sum(1 for r in ls if "SPP" in r["publishers"].split("; ")),
      "| naming PJM:", sum(1 for r in ls if "PJM" in r["publishers"].split("; ")),
      "| with a permission recorded:", sum(1 for r in ls if (r.get("permission") or "").strip()))
print("   'license needed' tables whose own name begins with a grid:", sorted(r["table"] for r in needed if re.match(r"(nyiso|isone|miso|spp|pjm)_", r["table"])))

ps_rows = rows("warehouse/metadata/paused_sources.csv")
print("A2 paused_sources.csv scopes:", [(r["scope"], r["paused_on"]) for r in ps_rows])

dc = text("warehouse/analysis/findings/daily_chart.py")
m = re.search(r"^HELD = \(([^)]*)\)", dc, re.M)
DC_HELD = tuple(x.strip().strip('"') for x in m.group(1).split(",") if x.strip())
print("A3 daily_chart.HELD (parsed from the file):", DC_HELD)

hunt_src = text("warehouse/analysis/findings/hunt.py")
m = re.search(r"^LICENSE_GRIDS = (\{[^}]*\})", hunt_src, re.M)
LICENSE_GRIDS = json.loads(m.group(1))


def blocked_grids():   # hunt.blocked_grids, copied (lines 226 to 232)
    out = set(DC_HELD)
    for r in ls:
        if r.get("status") == "license needed":
            out |= {LICENSE_GRIDS[p.strip()] for p in r.get("publishers", "").split(";") if p.strip() in LICENSE_GRIDS}
    return out


def grid_of(region):   # hunt.grid_of, copied (lines 221 to 223)
    r = str(region).lower()
    return "ercot" if r.startswith("hb_") else re.split(r"[_:]", r)[0]


BLOCKED = blocked_grids()
print("A4 hunt.blocked_grids() (copied):", sorted(BLOCKED))
print("   the copy matches the file's text:", "def grid_of(region):\n    r = str(region).lower()\n    return \"ercot\" if r.startswith(\"hb_\") else re.split(r\"[_:]\", r)[0]" in hunt_src,
      "out |= {LICENSE_GRIDS[p.strip()] for p in r.get(\"publishers\", \"\").split(\";\") if p.strip() in LICENSE_GRIDS}" in hunt_src)
code7 = {"NYISO": "nyiso", "ISO-NE": "isone", "MISO": "miso", "PJM": "pjm", "ERCOT": "ercot", "CAISO": "caiso", "SPP": "spp"}
RUN_HELD = {code7[g] for g in LIC_HELD if g in code7}
WATCH_HELD = RUN_HELD | {"nyiso", "spp"}
code3 = {"NYISO": "nyiso", "ISO-NE": "isone", "MISO": "miso"}
CARD_HELD = {code3[g] for g in LIC_HELD if g in code3}
print("A5 run.held_isos() (the gallery; copied):", sorted(RUN_HELD))
print("A6 watch.held_grids() (the watch lines; copied, license grids plus the literal nyiso and spp):", sorted(WATCH_HELD))
print("A7 findings_common.held_grid_codes() (the cards; copied):", sorted(CARD_HELD), "| impact_study.held_reason reads license_status.held_grids():", sorted(LIC_HELD))

sj = json.loads(text("site/data/license_status.json"))
GRID_PREFIX = {"ISO-NE": "isone", "MISO": "miso", "NYISO": "nyiso", "PJM": "pjm", "SPP": "spp", "CAISO": "caiso", "ERCOT": "ercot"}
site_held = set()
for t, v in sj["tables"].items():
    if v.get("status") == "license needed" and TODAY >= v.get("from", sj.get("from", "")):
        site_held |= {GRID_PREFIX[p] for p in v.get("publishers", []) if p in GRID_PREFIX}
print("A8 site/data/license_status.json (written", sj.get("written"), "), lib/license.ts licenseHeldGrids restated:", sorted(site_held),
      "| tables in it:", len(sj["tables"]), "| same table set as the csv:", set(sj["tables"]) == {r["table"] for r in ls})
page = text("site/app/research/page.tsx")
m = re.search(r"const HELD = new Set\(\[([^\]]*)\]\)", page)
print("A9 site/app/research/page.tsx HELD:", sorted(x.strip().strip('"') for x in m.group(1).split(",")))
rev = text("site/lib/reviewer.ts")
m = re.search(r"export const HELD_GRID_WORD = (/.*/i);", rev)
print("A10 site/lib/reviewer.ts HELD_GRID_WORD:", m.group(1))
prox = text("site/proxy.ts")
print("A11 site/proxy.ts HELD_FILES, grid names in its gallery rule:", re.search(r"\(\?:pjm\|[a-z|]+\)", prox).group(0),
      "| names 'spp' as a grid word:", bool(re.search(r"\|spp[|)]", prox)), "| names watch_spp_regup:", "watch_spp_regup" in prox)
holds = rows("docs/licenses_holds.csv")
print("A12 docs/licenses_holds.csv: rows", len(holds), "| grids named:", sorted({g.strip() for r in holds for g in r["grids"].split(";") if g.strip()}),
      "| days:", sorted({r["day"] for r in holds}))
cov = rows("warehouse/metadata/coverage.csv") if not text("warehouse/metadata/coverage.csv").startswith("#") else None
if cov is None:
    lines = text("warehouse/metadata/coverage.csv").splitlines()
    skip = sum(1 for _ in __import__("itertools").takewhile(lambda x: x.startswith("#"), lines))
    cov = list(csv.DictReader(lines[skip:]))
needed_t = {r["table"] for r in needed}
print("A13 coverage.csv, tables by iso and license, with how many of the public ones license_status.csv marks 'license needed' today:")
for iso in ("nyiso", "isone", "miso", "spp", "pjm"):
    mine = [r for r in cov if str(r.get("iso", "")).lower() == iso]
    c = collections.Counter(r.get("license") for r in mine)
    pub = [r["table"] for r in mine if r.get("license") == "public"]
    print(f"   iso={iso}: {dict(c)}; public and license needed: {sum(1 for t in pub if t in needed_t)} of {len(pub)}")

# ---------------------------------------------------------------------------------------------------------------------
head("B. Place 1: the impact study's default card and its download")
p = "site/public/findings/erw_2026_impact_event_control.csv"
lines = text(p).splitlines()
hdr = [x for x in lines if x.startswith("#")]
data = list(csv.DictReader([x for x in lines if not x.startswith("#")]))
print(p, "| header lines", len(hdr), "| data rows", len(data), "| columns", list(data[0].keys()))
for x in hdr:
    if x.startswith("# Series:") or x.startswith("# Computed"):
        print("   ", x[:230])
print("   rows with a control_value:", sum(1 for r in data if r.get("control_value", "").strip() != ""),
      "| with a series_value:", sum(1 for r in data if r.get("series_value", "").strip() != ""),
      "| first and last day:", data[0]["day"], data[-1]["day"])
print("   the header names NYISO or New York:", any(re.search(r"NYISO|New York|N\.Y\.C", x) for x in hdr),
      "| names SPP:", any("SPP" in x for x in hdr))
cat = json.loads(text("site/data/findings/catalogue.json"))
items = cat if isinstance(cat, list) else next(v for v in cat.values() if isinstance(v, list))
it = next(i for i in items if isinstance(i, dict) and i.get("id") == "impact_study")
inp = it.get("inputs") or {}
for k in ("series", "control", "event", "window"):
    if k in inp:
        print(f"   catalogue.json impact_study input {k}: default = {inp[k].get('default')!r} ({(inp[k].get('words') or {}).get(str(inp[k].get('default')))})")
print("   catalogue.json control choices that are a held grid's own price (nyiso_, by name):", [c for c in inp["control"]["choices"] if c.startswith("nyiso_")],
      "| spp_:", [c for c in inp["control"]["choices"] if c.startswith("spp_")])
card = json.loads(text("site/data/findings/impact_study.json"))
print("   site/data/findings/impact_study.json: computed_at", card.get("computed_at"), "| params", {k: card["params"][k] for k in ("series", "control", "event", "window")},
      "| rows", len(card.get("rows", [])), "| csv_name", card.get("csv_name"))
ims = text("warehouse/analysis/findings/impact_study.py")
print("   impact_study.py INPUTS control default:", re.search(r'"control": \{"label": "Control series", "default": "([a-z0-9_]+)"', ims).group(1))
note = text("docs/methods/automated_analysis_findings.md").splitlines()
for i, x in enumerate(note, 1):
    if "The default control is" in x or "default control" in x.lower():
        j = x.lower().find("default control")
        print(f"   method note line {i}: ...{x[max(0, j - 60): j + 330]}...")

# every download in site/public/findings: lines that name a held grid (counts only)
print("   site/public/findings, every text file: data rows and header lines that name a held grid (this script's word list), counts only")
for f in sorted(glob.glob(ROOT + "/site/public/findings/*")):
    if not re.search(r"\.(csv|py|do|json|txt)$", f):
        continue
    try:
        ll = open(f, encoding="utf-8").read().splitlines()
    except UnicodeDecodeError:
        continue
    hits = collections.Counter()
    for x in ll:
        for w in {w.lower() for w in HELD_WORD.findall(x)} | ({"new york"} if re.search(r"New York|N\.Y\.C", x) else set()) | ({"new england"} if "New England" in x else set()):
            hits[("header:" if x.startswith("#") else "row:") + w] += 1
    if hits:
        print(f"      {os.path.basename(f)}: lines {len(ll)}; {dict(sorted(hits.items()))}")

# ---------------------------------------------------------------------------------------------------------------------
head("C. Place 2: the gallery, docs/analysis/gallery, by iso= value")
for base in ("docs/analysis/gallery", "site/public/analysis-files/gallery"):
    # os.walk, not glob: a watch line's chart is named ".json" (no parameter), which glob's * does not match
    files = [os.path.join(d, f).replace("\\", "/") for d, _, fs in os.walk(ROOT + "/" + base) for f in fs
             if f.endswith(".json") and os.path.basename(d) != "gallery"]
    by_name, by_param = collections.Counter(), collections.Counter()
    per_t = collections.defaultdict(collections.Counter)
    for f in files:
        mm = re.search(r"iso=([a-z0-9]+)", os.path.basename(f))
        by_name[mm.group(1) if mm else "(no iso= in the name)"] += 1
        try:
            o = json.load(open(f, encoding="utf-8"))
            iso = str((o.get("params") or {}).get("iso", "(no iso param)")).lower()
        except Exception as exc:   # noqa: BLE001
            iso = "unreadable: " + type(exc).__name__
        by_param[iso] += 1
        per_t[f.split("/")[-2]][iso] += 1
    print(base, "| chart files", len(files))
    print("   by iso= in the file name:", dict(sorted(by_name.items())))
    print("   by the file's own params.iso:", dict(sorted(by_param.items())))
    if base.startswith("docs"):
        for t in sorted(per_t):
            if any(k in ("nyiso", "isone", "miso", "spp", "pjm") for k in per_t[t]) or HELD_WORD.search(t):
                print(f"      {t}: {dict(sorted(per_t[t].items()))}")
print("   the audit's count on 26 November: nyiso 88, isone 54, miso 48, spp 12")
idx = json.loads(text("docs/analysis/gallery/index.json"))
print("   gallery/index.json computed_at", idx.get("computed_at"), "| templates", len(idx["templates"]))
st = collections.Counter()
for t in idx["templates"]:
    for k, c in t["combos"].items():
        iso = str((c.get("params") or {}).get("iso", "-")).lower()
        if iso in ("nyiso", "isone", "miso", "spp", "pjm"):
            why = "file" if c.get("file") else ("held" if str(c.get("reason", "")).startswith("held") else "no file, other reason")
            st[(iso, why)] += 1
print("   index.json combos of nyiso, isone, miso, spp, pjm by state:", dict(sorted(st.items())))
print("   templates in index.json named for a held grid:", [t["template"] for t in idx["templates"] if HELD_WORD.search(t["template"].replace("_", " "))])
for t in ("watch_nyiso_reg", "watch_spp_regup", "watch_curtailment_spp"):
    d = f"{ROOT}/docs/analysis/gallery/{t}"
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        o = json.load(open(d + "/" + f, encoding="utf-8"))
        ser = (o.get("option") or {}).get("series") or []
        npts = sum(len(s.get("data") or []) for s in ser if isinstance(s, dict))
        print(f"   docs/analysis/gallery/{t}/{f}: computed_at {o.get('computed_at')}; tables named in its source line: "
              f"{sorted(set(re.findall(r'[a-z0-9]+_[a-z0-9_]+', str(o.get('source_line', '')))))[:4]}; plotted points {npts}; "
              f"in index.json: {any(x['template'] == t for x in idx['templates'])}; same file in site/public/analysis-files: "
              f"{os.path.exists(ROOT + '/site/public/analysis-files/gallery/' + t + '/' + f)}")
runpy = text("warehouse/analysis/run.py")
print("   run.py reads license_status:", "import license_status as lstat" in runpy, "| gallery() skips params iso in held_isos():", 'if str(params.get("iso", "")).lower() in held_isos():' in runpy,
      "| removes the old file:", "os.remove(old)" in runpy)

# ---------------------------------------------------------------------------------------------------------------------
head("D. Place 3: the weekly results, docs/analysis/2026-W*/results.json")
watch_src = text("warehouse/analysis/watch.py")
names = re.findall(r'dict\(name="(watch_[a-z0-9_]+)"', watch_src)
print("watch.py: lines written in WATCH:", len(names), "| watch_nyiso_reg in the list as written:", "watch_nyiso_reg" in names, "| watch_spp_regup:", "watch_spp_regup" in names)
print("   HELD_WATCH rule in the file:", re.search(r"^HELD_WATCH = .*$", watch_src, re.M).group(0)[:150])
print("   WATCH is cut to the lines not in HELD_WATCH:", "WATCH = [s for s in WATCH if s not in HELD_WATCH]" in watch_src)
# the lines the rule removes, worked from the file's text (entity prefix in the held set and 'price' in the table name)
blocks = re.findall(r'dict\(name="(watch_[a-z0-9_]+)".*?table="([a-z0-9_]+)".*?entity="([^"]+)"', watch_src, re.S)
removed = [n for n, t, e in blocks if e.split(":", 1)[0] in WATCH_HELD and "price" in t]
kept_held = [(n, t, e) for n, t, e in blocks if (e.split(":", 1)[0] in (WATCH_HELD | BLOCKED) or HELD_WORD.search(e.replace(":", " ").replace("_", " "))) and n not in removed]
print("   lines the rule removes (worked here from the text):", removed)
print("   lines kept whose entity names a held, paused or blocked grid (name, table, entity):", kept_held)
for wk in sorted(glob.glob(ROOT + "/docs/analysis/2026-W*")):
    w = os.path.basename(wk)
    rp = wk + "/results.json"
    if not os.path.exists(rp):
        print(w, "no results.json")
        continue
    o = json.load(open(rp, encoding="utf-8"))
    res = o.get("results", [])
    flagged = []
    for r in res:
        iso = str((r.get("params") or {}).get("iso", "")).lower()
        fields = {"template": r.get("template", ""), "title": r.get("title", ""), "label": (r.get("headline") or {}).get("label", ""),
                  "tables": " ".join(r.get("tables") or []), "source_line": r.get("source_line", "")}
        why = [k for k, v in fields.items() if HELD_WORD.search(str(v).replace("_", " "))]
        if iso in ("nyiso", "isone", "miso", "spp"):
            why.append("params.iso=" + iso)
        if why:
            flagged.append((r.get("template"), "value present" if (r.get("headline") or {}).get("value") is not None else "no value", ",".join(why)))
    sk = [s.get("template") if isinstance(s, dict) else s for s in o.get("skipped", [])]
    cw = json.load(open(wk + "/chart_of_the_week.json", encoding="utf-8")) if os.path.exists(wk + "/chart_of_the_week.json") else {}
    print(f"{w}: computed_at {o.get('computed_at')}; results {len(res)}; picked {o.get('picked')}; "
          f"watch_nyiso_reg in results: {any(r.get('template') == 'watch_nyiso_reg' for r in res)}; watch_spp_regup: {any(r.get('template') == 'watch_spp_regup' for r in res)}; "
          f"skipped {len(sk)} (held names among them: {[s for s in sk if s and HELD_WORD.search(str(s).replace('_', ' '))]})")
    for f in flagged:
        print("     names a held grid:", f)
    am = [a.get("template") for a in cw.get("also_moved", []) if HELD_WORD.search((str(a.get("template")) + " " + str(a.get("title"))).replace("_", " "))]
    print(f"     chart_of_the_week.json: template {cw.get('template')}; names a held grid in its own words: "
          f"{bool(HELD_WORD.search((str(cw.get('template')) + ' ' + str(cw.get('title')) + ' ' + str(cw.get('finding'))).replace('_', ' ')))}; also_moved naming one: {am}")
    raw = open(rp, encoding="utf-8").read()
    print(f"     whole file, occurrences of each word: {dict(sorted(collections.Counter(x.lower() for x in HELD_WORD.findall(raw.replace('_', ' '))).items()))}")
    # where in each result the words sit: the path of every string that names one (list indices dropped), no value printed
    where = collections.Counter()

    def walk(o, path, tpl):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, path + "." + k, tpl)
        elif isinstance(o, list):
            for v in o:
                walk(v, path + "[]", tpl)
        elif isinstance(o, str):
            for wd in {x.lower() for x in HELD_WORD.findall(o.replace("_", " "))}:
                where[(tpl, path, wd)] += 1

    for r in res:
        walk({k: v for k, v in r.items() if k != "template"}, "", r.get("template"))
    for (tpl, path, wd), n in sorted(where.items()):
        print(f"       {tpl} {path} names {wd}: {n} string(s)")
    # a frame row (the numbers behind a chart) whose node, table or stat names a held grid
    fr = collections.Counter()
    for r in res:
        for row in r.get("frame") or []:
            if isinstance(row, dict) and any(isinstance(v, str) and HELD_WORD.search(v.replace("_", " ")) for v in row.values()):
                fr[r.get("template")] += 1
    print(f"     frame rows naming a held grid, by template: {dict(fr)}")
hist = text("docs/analysis/history.csv").splitlines()
hh = collections.Counter()
for x in hist:
    for t in ("watch_nyiso_reg", "watch_spp_regup", "watch_curtailment_spp"):
        if t in x:
            hh[t] += 1
print("docs/analysis/history.csv: lines", len(hist), "| lines naming:", dict(hh), "| lines with iso=nyiso, isone, miso, spp:",
      {g: sum(1 for x in hist if re.search(r"iso=" + g + r"\b", x) or re.search(r"\b" + g + r"\b", x)) for g in ("nyiso", "isone", "miso", "spp")})
bc = text("site/scripts/build-content.mjs")
print("build-content.mjs: copies docs/analysis whole to public/analysis-files (cpSync with a filter on .png, .json, .txt only):",
      "fs.cpSync(analysisDir, publicAnalysis" in bc and r"/\.(png|json|txt)$/.test(src)" in bc,
      "| names a held grid or license_status near that step:", bool(re.search(r"license_status|held", bc[bc.find("const analysisDir"): bc.find("const digestCharts")], re.I)))

# ---------------------------------------------------------------------------------------------------------------------
head("E. Place 4: the deep hunt's drafts 8 and 9")
for region in ("rp_can_ny", "rn_ne", "nyiso", "nyiso:N.Y.C.", "isone_x", "spp:SPPSOUTH_HUB", "NYIS", "ISNE", "SWPP"):
    g = grid_of(region)
    print(f"   grid_of({region!r}) = {g!r}; in blocked_grids(): {g in BLOCKED}")
bsrc = text("warehouse/analysis/findings/deep/builder.py")
print("   builder.run still decides by hunt.grid_of(region) in blocked:", "if hunt.grid_of(region) in blocked:" in bsrc)
for i, x in enumerate(note, 1):
    if "rp_can_ny" in x or "whoever published the rows" in x:
        print(f"   method note line {i}: {x[:520]}")
for f in sorted(glob.glob(ROOT + "/docs/findings/trade/*rp-can-ny.md") + glob.glob(ROOT + "/docs/findings/trade/*rn-ne.md")):
    print("   draft file on disk:", os.path.relpath(f, ROOT).replace("\\", "/"))
sl = text("docs/reviews/findings-shortlist-2026-11-19.md").splitlines()
for x in sl:
    if re.search(r"rp-can-ny|rn-ne|Canada to New York|New England", x) and x.startswith("|"):
        cells = [c.strip() for c in x.strip("|").split("|")]
        print("   shortlist row:", cells[0], "|", re.sub(r"\d[\d,.]*", "N", " | ".join(cells[1:3]))[:200])

# ---------------------------------------------------------------------------------------------------------------------
head("F. Place 5: the scanner and the daily chart")
sc = text("warehouse/analysis/findings/findings_scanner.py")
a = sc.find("def public_time_tables(")
b = sc.find("\n# -----", a)
body = sc[a:b]
print("   public_time_tables body: lines", body.count("\n"), "| names license_status:", "license_status" in body, "| names HELD or held:", bool(re.search(r"HELD|held", body)),
      "| its one license test:", 'if r.get("license") != "public":' in body)
print("   findings_scanner.py anywhere names license_status:", "license_status" in sc, "| names daily_chart.HELD or blocked_grids:", bool(re.search(r"daily_chart\.HELD|blocked_grids|held_grid", sc)))
print("   daily_chart.HELD today:", DC_HELD, "| daily_chart.public_tables subtracts license_status 'license needed' tables:",
      'if r.get("status") == "license needed"}' in dc and "not in HELD} - held" in dc, "| held_series() tests the entity prefix against HELD only:",
      'return str(entity).split(":")[0].lower() in HELD' in dc)
pub = {r["table"] for r in cov if r.get("license") == "public"}
both = sorted(pub & needed_t)
print(f"   coverage.csv public tables: {len(pub)}; of them 'license needed' today in license_status.csv: {len(both)}")
print("   of those, named for one grid:", [t for t in both if re.match(r"(nyiso|isone|miso|spp|pjm)_", t)])
print("   nyiso_rtm_zone_prices: coverage license", next((r.get("license") for r in cov if r["table"] == "nyiso_rtm_zone_prices"), "not in coverage"),
      "| in license_status needed:", "nyiso_rtm_zone_prices" in needed_t)
yml = text("warehouse/config/scanner.yaml")
print("   scanner.yaml: lines naming nyiso, isone, miso, spp (counts):", {g: sum(1 for x in yml.splitlines() if re.search(g, x, re.I) and not x.lstrip().startswith("#")) for g in ("nyiso", "isone", "miso", "spp")},
      "| has exclude_tables:", "exclude_tables" in yml)
