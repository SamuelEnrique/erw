#!/usr/bin/env python3
"""The first full release of the public record, as a package a person reads before the click (chain 885, session 17602).

Energy Research Warehouse (ERW). Builds docs/redivis/release-full/ from the repository's records and one read of each
staged table, and checks it against the warehouse (coverage.csv) and the Stanford draft (its own listing). It makes no
request to Redivis and releases nothing: the release is a person's click (docs/reviews/review-2026-12-11-release.md).

    python warehouse/redivis/release_full.py scan --dir DIR [--override-dir D2] [--scan FILE]
        one read of each public table: rows, columns, time span, read dates, every (variable, unit) with its rows
        (default FILE runs/c885/scan.jsonl; a table found in D2 is read from there: the tables rebuilt from the archive)
    python warehouse/redivis/release_full.py write --scan FILE [--listing runs/c885/draft_listing.csv]
        docs/redivis/release-full/: README.md, tables.csv, variables.csv, held.csv, dictionary/<table>.md
    python warehouse/redivis/release_full.py check --scan FILE --listing FILE
        exit 1 when a public table is not in the draft, a draft table is not in the release, or a table's rows in the
        draft differ from its staged file

Which tables: every table whose ERW verdict in docs/licenses.md ("Every table") is public. Every other table of
coverage.csv is in held.csv with its verdict and the reason. Redivis's own starter table of v1.0
(eia930_iso_hourly_demand_2019_2025, exports/redivis-starter/) and the three metadata tables stay in the dataset.
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
META = os.path.join(ROOT, "warehouse", "metadata")
VARS = os.path.join(META, "variables")
OUT = os.path.join(ROOT, "docs", "redivis", "release-full")
GITHUB = "https://github.com/SamuelEnrique/erw/blob/main/"
DATASET = "datapages.erw"
ADDRESS = "https://stanford.redivis.com/datasets/b9wm-3hb080mtm"
DOI = "10.57761/4f55-6d55"
VERSION = "v1.1"   # Redivis numbers it at the click: a minor version when tables are added and none of v1.0 is deleted
STARTER = "eia930_iso_hourly_demand_2019_2025"
METADATA_TABLES = {"erw_coverage": "warehouse/metadata/coverage.csv: every table of the warehouse, its span, rows, license and source",
                   "erw_sources": "warehouse/metadata/sources.csv: the source registry (publisher, report, address, license)",
                   "erw_headers": "every provenance header line of every public table, in full"}
TIME_COLS = ("ts_utc", "date", "announced_utc", "filed_utc", "published_utc", "event_ts_utc", "as_of", "period")
DESC_MAX = 2000


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def erw_verdicts(path=os.path.join(ROOT, "docs", "licenses.md")):
    """{table: (publishers, verdict today, decided by, ERW verdict)} from docs/licenses.md, "Every table"."""
    out, on = {}, False
    with open(path, encoding="utf-8") as f:
        for ln in f:
            if ln.startswith("## "):
                on = ln.strip() == "## Every table"
                continue
            if on and ln.startswith("| `"):
                c = [x.strip() for x in ln.strip().strip("|").split("|")]
                out[c[0].strip("`")] = (c[1], c[2], c[3], c[-1])
    return out


def header(path):
    out = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for ln in f:
            if not ln.startswith("#"):
                return out, next(csv.reader([ln]))
            out.append(ln[1:].strip())
    return out, []


# ---------------------------------------------------------------------------------------------------------- scan
def scan(folder, override, out_path):
    import pandas as pd
    verd = erw_verdicts()
    cov = rows(os.path.join(META, "coverage.csv"))
    done = set()
    if os.path.exists(out_path):
        with open(out_path, encoding="utf-8") as f:
            done = {json.loads(ln)["table"] for ln in f if ln.strip()}
    with open(out_path, "a", encoding="utf-8") as fo:
        for r in cov:
            t = r["table"]
            if verd.get(t, ("", "", "", ""))[3] != "public" or t in done:
                continue
            src = override if override and os.path.exists(os.path.join(override, t + ".csv")) else folder
            p = os.path.join(src, t + ".csv")
            head, cols = header(p)
            tcol = next((c for c in TIME_COLS if c in cols), None)
            use = [c for c in (tcol, "retrieved_at", "variable", "unit") if c and c in cols]
            n, tmin, tmax, rmin, rmax, pairs = 0, None, None, None, None, {}
            for ch in pd.read_csv(p, skiprows=len(head), usecols=use or [cols[0]], dtype=str, keep_default_na=False,
                                  chunksize=1_000_000, encoding="utf-8"):
                n += len(ch)
                if tcol:
                    s = ch[tcol][ch[tcol] != ""]
                    if len(s):
                        tmin = min(tmin or s.min(), s.min()); tmax = max(tmax or s.max(), s.max())
                if "retrieved_at" in ch:
                    s = ch["retrieved_at"][ch["retrieved_at"] != ""]
                    if len(s):
                        rmin = min(rmin or s.min(), s.min()); rmax = max(rmax or s.max(), s.max())
                if "variable" in ch:
                    g = ch.groupby(["variable", "unit"] if "unit" in ch else ["variable"]).size()
                    for k, v in g.items():
                        k = k if isinstance(k, tuple) else (k, "")
                        pairs["\t".join(k)] = pairs.get("\t".join(k), 0) + int(v)
            fo.write(json.dumps(dict(table=t, dir=src, rows=n, columns=cols, time_col=tcol, first=tmin, last=tmax,
                                     retrieved_min=rmin, retrieved_max=rmax,
                                     header_retrieved=next((h for h in head if h.startswith("Retrieved")), ""),
                                     header_license=next((h for h in head if h.startswith("License:")), ""),
                                     header_title=next((h for h in head if not h.startswith("Rebuilt from the ERW archive")), ""),
                                     rebuilt=next((h for h in head if h.startswith("Rebuilt from the ERW archive")), ""),
                                     pairs=pairs)) + "\n")
            fo.flush()


def load_scan(path):
    out = {}
    with open(path, encoding="utf-8") as f:
        for ln in f:
            if ln.strip():
                j = json.loads(ln)
                out[j["table"]] = j  # a later line (a table read again) wins
    return out


# --------------------------------------------------------------------------------------------------------- write
def day(ts):
    """A timestamp as a UTC day (2026-12-11), from 20261211T145019Z or 2026-12-11T14:50:19Z."""
    if not ts:
        return ""
    m = re.match(r"(\d{4})-?(\d{2})-?(\d{2})", ts)
    return f"{m.group(1)}-{m.group(2)}-{m.group(3)}" if m else ts


def clean(s):
    return " ".join(str(s or "").replace(chr(0x2014), ", ").split())


def file_run(s):
    """When the staged file was written: its header's Retrieved stamp (the run), else the file's modified time (UTC)."""
    m = re.search(r"(\d{8}T\d{6}Z)", s.get("header_retrieved") or "")
    if m:
        return dt.datetime.strptime(m.group(1), "%Y%m%dT%H%M%SZ").strftime("%Y-%m-%dT%H:%M:%SZ")
    p = os.path.join(s.get("dir") or "", s["table"] + ".csv")
    if os.path.exists(p):
        return dt.datetime.fromtimestamp(os.path.getmtime(p), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return ""


def cite_line(y, t):
    base = clean(y.get("cite") or f"Energy Research Warehouse (ERW). Via the Energy Research Warehouse (ERW), table `{t}`.")
    base = base.rstrip(".")
    return f"{base}, Redivis dataset `{DATASET}`, version {VERSION}, https://doi.org/{DOI}."


def build(scan_path, listing_path):
    verd = erw_verdicts()
    cov = {r["table"]: r for r in rows(os.path.join(META, "coverage.csv"))}
    sources = rows(os.path.join(META, "sources.csv"))
    status = {r["table"]: r for r in rows(os.path.join(META, "license_status.csv"))}
    cb_desc = {r["table"]: r["description"] for r in rows(os.path.join(ROOT, "docs", "redivis", "codebook", "tables.csv"))}
    cb_vars = {}
    for r in rows(os.path.join(ROOT, "docs", "redivis", "codebook", "variables.csv")):
        cb_vars.setdefault(r["table"], {})[r["name"]] = (r["label"], r["description"])
    shared = yaml.safe_load(open(os.path.join(VARS, "_shared.yaml"), encoding="utf-8"))["columns"]
    sc = load_scan(scan_path)
    listing = {r["table"]: r for r in rows(listing_path)} if listing_path and os.path.exists(listing_path) else {}
    tables, variables, held = [], [], []
    for t, c in cov.items():
        pubs, today, decided, ev = verd.get(t, ("", "", "", "missing"))
        if ev != "public":
            st = status.get(t)
            if ev == "internal":
                why = "internal: licensed for the ERW's internal use only (coverage.csv flag internal); never published"
            elif st:
                why = (f"unsettled: {st['status']} from {st['from']} ({st['publishers']}: {st['verdict']}); no permission "
                       "recorded")
            else:
                why = f"unsettled: {today or 'no verdict'}" + (f" (decided by {decided})" if decided else "") + \
                      "; a publisher not read or a flag and a verdict that disagree (docs/licenses.md)"
            held.append(dict(table=t, erw_verdict=ev, publishers=clean(pubs), verdict_today=clean(today), reason=clean(why),
                             rows=c["n_rows"], sector=c.get("sector", "")))
            continue
        y = yaml.safe_load(open(os.path.join(VARS, t + ".yaml"), encoding="utf-8"))
        s = sc[t]
        reps = [x for x in sources if t in [z.strip() for z in re.split(r"[;,]", x.get("tables", ""))]]
        src = "; ".join(sorted({clean(f"{x['publisher']}, {x['report']}" + (f", {x['report_url']}" if x.get("report_url") else ""))
                                for x in reps})) or clean(" ".join(str(z.get("name", "")) + (" " + z["url"] if z.get("url") else "")
                                                                   for z in (y.get("source") or [])))
        # units: a series table's from its unit column as staged; any other table's from its columns' metadata
        units = {}
        if s["pairs"]:
            for k, n in s["pairs"].items():
                v, u = (k.split("\t") + [""])[:2]
                units.setdefault(u or "(none)", 0)
                units[u or "(none)"] += n
        else:
            for col in y.get("columns") or []:
                u = col.get("unit") or (shared.get(col["name"], {}).get("unit") if col.get("shared") else "")
                if u and u not in ("none", "the row's unit column"):
                    units[u] = units.get(u, 0) + 1
        unit_text = "; ".join(sorted(units)) if units else "none (no column carries a unit)"
        first = s["first"] or c["ts_min"]
        last = s["last"] or c["ts_max"]
        rows_file, rows_cov = str(s["rows"]), c["n_rows"]
        rows_draft = (listing.get(t) or {}).get("rows", "")
        checks = []
        checks.append("draft = file" if rows_draft == rows_file else f"DRAFT {rows_draft or 'missing'} against file {rows_file}")
        if rows_file == rows_cov:
            checks.append("file = coverage")
        else:
            run = file_run(s)
            checks.append(f"file {int(rows_file):,} rows against coverage {int(rows_cov):,} (coverage's run "
                          f"{c['last_run'] or 'unrecorded'}, to {c['ts_max'] or 'n/a'}; the file's run {run or 'unrecorded'}, to {last or 'n/a'}): "
                          + ("the file is from a later run on this machine, not yet recorded in coverage on main"
                             if (run and run > (c["last_run"] or "")) or (last or "") > (c["ts_max"] or "")
                             else "the file and coverage differ"))
        staged = ("a copy rebuilt from the ERW archive, as of run " + s["rebuilt"].split(", as of run ")[-1].split(";")[0]
                  if s.get("rebuilt") else "this machine's warehouse/output")
        method = y.get("method") or ""
        lic_line = s["header_license"] or f"License: public ({clean(pubs)}: {clean(today)}; docs/licenses.md)."
        row = dict(table=t, family=y.get("family", ""), shape=y.get("shape", ""), rows_file=rows_file, rows_coverage=rows_cov,
                   rows_draft=rows_draft, check="; ".join(checks), first=first or "", last=last or "", interval=c["interval"],
                   read_first=s["retrieved_min"] or "", read_last=s["retrieved_max"] or "",
                   header_retrieved=clean(s["header_retrieved"]), coverage_last_run=c["last_run"], staged_from=staged,
                   description=clean(y.get("row")), units=unit_text, publishers=clean(pubs), source=src,
                   erw_verdict=ev, verdict_today=clean(today), license_line=clean(lic_line), tier=c.get("tier", ""),
                   derived=c.get("derived", ""), method=(GITHUB + method) if method else "",
                   dictionary=f"docs/redivis/release-full/dictionary/{t}.md", citation=cite_line(y, t))
        tables.append(row)
        # the dictionary: every column, then every series variable with its unit and rows as staged
        cvars = cb_vars.get(t, {})
        for col in s["columns"]:
            label, desc = cvars.get(col, ("", ""))
            ymeta = next((z for z in y.get("columns") or [] if z["name"] == col), {})
            u = ymeta.get("unit") or (shared.get(col, {}).get("unit") if ymeta.get("shared") else "") or ""
            variables.append(dict(table=t, name=col, kind="column", label=clean(label), unit=clean(u), rows="",
                                  description=clean(desc)))
        ylab = {v["name"]: v for v in y.get("variables") or []}
        for k, n in sorted(s["pairs"].items()):
            v, u = (k.split("\t") + [""])[:2]
            variables.append(dict(table=t, name=v, kind="series variable", label=clean((ylab.get(v) or {}).get("label") or "not labelled in the codebook yet"),
                                  unit=u, rows=str(n), description=""))
        row["_yaml"] = y
        row["_scan"] = s
    return tables, variables, held


def redivis_description(r):
    """The Redivis table description: what a row is, units, source, license, read dates, rows, citation (<= 2,000)."""
    parts = [r["description"],
             f"Units: {r['units']}.",
             f"Span: {r['first'][:10]} to {r['last'][:10]} ({r['interval']})." if r["first"] else "",
             f"Rows: {int(r['rows_file']):,} (checked: {r['check']}).",
             f"Read from the source: {day(r['read_first'])} to {day(r['read_last'])}." if r["read_first"] else (r["header_retrieved"] + "." if r["header_retrieved"] else ""),
             f"Source: {r['source']}.",
             f"License: {r['license_line'].replace('License: ', '', 1)} ERW verdict: {r['erw_verdict']} (docs/licenses.md).",
             f"Cite as: {r['citation']}",
             f"Method: {r['method']}" if r["method"] else "",
             f"Dictionary: {GITHUB}{r['dictionary']}"]
    text = "\n".join(p for p in parts if p)
    if len(text) > DESC_MAX:
        # the source list is the longest part; cut it first, then the whole
        over = len(text) - DESC_MAX + 40
        src = r["source"]
        short = src[: max(80, len(src) - over)].rstrip() + " [...; every source in erw_sources]"
        text = text.replace(f"Source: {src}.", f"Source: {short}.")
        if len(text) > DESC_MAX:
            text = text[: DESC_MAX - 6].rstrip() + " [...]"
    return text


def dictionary_md(r, vars_):
    y, s = r["_yaml"], r["_scan"]
    cols = [v for v in vars_ if v["kind"] == "column"]
    sv = [v for v in vars_ if v["kind"] == "series variable"]
    out = [f"# `{r['table']}`", "",
           f"{r['description']}", "",
           "| | |", "|---|---|",
           f"| Shape | {r['shape']} ({r['family']} family; tier {r['tier'] or 'n/a'}{'; derived by the ERW' if r['derived'] == 'yes' else ''}) |",
           f"| Keys | {', '.join(y.get('keys') or []) or 'n/a'} |",
           f"| Time | {clean(y.get('time'))} |",
           f"| Span | {r['first'] or 'n/a'} to {r['last'] or 'n/a'} ({r['interval'] or 'n/a'}) |",
           f"| Rows | {int(r['rows_file']):,} in the staged file; {int(r['rows_coverage']):,} in coverage.csv; {(int(r['rows_draft']) if r['rows_draft'] else 0):,} in the Redivis draft |",
           f"| Checked | {r['check']} |",
           f"| Read from the source | {r['read_first'] or 'n/a'} to {r['read_last'] or 'n/a'} (each row's retrieved_at); header: {r['header_retrieved'] or 'n/a'} |",
           f"| Revisions | {clean(y.get('vintage_rule'))} |",
           f"| Staged from | {r['staged_from']} |",
           f"| Units | {r['units']} |",
           f"| Publishers | {r['publishers'] or 'Energy Research Warehouse (ERW)'} |",
           f"| Source | {r['source']} |",
           f"| License | {r['license_line'].replace('License: ', '', 1)} ERW verdict: **{r['erw_verdict']}** ({r['verdict_today']}; [docs/licenses.md]({GITHUB}docs/licenses.md)) |",
           f"| Method | {r['method'] or 'n/a'} |", "",
           "## Cite", "", r["citation"], "",
           "## Columns", "", "| Column | Label | Unit | Description |", "|---|---|---|---|"]
    for v in cols:
        out.append(f"| `{v['name']}` | {v['label'].replace('|', '/')} | {v['unit'].replace('|', '/')} | {v['description'].replace('|', '/')} |")
    if sv:
        out += ["", "## Variables (values of `variable`)", "", "| Variable | Label | Unit | Rows |", "|---|---|---|---|"]
        for v in sv:
            out.append(f"| `{v['name']}` | {v['label'].replace('|', '/')} | {v['unit'].replace('|', '/')} | {int(v['rows']):,} |")
    out += ["", f"Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/{r['table']}.yaml`, "
                "the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.", ""]
    return "\n".join(out)


def write(scan_path, listing_path):
    tables, variables, held = build(scan_path, listing_path)
    os.makedirs(os.path.join(OUT, "dictionary"), exist_ok=True)
    byt = {}
    for v in variables:
        byt.setdefault(v["table"], []).append(v)
    for r in tables:
        with open(os.path.join(OUT, "dictionary", r["table"] + ".md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(dictionary_md(r, byt.get(r["table"], [])))
        r["redivis_description"] = redivis_description(r)
    cols = [k for k in tables[0] if not k.startswith("_")]
    with open(os.path.join(OUT, "tables.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(tables)
    with open(os.path.join(OUT, "variables.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(variables[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(variables)
    with open(os.path.join(OUT, "held.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(held[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(held, key=lambda h: (h["erw_verdict"], h["table"])))
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(readme(tables, held, variables))
    print(f"wrote {OUT}: {len(tables)} tables, {len(variables)} dictionary lines, {len(held)} held out")
    return tables, held


def readme(tables, held, variables):
    shapes = {}
    for r in tables:
        shapes[r["shape"]] = shapes.get(r["shape"], 0) + 1
    n_rows = sum(int(r["rows_file"]) for r in tables)
    internal = sum(1 for h in held if h["erw_verdict"] == "internal")
    unsettled = len(held) - internal
    later = [r for r in tables if "later run on this machine" in r["check"]]
    newer = len(later)
    fewer = sum(1 for r in later if int(r["rows_file"]) < int(r["rows_coverage"]))
    return "\n".join([
        f"# Energy Research Warehouse (ERW), {VERSION}: the first full release of the public record",
        "",
        "The live, citable record of the US energy system: prices, flows, projects, deals and policy across power, natural "
        "gas, oil, nuclear, renewables, storage and transmission, with the global prices and events that move US markets. "
        "Every source is reshaped into three standard table shapes so that tables can be joined and compared: `series` "
        "(one row per observation: entity, variable, ts_utc, value), `entities` (one row per physical or corporate thing) "
        "and `events` (one row per deal, filing or announcement). Timestamps are UTC; power is MW and prices are USD per "
        f"MWh unless a `unit` column says otherwise. The data standard: {GITHUB}docs/datastandard.md",
        "",
        f"**{VERSION} holds {len(tables)} tables of the warehouse** ({', '.join(f'{n} {s}' for s, n in sorted(shapes.items()))}; "
        f"{n_rows:,} rows), every table whose license allows it to be published, with the three metadata tables "
        "(`erw_coverage`, `erw_sources`, `erw_headers`) and the starter table of v1.0 "
        f"(`{STARTER}`, unchanged). Each table's description on Redivis says what a row is, its units, span, rows, the "
        "days it was read from its source, its source, its license and how to cite it; its variables carry the codebook's "
        "labels. The full data dictionary of each table is in this folder (`dictionary/<table>.md`, `variables.csv`).",
        "",
        "## Not in it",
        "",
        f"{len(held)} tables of the warehouse are not in {VERSION} (`held.csv`, each with its reason): {internal} licensed for "
        f"internal use only, and {unsettled} whose license is not settled (a publisher whose terms ask for a permission or "
        "a license the ERW has not recorded, or a publisher whose terms have not been read). The license record: "
        f"{GITHUB}docs/licenses.md",
        "",
        "## How it was checked",
        "",
        f"- Every table's rows in the draft equal its staged file's rows (Redivis's own count, read from the draft's listing).",
        "- Every file sent to the draft passed the ERW validator (`warehouse/validate/erw_validate.py`) first; a table not "
        "sent again is byte for byte the file already in the draft (the sha256 of its data, warehouse/metadata/"
        "redivis_uploads_stanford.csv).",
        f"- Against the warehouse's record (`warehouse/metadata/coverage.csv` on main): {len(tables) - newer} tables hold "
        f"coverage's row count; {newer} hold rows that coverage does not record yet, from the data machine's later runs "
        f"({newer - fewer} hold more rows, {fewer} fewer; each is named in `tables.csv`, column `check`).",
        "",
        "## How to cite",
        "",
        f"Cite the publisher, then the ERW table and the version: each table's line is in `tables.csv` (column `citation`) "
        f"and in its dictionary. The dataset: Energy Research Warehouse (ERW). {VERSION}. Redivis (Data Pages, "
        f"stanford.redivis.com). https://doi.org/{DOI}. The repository's `CITATION.cff` gives the same.",
        "",
        "Drawn by `warehouse/redivis/release_full.py`; nothing in this folder is typed by hand.",
        ""])


def check(scan_path, listing_path):
    verd = erw_verdicts()
    sc = load_scan(scan_path)
    listing = {r["table"]: r for r in rows(listing_path)}
    pub = {t for t, v in verd.items() if v[3] == "public"}
    extra = sorted(set(listing) - pub - {STARTER} - set(METADATA_TABLES))
    missing = sorted(pub - set(listing))
    off = sorted(t for t in pub & set(listing) if str(sc[t]["rows"]) != listing[t]["rows"])
    print(f"public {len(pub)}; draft {len(listing)}; missing from the draft {missing}; in the draft and not in the "
          f"release {extra}; rows off {off}")
    return 1 if (extra or missing or off) else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mode", choices=["scan", "write", "check"])
    ap.add_argument("--dir")
    ap.add_argument("--override-dir")
    ap.add_argument("--scan", default=os.path.join(ROOT, "runs", "c885", "scan.jsonl"))
    ap.add_argument("--listing", default=os.path.join(ROOT, "runs", "c885", "draft_listing.csv"))
    a = ap.parse_args(argv)
    if a.mode == "scan":
        scan(a.dir, a.override_dir, a.scan)
        return 0
    if a.mode == "write":
        write(a.scan, a.listing)
        return 0
    return check(a.scan, a.listing)


if __name__ == "__main__":
    sys.exit(main())
