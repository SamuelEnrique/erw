"""Chain 970 (session 30003): the niche's two lists in a run. Samuel's yes of 21 December 2026 to docs/state/c950/mends.md,
Part C point 1 and Part D point 1.

Energy Research Warehouse (ERW). No model call, no network, nothing written.

THE COMPANIES (lists/companies/<key>.json) go into the notes the writer reads, before its own research: one line a
company, with what the store holds and, in words, what it does not. Each page a cell cites becomes a source of the run.
A first-hand cell (chain 975: read on the page itself and marked right by a second reader) gives the source the page's
own words as its passage. Any other cell was read in an earlier report: its words are that report's and not the page's,
so its page is a source with no passage, and the checks of the run treat a figure from it as they treat any figure no
passage holds.

THE YEAR'S EVENTS (lists/events/<key>.json) are not put into the notes: the paid path is the events stage, which reads
each lead on its own page (events.py --leads-file lists/events/<key>_leads.txt) and whose store a run takes with
--events-from. After the run, the finished report is held against both lists and what it does not tell is written in the
run's log (eval/after_run.py).

A run finds its list by the niche's own name; run.py --companies-from names another, or "none".
"""

import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


cl = _load("erw_thesis_company_list", os.path.join(HERE, "company_list.py"))
CELLS = ("status", "owner", "round", "role")


def _plain(niche):
    return " ".join(re.findall(r"[a-z0-9]+", (niche or "").lower()))


def list_for(niche, named=None, folder=None):
    """The company list of a run, or None: the one named (a niche's key or a file), else the one whose niche is the run's
    own words. A name that has no list is an error, so that a mistyped key is not a silent run without one."""
    if named == "none":
        return None
    folder = folder or cl.LISTS
    if named:
        lst = cl.load(named, folder)
        if lst is None:
            raise ValueError(f"--companies-from {named}: no such list")
    else:
        found = [x for f in sorted(os.listdir(folder)) if f.endswith(".json") for x in [cl.load(f[:-5], folder)]
                 if isinstance(x, dict) and x.get("companies") and _plain(x.get("niche")) == _plain(niche)] if os.path.isdir(folder) else []
        lst = found[0] if len(found) == 1 else None
    wrong = cl.validate(lst) if lst else []
    if wrong:
        raise ValueError(f"the company list of {lst.get('key')} is not sound: {wrong[0]}")
    return lst


def companies_block(r, lst):
    """The list as the block of notes the writer reads: company_list.lines_for_writer, each page's address replaced by
    the id of the run's source it now is. A page the run may not cite (a blocked host) is left out of its line."""
    if not lst:
        return ""
    said = {}
    for c in list(lst["companies"]) + list(lst.get("plants") or []):
        for k in CELLS:
            cell = c.get(k)
            if cl.filled(cell):
                for u in cell["pages"]:
                    said.setdefault(u, [])
                    if cell.get("checked") and cell["said"] not in said[u]:      # first-hand: the page's own words
                        said[u].append(cell["said"])
    ids = {}
    for u, words in said.items():
        for w in words or [None]:
            ids[u] = r.source(u, "", "", w)
    out = []
    for line in cl.lines_for_writer(lst).split("\n"):
        parts = line.split(" | ")
        pages = parts[-1].split() if len(parts) > 1 else []
        if pages and all(p in ids for p in pages):
            got = [ids[p] for p in pages if ids[p]]
            line = " | ".join(parts[:-1]) + (f" [{', '.join(got)}]" if got else "")
        out.append(line)
    return "\n".join(out)


def after(report, niche, path, log, named=None):
    """A finished report against the niche's two lists, in the run's log. It never fails a run that was paid for."""
    try:
        lst = list_for(niche, named)
        if not lst:
            return
        ar = _load("erw_thesis_after_run", os.path.join(HERE, "eval", "after_run.py"))
        for line in ar.page(lst["key"], report, path).split("\n"):
            log("  " + line)
    except Exception as exc:
        log(f"  the report was not held against the niche's lists: {exc!r}")
