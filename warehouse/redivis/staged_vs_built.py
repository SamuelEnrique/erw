#!/usr/bin/env python3
"""Set each staged table that was rebuilt from the archive beside its writer's own output, row by row (chain 1010, LIB-13).

Energy Research Warehouse (ERW). The first full release was staged in the Redivis draft on 11 December 2026. The
list of what was staged is docs/redivis/release-full/tables.csv. Most tables were staged from the file its connector
or builder wrote. Some were staged from "a copy rebuilt from the ERW archive": the archive's replay of the table, used
where the machine that staged did not hold the writer's own file. This script asks, for each of those, whether the
archive's replay holds the same rows as the file the writer wrote.

It reads and compares. It changes no table, releases nothing and settles nothing. It needs no data lock: the one file
it writes is the list, outside warehouse/output.

    python warehouse/redivis/staged_vs_built.py                               # this checkout's warehouse
    python warehouse/redivis/staged_vs_built.py --warehouse C:/path/to/erw/warehouse
    python warehouse/redivis/staged_vs_built.py --max-mb 2000 eia930_all_emissions
    python warehouse/redivis/staged_vs_built.py --out docs/state/staged_vs_built_c1010.md

For each table it needs two things on the machine:

  the writer's own file   warehouse/output/<table>.csv whose first line is not "Rebuilt from the ERW archive". A file
                          that is itself a rebuilt copy says nothing: it would be the archive set beside the archive.
  the archive's lines     warehouse/archive/<table>/<YYYY-MM>.csv (or, with --from-bucket, the parts in the bucket).

Where both are there it makes two comparisons, each of whole rows (every column but retrieved_at, which the archive
keeps from the run that first archived a row's values), counted as rows and not as totals, so that a row held twice
on one side or a changed value is seen even when the counts agree:

  1. the archive's replay as of its latest run, beside the writer's file: this is the verdict, "same" or "differs";
  2. the replay as of the run the staged copy names, beside the writer's file: how many of the staged copy's rows the
     writer's file no longer holds. Rows the writer added later are expected and are counted apart.

Where one is missing the table is listed as "not compared" with the reason. Exit code: 0 no compared table differs,
1 at least one differs, 2 bad input. A consolidated table (warehouse/metadata/table_migrations.csv) is not replayed
here: warehouse/archive/restore.py <table> --check --no-write compares it through the map, partition by partition.
"""

import argparse
import csv
import datetime as dt
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
LIST = os.path.join(ROOT, "docs", "redivis", "release-full", "tables.csv")
MARK = "rebuilt from the ERW archive"
REBUILT_LINE = "# Rebuilt from the ERW archive"
RUN = re.compile(r"as of run (\S+) \(([^)]+)\)")
NOT_HERE = "this machine's file is itself a copy rebuilt from the archive; the writer's own file is on the machine that ran the writer"


PART = ("the writer's file is here; the archive's lines on this machine are not the whole archive of this table (their replay gives "
        "{got:,} rows, and {run} recorded {want}): the bucket holds every run's lines, so run it with --from-bucket")


def whole(rows, recorded):
    """True where a replay gives the rows its run recorded. A replay with no recorded count is not taken as whole."""
    return recorded is not None and rows == recorded


def staged_from_archive(path=LIST):
    """[(table, staged_from)] of the staged tables whose staged_from names the archive, in the list's order."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(r["table"], r["staged_from"]) for r in csv.DictReader(f) if MARK in r["staged_from"]]


def whose(path):
    """'own' (the writer's file), 'rebuilt' (a copy rebuilt from the archive) or 'absent'."""
    if not os.path.isfile(path):
        return "absent"
    with open(path, encoding="utf-8") as f:
        return "rebuilt" if f.readline().startswith(REBUILT_LINE) else "own"


def frame(path):
    """The table's rows as strings. The header lines are skipped by count: a '#' inside a value is kept."""
    import pandas as pd
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return pd.read_csv(path, skiprows=n, dtype=str, keep_default_na=False, na_values=[], encoding="utf-8")


def _archive():
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "archive"))
    import archive as A   # noqa: E402
    import restore as R   # noqa: E402
    return A, R


