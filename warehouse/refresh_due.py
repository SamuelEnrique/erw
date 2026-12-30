#!/usr/bin/env python3
"""The nightly refresh: ask again for the public tables that no other schedule asks for (session 30103, chain 970).

Energy Research Warehouse (ERW). Most of the ERW's connectors were run once, by the session that wrote them, so their
tables stood at that day while their publishers went on. warehouse/config/refresh.csv names each such connector, how to
run it and the tables it writes; warehouse/metadata/rhythms.csv says how often each table's publisher posts. This step
asks the publishers whose next posting is due, the most overdue first, until its time is used:

    python warehouse/refresh_due.py --list                       # what is due, worst first; asks nobody
    python warehouse/refresh_due.py --minutes 60                 # the nightly step (warehouse/run_data_machine_tables.sh): pull, take, store, load
    python warehouse/refresh_due.py --only '^usbr_' --all        # these connectors, due or not
    python warehouse/refresh_due.py --pull-only                  # stage and weigh; needs no data lock and writes no table
    python warehouse/refresh_due.py --take-staged                # take what an earlier --pull-only staged; needs the lock

For each connector, in this order:
  1. It runs with --out-dir runs/refresh/<connector>/ (its own trial mode: the held table, the source registry and the
     status files are not touched), seeded with the held tables, under warehouse/pull_budget.py and with ERW_FRESH=1
     (warehouse/connectors/iso_prices.py: a saved raw file does not stand in for asking; robots.txt first; no paused,
     licensed or closed host).
  2. Each new table is weighed against the held one. It is refused, and the held table stays, when its units or sources
     are not the held ones, when its columns are not (an added x_ column is let in), when it is thinner (fewer than 98 rows
     for every 100 of a table of periods, 90 of a list), when its history starts later or ends earlier, when a variable of
     the held table is gone or stops where another comes in its place (a publisher renamed a series), or when the
     validator blocks it. A run whose line has a number under keep gives a part of its table: the publisher posts its
     newest edition only, or has withdrawn series it once gave. The held rows the new table does not give stay beside the
     new ones, as they were read ("N before": only those of the periods before the new table's first), and the new table
     must have at least N rows of its own. "rolling" under keep: the connector writes the newest months only, so the
     table's start may move on, by no more days than its end does.
  3. A table equal in every value is "nothing newer": the held file stays as it is and the ask is recorded.
  4. A newer table replaces the held one, under the data lock; its raw files and log join warehouse/raw and the logs.
Then the tables taken get their coverage rows, the archive and the live set (the loader takes only those a live-set rule
names); when one of these fails, the tables wait in runs/refresh/to_store.txt and the next run stores them first. Nothing
goes to Redivis from here; the daily run's upload finds them in the archive.

Every ask is a line of warehouse/metadata/refresh_status.csv, one a table: answered_at is the last day the publisher
answered, and stays when a later ask fails. warehouse/freshness.py, the health gate's half, reads it.
Exit 0 when the step did its work (a connector that failed is in the record, and its table closes the gate once it is
behind by more than its rhythm allows), 75 when nothing was due, 1 when the step itself or a store failed.
"""

import argparse
import ast
import concurrent.futures as cf
import csv
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import freshness  # noqa: E402

CONFIG = os.path.join(HERE, "config", "refresh.csv")
CONFIG_COLS = ["run", "connector", "args", "minutes", "host", "tables", "keep", "note"]
STATUS_COLS = ["table", "connector", "answered_at", "asked_at", "outcome", "newest_before", "newest_after", "rows_before",
               "rows_after", "seconds", "detail"]
SKIP = 75
NOT_LIVE = "no live-set table matches; nothing loaded"   # load.py's last word, exit 1, when --only names no table of the live set
THINNEST = {"period": 0.98, "ask": 0.90}
RESPACE = {"hourly": 3, "daily": 3, "weekly": 3, "monthly": 4, "quarterly": 7, "semiannual": 14, "annual": 14, "irregular": 28}
DISK_FLOOR_GB = 6.0   # below this no new pull starts: raw files are kept, and the machine shares its drive
NOT_COMPARED = {"retrieved_at", "vintage", "source_url"}
FORBIDDEN = re.compile(r"/misapp|/misdownload")   # ERCOT's two paths: the owner's ruling 2 of 6 November 2026


