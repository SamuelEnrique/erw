"""Chain 930 (window 2, session 22200): the writer's packet of Way 1, with no model call.

warehouse/thesis/run.py's execute_market is called with a stand-in for the model, as runs/c906/check_offered.py calls it:
nothing leaves the process. The run's paid research passes are not made (each returns no text, as a pass that found
nothing), so the notes the writer reads are what the run gives it with no paid call: the events store's block, when the
niche has a store, and the store's pages as numbered sources with their passages. Each of the writer's calls is captured
word for word as the run builds it:

  A  structure (scope, trends, timing, the policy sentence, open questions): its system text, its message (the notes,
     the numbered sources, the warehouse sources) and its instructions (with the series list and what the tables hold)
  B  structure (capital, companies, risks): its instructions, built on a placeholder of call A's answer
  C  write (the trends' Facts and titles, timing, capital, companies): with each drawn series as the run describes it
     to its writer (its values), on placeholders of A's and B's answers
  D  policy pick: the candidates of the ERW table policy_actions, as the run lists them

The answers a call would give are placeholders ("(your ...)") so that the run goes on to the next call; the packet
says so. The run stops at call D. Usage:

  THESIS_TABLE_OVER=C:/Users/Shared/Documents/erw-w2/runs/c875/tables \\
  python runs/c930/packet.py --niche "US LNG export terminals" --geo "United States" \\
      [--events-from runs/c905/events/....json] --in-dir C:/Users/Shared/Documents/erw/warehouse/output --out FILE.md
Exit 0 the packet written, 2 the run did not reach call D.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for k in [k for k in os.environ if "ANTHROPIC" in k]:
    os.environ.pop(k)
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import run as rn  # noqa: E402

CAPT = []


class Reached(Exception):
    pass


class NoModel:
    def create(self, **kw):
        raise RuntimeError("no model call in this packet")


class Stand(rn.tb.Researcher):
    """The researcher's state execute_market reads; every call is captured and none is sent."""

    def __init__(self):
        self.client = type("C", (), {"messages": NoModel()})()
        self.model, self.price, self.max_usd = "(the run's writer model)", (0, 0), 1.0
        self.log = lambda *a, **k: None
        self.cost, self.calls, self.searches = 0.0, 0, 0
        self.sources, self.erw = {}, []
        self.partial = self.fit = self.year_events = None
        self.status_found = {}

    def guard(self, what):
        pass

    def charge(self, *a, **k):
        raise RuntimeError("no charge: no call was made")

    def research(self, what, system, prompt, *a, **k):
        CAPT.append({"kind": "research", "what": what})
        return ""

    def structure(self, what, system, notes, schema, model=None):
        src = self.source_list()
        msg = (f"Research notes (bracketed ids are the sources each passage cites):\n{notes}\n\nNumbered web sources "
               f"(id, title, URL, the passages cited from each):\n{src}\n\nWarehouse sources (id, tool, table, result):\n"
               f"{self.erw_list()}")
        CAPT.append({"kind": "structure", "what": what, "system": rn.tb.STRUCT_SYSTEM + rn.tb.VOICE_NOTE, "message": msg,
                     "instructions": system, "schema": schema})
        if "scope, trends" in what:
            order = [int(w) for w in re.findall(r"trend \d+ on \[W(\d+)\]", system)] or [1, 2, 3]
            return {"scope": {"definition": "(your definition)", "definition_sources": [],
                              "in_scope": [{"item": "(your in-scope items)", "sources": []}],
                              "out_of_scope": [{"item": "(your out-of-scope items)", "why": "(why)"}],
                              "sub_segments": [{"name": "(your sub-segments)", "what": "(what)", "sources": []}],
                              "definitions": []},
                    "trends": [{"title": f"(your title of trend {k})", "claim": f"(your claim of trend {k})", "sources": [],
                                "measure": "", "series": f"W{w}"} for k, w in enumerate(order, 1)],
                    "timing": {"stage": "not clear from the sources", "evidence": [], "changed": []},
                    "policy_fact": "", "open_questions": []}
        return {"capital": {"fact": "", "fact_sources": [], "rounds": []},
                "incumbents": {"fact": "", "fact_sources": [], "players": []}, "risks": {"risks": []}}


def ask_json(r, what, system, user, schema, model=None, max_tokens=8000):
    if what.startswith("classify: the words") or what.startswith("classify: a series"):
        CAPT.append({"kind": "small", "what": what})
        raise RuntimeError("the small call is not made in this packet")
    CAPT.append({"kind": "ask", "what": what, "system": system, "message": user, "schema": schema})
    if what.startswith("classify: policy"):
        raise Reached(what)
    if what.startswith("write:"):
        return {"trends": [{"n": k, "fact": "(your Fact)", "title": ""} for k in range(1, 6)], "timing": "(t)", "capital": "(c)",
                "incumbents": "(i)"}
    raise RuntimeError(f"not expected: {what}")


def fields(schema, depth=0):
    """The schema's fields as an indented list (names and types), for a reader of the packet."""
    out = []
    props = schema.get("properties") or {}
    for k, v in props.items():
        t = v.get("type")
        if t == "array" and isinstance(v.get("items"), dict) and v["items"].get("properties"):
            out.append("  " * depth + f"- {k}: a list of objects with")
            out += fields(v["items"], depth + 1)
        elif t == "object":
            out.append("  " * depth + f"- {k}: an object with")
            out += fields(v, depth + 1)
        else:
            enum = f" (one of: {', '.join(v['enum'])})" if v.get("enum") else ""
            out.append("  " * depth + f"- {k}: {t if t != 'array' else 'a list of ' + str((v.get('items') or {}).get('type'))}{enum}")
    return out


