#!/usr/bin/env python3
"""Held data stays out of public files (session 11810, chain 790, Samuel's order of 29 November 2026).

Energy Research Warehouse (ERW). Fails when a figure of a table whose license is held, internal or paused appears in a file
a visitor can reach or download, or when such a table is loaded to the live set:

    site/public/**     served as it is                          site/data/**   the site's page files
    docs/**            the downloadable files (.csv .json .geojson .xlsx .zip)
    package/**, exports/**   the package's bundled data          the live set   warehouse/supabase/live_set.yaml

    python warehouse/held_public.py                     the check, on this checkout. Exit 0: nothing new; 1: held data found
                                                        that warehouse/metadata/held_public_known.csv does not list; 2: bad input
        --tables DIR     the folder of the warehouse's tables (default ERW_HELD_TABLES, else warehouse/output): with it the
                         held rows' own figures are looked for; without the tables only the names and the live set are
        --only a,b       only public files whose path contains one of these (a landing's changed files)
        --write-known    write the finds as they stand to the known list (a person's act: each line is for Samuel)
        --list           print every find, the known ones too

What is held: a table marked "license needed" in warehouse/metadata/license_status.csv from its day on (its rows of the
publishers held; a table that mixes grids is held for its NYISO, ISO-NE, MISO and PJM rows only), a table whose license is
"internal" in warehouse/metadata/coverage.csv (every row), and every row of a paused publisher (paused_sources.csv).

How a figure is found, so that a public figure is not mistaken for a held one:
  1. Runs of figures. Every run of eight consecutive values of a held series (one entity, variable and node, in time order) is
     looked for among the runs of eight of every list, column and object of the public files, forwards and backwards, at the
     decimals printed there. A run counts only with six different values and six figures of three digits or more
     (shorter runs of rounded figures coincide by chance: at five, 8,670 of them in 3,626 files on 30 November 2026).
  2. Rows by their own name. A held row's id (event_id, entity_id) written in a public file.
  3. Names. A public CSV whose header says it is a held or internal table.
  4. The live set. A table the loader's rules would load whose license is held or internal, not held back by name. A
     "license needed" table is no find where the loader keeps its held rows from the public key (load.py, held_mask).

A series thinned (every third hour) or averaged is not found by 1: it is a derived figure, which the
builders' own holds cover (tests/test_ready_held_out*.py, tests/test_session10000_held_files.py)."""

import argparse
import csv
import datetime as dt
import fnmatch
import glob
import io
import json
import os
import re
import subprocess
import sys
import zipfile

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
N = 8                       # the length of a run
GRIDS = re.compile(r"(?i)(?<![a-z])(nyiso|isone|iso-ne|miso|pjm|nyis|isne)(?![a-z])")
HELD_GRID_WORDS = re.compile(r"(?i)^(nyiso|isone|iso-ne|miso|pjm)")
# a 'license needed' table held for one publisher that is no grid: its rows of that publisher only
PUBLISHER_ROWS = {"Public Utility Commission of Texas": re.compile(r"(?i)puct|puc\.texas\.gov|gov\.texas\.gov"),
                  "Louisiana Department of Revenue": re.compile(r"(?i)louisiana|^la[_:]|:la:")}
# tables whose row ids are public names of their own (EIA's utility numbers), not a held thing
PUBLIC_IDS = {"company_directory", "company_aliases"}
# the files a daily job writes again, so that their count moves each day: (path, the pattern of the known list or None)
DAILY = [(re.compile(r"^site/public/attention/stories/"), "site/public/attention/stories/*.json"),
         (re.compile(r"^site/data/companies/c/"), "site/data/companies/c/*.json"),
         (re.compile(r"^site/public/board/h/"), None), (re.compile(r"^site/data/(datacenter|seller|clean|conditions|regions|predict|mix|mixplus)/"), None),
         (re.compile(r"^site/data/(map|codebook_methods|merchant_snapshot|battery_stack_review|deal_duplicates)\.json$"), None),
         (re.compile(r"^site/public/(network|datacenter)/"), None), (re.compile(r"^(package/src/erw/data|docs/redivis/codebook)/"), None),
         (re.compile(r"^site/data/equities/"), None), (re.compile(r"^site/data/policy/"), None), (re.compile(r"^the live set$"), None)]