def put(src, dst):
    """os.replace, waiting for a file another program holds open for a moment (Windows: the search indexer, a reader)."""
    for wait in (0.2, 1, 3, 10, None):
        try:
            return os.replace(src, dst)
        except PermissionError:
            if wait is None:
                raise
            time.sleep(wait)


def now():
    return dt.datetime.now(dt.timezone.utc)


def script_of(connector):
    """The connector's file, from the repository's root: a connector, or a script of warehouse/derived."""
    for folder in ("connectors", "derived"):
        p = os.path.join(HERE, folder, connector + ".py")
        if os.path.exists(p):
            return p
    return None


def config(path=CONFIG):
    out = {}
    for r in freshness.rows_of(path):
        out[r["run"]] = dict(r, tables=[t for t in r["tables"].split(";") if t], minutes=float(r["minutes"] or 10))
    return out


def spell(args, today):
    """A run's arguments with their years filled in, so that no run stops at the year its connector was written in:
    {year} is this year; {year:638} the year that held the day 638 days ago (the newest full year of a publisher that
    posts a year's figures each October); {years:2025:84} every year from 2025 to the one that held the day 84 days ago
    (January's figures come in late March, and before then there is no file of the new year); {day:120} the day 120 days
    ago, {month:1100} its month; {today} and {yesterday}."""
    def held(days):
        return (today - dt.timedelta(days=int(days))).year
    args = re.sub(r"\{years:(\d{4}):(\d+)\}", lambda m: " ".join(str(y) for y in range(int(m.group(1)), held(m.group(2)) + 1)), args)
    args = re.sub(r"\{year:(\d+)\}", lambda m: str(held(m.group(1))), args)
    args = re.sub(r"\{day:(\d+)\}", lambda m: str(today - dt.timedelta(days=int(m.group(1)))), args)
    args = re.sub(r"\{month:(\d+)\}", lambda m: str(today - dt.timedelta(days=int(m.group(1))))[:7], args)
    return args.replace("{year}", str(today.year)).replace("{today}", str(today)).replace("{yesterday}", str(today - dt.timedelta(days=1))).split()


def code_strings(text):
    """The strings of a script's code: no comment, and no docstring (one that says a path is never asked is not an ask)."""
    tree = ast.parse(text)
    docs = {id(n.body[0].value) for n in ast.walk(tree) if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef))
            and n.body and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant)}
    return "\n".join(n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docs)


def takes_out_dir(path, text):
    """Whether a script takes --out-dir itself, or through a module of its own folder that it imports (the day-ahead energy
    and zone load connectors each share one)."""
    if '"--out-dir"' in text:
        return True
    for name in re.findall(r"^\s*(?:from|import) (\w+)", text, re.M):
        beside = os.path.join(os.path.dirname(path), name + ".py")
        if name != "iso_prices" and os.path.exists(beside):
            with open(beside, encoding="utf-8") as f:
                if '"--out-dir"' in f.read():
                    return True
    return False


def refused_here(connector):
    """Why this connector is never run by the refresh, or "": it is not there, or asks a path the owner has closed."""
    path = script_of(connector)
    if not path:
        return "no such script"
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if FORBIDDEN.search(code_strings(text)):
        return "it asks ERCOT's /misapp or /misdownload paths (ruling 2 of 6 November 2026)"
    if not takes_out_dir(path, text):
        return "it has no --out-dir, so it cannot be staged"
    if not re.search(r"^\s*(import iso_prices|from iso_prices)", text, re.M) and re.search(r"^\s*(import|from) (requests|urllib|http|httpx|aiohttp)\b", text, re.M):
        return "it does not use the shared request code, so nothing would read robots.txt first"
    return ""


def plan(conf, rhythms, coverage, status, today, everything=False, only=None, runs=()):
    """[(how overdue, connector)], worst first: the connectors with a table whose publisher should have posted since,
    and that have not answered within the last days (RESPACE). everything: due or not."""
    cov = {r["table"]: r for r in coverage}
    asks = freshness.last_asks(coverage, status, runs)
    tried = {r["table"]: freshness.day(r["asked_at"]) for r in status}
    lines = {r["table"]: r for r in rhythms}
    out = []
    for name, c in conf.items():
        if only and not re.search(only, name):
            continue
        worst = None
        for t in c["tables"]:
            row = lines.get(t)
            if not row or t not in cov or row["state"] != "live":
                continue
            v = freshness.judge(row, freshness.day(cov[t].get("ts_max")), asks.get(t), today)
            if v["verdict"] == "closed":   # a year's table whose year is whole
                continue
            answered = asks.get(t)
            rested = (answered is None or (today - answered).days >= RESPACE[row["rhythm"]]) and tried.get(t) != today   # an ask that failed: again the next night
            if everything or v["verdict"] == "unknown" or (v["late"] >= 0 and rested):
                over = v["late"] / (v["allowed"] or 1)
                worst = over if worst is None else max(worst, over)
        if worst is not None:
            out.append((round(worst, 2), name))
    return sorted(out, key=lambda x: (-x[0], x[1]))


