#!/usr/bin/env python3
"""Sync this machine from the cloud, the ERW's source of truth (session 59). Every session starts with it.

Energy Research Warehouse (ERW). docs/machines.md.

    python scripts/sync.py              # pull main; compare every table with Redivis; restore the missing and the behind
    python scripts/sync.py --check      # report only: what is missing, behind or ahead, nothing written
    python scripts/sync.py --tables '^eia930_'   # only tables matching
    python scripts/sync.py --refresh    # also replace a table that has diverged from Redivis (neither ahead nor behind)
    python scripts/sync.py --no-git     # skip the pull

Where the warehouse lives in the cloud (docs/machines.md, "Cloud copies"):
- the code, the metadata (coverage.csv lists every table and its rows) and the news tables: GitHub, main
- every table, as last uploaded by a data run: Redivis, the public dataset and the internal one (licenses as in
  coverage.csv); the daily job already restores its rolling-window tables from there each morning
- every row ever written, by month: the append-only archive (warehouse/archive/, and the private Supabase Storage bucket
  erw-archive), which warehouse/archive/restore.py rebuilds a table from. Session 305: the archive is the first choice
  (warehouse/restore_tables.py: an exact copy in the bucket, else the table rebuilt and checked against the latest run's
  row count), Redivis the last, and only under the daily export ceiling (Redivis refused every export from 15 October
  2026, when 100 GB had been exported in 30 days). The comparison below still reads Redivis's own counts and
  statistics, which are metadata, not exports
- raw source files (warehouse/raw/, several GB): the data machine only, by design (too large for the free tiers)

The pull: on main with no uncommitted tracked changes, a fast-forward to origin/main (a merge if local commits exist; never
a force or a rebase). On another branch, it fetches and reports.

The tables (session 72): coverage.csv only lists them (and their licenses). Each local table is compared with Redivis's
own copy, the draft of its dataset (or the last released version when no draft is open), by row count and by its newest
timestamp (ts_utc, else event_date or date, else retrieved_at: session 10000). Until session 72 the comparison was with coverage.csv's n_rows, which the
same machine may have rebuilt from its own files, so a stale machine looked current (session 67: this laptop's
eia930_all_interchange and news_scores_shadow). Each table is then:

- missing here: restored from Redivis;
- behind: Redivis holds a newer timestamp, or the same newest timestamp and more rows: restored from Redivis;
- ahead: this machine holds a newer timestamp, or the same and more rows (a data run not yet uploaded): never
  overwritten, and said so on its own line;
- diverged: newer here by one measure and older by the other: reported; replaced only with --refresh;
- current: the same newest timestamp and the same rows.

Restored rows are checked against Redivis's own count. The restore writes local working files only, so it needs no data
lock. Exit 1 if any restore fails or Redivis cannot be read for a table.
"""

import argparse
import os
import re
import subprocess
import sys
import time

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(ROOT, "warehouse", "output")
COVERAGE = os.path.join(ROOT, "warehouse", "metadata", "coverage.csv")


def git(*args, check=True):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()[:300]}")
    return r.stdout.strip()