# internal tables whose figures are public by another table, so that a match says nothing: FERC Form 714's hourly demand, which
# EIA's own repeats; ERCOT's node prices, which are the hub's public price in an hour without congestion. Their names are still looked for
NOT_TOLD = re.compile(r"^(ferc714_area_demand_\d{4}|ercot_node_prices_hourly)$")
LEAST = 3                   # fewer runs than this in one file are a coincidence of rounded figures (a list of nine or less)
CAP = 450 * 1024 * 1024     # a larger table's figures are not read (named instead)
PUBLIC = ("site/public", "site/data", "docs", "package", "exports")
DOC_EXT = (".csv", ".json", ".geojson", ".xlsx", ".zip")
KNOWN = "warehouse/metadata/held_public_known.csv"
NUM = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def read_csv_rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


# ---------------------------------------------------------------------------------------------------------- what is held

def held_tables(root=ROOT, today=None):
    """{table: 'license needed' | 'internal' | 'paused'}."""
    today = today or dt.datetime.now(dt.timezone.utc).date().isoformat()
    meta = os.path.join(root, "warehouse", "metadata")
    out = {}
    for r in read_csv_rows(os.path.join(meta, "coverage.csv")):
        if (r.get("license") or "").strip() == "internal":
            out[r["table"]] = "internal"
    for r in read_csv_rows(os.path.join(meta, "license_status.csv")):
        if r["status"] == "license needed" and today >= r["from"] and not (r.get("permission") or "").strip():
            out[r["table"]] = "license needed"
    return out


def publishers(root=ROOT):
    """{table: the deciding publishers} of license_status.csv."""
    return {r["table"]: [p for p in r["publishers"].split("; ") if p] for r in read_csv_rows(os.path.join(root, "warehouse", "metadata", "license_status.csv"))}


# --------------------------------------------------------------------------------------------------- runs of figures

P = np.array([pow(1099511628211, k, 2 ** 64) for k in range(N)], dtype=np.uint64)


def decimals(xs):
    """The decimals a sequence is printed with: 0 to 4."""
    for d in (0, 1, 2, 3):
        if np.all(np.abs(xs * 10 ** d - np.round(xs * 10 ** d)) < 1e-6):
            return d
    return 4


def marks(xs, d):
    """One mark a run of N consecutive figures at d decimals, and which runs can tell one series from another: six
    different values, and six figures of three digits or more."""
    if len(xs) < N:
        return np.empty(0, np.uint64), np.empty(0, bool)
    q = np.round(np.asarray(xs, float) * 10 ** d)
    q = np.where(np.abs(q) < 9e17, q, 0).astype(np.int64)
    w = np.lib.stride_tricks.sliding_window_view(q, N)
    h = (w.astype(np.uint64) * P).sum(axis=1, dtype=np.uint64)
    s = np.sort(w, axis=1)
    distinct = 1 + (s[:, 1:] != s[:, :-1]).sum(axis=1)
    return h, (distinct >= 6) & ((np.abs(w) >= 100).sum(axis=1) >= 6)


def number(x):
    if isinstance(x, bool) or x is None:
        return None
    if isinstance(x, (int, float)):
        return float(x) if x == x and abs(x) != float("inf") else None
    if isinstance(x, str) and NUM.fullmatch(x.strip()):
        return float(x)
    return None