# ---- a table, measured without holding it in memory ---------------------------------------------------------------------

def measure(path):
    """{cols, rows, first, newest, units, sources, vars, entities, digest} of a table file, read a row at a time. vars: each
    variable's newest period. digest: the same for two files with the same rows in any order, but for the columns that only
    say when and where a row was read."""
    with open(path, encoding="utf-8", newline="") as f:
        pos = f.tell()
        line = f.readline()
        while line.startswith("#"):
            pos = f.tell()
            line = f.readline()
        f.seek(pos)
        reader = csv.reader(f)
        cols = next(reader, [])
        at = {c: i for i, c in enumerate(cols)}
        when = at.get("ts_utc", at.get("event_date"))
        keep = [i for i, c in enumerate(cols) if c not in NOT_COMPARED]
        unit, src, var, ent = at.get("unit"), at.get("source"), at.get("variable"), at.get("entity")
        rows, total, first, newest, units, sources, names, entities = 0, 0, "", "", set(), set(), {}, set()
        for r in reader:
            if len(r) != len(cols):
                continue
            rows += 1
            total = (total + hash(tuple(r[i] for i in keep))) & 0xFFFFFFFFFFFFFFFF
            if unit is not None:
                units.add(r[unit])
            if src is not None:
                sources.add(r[src])
            if when is not None and r[when]:
                t = r[when]
                first = t if not first or t < first else first
                newest = t if t > newest else newest
                if var is not None and t > names.get(r[var], ""):
                    names[r[var]] = t
            if ent is not None:
                entities.add(r[ent])
    return {"cols": cols, "rows": rows, "first": first, "newest": newest, "units": units, "sources": sources, "vars": names,
            "entities": entities, "digest": total}


def some(names, n=3):
    names = sorted(names)
    return ", ".join(names[:n]) + (f" and {len(names) - n} more" if len(names) > n else "")


def moved(held, new):
    """Whether a table's start moved on by no more days than its end did: the newest N months, asked again."""
    days = lambda a, b: (dt.date.fromisoformat(b[:10]) - dt.date.fromisoformat(a[:10])).days
    return days(held["first"], new["first"]) <= days(held["newest"], new["newest"]) + 3    # months are of unlike lengths


def weigh(held, new, basis, registry, rolling=False):
    """(outcome, detail): "ok" (newer or revised), "nothing newer", or "refused" with why. held may be None (a first build)."""
    if not new["rows"]:
        return "refused", "the new table has no rows"
    strange = sorted(new["sources"] - registry) if registry else []
    if strange:
        return "refused", f"a source that warehouse/metadata/sources.csv does not hold: {', '.join(strange[:3])}"
    if held is None:
        return "ok", f"first build: {new['rows']:,} rows"
    if [c for c in new["cols"] if c in held["cols"]] != held["cols"] or any(not c.startswith("x_") for c in new["cols"] if c not in held["cols"]):
        return "refused", "its columns are not the held table's"
    if new["digest"] == held["digest"] and new["rows"] == held["rows"]:
        return "nothing newer", f"{new['rows']:,} rows, every value as held"
    more = sorted(new["units"] - held["units"])
    if more:
        return "refused", f"a unit the held table does not use: {', '.join(more[:3])}"
    gone = held["vars"].keys() - new["vars"].keys()
    if gone:
        return "refused", f"a variable of the held table is gone: {some(gone)}"
    came = new["vars"].keys() - held["vars"].keys()
    stopped = [v for v, t in held["vars"].items() if t == held["newest"] and new["vars"][v] <= t < new["newest"]]
    if came and stopped:
        return "refused", f"{some(came)} came where {some(stopped)} stopped: a series renamed?"
    if new["rows"] < held["rows"] * THINNEST[basis] and not (basis != "period" and held["rows"] - new["rows"] <= 2):
        return "refused", f"thinner: {new['rows']:,} rows where {held['rows']:,} are held"
    if basis == "period":
        if held["first"] and new["first"][:10] > held["first"][:10] and not (rolling and moved(held, new)):
            return "refused", f"its history starts on {new['first'][:10]}, the held one's on {held['first'][:10]}"
        if new["newest"][:10] < held["newest"][:10]:
            return "refused", f"it ends on {new['newest'][:10]}, the held one on {held['newest'][:10]}"
    lost = held["entities"] - new["entities"]
    return "ok", (f"{held['rows']:,} to {new['rows']:,} rows; newest {held['newest'][:10] or '-'} to {new['newest'][:10] or '-'}"
                  + (f"; {len(lost)} entities gone: {some(lost)}" if lost else ""))


