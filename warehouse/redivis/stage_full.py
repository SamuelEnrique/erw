#!/usr/bin/env python3
"""The first full release of the public record, staged in the Stanford draft (chain 885, session 17601). Never releases.

Energy Research Warehouse (ERW). The uploader's own steps (warehouse/redivis/upload.py: the license gate, the true
replace, the description from the codebook and the provenance header, the proof by the draft's listing, the manifest),
driven in batches that each end well inside a ten-minute shell, so that a table is never stopped between its delete and
its upload. The release itself is a person's click on Redivis (docs/reviews/review-2026-12-11-release.md).

    python warehouse/redivis/stage_full.py validate --list FILE --dir DIR
        the validator on each listed table, its exit code recorded (runs/c885/validate.csv); read only
    python warehouse/redivis/stage_full.py send --list FILE --dir DIR [--budget-s 420]
        send the listed tables not yet sent (state: runs/c885/sent.csv); each must have passed the validator
        (runs/c885/validate.csv, exit 0, the same folder); stops before a table that would not finish in the budget
    python warehouse/redivis/stage_full.py prove
        list the draft once; every sent table whose numRows equals its CSV's rows is recorded in the Stanford manifest
        (warehouse/metadata/redivis_uploads_stanford.csv); a failed upload is named, and its table removed (never an
        empty table left in the draft)
    python warehouse/redivis/stage_full.py remove TABLE
        remove a table whose ERW verdict is no longer public from the draft and from the manifest
    python warehouse/redivis/stage_full.py metadata --dir DIR
        erw_headers rebuilt in full from the public tables in DIR (and the lines of the draft's starter table, which is
        not an ERW table on disk), then erw_coverage and erw_sources
    python warehouse/redivis/stage_full.py describe [--package docs/redivis/release-full/tables.csv] [--budget-s 420]
        each table's description from the release package and its columns' labels from the codebook
    python warehouse/redivis/stage_full.py listing
        the draft's tables, rows and bytes, to runs/c885/draft_listing.csv (read only; no lock)

Every write needs the data lock (warehouse/lock.py), taken in the main checkout of the data machine (LOCK_ROOT).
"""
import argparse
import csv
import datetime as dt
import importlib.util
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
# The run's state (what was validated, sent, proved and described): one folder a staging, so a later version starts
# with an empty one (--state, or ERW_STAGE_STATE); chain 885's is runs/c885. Every mode skips what its folder records.
STATE = os.environ.get("ERW_STAGE_STATE") or os.path.join(ROOT, "runs", "c885")
LOCK_ROOT = os.environ.get("ERW_LOCK_ROOT", r"C:\Users\Shared\Documents\erw")
STARTER = "eia930_iso_hourly_demand_2019_2025"  # released in v1.0 (session 663); not a table of coverage.csv
SEND_MB_PER_S = float(os.environ.get("ERW_SEND_MB_PER_S") or 5)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


sys.path.insert(0, HERE)
up = load("upload", os.path.join(HERE, "upload.py"))
up.use_target("stanford")


def require():
    lock = load("erw_lock_main", os.path.join(LOCK_ROOT, "warehouse", "lock.py"))
    lock.require(what="the Stanford draft's staging")