def sequences(doc, depth=0):
    """Every sequence of figures of a JSON document: lists of numbers, the columns of a list of objects or of lists, and the
    values of an object keyed by something (dates, hours) in its own order."""
    if depth > 14:
        return
    if isinstance(doc, list):
        nums = [number(x) for x in doc]
        have = [x for x in nums if x is not None]
        if len(have) >= N and len(have) == len([x for x in doc if x is not None]):
            yield have
        dicts = [x for x in doc if isinstance(x, dict)]
        if len(dicts) >= N:
            keys = {}
            for x in dicts:
                for k, v in x.items():
                    n = number(v)
                    if n is not None:
                        keys.setdefault(k, []).append(n)
            for v in keys.values():
                if len(v) >= N:
                    yield v
        lists = [x for x in doc if isinstance(x, list)]
        if len(lists) >= N:
            w = min(len(x) for x in lists)
            for j in range(min(w, 60)):
                col = [number(x[j]) for x in lists]
                col = [x for x in col if x is not None]
                if len(col) >= N:
                    yield col
        for x in doc:
            if isinstance(x, (list, dict)):
                yield from sequences(x, depth + 1)
    elif isinstance(doc, dict):
        vals = [number(v) for v in doc.values()]
        have = [x for x in vals if x is not None]
        if len(have) >= N:
            yield have
        subs = [v for v in doc.values() if isinstance(v, dict)]
        if len(subs) >= N:
            keys = {}
            for x in subs:
                for k, v in x.items():
                    n = number(v)
                    if n is not None:
                        keys.setdefault(k, []).append(n)
            for v in keys.values():
                if len(v) >= N:
                    yield v
        for v in doc.values():
            if isinstance(v, (list, dict)):
                yield from sequences(v, depth + 1)


def csv_sequences(text):
    rows = [r for r in csv.reader(io.StringIO("\n".join(x for x in text.splitlines() if not x.startswith("#")))) if r]
    if len(rows) < N + 1:
        return
    for j in range(min(60, len(rows[0]))):
        col = [number(r[j]) if j < len(r) else None for r in rows[1:]]
        col = [x for x in col if x is not None]
        if len(col) >= N:
            yield col


# ----------------------------------------------------------------------------------------------------- the public files

def public_files(root=ROOT, only=None):
    """Every file a visitor can reach or download, as paths from the root. The repository is public, so what git holds of
    runs/ is public too: it is read when `only` names it (session 30008), as git lists it, since the folder on a machine
    holds far more than was ever committed."""
    if only and any(o.split("/")[0] == "runs" for o in only):
        got = subprocess.run(["git", "ls-files", "-z", "--", "runs"], cwd=root, capture_output=True, check=True).stdout.decode("utf-8")
        yield from (p for p in got.split("\0") if p.lower().endswith(DOC_EXT) and any(o in p for o in only) and os.path.exists(os.path.join(root, p)))
    for top in PUBLIC:
        for base, dirs, files in os.walk(os.path.join(root, *top.split("/"))):
            dirs[:] = [d for d in dirs if d not in ("node_modules", "__pycache__", ".venv", "tests", "dist", "build") and not d.endswith(".egg-info")]
            # the build copies these two from docs/ (site/.gitignore), which is read here itself; a machine's copy can be old
            if top == "site/public" and os.path.relpath(base, os.path.join(root, "site", "public")).split(os.sep)[0] in ("analysis-files", "digest-charts"):
                continue
            for f in files:
                low = f.lower()
                if top in ("docs", "package", "exports"):
                    if not low.endswith(DOC_EXT):
                        continue
                elif not low.endswith((".json", ".csv", ".geojson", ".zip", ".xlsx")):
                    continue
                p = os.path.relpath(os.path.join(base, f), root).replace(os.sep, "/")
                if only and not any(o in p for o in only):
                    continue
                yield p


def texts_of(root, path):
    """(name, text) of a public file; a zip's members each."""
    full = os.path.join(root, *path.split("/"))
    if path.lower().endswith((".zip", ".xlsx")):
        try:
            with zipfile.ZipFile(full) as z:
                for m in z.namelist():
                    if m.lower().endswith((".csv", ".json", ".txt")):
                        yield f"{path}:{m}", z.read(m).decode("utf-8", "replace")
        except zipfile.BadZipFile:
            return
        return
    with open(full, encoding="utf-8", errors="replace") as f:
        yield path, f.read()


