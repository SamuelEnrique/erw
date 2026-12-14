"""Chain 905, part D: down the ranked list of niches with no model call and no request but the warehouse's own tables
(an outside series, EIA's, is read from its API as a run reads it). For each niche of warehouse/thesis/fit.py:
  README.md      the fit check's verdict: its question, the series a run can draw, what does not fit and why, what is
                 held nearest, and for a refused niche the refusal a run prints;
  chart_N.csv    each drawable series' values, as a run draws them (series.pull: yearly rows only, whole months, ended
                 years, no projection);
  chart_N.svg    the chart drawn from those values, plain;
  chart_N.py     a Python file that reproduces chart_N.csv from the table (or the API) alone, with no ERW code;
  chart_N.do     a Stata file that does the same from the table (for an API series, from chart_N.csv).
A cleared report's charts are written the same way by --state STATE.json (its drawn trends).

Usage:
  python runs/c905/ready.py --in-dir C:/Users/Shared/Documents/erw/warehouse/output --out docs/state/c905/ready
  python runs/c905/ready.py --in-dir ... --state runs/c905/state/X.json --out docs/state/c905/cleared/X
"""
import argparse
import csv
import datetime as dt
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
import fit as ft  # noqa: E402

sr = ft.sr
TABLE_DIR, DAY = "", ""


def svg(title, unit, pts, source):
    W, H, L, R, T, B = 720, 360, 70, 20, 50, 60
    vals = [v for _, v in pts if v is not None]
    lo, hi = min(vals), max(vals)
    lo = min(lo, 0) if lo >= 0 else lo
    span = (hi - lo) or 1.0
    n = len(pts)
    def x(i):
        return L + (W - L - R) * (i / max(1, n - 1))
    def y(v):
        return T + (H - T - B) * (1 - (v - lo) / span)
    path = " ".join(f"{'M' if i == 0 else 'L'}{x(i):.1f},{y(v):.1f}" for i, (_, v) in enumerate(pts) if v is not None)
    def fmt(v):
        return f"{v:,.0f}" if abs(v) >= 100 else f"{v:,.2f}"
    e = html.escape
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial, sans-serif">\n'
            f'<rect width="{W}" height="{H}" fill="#ffffff"/>\n'
            f'<text x="{L}" y="24" font-size="15" fill="#111">{e(title)}</text>\n'
            f'<text x="{L}" y="42" font-size="12" fill="#555">{e(unit)}</text>\n'
            f'<line x1="{L}" y1="{y(lo):.1f}" x2="{W - R}" y2="{y(lo):.1f}" stroke="#999"/>\n'
            f'<line x1="{L}" y1="{T}" x2="{L}" y2="{H - B}" stroke="#999"/>\n'
            f'<text x="{L - 6}" y="{y(hi) + 4:.1f}" font-size="11" text-anchor="end" fill="#333">{fmt(hi)}</text>\n'
            f'<text x="{L - 6}" y="{y(lo) + 4:.1f}" font-size="11" text-anchor="end" fill="#333">{fmt(lo)}</text>\n'
            f'<text x="{L}" y="{H - B + 16}" font-size="11" fill="#333">{e(pts[0][0])}</text>\n'
            f'<text x="{W - R}" y="{H - B + 16}" font-size="11" text-anchor="end" fill="#333">{e(pts[-1][0])}</text>\n'
            f'<path d="{path}" fill="none" stroke="#1f5f8b" stroke-width="2"/>\n'
            f'<text x="{L}" y="{H - 12}" font-size="11" fill="#555">{e(source)}</text>\n'
            "</svg>\n")


def table_path(t):
    """The table a run reads: a corrected copy named by THESIS_TABLE_OVER, else the warehouse's own."""
    over = os.environ.get("THESIS_TABLE_OVER")
    if over and os.path.exists(os.path.join(over, t + ".csv")):      # inside the repository: its path from the repository's folder
        return os.path.relpath(os.path.join(over, t + ".csv"), ROOT).replace("\\", "/")
    return f"warehouse/output/{t}.csv"