def rows(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def append(path, fields, row):
    new = not os.path.exists(path)
    with open(path, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if new:
            w.writeheader()
        w.writerow(row)


SENT = os.path.join(STATE, "sent.csv")
SENT_COLS = ["table", "expected", "digest", "newest", "sent_at", "dir", "seconds"]
PROVEN = os.path.join(STATE, "proven.csv")
PROVEN_COLS = ["table", "expected", "actual", "proved_at", "problem"]


def norm(p):
    return os.path.normcase(os.path.abspath(p))


def send(list_file, folder, budget):
    require()
    start = time.time()
    names = [ln.strip() for ln in open(list_file, encoding="utf-8") if ln.strip()]
    sent = {r["table"] for r in rows(SENT)}
    with open(os.path.join(STATE, "validate.csv"), encoding="utf-8", newline="") as f:  # table, rc, time, folder
        passed = {r[0] for r in csv.reader(f) if len(r) >= 4 and r[1] == "0" and norm(r[3]) == norm(folder)}
    verdicts, lic = up.erw_verdicts(), up.licenses()
    man = up.read_manifest().set_index("table")
    ds = up.Drafts()(up.PUBLIC)
    present = {t.name for t in ds.list_tables()}
    n = 0
    for name in names:
        if name in sent:
            continue
        path = os.path.join(folder, name + ".csv")
        mb = os.path.getsize(path) / 1e6
        if time.time() - start + 20 + mb / SEND_MB_PER_S > budget:
            print(f"stop before {name} ({mb:,.0f} MB): it would not finish inside the budget", flush=True)
            break
        if verdicts.get(name) != "public" or lic.get(name) != "public":
            print(f"REFUSED {name}: ERW verdict {verdicts.get(name)!r}, coverage {lic.get(name)!r}", flush=True)
            continue
        if name not in passed:
            print(f"REFUSED {name}: no validator pass recorded for {folder}", flush=True)
            continue
        t0 = time.time()
        tmp = os.path.join(up.TMP, f"{name}.csv")
        os.makedirs(up.TMP, exist_ok=True)
        header, n_rows, digest, first = up.data_file(path, tmp)
        newest = up.newest_ts(path) if up.judged_by_newest(name) else ""
        why = up.shrink_refusal(name, n_rows, man, set(), newest=newest)
        if why:
            os.remove(tmp)
            print(f"REFUSED {name}: {why}", flush=True)
            continue
        try:
            up.push(ds, name, header, None, "public", events=first == "event_id", dataset=up.PUBLIC, data_path=tmp,
                    expected=n_rows, present=present, wait=False)
        except Exception as exc:  # noqa: BLE001 - named, and the next table goes on
            print(f"FAIL {name}: {type(exc).__name__}: {' '.join(str(exc).split())[:300]}", flush=True)
            append(PROVEN, PROVEN_COLS, dict(table=name, expected=n_rows, actual="", proved_at=now(), problem=f"send failed: {type(exc).__name__}: {' '.join(str(exc).split())[:200]}"))
            continue
        present.add(name)
        secs = round(time.time() - t0)
        append(SENT, SENT_COLS, dict(table=name, expected=n_rows, digest=digest, newest=newest, sent_at=now(), dir=folder, seconds=secs))
        n += 1
        print(f"sent {name}: {n_rows:,} rows, {mb:,.1f} MB in {secs} s", flush=True)
    print(f"sent {n} tables in {round(time.time() - start)} s", flush=True)


def validate(list_file, folder):
    """The validator, the gate a table passes before upload, run once a table (its own exit code recorded in
    runs/c885/validate.csv: table, exit code, time, folder; never piped). Read only; no lock."""
    import subprocess
    names = [ln.strip() for ln in open(list_file, encoding="utf-8") if ln.strip()]
    path = os.path.join(STATE, "validate.csv")
    done = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8", newline="") as f:
            done = {(r[0], norm(r[3])) for r in csv.reader(f) if len(r) >= 4}
    bad = 0
    for name in names:
        if (name, norm(folder)) in done:
            continue
        out = os.path.join(STATE, "validate", name + ".out")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fo:
            rc = subprocess.call([sys.executable, os.path.join(ROOT, "warehouse", "validate", "erw_validate.py"),
                                  os.path.join(folder, name + ".csv")], stdout=fo, stderr=subprocess.STDOUT)
        with open(path, "a", encoding="utf-8", newline="") as f:
            csv.writer(f).writerow([name, rc, now(), folder])
        bad += rc != 0
        print(f"{name}: validator exit {rc}", flush=True)
    print(f"validated {len(names)} listed tables; {bad} not passed", flush=True)


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def prove():
    require()
    sent = rows(SENT)
    done = {r["table"] for r in rows(PROVEN) if not r["problem"]}
    left = [r for r in sent if r["table"] not in done]
    ds = up.Drafts()(up.PUBLIC)
    listed = {t.name: int(t.properties.get("numRows") or 0) for t in ds.list_tables()}
    man = up.read_manifest().set_index("table")
    ok, waiting = 0, []
    for r in left:
        name, exp = r["table"], int(r["expected"])
        if listed.get(name) == exp:
            man.loc[name, ["data_sha256", "rows", "uploaded_at", "redivis_table", "dataset", "migrated_to", "newest_ts_utc"]] = [
                r["digest"], str(exp), r["sent_at"], name, up.PUBLIC, "", r["newest"]]
            append(PROVEN, PROVEN_COLS, dict(table=name, expected=exp, actual=exp, proved_at=now(), problem=""))
            ok += 1
            continue
        status = ""
        try:
            u = ds.table(name).upload(f"{name}.csv").get()
            status = u.properties.get("status") or ""
            if status == "failed":
                msg = u.properties.get("errorMessage") or ""
                ds.table(name).delete()
                append(PROVEN, PROVEN_COLS, dict(table=name, expected=exp, actual=listed.get(name, ""), proved_at=now(),
                                                 problem=f"upload failed: {' '.join(str(msg).split())[:200]}"))
                print(f"FAILED {name}: {msg}", flush=True)
                continue
        except Exception as exc:  # noqa: BLE001
            status = f"{type(exc).__name__}: {str(exc)[:120]}"
        waiting.append(f"{name} ({listed.get(name)} of {exp:,}; {status})")
    up.write_manifest(man.reset_index().rename(columns={"index": "table"}))
    print(f"proved {ok}; still waiting {len(waiting)}" + (": " + "; ".join(waiting) if waiting else ""), flush=True)


def remove(name):
    require()
    if up.erw_verdicts().get(name) == "public":
        raise SystemExit(f"{name} is public by its ERW verdict; not removed")
    ds = up.Drafts()(up.PUBLIC)
    if up.table_meta(ds, name) is not None:
        ds.table(name).delete()
        print(f"removed {name} from the draft of {up.PUBLIC}", flush=True)
    else:
        print(f"{name} is not in the draft of {up.PUBLIC}", flush=True)
    man = up.read_manifest()
    if name in set(man["table"]):
        up.write_manifest(man[man["table"] != name])
        print(f"removed {name}'s line from the Stanford manifest", flush=True)


def metadata(folder, override=None):
    require()
    import pandas as pd
    ds = up.Drafts()(up.PUBLIC)
    verdicts = up.erw_verdicts()
    hrows = []
    for r in rows(os.path.join(ROOT, "warehouse", "metadata", "coverage.csv")):
        name = r["table"]
        if verdicts.get(name) != "public":
            continue
        path = os.path.join(override, name + ".csv") if override and os.path.exists(os.path.join(override, name + ".csv")) \
            else os.path.join(folder, name + ".csv")
        for i, line in enumerate(up.split_header(path)[0], 1):
            hrows.append((name, i, line))
    kept = pd.DataFrame(columns=["table", "line_no", "line"])
    if up.table_meta(ds, up.HEADERS_TABLE) is not None:
        old = up.read_frame(ds.table(up.HEADERS_TABLE))
        kept = old[old["table"] == STARTER][["table", "line_no", "line"]]
    h = pd.concat([kept, pd.DataFrame(hrows, columns=["table", "line_no", "line"])], ignore_index=True)
    h["line_no"] = h["line_no"].astype(int)
    data = h.sort_values(["table", "line_no"]).to_csv(index=False, lineterminator="\n")
    stamp = now()
    exp, act = up.push(ds, up.HEADERS_TABLE, [f"Provenance header lines of every ERW table in {up.PUBLIC}, uploaded {stamp}"],
                       data, "public", dataset=up.PUBLIC)
    print(f"{'ok  ' if exp == act else 'FAIL'} {up.HEADERS_TABLE}: {exp:,} lines of {h['table'].nunique()} tables "
          f"({len(kept)} kept of {STARTER}), Redivis count(*) {act:,}", flush=True)
    for rname, rel in up.CONFIG["metadata_tables"].items():
        with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            text = f.read()
        exp, act = up.push(ds, rname, [f"ERW metadata file {rel}, uploaded {stamp}"], text, "public")
        print(f"{'ok  ' if exp == act else 'FAIL'} {rname}: {exp:,} rows, Redivis count(*) {act:,}", flush=True)


DESCRIBED = os.path.join(STATE, "described.csv")
DESCRIBED_COLS = ["table", "description", "labels", "at"]


def describe(package, budget):
    """Each release table's description from the package (docs/redivis/release-full/tables.csv, redivis_description:
    what a row is, units, span, rows, read dates, source, license, citation) and its columns' labels from the codebook
    (warehouse/redivis/codebook.py set_labels). Resumes from runs/c885/described.csv; stops at the budget."""
    require()
    start = time.time()
    cb = load("codebook", os.path.join(HERE, "codebook.py"))
    done = {r["table"] for r in rows(DESCRIBED)}
    ds = up.Drafts()(up.PUBLIC)
    present = {t.name for t in ds.list_tables()}
    n = 0
    for r in rows(package):
        t = r["table"]
        if t in done or t not in present:
            continue
        if time.time() - start > budget:
            print(f"stop at the budget before {t}", flush=True)
            break
        rt = ds.table(t)
        set_d = 0
        if (rt.get().properties.get("description") or "") != r["redivis_description"]:
            try:
                rt.update(description=r["redivis_description"])
                set_d = 1
            except Exception as exc:  # noqa: BLE001 - a refused description is named; the next table goes on
                print(f"{t}: description refused ({type(exc).__name__}: {str(exc)[:160]})", flush=True)
                set_d = -1
        labels = cb.set_labels(rt, t)
        append(DESCRIBED, DESCRIBED_COLS, dict(table=t, description=set_d, labels=labels, at=now()))
        n += 1
    print(f"described {n} tables in {round(time.time() - start)} s", flush=True)


def listing():
    ds = up.Drafts()(up.PUBLIC)
    out = []
    for t in ds.list_tables():
        p = t.properties
        out.append(dict(table=t.name, rows=p.get("numRows"), bytes=p.get("numBytes"), variables=p.get("variableCount"),
                        updated=p.get("updatedAt")))
    path = os.path.join(STATE, "draft_listing.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(sorted(out, key=lambda r: r["table"]))
    print(f"{len(out)} tables in the draft of {up.PUBLIC}; {sum(int(r['bytes'] or 0) for r in out) / 1e9:.2f} GB -> {path}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mode", choices=["validate", "send", "prove", "remove", "metadata", "describe", "listing"])
    ap.add_argument("table", nargs="?")
    ap.add_argument("--list")
    ap.add_argument("--dir")
    ap.add_argument("--override-dir", help="metadata: a table found here is read from here (the tables rebuilt from the archive)")
    ap.add_argument("--budget-s", type=int, default=420)
    ap.add_argument("--state", help="the folder of this staging's records (default runs/c885, or ERW_STAGE_STATE)")
    ap.add_argument("--package", default=os.path.join(ROOT, "docs", "redivis", "release-full", "tables.csv"))
    a = ap.parse_args(argv)
    if a.state:
        global STATE, SENT, PROVEN, DESCRIBED
        STATE = os.path.abspath(a.state)
        SENT, PROVEN, DESCRIBED = (os.path.join(STATE, n) for n in ("sent.csv", "proven.csv", "described.csv"))
    os.makedirs(STATE, exist_ok=True)
    if a.mode == "validate":
        validate(a.list, a.dir)
    elif a.mode == "send":
        send(a.list, a.dir, a.budget_s)
    elif a.mode == "prove":
        prove()
    elif a.mode == "remove":
        remove(a.table)
    elif a.mode == "metadata":
        metadata(a.dir, a.override_dir)
    elif a.mode == "describe":
        describe(a.package, a.budget_s)
    else:
        listing()
    return 0


if __name__ == "__main__":
    sys.exit(main())
