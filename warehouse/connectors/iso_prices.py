#!/usr/bin/env python3
"""Day-ahead and real-time prices for US ISOs, in the ERW series shape.

Energy Research Warehouse (ERW) shared price connector. One function per ISO
(`pull_ercot`, `pull_caiso`, `pull_nyiso`, `pull_miso`, `pull_spp`,
`pull_isone`) pulls day-ahead (DAM) and real-time (RTM) prices through
gridstatus and returns them in the `series` shape of docs/datastandard.md. The
CLI writes one CSV per ISO and market to warehouse/output/, a run log to
warehouse/output/logs/, and every raw file the ISO returned to
warehouse/raw/<iso>/<run_id>/ (gitignored) with a manifest.

    python warehouse/connectors/iso_prices.py ercot --days 30
    python warehouse/connectors/iso_prices.py all --days 30

Rules shared by every ISO (session 1 and 2 decisions, archive/sessions/SESSION_*_REPORT.md):
  - Window: the N complete operating days before today, in the ISO's local
    time. DAM also includes any later operating day whose results are already
    published and complete (the next-day auction), marked by `vintage`.
  - Strict completeness: a market's file is written only if every node has
    every interval in the window. Otherwise nothing is written for that market
    and the reason is logged. A forward DAM day is included only if complete.
  - Where the ISO publishes 5-minute real-time prices, the file holds 15-minute
    means: each value is the mean of exactly three 5-minute prices, and a
    quarter hour missing any of them is incomplete. The variable name says so.
  - Real data only. A failed download is retried, then fails the market.

Every row records where it came from: `source` (iso:report), `source_url` (the
exact file when one file supplied the day, otherwise the report page),
`retrieved_at`, and `vintage` (the ISO's publish time where it gives one:
ERCOT document publish time, else the file's HTTP Last-Modified header).
PJM is not included: its data API needs a key the ERW does not have yet.
"""

import argparse
import datetime as dt
import hashlib
import io
import os
import re
import sys
import threading
import time
import traceback
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime

import pandas as pd
import requests

import gridstatus
from gridstatus import Ercot, Markets
from gridstatus.base import NoDataFoundException

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(ROOT, "warehouse", "output")
LOG_DIR = os.path.join(OUT_DIR, "logs")
RAW_DIR = os.path.join(ROOT, "warehouse", "raw")
METADATA_DIR = os.path.join(ROOT, "warehouse", "metadata")  # sources.csv lives here
STATUS_DIR = os.path.join(ROOT, "runs", "status")  # per-connector status of the latest run


def set_out_dir(path):
    """Redirect every output of a trial run (CSVs, logs, raw, registry, status) under path."""
    global OUT_DIR, LOG_DIR, RAW_DIR, METADATA_DIR, STATUS_DIR
    OUT_DIR = os.path.abspath(path)
    LOG_DIR = os.path.join(OUT_DIR, "logs")
    RAW_DIR = os.path.join(OUT_DIR, "raw")
    METADATA_DIR = os.path.join(OUT_DIR, "metadata")
    STATUS_DIR = os.path.join(OUT_DIR, "status")
    os.makedirs(OUT_DIR, exist_ok=True)


# ---------------------------------------------------------------------------
# Source registry and run status (session 5 rulings)
# ---------------------------------------------------------------------------

SOURCE_COLS = ["source", "publisher", "report", "report_url", "document_list", "license",
               "tables", "first_seen", "last_seen"]
# The one place the license rule lives in code (docs/datastandard.md states it):
# PJM data are licensed for internal use only; every other source is public.
INTERNAL_ORGS = {"pjm"}


def license_of(source):
    return "internal" if source.split(":", 1)[0].lower() in INTERNAL_ORGS else "public"


# Session 89 (Samuel's ruling of 4 October 2026): a publisher whose pulls are paused. The list is
# warehouse/metadata/paused_sources.csv, one row per publisher: when, why, the terms quoted, who ruled, until what.
# Every connector that requests a publisher's servers asks paused() first and makes no request when it answers. The
# tables and pages of a paused publisher stay as they are: nothing is deleted, nothing is rewritten. To lift a pause,
# delete its row. The file is read from the repository whatever the output directory of a trial run.
PAUSED_FILE = os.path.join(ROOT, "warehouse", "metadata", "paused_sources.csv")


def paused_rows():
    if not os.path.exists(PAUSED_FILE):
        return []
    return pd.read_csv(PAUSED_FILE, dtype=str, keep_default_na=False).to_dict("records")


# Session 206 (the owner's ruling of 12 October 2026, docs/state/scheduled_failures_2026-10-12.md rows 13 to 15 and 19):
# a known gap (warehouse/metadata/known_gaps.csv: a publisher that answers GitHub's runner HTTP 202 with no body, or
# does not answer it) is still asked from the runner, and when the pull fails there it is recorded as skipped, not
# failed, and the connector exits skip_exit() (75, the skip exit warehouse/health.py and run_other read). The table is
# refreshed by the data machine's daily run (warehouse/run_data_machine.sh). On any other machine the failure is a
# failure, as before: there the gap is not expected.
KNOWN_GAPS_FILE = os.path.join(ROOT, "warehouse", "metadata", "known_gaps.csv")


def known_gap(table):
    """The row of known_gaps.csv for this table or source (a dict), or None."""
    if not os.path.exists(KNOWN_GAPS_FILE):
        return None
    for r in pd.read_csv(KNOWN_GAPS_FILE, dtype=str, keep_default_na=False).to_dict("records"):
        if r["table"] == table:
            return r
    return None


def on_runner():
    return os.environ.get("GITHUB_ACTIONS") == "true"


# What a publisher's refusal looks like in a connector's last error line: an HTTP status, a timeout or a connection that
# did not open, the retries' own words, an answer that is not the document asked for. A connector's own refusal (a row
# ceiling, a validator, a parse of a document that did arrive) names none of these and stays a failure on the runner too.
PUBLISHER_REFUSAL = re.compile(r"HTTP \d{3}|Timeout|Timed out|timed out|ConnectionError|Connection refused|Connection reset|"
                               r"Max retries|failed after \d+ attempts|is not the workbook|answered no|RemoteDisconnected|"
                               r"NameResolutionError|SSLError", re.I)


# Session 271, the CARB rule (the owner's ruling of 14 October 2026): a publisher that has not published within a
# connector's limit is "stale at source": a skip with that reason, a yellow row of the health record, never a failed
# step and never a red day. The same for any publisher's lag. A connector's own age check says "<n> days old (limit
# <m>)"; warehouse/health.py and warehouse/metadata/run_status.py read the same words (each keeps its own copy of the
# pattern: health.py imports no connector).
STALE_MARK = "stale at source"
PUBLISHER_LAG = re.compile(r"\b\d+ days old \(limit \d+|stale at source", re.I)


def stale_skip(error):
    """The reason, beginning "stale at source", when this error is a publisher's lag (session 271), or None."""
    s = " ".join(str(error).split())
    if not PUBLISHER_LAG.search(s):
        return None
    return s[:300] if s.lower().startswith(STALE_MARK) else f"{STALE_MARK}: {s[:280]}"


def gap_skip(table, error):
    """Why a failed pull of this table is a skip (session 206), or None: on GitHub's runner, a table of known_gaps.csv
    whose error is the publisher's answer (PUBLISHER_REFUSAL). Anywhere else, for any other table, and for a connector's
    own refusal (a ceiling, a parse), None: the failure stands. Session 271: on any machine and for any table, an error
    that is the publisher's lag is a skip too (stale_skip)."""
    stale = stale_skip(error)
    if stale:
        return stale
    g = known_gap(table) if on_runner() else None
    if not g or not PUBLISHER_REFUSAL.search(str(error)):
        return None
    return (f"a known gap on the GitHub runner since {g['since']} ({g['decided']}): {str(error)[:160]}; refreshed by the "
            "data machine's daily run (warehouse/run_data_machine.sh); warehouse/metadata/known_gaps.csv")


def skip_exit():
    """The exit code for a step that decided it should not run: ERW_SKIP_EXIT (warehouse/health.py sets 75), else 75."""
    return int(os.environ.get("ERW_SKIP_EXIT") or 75)


def paused(scope):
    """The pause of a publisher's pulls, as its row of paused_sources.csv (a dict), or None. scope: "miso"."""
    for r in paused_rows():
        if r["scope"] == str(scope).lower():
            return r
    return None


def pause_line(scope):
    """One line saying why nothing was requested, for a log, a status and the terminal."""
    r = paused(scope)
    return (f"PAUSED since {r['paused_on']}: {r['reason']} ({r['terms_url']}); pending {r['until']}. "
            f"No request made; the tables stay as they are. warehouse/metadata/paused_sources.csv")


def pause_note(source, publisher):
    """The note a paused publisher's rows carry in the source registry's report column, or "" for any other row."""
    for r in paused_rows():
        if re.search(r["match"], source) or re.search(r["match"], publisher):
            return (f" [PAUSED {r['paused_on']}: {r['reason']}; pulls paused pending {r['until']} "
                    f"(docs/methods/{r['scope']}_pause.md)]")   # session 172: one note a paused publisher
    return ""


def paused_outlets():
    """The news outlets of paused publishers: a story of theirs is never opened on their own site."""
    return {o for r in paused_rows() for o in r["outlets"].split(";") if o}


def paused_host(host):
    """The pause row whose outlets hold this host (or a parent domain of it), or None. Session 172: a connector that
    takes an address checks the host as well as the scope, so a paused publisher's server is never asked by any path."""
    h = (host or "").lower().strip()
    if not h:
        return None
    for r in paused_rows():
        for o in r["outlets"].split(";"):
            o = o.lower().strip()
            if o and (h == o or h.endswith("." + o)):
                return r
    return None


def update_sources(entries):
    """Merge report descriptions into warehouse/metadata/sources.csv, keyed by source.

    Like the tables, the registry only grows: a later run updates a report's
    description and last_seen and adds tables, never removes an entry, so
    erw.cite() can always name a report used by any earlier run.
    """
    os.makedirs(METADATA_DIR, exist_ok=True)
    path = os.path.join(METADATA_DIR, "sources.csv")
    today = pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d")
    old_reg = (pd.read_csv(path, dtype=str, keep_default_na=False) if os.path.exists(path)
               else pd.DataFrame(columns=SOURCE_COLS))
    # plain dicts, one DataFrame at the end: growing a DataFrame row by row with .loc while
    # testing membership in its index crashed pandas 2.3.3 on Python 3.14 (access violation,
    # session 7)
    rows = {r["source"]: dict(r) for r in old_reg.to_dict("records")}
    for e in entries:
        sid = e["source"]
        tables = set(t for t in e.get("tables", []) if t)
        old = rows.get(sid)
        if old is not None:
            tables |= set(t for t in str(old["tables"]).split(";") if t)
            first = old["first_seen"] or today
        else:
            first = today
        rows[sid] = {
            "source": sid, "publisher": e.get("publisher", ""), "report": e.get("report", ""),
            "report_url": e.get("report_url", ""), "document_list": e.get("document_list", ""),
            # an entry may state its license (third-party news text is internal); else the rule
            "license": e.get("license") or license_of(sid), "tables": ";".join(sorted(tables)),
            "first_seen": first, "last_seen": today}
    for r in rows.values():  # session 89: a paused publisher's rows say so, whoever writes the registry
        note = pause_note(r["source"], r["publisher"])
        if note and "[PAUSED " not in r["report"]:
            r["report"] = r["report"] + note
    reg = pd.DataFrame([rows[k] for k in sorted(rows)], columns=SOURCE_COLS)
    tmp = path + ".tmp"
    reg.to_csv(tmp, index=False, lineterminator="\n")
    os.replace(tmp, path)


ISO_PUBLISHERS = {
    "ercot": "Electric Reliability Council of Texas (ERCOT)",
    "caiso": "California Independent System Operator (CAISO)",
    "nyiso": "New York Independent System Operator (NYISO)",
    "miso": "Midcontinent Independent System Operator (MISO)",
    "spp": "Southwest Power Pool (SPP)",
    "isone": "ISO New England (ISO-NE)",
    "pjm": "PJM Interconnection (PJM)",
}


def register_sources(ctx):
    """Every report an ISO connector may use, with the tables it feeds, into sources.csv."""
    # which tables a report feeds is read from the tables' own `source` column,
    # so the registry records what the data contain, not what a spec could use
    present = {}
    for spec in ctx["specs"]:
        path = os.path.join(OUT_DIR, spec["file"] + ".csv")
        if os.path.exists(path):
            for sid in set(read_series(path)["source"]):
                present.setdefault(sid, set()).add(spec["file"])
    entries = []
    for sid, (name, page) in ctx["reports"].items():
        tables = sorted(present.get(sid, set()))
        entries.append(dict(source=sid, publisher=ISO_PUBLISHERS.get(sid.split(":")[0], ""),
                            report=name, report_url=page,
                            document_list=ctx.get("document_lists", {}).get(sid, ""), tables=tables))
    if entries:
        update_sources(entries)


_MARKUP = re.compile(r"<\s*(?:!doctype|html|head|body|title|h1|p|div)\b", re.I)


def plain_reason(text):
    """A run's reason in plain words (done-line request 587, session 11200): where a publisher answered with an HTML
    error page and the page's body was caught in the exception's words, the markup from its first tag on is replaced
    by a short note; the body stays in the run's own log. Any other text is returned as it is."""
    if not isinstance(text, str):
        return text
    m = _MARKUP.search(text)
    if not m:
        return text
    head = text[:m.start()].rstrip(" :('\"")
    return f"{head} (the publisher answered with an HTML error page; its body is in the run's log)"


