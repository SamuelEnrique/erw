"""Research's general path: a typed question none of the written answers takes, planned by the one planner (chain 840, part B).

Energy Research Warehouse (ERW).

    python warehouse/analysis/research/general.py "What was the average Henry Hub spot price in October 2026?" --out-dir runs/x

The planner is the site's Ask loop (site/lib/chat/ask.ts ask(), imported unchanged by site/scripts/research-general.mjs):
it reads the catalogue, chooses the tables and writes each read (table, entity, variable, period, filters, aggregation,
grouping), runs it on the live set and writes one answer whose numbers its own check finds in what it read. This file
then does what the planner does not. It runs every read again on the warehouse's own copy of each table, through the
Python tools (warehouse/chat/tools.py, the same query on another copy and by other code), keeps the rows behind each read,
and writes them to a CSV whose header names each table, its publisher, its license and its read day, beside a Python file
and a Stata do-file that compute each read's figures from the CSV alone. The card is shown only when every number of the
planner's sentence is one that the warehouse's own copy gives again and the Python file prints again; otherwise it is a
refusal that says so. The card's number is the one the Python file prints, never a figure typed by the model.

A question with no word of energy in it is refused in one line, with no model call. A question about a grid whose data
the ERW holds only under a license it does not have never reaches the planner (engine.pick refuses it first), and the
local reads hold back the same rows the site holds back (ASK_HOLD=on).
"""

import argparse
import datetime as dt
import hashlib
import io
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, HERE)
import research_common as common  # noqa: E402

NAME = "research_general"
SITE = os.path.join(ROOT, "site")
SCRIPT = os.path.join(SITE, "scripts", "research-general.mjs")
REGISTER = "./scripts/eval-register.mjs"
ROWS_SHOWN = 400
CHART_POINTS = 400
FLAG_USD, FLAG_SECONDS = 0.05, 60

ENERGY = re.compile(
    r"\b(power|electric\w*|energy|grids?|gas|lng|oil|crude|petroleum|gasoline|diesel|fuels?|coal|nuclear|uranium|reactors?|"
    r"solar|wind|hydro\w*|batter\w*|storage|transmission|interconnect\w*|queues?|prices?|priced|cost\w*|mwh?|kwh?|gwh?|gw|"
    r"megawatt\w*|loads?|demand|generat\w*|capacity|carbon|co2|emission\w*|utilit\w*|ercot|caiso|pjm|miso|spp|nyiso|iso-ne|ferc|"
    r"eia|data ?cent\w*|pipelines?|refiner\w*|refining|curtail\w*|outages?|tariffs?|ppas?|henry hub|wti|brent|propane|heat rate|"
    r"spark|hubs?|lmps?|ancillary|reserves?|plants?|turbines?|btu|mmbtu|bcf|barrels?|drilling|rigs?|wells?|frack\w*|"
    r"tax credits?|charging|watts?|commissions?|puc|psc|rates?|bills?|ratepayers?|wholesale|retail|megawatts?|terawatt\w*|"
    r"geothermal|biomass|hydrogen|ethanol|methane|allowances?|rggi|cap-and-trade|lcfs|rec|recs|spot|futures?|degree days?|"
    r"polic\w*|regulat\w*|legislat\w*|statutes?|deals?|projects?|warehouse|hubs?|zones?|nodes?)\b", re.I)
OFF_TOPIC = "This is not a question about the energy data the warehouse holds, so it is not answered here."


def now_iso():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def about_energy(question):
    return bool(ENERGY.search(question or ""))