class Public:
    """The public files' runs, words and names, read once."""

    def __init__(self, root=ROOT, only=None):
        self.words, self.headers, self.paths = {}, {}, []
        got = {d: ([], []) for d in (0, 1, 2, 3, 4)}      # decimals: the marks, the file each is of
        word = re.compile(r"[A-Za-z][A-Za-z0-9_]{1,24}:[A-Za-z0-9_.\-]{6,60}")
        for p in public_files(root, only):
            for name, text in texts_of(root, p):
                no = len(self.paths)
                self.paths.append(p)
                low = name.lower()
                if low.endswith(".csv"):
                    self.headers[name] = "\n".join(x for x in text.splitlines()[:40] if x.startswith("#"))
                    seqs = csv_sequences(text)
                elif low.endswith((".json", ".geojson")):
                    try:
                        seqs = sequences(json.loads(text))
                    except ValueError:
                        seqs = ()
                else:
                    seqs = ()
                mine = {d: [] for d in got}
                for seq in seqs:
                    xs = np.asarray(seq, float)
                    d = decimals(xs)
                    for s in (xs, xs[::-1]):
                        h, ok = marks(s, d)
                        mine[d].append(h[ok])
                for d, hs in mine.items():
                    if hs:
                        h = np.unique(np.concatenate(hs))
                        got[d][0].append(h)
                        got[d][1].append(np.full(len(h), no, np.int32))
                for w in set(word.findall(text)):
                    self.words.setdefault(w, set()).add(p)
        self.files = len(self.paths)
        self.runs = {}
        for d, (hs, ns) in got.items():
            h = np.concatenate(hs) if hs else np.empty(0, np.uint64)
            n = np.concatenate(ns) if ns else np.empty(0, np.int32)
            o = np.argsort(h, kind="stable")
            self.runs[d] = (h[o], n[o])


# ------------------------------------------------------------------------------------------------- the held tables' rows

COLS = ["entity", "variable", "ts_utc", "value", "node", "market", "source", "ba", "x_iso", "entity_id", "event_id", "operator", "grid", "grids", "status", "source_url"]


def chunks(path):
    """The table in pieces, its comment header skipped (a '#' inside a row is a row's own)."""
    with open(path, encoding="utf-8", errors="replace") as f:
        skip = 0
        for line in f:
            if not line.startswith("#"):
                break
            skip += 1
        cols = next(csv.reader([line])) if line else []
    use = [c for c in COLS if c in cols]
    if not use:
        return
    yield from pd.read_csv(path, skiprows=skip, usecols=use, dtype=str, keep_default_na=False, chunksize=250_000, encoding_errors="replace")


def held_rows(df, whole, pubs=()):
    if whole or not len(df):
        return df
    m = np.zeros(len(df), bool)
    for p in pubs:
        if p in PUBLISHER_ROWS:
            for c in ("entity_id", "event_id", "source", "source_url", "operator"):
                if c in df:
                    m |= df[c].map({v: bool(PUBLISHER_ROWS[p].search(v)) for v in df[c].unique()}).to_numpy(bool)
    for c in ("entity", "entity_id", "event_id", "market", "source", "ba", "x_iso", "operator", "grid", "grids"):
        if c in df:
            u = {v: bool(GRIDS.search(v)) for v in df[c].unique()}
            m |= df[c].map(u).to_numpy(bool)
    if "status" in df:
        m |= df["status"].isin(["held", "license needed"]).to_numpy(bool)
    return df[m]


def whole_table(kind, pubs):
    """An internal table is held whole; a 'license needed' one whose deciding publishers are no grid (news, deals,
    datacenter operators) too; one that mixes grids for the held grids' rows."""
    return kind == "internal" or (bool(pubs) and not any(HELD_GRID_WORDS.match(p) or p in PUBLISHER_ROWS for p in pubs))


