#!/usr/bin/env python3
"""warehouse/held_public.py's own check over docs/ and runs/ (chain 975), with the held tables shared out over workers.

The public files are read and indexed once; each worker scans its share of the tables with held_public's own functions.
Nothing of the check is changed: the same files, tables, rules and known list. A worker that fails fails the check.
Usage: python docs/state/c975/held_fast.py --tables DIR [--workers 4] [--tops docs,runs] [--list]
Exit 0 nothing new, 1 a new find, 2 the check could not be made."""
import argparse
import json
import os
import pickle
import re
import subprocess
import sys
import tempfile
import time

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse"))
import held_public as hp  # noqa: E402
import numpy as np  # noqa: E402


def tables_of(folder):
    held = hp.held_tables(ROOT)
    out = []
    for t in sorted(held):
        p = os.path.join(folder, t + ".csv")
        if os.path.exists(p) and os.path.getsize(p) <= hp.CAP and not hp.NOT_TOLD.match(t):
            out.append((os.path.getsize(p), t))
    return held, out


def index_share(names, out):
    """The index of a share of the public files, by held_public's own reader."""
    hp.public_files = lambda root, only=None: iter(names)
    with open(out, "wb") as f:
        pickle.dump(hp.Public(ROOT, None), f, protocol=pickle.HIGHEST_PROTOCOL)


def joined(parts):
    """The shares' indexes as the one index hp.Public would have made."""
    pub, base = parts[0], 0
    runs, paths = {d: ([], []) for d in pub.runs}, []
    words, headers = {}, {}
    for x in parts:
        for d, (h, n) in x.runs.items():
            runs[d][0].append(h)
            runs[d][1].append(n + np.int32(base))
        base += len(x.paths)
        paths += x.paths
        headers.update(x.headers)
        for w, ps in x.words.items():
            words.setdefault(w, set()).update(ps)
    pub.paths, pub.files, pub.words, pub.headers = paths, len(paths), words, headers
    pub.runs = {}
    for d, (hs, ns) in runs.items():
        h, n = np.concatenate(hs), np.concatenate(ns)
        o = np.argsort(h, kind="stable")
        pub.runs[d] = (h[o], n[o])
    return pub


def shared(items, workers):
    """Items of (size, name) shared out so that each worker has about the same to read."""
    shares = [[0, []] for _ in range(workers)]
    for size, name in sorted(items, reverse=True):
        s = min(shares, key=lambda x: x[0])
        s[0] += size
        s[1].append(name)
    return [names for _, names in shares]


def together(jobs):
    ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__)] + j) for j in jobs]
    return all([p.wait() == 0 for p in ps])


def work(index, folder, names, out):
    with open(index, "rb") as f:
        pub = pickle.load(f)
    held, pubs, finds = hp.held_tables(ROOT), hp.publishers(ROOT), []
    for t in names:
        got = hp.scan_table(os.path.join(folder, t + ".csv"), hp.whole_table(held[t], pubs.get(t)), pub, pubs.get(t) or (), t not in hp.PUBLIC_IDS)
        for p, (runs, n_ids, ex) in got.items():
            finds.append(dict(where=p, table=t, held=held[t], how="figures" if runs else "rows", figures=runs + n_ids, example=ex[:200]))
    with open(out, "w", encoding="utf-8") as f:
        json.dump(finds, f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--tops", default="docs,runs")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--work", nargs=3)
    ap.add_argument("--index", nargs=2)
    a = ap.parse_args()
    if a.work:
        with open(a.work[1], encoding="utf-8") as f:
            work(a.work[0], a.tables, json.load(f), a.work[2])
        return 0
    if a.index:
        with open(a.index[0], encoding="utf-8") as f:
            index_share(json.load(f), a.index[1])
        return 0
    t0 = time.monotonic()
    hp.PUBLIC = tuple(a.tops.split(","))
    held, tables = tables_of(a.tables)
    if not tables:
        print("held_fast: no held table to read")
        return 2
    pubs, finds = hp.publishers(ROOT), []
    files = [(os.path.getsize(os.path.join(ROOT, p)), p) for p in hp.public_files(ROOT)]
    with tempfile.TemporaryDirectory() as d:
        at = lambda n: os.path.join(d, n)      # noqa: E731
        jobs = []
        for i, names in enumerate(shared(files, a.workers)):
            with open(at(f"files{i}.json"), "w", encoding="utf-8") as f:
                json.dump(names, f)
            jobs.append(["--tables", a.tables, "--index", at(f"files{i}.json"), at(f"index{i}.pkl")])
        if not together(jobs):
            print("held_fast: a reader of the public files failed; the check was not made")
            return 2
        parts = []
        for i in range(a.workers):
            with open(at(f"index{i}.pkl"), "rb") as f:
                parts.append(pickle.load(f))
        pub = joined(parts)
        with open(at("index.pkl"), "wb") as f:
            pickle.dump(pub, f, protocol=pickle.HIGHEST_PROTOCOL)
        for name, head in pub.headers.items():
            first = head.split("\n")[0]
            for t, kind in held.items():
                if t in first and re.search(rf"(?<![A-Za-z0-9_]){re.escape(t)}(?![A-Za-z0-9_])", first) and hp.whole_table(kind, pubs.get(t)):
                    finds.append(dict(where=name.split(":")[0], table=t, held=kind, how="named", figures=1, example=first[:160]))
        t1 = time.monotonic()
        jobs = []
        for i, names in enumerate(shared(tables, a.workers)):
            with open(at(f"todo{i}.json"), "w", encoding="utf-8") as f:
                json.dump(names, f)
            jobs.append(["--tables", a.tables, "--work", at("index.pkl"), at(f"todo{i}.json"), at(f"out{i}.json")])
        if not together(jobs):
            print("held_fast: a worker failed; the check was not made")
            return 2
        for i in range(a.workers):
            with open(at(f"out{i}.json"), encoding="utf-8") as f:
                finds += json.load(f)
    for t, kind in sorted(hp.live_set_finds(ROOT, held).items()):
        finds.append(dict(where="the live set", table=t, held=kind, how="loaded", figures=1, example="warehouse/supabase/live_set.yaml"))
    bad = hp.new_finds(finds)
    for x in finds if a.list else bad:
        print(f"{'NEW  ' if x in bad else 'known'} {x['where']} | {x['table']} ({x['held']}) | {x['how']} {x['figures']} | {x['example']}")
    print(f"held_fast: {pub.files} public files, {len(tables)} held tables, {len(finds)} finds, {len(bad)} new; index {t1 - t0:.0f} s, all {time.monotonic() - t0:.0f} s")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