# ----------------------------------------------------------------------------------------------------------------------
# the planner
# ----------------------------------------------------------------------------------------------------------------------
# chain 860 (session 16425), for the owner's ruling: a question that names one grid by its own name (not a state) is
# planned with Ask's tools scoped to that grid (lib/chat/tools.ts scopeOf, the /ask?grid= path): the planner lists and
# reads that grid's tables only, which halved Ask's first example (USD 0.170 to 0.091, the same 8,927 MW). A scoped
# question the planner does not answer is asked again over every table (both costs counted). RESEARCH_GENERAL_SCOPE=off
# turns it off.
GRID_WORDS = {"ercot": r"\bERCOT\b", "caiso": r"\bCAISO\b", "pjm": r"\bPJM\b", "miso": r"\bMISO\b", "spp": r"\bSPP\b",
              "nyiso": r"\bNYISO\b", "isone": r"\bISO-NE\b|\bISO New England\b"}


def grid_of(question):
    """The one grid a question names by its own name, or None (none, or more than one)."""
    if os.environ.get("RESEARCH_GENERAL_SCOPE", "on") == "off":
        return None
    hits = [g for g, w in GRID_WORDS.items() if re.search(w, question or "")]
    return hits[0] if len(hits) == 1 else None


def plan(question, out_json, step="site_ask", left=None, node="node", timeout=300, grid=None):
    """Run the planner on one question; its JSON (question, status, answer, citations, trace, cost_usd, seconds)."""
    cmd = [node, "--import", REGISTER, os.path.relpath(SCRIPT, SITE), "--question", question, "--out", os.path.abspath(out_json), "--step", step]
    if left is not None:
        cmd += ["--left", f"{left:.4f}"]
    if grid:
        cmd += ["--grid", grid]
    got = subprocess.run(cmd, cwd=SITE, capture_output=True, text=True, timeout=timeout, encoding="utf-8", errors="replace")
    if not os.path.exists(out_json):
        raise RuntimeError(f"the planner wrote nothing (exit {got.returncode}): {got.stderr.strip()[-300:]}")
    with open(out_json, encoding="utf-8") as f:
        r = json.load(f)
    r["exit"] = got.returncode
    return r


# ----------------------------------------------------------------------------------------------------------------------
# the warehouse's own copy
# ----------------------------------------------------------------------------------------------------------------------
def tools_module(in_dir=None, grid=None):
    os.environ["ASK_HOLD"] = "on"
    if in_dir:
        os.environ["ERW_DATA_DIR"] = in_dir
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
    import tools  # noqa: E402
    tools.set_scope(grid)   # chain 860: the planner's reads again, scoped as they were planned
    return tools


class Held(Exception):
    """A read the warehouse's own copy answers with a hold: the grid's rows are held for a license."""


QUERY_KEYS = ("table", "aggregation", "entity", "variable", "start", "end", "where", "percentile", "value_column", "group_by", "tz", "threshold")


def reads_of(trace):
    """The planner's reads that returned rows: (tool, args) for each query, and each half of a compare."""
    out = []
    for t in trace or []:
        if t.get("is_error") or not isinstance(t.get("input"), dict):
            continue
        if t["tool"] == "query":
            out.append({k: v for k, v in t["input"].items() if k in QUERY_KEYS})
        elif t["tool"] == "compare":
            for half in ("a", "b"):
                if isinstance(t["input"].get(half), dict):
                    out.append({k: v for k, v in t["input"][half].items() if k in QUERY_KEYS})
    seen, kept = set(), []
    for a in out:
        k = json.dumps(a, sort_keys=True)
        if k not in seen:
            seen.add(k)
            kept.append(a)
    return kept


