"""Chain 906, Part D: Thesis Builder's niches made ready with no model call, so that a run needs only its writer.

For each niche of warehouse/thesis/fit.py that the fit check passes today, in the fit check's own order, this writes
into OUT/NN_key/:

  series_offered.csv   the series a run offers its writer, in the run's order and with the run's numbers ([W1], [W2]...):
                       its id, title, table, unit, span, whether it is the niche's own series and its measure, and the
                       trend a run is told to write on it;
  series_offered.txt   the text the run's first structure call (its writer) reads below its fixed instructions: the rule
                       for the niche's own series, the series, and what each table holds, word for word;
  chart_N.*            each series a run can draw, as chain 905's runs/c905/ready.py draws it (values, a plain SVG, a
                       Python and a Stata file), read again from today's tables and compared with chain 905's build of
                       13:00 UTC; a series read from an outside API is not asked again (no request from this window):
                       chain 905's files are copied and said to be;
  README.md            what is ready, what changed since chain 905's build, and what a run still needs.

The offered series are computed by the run's own code: the block of execute_market in warehouse/thesis/run.py from the
fit check's own series to its rule, taken from run.py's source as it stands and run here, with one line changed. The
small model's call for the series' words (series_words) is not made; in its place the run's own answer when that call
fails, no words and no table picked ("the niche's own words are used alone"). That is the one difference from a paid
run, which may offer more series after the niche's own; the niche's own series, their order and the trends a run is
told to write on them do not depend on it. The script stops if the block is not found as expected.

No model is called and the process holds no model key. The tables are read, never written.

Usage (the corrected copies chain 905's runs read in place of three tables, as its run_local.sh sets):
  THESIS_TABLE_OVER=C:/Users/Shared/Documents/erw-w2/runs/c875/tables \
  python runs/c906/ready_series.py --in-dir C:/Users/Shared/Documents/erw/warehouse/output \
      --c905 docs/state/c905/ready --out docs/state/c906/ready
"""
import argparse
import csv
import datetime as dt
import importlib.util
import os
import re
import shutil
import sys
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for k in [k for k in os.environ if "ANTHROPIC" in k or k.endswith("_API_KEY") and "EIA" not in k]:
    os.environ.pop(k)      # no model key in this process
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import run as rn  # noqa: E402

ft, sr = rn.ft, rn.sr

# The geography chain 905's runs gave each niche; a niche it did not run is asked for the United States
GEOGRAPHY = {"curtailment_surplus": "California, United States"}
# The events stores chain 905 built for its runs (runs/c905/events, read on primary pages by paid calls before the key's limit)
STORES = os.path.join(ROOT, "runs", "c905", "events")

START = "    own_ids_ = [f[\"id\"] for f in fit[\"drawable\"] + fit[\"fits\"]] if fit[\"how\"] == \"listed\" else []\n"
END = "    today = dt.date.today()\n"
CALL = "    words, picked = series_words(r, niche, log, table_list(cat, us_geo(geography)), geography)\n"
NO_CALL = "    words, picked = [], []      # chain 906: the small call not made; the run's own answer when it fails\n"
CAT_LINES = [
    "    cat = [e for e in cat if not HELD_SERIES.search(f\"{e['id']} {e.get('title', '')}\")]",
    "    cat = [e for e in cat if not NOT_SHOWN_SUBJECT.search(f\"{e['id']} {e.get('title', '')}\".replace(\"_\", \" \"))]",
    "    fit = ft.check(niche, cat, dt.date.today(), TABLE_DIR or ip.OUT_DIR)",
]


def the_block():
    """execute_market's offered-series block, from run.py's source, with the small call replaced."""
    src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
    fn = src.index("def execute_market(")
    a = src.index(START, fn)
    b = src.index(END, a)
    block = src[a:b]
    for ln in CAT_LINES:
        if src[fn:a].count(ln) != 1:
            sys.exit(f"run.py changed: the line {ln.strip()!r} is not before the block once; read it before using this script")
    if block.count(CALL) != 1:
        sys.exit("run.py changed: the series_words call is not in the block once; read it before using this script")
    return textwrap.dedent(block.replace(CALL, NO_CALL)), a, b