def keep_rows(held_path, new_path, keep):
    """Put beside the new table's rows the held ones it does not give (a run with a number under keep): those whose key it
    lacks, or with "N before" those of the periods before its first. They stay as they were read: their own retrieved_at
    and vintage say when. Returns how many; ValueError when the new table has fewer than N rows of its own."""
    import pandas as pd
    least, _, before = keep.partition(" ")
    least = int(least)

    def read(path):
        head = []
        with open(path, encoding="utf-8", newline="") as f:
            for line in f:
                if not line.startswith("#"):
                    break
                head.append(line)
        return head, pd.read_csv(path, skiprows=len(head), dtype=str, keep_default_na=False, low_memory=False)
    (head, new), (_, held) = read(new_path), read(held_path)
    if len(new) < least:
        raise ValueError(f"{len(new):,} rows of its own, fewer than the {least:,} its line asks for")
    key = [c for c in ("entity", "variable", "ts_utc", "event") if c in new.columns] if "ts_utc" in new.columns else [c for c in ("entity_id", "event_id") if c in new.columns][:1]
    if not key or set(held.columns) - set(new.columns):
        raise ValueError("its columns are not the held table's")
    old = held[held["ts_utc"] < new["ts_utc"].min()] if before else held[~pd.MultiIndex.from_frame(held[key]).isin(pd.MultiIndex.from_frame(new[key]))]
    if old.empty:
        return 0
    both = pd.concat([old, new], ignore_index=True).fillna("")[list(new.columns)].sort_values(key, kind="stable")
    tmp = new_path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.writelines(x for x in head if not x.startswith("# Kept: "))
        f.write(f"# Kept: {len(old):,} rows " + (f"of the periods before {new['ts_utc'].min()[:10]}" if before else "the publisher's newest edition does not give")
                + ", as an earlier run read them (each row's retrieved_at says when); the counts above are the newest run's (warehouse/refresh_due.py)\n")
        both.to_csv(f, index=False, lineterminator="\n")
    put(tmp, new_path)
    return len(old)


# ---- one connector ------------------------------------------------------------------------------------------------------