def rows_of(tools, a):
    """The rows behind one read, as the query keeps them (window, filters, held rows left out, threshold), each with the
    group it falls in; and the query's own result on this copy."""
    import pandas as pd
    res = tools.query(**a)
    if res.get("held"):      # a held grid's rows: never read into the CSV, never shown
        raise Held(res.get("grid") or "a held grid")
    df = tools._table(a["table"])
    shape = tools._shape(df)
    tz = a.get("tz") or "UTC"
    sel, tcol = tools._select(df, shape, a.get("entity"), a.get("variable"), a.get("start"), a.get("end"), a.get("where"), tz)
    idcol = "entity" if "entity" in sel.columns else "entity_id" if "entity_id" in sel.columns else None
    if idcol and len(sel):
        own = sel[idcol].map(tools.hold.miso_own).astype(bool)
        sel = sel[~own]
    vcol = a.get("value_column") or {"series": "value", "entities": "capacity_mw", "events": "mw"}[shape]
    if vcol in sel.columns and not pd.api.types.is_numeric_dtype(sel[vcol]):
        txt = sel[vcol].astype(str).str.strip()
        sel = sel.assign(**{vcol: pd.to_numeric(txt.where(txt != ""), errors="coerce")})
    if a.get("threshold") is not None:
        above, below = tools._threshold(a["threshold"])
        v = pd.to_numeric(sel[vcol], errors="coerce")
        keep = v.notna()
        if above is not None:
            keep &= v > above
        if below is not None:
            keep &= v < below
        sel = sel[keep]
    group_by = a.get("group_by")
    dated = shape == "series" and "freq" in sel and len(sel) and sel["freq"].isin(["P1D", "P1W", "P1M", "P1Y"]).all()
    keys = tools._group_keys(sel, shape, tcol, group_by, "UTC" if dated else tz) if len(sel) else None
    if keys is None and a.get("aggregation") == "latest" and shape == "series" and len(sel) and sel.groupby(["entity", "variable"]).ngroups > 1:
        keys = sel["entity"].astype(str) + "|" + sel["variable"].astype(str)
    out = pd.DataFrame({"table": a["table"]}, index=sel.index)
    if idcol:
        out["id"] = sel[idcol].astype(str)
    if shape == "series":
        out["variable"] = sel["variable"].astype(str)
        if "unit" in sel:
            out["unit"] = sel["unit"].astype(str)
    if tcol in sel.columns:
        t = sel[tcol]
        out["time"] = t.dt.strftime("%Y-%m-%dT%H:%M:%SZ") if hasattr(t, "dt") else t.astype(str)
    out["value"] = sel[vcol] if vcol in sel.columns else None
    out["grp"] = keys.astype(str) if keys is not None else "all"
    if "retrieved_at" in sel.columns:
        out["read"] = sel["retrieved_at"].astype(str).str[:10]
    return out, res, shape


def result_numbers(res, i, gb=None):
    """{key: value} of one read's result rows: value, count, n and the row's time, keyed by the read and its group
    (`gb`: the read's group_by; the group is that field of each result row)."""
    n = {}
    for r in res.get("result") or []:
        g = r.get(gb) if gb else None
        if g is None and r.get("entity") and len(res.get("result") or []) > 1:
            g = f"{r.get('entity')}|{r.get('variable')}"
        key = f"r{i}.{g if g is not None else 'all'}"
        for f in ("value", "count", "n"):
            if r.get(f) is not None:
                n[f"{key}.{f}"] = r[f]
        if r.get("at"):
            n[f"{key}.at"] = str(r["at"])
    return n


PY = r'''"""Reproduces the card's figures from its CSV (ERW Research, the general path). Python 3, pandas.
Each read of the card is its rows in the CSV (column read_no); each figure is the read's aggregation over its rows, by
group (column grp; "all" when the read has no grouping). It prints one line per figure: key=value."""
import sys
import numpy as np
import pandas as pd

READS = %(reads)s
path = sys.argv[1] if len(sys.argv) > 1 else "%(csv)s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype={"grp": str})
d["value"] = pd.to_numeric(d["value"], errors="coerce")
for no, agg, pct in READS:
    r = d[d["read_no"] == no]
    for g, x in r.groupby("grp", sort=True):
        key = "r%%d.%%s" %% (no, g)
        v = x["value"].dropna()
        if agg == "count":
            print("%%s.count=%%d" %% (key, len(x)))
            continue
        if agg == "latest":
            row = x.loc[x["time"].idxmax()]
            print("%%s.value=%%r" %% (key, float(row["value"])))
            print("%%s.at=%%s" %% (key, row["time"]))
            continue
        if not len(v):
            continue
        if agg in ("min", "max"):
            i = v.idxmin() if agg == "min" else v.idxmax()
            print("%%s.value=%%r" %% (key, float(v.loc[i])))
            if "time" in x:
                print("%%s.at=%%s" %% (key, x.loc[i, "time"]))
        elif agg == "percentile":
            print("%%s.value=%%r" %% (key, float(np.percentile(v.to_numpy(dtype=float), float(pct)))))
        else:
            f = {"mean": np.mean, "median": np.median, "sum": np.sum}[agg]
            print("%%s.value=%%r" %% (key, float(f(v.to_numpy(dtype=float)))))
        print("%%s.n=%%d" %% (key, len(v)))
'''