def offered(niche, geography, cat_all, today, in_dir, code):
    cat = [e for e in cat_all if not rn.HELD_SERIES.search(f"{e['id']} {e.get('title', '')}")]
    cat = [e for e in cat if not rn.NOT_SHOWN_SUBJECT.search(f"{e['id']} {e.get('title', '')}".replace("_", " "))]
    fit = ft.check(niche, cat, today, in_dir)
    ns = dict(vars(rn))
    ns.update({"cat": cat, "fit": fit, "niche": niche, "geography": geography, "r": None, "log": lambda *a, **k: None})
    exec(code, ns)      # the run's own code (the_block), not a copy typed here
    return fit, cat, ns


def chart_module(in_dir, day):
    spec = importlib.util.spec_from_file_location("ready905", os.path.join(ROOT, "runs", "c905", "ready.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.TABLE_DIR, m.DAY = in_dir, day
    return m


def same_csv(a, b):
    if not (os.path.exists(a) and os.path.exists(b)):
        return None
    ra = open(a, encoding="utf-8").read().replace("\r", "")
    rb = open(b, encoding="utf-8").read().replace("\r", "")
    if ra == rb:
        return "the same values as chain 905's build"
    la, lb = ra.strip().split("\n")[1:], rb.strip().split("\n")[1:]
    added = [x for x in la if x not in lb]
    gone = [x for x in lb if x not in la]
    return f"CHANGED since chain 905's build: {len(added)} values new or changed, {len(gone)} of its values not here (read both)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--c905", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc)
    today, day = now.date(), now.date().isoformat()
    code, s0, s1 = the_block()
    # as run.py's main sets them from --in-dir: table_about reads the tables' headers from TABLE_DIR (the first build
    # of 22:21 left it unset, and every "What the tables hold" line was empty)
    rn.TABLE_DIR = rn.tb.TABLE_DIR = os.path.abspath(a.in_dir)
    over = os.environ.get("THESIS_TABLE_OVER", "")
    cat_all = sr.catalog(a.in_dir)
    ranked = ft.rank([e for e in cat_all if not rn.HELD_SERIES.search(f"{e['id']} {e.get('title', '')}")
                      and not rn.NOT_SHOWN_SUBJECT.search(f"{e['id']} {e.get('title', '')}".replace("_", " "))], today, a.in_dir)
    fits = [r for r in ranked if r["ok"]]
    cm = chart_module(a.in_dir, day)
    old = {d.split("_", 1)[1]: os.path.join(a.c905, d) for d in os.listdir(a.c905) if os.path.isdir(os.path.join(a.c905, d))}
    stores = os.listdir(STORES) if os.path.isdir(STORES) else []
    os.makedirs(a.out, exist_ok=True)
    index = []
    for n, r0 in enumerate(fits, 1):
        key, niche = r0["key"], r0["name"]
        geo = GEOGRAPHY.get(key, "United States")
        fit, cat, ns = offered(niche, geo, cat_all, today, a.in_dir, code)
        near, order_ = ns["near"], ns["order_"]
        mine, measure_of = ns["mine_"], ns["measure_of"]
        d = os.path.join(a.out, f"{n:02d}_{key}")
        os.makedirs(d, exist_ok=True)
        trend_of = {w: k for k, w in enumerate(order_, 1)}
        with open(os.path.join(d, "series_offered.csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["w", "series_id", "title", "table_or_source", "unit", "span_or_freq", "own_series", "measure", "trend_told", "values_held"])
            for i, e in enumerate(near, 1):
                w.writerow([f"W{i}", e["id"], e["title"], e.get("table") or e["source"], e.get("unit") or "",
                            e.get("span") or e["freq"], "yes" if e["id"] in mine else "", measure_of.get(e["id"], ""),
                            trend_of.get(i, ""), e.get("n", "")])
        empty = [n_ for n_ in ns["held"] if os.path.exists(os.path.join(a.in_dir, n_ + ".csv")) and not rn.table_about(n_, full=True)]
        if empty:
            sys.exit(f"{niche}: no words for the tables {empty}, though they are on disk: read table_about before using this")
        text = (ns["own_rule"] + "\n\nThe series:\n" + (ns["near_lines"] or "none") + "\n\nWhat the tables hold:\n"
                + (ns["table_lines"] or "none"))
        with open(os.path.join(d, "series_offered.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(f"# {niche}, geography {geo}: what a run's writer reads below its fixed instructions (warehouse/thesis/run.py,\n"
                    f"# execute_market), built {day} with no model call by runs/c906/ready_series.py. The small call for the series'\n"
                    "# words is not made: a paid run may offer more series after the niche's own. Below the line, word for word.\n"
                    "# ----\n" + text + "\n")
        # the charts, read again from today's tables
        L = [f"# {niche}", "", f"Its own question: {fit['question']}", "",
             f"Fit check of {day} (run's catalog, held grids and battery or storage series not offered): fits, "
             f"{len(fit['drawable'])} series a run can draw of {len(fit['fits'])} that fit. Geography for a run: {geo}.", "",
             "## The series a run offers its writer", "",
             f"- {len(near)} series, {sum(1 for e in near if e['id'] in mine)} of them the niche's own (marked with their measure): "
             "`series_offered.csv`; the writer's text word for word: `series_offered.txt`.",
             "- The writer is told: " + (", ".join(f"trend {k} on [W{w}] (`{near[w - 1]['id']}`)" for k, w in enumerate(order_, 1))
                                         if len(order_) >= 2 else "no trend order (fewer than two drawable own series)") + ".",
             "- Built without the small call for the series' words: a paid run makes it (about one cent) and may offer more series "
             "after the niche's own; the niche's own series and the trends above do not depend on it.", "",
             "## The charts a run can draw", ""]
        by_id = {e["id"]: e for e in cat}
        charts = 0
        values = []      # every chart's values in one long table: series_values.csv
        for i, f_ in enumerate(fit["drawable"], 1):
            e = by_id.get(f_["id"])
            prev = os.path.join(old.get(key, ""), f"chart_{i}.csv")
            if e is None:
                L.append(f"- Chart {i}: `{f_['id']}` is not in the catalog today; not drawn")
                continue
            if e.get("source") != "ERW":
                for ext in ("csv", "svg", "py", "do"):
                    p = os.path.join(old.get(key, ""), f"chart_{i}.{ext}")
                    if os.path.exists(p):
                        shutil.copyfile(p, os.path.join(d, f"chart_{i}.{ext}"))
                old_csv = os.path.join(old.get(key, ""), f"chart_{i}.csv")
                if os.path.exists(old_csv):
                    with open(old_csv, encoding="utf-8") as fh_:
                        values += [[i, f_["id"], e.get("title") or "", e.get("unit") or "", r_["period"], r_["value"]] for r_ in csv.DictReader(fh_)]
                L.append(f"- Chart {i}: `{f_['id']}`, read from an outside API: chain 905's files of 13:00 UTC copied, not asked "
                         "again (no request from this window); a run asks the API itself")
                charts += 1
                continue
            pts, how, src = cm.write_chart(d, i, e, a.in_dir, day)
            values += [[i, f_["id"], e.get("title") or "", e.get("unit") or "", p_, int(v_) if v_ == int(v_) else v_]
                       for p_, v_ in pts]      # as chart_N.csv writes a whole number
            charts += 1
            L.append(f"- Chart {i}: {e.get('title') or f_['id']}. `{f_['id']}`, {len(pts)} values, {pts[0][0]} to {pts[-1][0]}; "
                     f"{how}; {same_csv(os.path.join(d, f'chart_{i}.csv'), prev) or 'chain 905 has no build of it'}")
            # the sentence a run writes in code from the drawn series (run.py, series_sentence), as it pulls it (sr.pull)
            s_ = sr.pull(dict(e), sr.Count(None), a.in_dir)
            L.append(f"  - The sentence a run writes in code from this series when the writer's own do not state its latest "
                     f"value (run.py, series_sentence): \"{rn.series_sentence(s_)}\"")
            if over and os.path.exists(os.path.join(over, e["table"] + ".csv")):
                L.append(f"  - Read from the corrected copy `{os.path.relpath(over, ROOT).replace(os.sep, '/')}/{e['table']}.csv`, as chain "
                         "905's runs read it (row 58 of `docs/state/landing_request_window2.md`, a table fix for window 1, not landed). "
                         "A run started from the site sets no override and reads the warehouse's own table, whose values differ: "
                         "`runs/c906/override_effect.out`.")
        with open(os.path.join(d, "series_values.csv"), "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["chart", "series_id", "title", "unit", "period", "value"])
            w.writerows(values)
        L.insert(L.index("## The charts a run can draw") + 2, "Every chart's values in one long table: `series_values.csv` (chart, series id, title, unit, period, value).")
        L.insert(L.index("## The charts a run can draw") + 3, "")
        has_store = [s for s in stores if s.startswith("events_") and not s.endswith("_pages.json")
                     and re.sub(r"[^a-z0-9]+", "-", niche.lower()).strip("-")[:40] in s]
        L += ["", "## What a run still needs", "",
              "- The writer: the two structure calls, then the checks that call the model. None can be made until the key returns "
              "(1 January 2027).",
              "- The research: the run's searches for the market, its companies and the last twelve months are paid calls. "
              + (f"An events store from chain 905 is ready (`runs/c905/events/{has_store[0]}`, read on primary pages before the key's "
                 "limit): a run takes it with `--events-from`. The block of the year's events a run would give its writer, made by the run's "
                 "own functions (`runs/c906/ready_events.py`): `events_offered.txt`." if has_store else
                 "No events store has been built for this niche: the stage before the writer needs the key too."), ""]
        with open(os.path.join(d, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(L) + "\n")
        index.append(f"| {n} | {niche} | {len(fit['drawable'])} | {charts} | {len(near)} | "
                     f"{sum(1 for e in near if e['id'] in mine)} | {'yes' if has_store else 'no'} | `{os.path.basename(d)}/` |")
        print(f"{n:02d} {key}: {charts} charts, {len(near)} offered, trends told {order_}, store {'yes' if has_store else 'no'}")
    head = ["# Part D: the niches that fit, ready for their writer (chain 906, " + day + ")", "",
            "Written by `runs/c906/ready_series.py` with no model call, on the tables of the data machine read in place"
            + (f" and the corrected copies of `{os.path.relpath(over, ROOT).replace(os.sep, '/')}` (as chain 905's runs read them)" if over else "")
            + ". For each niche the fit check passes: the series a run offers its writer, in its order and word for word, and each "
            "chart a run can draw, read again and compared with chain 905's build (`docs/state/c905/ready/`).", "",
            "| # | Niche | Drawable | Charts ready | Series offered | Own series | Events store | Folder |",
            "|---:|---|---:|---:|---:|---:|---|---|"]
    refused = [r["name"] for r in ranked if not r["ok"]]
    tail = ["", f"Refused by the fit check today ({len(refused)}): " + "; ".join(refused) + ". Their refusals are in chain 905's build.", "",
            f"The offered series are the run's own code (`warehouse/thesis/run.py`, execute_market, characters {s0} to {s1} of its "
            "source), run here with the small call for the series' words replaced by the run's answer when that call fails.", "",
            "Checked apart by `runs/c906/check_offered.py` (its output beside it, `runs/c906/check_offered*.out`): for each niche, "
            "`execute_market` itself is called with a stand-in for the model that refuses the small call and stops the run at its "
            "first research call, capturing its text; nothing is sent. The series list the run gives must be the list in "
            "`series_offered.txt`, line for line.", "",
            "Each chart's own Python file (`chart_N.py`: the table alone, no ERW code) is run on its table by "
            "`runs/c906/repro_charts.py` (output `runs/c906/repro_charts.out`) and must give its `chart_N.csv` byte for byte; a chart "
            "read from an outside API needs that API's key and is not run.", "",
            "What a run still needs when the key returns: its writer (the two structure calls and the checks that call the model), "
            "the small call for the series' words (it may add series after the niche's own), and its research. "
            f"{sum(1 for x in index if '| yes |' in x)} of the niches have an events store from chain 905; the rest have none, and "
            "building one is paid calls too.", "",
            "The command that runs each niche, written out and not run: `run_commands.md` (by `runs/c906/run_commands.py`). "
            "The events block a run would give its writer today, for the niches with a store: `NN_key/events_offered.txt` "
            "(by `runs/c906/ready_events.py`)."]
    with open(os.path.join(a.out, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(head + index + tail) + "\n")
    print(f"{len(fits)} niches fit; {len(refused)} refused")


if __name__ == "__main__":
    main()