def write_status(connector, run_id, results):
    """Record this run's per-table outcome for warehouse/metadata/run_status.py to append."""
    import json
    os.makedirs(STATUS_DIR, exist_ok=True)
    runner = "github" if os.environ.get("GITHUB_ACTIONS") == "true" else "local"
    with open(os.path.join(STATUS_DIR, f"{connector}.json"), "w", encoding="utf-8") as f:
        json.dump({"connector": connector, "run_id": run_id, "runner": runner,
                   "results": [{k: plain_reason(redact(v)) if isinstance(v, str) else v for k, v in r.items()}
                               for r in results]}, f, indent=1)

SERIES_COLS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo",
               "market", "node", "source", "source_url", "retrieved_at", "vintage"]
TOLERANCE = 0.005  # USD/MWh; published prices carry 2 decimals
MEAN_DECIMALS = 4  # rounding of 15-minute means of 5-minute prices
RETRIES = 4


def utc_iso(ts):
    return pd.Timestamp(ts).tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------------------
# Secrets: API keys come from the environment or the repository's .env (never
# committed). Every key loaded is registered so that no log line, stored URL,
# raw file name or output row can contain it.
# ---------------------------------------------------------------------------

SECRETS = set()
_KEY_PARAM = re.compile(r"((?:api_key|apikey|api-key|key|token)=)[^&#\s\"']+", re.I)


def redact(text):
    """Remove every registered secret and any key-like URL parameter from text."""
    if text is None:
        return text
    text = str(text)
    for s in SECRETS:
        text = text.replace(s, "REDACTED")
    return _KEY_PARAM.sub(r"\1REDACTED", text)


def load_key(name, log=None):
    """An API key from the environment or ROOT/.env, or None when empty.

    A key pasted with leading dots ('...') is a copy artifact seen in session
    5; those characters are dropped and a warning names the variable, never
    the value.
    """
    try:
        from dotenv import load_dotenv
        load_dotenv(os.path.join(ROOT, ".env"), override=False)
    except ImportError:
        pass  # CI passes keys as environment variables; python-dotenv is optional there
    raw = os.environ.get(name, "")
    key = raw.strip()
    if key.startswith("."):
        key = key.lstrip(".")
        msg = (f"WARNING: {name} starts with '.' characters, which no API key contains; they "
               f"were ignored. Fix the value in .env or the {name} secret.")
        sys.stderr.write(msg + "\n")
        if log:
            log(msg)
    if not key:
        return None
    SECRETS.add(key)
    if raw and raw != key:
        SECRETS.add(raw)
    return key


# ---------------------------------------------------------------------------
# Raw capture: every HTTP response gridstatus receives is saved to disk.
# gridstatus fetches through both `requests` and pandas' urllib-based
# read_csv(url), so both are hooked. Hooks are installed once per process.
# ---------------------------------------------------------------------------

class RawStore:
    def __init__(self):
        self.dir = None
        self.lock = threading.Lock()
        self.seq = 0
        self.by_hash = {}
        self.local = threading.local()
        self.manifest = None

    def open(self, iso, run_id):
        self.dir = os.path.join(RAW_DIR, iso, run_id)
        os.makedirs(self.dir, exist_ok=True)
        self.manifest = os.path.join(self.dir, "manifest.csv")
        with open(self.manifest, "w", encoding="utf-8", newline="\n") as f:
            f.write("retrieved_at,status,bytes,sha256,last_modified,file,url\n")

    def record(self, url, status, content, headers):
        if self.dir is None:
            return None
        url = redact(url)  # never write a key into a manifest, a file name or a row
        now = pd.Timestamp.now(tz="UTC")
        digest = hashlib.sha256(content).hexdigest()
        lm = headers.get("Last-Modified") if headers is not None else None
        with self.lock:
            self.seq += 1
            if digest in self.by_hash:
                fname = self.by_hash[digest]  # identical bytes already saved this run
            else:
                base = os.path.basename(url.split("?")[0]) or "response"
                q = re.sub(r"[^A-Za-z0-9._-]+", "_", url.split("?", 1)[1])[:60] if "?" in url else ""
                base = re.sub(r"[^A-Za-z0-9._-]+", "_", base)[:60]
                fname = f"{now:%Y%m%dT%H%M%S.%f}Z_{self.seq:05d}_{base}{'_' + q if q else ''}"
                with open(os.path.join(self.dir, fname), "wb") as f:
                    f.write(content)
                self.by_hash[digest] = fname
            with open(self.manifest, "a", encoding="utf-8", newline="\n") as f:
                row = [utc_iso(now), str(status), str(len(content)), digest, lm or "", fname, url]
                f.write(",".join('"' + v.replace('"', '""') + '"' for v in row) + "\n")
        rec = {"url": url, "retrieved_at": now, "last_modified": lm, "file": fname, "status": status}
        if status == 200:
            ASKED_NOW.add(url)
        for bucket in getattr(self.local, "stack", []):
            bucket.append(rec)
        return rec

    def alias(self, asked, content, headers):
        """Session 65: a request the source answered at another address (a redirect) is listed under the address
        asked for too, the same file, so raw_cached finds it by the URL a connector builds."""
        if self.dir is None:
            return
        digest = hashlib.sha256(content).hexdigest()
        with self.lock:
            fname = self.by_hash.get(digest)
            if not fname:
                return
            lm = headers.get("Last-Modified") if headers is not None else None
            with open(self.manifest, "a", encoding="utf-8", newline="\n") as f:
                row = [utc_iso(pd.Timestamp.now(tz="UTC")), "200", str(len(content)), digest, lm or "", fname, redact(asked)]
                f.write(",".join('"' + v.replace('"', '""') + '"' for v in row) + "\n")
            ASKED_NOW.add(redact(asked))

    def collect(self):
        store = self

        class _Collect:
            def __enter__(self_):
                self_.records = []
                if not hasattr(store.local, "stack"):
                    store.local.stack = []
                store.local.stack.append(self_.records)
                return self_.records

            def __exit__(self_, *exc):
                store.local.stack.remove(self_.records)
                return False
        return _Collect()


RAW = RawStore()

# Session 30103 (chain 970, 25 December 2026): the nightly refresh. A connector written for one pull answers its second run
# from the file its first run saved (so that no document is pulled twice), so a scheduled rerun gave October's table again
# and nobody was told. warehouse/refresh_due.py runs connectors with ERW_FRESH=1, and only then:
#   a saved file counts only once this run has asked its publisher for it (raw_cached, fetch_raw); where the saved copy has
#   a Last-Modified, fetch_raw asks If-Modified-Since, and the publisher's 304 means the saved file is still its newest;
#   every request passes the publisher's robots file and the lists of paused and closed hosts first (refresh_refusal), and
#   keeps the crawl delay that file asks for;
#   no table is written in place (keep_links): the staged tables are links to the held ones until a new one replaces them.
# Without ERW_FRESH=1 nothing here changes: the daily runs, a session's own run and --offline are as they were.
ASKED_NOW = set()  # the addresses this process has had an answer for
CLOSED_YEAR = re.compile(r"^https://www\.eia\.gov/.*/archive/", re.I)  # EIA moves a finished year there: a saved copy stands


def refreshing():
    return os.environ.get("ERW_FRESH") == "1"


class RefreshRefused(RuntimeError):
    """The nightly refresh may not ask this address. Never retried, and never asked by another way."""


def keep_links(event, args):
    """An audit hook: under the refresh, a file that has a second name (a staged table linked to the held one) is never
    opened to write, which would change the held table too. The ERW's writers replace a file, which leaves the link's
    other end as it was."""
    if event != "open" or not isinstance(args[0], (str, bytes, os.PathLike)):
        return
    mode, flags = args[1], args[2]
    if (any(c in mode for c in "wa+") if isinstance(mode, str) else flags & (os.O_WRONLY | os.O_RDWR | os.O_TRUNC)):
        try:
            linked = os.stat(args[0]).st_nlink > 1
        except OSError:
            return
        if linked:
            raise RuntimeError(f"{os.path.basename(os.fsdecode(args[0]))} would be written in place: under the refresh a table is replaced, never opened to write")


if refreshing():
    sys.addaudithook(keep_links)


_reader, _delay, _sent = {}, {}, {}
KEYED_APIS = {"api.eia.gov"}  # it answers HTTP 403 API_KEY_MISSING to every address without a key, its robots address too: it has no robots file (docs/licenses.md, records 151, 160 and 262)


def refresh_refusal(url, reader=None):
    """Why the nightly refresh may not ask this address, or "": a paused, licensed or closed host, a robots file that
    disallows the path to every agent or to one of Anthropic's by name, or one that cannot be read. The rules are the
    house reader's (warehouse/thesis/read_page.py), which keeps each host's robots file for the day."""
    if reader is None:
        if "rp" not in _reader:
            import importlib.util
            spec = importlib.util.spec_from_file_location("erw_read_page", os.path.join(ROOT, "warehouse", "thesis", "read_page.py"))
            _reader["rp"] = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(_reader["rp"])
        reader = _reader["rp"]
    why = reader.never(url)
    if why:
        return why
    if urllib.parse.urlsplit(url).hostname in KEYED_APIS:
        return ""
    rules, delay, robots, refused = reader.robots_of(url)
    if refused:
        return refused
    if not reader.pg.robots_allows(rules, url):
        return "robots.txt disallows it"
    named = reader.shuts_us_out(robots, url)
    if named:
        return f"robots.txt shuts {named} out by name"
    if (delay or 0) > reader.pg.MAX_CRAWL_DELAY:
        return f"robots.txt asks for {delay:.0f} seconds between requests"
    _delay[urllib.parse.urlsplit(url).hostname] = delay or 0
    return ""


def refresh_gate(url):
    """Raise RefreshRefused where the nightly refresh may not ask; nothing at all outside it."""
    if not refreshing():
        return
    host = (urllib.parse.urlsplit(str(url)).hostname or "").lower()
    if any(host == h or host.endswith("." + h) for h in NOT_PUBLISHERS):
        return
    why = refresh_refusal(str(url))
    if why:
        raise RefreshRefused(f"not asked: {redact(url)[:200]}: {why}")
    wait = _delay.get(host, 0) - (time.monotonic() - _sent.get(host, float("-inf")))
    if wait > 0:
        time.sleep(wait)
    _sent[host] = time.monotonic()


_orig_send = requests.Session.send
_orig_urlopen = urllib.request.urlopen


# Session 321 (the owner's ruling of 19 October 2026): the budget of a publisher pull. warehouse/pull_budget.py runs each
# publisher step of the daily run with ERW_PULL_DEADLINE (epoch seconds). Until then every request to a publisher has its
# connect and read timeouts cut to the time left; after it no request is made (BudgetExhausted, never retried), a mark is
# left in runs/budget/<step>.txt, and the wrapper writes the step's failed tables as gap rows with BUDGET_REASON. The
# warehouse's own stores are not publishers and are never cut. Without ERW_PULL_DEADLINE nothing changes.
BUDGET_REASON = "publisher did not answer within the budget"
NOT_PUBLISHERS = ("supabase.co", "redivis.com", "github.com", "githubusercontent.com", "anthropic.com", "resend.com")


class BudgetExhausted(RuntimeError):
    """The step's budget has passed: no more requests to a publisher. Not retried."""


def pull_deadline():
    """ERW_PULL_DEADLINE as epoch seconds, or None (no budget: a session's own run, or a step that is not a pull)."""
    try:
        return float(os.environ.get("ERW_PULL_DEADLINE") or 0) or None
    except ValueError:
        return None


def budget_spent(what):
    """Leave the mark warehouse/pull_budget.py reads, and the exception to raise."""
    step = os.environ.get("ERW_PULL_STEP")
    if step:
        try:
            os.makedirs(os.path.join(ROOT, "runs", "budget"), exist_ok=True)
            with open(os.path.join(ROOT, "runs", "budget", f"{step}.txt"), "a", encoding="utf-8") as f:
                f.write(f"{dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ} {redact(what)[:300]}\n")
        except OSError:
            pass
    return BudgetExhausted(f"{BUDGET_REASON}: {redact(what)[:240]}")


def budget_timeout(url, timeout):
    """The timeout for a request to url under the step's budget (a number, a (connect, read) pair, or None), or raise
    BudgetExhausted when the deadline has passed. A request to the warehouse's own stores is left as asked."""
    deadline = pull_deadline()
    if deadline is None:
        return timeout
    host = (urllib.parse.urlsplit(str(url)).hostname or "").lower()
    if any(host == h or host.endswith("." + h) for h in NOT_PUBLISHERS):
        return timeout
    left = deadline - time.time()
    if left <= 1:
        raise budget_spent(f"the step's deadline passed before asking {url}")
    if isinstance(timeout, tuple):
        return tuple(left if not isinstance(t, (int, float)) else min(t, left) for t in timeout)
    return min(timeout, left) if isinstance(timeout, (int, float)) else left


_send_depth = threading.local()


def _send(self, request, **kwargs):
    # requests re-enters Session.send to follow redirects and the outer call
    # returns the same final response, so record at the outermost call only
    refresh_gate(request.url)  # session 30103: the nightly refresh only; a redirect's target is checked as well
    if "timeout" in kwargs or pull_deadline() is not None:
        kwargs["timeout"] = budget_timeout(request.url, kwargs.get("timeout"))
    depth = getattr(_send_depth, "n", 0)
    _send_depth.n = depth + 1
    try:
        resp = _orig_send(self, request, **kwargs)
    finally:
        _send_depth.n = depth
    if depth == 0:
        try:
            RAW.record(resp.url, resp.status_code, resp.content, resp.headers)
        except Exception as exc:  # capture must never hide the data call's own result
            sys.stderr.write(f"raw capture failed for {request.url}: {exc!r}\n")
    return resp