def stata_file(reads, nhead, csv_name):
    lines = ["* ERW Research, the general path: reproduces the card's figures from its CSV (one read at a time, by group)",
             f'import delimited using "{csv_name}", varnames({nhead + 1}) rowrange({nhead + 2}) clear stringcols(_all)',
             "destring read_no, replace force",
             "destring value, replace force"]
    stat = {"mean": "mean", "median": "median", "sum": "sum", "min": "min", "max": "max", "count": "count"}
    for no, agg, pct in reads:
        if agg == "latest":
            lines.append([f"preserve", f"keep if read_no == {no}", "gsort grp -time", "by grp: keep if _n == 1", "list grp time value, noobs", "restore"])
        elif agg == "percentile":
            lines.append([f"preserve", f"keep if read_no == {no}", f"collapse (p{int(round(float(pct)))}) value, by(grp)", "list, noobs", "restore"])
        else:
            lines.append([f"preserve", f"keep if read_no == {no}", f"collapse ({stat[agg]}) value, by(grp)", "list, noobs", "restore"])
    return common.do_file(lines)


def local_times(results, reads):
    """Each result row's time ("at", UTC) as the read's own clock gives it, in the words an answer uses (a date, the hour
    on a 24-hour and a 12-hour clock): the planner writes "4 pm Central on 13 October" for 2026-10-13T21:00:00Z."""
    import pandas as pd
    out = []
    for res, a in zip(results, reads):
        tz = a.get("tz") or "UTC"
        for r in res.get("result") or []:
            if not r.get("at"):
                continue
            try:
                t = pd.Timestamp(str(r["at"])).tz_convert(tz)
            except Exception:  # noqa: BLE001
                continue
            h12 = t.hour % 12 or 12
            out.append(f"{t.year}-{t.month:02d}-{t.day:02d} {t.day} {t.hour:02d}:{t.minute:02d} {t.hour} {h12} {(t.hour + 1) % 24} {(t.hour + 1) % 12 or 12}")
    return out


def close(a, b):
    try:
        a, b = float(a), float(b)
    except (TypeError, ValueError):
        if str(a)[:19] == str(b)[:19]:
            return True
        # chain 860 (session 16423): two times as times, in UTC; a date alone is its own midnight. The card's
        # "2024-04-01" and the file's "2024-04-01T00:00:00Z" were told apart, and d08 refused with every figure matched.
        import pandas as pd
        try:
            ta, tb = pd.Timestamp(str(a)), pd.Timestamp(str(b))
        except (TypeError, ValueError):
            return False
        ta = ta.tz_localize("UTC") if ta.tzinfo is None else ta.tz_convert("UTC")
        tb = tb.tz_localize("UTC") if tb.tzinfo is None else tb.tz_convert("UTC")
        return ta == tb
    return abs(a - b) <= max(1e-6, 1e-6 * abs(b))


def ask_mod():
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
    import ask as askpy  # noqa: E402
    return askpy


