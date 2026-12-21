"""Chain 950 (session 28004): a finished report held against the niche's two lists, the companies
(warehouse/thesis/lists/companies/<key>.json) and the year's events and laws (warehouse/thesis/lists/events/<key>.json).

Energy Research Warehouse (ERW). No model call, no network, nothing written: the lines are for a person who has just
run a report and wants to know, before any reader is paid, what the store already held that the report does not tell.
No run reads the two lists yet (docs/state/c950/mends.md, Parts C and D); this is the check that needs no ruling.

    python warehouse/thesis/eval/after_run.py --key lng --report PATH     # one report: a stored .md, or the tool's .json
    python warehouse/thesis/eval/after_run.py                             # the nine niches' last stored tries, as a table

For the companies it is company_list.check_report: the list's companies the report's table lacks, the blank cells the
list fills, the plants whose owner the table lacks. For the year it says, of the list's events, which the report tells
(the same sentence, a sentence a reader's pass joined to it, or one event by the builder's rules of one telling; a
line tells one event) and
which it does not, each with its present state; and which of the report's lines the list does not hold: those are new
to the store, and are read into it by the events stage, not by this script. A match is made by rule: a line the rule
misses is printed as not told, so the lines are a reader's work list and not a verdict. A report's line that names a
held grid beside a figure is counted and not printed.

Exit 0; 2 when the niche has no list or the report cannot be read.
"""

import argparse
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))