def _shown(rows):
    """The first six values, the last thirteen, and between them the same month of each earlier year (a Fact's year-on-year
    comparisons; RNG try 2's reader a could not check August 2021 and August 2025 in the elided part). Gaps marked '...'."""
    head, tail = rows[:6], rows[-13:]
    month = str(rows[-1][0])[5:7]
    mid = [x for x in rows[6:-13] if str(x[0])[5:7] == month and str(x[0])[8:10] == "01"]
    out, prev = [], None
    for i, x in enumerate(head + mid + tail):
        j = rows.index(x)
        if prev is not None and j != prev + 1:
            out.append(["...", "..."])
        out.append(x)
        prev = j
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--niche", required=True)
    ap.add_argument("--geo", default="United States")
    ap.add_argument("--events-from", default=None)
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rn.TABLE_DIR = rn.tb.TABLE_DIR = os.path.abspath(a.in_dir)      # as run.py's main sets them
    rn.ask_json = ask_json
    r, lines = Stand(), []
    try:
        rn.execute_market(r, "packet-c930", a.niche, "", a.geo, lines.append, events_from=a.events_from)
        print("the run did not reach the policy pick")
        print("\n".join(lines[-20:]))
        return 2
    except Reached:
        pass
    calls = [c for c in CAPT if c["kind"] in ("structure", "ask")]
    names = {"structure (scope, trends, timing)": "A", "structure (capital, incumbents, risks)": "B",
             "write: facts, timing, capital, incumbents": "C", "classify: policy actions": "D"}
    out = [f"# The writer's packet: {a.niche} ({a.geo}), Way 1, chain 930",
           "",
           f"Built {dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')} by `runs/c930/packet.py` with no model call: "
           "Thesis Builder's own run (`warehouse/thesis/run.py`, execute_market) was called with a stand-in for the model, and "
           "each call its writer is given is below, word for word as the run built it. The run's paid research passes were "
           "not made (" + "; ".join(c["what"] for c in CAPT if c["kind"] == "research") + "), so the notes hold "
           + ("only the events store's block (`" + os.path.relpath(a.events_from, ROOT).replace(os.sep, "/") + "`) and its pages as "
              "numbered sources" if a.events_from else "nothing: this niche has no events store") + ". "
           "The small call for the series' words was not made (the run goes on with the niche's own words, as when it fails). "
           "Calls B and C are built on placeholders of the answers before them, written \"(your ...)\": the writer fills "
           "them with its own answers to the calls before.",
           ""]
    skipped = [c["what"] for c in calls if c["what"] not in names]
    for c in calls:
        if c["what"] not in names:
            continue
        k = names[c["what"]]
        out.append(f"## Call {k}: {c['what']}")
        out.append("")
        out.append("### System text")
        out.append("")
        out.append("```text\n" + c["system"].strip() + "\n```")
        out.append("")
        if c["kind"] == "structure":
            msg = c["message"].replace("\n\nSecond pass (companies, the last twelve months, open questions):\n", "\n")
            out.append("### Message, part 1: the material")
            out.append("")
            out.append("```text\n" + msg.strip() + "\n```")
            out.append("")
            out.append("### Message, part 2: the instructions")
            out.append("")
            out.append("```text\n" + c["instructions"].strip() + "\n```")
        else:
            out.append("### Message")
            out.append("")
            out.append("```text\n" + c["message"].strip() + "\n```")
        out.append("")
        out.append("### The answer's fields (its JSON schema, as a list)")
        out.append("")
        out += fields(c["schema"])
        out.append("")
    if skipped:
        out.append("Calls captured and not shown (a repeat or a check): " + "; ".join(skipped))
        out.append("")
    # the chart blocks the run prints under each drawn trend, made in code (not by the writer): copied as they are
    named = next((ln for ln in lines if "series named with the trends:" in ln), "")
    ids = re.findall(r"trend (\d+): (\S+?)(?:,|$)", named.split("series named with the trends:", 1)[-1])
    if ids:
        cat = {e["id"]: e for e in rn.sr.catalog(rn.TABLE_DIR, lambda *x, **y: None)}
        out.append("## The chart blocks the run prints under each drawn trend (made in code, copied as they are)")
        out.append("")
        for n, sid in ids:
            s = rn.sr.pull(cat[sid], rn.sr.Count(None), rn.TABLE_DIR, lambda *x, **y: None)
            rows = [[p, rn.plain_num(v)] for p, v in s["points"]]
            shown = rows if len(rows) <= 30 else _shown(rows)
            # a yearly series (every point on 1 January) is shown by its years, not their first days (reader b of EV try 4)
            yearly = all(str(p)[4:10] in ("", "-01-01") for p, _ in rows)
            per = (lambda p: str(p)[:4]) if yearly else (lambda p: str(p)[:10])
            out.append(f"Trend {n}:")
            out.append(f"Chart: {rn.clean(s['title'])} ({rn.clean(s['unit'])}), {len(rows)} values, {per(rows[0][0])} to {per(rows[-1][0])}; series id {sid}")
            out.append(rn.series_line(s))
            out.append("Values (period: value): " + "; ".join(f"{per(x[0]) if x[0] != '...' else x[0]}: {x[1]}" for x in shown))
            out.append("")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        # chain 900's mend of landing M: quoted titles and event lines carried em dashes, which the repository's rule 2
        # does not allow; each is written as a hyphen, as chain 900 wrote them
        f.write(("\n".join(out) + "\n").replace(chr(0x2014), "-"))
    print(f"packet written: {a.out}; calls {', '.join(names[c['what']] for c in calls if c['what'] in names)}; "
          f"{len(r.sources)} numbered sources; {sum(1 for c in CAPT if c['kind'] == 'research')} research passes not made")
    print("\n".join(ln for ln in lines if "series named" in ln or "year's events" in ln or "trend " in ln)[:3000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