class Refresh:
    def __init__(self, data_root=ROOT, log=print, run=subprocess.run, conf=None):
        self.root, self.log, self.run, self.conf = os.path.abspath(data_root), log, run, conf or {}
        self.out = os.path.join(self.root, "warehouse", "output")
        self.meta = os.path.join(self.root, "warehouse", "metadata")
        self.stage = os.path.join(self.root, "runs", "refresh")
        self.status_path = os.path.join(self.meta, "refresh_status.csv")
        self.lock, self.short, self.hurt = threading.Lock(), False, []   # short: the drive has no room; hurt: held tables a run wrote into

    def folder(self, name):
        return os.path.join(self.stage, name)

    def seed(self, name, tables):
        """The held tables beside the new ones, as the connector would find them: a link, no second copy on the drive."""
        d = self.folder(name)
        os.makedirs(d, exist_ok=True)
        for t in tables:
            src, dst = os.path.join(self.out, t + ".csv"), os.path.join(d, t + ".csv")
            if not os.path.exists(src):
                continue
            tmp = dst + ".seed"
            if os.path.exists(tmp):
                put(tmp, dst)
            try:
                os.link(src, tmp)
            except OSError:
                shutil.copy2(src, tmp)
            put(tmp, dst)

    def command(self, name, conf):
        path = script_of(conf["connector"])
        with open(path, encoding="utf-8") as f:
            fresh = ["--fresh"] if '"--fresh"' in f.read() else []
        args = spell(conf["args"], now().date())
        return [sys.executable, os.path.join(HERE, "pull_budget.py"), "--step", f"refresh_{name}", "--minutes", f"{conf['minutes']:g}", "--",
                sys.executable, path] + args + [f for f in fresh if f not in args] + ["--out-dir", self.folder(name)]

    def pull(self, name, conf, basis, registry):
        """Run one connector into its folder and weigh what it wrote. Returns its verdict, also saved beside the tables."""
        t0, d = time.time(), self.folder(name)
        verdict = {"connector": name, "asked_at": now().strftime("%Y-%m-%dT%H:%M:%SZ"), "tables": {}, "taken": False}
        why = refused_here(conf["connector"])
        if why:
            for t in conf["tables"]:
                verdict["tables"][t] = {"outcome": "failed", "detail": f"not run: {why}"}
            return self.save(name, verdict, t0)
        self.seed(name, conf["tables"])
        before = {t: stamp(os.path.join(self.out, t + ".csv")) for t in conf["tables"]}
        env = dict(os.environ, ERW_FRESH="1", ERW_RAW_SAVED=os.path.join(self.root, "warehouse", "raw"), PYTHONUTF8="1", OPENBLAS_NUM_THREADS="1")
        out = os.path.join(d, "run.out")
        with open(out, "w", encoding="utf-8") as f:
            rc = self.run(self.command(name, conf), cwd=ROOT, env=env, stdout=f, stderr=subprocess.STDOUT).returncode
        hurt = [t for t, was in before.items() if written_in_place(was, stamp(os.path.join(self.out, t + ".csv")))]
        if hurt:   # iso_prices' keep_links stops this first; a script that got past it is found here
            self.hurt += hurt
            for t in conf["tables"]:
                verdict["tables"][t] = {"outcome": "failed", "detail": f"THE RUN WROTE INTO THE HELD TABLE ({', '.join(hurt)}): bring it back from the archive (warehouse/archive/restore.py) before anything reads it"}
            return self.save(name, verdict, t0)
        if rc != 0:
            with open(out, encoding="utf-8", errors="replace") as f:
                lines = [x.strip() for x in f if x.strip()]
            said = next((x for x in reversed(lines) if re.search(r"FAILED|SKIPPED|Error|not asked", x)), lines[-1] if lines else "no output")
            for t in conf["tables"]:
                verdict["tables"][t] = {"outcome": "failed", "detail": f"exit {rc}: {said}"[:300]}
            return self.save(name, verdict, t0)
        for t in conf["tables"]:
            verdict["tables"][t] = self.weigh_table(name, t, basis.get(t, "period"), registry)
        return self.save(name, verdict, t0)

    def weigh_table(self, name, table, basis, registry):
        held_path, new_path = os.path.join(self.out, table + ".csv"), os.path.join(self.folder(name), table + ".csv")
        if not os.path.exists(new_path):
            return {"outcome": "failed", "detail": "the run wrote no such table"}
        held = measure(held_path) if os.path.exists(held_path) else None
        same = held is not None and os.path.samefile(held_path, new_path)   # the seed stands: the run wrote nothing
        keep, kept = self.conf.get(name, {}).get("keep"), 0
        if keep and keep != "rolling" and held is not None and not same:
            try:
                kept = keep_rows(held_path, new_path, keep)
            except ValueError as exc:
                return {"outcome": "refused", "detail": str(exc)}
        new = held if same else measure(new_path)
        outcome, detail = ("nothing newer", "the run kept the held table") if same else weigh(held, new, basis, registry, rolling=keep == "rolling")
        if kept:
            detail += f"; {kept:,} held rows kept beside the run's own"
        if outcome == "ok":
            r = self.run([sys.executable, os.path.join(HERE, "validate", "erw_validate.py"), new_path], cwd=ROOT, capture_output=True, text=True,
                         encoding="utf-8", errors="replace")
            if r.returncode != 0:
                said = [x.strip() for x in (r.stdout or "").splitlines() if x.strip()]
                outcome, detail = "refused", f"the validator blocks it: {said[-1] if said else 'exit ' + str(r.returncode)}"[:300]
        return {"outcome": outcome, "detail": detail, "held_sha": sha(held_path), "rows_before": held["rows"] if held else 0,
                "rows_after": new["rows"], "newest_before": (held["newest"] if held else "")[:10], "newest_after": new["newest"][:10]}

    def save(self, name, verdict, t0):
        verdict["seconds"] = round(time.time() - t0)
        os.makedirs(self.folder(name), exist_ok=True)
        with open(os.path.join(self.folder(name), "verdict.json"), "w", encoding="utf-8") as f:
            json.dump(verdict, f, indent=1)
        said = "; ".join(f"{t}: {v['outcome']} ({v['detail']})" for t, v in verdict["tables"].items())
        self.log(f"{name} {verdict['seconds']} s: {said}"[:600])
        return verdict

    # ---- under the data lock ---------------------------------------------------------------------------------------------

    def take(self, verdict, basis, registry):
        """Put one connector's newer tables in the place of the held ones. Returns the tables taken."""
        import lock
        name, taken = verdict["connector"], []
        for t, v in verdict["tables"].items():
            if v["outcome"] != "ok":
                continue
            held, new = os.path.join(self.out, t + ".csv"), os.path.join(self.folder(name), t + ".csv")
            if sha(held) != v["held_sha"]:   # another run wrote the held table since: weigh again, against what is held now
                v.update(self.weigh_table(name, t, basis.get(t, "period"), registry))
                if v["outcome"] != "ok":
                    continue
            lock.require(None, f"taking {t}")   # whichever checkout asks: the held table is always a data write
            put(new, held)
            taken.append(t)
        for kind, place in (("raw", os.path.join(self.root, "warehouse", "raw")), ("logs", os.path.join(self.out, "logs"))):
            self.join(os.path.join(self.folder(name), kind), place)
        verdict["taken"] = True
        with open(os.path.join(self.folder(name), "verdict.json"), "w", encoding="utf-8") as f:
            json.dump(verdict, f, indent=1)
        return taken

    def join(self, src, dst):
        """The run's raw files and log to where the table's header says they are. A name already there is left as it is."""
        if not os.path.isdir(src):
            return
        for base, _, files in os.walk(src):
            to = os.path.join(dst, os.path.relpath(base, src))
            os.makedirs(to, exist_ok=True)
            for f in files:
                if not os.path.exists(os.path.join(to, f)):
                    put(os.path.join(base, f), os.path.join(to, f))

    def record(self, verdicts):
        """One line a table in refresh_status.csv, its last ask; answered_at stays when an ask had no answer."""
        with self.lock:
            rows = {r["table"]: r for r in freshness.rows_of(self.status_path)}
            for d in verdicts:
                for t, v in d["tables"].items():
                    old = rows.get(t, {})
                    rows[t] = {"table": t, "connector": d["connector"], "asked_at": d["asked_at"],
                               "answered_at": d["asked_at"] if v["outcome"] in freshness.OK else old.get("answered_at", ""),
                               "outcome": v["outcome"], "newest_before": v.get("newest_before", ""), "newest_after": v.get("newest_after", ""),
                               "rows_before": v.get("rows_before", ""), "rows_after": v.get("rows_after", ""), "seconds": d["seconds"],
                               "detail": re.sub(r"\s+", " ", str(v["detail"]))[:300]}
            tmp = self.status_path + ".tmp"
            with open(tmp, "w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, STATUS_COLS, lineterminator="\n")
                w.writeheader()
                w.writerows(rows[t] for t in sorted(rows))
            put(tmp, self.status_path)

    def waiting(self, tables=None):
        """The tables taken whose stores are still to come (runs/refresh/to_store.txt); with tables, that list written."""
        path = os.path.join(self.stage, "to_store.txt")
        if tables is not None:
            os.makedirs(self.stage, exist_ok=True)
            with open(path + ".tmp", "w", encoding="utf-8") as f:
                f.write("".join(t + "\n" for t in sorted(tables)))
            put(path + ".tmp", path)
        if not os.path.exists(path):
            return set()
        with open(path, encoding="utf-8") as f:
            return {x.strip() for x in f if x.strip()}

    def stores(self, tables, load=True):
        """Coverage, the archive and the live set for the tables taken, and for those an earlier run could not store. True
        when all three passed."""
        tables = self.waiting(self.waiting() | set(tables))
        if not tables:
            return True
        ok, only = True, "^(" + "|".join(sorted(tables)) + ")$"
        os.makedirs(self.stage, exist_ok=True)
        steps = [("coverage", ["warehouse/metadata/build_coverage.py", "--only", only]),
                 ("archive", ["warehouse/archive/archive.py", "write", "--tables", only])]
        if load:
            steps.append(("live set", ["warehouse/supabase/load.py", "--no-vacuum", "--only", only]))
        for step, cmd in steps:
            out = os.path.join(self.stage, f"stores_{step.replace(' ', '_')}.out")
            with open(out, "w", encoding="utf-8") as f:
                rc = self.run([sys.executable, os.path.join(self.root, cmd[0])] + cmd[1:], cwd=self.root, stdout=f, stderr=subprocess.STDOUT).returncode
            if rc != 0 and step == "live set":
                with open(out, encoding="utf-8", errors="replace") as f:
                    if f.read().rstrip().endswith(NOT_LIVE):   # most public tables stay in Redivis: nothing to load is no fault
                        self.log(f"live set: none of the {len(tables)} tables is in it")
                        continue
            self.log(f"{step} of {len(tables)} tables exit={rc} ({os.path.relpath(out, self.root).replace(os.sep, '/')})")
            if rc != 0:
                ok = False
                break   # coverage is a gate for what follows it, and the live set is never newer than the archive
        if ok and load:
            self.waiting(set())
        return ok


def sha(path):
    if not os.path.exists(path):
        return ""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for part in iter(lambda: f.read(1 << 20), b""):
            h.update(part)
    return h.hexdigest()


def stamp(path):
    """The held table as the drive knows it: which file it is, its size and when it was last written."""
    try:
        s = os.stat(path)
    except OSError:
        return None
    return s.st_ino, s.st_size, s.st_mtime_ns


def written_in_place(was, now_is):
    """The same file with other contents. A table replaced by another run (a new file under its name) is not that."""
    return was is not None and now_is is not None and was[0] == now_is[0] and was != now_is


def free_gb(path):
    return shutil.disk_usage(path).free / 1e9


def hosts(conf_row):
    """The hosts a run asks: its `host` column, two or more parted by a semicolon."""
    return {h.strip() for h in conf_row["host"].split(";") if h.strip()}


def pull_all(r, names, conf, basis, registry, minutes, workers=3, on_done=None):
    """Pull the connectors in order, several at once but never two on one host, until the minutes are used, the drive is
    short of room or a held table was written into. Returns the verdicts and the connectors left."""
    end, verdicts, busy, cond = time.time() + minutes * 60, [], set(), threading.Condition()
    waiting = list(names)

    def work():
        while True:
            with cond:
                while True:
                    if not waiting or time.time() >= end:
                        return
                    if r.short or r.hurt:
                        return
                    if free_gb(r.root) < DISK_FLOOR_GB:
                        r.log(f"under {DISK_FLOOR_GB:g} GB free: no new pull is started, {len(waiting)} connectors left")
                        r.short = True
                        return
                    pick = next((n for n in waiting if not hosts(conf[n]) & busy), None)
                    if pick:
                        break
                    cond.wait(2)
                waiting.remove(pick)
                busy.update(hosts(conf[pick]))
            try:
                try:
                    v = r.pull(pick, conf[pick], basis, registry)
                except Exception as exc:  # noqa: BLE001  one connector's fault is its own: the others go on
                    v = r.save(pick, {"connector": pick, "asked_at": now().strftime("%Y-%m-%dT%H:%M:%SZ"), "taken": False, "tables":
                                      {t: {"outcome": "failed", "detail": f"{type(exc).__name__}: {exc}"[:300]} for t in conf[pick]["tables"]}}, time.time())
                with cond:
                    verdicts.append(v)
                if on_done:
                    on_done(v)
            finally:
                with cond:
                    busy.difference_update(hosts(conf[pick]))
                    cond.notify_all()

    with cf.ThreadPoolExecutor(max_workers=workers) as pool:
        for f in [pool.submit(work) for _ in range(workers)]:
            f.result()
    return verdicts, waiting


def inputs_first(names, conf, notes):
    """The derived tables' runs in an order where one that is built from another's table comes after it: rhythms.csv's note
    of a derived table names what it is built from."""
    words = {n: set(re.findall(r"\w+", " ".join(notes.get(t, "") for t in conf[n]["tables"]))) for n in names}
    out, left = [], list(names)
    while left:
        ready = next((n for n in left if not any(words[n] & set(conf[m]["tables"]) for m in left if m != n)), left[0])
        out.append(ready)
        left.remove(ready)
    return out


def staged(r, conf, only=None):
    out = []
    for name in sorted(conf):
        p = os.path.join(r.folder(name), "verdict.json")
        if os.path.exists(p) and not (only and not re.search(only, name)):
            with open(p, encoding="utf-8") as f:
                v = json.load(f)
            if not v.get("taken"):
                out.append(v)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Ask again for the public tables no other schedule asks for (session 30103)")
    ap.add_argument("--list", action="store_true", help="what is due, worst first; asks nobody")
    ap.add_argument("--minutes", type=float, default=60, help="no new pull starts after this many minutes (default 60)")
    ap.add_argument("--workers", type=int, default=3, help="pulls at once, never two on one host (default 3)")
    ap.add_argument("--only", metavar="REGEX", help="only the connectors whose name matches")
    ap.add_argument("--all", action="store_true", help="due or not")
    ap.add_argument("--pull-only", action="store_true", help="stage and weigh; no data lock, no table written")
    ap.add_argument("--take-staged", action="store_true", help="take what an earlier --pull-only staged")
    ap.add_argument("--no-load", action="store_true", help="leave the live set as it is")
    ap.add_argument("--data-root", default=ROOT, help="the checkout that holds warehouse/output (default: this one)")
    a = ap.parse_args(argv)
    conf = config()
    r = Refresh(a.data_root, conf=conf)
    rhythms = freshness.rows_of(freshness.RHYTHMS)
    basis = {x["table"]: x["basis"] for x in rhythms}
    registry = {x["source"] for x in freshness.rows_of(os.path.join(r.meta, "sources.csv"))}
    if a.take_staged:
        verdicts, left = staged(r, conf, a.only), []
    else:
        due = plan(conf, rhythms, freshness.rows_of(os.path.join(r.meta, "coverage.csv")), freshness.rows_of(r.status_path), now().date(), a.all, a.only,
                   freshness.rows_of(os.path.join(r.meta, "run_status.csv")))
        if a.list:
            for over, name in due:
                print(f"{over:7.2f}  {name}: {', '.join(conf[name]['tables'])}")
            print(f"{len(due)} connectors due of {len(conf)}")
            return 0
        if not due and not r.waiting():
            print("dm_refresh_due SKIPPED: no table of the refresh list is due")
            return SKIP
        names, end = [n for _, n in due], time.time() + a.minutes * 60
        derived = [n for n in names if os.path.basename(os.path.dirname(script_of(conf[n]["connector"]) or "")) == "derived"]
        verdicts, left = pull_all(r, [n for n in names if n not in derived], conf, basis, registry, a.minutes, a.workers)
    taken = []
    if not a.pull_only:
        for v in verdicts:
            taken += r.take(v, basis, registry)
        r.record(verdicts)
    if not a.take_staged:   # after the sources: a derived table is built from what is held now, and put in place before the next
        for name in inputs_first(derived, conf, {x["table"]: x["note"] for x in rhythms}):
            more, late = pull_all(r, [name], conf, basis, registry, max(0, (end - time.time()) / 60), 1)
            verdicts, left = verdicts + more, left + late
            if not a.pull_only:
                for v in more:
                    taken += r.take(v, basis, registry)
                r.record(more)
    if a.pull_only:
        print(f"staged: {len(verdicts)} connectors asked, {len(left)} left; no table written")
        return 1 if r.short or r.hurt else 0
    ok = r.stores(taken, load=not a.no_load)
    n = {k: sum(1 for v in verdicts for t in v["tables"].values() if t["outcome"] == k) for k in ("ok", "nothing newer", "refused", "failed")}
    bad = [f"{t} ({x['outcome']}: {x['detail'][:80]})" for v in verdicts for t, x in v["tables"].items() if x["outcome"] in ("refused", "failed")]
    print(f"refresh: {n['ok']} tables newer, {n['nothing newer']} with nothing newer at the publisher, {n['refused']} refused, {n['failed']} not answered; "
          f"{len(left)} connectors left for the next run" + (f", the drive having under {DISK_FLOOR_GB:g} GB free" if r.short else "")
          + ("; " + "; ".join(bad[:6]) if bad else ""))
    return 0 if ok and not r.short and not r.hurt else 1


if __name__ == "__main__":
    sys.exit(main())