# ----------------------------------------------------------------------------------------------------------------------
# the card
# ----------------------------------------------------------------------------------------------------------------------
def refusal(question, words, planner=None, kind="refused"):
    card = {"id": "research_refusal", "card_id": "research_refusal__" + hashlib.sha1(question.encode()).hexdigest()[:8], "title": "NOT ANSWERED",
            "kind": "visual", "subtitle": "Not answered from the warehouse", "params": {"question": question}, "inputs_words": {"question": question},
            "chart": {"kind": "none", "x": [], "x_label": "", "series": []}, "callouts": [], "why": "", "footnote": "", "numbers": {},
            "refusal": words, "source_line": "", "tables": [], "computed_at": now_iso(), "method": common.METHOD_URL, "question": question,
            "path": "general", "general": {"kind": kind}}
    if planner:
        card["general"].update({k: planner.get(k) for k in ("status", "cost_usd", "seconds", "tool_calls", "model", "question_id", "step", "grid", "scoped_first")})
    return card


def chart_of(frames, shapes, results, reads):
    """One chart: the read with the most groups as bars (a year, an entity, a column) or a line (a month, a day, an
    hour); else the first series read's rows over time (their daily means past 400 rows)."""
    import pandas as pd
    best = max(range(len(results)), key=lambda i: len(results[i].get("result") or []), default=None)
    if best is not None and len(results[best].get("result") or []) > 1 and reads[best].get("group_by"):
        gb = reads[best]["group_by"]
        rs = [r for r in results[best]["result"] if r.get("value") is not None or r.get("count") is not None]
        x = [str(r.get(gb)) for r in rs]
        vals = [r.get("value") if r.get("value") is not None else r.get("count") for r in rs]
        unit = (results[best].get("units") or [""])[0]
        kind = "line" if gb in ("month", "day", "hour") else "bar"
        name = f"{reads[best]['table']}: {reads[best].get('aggregation')} by {gb}"
        return {"kind": "bars_free", "x": x, "x_label": gb, "series": [{"name": name, "type": kind, "unit": unit, "values": vals}], "y_left_label": unit, "decimals": 2}
    for i, (f, s) in enumerate(zip(frames, shapes)):
        if s == "series" and "time" in f and len(f) > 1:
            g = f[["time", "value"]].dropna().copy()
            if len(g) > CHART_POINTS:
                g["time"] = g["time"].str[:10]
                g = g.groupby("time", as_index=False)["value"].mean()
                label = "daily mean of the rows"
            else:
                label = "the rows"
            unit = str(f["unit"].iloc[0]) if "unit" in f and len(f) else ""
            return {"kind": "bars_free", "x": list(g["time"]), "x_label": "time (UTC)",
                    "series": [{"name": f"{reads[i]['table']}, {label}", "type": "line", "unit": unit, "values": [float(v) for v in g["value"]]}],
                    "y_left_label": unit, "decimals": 2}
    return {"kind": "none", "x": [], "x_label": "", "series": []}


def pick_head(numbers, printed):
    """The card's number: the first number of the sentence the Python file printed again, a year left out. Chain 860
    (session 16422): first a number that is not a count of the rows read (a key ending ".n") and, written whole, is a
    whole value printed (not 0.76 read as the "1" of "1-31 October"); only when none is, the first as before. "The
    mean of the 12 monthly prices is 154.13" gave the card 12, not 154.13; "31 local days, 1-31 October" gave 31."""
    file_vals = [(k, float(v)) for k, v in printed.items() if re.match(r"^-?[\d.]+(e[-+]?\d+)?$", v or "")]

    def strict(k, fv, d):
        return not k.endswith(".n") and (d > 0 or abs(abs(fv) - round(abs(fv))) < 1e-6)

    for first in (True, False):
        for v, d in numbers:
            tol = 0.5 * 10 ** (-d) + 1e-9
            hit = next((k for k, fv in file_vals if abs(abs(fv) - abs(v)) <= tol and (strict(k, fv, d) or not first)), None)
            if hit and not (d == 0 and 1900 <= v <= 2100):
                return {"key": hit, "value": float(printed[hit]), "as_written": f"{v:,.{d}f}"}
    return None