def tail_py(e):
    """The steps series.pull takes after the rows: the latest values kept, thin first and last years, ratio as percent."""
    keep = sr.MAX_YEARS if e.get("freq") in ("annual", "P1Y") else sr.MAX_POINTS
    L = [f"pts = pts[-{keep}:]      # a run draws the latest {keep} values"]
    cv = sr.COUNT_OF.get((e["table"], e["variable"]))
    if cv:
        L += [f"# a first or last year counting fewer than {sr.MIN_COUNT} of the {cv} it is computed from is not drawn",
              f'counts = {{r["ts_utc"][:10]: float(r["value"] or 0) for r in rows if r["entity"] == "{e["entity"]}" and r["variable"] == "{cv}"}}',
              f"while pts and counts.get(pts[0][0], 0) < {sr.MIN_COUNT}:", "    pts = pts[1:]",
              f"while pts and counts.get(pts[-1][0], 0) < {sr.MIN_COUNT}:", "    pts = pts[:-1]"]
    if (e.get("unit") or "").strip().lower() == "ratio":
        L += ["if pts and all(0 <= v <= 1 for _, v in pts):      # a ratio is shown as percent, as its publisher prints it",
              "    pts = [(p, round(v * 100, 4)) for p, v in pts]"]
    return L


def py_file(e, out_csv, today):
    t, ent, var, unit = e["table"], e["entity"], e["variable"], e.get("unit") or ""
    yearly = t in sr.YEARLY_ROWS_ONLY
    whole = sr.WHOLE_MONTHS_ONLY.get(t)
    full_years = t in sr.FULL_YEARS_ONLY
    name = os.path.basename(out_csv)
    lines = [f'"""Reproduces {name} from the ERW table {t} alone (no ERW code): entity {ent}, variable {var}.',
             f"Written by runs/c905/ready.py on {today}. Usage: python {name[:-4]}.py [path/to/{t}.csv] > {name}",
             '"""', "import csv", "import sys", "",
             f'path = sys.argv[1] if len(sys.argv) > 1 else "{table_path(t)}"',
             'lines = open(path, encoding="utf-8").read().splitlines()',
             "head = 0",
             'while lines[head].startswith("#"):      # the provenance header: counted, never read as rows',
             "    head += 1",
             "rows = list(csv.DictReader(lines[head:]))",
             f'mine = [r for r in rows if r["entity"] == "{ent}" and r["variable"] == "{var}"]']
    if unit:
        lines.append(f'mine = [r for r in mine if r.get("unit", "{unit}") == "{unit}"]')
    if yearly:
        lines.append('mine = [r for r in mine if r.get("freq") == "P1Y"]      # the table\'s yearly rows alone')
    lines.append('mine = [r for r in mine if str(r.get("x_projected", "")).lower() != "projected"]      # no projection')
    if whole:
        h, f = whole
        lines += ["# a month the table held in part (fewer days held than the month has) is not drawn",
                  f'days = {{(r["ts_utc"][:10], r["variable"]): float(r["value"]) for r in rows if r["entity"] == "{ent}" and r["variable"] in ("{h}", "{f}")}}',
                  f'mine = [r for r in mine if days.get((r["ts_utc"][:10], "{h}"), -1) >= days.get((r["ts_utc"][:10], "{f}"), 1e9)]']
    lines.append('pts = sorted((r["ts_utc"][:10], float(r["value"])) for r in mine if r["value"] not in ("", "NA", "nan"))')
    if full_years:
        lines.append(f'pts = [p for p in pts if p[0][:4] != "{today[:4]}"]      # the year not ended on {today} is not drawn')
    if str(e.get("freq", "")).upper() in ("P1M", "MONTHLY") and not whole:
        lines += ["# a month that had not ended when the table was retrieved (its header's Retrieved line) is not drawn",
                  "import re",
                  'top = "\\n".join(lines[:head])',
                  'm = re.search(r"[Rr]etrieved[^0-9]*(\\d{4})-?(\\d{2})", top)',
                  'if m and pts and pts[-1][0][:7] == f"{m.group(1)}-{m.group(2)}":',
                  "    pts = pts[:-1]"]
    lines += tail_py(e)
    lines += ['w = csv.writer(sys.stdout, lineterminator="\\n")', 'w.writerow(["period", "value"])', "for p, v in pts:",
              "    w.writerow([p, repr(v) if v != int(v) else int(v)])", ""]
    return "\n".join(lines)