def merge_or_abort():
    """Chain 900 (session 21002): merge origin/main into local commits, never leaving the merge stopped.

    On 13 December 2026 the data machine's sync merged origin/main into the page files of 12 December and stopped on
    conflicts in the generated metadata and the board's page files. The merge was left in the checkout: that day's
    coverage gate failed on the conflict markers in docs/coverage.md for every table, the board page on those in
    board.json, and the checkout stayed stopped until a session resolved it. Now a stopped merge whose conflicts are all
    generated metadata is resolved row by row (scripts/resolve_metadata.py, the rule the nightly commit's rebase uses)
    and committed; any other stopped merge is aborted, main stays at its local commits, and the error is raised."""
    r = subprocess.run(["git", "merge", "--no-edit", "-q", "origin/main"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode == 0:
        return
    unmerged = git("diff", "--name-only", "--diff-filter=U", check=False).split()
    resolver = os.path.join(ROOT, "scripts", "resolve_metadata.py")
    if unmerged and os.path.exists(resolver):
        rr = subprocess.run([sys.executable, resolver], cwd=ROOT, capture_output=True, text=True)
        if rr.returncode == 0:
            git("commit", "--no-edit", "-q")
            return
    subprocess.run(["git", "merge", "--abort"], cwd=ROOT, capture_output=True, text=True)
    raise RuntimeError(f"git merge origin/main stopped on {len(unmerged)} conflicted files ({', '.join(unmerged[:5])}): "
                       f"the merge was aborted and main keeps its local commits; {r.stderr.strip()[:200]}")


def pull():
    git("fetch", "-q", "origin")
    branch = git("rev-parse", "--abbrev-ref", "HEAD")
    if branch != "main":
        ahead = git("rev-list", "--count", f"origin/main..{branch}")
        return f"on branch {branch} ({ahead} commits not on main): fetched, not merged"
    dirty = [ln for ln in git("status", "--porcelain").splitlines() if not ln.startswith("??")]
    if dirty:
        return f"main has {len(dirty)} uncommitted tracked changes: fetched, not merged (commit or stash them, then sync)"
    before = git("rev-parse", "HEAD")
    r = subprocess.run(["git", "merge", "--ff-only", "-q", "origin/main"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        merge_or_abort()
    after = git("rev-parse", "HEAD")
    n = git("rev-list", "--count", f"{before}..{after}")
    return f"main: {n} new commits merged ({before[:7]} to {after[:7]})"


def local_rows(path):
    """Data rows of a CSV: the records after the '#' header lines and the column row. Session 60: records, not lines;
    a quoted field may hold a line break (the queue tables' notes), and counting lines made three tables look different
    from coverage when they were not."""
    import csv
    with open(path, encoding="utf-8", newline="") as f:
        lines = (ln for ln in f if not ln.startswith("#"))
        n = sum(1 for _ in csv.reader(lines)) - 1
    return max(n, 0)


# session 10000 (chain 701): a table with none of the three (an entities snapshot such as eia860m_planned_generators)
# is compared by retrieved_at, which Redivis's statistics hold (its text vintage has none). By rows alone a newer vintage
# with fewer rows read as "ahead": GitHub's October 860M planned table (2,328 rows) never replaced this machine's
# September one (2,361) from 25 November, and the project map stopped on the two tables' different months
TIME_COLUMNS = ("ts_utc", "event_date", "date", "retrieved_at")


def norm_ts(v):
    """A timestamp as 'YYYY-MM-DD HH:MM:SS' (or a shorter date), so a CSV's text and Redivis's value compare as text."""
    if v is None:
        return None
    t = str(v).strip()
    if not t or t.lower() in ("nan", "nat", "none"):
        return None
    t = t.replace("T", " ").replace("Z", "")
    t = re.sub(r"[+-]00:?00$", "", t)
    return t[:19]


def local_state(path, snapshot=False):
    """(data rows, time column, newest timestamp) of a local CSV, in one pass over its records. snapshot (coverage.csv's
    interval): a table of things rewritten whole, judged by retrieved_at although it has a date column. Session 30026:
    energy_projects' date is a plant's own day, to 2039, so a copy of 5 November read as ahead of GitHub's later one for
    six weeks and the project map drew November's queue positions."""
    import csv
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(ln for ln in f if not ln.startswith("#"))
        head = next(reader, [])
        col = "retrieved_at" if snapshot and "retrieved_at" in head else next((c for c in TIME_COLUMNS if c in head), None)
        k = head.index(col) if col else None
        n, newest = 0, None
        for rec in reader:
            n += 1
            if k is not None and k < len(rec):
                v = norm_ts(rec[k])
                if v and (newest is None or v > newest):
                    newest = v
    return n, col, newest


def classify(local, cloud, by_retrieval=False):
    """'missing', 'current', 'behind', 'ahead' or 'diverged': this machine's (rows, newest) against Redivis's.
    local None: missing here. A newest of None (a table with no time column) compares by rows alone. by_retrieval: the
    newest is retrieved_at (a table with no time column, session 10000): the later retrieval decides, rows only when the
    two are the same (a newer snapshot may hold fewer rows)."""
    if local is None:
        return "missing"
    (ln, lt), (cn, ct) = local, cloud
    if lt is not None and ct is not None:  # a date against a timestamp: compare on what both hold
        k = min(len(lt), len(ct))
        lt, ct = lt[:k], ct[:k]
    t = 0 if lt == ct or lt is None or ct is None else (1 if lt > ct else -1)
    r = (ln > cn) - (ln < cn)
    if by_retrieval and t != 0:
        return "ahead" if t > 0 else "behind"
    if t == 0 and r == 0:
        return "current"
    if t >= 0 and r >= 0:
        return "ahead"
    if t <= 0 and r <= 0:
        return "behind"
    return "diverged"


def local_retrieval(path):
    """The newest retrieved_at of a local CSV's rows, or None when it has no such column."""
    import csv
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(ln for ln in f if not ln.startswith("#"))
        head = next(reader, [])
        if "retrieved_at" not in head:
            return None
        k = head.index("retrieved_at")
        return max((norm_ts(r[k]) or "" for r in reader if len(r) > k), default="") or None


def mended_elsewhere(names, cloud_at, log):
    """Of the tables that read as ahead or diverged, those whose published copy was retrieved later than every row here:
    [(table, retrieved here, retrieved there)]. Session 30104, row C1003-12: a mend can take rows away. The daily run of
    25 December 2026 dropped 18 prices of closed exchange days from eia_fuel_spot_prices, and this machine's longer copy of
    the day before read as ahead, never to be replaced, with the advice to upload it, which would have undone the mend."""
    out = []
    for t in names:
        here, there = local_retrieval(os.path.join(OUT, t + ".csv")), cloud_at.get(t)
        if here and there and there[:19] > here[:19]:
            out.append((t, here, there))
    return out


def set_aside(names, folder, log):
    """A second name for each local copy before it is replaced, so that no row held here alone is lost."""
    import shutil
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    os.makedirs(folder, exist_ok=True)
    for t in names:
        src, dst = os.path.join(OUT, t + ".csv"), os.path.join(folder, f"{t}_{stamp}.csv")
        try:
            os.link(src, dst)
        except OSError:
            shutil.copy2(src, dst)
        log(f"  the copy held here is kept as {os.path.relpath(dst, ROOT).replace(os.sep, '/')}")


def open_read(acct, dataset):
    """A dataset's draft when one is open, else its last released version. Read only: never creates a draft."""
    d = acct.dataset(dataset, version="next")
    try:
        if d.exists():
            return d
    except Exception:
        pass
    return acct.dataset(dataset)


def stat_newest(stats):
    """The newest value of a variable from Redivis's own statistics: a dateTime or date is epoch milliseconds."""
    import datetime as dt
    v = (stats or {}).get("max")
    # a string variable's min and max are its lengths, not values: no newest timestamp from Redivis for it
    if v is None or ((stats or {}).get("variable") or {}).get("type") not in ("dateTime", "date"):
        return None
    if isinstance(v, (int, float)):
        return dt.datetime.fromtimestamp(v / 1000, tz=dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    return norm_ts(v)


def cloud_state(names, lic, cols, log):
    """{name: (rows, newest) or None when Redivis does not hold it}. Rows are the table's own numRows, the newest
    timestamp the max of Redivis's statistics of its time variable: no query and no download, so no pyarrow (which an
    Application Control policy blocks on this laptop since session 72). A table whose question goes unanswered is left
    out and reported, never read as absent."""
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "redivis"))
    import warnings
    import upload as up
    warnings.filterwarnings("ignore")
    acct, opened, out = up.account(), {}, {}
    for name in names:
        dataset = up.dataset_for(lic.get(name, ""))
        try:
            if dataset not in opened:
                opened[dataset] = open_read(acct, dataset)
            meta = up.table_meta(opened[dataset], name)
            if meta is None:
                out[name] = None
                continue
            col = cols.get(name)
            newest = stat_newest(opened[dataset].table(name).variable(col).get_statistics()) if col else None
            out[name] = (int(meta["numRows"]), newest)
        except Exception as exc:
            log(f"  could not read {name} on Redivis ({dataset}): {type(exc).__name__}: {str(exc)[:160]}")
    return out


def cloud_retrieval(names, lic, log):
    """{table: the newest retrieved_at of its published rows}, from Redivis's statistics; a table unread is left out."""
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "redivis"))
    import warnings
    import upload as up
    warnings.filterwarnings("ignore")
    acct, opened, out = up.account(), {}, {}
    for name in names:
        dataset = up.dataset_for(lic.get(name, ""))
        try:
            if dataset not in opened:
                opened[dataset] = open_read(acct, dataset)
            out[name] = stat_newest(opened[dataset].table(name).variable("retrieved_at").get_statistics())
        except Exception as exc:
            log(f"  could not read {name}'s retrieval on Redivis: {type(exc).__name__}: {str(exc)[:160]}")
    return out


def typed(df, types):
    """A frame read from Redivis's CSV export, as strings, given the types the reader of to_pandas_dataframe would have
    given it, so upload.as_erw_text writes the same text as before: dateTime as datetimes, float as floats, boolean as
    True and False; date, integer and string stay as written (as_erw_text writes them unchanged)."""
    for c, t in types.items():
        if c not in df.columns:
            continue
        if t == "dateTime":
            df[c] = pd.to_datetime(df[c].replace("", None), format="ISO8601")
        elif t == "float":
            df[c] = pd.to_numeric(df[c].replace("", None))
        elif t == "boolean":
            df[c] = df[c].map({"true": "True", "false": "False"}).fillna("")
    return df


def download_frame(table, tmpdir):
    """One Redivis table as a frame, through its CSV export (session 72: on this laptop an Application Control policy
    blocks the pyarrow module that Redivis's to_pandas_dataframe needs; the export needs none)."""
    types = {v.properties["name"]: v.properties.get("type") for v in table.list_variables()}
    path = table.download(os.path.join(tmpdir, "table.csv"), format="csv", overwrite=True, progress=False)
    path = path[0] if isinstance(path, list) else path
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    os.remove(path)
    return typed(df, types)


def restore(names, lic, log):
    """Each table into warehouse/output: from the archive first (session 305), else from its Redivis dataset under the
    daily export ceiling, header lines first. Returns {name: (rows, error, source)}."""
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "redivis"))
    sys.path.insert(0, os.path.join(ROOT, "warehouse"))
    import upload as up
    import restore_tables as rt
    import tempfile
    drafts = up.Drafts()
    sources = rt.Sources(redivis=False, log=log)
    headers, out = {}, {}
    tmpdir = tempfile.mkdtemp(prefix="erw-sync-")
    for name in names:
        t0 = time.time()
        n, source, note = sources.restore(name, os.path.join(OUT, name + ".csv"))
        if source is not None:
            out[name] = (n, None, "archive")
            log(f"  restored {name}: {n:,} rows in {time.time() - t0:.0f} s (from {source})")
            continue
        log(f"  {name}: not from the archive ({note[:240]}); Redivis, under the daily export ceiling")
        try:
            dataset = up.dataset_for(lic.get(name, ""))
            ds = drafts(dataset)
            meta = up.table_meta(ds, name)
            if meta is None:
                raise RuntimeError(f"not in the Redivis dataset {dataset}; rebuild it from the archive: python warehouse/archive/restore.py {name}")
            have = meta.get("numRows")
            nbytes = int(meta.get("numBytes") or 0) or int(1e9)
            day, done = sources.exported_today()
            if done + nbytes > rt.ceiling_bytes():
                raise RuntimeError(f"not asked of Redivis: {nbytes / 1e9:.2f} GB would bring {day}'s exports to "
                                   f"{(done + nbytes) / 1e9:.2f} GB, over the ceiling of {rt.ceiling_bytes() / 1e9:.1f} GB")
            t0 = time.time()
            df = up.as_erw_text(download_frame(ds.table(name), tmpdir))
            sources.record_export(name, nbytes)
            if have is not None and len(df) != int(have):
                raise RuntimeError(f"downloaded {len(df):,} rows, Redivis's count is {int(have):,}")
            if dataset not in headers:
                try:
                    h = download_frame(ds.table(up.HEADERS_TABLE), tmpdir)
                    h["line_no"] = pd.to_numeric(h["line_no"])
                    headers[dataset] = {t: [str(x) for x in g.sort_values("line_no")["line"]] for t, g in h.groupby("table")}
                except Exception as exc:
                    headers[dataset] = {}
                    log(f"  WARNING: no header lines from {up.HEADERS_TABLE} ({dataset}): {type(exc).__name__}")
            lines = [x for x in headers[dataset].get(name, []) if not x.startswith("Restored from the Redivis draft")]
            path = os.path.join(OUT, name + ".csv")
            tmp = path + ".sync"
            with open(tmp, "w", encoding="utf-8", newline="") as f:
                for x in lines:
                    f.write(f"# {x}\n")
                f.write(f"# Restored from the Redivis draft ({dataset}) by scripts/sync.py; the connector rewrites this header when it merges\n")
                df.to_csv(f, index=False, lineterminator="\n")
            os.replace(tmp, path)  # never half-written: a sync interrupted here leaves the old file or none
            out[name] = (len(df), None, "redivis")
            log(f"  restored {name}: {len(df):,} rows in {time.time() - t0:.0f} s ({dataset})")
        except Exception as exc:
            out[name] = (0, f"{type(exc).__name__}: {str(exc)[:200]}", "")
            log(f"  FAILED {name}: {out[name][1]}")
    return out


