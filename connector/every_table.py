#!/usr/bin/env python3
"""Ask the connector for one row of every table the warehouse's record names (chain 997, session 41301): a public one must answer,
a held or internal one must be refused, and no row of a held or paused grid may come out. Writes connector/every_table.json: names
and outcomes, never a figure. Reads only. Exit 1 when one table does otherwise."""
import collections, concurrent.futures as cf, itertools, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import erw_mcp as M

def one(r):
    """the tool's own door (open) and its own reader (scan), stopped after 200 rows: the whole of every file would be tens of gigabytes"""
    t = r["table"]; w = M.Warehouse(files=M.tables_folder()); rows, why = [], ""
    try: w.open(t); rows = list(itertools.islice(w.scan(t), 200)) if w.path(t) else ["the live set has it"]
    except M.Refusal as x: why = str(x)
    want = "refused" if r["license"] != "public" or M.hold.license_needed(t) else "answered"; got = "refused" if why else "answered"; bad = [] if got == want else [f"{got}, not {want}: {why[:160]}"]
    if got == "answered" and not rows: bad.append("no row")
    if any(isinstance(x, dict) and M.hold.miso_own(x.get("entity")) for x in rows): bad.append("a row of a paused grid")
    if got == "answered" and not all(p["publisher"] and p["license"] for p in w.terms(t)): bad.append("no publisher or license beside it")
    return t, got, sorted(set(bad))

if __name__ == "__main__":
    M.Warehouse.catalogue = lambda self, _c=M.Warehouse().catalogue(): _c   # the live catalogue read once
    with cf.ThreadPoolExecutor(8) as ex: out = list(ex.map(one, M._csv("coverage.csv")))
    n = collections.Counter(g for _, g, _ in out); bad = {t: b for t, _, b in out if b}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "every_table.json"), "w", encoding="utf-8", newline="\n") as f: json.dump({"tables": len(out), **n, "otherwise_than_wanted": bad}, f, indent=1); f.write("\n")
    print(len(out), dict(n), "otherwise than wanted:", bad); sys.exit(1 if bad else 0)