def scan_table(path, whole, pub, pubs=(), ids=True):
    """The finds of one held table: {public path: [count of runs, count of ids, an example]}."""
    finds, kept = {}, []

    def hit(paths, n, kind, words):
        for p in paths:
            x = finds.setdefault(p, [0, 0, ""])
            x[0 if kind == "run" else 1] += n
            if not x[2]:
                x[2] = words
    for df in chunks(path):
        df = held_rows(df, whole, pubs)
        if "entity" in df and len(df):   # EIA's own public figures (event_window_daily's demand of a held grid) are not held
            df = df[~df["entity"].str.startswith("eia930:")]
        if not len(df):
            continue
        for c in ("event_id", "entity_id") if ids else ():
            if c in df:
                for rid in df[c]:
                    if len(rid) >= 12 and rid in pub.words:
                        hit(pub.words[rid], 1, "id", rid)
        if "value" in df and "ts_utc" in df:
            v = pd.to_numeric(df["value"], errors="coerce")
            k = df["ts_utc"].str.slice(0, 0)
            for c in ("entity", "variable", "node", "market"):
                if c in df:
                    k = k + df[c] + "|"
            kept.append(pd.DataFrame({"k": k, "t": df["ts_utc"], "v": v})[v.notna()])
    if kept:
        s = pd.concat(kept, ignore_index=True).sort_values(["k", "t"], kind="stable")
        for k, g in s.groupby("k", sort=False):
            xs = g["v"].to_numpy(float)
            for d in (0, 1, 2, 3, 4):
                h, ok = marks(xs, d)
                hs, ns = pub.runs[d]
                if not len(hs) or not ok.any():
                    continue
                lo, hi = np.searchsorted(hs, h, "left"), np.searchsorted(hs, h, "right")
                at = np.flatnonzero(ok & (hi > lo))
                if not len(at):
                    continue
                n = (hi - lo)[at]                                # the files that hold each matched run
                first = np.repeat(lo[at], n) + (np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n))
                which = ns[first]
                whose = np.repeat(at, n)
                for no in np.unique(which):
                    a = whose[which == no][0]
                    hit([pub.paths[no]], int((which == no).sum()), "run", f"{k} from {g['t'].iloc[a]}: " + ", ".join("%g" % x for x in xs[a:a + N]))
    return {p: x for p, x in finds.items() if x[0] >= LEAST or x[1]}


# -------------------------------------------------------------------------------------------------------- the live set

def live_set_finds(root=ROOT, held=None):
    """The held and internal tables the loader's rules would load, less the ones held back by name."""
    import yaml
    held = held_tables(root) if held is None else held
    # the owner's yes of 30 November 2026, item 2: a loader that stores a held row with a license the public key is not
    # served (load.py, held_mask) loads no held row to a reader, so a "license needed" table it loads is no find
    loader = os.path.join(root, "warehouse", "supabase", "load.py")
    if os.path.exists(loader):
        with open(loader, encoding="utf-8") as f:
            if "held_mask(name, rows)" in f.read():
                held = {t: kind for t, kind in held.items() if kind != "license needed"}
    with open(os.path.join(root, "warehouse", "supabase", "live_set.yaml"), encoding="utf-8") as f:
        live = yaml.safe_load(f)
    back = set(live.get("catalogue_hold") or [])

    def patterns(x):
        if isinstance(x, str):
            return [x] if x.startswith("^") else []
        if isinstance(x, dict):
            return [p for k, v in x.items() for p in patterns(k) + patterns(v)]
        return [p for v in x for p in patterns(v)] if isinstance(x, list) else []
    rules = patterns(live.get("full")) + patterns(live.get("recent"))
    return {t: kind for t, kind in held.items() if t not in back and any(re.search(p, t) for p in rules)}


# ------------------------------------------------------------------------------------------------------------- the check

def known(root=ROOT):
    """The list a person has in hand: [(path or pattern, table, figures or None)]. A line lets its file hold that table's
    figures until the owner rules on it; `any` is written for a file a daily job writes again, whose count moves each day."""
    p = os.path.join(root, *KNOWN.split("/"))
    if not os.path.exists(p):
        return []
    return [(r["where"], r["table"], None if r["figures"] == "any" else int(r["figures"])) for r in read_csv_rows(p)]


def is_known(f, lines):
    return any((f["where"] == w or fnmatch.fnmatchcase(f["where"], w)) and f["table"] == t and (n is None or f["figures"] <= n) for w, t, n in lines)