class _Buffered(io.BytesIO):
    def __init__(self, content, headers, url, status):
        super().__init__(content)
        self.headers, self.url, self.status = headers, url, status

    def geturl(self):
        return self.url

    def getcode(self):
        return self.status


def _urlopen(*args, **kwargs):
    if refreshing():  # session 30103
        asked = args[0] if args else kwargs.get("url")
        refresh_gate(getattr(asked, "full_url", asked))
    if pull_deadline() is not None:  # session 321: the step's budget
        url = args[0] if args else kwargs.get("url")
        url = getattr(url, "full_url", url)
        if len(args) > 2:
            args = args[:2] + (budget_timeout(url, args[2]),) + args[3:]
        else:
            kwargs["timeout"] = budget_timeout(url, kwargs.get("timeout"))
    r = _orig_urlopen(*args, **kwargs)
    with r:
        content = r.read()
        headers, url, status = r.headers, r.geturl(), getattr(r, "status", 200)
    RAW.record(url, status, content, headers)
    return _Buffered(content, headers, url, status)


requests.Session.send = _send
urllib.request.urlopen = _urlopen


def vintage_of(rec):
    lm = rec.get("last_modified") if rec else None
    if not lm:
        return ""
    try:
        return utc_iso(pd.Timestamp(parsedate_to_datetime(lm)))
    except Exception:
        return ""


def raw_cached(connector, url):
    """Session 65: the newest raw file an earlier run of `connector` saved for `url` with HTTP 200, as
    (bytes, record), or None. Raw files stay on the machine that downloaded them (warehouse/raw/<connector>/<run>/,
    each run with its manifest.csv), so a document is never pulled twice. The record keeps the first download's
    retrieved_at and Last-Modified: a row cites when the document was really fetched, not when it was re-read.
    Session 30103: under the nightly refresh (ERW_FRESH=1) only a file this run has asked for counts."""
    if refreshing() and redact(url) not in ASKED_NOW and not CLOSED_YEAR.search(url):
        return None
    return raw_saved(connector, url)


def raw_saved(connector, url):
    """The newest saved raw file for `url`, whoever asks (raw_cached before session 30103). A refresh runs in a trial
    folder: ERW_RAW_SAVED names the raw files the table was built from."""
    import csv
    import glob
    places = {RAW_DIR, os.environ.get("ERW_RAW_SAVED") or RAW_DIR}
    manifests = [m for p in places for m in glob.glob(os.path.join(p, connector, "*", "manifest.csv"))]
    for manifest in sorted(manifests, key=lambda m: os.path.basename(os.path.dirname(m)), reverse=True):
        with open(manifest, encoding="utf-8", newline="") as f:
            rows = [r for r in csv.DictReader(f) if r["url"] == redact(url) and r["status"] == "200"]
        for r in reversed(rows):
            path = os.path.join(os.path.dirname(manifest), r["file"])
            if os.path.exists(path):
                with open(path, "rb") as f:
                    content = f.read()
                if hashlib.sha256(content).hexdigest() == r["sha256"]:
                    return content, {"url": r["url"], "retrieved_at": r["retrieved_at"],
                                     "last_modified": r["last_modified"], "file": path, "cached": True}
    return None


def fetch_raw(connector, url, log, offline=False, fresh=False, pause=0, timeout=180, headers=None):
    """Session 65: one document, from the raw files when an earlier run saved it, else from the source (saved by
    the raw capture as every request is). fresh: a document that changes (a list, a current-year file) is fetched
    again unless offline. offline: never touch the network; a document not in the raw files is an error. HTTP 404
    is a SourceGap (the source says it is not there), never retried. Returns (bytes, record)."""
    url = requests.Request("GET", url).prepare().url  # as requests will send and the manifest will record it
    if offline or not fresh:
        hit = raw_cached(connector, url)
        if hit:
            log(f"  raw file reused: {url} ({os.path.relpath(hit[1]['file'], ROOT)})")
            return hit
        if offline:
            raise RuntimeError(f"offline: {url} is not in warehouse/raw/{connector}/")

    held = raw_saved(connector, url) if refreshing() else None  # session 30103: ask only for what is newer than ours
    if held and held[1]["last_modified"]:
        headers = {**(headers or {}), "If-Modified-Since": held[1]["last_modified"]}
    else:
        held = None

    def call():
        r = requests.get(url, timeout=timeout, headers=headers)
        if r.status_code == 404:
            raise SourceGap(f"HTTP 404 for {url}")
        if r.status_code == 304 and held:
            return r
        if r.status_code != 200:
            raise RuntimeError(f"HTTP {r.status_code} for {url}")
        return r
    r = with_retries(url, call, log)
    if r.status_code == 304:
        ASKED_NOW.add(redact(url))
        log(f"  GET {url}: not modified since {held[1]['last_modified']}; the saved file stands")
        return held
    if redact(r.url) != redact(url):  # answered at another address: keep the file findable by the one asked for
        RAW.alias(url, r.content, r.headers)
    rec = {"url": redact(r.url), "retrieved_at": utc_iso(pd.Timestamp.now(tz="UTC")),
           "last_modified": r.headers.get("Last-Modified") or "", "file": "", "cached": False}
    log(f"  GET {url}: {len(r.content)} bytes")
    if pause:
        time.sleep(pause)
    return r.content, rec


# ---------------------------------------------------------------------------
# Shared shaping, checks and writing
# ---------------------------------------------------------------------------

class Log:
    def __init__(self, path):
        self.path = path
        self.f = open(path, "w", encoding="utf-8", newline="\n")
        self.lock = threading.Lock()

    def __call__(self, msg):
        with self.lock:
            self.f.write(redact(msg) + "\n")
            self.f.flush()

    def close(self):
        self.f.close()


def window(tz, days):
    today = pd.Timestamp.now(tz=tz).normalize()
    start = pd.Timestamp((today - pd.Timedelta(days=days)).date()).tz_localize(tz)
    end = pd.Timestamp(today.date()).tz_localize(tz)
    return start, end


def latest_per_key(rows, log):
    """One row per (node, interval): the most recently published document wins."""
    rows = rows.sort_values("vintage", kind="stable")
    dup = rows.duplicated(["node", "interval_start"], keep=False)
    if dup.any():
        spread = rows[dup].groupby(["node", "interval_start"])["value"].agg(["min", "max"])
        differing = spread[spread["max"] - spread["min"] > TOLERANCE]
        log(f"  duplicate (node, interval) keys across documents: {int(dup.sum())} rows; "
            f"{len(differing)} keys with differing values, latest-published kept")
        for key, r in differing.head(50).iterrows():
            log(f"    differing: {key[0]} {utc_iso(key[1])} min={r['min']} max={r['max']}")
    return rows.drop_duplicates(["node", "interval_start"], keep="last")


def missing_report(rows, nodes, start, end, step):
    expected = pd.date_range(start.tz_convert("UTC"), end.tz_convert("UTC"),
                             freq=step, inclusive="left")
    problems = []
    for node in nodes:
        have = pd.DatetimeIndex(rows.loc[rows["node"] == node, "interval_start"])
        missing = expected.difference(have)
        extra = have.difference(expected)
        if len(missing) or len(extra) or have.has_duplicates:
            problems.append(f"{node}: {len(have)} rows, expected {len(expected)}, "
                            f"missing {len(missing)} (first {[utc_iso(t) for t in missing[:5]]}), "
                            f"extra {len(extra)}")
    return expected, problems


def check_complete(rows, nodes, start, end, step, log):
    """Every node has every interval in [start, end) exactly once, or raise."""
    expected, problems = missing_report(rows, nodes, start, end, step)
    if problems:
        for p in problems:
            log("  INCOMPLETE " + p)
        raise RuntimeError("incomplete data, no file written: " + "; ".join(problems[:5])
                           + (f"; and {len(problems) - 5} more nodes" if len(problems) > 5 else ""))
    log(f"  complete: {len(nodes)} nodes x {len(expected)} intervals")


def forward_days(rows, nodes, end, tz, step, log):
    """Complete operating days on or after `end` (published next-day DAM)."""
    fwd = rows[rows["interval_start"] >= end]
    if fwd.empty:
        log("  forward DAM days: none published")
        return fwd, []
    local_days = sorted(set(fwd["interval_start"].dt.tz_convert(tz).dt.date))
    keep, kept = [], []
    for d in local_days:
        d0 = pd.Timestamp(d).tz_localize(tz)
        d1 = pd.Timestamp(d + dt.timedelta(days=1)).tz_localize(tz)
        part = fwd[(fwd["interval_start"] >= d0) & (fwd["interval_start"] < d1)]
        _, problems = missing_report(part, nodes, d0, d1, step)
        if problems:
            log(f"  forward DAM day {d}: incomplete, not included ({problems[0]})")
        else:
            keep.append(part)
            kept.append(str(d))
            log(f"  forward DAM day {d}: complete, included ({len(part)} rows)")
    return (pd.concat(keep) if keep else fwd.iloc[0:0]), kept


def to_series(rows, iso, variable, freq, market, geo):
    s = pd.DataFrame({
        "entity": f"{iso}:" + rows["node"],
        "variable": variable,
        "ts_utc": rows["interval_start"].dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "value": rows["value"],
        "unit": "USD/MWh",
        "freq": freq,
        "geo": geo,
        "market": market,
        "node": rows["node"],
        "source": rows["source"],
        "source_url": rows["source_url"],
        "retrieved_at": rows["retrieved_at"],
        "vintage": rows["vintage"],
    })
    return s.sort_values(["entity", "ts_utc"]).reset_index(drop=True)[SERIES_COLS]


SERIES_KEY = ["entity", "variable", "ts_utc"]


def header_rows(path):
    """The number of lines of a table's provenance header: the "#" lines before the column row.

    Session 103, settling session 95's finding: the comment character "#" given to pandas cuts a row short at a bare
    "#" in it (one inside a quoted field is spared) and pads the lost columns with blanks without a word. 26 tables hold
    a "#" in a value (queue ids such as "Q#12", plant names such as "Muscatine Plant #1", an address with a fragment).
    Read a table by skipping the header's lines by count, skiprows=header_rows(path), never by the comment character
    (tests/test_session103.py holds every builder, reader and loader to it).
    """
    with open(path, encoding="utf-8") as f:
        n = 0
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return n


def read_series(path, cols=None):
    """An existing output file as a frame (header comment lines skipped).

    cols: the columns the file must have, in order (default: the series shape).
    """
    cols = SERIES_COLS if cols is None else cols
    with open(path, encoding="utf-8") as f:
        n = 0
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    old = pd.read_csv(path, skiprows=n, dtype=str, keep_default_na=False, na_values=[])
    if list(old.columns) != cols:
        raise RuntimeError(f"{path} has columns {list(old.columns)}, expected {cols}; "
                           "not merging into a file of another shape")
    if "value" in old.columns:
        old["value"] = pd.to_numeric(old["value"], errors="raise")
    return old


def merge_series(old, new, key=None, cols=None):
    """Idempotent merge: new rows replace old rows with the same key, others are kept.

    Key is (entity, variable, ts_utc) for the series shape, or the given key
    (event_id for events). Running the same pull twice gives the same file; a
    pull that overlaps an earlier one never duplicates a row.
    """
    key = SERIES_KEY if key is None else key
    cols = SERIES_COLS if cols is None else cols
    if new.duplicated(key).any():
        raise RuntimeError(f"new rows repeat a {tuple(key)} key; refusing to merge")
    new = new.sort_values(key).reset_index(drop=True)[cols]
    if old is None or old.empty:
        return new, {"kept": 0, "replaced": 0, "added": len(new)}
    old_keys = pd.MultiIndex.from_frame(old[key])
    new_keys = pd.MultiIndex.from_frame(new[key])
    replaced = old_keys.isin(new_keys)
    kept = old[~replaced]
    merged = pd.concat([kept, new], ignore_index=True)
    merged = merged.sort_values(key).reset_index(drop=True)[cols]
    if merged.duplicated(key).any():
        raise RuntimeError("merge produced duplicate keys")
    stats = {"kept": len(kept), "replaced": int(replaced.sum()),
             "added": len(new) - int(replaced.sum())}
    return merged, stats