def answer(question, in_dir=None, out_dir=None, step="site_ask", left=None, planned=None, log=print):
    """The card for a question no written answer takes: the planner's sentence, reproduced from the warehouse's own copy,
    with its rows, chart and files; or a refusal by name."""
    question = re.sub(r"\s+", " ", question or "").strip()
    if not about_energy(question):
        log("research general: not a question about energy data; no model call")
        return refusal(question, OFF_TOPIC, kind="off topic")
    work = out_dir or os.path.join(ROOT, "runs", "research_general")
    os.makedirs(work, exist_ok=True)
    tag = hashlib.sha1(question.encode()).hexdigest()[:8]
    if planned:
        p = planned
    else:
        grid = grid_of(question)
        p = plan(question, os.path.join(work, f"planner_{tag}.json"), step=step, left=left, grid=grid)
        if grid and p.get("asked", True) and p.get("status") != "answered":
            first = float(p.get("cost_usd") or 0)
            log(f"research general: scoped to {grid}, the planner {p.get('status')} (USD {first:.4f}); asked again over every table")
            p = plan(question, os.path.join(work, f"planner_{tag}_all.json"), step=step, left=None if left is None else left - first)
            p["cost_usd"] = float(p.get("cost_usd") or 0) + first
            p["scoped_first"] = {"grid": grid, "cost_usd": first}
    if not p.get("asked", True):
        return refusal(question, "Not answered: the day's spending limit for typed questions is reached; " + str(p.get("why") or ""), p, kind="limit")
    usd, secs = float(p.get("cost_usd") or 0), p.get("seconds")
    log(f"research general: the planner {p.get('status')} (USD {usd:.4f}, {secs} s, {p.get('tool_calls')} tool calls)")
    if p.get("status") != "answered":
        words = (p.get("answer") or "").strip() or "The warehouse holds no table that answers this question as it is asked."
        if p.get("status") in ("refused_unverified", "error", "model_refusal"):
            words = "The warehouse could not answer this with numbers it can trace to its tables, so no figure is shown."
        return refusal(question, words, p, kind="planner " + str(p.get("status")))
    askpy = ask_mod()
    tools = tools_module(in_dir, p.get("grid"))
    reads = reads_of(p.get("trace"))
    if not reads:
        return refusal(question, "The planner answered without reading a table's rows, so the answer cannot be shown in Research's form.", p, kind="no read")
    frames, results, shapes, numbers = [], [], [], {}
    try:
        for i, a in enumerate(reads, 1):
            f, res, shape = rows_of(tools, a)
            f.insert(0, "read_no", i)
            frames.append(f)
            results.append(res)
            shapes.append(shape)
            numbers.update(result_numbers(res, i, a.get("group_by")))
    except Held as exc:
        return refusal(question, f"The question asks for {exc}'s figures, which the ERW holds only under a license it does not have "
                                 "(\"license needed\"), so no figure is shown.", p, kind="held")
    except tools.ToolError as exc:
        return refusal(question, f"The warehouse's own copy of a table refused the read ({str(exc)[:200]}), so no figure is shown.", p, kind="local read refused")
    except FileNotFoundError as exc:
        return refusal(question, f"A table the answer reads is not on the data machine ({os.path.basename(str(exc))}), so the answer cannot be reproduced.", p, kind="no table")
    import pandas as pd
    rows = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
    tables = sorted({a["table"] for a in reads})
    lines = []
    for t in tables:
        x = common.table_line(t, in_dir)
        r = rows[rows["table"] == t]
        if "read" in r and r["read"].notna().any():
            x["read"] = max([x["read"]] + [v for v in r["read"].dropna().astype(str) if re.match(r"\d{4}-\d{2}-\d{2}", v)])
        if "time" in r and r["time"].notna().any():
            x["rows_to"] = str(r["time"].dropna().max())[:10]      # the laptop's row FV14: the newest row used, beside the read day
        lines.append(x)
    computed = now_iso()
    csv_name = f"erw_2026_research_{tag}.csv"
    header = ["Energy Research Warehouse (ERW): Research, the general path", f"The question as typed: {question}",
              f"Computed {computed}: planned by the site's Ask loop (site/lib/chat/ask.ts), each read run again on the warehouse's own copy by "
              f"warehouse/analysis/research/general.py; method {common.METHOD_PAGE}"]
    header += [f"Table {x['table']}: publisher {x['publisher']}; license {x['license']}; read {x['read'] or 'not stated in its header'}"
               + (f"; rows used to {x['rows_to']}" if x.get("rows_to") else "") for x in lines]
    header += [f"Read {i}: " + json.dumps(a, sort_keys=True) for i, a in enumerate(reads, 1)]
    header.append("Each row is one row of its table that the read kept; read_no says which read, grp the group its figure is by.")
    buf = io.StringIO()
    for ln in header:
        buf.write("# " + ln + "\n")
    rows.to_csv(buf, index=False, lineterminator="\n")
    text = buf.getvalue()
    spec = [(i, a.get("aggregation"), a.get("percentile")) for i, a in enumerate(reads, 1)]
    py_text = PY % {"reads": repr(spec), "csv": csv_name}
    do_text = stata_file(spec, len(header), csv_name)
    os.makedirs(work, exist_ok=True)
    csv_path = os.path.join(work, csv_name)
    with open(csv_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    py_path, do_path = os.path.join(work, f"research_{tag}.py"), os.path.join(work, f"research_{tag}.do")
    with open(py_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(py_text)
    with open(do_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(do_text)
    got = subprocess.run([sys.executable, py_path, csv_path], capture_output=True, text=True, timeout=600)
    printed = {}
    for ln in got.stdout.splitlines():
        k, _, v = ln.partition("=")
        printed[k] = v
    compared = [{"key": k, "card": numbers[k], "file": printed.get(k), "matched": k in printed and close(printed[k], numbers[k])} for k in numbers]
    # the sentence: every number in it must be one the warehouse's own copy gives again (its reads, the catalogue the
    # planner read, the question); the card's number is the first of the sentence the Python file printed again
    catalogue = [json.dumps(t.get("out"), default=str) for t in p.get("trace") or [] if t.get("tool") in ("list_tables", "describe_table", "grid_notes")]
    local = [json.dumps(r, default=str) for r in results] + local_times(results, reads)
    for t in p.get("trace") or []:      # a compare's difference and ratio, computed again on the warehouse's own copy
        if t.get("tool") == "compare" and not t.get("is_error") and isinstance(t.get("input"), dict):
            try:
                cmp_ = tools.compare(**{h: {k: v for k, v in (t["input"].get(h) or {}).items() if k in QUERY_KEYS} for h in ("a", "b")})
                local.append(json.dumps({k: cmp_.get(k) for k in ("difference_b_minus_a", "ratio_b_over_a")}, default=str))
            except Exception:  # noqa: BLE001
                pass
    sentence = p.get("answer") or ""
    untraced = askpy.unverified(sentence, [question] + local + catalogue)
    head = pick_head(askpy.numbers(sentence), printed)
    all_matched = bool(compared) and all(c["matched"] for c in compared)
    if untraced or not all_matched or head is None:
        why = []
        if untraced:
            why.append(f"{len(untraced)} number(s) of the planner's sentence are not given again by the warehouse's own copy of its tables")
        if not all_matched:
            why.append("the Python file did not print every figure of the reads again from the rows")
        if head is None:
            why.append("no number of the sentence is one the files reproduce")
        log("research general: refused: " + "; ".join(why) + (f" (untraced: {', '.join(untraced[:6])})" if untraced else ""))
        c = refusal(question, "The warehouse could not reproduce this answer from its own copy of the tables, so no figure is shown: " + "; ".join(why) + ".", p, kind="not reproduced")
        c["general"].update({"untraced": untraced[:12], "reads": reads, "compared": compared[:40]})
        return c
    chart = chart_of(frames, shapes, results, reads)
    source_line = "Source: " + "; ".join(f"{x['publisher']}, ERW table {x['table']}, read {x['read'] or 'not stated'}"
                                         + (f", rows to {x['rows_to']}" if x.get("rows_to") else "") for x in lines) + "."
    card = {"id": NAME + "_" + tag, "card_id": NAME + "__" + tag, "kind": "visual", "title": "RESEARCH, FROM THE WAREHOUSE'S TABLES",
            "subtitle": sentence, "params": {"question": question}, "inputs_words": {"question": question}, "chart": chart,
            "callouts": [], "why": ("Planned by the site's Ask loop; each of its reads run again on the warehouse's own copy of the table: "
                                    + "; ".join(f"read {i}: {a.get('aggregation')} of {a['table']}"
                                                + (f" ({a.get('entity')})" if a.get("entity") else "") + (f" by {a['group_by']}" if a.get("group_by") else "")
                                                + (f" from {a.get('start')}" if a.get("start") else "") + (f" to {a.get('end')}" if a.get("end") else "")
                                                for i, a in enumerate(reads, 1)) + "."),
            "numbers": {**numbers, "headline": head["value"]}, "headline": head, "tables": tables, "computed_at": computed,
            "method": common.METHOD_URL, "question": question, "source_line": source_line,
            "footnote": ("Rows behind it: " + "; ".join(f"{x['table']} ({x['publisher']}; license {x['license']}; read {x['read']})" for x in lines)
                         + f". {len(rows)} rows in the CSV."),
            "csv_header": header, "csv_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
            "answers": "the question as typed, planned by the site's Ask loop (no written answer takes it)",
            "table_lines": lines, "rows": json.loads(rows.head(ROWS_SHOWN).to_json(orient="records")), "rows_count": int(len(rows)),
            "csv_name": csv_name, "csv_text": text, "python_file": py_text, "do_file": do_text,
            "downloads": {"csv": csv_name, "python": f"research_{tag}.py", "stata": f"research_{tag}.do"},
            "reproduced": {"python": compared, "python_all_matched": all_matched, "stata": "not run here (no Stata on this machine)"},
            "path": "general", "general": {"kind": "answered", "reads": reads, **{k: p.get(k) for k in ("status", "cost_usd", "seconds", "tool_calls", "model", "question_id", "step", "grid", "scoped_first")},
                                           "flag": [x for x in (f"cost USD {usd:.3f}, over USD {FLAG_USD}" if usd > FLAG_USD else "",
                                                                 f"took {secs} s, over {FLAG_SECONDS} s" if (secs or 0) > FLAG_SECONDS else "") if x]}}
    with open(os.path.join(work, f"research_{tag}.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(card, f, indent=1, ensure_ascii=False, default=str)
        f.write("\n")
    log(f"research general: answered; {len(compared)} figures reprinted by the Python file; the number {head['as_written']} ({head['key']})")
    return card


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW Research, the general path (chain 840)")
    ap.add_argument("question")
    ap.add_argument("--in-dir")
    ap.add_argument("--out-dir")
    ap.add_argument("--step", default="site_ask", choices=["site_ask", "site_ask_eval"])
    ap.add_argument("--left", type=float)
    ap.add_argument("--planned", help="a planner JSON already written (no model call)")
    a = ap.parse_args(argv)
    planned = json.load(open(a.planned, encoding="utf-8")) if a.planned else None
    card = answer(a.question, a.in_dir, a.out_dir, a.step, a.left, planned)
    print(json.dumps({k: card.get(k) for k in ("id", "subtitle", "headline", "refusal", "general")}, indent=1, default=str)[:3000])
    return 0 if card.get("id") != "research_refusal" else 4


if __name__ == "__main__":
    sys.exit(main())