def event_py(e, out_csv, today):
    name = os.path.basename(out_csv)
    mw = e["variable"] == "withdrawn_mw"
    return "\n".join([
        f'"""Reproduces {name}: {e["title"]}. From the ERW table {e["table"]} alone (no ERW code).',
        f"How: {e.get('how', '')}; from 2000, to the file's last request year and the last ended year, whichever is earlier.",
        f"Written by runs/c905/ready.py on {today}. Usage: python {name[:-4]}.py [path/to/{e['table']}.csv] > {name}", '"""',
        "import csv", "import sys", "",
        f'path = sys.argv[1] if len(sys.argv) > 1 else "{table_path(e["table"])}"',
        'lines = open(path, encoding="utf-8").read().splitlines()',
        "head = 0", 'while lines[head].startswith("#"):', "    head += 1",
        "rows = list(csv.DictReader(lines[head:]))",
        "def num(x):", "    try:", "        return float(x)", "    except (TypeError, ValueError):", "        return None",
        "by = {}",
        "for r in rows:",
        '    if r["q_status"] == "withdrawn" and r["wd_date"][:4].isdigit() and r["wd_date"][4:5] == "-":',
        '        y = int(r["wd_date"][:4])',
        "        n, mw = by.get(y, (0, 0.0))",
        '        by[y] = (n + 1, mw + (num(r["capacity_mw"]) or 0.0))',
        f"last = {int(today[:4]) - 1}",
        'years = [num(r.get("q_year")) for r in rows if num(r.get("q_year")) is not None]',
        "if years:", "    last = min(last, int(max(years)))",
        'w = csv.writer(sys.stdout, lineterminator="\\n")', 'w.writerow(["period", "value"])',
        "for y in range(max(min(by), 2000), last + 1):",
        "    n, mw = by.get(y, (0, 0.0))",
        f"    v = {'round(mw, 1)' if mw else 'float(n)'}",
        '    w.writerow([f"{y}-01-01", repr(v) if v != int(v) else int(v)])', ""])


def do_file(e, out_csv, today):
    t, ent, var, unit = e["table"], e["entity"], e["variable"], e.get("unit") or ""
    whole = sr.WHOLE_MONTHS_ONLY.get(t)
    L = [f"* Reproduces {os.path.basename(out_csv)} from the ERW table {t}: entity {ent}, variable {var}.",
         f"* Written by runs/c905/ready.py on {today}. Run from the repository's folder: do {os.path.basename(out_csv)[:-4]}.do",
         "clear",
         f'local path "warehouse/output/{t}.csv"',
         "* the provenance header's lines begin with #: they are counted and skipped, never read as rows",
         "tempname fh",
         'file open `fh\' using "`path\'", read text',
         "local skip 0",
         "file read `fh' line",
         'while substr(`"`macval(line)\'"\', 1, 1) == "#" {',
         "    local skip = `skip' + 1",
         "    file read `fh' line",
         "}",
         "file close `fh'",
         'import delimited using "`path\'", rowrange(`=`skip\'+2\') varnames(`=`skip\'+1\') stringcols(_all) clear',
         f'keep if entity == "{ent}" | inlist(variable, "days_held", "days_in_month")' if whole else f'keep if entity == "{ent}"']
    if whole:
        h, f = whole
        L += [f'keep if entity == "{ent}"',
              "gen period = substr(ts_utc, 1, 10)",
              "destring value, replace force",
              f'preserve\nkeep if variable == "{h}"\nkeep period value\nrename value held\ntempfile h\nsave `h\'\nrestore',
              f'preserve\nkeep if variable == "{f}"\nkeep period value\nrename value full\ntempfile f\nsave `f\'\nrestore',
              f'keep if variable == "{var}"',
              "merge 1:1 period using `h', nogenerate keep(master match)",
              "merge 1:1 period using `f', nogenerate keep(master match)",
              "* a month the table held in part is not drawn",
              "keep if held >= full & !missing(held, full)"]
    else:
        L += [f'keep if variable == "{var}"', "gen period = substr(ts_utc, 1, 10)", "destring value, replace force"]
    if unit:
        L.append(f'capture confirm variable unit\nif !_rc keep if unit == "{unit}"')
    if t in sr.YEARLY_ROWS_ONLY:
        L.append('keep if freq == "P1Y"')
    L.append('capture confirm variable x_projected\nif !_rc drop if lower(x_projected) == "projected"')
    if t in sr.FULL_YEARS_ONLY:
        L.append(f'drop if substr(period, 1, 4) == "{today[:4]}"')
    L += ["drop if missing(value)", "keep period value", "sort period", "list, clean noobs", ""]
    return "\n".join(L)


