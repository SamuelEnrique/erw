#!/usr/bin/env python3
"""Resolve a rebase's conflicts in the ERW's generated metadata, row by row (session 11200, chain 760, part E).

The data machine's nightly commit (warehouse/run_data_machine.sh, dm_commit) rebases its page files and records onto
main, and main moves all day (landings, the GitHub daily run, other windows' records). From 21 to 28 November 2026 the
rebase stopped nearly every night on the generated metadata both sides rewrite, and the day's files stayed here until a
session replayed them by hand (chain 701's runs/c701/resolve_csv.py and resolve_md.py, the rule used here):

  warehouse/metadata/coverage.csv          each table's row from the side with the later last_run
  warehouse/metadata/archive_manifest.csv  each table's row from the side with the later archived_at
  warehouse/metadata/redivis_uploads.csv   each table's row from the side with the later uploaded_at
  warehouse/metadata/sources.csv           each source's row from the side with the later last_seen, its tables joined
                                           and its first_seen the earlier
  docs/coverage.md                         each table's line from the side whose coverage.csv row is later
  package/llms.txt                         written again from the merged metadata (scripts/build_llms.py)

Session 30001 (chain 970): the page files both daily runs build are resolved too, a build at a time. On 18 December 2026
the rebase stopped on the board's and the data center's files, which GitHub's daily run and the data machine each write
every day, and every night after it stopped on the same files. Each build stamps its own time ("built"), so the whole
build is taken from the side that built it later (as sessions did by hand), never a file of one build beside a file of
the other:

  site/data/board.json, site/public/board/**                       the stamp of site/data/board.json
  site/data/datacenter/index.json, site/data/datacenter/*_YYYY.json   the stamp of index.json (the folder's other files
                                                                   have builders of their own and are left)

Lines outside a conflict hunk are kept as they are. Run in the checkout while a rebase is stopped. Exit 0 when every
unmerged file was one of these and is resolved and staged; 1 when any other file is unmerged (nothing is staged then:
the caller aborts the rebase as before); 2 on an error.

    python scripts/resolve_metadata.py
"""
import csv
import io
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_KINDS = {
    "warehouse/metadata/coverage.csv": ("table", "last_run"),
    "warehouse/metadata/archive_manifest.csv": ("table", "archived_at"),
    "warehouse/metadata/redivis_uploads.csv": ("table", "uploaded_at"),
    "warehouse/metadata/sources.csv": ("source", "last_seen"),
}
MD = "docs/coverage.md"
LLMS = "package/llms.txt"
KNOWN = set(CSV_KINDS) | {MD, LLMS}
# (the file that carries the build's stamp, the paths of that build as git pathspecs, the same as a pattern)
BUILDS = [("site/data/board.json", ["site/data/board.json", "site/public/board"], re.compile(r"^site/(data/board\.json|public/board/.+)$")),
          ("site/data/datacenter/index.json", ["site/data/datacenter/index.json", ":(glob)site/data/datacenter/*_[0-9][0-9][0-9][0-9].json"],
           re.compile(r"^site/data/datacenter/(index|[a-z]+_\d{4})\.json$"))]
TABLE_LINE = re.compile(r"^\| `([^`]+)` \|")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")


def hunks(lines):
    """Split lines into ('keep', line) and ('hunk', ours, theirs) items."""
    out, side, a, b = [], 0, [], []
    for ln in lines:
        if ln.startswith("<<<<<<< "):
            side, a, b = 1, [], []
        elif ln.startswith("=======") and side == 1:
            side = 2
        elif ln.startswith(">>>>>>> ") and side == 2:
            out.append(("hunk", a, b))
            side = 0
        elif side == 1:
            a.append(ln)
        elif side == 2:
            b.append(ln)
        else:
            out.append(("keep", ln))
    if side:
        raise ValueError("a conflict hunk is not closed")
    return out


def resolve_csv(path, key, when):
    text = open(os.path.join(ROOT, path), encoding="utf-8", newline="").read()
    lines = text.splitlines(keepends=True)
    header, cols = lines[0], next(csv.reader([lines[0]]))
    body = []
    for item in hunks(lines[1:]):
        if item[0] == "keep":
            body.append(item[1])
            continue
        a = list(csv.DictReader(io.StringIO("".join([header] + item[1]))))
        b = list(csv.DictReader(io.StringIO("".join([header] + item[2]))))
        ak, bk = {r[key]: r for r in a}, {r[key]: r for r in b}
        order = list(ak) + [k for k in bk if k not in ak]
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
        for k in order:
            x, y = ak.get(k), bk.get(k)
            if x and y:
                r = dict(y if (y.get(when) or "") > (x.get(when) or "") else x)
                if path.endswith("sources.csv"):
                    tabs = set(filter(None, (x.get("tables") or "").split(";"))) | set(filter(None, (y.get("tables") or "").split(";")))
                    r["tables"] = ";".join(sorted(tabs))
                    r["first_seen"] = min(filter(None, [x.get("first_seen"), y.get("first_seen")]), default="")
            else:
                r = x or y
            w.writerow(r)
        body.append(buf.getvalue())
    open(os.path.join(ROOT, path), "w", encoding="utf-8", newline="").write(header + "".join(body))