def diff(rebuilt, built):
    """Two frames as rows: {'rebuilt', 'built', 'only_rebuilt', 'only_built', 'same', 'note'}. A row is every column
    but retrieved_at, as the archive compares values; a row held twice on one side and once on the other counts once."""
    import numpy as np
    A, _ = _archive()
    out = {"rebuilt": len(rebuilt), "built": len(built), "only_rebuilt": "", "only_built": "", "same": False, "note": ""}
    if sorted(rebuilt.columns) != sorted(built.columns):
        a, b = set(rebuilt.columns), set(built.columns)
        out["note"] = ("the columns differ: only in the replay " + (", ".join(sorted(a - b)) or "none")
                       + "; only in the writer's file " + (", ".join(sorted(b - a)) or "none"))
        return out
    ha, ca = np.unique(np.asarray(A.row_hashes(rebuilt)), return_counts=True)
    hb, cb = np.unique(np.asarray(A.row_hashes(built)), return_counts=True)
    both, ia, ib = np.intersect1d(ha, hb, assume_unique=True, return_indices=True)
    shared = int(np.minimum(ca[ia], cb[ib]).sum())
    out["only_rebuilt"], out["only_built"] = int(ca.sum()) - shared, int(cb.sum()) - shared
    out["same"] = out["only_rebuilt"] == 0 and out["only_built"] == 0
    return out


def compare(table, staged_from, warehouse, max_bytes, from_bucket=False):
    """One row of the list for one table."""
    row = {"table": table, "staged_from": staged_from, "verdict": "not compared", "why": "", "rebuilt": "", "built": "",
           "only_rebuilt": "", "only_built": "", "as_of": "", "staged_rows": "", "staged_only": ""}
    path = os.path.join(warehouse, "output", table + ".csv")
    kind = whose(path)
    if kind == "absent":
        row["why"] = "no file of this table is on this machine"
        return row
    if kind == "rebuilt":
        row["why"] = NOT_HERE
        return row
    if os.path.getsize(path) > max_bytes:
        row["why"] = (f"the writer's file is here and is larger than this run's limit ({os.path.getsize(path) / 1e6:,.0f} MB "
                      f"against {max_bytes / 1e6:,.0f} MB): run it alone with --max-mb")
        return row
    A, R = _archive()
    A.ARCH, A.OUT = os.path.join(warehouse, "archive"), os.path.join(warehouse, "output")
    R.MIGRATIONS = os.path.join(warehouse, "metadata", "table_migrations.csv")
    if R.members_of(table):
        row["why"] = "a consolidated table: warehouse/archive/restore.py --check --no-write compares it through the map"
        return row
    if not from_bucket and not os.path.isdir(os.path.join(A.ARCH, table)):
        row["why"] = "the writer's file is here; the archive's lines of this table are not on this machine (the bucket holds them)"
        return row
    built = frame(path)
    try:
        header, latest, expected = R.rebuild(table, None, from_bucket)
    except (SystemExit, Exception) as exc:      # replay says "nothing archived" by SystemExit
        row["why"] = f"the archive could not be replayed: {type(exc).__name__}: {str(exc)[:160]}"
        return row
    m = RUN.search(header[0]) if header else None
    if not whole(len(latest), expected):
        # a machine's month files hold the lines of its own runs only; the bucket holds every run's. A replay of part
        # of the archive would be called a difference of the table, which it is not
        row["why"] = PART.format(got=len(latest), run=m.group(1) if m else "its latest run",
                                 want="no count" if expected is None else f"{expected:,}")
        return row
    d = diff(latest, built)
    row.update(verdict="same" if d["same"] else "differs", why=d["note"], rebuilt=d["rebuilt"], built=d["built"],
               only_rebuilt=d["only_rebuilt"], only_built=d["only_built"], as_of=m.group(1) if m else "")
    del latest
    staged = RUN.search(staged_from)
    if staged:
        try:
            head, then, want = R.rebuild(table, staged.group(2), from_bucket)
            # only when the lines here reach the very run the staged copy names, and give the rows it recorded
            if whole(len(then), want) and head and staged.group(1) in head[0]:
                s = diff(then, built)
                row.update(staged_rows=s["rebuilt"], staged_only=s["only_rebuilt"])
        except (SystemExit, Exception) as exc:
            row["why"] = (row["why"] + "; " if row["why"] else "") + f"the staged run could not be replayed: {type(exc).__name__}"
    return row


def _n(v):
    return f"{v:,}" if isinstance(v, int) else (v or "")