def _require_lock(path, what):
    """Session 59: a data write needs the data lock (warehouse/lock.py); a write outside warehouse/output is not one."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("erw_lock", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lock.py"))
    lock = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lock)
    lock.require(path, what)

def write_csv(series, name, header_lines, log, cols=None, key=None, time_col="ts_utc", gone=None):
    """Write a table, merging into any existing file of the same name.

    Defaults are the series shape; the events shape passes its own columns,
    key (event_id) and time column (event_date).

    gone (session 41103): keys whose rows leave the table held, for a row a connector no longer writes on a rule of
    its own (eia_fuels.py's closed days). Without it no row ever leaves.
    """
    cols = SERIES_COLS if cols is None else cols
    key = SERIES_KEY if key is None else key
    path = os.path.join(OUT_DIR, name + ".csv")
    _require_lock(path, f"writing {name}")  # session 59: the data lock
    old = read_series(path, cols) if os.path.exists(path) else None
    if gone and old is not None:
        leave = pd.MultiIndex.from_frame(old[key]).isin(list(gone))
        if leave.any():
            log(f"  {name}: {int(leave.sum())} rows held leave the table: {[tuple(k) for k in old.loc[leave, key].values][:40]}")
            old = old[~leave]
    merged, st = merge_series(old, series, key, cols)
    merge_line = (f"File holds {len(merged)} rows, {merged[time_col].min()} to "
                  f"{merged[time_col].max()}. This run wrote {len(series)} rows: {st['added']} new, "
                  f"{st['replaced']} replacing earlier rows with the same ({', '.join(key)}); "
                  f"{st['kept']} rows are kept from earlier runs. Per row, source, "
                  "source_url and retrieved_at say where it came from; earlier run logs "
                  "are in warehouse/output/logs/.")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        for line in list(header_lines) + [merge_line]:
            f.write("# " + line + "\n")
        merged.to_csv(f, index=False, lineterminator="\n")
    os.replace(tmp, path)
    if "value" not in merged.columns:  # events: no value, no node
        summary = (f"{name}.csv: rows={len(merged)} (this run {len(series)}: {st['added']} new, "
                   f"{st['replaced']} replaced, {st['kept']} kept) "
                   f"range={merged[time_col].min()}..{merged[time_col].max()}")
        print(summary)
        log("  " + summary)
        return path
    v = merged["value"]
    nodes = sorted(n for n in merged["node"].unique() if n) or sorted(merged["entity"].unique())
    summary = (f"{name}.csv: rows={len(merged)} (this run {len(series)}: {st['added']} new, "
               f"{st['replaced']} replaced, {st['kept']} kept) "
               f"range={merged['ts_utc'].min()}..{merged['ts_utc'].max()} "
               f"nodes={','.join(nodes)} "
               f"min={v.min():.2f} max={v.max():.2f} {'/'.join(sorted(merged['unit'].unique()))}")
    print(summary)
    log("  " + summary)
    return path


def write_snapshot(table, name, header_lines, log, cols):
    """Write a snapshot table (session 8, entities): the whole table is one vintage of the
    source, so a new vintage replaces the rows instead of merging with them. A thing the
    source dropped (a generator that retired, a withdrawn queue position) must leave the
    table. Earlier snapshots stay in git history and in the raw files."""
    _require_lock(os.path.join(OUT_DIR, name + ".csv"), f"writing {name}")  # session 59: the data lock
    if list(table.columns) != cols:
        raise RuntimeError(f"{name}: columns {list(table.columns)} are not {cols}")
    if table.empty:
        raise RuntimeError(f"{name}: an empty snapshot is not written")
    path = os.path.join(OUT_DIR, name + ".csv")
    before = 0
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            before = sum(1 for line in f if not line.startswith("#")) - 1
    line = (f"File holds {len(table)} rows, one snapshot; the previous file held {before} rows. "
            "Per row, source, source_url and retrieved_at say where it came from.")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        for h in list(header_lines) + [line]:
            f.write("# " + h + "\n")
        table.to_csv(f, index=False, lineterminator="\n")
    os.replace(tmp, path)
    summary = f"{name}.csv: rows={len(table)} (snapshot; previous file {before} rows)"
    print(summary)
    log("  " + summary)
    return path


def header(iso_label, title, run_id, iso, start, end, tz, sources, notes, fwd=()):
    lines = [
        f"Energy Research Warehouse (ERW): {title}",
        "Shape: series (docs/datastandard.md v0). Units: USD/MWh. ts_utc is interval start, UTC.",
        f"Window: {iso_label} operating days {start.date()} to {(end - pd.Timedelta(days=1)).date()} "
        f"({tz}), [{utc_iso(start)}, {utc_iso(end)})",
    ]
    if fwd:
        lines.append(f"Forward DAM days also included (published before retrieval): {', '.join(fwd)}")
    lines += [
        f"Retrieved: {run_id} (UTC) by warehouse/connectors/iso_prices.py via gridstatus "
        f"{gridstatus.__version__}",
        f"Run log: warehouse/output/logs/{iso}_prices_{run_id}.log (every source document, by name)",
        f"Raw files: warehouse/raw/{iso}/{run_id}/ (not in git; manifest.csv lists each file and URL)",
    ]
    lines += sources
    lines += notes
    return lines


class SourceGap(RuntimeError):
    """The source confirms the data is not there (e.g. HTTP 404). Not retried."""


def with_retries(what, fn, log, attempts=RETRIES, wait=5):
    last = None
    for attempt in range(attempts):
        try:
            return fn()
        except (SourceGap, BudgetExhausted, RefreshRefused):
            raise
        except Exception as exc:
            last = exc
            deadline = pull_deadline()  # session 321: no retry after the step's budget
            if deadline is not None and time.time() + wait * (attempt + 1) >= deadline:
                raise budget_spent(f"{what} after {attempt + 1} attempts: {exc!r}") from exc
            log(f"    retry {attempt + 1}/{attempts} for {what}: {exc!r}")
            time.sleep(wait * (attempt + 1))
    raise RuntimeError(f"{what} failed after {attempts} attempts: {last!r}")


def pull_days(days, fetch, nodes, source, report_page, log, workers=1,
              optional=False, what="", data_url=None):
    """Call fetch(day) per operating day, keep `nodes`, attach provenance.

    fetch returns a gridstatus frame with Location, Interval Start, Interval
    End and LMP. `data_url` is a regex naming the ISO's data files, so that
    helper requests (a cookie page, a latest-interval lookup) are not
    mistaken for the source; when exactly one data file supplied the day,
    rows cite it and take its Last-Modified as vintage. A day that fails raises, unless `optional` (forward DAM days,
    which may simply not be published yet): those are logged and skipped.
    """
    def one(day):
        def call():
            with RAW.collect() as recs:
                df = fetch(day)
            return df, list(recs)
        try:
            if optional:
                with RAW.collect() as recs:
                    df = fetch(day)
                return day, df, list(recs), None
            df, recs = with_retries(f"{what} {day.date()}", call, log)
            return day, df, recs, None
        except Exception as exc:
            if optional:
                return day, None, [], exc
            raise

    out, used = [], []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(one, days))
    for day, df, recs, exc in results:
        if exc is not None:
            log(f"  {what} {day.date()}: not available ({type(exc).__name__}: {str(exc)[:160]}), skipped")
            continue
        ok = [r for r in recs if str(r["status"]).startswith("2")]
        data = [r for r in ok if data_url is None or re.search(data_url, r["url"])]
        d = df[df["Location"].astype(str).isin(nodes)]
        single = data[0] if len(data) == 1 else None
        last = data[-1] if data else (ok[-1] if ok else None)
        out.append(pd.DataFrame({
            "node": d["Location"].astype(str).values,
            "interval_start": pd.to_datetime(d["Interval Start"], utc=True).values,
            "interval_end": pd.to_datetime(d["Interval End"], utc=True).values,
            "value": pd.to_numeric(d["LMP"]).values,
            # a fetch that can draw on two reports names the one it used per row
            "source": d["_source"].values if "_source" in d.columns else source,
            "source_url": single["url"] if single else report_page,
            "retrieved_at": utc_iso(last["retrieved_at"]) if last else "",
            "vintage": vintage_of(single),
        }))
        used.append((day, ok, len(d)))
        log(f"  {what} {day.date()}: {len(d)} rows from {len(data)} data file(s) "
            f"({len(ok)} responses)")
        for r in ok:
            log(f"    {r['file']} {r['url']} last-modified={r['last_modified'] or ''}")
    if not out:
        return pd.DataFrame(columns=["node", "interval_start", "interval_end", "value", "source",
                                     "source_url", "retrieved_at", "vintage"]), used
    rows = pd.concat(out, ignore_index=True)
    rows["interval_start"] = pd.to_datetime(rows["interval_start"], utc=True)
    rows["interval_end"] = pd.to_datetime(rows["interval_end"], utc=True)
    return rows, used


def check_interval_length(rows, minutes, log):
    length = (rows["interval_end"] - rows["interval_start"]).dt.total_seconds() / 60
    bad = rows[length != minutes]
    if len(bad):
        raise RuntimeError(f"{len(bad)} rows are not {minutes}-minute intervals, e.g. "
                           f"{bad[['node', 'interval_start', 'interval_end']].head(3).to_dict('records')}")
    log(f"  interval length: all {len(rows)} rows are {minutes} minutes")


LATE_STAMP_S = 10   # session 3811: a regular stamp published up to this many seconds late (NYISO's 09:40:01 for 09:40)


def rebuild_irregular_intervals(rows, start, end, nodes, log):
    """NYISO: intervals run from the previous time stamp to this one.

    NYISO's real-time file stamps each price at its interval end and adds
    extra dispatch intervals at irregular times (e.g. 09:47:51) between the
    regular 5-minute stamps; gridstatus labels every row as 5 minutes long,
    which makes those rows overlap. Rebuild each interval as (previous stamp,
    this stamp]. A regular stamp is sometimes published a few seconds late
    (12:10:03 for 12:10). Completeness stays strict: no interval may be longer
    than 5 minutes, so a missing stamp can never be bridged by stretching a
    price over the gap, and every quarter hour must still be fully covered.

    Session 3811 (chain 216): "no longer than 5 minutes" allows the late
    publication the paragraph above describes, LATE_STAMP_S seconds. On 9
    November 2026 NYISO stamped 09:40:01 after 09:35:00 in every zone, an
    interval of 301 seconds, and the strict 300 refused all of NYISO's real
    time for three daily runs. A missing stamp leaves an interval of about 600
    seconds, which this allowance never bridges.
    """
    r = rows.sort_values(["node", "interval_end"]).copy()
    prev = r.groupby("node")["interval_end"].shift(1)
    r["interval_start"] = prev.fillna(r["interval_end"] - pd.Timedelta(minutes=5))
    secs = (r["interval_end"] - r["interval_start"]).dt.total_seconds()
    too_long = r[secs > 300 + LATE_STAMP_S]
    if len(too_long):
        for _, t in too_long.head(20).iterrows():
            log(f"  INCOMPLETE {t['node']}: gap from {utc_iso(t['interval_start'])} to "
                f"{utc_iso(t['interval_end'])} ({(t['interval_end'] - t['interval_start']).total_seconds():.0f} s)")
        raise RuntimeError(f"incomplete data, no file written: {len(too_long)} intervals longer "
                           f"than 5 minutes (a missing time stamp), first at "
                           f"{too_long.iloc[0]['node']} {utc_iso(too_long.iloc[0]['interval_end'])}")
    grid = pd.date_range(start.tz_convert("UTC") + pd.Timedelta(minutes=5), end.tz_convert("UTC"),
                         freq="5min")
    offgrid = int((~r["interval_end"].isin(grid)).sum())
    log(f"  irregular intervals: {len(r)} intervals for {len(nodes)} nodes, {offgrid} stamped off "
        f"the regular 5-minute grid; none longer than 5 minutes; weighted by length")
    return r


def split_at_quarters(rows):
    """Split any interval that crosses a quarter-hour boundary into two pieces."""
    q_end = rows["interval_start"].dt.floor("15min") + pd.Timedelta(minutes=15)
    cross = rows["interval_end"] > q_end
    if not cross.any():
        return rows
    a = rows[cross].copy()
    b = rows[cross].copy()
    a["interval_end"] = q_end[cross]
    b["interval_start"] = q_end[cross]
    return pd.concat([rows[~cross], a, b], ignore_index=True)


def to_15min_means(rows, log):
    """Time-weighted mean price per node and quarter hour, full coverage required.

    With regular 5-minute intervals this is the plain mean of exactly three
    prices. A quarter hour counts only if its intervals cover all 900 seconds
    and none crosses the quarter-hour boundary.
    """
    r = rows.copy()
    r["q"] = r["interval_start"].dt.floor("15min")
    r["secs"] = (r["interval_end"] - r["interval_start"]).dt.total_seconds()
    r["crosses"] = r["interval_end"] > r["q"] + pd.Timedelta(minutes=15)
    r["wv"] = r["value"] * r["secs"]
    g = r.groupby(["node", "q"])
    agg = g.agg(wv=("wv", "sum"), secs=("secs", "sum"), n=("value", "size"),
                crosses=("crosses", "any"),
                source=("source", "first"), retrieved_at=("retrieved_at", "max"),
                vintage=("vintage", "max"), n_urls=("source_url", "nunique"),
                source_url=("source_url", "first")).reset_index()
    bad = agg[(agg["secs"] != 900) | agg["crosses"]]
    if len(bad):
        log(f"  15-minute buckets not fully covered: {len(bad)} (dropped; completeness check "
            f"decides): {bad[['node', 'q', 'n', 'secs']].head(10).to_dict('records')}")
    agg = agg[(agg["secs"] == 900) & ~agg["crosses"]].copy()
    irregular = int((agg["n"] != 3).sum())
    if irregular:
        log(f"  {irregular} quarter hours hold other than three intervals (time-weighted)")
    agg["value"] = (agg["wv"] / agg["secs"]).round(MEAN_DECIMALS)
    multi = agg["n_urls"] > 1
    if multi.any():
        # quarter hour spans two source files (a day boundary cannot, so this is rare)
        agg.loc[multi, "source_url"] = agg.loc[multi, "source_url"] + " (and others, see run log)"
    agg = agg.rename(columns={"q": "interval_start"})
    log(f"  aggregated {len(rows)} 5-minute rows to {len(agg)} 15-minute means")
    return agg[["node", "interval_start", "value", "source", "source_url", "retrieved_at", "vintage"]]


def log_sources(rows, log):
    g = rows.groupby(["source", "source_url"]).size().reset_index(name="rows")
    log(f"  distinct source_url values: {len(g)}")


def source_lines(rows, reports):
    lines = []
    for src, g in rows.groupby("source"):
        name, page = reports[src]
        lines.append(f"Source: {src} {name}, {page}")
        files = g["source_url"].nunique()
        vint = g.loc[g["vintage"] != "", "vintage"]
        span = f", published {vint.min()} to {vint.max()}" if len(vint) else ", publish time not given by source"
        lines.append(f"  {files} distinct file URL(s){span}; per row: see source_url and vintage")
    return lines


def run_market(ctx, spec):
    """Pull, check and write one ISO market. Raises on any failure."""
    log = ctx["log"]
    iso, tz, geo = ctx["iso"], ctx["tz"], ctx["geo"]
    start, end = ctx["start"], ctx["end"]
    nodes = spec["nodes"]
    log(f"{spec['name']}: {spec['describe']}")
    days = list(pd.date_range(start, end, freq="D", inclusive="left"))
    rows, _ = pull_days(days, spec["fetch"], nodes, spec["source"], spec["page"], log,
                        workers=spec.get("workers", 1), what=spec["name"],
                        data_url=ctx.get("data_url"))
    fwd_rows, fwd = rows.iloc[0:0], []
    if spec.get("forward"):
        now_local = pd.Timestamp.now(tz=tz)
        fdays = list(pd.date_range(end, now_local.normalize() + pd.Timedelta(days=1), freq="D"))
        f, _ = pull_days(fdays, spec["fetch"], nodes, spec["source"], spec["page"], log,
                         optional=True, what=spec["name"] + " forward",
                         data_url=ctx.get("data_url"))
        if len(f):
            f = latest_per_key(f[f["interval_start"] >= end], log)
            fwd_rows, fwd = forward_days(f, nodes, end, tz, spec["step"], log)
    rows = rows[(rows["interval_start"] >= start) & (rows["interval_start"] < end)]
    rows = latest_per_key(rows, log)
    if spec.get("irregular"):
        rows = rebuild_irregular_intervals(rows, start, end, nodes, log)
        rows = to_15min_means(split_at_quarters(rows), log)
    elif spec.get("five_min"):
        check_interval_length(rows, 5, log)
        rows = to_15min_means(rows, log)
    elif "minutes" in spec:
        check_interval_length(rows, spec["minutes"], log)
    check_complete(rows, nodes, start, end, spec["step"], log)
    if len(fwd_rows):
        fwd_rows = fwd_rows[["node", "interval_start", "value", "source", "source_url",
                             "retrieved_at", "vintage"]]
        rows = pd.concat([rows, fwd_rows], ignore_index=True)
    log_sources(rows, log)
    s = to_series(rows, iso, spec["variable"], spec["freq"], spec["market"], geo)
    return write_csv(s, spec["file"],
                     header(ctx["label"], spec["title"], ctx["run_id"], iso, start, end, tz,
                            source_lines(rows, ctx["reports"]), spec.get("notes", []), fwd), log)


def run_market_per_day(ctx, spec):
    """Pull, check and write one ISO market one operating day at a time (session 13).

    For markets whose sources leave occasional holes (a missing 5-minute file, a
    day with neither a final nor a preliminary report), the completeness rule is
    applied per operating day instead of to the whole window: each day is
    fetched, checked (interval length, 15-minute coverage, every node and
    interval) and kept only if complete. Complete days are merged into the table;
    a day that fails is not written, and earlier runs' rows for it are kept.
    Returns [(day, reason)] for the days not written; raises if no day is complete.
    """
    log = ctx["log"]
    iso, tz, geo = ctx["iso"], ctx["tz"], ctx["geo"]
    start, end = ctx["start"], ctx["end"]
    nodes = spec["nodes"]
    log(f"{spec['name']}: {spec['describe']} (per-day completeness)")
    parts, gaps = [], []
    fetched = {}
    if ONLY_DAYS:  # session 7052: the named days fetched side by side (the market's own workers), then each checked as before
        from concurrent.futures import ThreadPoolExecutor
        named = [d for d in pd.date_range(start, end, freq="D", inclusive="left") if d.date() in ONLY_DAYS]
        pool = ThreadPoolExecutor(max_workers=max(1, min(len(named), spec.get("workers", 1))))
        fetched = {d: pool.submit(pull_days, [d], spec["fetch"], nodes, spec["source"], spec["page"], log,
                                  what=spec["name"], data_url=ctx.get("data_url")) for d in named}
        pool.shutdown(wait=False)
    for day in pd.date_range(start, end, freq="D", inclusive="left"):
        if ONLY_DAYS and day.date() not in ONLY_DAYS:  # session 7052: --only-days
            continue
        d0 = pd.Timestamp(day.date()).tz_localize(tz)
        d1 = pd.Timestamp(day.date() + dt.timedelta(days=1)).tz_localize(tz)
        try:
            if day in fetched:
                rows, _ = fetched[day].result()
            else:
                rows, _ = pull_days([day], spec["fetch"], nodes, spec["source"], spec["page"], log,
                                    what=spec["name"], data_url=ctx.get("data_url"))
            rows = rows[(rows["interval_start"] >= d0) & (rows["interval_start"] < d1)]
            rows = latest_per_key(rows, log)
            if spec.get("irregular"):  # session 49: NYISO's irregular RTD stamps, as run_market reads them
                rows = rebuild_irregular_intervals(rows, d0, d1, nodes, log)
                rows = to_15min_means(split_at_quarters(rows), log)
            elif spec.get("five_min"):
                check_interval_length(rows, 5, log)
                rows = to_15min_means(rows, log)
            elif "minutes" in spec:
                check_interval_length(rows, spec["minutes"], log)
            check_complete(rows, nodes, d0, d1, spec["step"], log)
            parts.append(rows[["node", "interval_start", "value", "source", "source_url",
                               "retrieved_at", "vintage"]])
        except Exception as exc:
            reason = " ".join(str(exc).split()).replace("incomplete data, no file written: ", "day incomplete: ")[:250]
            gaps.append((str(day.date()), reason))
            log(f"  GAP {spec['name']} {day.date()}: not written ({reason})")
    if not parts:
        raise RuntimeError(f"no complete operating day in the window; gaps: "
                           + "; ".join(f"{d}: {r}" for d, r in gaps[:3]))
    rows = pd.concat(parts, ignore_index=True)
    log(f"  per-day completeness: {len(parts)} complete days written, {len(gaps)} not")
    log_sources(rows, log)
    notes = list(spec.get("notes", [])) + [
        f"Completeness is checked per operating day (session 13): this run wrote {len(parts)} complete "
        f"days of {len(parts) + len(gaps)}; days not written keep any rows from earlier runs"
        + (": " + "; ".join(f"{d} ({r[:120]})" for d, r in gaps) if gaps else "")
        + ". Each day not written is a gap row in warehouse/metadata/run_status.csv."]
    s = to_series(rows, iso, spec["variable"], spec["freq"], spec["market"], geo)
    write_csv(s, spec["file"],
              header(ctx["label"], spec["title"], ctx["run_id"], iso, start, end, tz,
                     source_lines(rows, ctx["reports"]), notes), log)
    return gaps


# Session 7052 (chain 370, done-line request 122): --only-days asks the named operating days and no other. A per-day
# market fetches only those days (a complete one is merged into its table, earlier rows of every other day kept, as any
# per-day run keeps them); a market whose completeness rule is the whole window is not run, since a window of a few
# scattered days would fail it. SPP's daily RTBM files are about 50 MB each, so ten missing days no longer mean the
# whole 45-day window (about 2 GB).
ONLY_DAYS = None


def run_iso(ctx, specs):
    failures = 0
    ctx["specs"] = specs
    for spec in specs:
        if ONLY_DAYS and not spec.get("per_day"):
            ctx["log"](f"{spec['name']}: not asked (--only-days is for a per-day market; this one's completeness rule is the whole window)")
            ctx["results"].append(dict(table=spec["file"], market=spec["name"], status="skipped",
                                       detail="--only-days: a whole-window market is not run"))
            continue
        try:
            if spec.get("per_day"):
                gaps = run_market_per_day(ctx, spec)
                ctx["results"].append(dict(table=spec["file"], market=spec["name"], status="ok",
                                           detail=f"{len(gaps)} days not complete, not written" if gaps else ""))
                for day, reason in gaps:
                    ctx["results"].append(dict(table=spec["file"], market=f"{spec['name']} {day}",
                                               status="gap", detail=reason))
            else:
                run_market(ctx, spec)
                ctx["results"].append(dict(table=spec["file"], market=spec["name"], status="ok", detail=""))
        except Exception:
            failures += 1
            tb = traceback.format_exc()
            last = tb.strip().splitlines()[-1]
            ctx["log"](f"{spec['name']} FAILED, no output file written:\n{tb}")
            print(f"{ctx['iso']} {spec['name']} FAILED, no output file written: {last}",
                  file=sys.stderr)
            ctx["results"].append(dict(table=spec["file"], market=spec["name"], status="failed",
                                       detail=last[:300]))
    return failures


FIVE_MIN_NOTE = ("RTM values are 15-minute means of the ISO's 5-minute real-time prices: each is the "
                 "arithmetic mean of exactly three 5-minute LMPs (interval starts :00, :05, :10 of the "
                 f"quarter hour), rounded to {MEAN_DECIMALS} decimals. A quarter hour missing any "
                 "5-minute price is incomplete and fails the file.")
NYISO_RT_NOTE = ("RTM values are 15-minute time-weighted means of NYISO's real-time (RTD) LBMPs. NYISO "
                 "stamps each price at its interval end and adds extra RTD intervals at irregular times "
                 "between the regular 5-minute stamps; each price is weighted by its interval length "
                 "(previous stamp to this stamp), and an interval crossing a quarter-hour boundary is "
                 "split at it. No interval may exceed 5 minutes (a missing stamp is never bridged) and "
                 "each quarter hour must be fully covered, otherwise the file is not written. Where a quarter hour "
                 "holds exactly the three regular intervals this equals their arithmetic mean. Rounded "
                 f"to {MEAN_DECIMALS} decimals.")


# ---------------------------------------------------------------------------
# ERCOT (session 1 logic, unchanged apart from forward DAM days)
# ---------------------------------------------------------------------------

# HB_HUBAVG added in session 8 (the signature explorer's peak-premium chart uses it)
ERCOT_HUBS = ["HB_NORTH", "HB_SOUTH", "HB_WEST", "HB_HOUSTON", "HB_BUSAVG", "HB_HUBAVG"]
ERCOT_TZ = "America/Chicago"
ERCOT_REPORTS = {
    "NP4-190-CD": ("DAM Settlement Point Prices", 12331),
    "NP6-785-ER": ("Historical RTM Load Zone and Hub Prices", 13061),
    "NP6-905-CD": ("Settlement Point Prices at Resource Nodes, Hubs and Load Zones", 12301),
    "NP4-180-ER": ("Historical DAM Load Zone and Hub Prices", 13060),  # session 8 backfill
}
ERCOT_PAGE = "https://www.ercot.com/mp/data-products/data-product-details?id={}"
ERCOT_DOC_LIST = "https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId={}"


class TracedErcot(Ercot):
    """Ercot that remembers every document it reads, and retries downloads.

    gridstatus concatenates documents and drops which row came from which one.
    These overrides keep that link so each output row can name its document.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.frames = []   # (doc, retrieved_at, parsed frame) per document read
        self.singles = []  # (doc, retrieved_at) per _get_document call

    def read_doc(self, doc, *args, **kwargs):
        last = None
        for attempt in range(RETRIES):
            try:
                df = super().read_doc(doc, *args, **kwargs)
                self.frames.append((doc, pd.Timestamp.now(tz="UTC"), df.copy()))
                return df
            except Exception as exc:  # retried, then re-raised with context
                last = exc
                time.sleep(2 * (attempt + 1))
        raise RuntimeError(f"could not read ERCOT document {doc.url} "
                           f"({doc.constructed_name}) after {RETRIES} attempts: {last!r}")

    def parse_doc(self, doc, *args, **kwargs):
        # gridstatus 0.36.0 bug: the current year's NP6-785-ER workbook has
        # empty sheets for the months still to come. get_rtm_spp concatenates
        # all sheets, the empty ones turn the hour column into dtype object,
        # and parse_doc's .astype("timedelta64[h]") then raises. Cast
        # whole-number hours to int64 first; values are unchanged, and anything
        # that is not a whole number is left alone so the parent still fails.
        for col in ("Delivery Hour", "DeliveryHour", "HourEnding"):
            if col in doc.columns and not pd.api.types.is_integer_dtype(doc[col]):
                h = pd.to_numeric(doc[col], errors="coerce")
                if h.notna().all() and (h == h.round()).all():
                    doc[col] = h.astype("int64")
        return super().parse_doc(doc, *args, **kwargs)

    def _get_document(self, *args, **kwargs):
        doc = super()._get_document(*args, **kwargs)
        self.singles.append((doc, pd.Timestamp.now(tz="UTC")))
        return doc


def _ercot_rows_from_frames(frames, report_id):
    out = []
    for doc, retrieved_at, df in frames:
        loc_col = next(c for c in ("SettlementPointName", "SettlementPoint",
                                   "Settlement Point Name", "Settlement Point")
                       if c in df.columns)
        price_col = next(c for c in ("SettlementPointPrice", "Settlement Point Price")
                         if c in df.columns)
        d = df[df[loc_col].isin(ERCOT_HUBS)]
        out.append(pd.DataFrame({
            "node": d[loc_col].astype(str).values,
            "interval_start": d["Interval Start"].values,
            "value": pd.to_numeric(d[price_col]).values,
            "source": f"ercot:{report_id}",
            "source_url": doc.url,
            "doc_name": doc.constructed_name,
            "retrieved_at": utc_iso(retrieved_at),
            "vintage": utc_iso(doc.publish_date),
        }))
    if not out:
        return pd.DataFrame(columns=["node", "interval_start", "value", "source",
                                     "source_url", "doc_name", "retrieved_at", "vintage"])
    r = pd.concat(out, ignore_index=True)
    r["interval_start"] = pd.to_datetime(r["interval_start"], utc=True)
    return r


def _ercot_cross_check(rows, ret, log):
    """The traced rows must equal what gridstatus returned for the same keys."""
    r = ret[ret["Location"].isin(ERCOT_HUBS)].copy()
    r["interval_start"] = pd.to_datetime(r["Interval Start"], utc=True)
    r = r.rename(columns={"Location": "node"}).groupby(["node", "interval_start"])["SPP"]
    # ERCOT retry files can repeat a key; accept a match against any returned value
    r_min, r_max = r.min(), r.max()
    m = rows.set_index(["node", "interval_start"])["value"]
    joined = m.to_frame().join(r_min.rename("lo")).join(r_max.rename("hi"))
    if len(joined) != len(rows):
        raise RuntimeError(f"cross-check join fanned out: {len(joined)} keys for {len(rows)} rows")
    missing = int(joined["lo"].isna().sum())
    off = joined[(joined["value"] < joined["lo"] - TOLERANCE)
                 | (joined["value"] > joined["hi"] + TOLERANCE)]
    log(f"  cross-check vs gridstatus return: {len(joined)} keys, {missing} absent from return, "
        f"{len(off)} with a different value")
    if missing or len(off):
        raise RuntimeError(f"cross-check failed: {missing} traced rows absent from gridstatus "
                           f"output, {len(off)} with a different value")


def _ercot_compare_overlap(hist, live, log):
    j = hist.set_index(["node", "interval_start"])["value"].to_frame("archive").join(
        live.set_index(["node", "interval_start"])["value"].rename("live"), how="inner")
    if j.empty:
        log("  overlap NP6-785-ER vs NP6-905-CD: none")
        return
    d = (j["archive"] - j["live"]).abs()
    n_diff = int((d > TOLERANCE).sum())
    log(f"  overlap NP6-785-ER vs NP6-905-CD: {len(j)} keys, {n_diff} differ by more than "
        f"{TOLERANCE}, max abs diff {d.max():.4f}. Archive values kept in the overlap.")
    for key, row in j[d > TOLERANCE].head(20).iterrows():
        log(f"    differs: {key[0]} {utc_iso(key[1])} archive={row['archive']} live={row['live']}")


def _ercot_log_docs(rows, log):
    g = rows.groupby(["source", "doc_name", "source_url", "vintage"]).size().reset_index(name="rows")
    log(f"  source documents used: {len(g)}")
    for _, r in g.sort_values("vintage").iterrows():
        log(f"    {r['source']} {r['doc_name']} published {r['vintage']} rows {r['rows']} {r['source_url']}")


def _ercot_header(title, run_id, start, end, used_docs, notes, fwd=()):
    lines = [
        f"Energy Research Warehouse (ERW): {title}",
        "Shape: series (docs/datastandard.md v0). Units: USD/MWh. ts_utc is interval start, UTC.",
        f"Window: ERCOT operating days {start.date()} to {(end - pd.Timedelta(days=1)).date()} "
        f"(America/Chicago), [{utc_iso(start)}, {utc_iso(end)})",
    ]
    if fwd:
        lines.append(f"Forward DAM days also included (published before retrieval): {', '.join(fwd)}")
    lines += [
        f"Retrieved: {run_id} (UTC) by warehouse/connectors/iso_prices.py via gridstatus Ercot",
        f"Run log: warehouse/output/logs/ercot_prices_{run_id}.log (every source document, by name)",
        f"Raw files: warehouse/raw/ercot/{run_id}/ (not in git; manifest.csv lists each file and URL)",
    ]
    for rid, g in used_docs.groupby("source"):
        rid = rid.split(":", 1)[1]
        name, rtid = ERCOT_REPORTS[rid]
        lines.append(f"Source: ERCOT {rid} {name}, {ERCOT_PAGE.format(rid)}")
        lines.append(f"  document list: {ERCOT_DOC_LIST.format(rtid)}")
        lines.append(f"  {len(g)} document(s) used, published {g['vintage'].min()} to "
                     f"{g['vintage'].max()}; rows from each: see source_url and vintage columns")
    lines += notes
    return lines


def _ercot_dam(ctx):
    log, start, end, run_id = ctx["log"], ctx["start"], ctx["end"], ctx["run_id"]
    e = TracedErcot()
    log("DAM: ERCOT NP4-190-CD via Ercot.get_spp(market=DAY_AHEAD_HOURLY)")
    # a delivery day's DAM file is published the day before, so ask from start - 1 day;
    # ask up to now so any already-published forward day is included
    ret = e.get_spp(date=start - pd.Timedelta(days=1), end=pd.Timestamp.now(tz=ERCOT_TZ),
                    market=Markets.DAY_AHEAD_HOURLY, location_type="Trading Hub")
    all_rows = _ercot_rows_from_frames(e.frames, "NP4-190-CD")
    rows = all_rows[(all_rows["interval_start"] >= start) & (all_rows["interval_start"] < end)]
    log(f"  documents read: {len(e.frames)}; hub rows in window: {len(rows)}")
    rows = latest_per_key(rows, log)
    check_complete(rows, ERCOT_HUBS, start, end, "1h", log)
    _ercot_cross_check(rows, ret, log)
    fwd_rows, fwd = forward_days(latest_per_key(all_rows[all_rows["interval_start"] >= end], log),
                                 ERCOT_HUBS, end, ERCOT_TZ, "1h", log)
    if len(fwd_rows):
        _ercot_cross_check(fwd_rows, ret, log)
        rows = pd.concat([rows, fwd_rows], ignore_index=True)
    _ercot_log_docs(rows, log)
    s = to_series(rows, "ercot", "spp_dam", "PT1H", "ercot_dam", "US-TX")
    return write_csv(s, "ercot_dam_hub_prices",
                     _ercot_header("ERCOT day-ahead market settlement point prices, trading hubs",
                                   run_id, start, end,
                                   rows[["source", "vintage", "source_url"]].drop_duplicates(),
                                   [], fwd), log)


def _ercot_running_year():
    """ERCOT's local year today (its own function, so that a test can set the clock)."""
    return pd.Timestamp.now(tz=ERCOT_TZ).year


def _ercot_rtm(ctx):
    log, start, end, run_id = ctx["log"], ctx["start"], ctx["end"], ctx["run_id"]
    e = TracedErcot()
    log("RTM: ERCOT NP6-785-ER via Ercot.get_rtm_spp(year), then NP6-905-CD via "
        "Ercot.get_spp(market=REAL_TIME_15_MIN)")
    hist = []
    for year in range(start.year, (end - pd.Timedelta(seconds=1)).year + 1):
        n = len(e.singles)
        try:
            df = e.get_rtm_spp(year=year)
        except NoDataFoundException:
            # session 30104, row C1003-131: ERCOT posts a year's workbook on the year's first Sunday at the earliest. Until
            # then its daily report, read below, holds the days; an earlier year without a workbook still fails.
            if year != _ercot_running_year():
                raise
            log(f"  NP6-785-ER {year}: ERCOT lists no workbook of the running year yet; its days come from NP6-905-CD")
            continue
        doc, retrieved_at = e.singles[n]
        d = df[df["Location"].isin(ERCOT_HUBS)]
        hist.append(pd.DataFrame({
            "node": d["Location"].astype(str).values,
            "interval_start": pd.to_datetime(d["Interval Start"], utc=True).values,
            "value": pd.to_numeric(d["SPP"]).values,
            "source": "ercot:NP6-785-ER",
            "source_url": doc.url,
            "doc_name": doc.constructed_name,
            "retrieved_at": utc_iso(retrieved_at),
            "vintage": utc_iso(doc.publish_date),
        }))
        log(f"  NP6-785-ER {year}: {doc.constructed_name}, published {utc_iso(doc.publish_date)}, "
            f"hub rows {len(d)}, last interval {utc_iso(d['Interval Start'].max())}")
    hist = pd.concat(hist, ignore_index=True) if hist else pd.DataFrame(columns=[
        "node", "interval_start", "value", "source", "source_url", "doc_name", "retrieved_at", "vintage"])
    hist["interval_start"] = pd.to_datetime(hist["interval_start"], utc=True)
    hist = hist[(hist["interval_start"] >= start) & (hist["interval_start"] < end)]
    hist_last = hist["interval_start"].max() if len(hist) else start - pd.Timedelta(minutes=15)

    live = _ercot_rows_from_frames([], "NP6-905-CD")
    if hist_last + pd.Timedelta(minutes=15) < end:
        # one day of overlap with the archive, to compare the two sources
        live_from = max(start, hist_last - pd.Timedelta(days=1))
        e.frames = []
        ret = e.get_spp(date=live_from.tz_convert(ERCOT_TZ), end=end + pd.Timedelta(minutes=15),
                        market=Markets.REAL_TIME_15_MIN, location_type="Trading Hub")
        live = _ercot_rows_from_frames(e.frames, "NP6-905-CD")
        live = live[(live["interval_start"] >= live_from) & (live["interval_start"] < end)]
        log(f"  NP6-905-CD: documents read {len(e.frames)}, hub rows in window {len(live)}")
        live = latest_per_key(live, log)
        _ercot_cross_check(live, ret, log)
        _ercot_compare_overlap(hist, live, log)
        live = live[live["interval_start"] > hist_last]

    rows = pd.concat([hist, live], ignore_index=True)
    check_complete(rows, ERCOT_HUBS, start, end, "15min", log)
    _ercot_log_docs(rows, log)
    s = to_series(rows, "ercot", "spp_rtm", "PT15M", "ercot_rtm", "US-TX")
    notes = [f"Split: NP6-785-ER for intervals up to {utc_iso(hist_last)}, "
             f"NP6-905-CD after. See run log for the overlap comparison."]
    return write_csv(s, "ercot_rtm_hub_prices",
                     _ercot_header("ERCOT real-time market settlement point prices, trading hubs, "
                                   "15-minute", run_id, start, end,
                                   rows[["source", "vintage", "source_url"]].drop_duplicates(),
                                   notes), log)


def pull_ercot(ctx):
    """ERCOT: DAM NP4-190-CD; RTM NP6-785-ER archive plus NP6-905-CD live."""
    failures = 0
    ctx["reports"] = {f"ercot:{rid}": (name, ERCOT_PAGE.format(rid))
                      for rid, (name, _rtid) in ERCOT_REPORTS.items()}
    ctx["document_lists"] = {f"ercot:{rid}": ERCOT_DOC_LIST.format(rtid)
                             for rid, (_name, rtid) in ERCOT_REPORTS.items()}
    ctx["specs"] = [dict(name="DAM", file="ercot_dam_hub_prices", sources=["ercot:NP4-190-CD"]),
                    dict(name="RTM", file="ercot_rtm_hub_prices",
                         sources=["ercot:NP6-785-ER", "ercot:NP6-905-CD"])]
    for (name, fn), spec in zip((("DAM", _ercot_dam), ("RTM", _ercot_rtm)), ctx["specs"]):
        try:
            fn(ctx)
            ctx["results"].append(dict(table=spec["file"], market=name, status="ok", detail=""))
        except Exception:
            failures += 1
            tb = traceback.format_exc()
            last = tb.strip().splitlines()[-1]
            ctx["log"](f"{name} FAILED, no output file written:\n{tb}")
            print(f"ercot {name} FAILED, no output file written: {last}", file=sys.stderr)
            ctx["results"].append(dict(table=spec["file"], market=name, status="failed",
                                       detail=last[:300]))
    return failures


# ---------------------------------------------------------------------------
# CAISO
# ---------------------------------------------------------------------------

CAISO_HUBS = ["TH_NP15_GEN-APND", "TH_SP15_GEN-APND", "TH_ZP26_GEN-APND"]
CAISO_OASIS = "https://oasis.caiso.com/mrioasis/logon.do"


def pull_caiso(ctx):
    """CAISO trading hubs via OASIS PRC_LMP (DAM) and PRC_INTVL_LMP (RTD, 5-minute)."""
    c = gridstatus.CAISO()
    ctx["data_url"] = r"oasisapi/SingleZip"

    def fetch(market):
        # session 322: the request ends at the next local midnight (a calendar day), not 24 hours later: on the
        # 25-hour fall-back day 24 hours ended at 23:00 local and the day's last hour was never asked (session 309)
        return lambda day: c.get_lmp(date=day, end=day + pd.DateOffset(days=1), market=market,
                                     locations=CAISO_HUBS, sleep=5)
    ctx["reports"] = {
        "caiso:PRC_LMP": ("OASIS Locational Marginal Prices, day-ahead market (DAM)", CAISO_OASIS),
        "caiso:PRC_INTVL_LMP": ("OASIS Interval Locational Marginal Prices, real-time dispatch "
                                "(RTD, 5-minute)", CAISO_OASIS),
    }
    specs = [
        dict(name="DAM", describe="CAISO OASIS PRC_LMP via CAISO.get_lmp(DAY_AHEAD_HOURLY)",
             fetch=fetch(Markets.DAY_AHEAD_HOURLY), nodes=CAISO_HUBS, source="caiso:PRC_LMP",
             page=CAISO_OASIS, step="1h", minutes=60, forward=True, variable="lmp_dam",
             freq="PT1H", market="caiso_dam", file="caiso_dam_hub_prices",
             title="CAISO day-ahead market LMPs, trading hubs"),
        dict(name="RTM", describe="CAISO OASIS PRC_INTVL_LMP via CAISO.get_lmp(REAL_TIME_5_MIN), "
             "aggregated to 15-minute means", fetch=fetch(Markets.REAL_TIME_5_MIN),
             nodes=CAISO_HUBS, source="caiso:PRC_INTVL_LMP", page=CAISO_OASIS, step="15min",
             five_min=True, variable="lmp_rtm_15m_mean", freq="PT15M", market="caiso_rtm",
             file="caiso_rtm_hub_prices", notes=[FIVE_MIN_NOTE],
             title="CAISO real-time (RTD) LMPs, trading hubs, 15-minute means of 5-minute prices"),
    ]
    return run_iso(ctx, specs)


# ---------------------------------------------------------------------------
# NYISO
# ---------------------------------------------------------------------------

NYISO_ZONES = ["CAPITL", "CENTRL", "DUNWOD", "GENESE", "HUD VL", "LONGIL", "MHK VL",
               "MILLWD", "N.Y.C.", "NORTH", "WEST"]
NYISO_PAGE = "https://www.nyiso.com/energy-market-operational-data"


def pull_nyiso(ctx):
    """NYISO 11 load zones: damlbmp (DAM, hourly) and realtime (RTD, 5-minute)."""
    n = gridstatus.NYISO()
    # daily csv or monthly zip; not realtime_zone_lbmp.csv, the latest-interval
    # file gridstatus reads only to label 5- versus 15-minute rows
    ctx["data_url"] = r"/\d{8}(realtime|damlbmp)_zone"

    def fetch(market):
        def f(day):
            df = n.get_lmp(date=day, market=market, location_type="zone")
            if market == Markets.REAL_TIME_5_MIN:
                # the daily file can carry 15-minute RTC rows after the last RTD
                # interval; a complete past day is RTD only, anything else is left
                # for the interval-length check to reject
                df = df[df["Market"] == Markets.REAL_TIME_5_MIN.value]
            return df
        return f
    ctx["reports"] = {
        "nyiso:damlbmp": ("Day-Ahead Market LBMP, zonal (P-2A)", "http://mis.nyiso.com/public/P-2Alist.htm"),
        "nyiso:realtime": ("Real-Time Market LBMP, zonal, RTD 5-minute (P-24A)",
                           "http://mis.nyiso.com/public/P-24Alist.htm"),
    }
    specs = [
        dict(name="DAM", describe="NYISO damlbmp zone via NYISO.get_lmp(DAY_AHEAD_HOURLY)",
             fetch=fetch(Markets.DAY_AHEAD_HOURLY), nodes=NYISO_ZONES, source="nyiso:damlbmp",
             page=ctx["reports"]["nyiso:damlbmp"][1], step="1h", minutes=60, forward=True,
             variable="lmp_dam", freq="PT1H", market="nyiso_dam", file="nyiso_dam_zone_prices",
             title="NYISO day-ahead market LBMPs, 11 load zones"),
        dict(name="RTM", describe="NYISO realtime zone via NYISO.get_lmp(REAL_TIME_5_MIN), "
             "aggregated to 15-minute means", fetch=fetch(Markets.REAL_TIME_5_MIN),
             nodes=NYISO_ZONES, source="nyiso:realtime", page=ctx["reports"]["nyiso:realtime"][1],
             step="15min", five_min=True, irregular=True, variable="lmp_rtm_15m_mean",
             freq="PT15M", market="nyiso_rtm", file="nyiso_rtm_zone_prices", notes=[NYISO_RT_NOTE],
             title="NYISO real-time (RTD) LBMPs, 11 load zones, 15-minute means of 5-minute prices"),
    ]
    return run_iso(ctx, specs)


# ---------------------------------------------------------------------------
# MISO
# ---------------------------------------------------------------------------

MISO_HUBS = ["ARKANSAS.HUB", "ILLINOIS.HUB", "INDIANA.HUB", "LOUISIANA.HUB", "MICHIGAN.HUB",
             "MINN.HUB", "MS.HUB", "TEXAS.HUB"]
MISO_PAGE = "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"


def pull_miso(ctx):
    """MISO 8 hubs: DA ex-post LMP (hourly) and RT ex-post LMP (hourly, final or prelim).

    MISO's 5-minute real-time LMPs are not retrievable for a 30-day window
    without an API key: gridstatus reads 5-minute prelim data for today and
    yesterday only, and the weekly 5-minute final files lag one to two weeks.
    The RTM file therefore holds MISO's own hourly real-time ex-post LMPs:
    the final report where published, the preliminary report otherwise.
    """
    m = gridstatus.MISO()
    ctx["data_url"] = r"marketreports/\d{8}_"

    def dam(day):
        return m.get_lmp(date=day, market=Markets.DAY_AHEAD_HOURLY, locations="ALL")

    def rtm(day):
        try:
            df = m.get_lmp(date=day, market=Markets.REAL_TIME_HOURLY_FINAL, locations="ALL")
            df["_source"] = "miso:rt_lmp_final"
        except Exception as exc:
            if "404" not in repr(exc):
                raise
            try:
                df = m.get_lmp(date=day, market=Markets.REAL_TIME_HOURLY_PRELIM, locations="ALL")
            except Exception as exc2:
                if "404" in repr(exc2):
                    raise SourceGap(f"MISO has published neither the final nor the prelim "
                                    f"real-time LMP file for {day.date()} (HTTP 404)") from exc2
                raise
            df["_source"] = "miso:rt_lmp_prelim"
        return df

    ctx["reports"] = {
        "miso:da_expost_lmp": ("Day-Ahead Ex-Post LMP (daily csv)", MISO_PAGE),
        "miso:rt_lmp_final": ("Real-Time Final Market LMP, hourly (daily csv)", MISO_PAGE),
        "miso:rt_lmp_prelim": ("Real-Time Preliminary Ex-Post LMP, hourly (daily csv)", MISO_PAGE),
    }
    specs = [
        dict(name="DAM", describe="MISO DA ex-post LMP via MISO.get_lmp(DAY_AHEAD_HOURLY)",
             fetch=dam, nodes=MISO_HUBS, source="miso:da_expost_lmp", page=MISO_PAGE, step="1h",
             minutes=60, forward=True, variable="lmp_dam", freq="PT1H", market="miso_dam",
             file="miso_dam_hub_prices", title="MISO day-ahead market ex-post LMPs, 8 trading hubs"),
        dict(name="RTM", describe="MISO RT ex-post hourly LMP via MISO.get_lmp("
             "REAL_TIME_HOURLY_FINAL, else REAL_TIME_HOURLY_PRELIM)", fetch=rtm, nodes=MISO_HUBS,
             source="miso:rt_lmp_final", sources=["miso:rt_lmp_final", "miso:rt_lmp_prelim"],
             page=MISO_PAGE, step="1h", minutes=60, per_day=True,
             variable="lmp_rtm", freq="PT1H", market="miso_rtm", file="miso_rtm_hub_prices",
             title="MISO real-time market ex-post LMPs, 8 trading hubs, hourly",
             notes=["Hourly, not 15-minute: MISO 5-minute real-time LMPs for the whole window are "
                    "not retrievable without an API key (see connector docstring). Rows from the "
                    "preliminary report have source miso:rt_lmp_prelim."]),
    ]
    return run_iso(ctx, specs)


# ---------------------------------------------------------------------------
# SPP
# ---------------------------------------------------------------------------

SPP_HUBS = ["SPPNORTH_HUB", "SPPSOUTH_HUB"]
SPP_DAM_PAGE = "https://portal.spp.org/pages/da-lmp-by-location"
SPP_RTM_PAGE = "https://portal.spp.org/pages/rtbm-lmp-by-location"


def pull_spp(ctx):
    """SPP 2 hubs: DA-LMP-SL (hourly) and RTBM-LMP-SL (5-minute).

    The SPP portal serves about 0.1 MB/s per connection and a daily RTBM file
    is about 50 MB, so days are fetched in parallel. A day whose daily file is
    not posted yet is read from its 288 five-minute interval files instead.
    """
    s = gridstatus.SPP()
    ctx["data_url"] = r"file-browser-api/download"

    def dam(day):
        return s.get_lmp_day_ahead_hourly(date=day, location_type="Hub")

    def rtm(day):
        try:
            return s.get_lmp_real_time_5_min_by_location(date=day, location_type="Hub",
                                                         use_daily_files=True)
        except Exception as exc:
            if "404" not in repr(exc):
                raise
        stamps = pd.date_range(day, day + pd.Timedelta(days=1), freq="5min", inclusive="left")
        parts = []
        for t in stamps:
            # the portal sometimes answers an existing file with an empty 200, so a
            # few retries; a file still absent after them is a gap at SPP, and the
            # day fails at once instead of being re-fetched as a whole
            try:
                parts.append(with_retries(f"SPP RTBM interval {t}",
                                          lambda t=t: s.get_lmp_real_time_5_min_by_location(
                                              date=t, location_type="Hub"), ctx["log"]))
            except RuntimeError as exc:
                raise SourceGap(f"SPP has no daily RTBM file for {day.date()} and its interval "
                                f"file for {t} is missing: {exc}") from exc
        return pd.concat(parts, ignore_index=True)

    ctx["reports"] = {
        "spp:DA-LMP-SL": ("Day-Ahead LMP by Settlement Location", SPP_DAM_PAGE),
        "spp:RTBM-LMP-SL": ("RTBM LMP by Settlement Location, 5-minute", SPP_RTM_PAGE),
    }
    specs = [
        dict(name="DAM", describe="SPP DA-LMP-SL via SPP.get_lmp_day_ahead_hourly(Hub)",
             fetch=dam, nodes=SPP_HUBS, source="spp:DA-LMP-SL", page=SPP_DAM_PAGE, step="1h",
             minutes=60, forward=True, workers=6, variable="lmp_dam", freq="PT1H",
             market="spp_dam", file="spp_dam_hub_prices",
             title="SPP day-ahead market LMPs, trading hubs"),
        dict(name="RTM", describe="SPP RTBM-LMP-SL via SPP.get_lmp_real_time_5_min_by_location(Hub), "
             "aggregated to 15-minute means", fetch=rtm, nodes=SPP_HUBS, source="spp:RTBM-LMP-SL",
             page=SPP_RTM_PAGE, step="15min", five_min=True, workers=8, per_day=True,
             # session 166 (the owner's ruling of 8 October 2026): a day SPP did not publish whole is a gap day under
             # the per-day rule of session 13, not a failure of the market (7 October 2026: one interval file missing)
             variable="lmp_rtm_15m_mean", freq="PT15M", market="spp_rtm",
             file="spp_rtm_hub_prices", notes=[FIVE_MIN_NOTE],
             title="SPP real-time balancing market LMPs, trading hubs, 15-minute means of 5-minute prices"),
    ]
    return run_iso(ctx, specs)


# ---------------------------------------------------------------------------
# ISO-NE
# ---------------------------------------------------------------------------

ISONE_NODES = [".H.INTERNAL_HUB", ".Z.CONNECTICUT", ".Z.MAINE", ".Z.NEMASSBOST",
               ".Z.NEWHAMPSHIRE", ".Z.RHODEISLAND", ".Z.SEMASS", ".Z.VERMONT", ".Z.WCMASS"]
ISONE_DAM_PAGE = "https://www.iso-ne.com/isoexpress/web/reports/pricing/-/tree/lmps-da-hourly"
ISONE_RTM_PAGE = "https://www.iso-ne.com/isoexpress/web/reports/pricing/-/tree/lmps-rt-five-min-final"
ISONE_RTH_PAGE = "https://www.iso-ne.com/isoexpress/web/reports/pricing/-/tree/lmps-rt-hourly-final"
ISONE_RTH_URL = "https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_{kind}_{day}.csv"


def pull_isone(ctx):
    """ISO-NE 8 load zones and the Hub: DA hourly LMP, RT 5-minute LMP, RT hourly final LMP.

    The hourly real-time table (session 5 ruling) reads ISO-NE's FINAL hourly
    report. gridstatus 0.36.0 reads only the preliminary one, and its parser
    fails on the final file (which already carries location names and types,
    so its location merge duplicates columns), so the final file is fetched
    here with requests (still captured as a raw file) and parsed with
    gridstatus's own hour-ending helper and DST handling. A day with no final
    file yet falls back to gridstatus's preliminary read, named per row in
    `source`.
    """
    i = gridstatus.ISONE()
    ctx["data_url"] = r"histRpts|static-transform"

    def fetch(market):
        return lambda day: i.get_lmp(date=day, market=market)

    def rtm_hourly(day):
        url = ISONE_RTH_URL.format(kind="final", day=day.strftime("%Y%m%d"))
        with requests.Session() as s:
            s.get("https://www.iso-ne.com/isoexpress/web/reports/operations/-/tree/gen-fuel-mix",
                  timeout=120)  # sets the cookies ISO-NE requires, as gridstatus does
            r = s.get(url, timeout=120)
        if r.status_code == 404:
            df = i.get_lmp(date=day, market=Markets.REAL_TIME_HOURLY)
            df["_source"] = "isone:rt_lmp_hourly_prelim"
            return df
        if r.status_code != 200 or "csv" not in r.headers.get("Content-Type", ""):
            raise RuntimeError(f"ISO-NE final hourly LMP for {day.date()}: HTTP {r.status_code}, "
                               f"{r.headers.get('Content-Type')}")
        try:
            data = pd.read_csv(io.StringIO(r.content.decode("utf8")), skiprows=[0, 1, 2, 3, 5],
                               skipfooter=1, engine="python")
        except pd.errors.EmptyDataError:
            data = None
        if data is None or data.empty:
            # session 202: since 4 October 2026 the final file of a day ISO-NE has not posted yet answers 200 with no
            # table, where it answered 404. No final yet: the preliminary report, exactly as the 404 above
            df = i.get_lmp(date=day, market=Markets.REAL_TIME_HOURLY)
            df["_source"] = "isone:rt_lmp_hourly_prelim"
            return df
        data = data.rename(columns={"Location Name": "Location", "Locational Marginal Price": "LMP"})
        data = i._create_interval_start_from_hour_start(data)
        data["Interval Start"] = data.groupby("Location")["Interval Start"].transform(
            lambda x: pd.to_datetime(x).dt.tz_localize(i.default_timezone, ambiguous="infer"))
        data["Interval End"] = data["Interval Start"] + pd.Timedelta(hours=1)
        data["_source"] = "isone:rt_lmp_hourly_final"
        return data

    ctx["reports"] = {
        "isone:da_lmp_hourly": ("Day-Ahead Energy Market Hourly LMPs", ISONE_DAM_PAGE),
        "isone:rt_lmp_5min": ("Real-Time Energy Market Five-Minute LMPs", ISONE_RTM_PAGE),
        "isone:rt_lmp_hourly_final": ("Real-Time Energy Market Hourly LMPs, final", ISONE_RTH_PAGE),
        "isone:rt_lmp_hourly_prelim": ("Real-Time Energy Market Hourly LMPs, preliminary",
                                       ISONE_RTH_PAGE),
    }
    specs = [
        dict(name="DAM", describe="ISO-NE DA hourly LMP via ISONE.get_lmp(DAY_AHEAD_HOURLY)",
             fetch=fetch(Markets.DAY_AHEAD_HOURLY), nodes=ISONE_NODES,
             source="isone:da_lmp_hourly", page=ISONE_DAM_PAGE, step="1h", minutes=60,
             forward=True, variable="lmp_dam", freq="PT1H", market="isone_dam",
             file="isone_dam_zone_prices",
             title="ISO-NE day-ahead market LMPs, 8 load zones and the Internal Hub"),
        dict(name="RTM", describe="ISO-NE RT 5-minute LMP via ISONE.get_lmp(REAL_TIME_5_MIN), "
             "aggregated to 15-minute means", fetch=fetch(Markets.REAL_TIME_5_MIN),
             nodes=ISONE_NODES, source="isone:rt_lmp_5min", page=ISONE_RTM_PAGE, step="15min",
             five_min=True, per_day=True, variable="lmp_rtm_15m_mean", freq="PT15M", market="isone_rtm",
             file="isone_rtm_zone_prices", notes=[FIVE_MIN_NOTE],
             title="ISO-NE real-time market LMPs, 8 load zones and the Internal Hub, "
                   "15-minute means of 5-minute prices"),
        dict(name="RTM_HOURLY", describe="ISO-NE RT hourly final LMP (lmp_rt_final_<date>.csv), "
             "prelim where no final is posted", fetch=rtm_hourly, nodes=ISONE_NODES,
             source="isone:rt_lmp_hourly_final",
             sources=["isone:rt_lmp_hourly_final", "isone:rt_lmp_hourly_prelim"],
             page=ISONE_RTH_PAGE, step="1h", minutes=60, per_day=True, variable="lmp_rtm", freq="PT1H",
             market="isone_rtm", file="isone_rtm_zone_prices_hourly",
             title="ISO-NE real-time market hourly LMPs (final), 8 load zones and the Internal Hub",
             notes=["ISO-NE's own hourly real-time LMPs, final report; rows from the preliminary "
                    "report, used only where no final is posted yet, have source "
                    "isone:rt_lmp_hourly_prelim. Kept alongside isone_rtm_zone_prices (15-minute "
                    "means of 5-minute prices), which is written only when complete."]),
    ]
    return run_iso(ctx, specs)


# ---------------------------------------------------------------------------
# Registry and CLI
# ---------------------------------------------------------------------------

ISOS = {
    # iso: (pull function, display label, local time zone, geo)
    "ercot": (pull_ercot, "ERCOT", ERCOT_TZ, "US-TX"),
    "caiso": (pull_caiso, "CAISO", "America/Los_Angeles", "US-CA"),
    "nyiso": (pull_nyiso, "NYISO", "America/New_York", "US-NY"),
    "miso": (pull_miso, "MISO", "EST", "US-AR,US-IL,US-IN,US-IA,US-KY,US-LA,US-MI,US-MN,"
             "US-MS,US-MO,US-MT,US-ND,US-SD,US-TX,US-WI"),
    "spp": (pull_spp, "SPP", "America/Chicago", "US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,"
            "US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY"),
    "isone": (pull_isone, "ISO-NE", "America/New_York", "US-CT,US-MA,US-ME,US-NH,US-RI,US-VT"),
}
# MISO publishes its market day in Eastern Standard Time all year (gridstatus
# MISO.default_timezone is "EST"), so its operating days are EST days.


def run(iso, days):
    if paused(iso):  # session 89: no request to a paused publisher; its tables stay as they are
        line = f"{iso} prices {pause_line(iso)}"
        print(line)
        write_status(iso, dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ"),
                     [dict(table=f"{iso}_prices", market="all", status="skipped", detail=line[:300])])
        return 0
    fn, label, tz, geo = ISOS[iso]
    os.makedirs(LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = Log(os.path.join(LOG_DIR, f"{iso}_prices_{run_id}.log"))
    RAW.open(iso, run_id)
    start, end = window(tz, days)
    log(f"ERW {iso}_prices run {run_id}")
    log(f"gridstatus {gridstatus.__version__}, pandas {pd.__version__}, python {sys.version.split()[0]}")
    log(f"window: {days} operating days, {start} to {end} (exclusive), "
        f"UTC [{utc_iso(start)}, {utc_iso(end)})")
    log(f"raw files: {os.path.relpath(RAW.dir, ROOT)}")
    ctx = dict(iso=iso, label=label, tz=tz, geo=geo, start=start, end=end, run_id=run_id,
               log=log, reports={}, results=[], specs=[])
    failures = fn(ctx)
    register_sources(ctx)
    write_status(iso, run_id, ctx["results"])
    log(f"done, failures={failures}")
    log.close()
    print(f"{iso} run log: {os.path.relpath(log.path, ROOT)}")
    return failures


def backfill_ercot(first_year, log_name="ercot_history"):
    """ERCOT hub price history from the yearly archives (session 8).

    Real-time: NP6-785-ER (Ercot.get_rtm_spp(year)); day-ahead: NP4-180-ER
    (Ercot.get_dam_spp(year)). One table per market and ERCOT operating year,
    ercot_rtm_hub_prices_<year> and ercot_dam_hub_prices_<year>, same columns,
    variables and merge writer as the live tables. The history does not go into
    the live tables themselves: eleven years of 15-minute prices is about 550 MB,
    over GitHub's 100 MB file limit, and the daily job would rewrite and commit
    it every day (archive/sessions/SESSION_8_REPORT.md). The last year stops where the live
    table begins, so the two never overlap.

    Completeness per year: every hub has every interval of the operating year
    (America/Chicago), [Jan 1 00:00, Jan 1 00:00 of the next year) or up to the
    live table's first interval, exactly once. In UTC that is 35,040 quarter hours
    (35,136 in a leap year) and 8,760 hours (8,784): the spring-forward hour does
    not exist and the fall-back hour occurs twice (ERCOT's DSTFlag rows), so a
    local year is always 365 or 366 x 24 real hours.
    """
    os.makedirs(LOG_DIR, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = Log(os.path.join(LOG_DIR, f"{log_name}_{run_id}.log"))
    RAW.open("ercot_history", run_id)
    live = {}
    for m in ("rtm", "dam"):
        path = os.path.join(OUT_DIR, f"ercot_{m}_hub_prices.csv")
        live[m] = pd.Timestamp(read_series(path)["ts_utc"].min()) if os.path.exists(path) else None
    log(f"ERW ercot history run {run_id}: years {first_year} on; live tables start "
        f"rtm {live['rtm']}, dam {live['dam']}")
    results, failures = [], 0
    this_year = pd.Timestamp.now(tz=ERCOT_TZ).year
    for year in range(first_year, this_year + 1):
        for m, fn, rid, step, var, freq in (
                ("rtm", "get_rtm_spp", "NP6-785-ER", "15min", "spp_rtm", "PT15M"),
                ("dam", "get_dam_spp", "NP4-180-ER", "1h", "spp_dam", "PT1H")):
            name = f"ercot_{m}_hub_prices_{year}"
            try:
                start = pd.Timestamp(f"{year}-01-01").tz_localize(ERCOT_TZ).tz_convert("UTC")
                end = pd.Timestamp(f"{year + 1}-01-01").tz_localize(ERCOT_TZ).tz_convert("UTC")
                if live[m] is not None:
                    end = min(end, live[m])
                if end <= start:
                    log(f"{name}: the live table covers the year; nothing to backfill")
                    continue
                e = TracedErcot()
                n = len(e.singles)
                df = with_retries(f"ERCOT {rid} {year}", lambda: getattr(e, fn)(year=year), log)
                doc, retrieved_at = e.singles[n]
                d = df[df["Location"].isin(ERCOT_HUBS)]
                rows = pd.DataFrame({
                    "node": d["Location"].astype(str).values,
                    "interval_start": pd.to_datetime(d["Interval Start"], utc=True).values,
                    "value": pd.to_numeric(d["SPP"]).values,
                    "source": f"ercot:{rid}", "source_url": doc.url, "doc_name": doc.constructed_name,
                    "retrieved_at": utc_iso(retrieved_at), "vintage": utc_iso(doc.publish_date),
                })
                rows["interval_start"] = pd.to_datetime(rows["interval_start"], utc=True)
                rows = rows[(rows["interval_start"] >= start) & (rows["interval_start"] < end)]
                log(f"{name}: {doc.constructed_name}, published {utc_iso(doc.publish_date)}, "
                    f"{len(rows)} hub rows in [{utc_iso(start)}, {utc_iso(end)})")
                dups = rows.duplicated(["node", "interval_start"], keep=False)
                if dups.any():
                    raise RuntimeError(f"{name}: {int(dups.sum())} rows repeat a (hub, interval)")
                check_complete(rows, ERCOT_HUBS, start, end, step, log)
                per_hub = rows.groupby("node").size()
                log(f"  intervals per hub: {per_hub.to_dict()}")
                s = to_series(rows, "ercot", var, freq, f"ercot_{m}", "US-TX")
                label = "real-time market, 15-minute" if m == "rtm" else "day-ahead market, hourly"
                notes = [f"History table (session 8): ERCOT operating year {year}"
                         + ("" if end == pd.Timestamp(f"{year + 1}-01-01").tz_localize(ERCOT_TZ).tz_convert("UTC")
                            else f", up to the first interval of ercot_{m}_hub_prices ({utc_iso(end)})")
                         + f". {len(ERCOT_HUBS)} hubs x {int(per_hub.iloc[0])} intervals. Written once from "
                         "the yearly archive; the live table carries later intervals.",
                         "DST: interval starts are UTC. The spring-forward hour does not exist; the fall-back "
                         "hour appears twice in ERCOT's local time (DSTFlag) and as two distinct UTC hours here."]
                write_csv(s, name, _ercot_header(f"ERCOT {label} settlement point prices, trading hubs, {year}",
                                                 run_id, start, end,
                                                 rows[["source", "vintage", "source_url"]].drop_duplicates(),
                                                 notes), log)
                results.append(dict(table=name, market=m.upper(), status="ok", detail=""))
            except Exception:
                failures += 1
                tb = traceback.format_exc()
                last = tb.strip().splitlines()[-1]
                log(f"{name} FAILED, no output file written:\n{tb}")
                print(f"ercot {name} FAILED, no output file written: {last}", file=sys.stderr)
                results.append(dict(table=name, market=m.upper(), status="failed", detail=last[:300]))
    update_sources([dict(source=f"ercot:{rid}", publisher=ISO_PUBLISHERS["ercot"], report=ERCOT_REPORTS[rid][0],
                         report_url=ERCOT_PAGE.format(rid), document_list=ERCOT_DOC_LIST.format(ERCOT_REPORTS[rid][1]),
                         tables=[r["table"] for r in results if r["status"] == "ok" and
                                 r["table"].startswith("ercot_rtm" if rid == "NP6-785-ER" else "ercot_dam")])
                    for rid in ("NP6-785-ER", "NP4-180-ER")])
    write_status("ercot_history", run_id, results)
    log(f"done, failures={failures}")
    log.close()
    print(f"ercot history run log: {os.path.relpath(log.path, ROOT)}")
    return failures


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW ISO price connector")
    ap.add_argument("iso", choices=sorted(ISOS) + ["all"],
                    help="ISO to pull (pjm is not supported: it needs an API key)")
    ap.add_argument("--days", type=int, default=30, help="complete operating days (default 30)")
    ap.add_argument("--out-dir", help="write CSVs, logs and raw files under this directory "
                    "instead of the repository (for trial runs)")
    ap.add_argument("--only-days", metavar="YYYY-MM-DD,...",
                    help="session 7052: these operating days only, for the per-day markets (a whole-window market is not run)")
    ap.add_argument("--backfill-from", type=int, metavar="YEAR",
                    help="ercot only: write yearly history tables from YEAR's archives (session 8)")
    args = ap.parse_args(argv)
    if args.out_dir:
        set_out_dir(args.out_dir)
    if args.backfill_from:
        if args.iso != "ercot":
            ap.error("--backfill-from is for ercot only")
        return 1 if backfill_ercot(args.backfill_from) else 0
    isos = sorted(ISOS) if args.iso == "all" else [args.iso]
    days = args.days
    if args.only_days:
        global ONLY_DAYS
        ONLY_DAYS = {dt.date.fromisoformat(x.strip()) for x in args.only_days.split(",") if x.strip()}
        today = dt.datetime.now(dt.timezone.utc).date()
        if max(ONLY_DAYS) >= today:
            ap.error("--only-days: an operating day must be complete (before today)")
        days = max(days, (today - min(ONLY_DAYS)).days + 1)  # the window reaches the earliest day named
    failures = sum(run(i, days) for i in isos)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