def _load(name, path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


yb = _load("erw_thesis_year_lists", os.path.join(HERE, "year_lists.py"))
yl, bl, ev = yb.yl, yb.bl, yb.ev
cl, stored = bl.cl, bl.stored


def read_report(path):
    """A report and its text: the tool's own JSON (the report itself, or an object that holds it under "report"), or a
    stored markdown file in the form chain 930 kept."""
    text = open(path, encoding="utf-8").read()
    if path.lower().endswith(".json"):
        d = json.loads(text)
        return (d.get("report") if isinstance(d, dict) and isinstance(d.get("report"), dict) else d), ""
    return stored.read(text), text


def lines_of(key, path, rep, text, companies, shared):
    """The report's own lines of the year (its twelve months and its Policy rows), each as an event in the store's form."""
    out = []
    for c in yb.candidates(key, [(path, rep, text)], companies):
        if c["from"] != path:      # the packet's events are the list's, not this report's
            continue
        out.append({"date": c["date"], "what": c["what"], "kind": c["kind"], "rank": 3, "parties": yb.parties_of(c["what"], c["agency"], companies, shared),
                    "sources": [{"url": s["url"], "title": s.get("title") or "", "passages": []} for s in c["srcs"]], "law": c["law"], "said": c["said"]})
    return out


def _flat(t):
    return re.sub(r"\s+", " ", t or "").strip()


def same_words(e, line, joined):
    """A report's line is a list's event word for word, or a sentence a reader's pass joined to it."""
    if _flat(line["what"]) == _flat(e["what"]) or _flat(line["said"]) == _flat(e["said"]):
        return True
    return any(line["date"] == d and line["what"].startswith(w) for d, w in joined.get((e["date"], e["what"]), []))


def by_rule(e, line, companies, shared):
    """One event by the stage's rule and the builder's."""
    try:
        return bool(ev.same_event(e, line) or yb.one_telling(e, line, companies, shared))
    except (KeyError, TypeError, ValueError):      # a line with no date or no page is no telling of anything
        return False


def event_of(line, events, path, joined, companies, shared):
    """The one event of the list a report's line tells, or None. A line tells one event, as in the builder: the event
    with its words first, then the first event the rules call the same, one this report is already known to tell
    before another."""
    for e in events:
        if same_words(e, line, joined):
            return e
    hits = [e for e in events if by_rule(e, line, companies, shared)]
    return next((e for e in hits if path in e["told_in"]), hits[0] if hits else None)


def year(key, rep, path, text=""):
    """The report against the year list: {"told": [events], "not_told": [events], "new": [lines], "held_back": n}."""
    lst = yl.load(key)
    if lst is None:
        raise ValueError(f"no year list for {key}")
    companies = [c["name"] for c in (cl.load(key) or {}).get("companies") or []]
    shared = yb.shared_words(companies) | {w.lower() for w in re.findall(r"[A-Za-z]+", lst["niche"])}
    lines = lines_of(key, path, rep, text, companies, shared)
    joined = {}
    for x in lst.get("by_hand") or []:
        if "same" in x:
            kept = next((e for e in lst["events"] if e["date"] == x["same"][0] and e["what"].startswith(x["same"][1])), None)
            if kept:
                joined.setdefault((kept["date"], kept["what"]), []).append(tuple(x["joined"]))
    used, hit = set(), set()
    for i, line in enumerate(lines):
        e = event_of(line, lst["events"], path, joined, companies, shared)
        if e is not None:
            used.add(i)
            hit.add(id(e))
    # a stored report the list was built from is told what the list's own record says it tells
    told = [e for e in lst["events"] if id(e) in hit or path in e["told_in"]]
    not_told = [e for e in lst["events"] if not (id(e) in hit or path in e["told_in"])]
    head = lambda d, w: (d, " ".join(re.findall(r"[a-z0-9]+", w.lower())[:8]))
    left = {head(x["date"], x["what"]) for x in lst.get("left_out") or []}
    rest = [line for i, line in enumerate(lines) if i not in used]
    held_back = sum(1 for line in rest if yb.held_figure(line["what"]))
    new = [line for line in rest if not yb.held_figure(line["what"]) and head(line["date"], line["what"]) not in left]
    return {"told": told, "not_told": not_told, "new": new, "held_back": held_back,
            "left_out_again": sum(1 for line in rest if not yb.held_figure(line["what"]) and head(line["date"], line["what"]) in left)}


def companies_of(key, rep):
    lst = cl.load(key)
    if lst is None:
        raise ValueError(f"no company list for {key}")
    return cl.check_report(rep, lst), lst


def state_words(e):
    st = e["state"]
    if st["is"] == "followed":
        return f"followed on {st['date']}"
    return {"final": "final", "open": f"open ({st.get('by')})", "not known": "not known"}[st["is"]]


def page(key, rep, path, text=""):
    """The lines for one report: what the two lists hold that it does not tell."""
    comp, clist = companies_of(key, rep)
    y = year(key, rep, path, text)
    lst = yl.load(key)
    out = [f"{lst['niche']}: {os.path.basename(path)} against the store's two lists (chain 950)", "",
           f"Companies: the list holds {len(clist['companies'])}; the report's table lacks {len(comp['absent'])}, leaves blank {len(comp['blank'])} cell(s) the list fills, "
           f"and lacks the owner of {len(comp['plants'])} plant(s) the list gives."]
    out += [f"  absent: {n}" for n in comp["absent"]]
    out += [f"  blank {cell} of {n}: the list has {v}" for n, cell, v in comp["blank"]]
    out += [f"  plant {p}: the list gives {o}, which the table lacks" for p, o in comp["plants"]]
    out += ["", f"The year: the list holds {len(lst['events'])} events; the report tells {len(y['told'])} and does not tell {len(y['not_told'])}."]
    out += [f"  not told: rank {e['rank']}, {yl.head_of(e, 14)} [{state_words(e)}]" for e in y["not_told"]]
    gaps = [e for e in y["told"] if e["state"]["is"] in yl.GAP_STATES]
    out += ["", f"Told by the report, and with no present state in the list ({len(gaps)}): read what the report now says of each."]
    out += [f"  {yl.head_of(e, 14)} [{state_words(e)}]" for e in gaps]
    out += ["", f"Lines of the report the list does not hold ({len(y['new'])}): new to the store, to be read into it by the events stage."]
    out += [f"  {line['date']} {' '.join(line['what'].split()[:16])}" for line in y["new"]]
    if y["left_out_again"]:
        out.append(f"  and {y['left_out_again']} line(s) the list left out with a reason (no primary page, no page, a date outside the twelve months)")
    if y["held_back"]:
        out.append(f"  and {y['held_back']} line(s) that name a held grid beside a figure: not printed")
    return "\n".join(out)


def table():
    """The nine niches' last stored tries against the two lists."""
    head = ["Niche", "Last try", "Companies in the list", "absent from its table", "blank cells the list fills", "plants' owners its table lacks",
            "Events in the list", "told", "not told", "its lines the list does not hold"]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    tot = [0] * 8
    for k in yb.KEYS:
        path, rep, text = bl.tries(k)[-1]
        comp, clist = companies_of(k, rep)
        y = year(k, rep, path, text)
        row = [len(clist["companies"]), len(comp["absent"]), len(comp["blank"]), len(comp["plants"]), len(y["told"]) + len(y["not_told"]), len(y["told"]), len(y["not_told"]), len(y["new"])]
        tot = [a + b for a, b in zip(tot, row)]
        lines.append(f"| {yb.NUMBER[k]} {yl.load(k)['niche']} | {os.path.basename(path)[:-3]} | " + " | ".join(str(v) for v in row) + " |")
    lines.append("| **All nine** | | " + " | ".join(f"**{v}**" for v in tot) + " |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--key", choices=yb.KEYS, help="the niche's key")
    ap.add_argument("--report", metavar="PATH", help="a finished report: a stored .md, or the tool's .json")
    args = ap.parse_args()
    if bool(args.key) != bool(args.report):
        sys.stderr.write("give --key and --report together, or neither for the table of the last stored tries\n")
        return 2
    if not args.key:
        sys.stdout.write(table() + "\n")
        return 0
    try:
        rep, text = read_report(args.report)
        rel = os.path.relpath(os.path.abspath(args.report), REPO).replace("\\", "/")
        sys.stdout.write(page(args.key, rep, rel if not rel.startswith("..") else args.report, text) + "\n")
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write(f"{type(exc).__name__}: {exc}\n")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
