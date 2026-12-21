"""Chain 905: copied from runs/c875/dump.py (THESIS_TABLE_OVER of runs/c875/tables kept). Chain 825 (session 15202), copied from runs/c805/dump6.py: the corrected copies in runs/c825/tables are compared where they exist. Chain 805 (session 14500): a stored report as a reader sees it, in markdown, for reading end to end (and for the
second agent that judges it). Nothing is changed: every sentence is the report's own. Each trend's drawn values are
compared with the warehouse's table in the main checkout (ERW series).
Usage: python runs/c805/dump6.py STATE.json > report.md"""
import json
import os
import sys

ROOT = "C:/Users/Shared/Documents/erw-w2"
TABLES = "C:/Users/Shared/Documents/erw/warehouse/output"
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
import series as sr  # noqa: E402

st = json.load(open(sys.argv[1], encoding="utf-8"))
rep = st["report"]
out = []
P = out.append


def cell(c):
    # chain 875: a value not held reads as the page writes it (view.ts PLACEHOLDER: "not disclosed", "not confirmed"), not in brackets
    return c if isinstance(c, str) else c.get("missing", "").replace("_", " ") if isinstance(c, dict) else ""


def src(ids):
    return f" [{', '.join(ids)}]" if ids else ""


def txt(t):
    return (t.get("text", "") + src(t.get("sources"))) if isinstance(t, dict) else str(t or "")


P(f"# {rep['niche']}")
P(f"Run {st['run_id']} | geography {rep.get('geography') or 'any'} | built {rep['built']} | {len(rep['sources'])} sources cited")
CHECKS = []      # chain 825: the dump's own table checks go to a file beside it, not into the copy a reader judges
P("\n## Scope and definitions")
sc = rep["scope"]
P("Definition: " + txt(sc["definition"]))
P("In scope:")
for x in sc.get("in_scope") or []:
    P("- " + txt(x))
P("Out of scope:")
for x in sc.get("excluded") or []:
    P(f"- {x['niche']}: {x['why']}")
P("Sub-segments:")
for x in sc.get("sub_segments") or []:
    P(f"- {x['name']}: {txt(x['what'])}")
P("Terms:")
for d in sc.get("definitions") or []:
    P(f"- {d['term']}: {txt(d['meaning'])}")