def check(root=ROOT, tables=None, only=None, log=print, live=True):
    """Every find: [{where, table, held, how, figures, example}]. `tables`: the folder of the warehouse's tables, or None."""
    held = held_tables(root)
    # session 30008 (chain 970, row C980-3): the tables of analysis_internal/ stand in no coverage file, so they were never
    # looked for. Each is internal, whoever wrote it.
    for path in sorted(glob.glob(os.path.join(tables, "analysis_internal", "*.csv"))) if tables else ():
        held["analysis_internal/" + os.path.basename(path)[:-4]] = "internal"
    pubs = publishers(root)
    finds = []
    pub = Public(root, only)
    for name, head in pub.headers.items():
        for t, kind in held.items():
            if re.search(rf"(?<![A-Za-z0-9_]){re.escape(t.split("/")[-1])}(?![A-Za-z0-9_])", head.split("\n")[0]) and whole_table(kind, pubs.get(t)):
                finds.append(dict(where=name.split(":")[0], table=t, held=kind, how="named", figures=1, example=head.split("\n")[0][:160]))
    read = skipped = 0
    log(f"held_public: the public files read ({pub.files})")
    for t in sorted(held):
        path = os.path.join(tables, t + ".csv") if tables else ""
        if not path or not os.path.exists(path):
            continue
        if os.path.getsize(path) > CAP or NOT_TOLD.match(t):
            skipped += 1
            continue
        read += 1
        for p, (runs, n_ids, ex) in scan_table(path, whole_table(held[t], pubs.get(t)), pub, pubs.get(t) or (), t not in PUBLIC_IDS).items():
            finds.append(dict(where=p, table=t, held=held[t], how="figures" if runs else "rows", figures=runs + n_ids, example=ex[:200]))
    if live:
        for t, kind in sorted(live_set_finds(root, held).items()):
            finds.append(dict(where="the live set", table=t, held=kind, how="loaded", figures=1, example="warehouse/supabase/live_set.yaml"))
    log(f"held_public: {pub.files} public files read; {len(held)} tables held or internal, {read} read here, {skipped} not read (too large, or public by another table); {len(finds)} finds")
    return finds


def new_finds(finds, root=ROOT):
    """The finds that are not in the known list, or hold more figures than it says."""
    k = known(root)
    return [f for f in finds if not is_known(f, k)]


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: held data stays out of public files (session 11810)")
    ap.add_argument("--tables", default=os.environ.get("ERW_HELD_TABLES") or os.path.join(ROOT, "warehouse", "output"))
    ap.add_argument("--only", default="")
    ap.add_argument("--write-known", action="store_true")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args(argv)
    tables = a.tables if os.path.isdir(a.tables) and glob.glob(os.path.join(a.tables, "*.csv")) else None
    only = [x for x in a.only.split(",") if x] or None
    if only and next(iter(public_files(ROOT, only)), None) is None:      # session 30008: "0 public files read" passed as an answer
        print(f"held_public: --only {a.only} names no public file; nothing was checked")
        return 2
    finds = check(ROOT, tables, only)
    if a.write_known:
        for x in finds if a.list else ():
            print(f"NEW   {x['where']} | {x['table']} ({x['held']}) | {x['how']} {x['figures']} | {x['example']}")
        with open(os.path.join(ROOT, *KNOWN.split("/")), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, ["where", "table", "held", "how", "figures", "note"], extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            done = set()
            for x in sorted(finds, key=lambda x: (x["where"], x["table"])):
                pat, n = x["where"], x["figures"]
                for rx, name in DAILY:
                    if rx.search(x["where"]):
                        pat, n = name or x["where"], "any"
                        break
                if (pat, x["table"]) not in done:
                    done.add((pat, x["table"]))
                    w.writerow(dict(x, where=pat, figures=n, note=x.get("note", "")))
        print(f"wrote {KNOWN}: {len(done)} lines of {len(finds)} finds")
        return 0
    bad = new_finds(finds)
    for x in finds if a.list else bad:
        print(f"{'NEW  ' if x in bad else 'known'} {x['where']} | {x['table']} ({x['held']}) | {x['how']} {x['figures']} | {x['example']}")
    if bad:
        print(f"held_public: {len(bad)} new: a held, internal or paused table's figures in a public place; nothing may be published until they are out")
        return 1
    print("held_public: nothing new")
    return 0


if __name__ == "__main__":
    sys.exit(main())