def last_runs(stage):
    """coverage.csv's last_run by table on one side of the merge (stage 2 ours, 3 theirs); {} when absent."""
    r = git("show", f":{stage}:warehouse/metadata/coverage.csv")
    if r.returncode != 0:
        r = git("show", "HEAD:warehouse/metadata/coverage.csv") if stage == 2 else r
    if r.returncode != 0:
        return {}
    return {row["table"]: row["last_run"] for row in csv.DictReader(io.StringIO(r.stdout))}


def resolve_md(o, t):
    p = os.path.join(ROOT, MD)
    lines = open(p, encoding="utf-8", newline="").read().splitlines(keepends=True)
    out = []
    for item in hunks(lines):
        if item[0] == "keep":
            out.append(item[1])
            continue
        a, b = item[1], item[2]
        ka = {TABLE_LINE.match(x).group(1): x for x in a if TABLE_LINE.match(x)}
        kb = {TABLE_LINE.match(x).group(1): x for x in b if TABLE_LINE.match(x)}
        for k in list(ka) + [k for k in kb if k not in ka]:
            if k in ka and k in kb:
                out.append(kb[k] if (t.get(k) or "") > (o.get(k) or "") else ka[k])
            else:
                out.append(ka.get(k) or kb.get(k))
        rest_a = [x for x in a if not TABLE_LINE.match(x)]
        rest_b = [x for x in b if not TABLE_LINE.match(x)]
        out.extend(rest_b if rest_b else rest_a)
    open(p, "w", encoding="utf-8", newline="").write("".join(out))


def other_side():
    """The commit being merged or replayed: REBASE_HEAD while a rebase is stopped, MERGE_HEAD while a merge is."""
    for ref in ("REBASE_HEAD", "MERGE_HEAD", "CHERRY_PICK_HEAD"):
        if git("rev-parse", "-q", "--verify", ref).returncode == 0:
            return ref
    raise ValueError("no merge and no rebase is stopped here")


def built(ref, path):
    """The build's own stamp on one side."""
    r = git("show", f"{ref}:{path}")
    stamp = json.loads(r.stdout).get("built") if r.returncode == 0 else None
    if not isinstance(stamp, str) or not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", stamp):
        raise ValueError(f"{path} carries no build stamp on {ref}: {stamp!r}")
    return stamp


def resolve_build(stamp_file, paths):
    """One whole build from the side that built it later; HEAD's when both say the same second."""
    ref = other_side()
    side = ref if built(ref, stamp_file) > built("HEAD", stamp_file) else "HEAD"
    r = git("restore", f"--source={side}", "--staged", "--worktree", "--", *paths)
    if r.returncode != 0:
        raise ValueError(f"{stamp_file}: git restore from {side}: {r.stderr.strip()[-200:]}")
    print(f"{stamp_file}: the build of {built(side, stamp_file)} kept, from {side}")


def main():
    unmerged = [f for f in git("diff", "--name-only", "--diff-filter=U").stdout.split() if f]
    if not unmerged:
        print("no unmerged file")
        return 0
    builds = [(b[0], b[1]) for b in BUILDS if any(b[2].match(f) for f in unmerged)]
    paged = {f for f in unmerged if any(b[2].match(f) for b in BUILDS)}
    other = [f for f in unmerged if f not in KNOWN and f not in paged]
    if other:
        print("unmerged files that are not generated metadata, left for the caller:", " ".join(other))
        return 1
    for stamp_file, paths in builds:
        resolve_build(stamp_file, paths)
    names, unmerged = unmerged, [f for f in unmerged if f not in paged]
    o, t = last_runs(2), last_runs(3)
    for f in unmerged:
        if f in CSV_KINDS:
            resolve_csv(f, *CSV_KINDS[f])
        elif f == MD:
            resolve_md(o, t)
    if LLMS in unmerged:
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_llms.py")], cwd=ROOT,
                           capture_output=True, text=True)
        if r.returncode != 0:
            print("build_llms.py failed:", r.stderr[-300:])
            return 2
    for f in unmerged:
        text = open(os.path.join(ROOT, f), encoding="utf-8", newline="").read()
        if re.search(r"^(<<<<<<< |>>>>>>> )", text, re.M):
            print(f, "still holds conflict markers")
            return 2
        git("add", "--", f)
    print("resolved and staged:", " ".join(names))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001  the caller aborts the rebase on any failure
        print("resolve_metadata failed:", exc)
        sys.exit(2)