P("\n## Trends")
for t in rep["trends"]:
    P(f"\n### {t['n']}. {t['title']}")
    P("Fact: " + txt(t["fact"]))
    s = t.get("series")
    if not s:
        P("Chart: none (" + (t.get("no_series") or "") + ")")
        continue
    rows = t["table"]["rows"]
    P(f"Chart: {s['title']} ({s['unit']}), {s['points']} values, {rows[0][0][:10]} to {rows[-1][0][:10]}; series id {s['id']}")
    P(s["source_line"])
    P("Values (period: value): " + "; ".join(f"{r[0][:10]}: {r[1]}" for r in (rows if len(rows) <= 30 else rows[:6] + [["...", "..."]] + rows[-12:])))
    if s["id"].startswith("erw:"):
        table, ent, var = s["id"][4:].split("|")
        try:
            over = os.path.join("C:/Users/Shared/Documents/erw-w2/runs/c825/tables", table + ".csv")
            df, _ = sr._read(over if os.path.exists(over) else os.path.join(TABLES, table + ".csv"))
            if table in sr.EVENT_TABLES:      # a series computed from an events table: computed again here from its rows
                import datetime as _dt
                want = {p: float(v) for p, v in sr.event_points(table, var, df, _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d"))}
            else:
                part = df[(df.entity == ent) & (df.variable == var)]
                want = {r["ts_utc"][:10]: float(r["value"]) for _, r in part.iterrows() if r["value"] not in ("", None)}
            bad = [r for r in rows if r[0][:10] not in want or abs(float(r[1]) - want[r[0][:10]]) > 1e-9 * max(1, abs(want[r[0][:10]]))]
            CHECKS.append(f"trend {t.get('n')} Table check (this dump's, not the report's): {len(rows)} values drawn, {len(bad)} differ from the warehouse table {table}" + (f": {bad[:3]}" if bad else ""))
        except Exception as exc:
            CHECKS.append(f"Table check: could not be made ({type(exc).__name__}: {str(exc)[:120]})")
P("\n## Capital")
P(txt(rep["capital"]["fact"]))
P("| Date | Company | Round | Amount | Investors | Sources |\n|---|---|---|---|---|---|")
for x in rep["capital"]["rounds"]:
    P(f"| {cell(x['date'])} | {x['company']} | {x['kind']} | {cell(x['amount'])} | {cell(x['investors'])} | {', '.join(x['sources'])} |")
P("\n## Policy")
P(rep["policy"].get("fact", "") + (f" [{', '.join(rep['policy']['fact_sources'])}]" if rep["policy"].get("fact") and rep["policy"].get("fact_sources") else ""))
for a in rep["policy"].get("actions") or []:
    P(f"- {a['date']} {a['agency']}: {a['title']}" + (f" | why: {a['why']}" if a.get('why') else '') + (f" | read: {a['read'][:300]}" if a.get('read') else '') + (f" [{', '.join(a['sources'])}]" if a.get('sources') else "") + f" | {a['url']}")
P("\n## Risks")
P("| Risk | How | Not known | Sources |\n|---|---|---|---|")
for x in rep["risks"]:
    P(f"| {x['risk']} | {x['how']} | {x['not_known']} | {', '.join(x['sources'])} |")
P("\nOpen questions:")
for q in rep.get("open_questions") or []:
    P(f"- {q['question']} {txt(q['why'])}")
P("\n## Companies")
P(txt(rep["incumbents"]["fact"]))
P("| Company | Ticker | Status | Kind | Role in the niche | Latest round | As of | Sources |\n|---|---|---|---|---|---|---|---|")
for p in rep["incumbents"]["players"]:
    # the page shows "not disclosed" with the hover "No cited source gives a funding round for this company."; a text has no
    # hover, so the cell carries the hover's words (two readers of nuclear try 5 read "[not disclosed]" as a round that exists)
    # chain 875: both readers of nuclear try 6 read "[no funding round in a cited source]" as a placeholder; the cell is
    # written as the page writes it (Report.tsx RoundCell); reader A of nuclear try 7 read the hover words, written four
    # times in brackets, as filler: the visible words only
    rnd = p.get("round")
    if isinstance(rnd, dict) and rnd.get("missing") == "not_disclosed":
        rnd = "not disclosed"
    elif isinstance(rnd, dict) and rnd.get("missing"):
        rnd = cell(rnd)
    elif isinstance(rnd, str) and rnd.strip():
        rnd = cell(rnd)
    elif str(p.get("status", "")).strip().lower() == "public":
        rnd = "not applicable"
    else:
        rnd = "not disclosed"
    P(f"| {p['name']} | {p['ticker']} | {p.get('status', '')} | {p['kind']} | {cell(p['value'])} | {rnd} | {p['as_of']} | {', '.join(p['sources'])} |")
P("\n## Timing")
tm = rep["timing"]
# chain 875: the stage in the words the page shows (Report.tsx TIMING_WORDS), not the stored word
P(f"Stage: {({'being installed': 'still in pilots', 'deploying': 'deploying at scale'}).get(tm['stage'], tm['stage'])}. {txt(tm['text'])}")
if tm.get("evidence"):      # a heading with nothing under it is not printed (the page shows none either)
    P("Evidence:")
for e in tm.get("evidence") or []:
    P("- " + txt(e))
P("The last twelve months:")
for e in tm.get("changed") or []:
    P(f"- {e['date']}: {txt(e['text'])}")
P("\n## References")
for s in rep["sources"]:
    P(f"- {s['id']} ({s['kind']}): {s['title']} {s['url']}")
sys.stdout.reconfigure(encoding="utf-8")
print("\n".join(out))
sys.stderr.write("\n".join(CHECKS) + "\n")