def outside_py(e, out_csv, today):
    params = dict(e["params"], **{"sort[0][column]": "period", "sort[0][direction]": "asc", "length": "5000"})
    return "\n".join([
        f'"""Reproduces {os.path.basename(out_csv)} from EIA API v2 ({e["route"]}), as Thesis Builder reads it (no ERW code).',
        f"Written by runs/c905/ready.py on {today}. Needs EIA_API_KEY in the environment.", '"""',
        "import csv", "import json", "import os", "import sys", "import urllib.parse", "import urllib.request", "",
        f"params = {json.dumps(params)}",
        'params["api_key"] = os.environ["EIA_API_KEY"]',
        f'url = "{e["route"]}?" + urllib.parse.urlencode(params)',
        'rows = json.loads(urllib.request.urlopen(url, timeout=60).read())["response"]["data"]',
        f'field = "{e["field"]}"',
        'w = csv.writer(sys.stdout, lineterminator="\\n")', 'w.writerow(["period", "value"])',
        "for r in rows:", "    w.writerow([r['period'], r[field]])", ""])


def write_chart(out_dir, i, e, table_dir, today, title=None):
    s = sr.pull(dict(e), sr.Count(None), table_dir)
    pts = [(p, v) for p, v in s["points"] if v is not None]
    base = os.path.join(out_dir, f"chart_{i}")
    with open(base + ".csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["period", "value"])
        for p, v in pts:
            w.writerow([p, repr(v) if v != int(v) else int(v)])
    src = (f"Source: {s.get('note') or e.get('source')}, retrieved {s.get('retrieved') or today}; series {e['id']}")
    with open(base + ".svg", "w", encoding="utf-8") as f:
        f.write(svg(title or s.get("title") or e.get("title") or e["id"], s.get("unit") or e.get("unit") or "", pts, src))
    if e.get("source") == "ERW" and e["table"] in sr.EVENT_TABLES:
        with open(base + ".py", "w", encoding="utf-8") as f:
            f.write(event_py(e, base + ".csv", today))
        with open(base + ".do", "w", encoding="utf-8") as f:
            f.write(f"* chart_{i}.csv is computed from the rows of {e['table']} by chart_{i}.py (a count by year of the rows' dates)\n"
                    f'import delimited using "chart_{i}.csv", clear\nlist, clean noobs\n')
        how = f"`chart_{i}.py` computes it from the rows of `{e['table']}`; `chart_{i}.do` reads the values"
    elif e.get("source") == "ERW":
        with open(base + ".py", "w", encoding="utf-8") as f:
            f.write(py_file(e, base + ".csv", today))
        with open(base + ".do", "w", encoding="utf-8") as f:
            f.write(do_file(e, base + ".csv", today))
        how = f"`chart_{i}.py` and `chart_{i}.do` read the table `{e['table']}`"
    else:
        with open(base + ".py", "w", encoding="utf-8") as f:
            f.write(outside_py(e, base + ".csv", today))
        with open(base + ".do", "w", encoding="utf-8") as f:
            f.write(f"* {os.path.basename(base)}.csv holds the values EIA's API gave on {today} (chart_{i}.py reads them again)\n"
                    f'import delimited using "chart_{i}.csv", clear\nlist, clean noobs\n')
        how = f"`chart_{i}.py` asks EIA's API as a run does; `chart_{i}.do` reads the values it gave"
    how += "; " + verify(base, e)
    return pts, how, src


def verify(base, e):
    """Runs the Python file as a reader would (python -I, the table it names) and compares its output with the CSV."""
    import subprocess
    args = [sys.executable, "-I", base + ".py"]
    if e.get("source") == "ERW":
        t = table_path(e["table"])
        args.append(os.path.join(TABLE_DIR, e["table"] + ".csv") if t.startswith("warehouse/output/") else os.path.join(ROOT, t))
    r = subprocess.run(args, capture_output=True, text=True, cwd=ROOT, timeout=600, env=dict(os.environ))
    want = open(base + ".csv", encoding="utf-8").read().replace("\r", "")
    if r.returncode == 0 and r.stdout.replace("\r", "") == want:
        return "the Python file was run on " + DAY + " and gives these values"
    return f"THE PYTHON FILE DOES NOT GIVE THESE VALUES (exit {r.returncode}): read both"


def ready(args, today):
    cat = sr.catalog(args.in_dir)
    res = ft.rank(cat, dt.date.fromisoformat(today), args.in_dir)
    by_id = {e["id"]: e for e in cat}
    index = ["# Part D: the ranked niches, ready with no model call (chain 905, " + today + ")", "",
             "Written by `runs/c905/ready.py`. For each niche, in the order of `docs/state/c905/niche_fit.md`: the fit check's",
             "verdict, and for a niche that fits each chart a run can draw, with its values, a plain drawing, and a Python and a",
             "Stata file that reproduce the values from the table alone. A refused niche has its refusal and no chart.", "",
             "| # | Niche | Fit | Charts ready | Folder |", "|---:|---|---|---:|---|"]
    for n, r in enumerate(res, 1):
        d = os.path.join(args.out, f"{n:02d}_{r['key']}")
        os.makedirs(d, exist_ok=True)
        L = [f"# {r['name']}", "", f"Its own question: {r['question']}", "",
             f"Fit check of {today}: {'fits' if r['ok'] else 'REFUSED'} ({len(r['drawable'])} series a run can draw of {len(r['fits'])} that fit).", ""]
        if r["refusal"]:
            L += ["The refusal a run prints, before any paid call:", "", "> " + r["refusal"], ""]
        charts = 0
        for i, f in enumerate(r["drawable"], 1):
            e = by_id.get(f["id"])
            if e is None:
                L.append(f"- chart {i}: `{f['id']}` is not in the catalog today; not drawn")
                continue
            try:
                pts, how, src = write_chart(d, i, e, args.in_dir, today)
            except Exception as exc:      # an outside series that cannot be read today: said, not filled
                L.append(f"- chart {i}: `{f['id']}` could not be read ({type(exc).__name__}: {str(exc)[:120]}); not drawn")
                continue
            charts += 1
            L += [f"## Chart {i}: {e.get('title') or f['id']}", "",
                  f"- What it measures: {f['what']}",
                  f"- Series: `{f['id']}`, {len(pts)} values, {pts[0][0]} to {pts[-1][0]}; latest {pts[-1][1]:,.4g}",
                  f"- {src}",
                  f"- Files: `chart_{i}.csv` (the values), `chart_{i}.svg` (the chart); {how}", ""]
        for u in r["unfit"]:
            L.append(f"- Does not fit: `{u.get('id') or u.get('rule')}`: {u['why']}")
        for x in r["near"]:
            L.append(f"- Held nearest: `{x['id']}` ({x['span']}): {x['what']}")
        with open(os.path.join(d, "README.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(L) + "\n")
        index.append(f"| {n} | {r['name']} | {'fits' if r['ok'] else 'refused'} | {charts} | `{os.path.basename(d)}/` |")
        print(f"{n:02d} {r['key']}: {'fits' if r['ok'] else 'refused'}, {charts} charts")
    with open(os.path.join(args.out, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(index) + "\n")


def cleared(args, today):
    st = json.load(open(args.state, encoding="utf-8"))
    rep = st["report"]
    cat = {e["id"]: e for e in sr.catalog(args.in_dir)}
    os.makedirs(args.out, exist_ok=True)
    L = [f"# {rep.get('niche') or st.get('niche')}: the files that reproduce every chart", "",
         f"Run {st.get('run_id')}. Written by `runs/c905/ready.py --state` on {today}, no model call.", ""]
    for t in rep["market"]["trends"]:
        s = t.get("series")
        if not s:
            continue
        e = cat.get(s["id"]) or s
        pts, how, src = write_chart(args.out, t["n"], e, args.in_dir, today, title=t.get("title"))
        drawn = [(p[0], p[1]) for p in s.get("points") or []]
        same = len(drawn) == len(pts) and all(a[0][:10] == b[0][:10] and abs(float(a[1]) - float(b[1])) < 1e-6 for a, b in zip(drawn, pts))
        L += [f"## Trend {t['n']}: {t.get('title')}", "", f"- Series `{s['id']}`: {len(pts)} values, {pts[0][0]} to {pts[-1][0]}",
              f"- {src}", f"- Files: `chart_{t['n']}.csv`, `chart_{t['n']}.svg`; {how}",
              f"- The values the report drew and these: {'the same' if same else 'NOT THE SAME: read both'}", ""]
        print(f"trend {t['n']}: {len(pts)} values, {'same' if same else 'DIFFER'}")
    with open(os.path.join(args.out, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--state")
    a = ap.parse_args()
    day = dt.datetime.now(dt.timezone.utc).date().isoformat()
    TABLE_DIR, DAY = a.in_dir, day
    (cleared if a.state else ready)(a, day)