def main(argv=None, cloud_reader=None, restorer=None, retrieval_reader=None):
    ap = argparse.ArgumentParser(description="ERW sync: pull main, compare every table with Redivis, restore (session 59, 72)")
    ap.add_argument("--check", action="store_true", help="report only")
    ap.add_argument("--tables", help="only tables matching this regex")
    ap.add_argument("--refresh", action="store_true", help="also replace tables that have diverged from Redivis")
    ap.add_argument("--no-git", action="store_true")
    a = ap.parse_args(argv)
    log = lambda m: print(m, flush=True)  # noqa: E731
    retrieval_reader = retrieval_reader or ((lambda *_: {}) if cloud_reader else cloud_retrieval)
    cloud_reader, restorer = cloud_reader or cloud_state, restorer or restore
    if not a.no_git:
        log("git: " + pull())
    cov = pd.read_csv(COVERAGE, dtype=str, keep_default_na=False)
    if a.tables:
        cov = cov[cov["table"].str.contains(a.tables, regex=True)]
    lic = dict(zip(cov["table"], cov["license"]))
    os.makedirs(OUT, exist_ok=True)
    local, cols = {}, {}
    snapshots = set(cov.loc[cov["interval"] == "snapshot", "table"]) if "interval" in cov.columns else set()
    for t in cov["table"]:
        path = os.path.join(OUT, t + ".csv")
        if os.path.exists(path):
            n, col, newest = local_state(path, snapshot=t in snapshots)
            local[t], cols[t] = (n, newest), col
    cloud = cloud_reader(list(cov["table"]), lic, cols, log)
    unread = [t for t in cov["table"] if t not in cloud]
    groups = {k: [] for k in ("current", "missing", "behind", "ahead", "diverged", "not on Redivis")}
    for t in cov["table"]:
        if t in unread:
            continue
        if cloud[t] is None:
            groups["not on Redivis"].append(t)
            continue
        groups[classify(local.get(t), cloud[t], by_retrieval=cols.get(t) == "retrieved_at")].append(t)
    ask = [t for k in ("ahead", "diverged") for t in groups[k] if cols.get(t) != "retrieved_at"]
    mended = mended_elsewhere(ask, retrieval_reader(ask, lic, log), log) if ask else []
    for t, here, there in mended:
        k = "ahead" if t in groups["ahead"] else "diverged"
        groups[k].remove(t)
        groups["behind"].append(t)
        log(f"  {t}: more or other rows here, but retrieved {here} against {there} there: the later retrieval decides")
    log(f"tables in coverage: {len(cov)}; " + "; ".join(f"{k}: {len(v)}" for k, v in groups.items()) + f"; unread: {len(unread)}")
    fmt = lambda x: "none" if x is None else f"{x[0]:,} rows to {x[1] or 'no timestamp'}"  # noqa: E731
    for k in ("behind", "diverged"):
        for t in groups[k]:
            log(f"  {k}: {t}: here {fmt(local.get(t))}; Redivis {fmt(cloud[t])}")
    for t in groups["ahead"]:
        log(f"  AHEAD, not overwritten: {t}: here {fmt(local.get(t))}; Redivis {fmt(cloud[t])} (upload it, or it is lost with this machine)")
    for t in groups["not on Redivis"]:
        log(f"  not on Redivis: {t}" + ("" if t in local else ": and not here; rebuild it from the archive: python warehouse/archive/restore.py " + t))
    todo = groups["missing"] + groups["behind"] + (groups["diverged"] if a.refresh else [])
    if a.check or not todo:
        return 1 if unread else 0
    if mended:
        set_aside([t for t, *_ in mended], os.path.join(ROOT, "runs", "sync_aside"), log)
    log(f"restoring {len(todo)} tables (the archive first, Redivis last: session 305)")
    got = restorer(todo, lic, log)
    failed = [t for t, (_, e, *_) in got.items() if e]
    # session 305: a table rebuilt from the archive is checked against the archive's own run log (restore_tables.py);
    # Redivis's count may be older, when the export cap held an upload back
    off = [(t, n) for t, (n, e, *src) in got.items() if not e and (src or ["redivis"])[0] == "redivis" and n != cloud[t][0]]
    for t, n in off:
        log(f"  FAILED {t}: restored {n:,} rows, Redivis counted {cloud[t][0]:,}")
    log(f"sync: {len(got) - len(failed) - len(off)} restored, {len(failed) + len(off)} failed")
    return 1 if failed or off or unread else 0


if __name__ == "__main__":
    sys.exit(main())