def report(results, when, warehouse="", machine=""):
    """The list, as markdown. Counts and table names only: no row of any table."""
    same = [r for r in results if r["verdict"] == "same"]
    differ = [r for r in results if r["verdict"] == "differs"]
    rest = [r for r in results if r["verdict"] == "not compared"]
    lines = [
        "# Staged tables rebuilt from the archive, beside their writers' own output",
        "",
        f"Written {when} by `warehouse/redivis/staged_vs_built.py` (chain 1010, item LIB-13)"
        + (f", on {machine}" if machine else "") + (f", reading `{warehouse}`" if warehouse else "") + ".",
        "",
        "Release nothing, settle nothing: this is a list. No table was changed, and nothing here says which side is right.",
        "",
        f"The staged release's list (`docs/redivis/release-full/tables.csv`) names {len(results)} tables staged from "
        "\"a copy rebuilt from the ERW archive\". For each, the archive's replay is set beside the file its connector or "
        "builder wrote, as whole rows (every column but `retrieved_at`), where this machine holds both.",
        "",
        f"**{len(same)} same, {len(differ)} differ, {len(rest)} not compared.**",
        "",
    ]
    if differ:
        lines += ["## Differ", "",
                  "| Table | Rows in the replay | Rows in the writer's file | Only in the replay | Only in the writer's file | Replay as of run | Note |",
                  "|---|---|---|---|---|---|---|"]
        lines += [f"| `{r['table']}` | {_n(r['rebuilt'])} | {_n(r['built'])} | {_n(r['only_rebuilt'])} | {_n(r['only_built'])} | "
                  f"{r['as_of']} | {r['why']} |" for r in differ]
        lines.append("")
    if same:
        lines += ["## Same", "",
                  "| Table | Rows on each side | Replay as of run | Rows of the staged run's replay | Of them, not in the writer's file today |",
                  "|---|---|---|---|---|"]
        lines += [f"| `{r['table']}` | {_n(r['rebuilt'])} | {r['as_of']} | {_n(r.get('staged_rows', ''))} | {_n(r.get('staged_only', ''))} |"
                  for r in same]
        lines.append("")
    if differ and any(r.get("staged_rows", "") != "" for r in differ):
        lines += ["Of the tables that differ, the staged run's replay beside the writer's file today:", ""]
        lines += [f"- `{r['table']}`: {_n(r['staged_rows'])} rows in the staged run's replay, {_n(r['staged_only'])} of them not in the "
                  "writer's file today." for r in differ if r.get("staged_rows", "") != ""]
        lines.append("")
    if rest:
        why = {}
        for r in rest:
            why.setdefault(r["why"], []).append(r)
        lines += ["## Not compared", ""]
        for reason, rows in sorted(why.items(), key=lambda kv: -len(kv[1])):
            lines += [f"{len(rows)}: {reason}.", "", "| Table | Staged from |", "|---|---|"]
            lines += [f"| `{r['table']}` | {r['staged_from'].replace('a copy rebuilt from the ERW archive, as of ', '')} |" for r in rows]
            lines.append("")
    lines += [
        "## What it would take to compare the rest",
        "",
        "A table is \"not compared\" where this machine holds no file its writer wrote. The writers of most of these tables run "
        "on GitHub's runner in the daily run, which archives the rows and keeps no file. To compare them, run this script on the "
        "machine that has just run the writers, after the archive step and before the files are dropped, with `--from-bucket` "
        "where the archive's lines are not on that machine. That is a builder's run, and this chain made none.",
        "",
    ]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Staged tables rebuilt from the archive, beside their writers' own output (read only)")
    ap.add_argument("tables", nargs="*", help="only these tables (default: every staged table that names the archive)")
    ap.add_argument("--warehouse", default=os.path.join(ROOT, "warehouse"), help="the warehouse folder to read (output and archive)")
    ap.add_argument("--max-mb", type=float, default=200, help="skip a writer's file larger than this (default 200)")
    ap.add_argument("--from-bucket", action="store_true", help="read the archive's parts in the bucket, not the local month files")
    ap.add_argument("--out", help="write the list here (markdown); default: print it")
    ap.add_argument("--machine", default="", help="the machine's name, for the list's first line")
    args = ap.parse_args(argv)
    named = staged_from_archive()
    if args.tables:
        unknown = set(args.tables) - {t for t, _ in named}
        if unknown:
            print("not staged from the archive: " + ", ".join(sorted(unknown)), file=sys.stderr)
            return 2
        named = [(t, s) for t, s in named if t in set(args.tables)]
    if not os.path.isdir(os.path.join(args.warehouse, "output")):
        print(f"no output folder under {args.warehouse}", file=sys.stderr)
        return 2
    results = []
    for t, s in named:
        r = compare(t, s, args.warehouse, args.max_mb * 1e6, args.from_bucket)
        results.append(r)
        print(f"{r['verdict']:<12} {t}" + (f": {r['why']}" if r["why"] else "")
              + (f" ({_n(r['rebuilt'])} and {_n(r['built'])} rows; {_n(r['only_rebuilt'])} and {_n(r['only_built'])} only on one side)"
                 if r["verdict"] != "not compared" else ""), flush=True)
    when = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    text = report(results, when, "", args.machine)      # the folder's path is the machine's own, and is not printed
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    else:
        print(text)
    return 1 if any(r["verdict"] == "differs" for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
