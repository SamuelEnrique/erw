#!/usr/bin/env python3
"""The health of scheduled jobs (session 61): skips are successes with a reason, real failures retry once and are
recorded, and one daily summary says what happened. Nothing here makes a GitHub job fail, so GitHub never emails.

Energy Research Warehouse (ERW). docs/machines.md, "The schedule". Needs only requests (the hourly job installs nothing
else); SUPABASE_URL and SUPABASE_SERVICE_KEY from the environment or .env.

    python warehouse/health.py run --step "latest prices" -- python warehouse/connectors/latest_prices.py
        runs the command with ERW_SKIP_EXIT=75 set. Exit 0: ok. Exit 75: the command decided it should not run (the data
        lock is held, the day's work is done, the source has nothing new): skipped, its last line the reason. Any other
        exit: wait a minute and run it once more; then retried (passed the second time) or failed. Every outcome is a
        row of the Supabase table erw_health (migration 017) and status=<outcome> in GITHUB_OUTPUT; the exit is 0.
    python warehouse/health.py record --step "daily run" --status skipped --reason "..."
    python warehouse/health.py dedupe --workflow-file latest-prices.yml --minutes 15
        skip=1 in GITHUB_OUTPUT (and a skipped row) for a duplicate start: GitHub's own schedule and the database's
        (migration 015, a workflow_dispatch) both start the scheduled jobs, and GitHub's runs late. The database is the
        schedule: a run GitHub's schedule started is skipped when a dispatched run started in the last N minutes (the job's
        interval); a dispatched run is skipped only when another dispatched run started in the last 5 minutes.
    python warehouse/health.py summary [--day 2026-10-02 | yesterday]
        writes queue/summary/<day>-health.md from erw_health: per workflow, runs against the expected count, and every
        skip reason, retry and failure.
        Session 202: the same command adds the day to site/data/health_days.json, the record the page /internal/health
        and the morning summary read: per day, each job's counts and its failures, and the green streak: the number of
        days in a row, back from the newest day recorded, on which no step of a scheduled job failed. It is 0 whenever
        a job failed on that newest day. A day with no row at all ends the streak: nothing shows it was green. So does
        a day on which a job that runs every day (EXPECTED below) recorded no run.
    python warehouse/health.py days --from 2026-09-28 --to 2026-10-11
        writes those days into site/data/health_days.json (a first fill, or a repair); days already there are replaced.
    python warehouse/health.py alert [--run-id 37207629600] [--day today] [--dry-run]
        session 243, the email rule: this command prints the line and sends no email (the Roundup's workflow still
        runs it as its last step, so a failed Roundup is a line of its own log and rows of erw_health).
        session 202: the daily workflow no longer runs this. scripts/alert.py failures, every 15 minutes in
        chain-watch.yml, tells a new failure of any job once (docs/machines.md, "One alert policy"); this command stays
        for a person who wants a day's failures in one line.
        session 119: one line by email, to the fixed recipients only, when a step of this run (or of the day) is
        recorded as failed; nothing when none is. No job fails on GitHub, so GitHub sends no email, and the summary
        above is written the day after: on 4 October 2026 the battery page's refresh failed at 14:45 UTC and a person
        learned of it from a document a session wrote that evening. Never raises and always exits 0.
    python warehouse/health.py budget --step news_score
        session 176: the daily cap for all scheduled model steps together, DAILY_MODEL_USD (default 1.50 since
        session 206; 1.00 before). Sums the
        day's (UTC) spend of the scheduled model steps from the cost ledger (warehouse/output/api_cost_ledger.csv on
        this machine, and Supabase's copy of it for the rows another runner wrote today). Under the cap: exit 0, and
        the step runs. At or over it: the step is not run; a row of erw_health says so (status skipped, its reason
        beginning "daily model cap"), a warning is printed, the same-day email (alert, above) carries it, and the exit
        is 75. warehouse/run_daily.sh asks before each model step; the digest and the Roundup are then written with
        --no-model (without the model-written parts) and still publish. A budget that cannot be read never switches a
        step off: the step runs, and a failed row of erw_health says the budget could not be read.
        Session 7202: the key's own usage limit is not this cap. It is known only when the API answers, so the step
        runs, is refused at its first call, and ends as skipped with exit 75 and the line "<step> SKIPPED: the key's
        limit: ... access returns <date>" (warehouse/llm.py, finish): one skipped row of erw_health, never retried.
"""

import argparse
import csv
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
SKIP = 75
TABLE = "erw_health"
EXPECTED = {  # runs a day, as migration 015 schedules them (the weekly jobs on Sundays)
    "latest prices": 96, "hourly network": 23, "daily prices": 1, "energy roundup": 0, "weekly vacuum": 0,
    "chain watch": 96,  # session 91: every 15 minutes, whether or not a chain is marked (migration 022)
}
SHORT_SHARE = 0.5          # session 479: a job with fewer than half its expected runs in a day is "short"
SHORT_ENDS_STREAK = False  # session 479: off until Samuel rules; on, a short day ends the green streak as a missing one does
# Session 176: the daily cap for all scheduled model steps together (docs/methods/api_cost_ledger.md, "The daily cap").
MODEL_CAP_DEFAULT = 1.50  # USD a UTC day; DAILY_MODEL_USD in the environment replaces it (session 206: 1.50, was 1.00)
CAP_MARK = "daily model cap"  # a capped step's reason begins with it: the summary and the same-day email read it
LEDGER = "api_cost_ledger"
# The ledger's step names of the model steps that run on a clock (warehouse/run_daily.sh and roundup.yml). A call of
# any other step (a session's work, the Thesis Builder, the site's own ledger) is not counted and not capped here.
SCHEDULED_MODEL_STEPS = ("news_score", "news_score_shadow", "policy_score", "policy_reads", "deals_extract",
                         "datacenters_extract", "funfact", "digest", "roundup", "analysis_note")


# Session 202: the record of days (site/data/health_days.json) and the green streak.
DAYS_FILE = os.path.join(ROOT, "site", "data", "health_days.json")
DAYS_KEPT = 120          # days kept in the file, the newest
MEMORY = "alerts"        # scripts/alert.py's memory of what it said: rows of erw_health that are no job's
# Session 271, the CARB rule (the owner's ruling of 14 October 2026): a publisher that has not published within a
# connector's limit, or any publisher's lag, is "stale at source": a skip and a yellow row ("stale" in the record of
# days), never a failed step and never a red day. The pattern is warehouse/connectors/iso_prices.py's PUBLISHER_LAG.
STALE_MARK = "stale at source"
PUBLISHER_LAG = re.compile(r"\b\d+ days old \(limit \d+|stale at source", re.I)


def counted(row):
    """Whether a row counts toward the green streak: a step of a scheduled workflow, or of a machine's own daily run
    (its steps are named dm_<step>, warehouse/run_data_machine.sh). A machine's other rows (a session's check, an idle
    declaration) are shown on the page and do not count: they are a session's work, not a job on a clock."""
    wf = str(row.get("workflow") or "")
    if wf == MEMORY:
        return False
    return not wf.startswith("local:") or str(row.get("step") or "").startswith("dm_")


def day_record(rows):
    """One day of the record: every job's counts, and the failures that count."""
    jobs, runs = {}, {}
    for r in rows:
        wf = r["workflow"]
        if wf == MEMORY:
            continue
        j = jobs.setdefault(wf, {"ok": 0, "skipped": 0, "retried": 0, "failed": 0})
        j[r["status"]] = j.get(r["status"], 0) + 1
        if r.get("run_id"):
            runs.setdefault(wf, set()).add(str(r["run_id"]))
    for wf, j in jobs.items():
        j["runs"] = len(runs.get(wf, ())) or sum(j[s] for s in ("ok", "skipped", "retried", "failed"))
    def line(r):
        return {"at": str(r["at"])[:16], "workflow": r["workflow"], "step": r["step"], "reason": " ".join(str(r.get("reason") or "").split())[:200]}
    failures = [line(r) for r in rows if r["status"] == "failed" and counted(r) and not is_stale(r)]
    # session 271: a publisher's lag is a yellow row of its own, never a failure (a row recorded failed before the rule
    # whose reason is a connector's age check is read the same way)
    stale = [line(r) for r in rows if counted(r) and is_stale(r)]
    # a job that runs every day and recorded nothing that day did not run: the day is not green, whatever else passed
    missing = sorted(w for w, n in EXPECTED.items() if n and w not in jobs)
    # session 479: a job that ran, but fewer than SHORT_SHARE of its expected runs (pg_cron's six hours of startup
    # timeouts on 20 and 21 October 2026 left the 15-minute jobs short and the day green); shown, and counted against
    # the streak only when SHORT_ENDS_STREAK is set (Samuel's ruling)
    short = sorted(w for w, n in EXPECTED.items() if n > 1 and w in jobs and jobs[w]["runs"] < SHORT_SHARE * n)
    return {"rows": sum(1 for r in rows if counted(r)), "failed": len(failures), "missing": missing, "short": short,
            "jobs": dict(sorted(jobs.items())), "failures": failures, "stale": stale}


def green_streak(days):
    """(the number of days in a row without a failure, the newest day recorded). Counted back from the newest day in
    the record; 0 when a job failed on it. A day that is missing, or that holds no row, ends the count; so does a day
    on which a job that runs every day (EXPECTED) recorded no run."""
    if not days:
        return 0, None
    newest = max(days)
    n, d = 0, dt.date.fromisoformat(newest)
    while True:
        rec = days.get(d.isoformat())
        if not rec or not rec.get("rows") or rec.get("failed") or rec.get("missing") or (SHORT_ENDS_STREAK and rec.get("short")):
            return n, newest
        n += 1
        d -= dt.timedelta(days=1)


def write_days(by_day, path=None, now=None):
    """Put these days ({day: rows of erw_health}) into the record, keep its newest DAYS_KEPT days, and write it with
    the streak. Returns (path, green days, counted to)."""
    path = path or DAYS_FILE
    try:
        with open(path, encoding="utf-8") as f:
            days = json.load(f).get("days", {})
    except (OSError, ValueError):
        days = {}
    for day, rows in by_day.items():
        if rows:
            days[day] = day_record(rows)
        else:
            days.pop(day, None)  # no row at all: the day is absent from the record, which ends a streak as a failure does
    days = {d: days[d] for d in sorted(days)[-DAYS_KEPT:]}
    n, to = green_streak(days)
    now = now or dt.datetime.now(dt.timezone.utc)
    out = {"about": "Written by warehouse/health.py from the table erw_health: per UTC day, each scheduled job's steps by outcome, and the "
                    "failures that count. green_days is the number of days in a row, back from counted_to, without a failed step.",
           "written": now.strftime("%Y-%m-%dT%H:%MZ"), "green_days": n, "counted_to": to, "days": days}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1, ensure_ascii=True)
        f.write("\n")
    return path, n, to


def env(name):
    v = os.environ.get(name)
    if not v and os.path.exists(os.path.join(ROOT, ".env")):
        try:
            from dotenv import dotenv_values
            v = dotenv_values(os.path.join(ROOT, ".env")).get(name)
        except ImportError:
            v = None
    return (v or "").strip()


def rest():
    u = urllib.parse.urlparse(env("SUPABASE_URL"))
    key = env("SUPABASE_SERVICE_KEY")
    if not u.netloc or not key:
        return None, None
    return f"{u.scheme}://{u.netloc}/rest/v1/{TABLE}", {"apikey": key, "Authorization": f"Bearer {key}", "Content-Type": "application/json"}


def workflow():
    return os.environ.get("GITHUB_WORKFLOW") or f"local:{os.environ.get('COMPUTERNAME') or os.environ.get('HOSTNAME') or 'machine'}"


def record(step, status, reason="", seconds=None, wf=None, post=requests.post):
    """One row of erw_health. A failure to record is a warning, never an error: the job's own log still says it."""
    url, headers = rest()
    row = {"workflow": wf or workflow(), "run_id": os.environ.get("GITHUB_RUN_ID"), "step": step, "status": status,
           "reason": (reason or "")[:500], "seconds": round(seconds, 1) if seconds is not None else None}
    if url is None:
        print(f"::warning::health not recorded (no SUPABASE_URL or SUPABASE_SERVICE_KEY): {row}")
        return False
    try:
        r = post(url, json=row, headers={**headers, "Prefer": "return=minimal"}, timeout=30)
        if r.status_code >= 300:
            print(f"::warning::health not recorded: HTTP {r.status_code} {r.text[:150]}")
            return False
    except requests.RequestException as exc:
        print(f"::warning::health not recorded: {type(exc).__name__}")
        return False
    return True


def output(**kv):
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            for k, v in kv.items():
                f.write(f"{k}={v}\n")


_MARKUP_LINE = re.compile(r"^(<[!/a-zA-Z]|&#\d+;)")
_MARKUP_IN = re.compile(r"<\s*(?:!doctype|html|head|body|title|h1|p|div)\b", re.I)


def _unmarked(line):
    """A line with the words before an HTML page kept and the page itself replaced by a note."""
    m = _MARKUP_IN.search(line)
    if not m:
        return line
    head = line[:m.start()].rstrip(" :('\"")
    return f"{head} (an HTML error page followed; it is in the step's log)" if head else ""


def reason_of(lines, failed):
    """The line that says why: for a failure the last line naming an error, else the last line written."""
    # session 11200 (chain 760, part E): a publisher's HTML error page printed by a step is not why. The hourly network
    # recorded "<P>https&#58;&#47;&#47;errors&#46;edgesuite..." (EIA's error page) twelve times on 26 November: lines of
    # markup are passed over, and the markup a chosen line carries is cut, so the reason says the step's own words
    lines = [_unmarked(ln.strip()) for ln in lines if ln.strip() and not _MARKUP_LINE.match(ln.strip())]
    lines = [ln for ln in lines if ln]
    if failed:
        # session 2864: a library's warning is not why ("Warning: ... will raise an error in the future" was the reason
        # recorded for the merge tests from 31 October to 5 November 2026, not their "FAILED (failures=5, errors=2)")
        hits = [ln for ln in lines if any(w in ln for w in ("FAILED", "Error", "error", "refused", "Traceback"))
                and not ln.startswith(("Warning:", "::warning"))]
        if hits:
            return hits[-1][:400]
    return lines[-1][:400] if lines else ""


def echo(line, out=None):
    """Write a child's line to this process's output; a character its encoding lacks becomes a replacement."""
    out = out or sys.stdout
    try:
        out.write(line)
    except UnicodeEncodeError:
        enc = getattr(out, "encoding", None) or "utf-8"
        out.write(line.encode(enc, "replace").decode(enc))


def attempt(cmd):
    """Run once, streaming the output and keeping its last lines. (exit code, last lines, seconds)."""
    t0 = time.time()
    # session 10000 (chain 701): the child writes UTF-8 (PYTHONIOENCODING), as this reads it; and a line this console's
    # encoding cannot hold is echoed with a replacement, never fatal. On 22 and 26 November 2026 a child's cp1252 byte
    # became U+FFFD here, the echo to a cp1252 console raised, and the live set's load died partway (its pipe closed)
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace",
                         env={**os.environ, "ERW_SKIP_EXIT": str(SKIP), "PYTHONIOENCODING": "utf-8"}, cwd=ROOT)
    tail = []
    for line in p.stdout:
        echo(line)
        tail = (tail + [line.rstrip("\n")])[-60:]
    sys.stdout.flush()
    return p.wait(), tail, time.time() - t0


def stale_reason(lines):
    """Session 271, the CARB rule: "stale at source: <the line>" when a failed step's every error line is a publisher's
    lag (a connector's "<n> days old (limit <m>)", or a line already saying "stale at source"), else None. One error
    line of any other kind and the step's failure stands."""
    lines = [ln.strip() for ln in lines if ln.strip()]
    hits = [ln for ln in lines if any(w in ln for w in ("FAILED", "Error", "error", "refused", "Traceback"))]
    if not hits or not all(PUBLISHER_LAG.search(ln) for ln in hits):
        return None
    last = " ".join(hits[-1].split())
    return last[:400] if STALE_MARK in last.lower() else f"{STALE_MARK}: {last}"[:400]


def is_stale(row):
    """Whether a row of erw_health is a publisher's lag (session 271): a skip whose reason says "stale at source", or a
    failure recorded before the rule whose reason is a connector's age check. Never a failure that counts."""
    why = str(row.get("reason") or "")
    if row.get("status") == "skipped":
        return STALE_MARK in why.lower()
    return row.get("status") == "failed" and bool(PUBLISHER_LAG.search(why))


def run(step, cmd, retries=1, wait=60, strict=False, attempt=attempt, sleep=time.sleep, rec=record):
    """Run a scheduled step; returns its outcome (ok, skipped, retried, failed). See the module's docstring. Session
    271: a failure whose every error line is a publisher's lag is a skip, "stale at source", and is not tried again."""
    code, tail, secs = attempt(cmd)
    first = None
    tries = 0
    lag = stale_reason(tail) if code not in (0, SKIP) else None
    if lag:
        print(f"::notice::{step} skipped: {lag}")
        rec(step, "skipped", lag, secs)
        output(status="skipped")
        return 0, "skipped"
    while code not in (0, SKIP) and tries < retries:
        first = reason_of(tail, True)
        tries += 1
        print(f"::notice::{step}: failed ({first}); one more try in {wait} s")
        sleep(wait)
        code, tail, more = attempt(cmd)
        secs += more
    if code == 0:
        status, why = ("retried", f"failed once, then passed: {first}") if first else ("ok", "")
    elif code == SKIP:
        status, why = "skipped", reason_of(tail, False)
        print(f"::notice::{step} skipped: {why}")
    else:
        status, why = "failed", reason_of(tail, True)
        print(f"::warning title={step} failed{' after a retry' if retries else ''}::{why}")
    rec(step, status, why, secs)
    output(status=status)
    return 1 if (strict and status == "failed") else 0, status


def model_cap():
    """DAILY_MODEL_USD as a number; unset, empty or unreadable gives the default (a value that cannot be read is said)."""
    raw = env("DAILY_MODEL_USD")
    if not raw:
        return MODEL_CAP_DEFAULT
    try:
        v = float(raw)
        if v < 0:
            raise ValueError(raw)
        return v
    except ValueError:
        print(f"::warning::DAILY_MODEL_USD={raw!r} is not a number of dollars; the default USD {MODEL_CAP_DEFAULT:.2f} is used")
        return MODEL_CAP_DEFAULT


def ledger_session():
    """The session name warehouse/llm.py writes for this process: ERW_SESSION, else daily on GitHub and local elsewhere."""
    s = os.environ.get("ERW_SESSION", "").strip()
    return s or ("daily" if os.environ.get("GITHUB_ACTIONS") == "true" else "local")


def ledger_local(day, path=None):
    """{event_id: (step, session, usd)} of the day's rows of the ledger on this machine; an absent file is no rows."""
    path = path or os.path.join(ROOT, "warehouse", "output", LEDGER + ".csv")
    if not os.path.exists(path):
        return {}
    out = {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(ln for ln in f if not ln.startswith("#")):
            if (r.get("ts_utc") or r.get("event_date") or "")[:10] == day:
                out[r["event_id"]] = (r.get("step", ""), r.get("session", ""), float(r.get("usd") or 0))
    return out


def ledger_remote(day, get=requests.get):
    """The same from Supabase's copy (public.events, table_name api_cost_ledger): the rows another runner wrote today
    and the loader carried. No keys or no answer is no rows, with a notice: the local file is then the whole count."""
    u = urllib.parse.urlparse(env("SUPABASE_URL"))
    key = env("SUPABASE_SERVICE_KEY")
    if not u.netloc or not key:
        return {}
    d1 = (dt.date.fromisoformat(day) + dt.timedelta(days=1)).isoformat()
    out, start = {}, 0
    while True:
        r = get(f"{u.scheme}://{u.netloc}/rest/v1/events", timeout=40,
                headers={"apikey": key, "Authorization": f"Bearer {key}", "Range-Unit": "items", "Range": f"{start}-{start + 999}"},
                params={"select": "event_id,extra", "table_name": f"eq.{LEDGER}",
                        "and": f"(event_date.gte.{day}T00:00:00Z,event_date.lt.{d1}T00:00:00Z)"})
        if r.status_code >= 300:
            print(f"::notice::model budget: Supabase's copy of the ledger not read (HTTP {r.status_code}); this machine's file is the count")
            return out
        batch = r.json()
        for row in batch:
            x = row.get("extra") or {}
            out[row["event_id"]] = (x.get("step", ""), x.get("session", ""), float(x.get("usd") or 0))
        if len(batch) < 1000:
            return out
        start += 1000


def model_spend(day, session=None, path=None, get=requests.get):
    """(USD, calls) of the day's scheduled model steps: the union, by event_id, of the ledger on this machine and
    Supabase's copy, for this process's ledger session and the steps of SCHEDULED_MODEL_STEPS."""
    session = session or ledger_session()
    rows = ledger_local(day, path)
    try:
        for k, v in ledger_remote(day, get).items():
            rows.setdefault(k, v)
    except (requests.RequestException, ValueError, KeyError, TypeError) as exc:
        print(f"::notice::model budget: Supabase's copy of the ledger not read ({type(exc).__name__}); this machine's file is the count")
    mine = [usd for step, ses, usd in rows.values() if ses == session and step in SCHEDULED_MODEL_STEPS]
    return sum(mine), len(mine)


def budget(step, day=None, rec=record, spend=model_spend, cap=None, instead=""):
    """Session 176: may a scheduled model step run? (exit code, line). 0: the day's spend is under DAILY_MODEL_USD.
    75: it has reached the cap; the step is not run, and a skipped row of erw_health, a warning and the same-day email
    say so. A budget that cannot be read is exit 0 with a failed row: it never switches a step off by itself."""
    day = day or dt.datetime.now(dt.timezone.utc).date().isoformat()
    cap = model_cap() if cap is None else cap
    try:
        spent, calls = spend(day)
    except Exception as exc:  # an unreadable ledger must not stop the news; it is said, and the step runs
        why = f"the model budget could not be read ({type(exc).__name__}: {str(exc)[:160]}); {step} runs uncapped"
        print(f"::warning title=model budget not read::{why}")
        rec("model budget", "failed", why, 0)
        return 0, why
    if spent >= cap:
        why = (f"{CAP_MARK} reached: USD {spent:.2f} spent today ({day} UTC, {calls} calls of the scheduled model steps) "
               f"of USD {cap:.2f} (DAILY_MODEL_USD); {step} " + (instead or "not run"))
        print(f"::warning title={step} skipped by the daily model cap::{why}")
        rec(step, "skipped", why, 0)
        return SKIP, why
    line = f"model budget: USD {spent:.2f} of {cap:.2f} spent today ({day} UTC, {calls} calls); {step} runs"
    print(line)
    return 0, line


def model_steps_off(step, instead="", rec=record, is_on=None):
    """Session 11802 (chain 790, Samuel's rule of 16 November 2026): while MODEL_STEPS is off in warehouse/config/switches.env
    no scheduled model step runs, whatever the day's spend: a skipped row of erw_health with the reason, as at the cap.
    The reason, or None when the steps may run (the cap then decides)."""
    if is_on is None:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import switches
        is_on = switches.is_on
    if is_on("MODEL_STEPS"):
        return None
    why = ("the model steps are switched off (MODEL_STEPS in warehouse/config/switches.env) until the owner approves an "
           f"amount; {step} " + (instead or "not run"))
    print(f"::notice title={step} switched off::{why}")
    rec(step, "skipped", why, 0)
    return why


def dedupe(workflow_file, minutes, rec=record, get=requests.get, dispatch_minutes=5):
    """skip=1 for a duplicate start (see the module's docstring). Only runs that are running, queued or succeeded count."""
    me = os.environ.get("GITHUB_RUN_ID")
    mine = os.environ.get("GITHUB_EVENT_NAME", "workflow_dispatch")
    repo, token = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GITHUB_TOKEN") or env("GH_TOKEN")
    if not (me and repo and token):
        output(skip=0)
        return False
    window = minutes if mine == "schedule" else dispatch_minutes
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=window)).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        r = get(f"https://api.github.com/repos/{repo}/actions/workflows/{workflow_file}/runs",
                params={"created": f">={since}", "per_page": 50}, headers={"Authorization": f"Bearer {token}"}, timeout=30)
        runs = r.json().get("workflow_runs", []) if r.status_code == 200 else []
    except (requests.RequestException, ValueError):
        runs = []
    others = [x for x in runs if str(x["id"]) != str(me) and int(x["id"]) < int(me) and x.get("event") == "workflow_dispatch"
              and (x["status"] in ("in_progress", "queued") or x.get("conclusion") == "success")]
    if others:  # a run that was itself skipped as a duplicate did nothing, so it does not count
        others = [x for x in others if str(x["id"]) not in skipped_starts([str(x["id"]) for x in others], get)]
    if others:
        o = others[0]
        why = f"another run of {workflow_file} started at {o['created_at']} ({o['event']}, {o['status']}): this one is a duplicate"
        print(f"::notice::skipped: {why}")
        rec("start", "skipped", why, 0)
        output(skip=1)
        return True
    output(skip=0)
    return False


def skipped_starts(run_ids, get=requests.get):
    """The run ids among these whose start erw_health records as skipped (a duplicate that did nothing)."""
    url, headers = rest()
    if url is None or not run_ids:
        return set()
    try:
        r = get(url, headers=headers, params={"select": "run_id", "step": "eq.start", "status": "eq.skipped",
                                              "run_id": f"in.({','.join(run_ids)})"}, timeout=30)
        rows = r.json() if r.status_code == 200 else []
        return {str(x.get("run_id")) for x in rows if isinstance(x, dict)} if isinstance(rows, list) else set()
    except (requests.RequestException, ValueError):
        return set()


def fetch(day, get=requests.get):
    url, headers = rest()
    d0 = dt.datetime.fromisoformat(day).replace(tzinfo=dt.timezone.utc)
    d1 = d0 + dt.timedelta(days=1)
    rows, start = [], 0
    while True:
        r = get(url, headers={**headers, "Range-Unit": "items", "Range": f"{start}-{start + 999}"}, timeout=60,
                params={"select": "at,workflow,run_id,step,status,reason", "and": f"(at.gte.{d0.isoformat()},at.lt.{d1.isoformat()})", "order": "at"})
        r.raise_for_status()
        batch = r.json()
        rows += batch
        if len(batch) < 1000:
            return rows
        start += 1000


def whole_day_failures(rows):
    """Session 2864: {workflow: the first step} for each workflow every one of whose runs that day failed at its first
    recorded step (the daily run stopped at "merge tests" from 31 October to 5 November 2026, and the summary counted
    two failed steps among 658, which read as a quiet day). A run is a run_id; rows without one are a machine's own."""
    runs = {}
    for r in rows:
        if r.get("run_id") and r.get("workflow") != MEMORY:
            runs.setdefault((r["workflow"], str(r["run_id"])), []).append(r)
    first = {}
    for (wf, _), rs in runs.items():
        first.setdefault(wf, []).append(min(rs, key=lambda r: str(r["at"])))
    return {wf: fs[0]["step"] for wf, fs in sorted(first.items())
            if all(f["status"] == "failed" and not is_stale(f) for f in fs) and all(f["step"] == fs[0]["step"] for f in fs)}


# Session 2864: how old a scheduled job's last success may be before the summary's first line names it: the daily run's
# commit on main ("Daily prices <day>: ..."), the Roundup's ("Energy Roundup <week>"), in days; the hourly network
# commits nothing, so its last ok row of erw_health. (workflow, where it is read, the commit's first words, days allowed)
# Session 3754 (chain 211): the 15-minute latest prices (it commits nothing either: its last ok row, within 1 hour) and
# the health summary's own commit on main ("Health summary <day>", within 1 day). From 7 to 11 November 2026 every
# summary was refused at the push guard and sat on wip/red-health-*, and no line said that the summary itself was stale.
STALE_RULES = (("daily prices", "commit", "Daily prices ", 1.0), ("energy roundup", "commit", "Energy Roundup ", 8.0),
               ("hourly network", "health", None, 3 / 24), ("latest prices", "health", None, 1 / 24),
               ("health summary", "commit", "Health summary ", 1.0))
STALE_LOOKBACK_DAYS = 30
REPO = "SamuelEnrique/erw"


def main_commits(since, run=subprocess.run, get=requests.get):
    """[(commit time UTC, subject)] of main since a time: git's own log when this checkout holds main's history, else
    GitHub's API (the runner's checkout is shallow)."""
    try:
        shallow = run(["git", "rev-parse", "--is-shallow-repository"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        if shallow == "false":
            for ref in ("origin/main", "main"):
                p = run(["git", "log", ref, f"--since={since.isoformat()}", "--format=%cI%x09%s"], cwd=ROOT, capture_output=True, text=True)
                if p.returncode == 0 and p.stdout.strip():
                    return [(dt.datetime.fromisoformat(a).astimezone(dt.timezone.utc), b) for a, b in
                            (ln.split("\t", 1) for ln in p.stdout.splitlines() if "\t" in ln)]
    except OSError:
        pass
    tok = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or env("GH_TOKEN")
    headers = {"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {tok}"} if tok else {})}
    out = []
    for page in range(1, 6):
        r = get(f"https://api.github.com/repos/{os.environ.get('GITHUB_REPOSITORY') or REPO}/commits", headers=headers, timeout=60,
                params={"sha": "main", "since": since.strftime("%Y-%m-%dT%H:%M:%SZ"), "per_page": 100, "page": page})
        r.raise_for_status()
        batch = r.json()
        out += [(dt.datetime.fromisoformat(c["commit"]["committer"]["date"].replace("Z", "+00:00")), c["commit"]["message"].split("\n", 1)[0])
                for c in batch]
        if len(batch) < 100:
            break
    return out


def last_ok(wf, get=requests.get):
    """The time of a workflow's newest ok row of erw_health, or None."""
    url, headers = rest()
    if not url:
        raise RuntimeError("SUPABASE_URL or SUPABASE_SERVICE_KEY is not set")
    r = get(url, headers=headers, timeout=60, params={"select": "at", "workflow": f"eq.{wf}", "status": "eq.ok", "order": "at.desc", "limit": 1})
    r.raise_for_status()
    rows = r.json()
    return dt.datetime.fromisoformat(str(rows[0]["at"]).replace("Z", "+00:00")) if rows else None


def stale_on_main(now=None, commits=None, oks=None):
    """What the line "Stale on main" names: [(workflow, what was read, its time or None, days since, days allowed)] for
    each rule above whose last success is older than it allows. commits and oks are given by a test; else read."""
    now = now or dt.datetime.now(dt.timezone.utc)
    since = now - dt.timedelta(days=STALE_LOOKBACK_DAYS)
    out, cs = [], commits
    for wf, where, prefix, allowed in STALE_RULES:
        if where == "commit":
            cs = main_commits(since) if cs is None else cs
            hits = [t for t, subj in cs if subj.startswith(prefix)]
            at, what = (max(hits) if hits else None), f"its last commit on main, '{prefix.strip()} ...'"
        else:
            at, what = (last_ok(wf) if oks is None else oks.get(wf)), "its last ok step in erw_health"
        age = (now - at).total_seconds() / 86400 if at else None
        if age is None or age > allowed:
            out.append((wf, what, at, age, allowed))
    return out


def stale_line(stale):
    """The summary's first line, from stale_on_main's list or the words of the error that kept it from being read."""
    if isinstance(stale, str):
        return f"**Stale on main:** not read ({stale})."
    if not stale:
        return ("**Stale on main:** none (the daily run's commit within 1 day, the Roundup's within 8 days, the hourly "
                "network's last ok step within 3 hours, the latest prices' within 1 hour, the health summary's commit "
                "within 1 day).")

    def one(wf, what, at, age, allowed):
        hours = round(allowed * 24, 6)
        lim = f"{allowed:g} day{'s' if allowed != 1 else ''}" if allowed >= 1 else f"{hours:g} hour{'s' if hours != 1 else ''}"
        if at is None:
            return f"{wf}, none in {STALE_LOOKBACK_DAYS} days ({what}; allowed {lim})"
        # session 2884: a job allowed hours, not days, is said in hours ("0.2 days" read as nothing on 6 November)
        since = f"{age:.1f} days" if allowed >= 1 else f"{age * 24:.1f} hours"
        return f"{wf}, {since} ({what}, {at.strftime('%Y-%m-%d %H:%M')} UTC; allowed {lim})"
    return "**Stale on main:** " + "; ".join(one(*x) for x in stale) + "."


def render(day, rows, stale=None):
    """The day's summary, Markdown. stale: stale_on_main's list (or an error's words) for the first line; None leaves the
    line out."""
    weekday = dt.date.fromisoformat(day).weekday()
    expected = dict(EXPECTED, **({"energy roundup": 1, "weekly vacuum": 1} if weekday == 6 else {}))
    by = {}
    for r in rows:
        by.setdefault(r["workflow"], []).append(r)
    fails = [r for r in rows if r["status"] == "failed" and not is_stale(r)]
    whole = whole_day_failures(rows)
    total = f"**{len(fails)} failure{'s' if len(fails) != 1 else ''}** over {len(rows)} recorded steps."
    if whole:  # session 2864: a job whose every run stopped at its first step failed for the day, whatever the count
        total += (f" **{len(whole)} job{'s' if len(whole) != 1 else ''} failed for the whole day**, every run stopped at its first step: "
                  + "; ".join(f"{wf} ({step})" for wf, step in whole.items()) + ".")
    lines = [f"# Health of the scheduled jobs, {day} (UTC)", ""] + ([stale_line(stale), ""] if stale is not None else []) + [
             "Written by `warehouse/health.py summary` from the Supabase table erw_health (session 61). A skip is a run that should not have "
             "done anything (the data lock held, the day's work done, nothing new at the source, a duplicate start); a retry failed once "
             "and then passed; a failure failed twice. No job fails on GitHub for any of these, so this file is where they are read.", "",
             total, "",
             "| Workflow | Runs started | Expected | ok | skipped | retried | failed |", "|---|---|---|---|---|---|---|"]
    names = sorted(set(by) | {k for k, v in expected.items() if v})
    flags = []
    for w in names:
        rs = by.get(w, [])
        runs = len({r["run_id"] for r in rs if r.get("run_id")}) or len(rs)
        c = {s: sum(1 for r in rs if r["status"] == s) for s in ("ok", "skipped", "retried", "failed")}
        exp = expected.get(w)
        lines.append(f"| {w} | {runs} | {exp if exp is not None else ''} | {c['ok']} | {c['skipped']} | {c['retried']} | {c['failed']} |")
        if exp and runs < exp / 2:
            flags.append(f"- **{w}**: {runs} runs against {exp} expected: the schedule may have stopped (migration 015, "
                         "`python warehouse/supabase/scheduler.py --status`).")
    if flags:
        lines += ["", "## Fewer runs than scheduled", ""] + flags
    for status, title in (("failed", "Failures (failed twice)"), ("retried", "Retries (failed once, then passed)")):
        sel = [r for r in rows if r["status"] == status and not is_stale(r)]
        if sel:
            lines += ["", f"## {title}", ""]
            lines += [f"- {r['at'][11:16]} UTC, {r['workflow']}, {r['step']} (run {r.get('run_id') or 'local'}): {r.get('reason') or ''}" for r in sel]
    stale = [r for r in rows if is_stale(r)]
    if stale:  # session 271, the CARB rule: a publisher's lag, a yellow row, never a failure
        lines += ["", "## Stale at source (the publisher has not published; not a failure)", ""]
        lines += [f"- {r['at'][11:16]} UTC, {r['workflow']}, {r['step']}: {r.get('reason') or ''}" for r in stale]
    sk = {}
    for r in rows:
        if r["status"] == "skipped" and not is_stale(r):
            k = (r["workflow"], r["step"], (r.get("reason") or "")[:160])
            sk[k] = sk.get(k, 0) + 1
    if sk:
        lines += ["", "## Skips, by reason", ""]
        lines += [f"- {w}, {s}: {n} x {why}" for (w, s, why), n in sorted(sk.items(), key=lambda kv: -kv[1])]
    lines += emails_sent(rows)
    return "\n".join(lines) + "\n"


EMAIL_KINDS = ("ready", "daily red")   # scripts/alert.py deliver(): the only kinds it sends (the email rule, session 243)


def emails_sent(rows):
    """Session 3717: the day's emails, from the alerts' memory (rows of workflow "alerts" whose step is a kind
    deliver() sends: one row a sent email), and the memory's other rows, recorded and not emailed (the morning summary,
    the failures a daily red named). So the one-email rule can be checked from this file alone: until then the table
    above counted the memory's rows without their kinds, and a reader had to ask erw_health which were emails."""
    mem = [r for r in rows if r.get("workflow") == MEMORY]
    sent = [r for r in mem if r.get("step") in EMAIL_KINDS]
    other = {}
    for r in mem:
        if r.get("step") not in EMAIL_KINDS:
            other[r.get("step")] = other.get(r.get("step"), 0) + 1
    out = ["", "## Emails the chain watch sent", ""]
    out += [f"- {str(r['at'])[11:16]} UTC, {r['step']}: {r.get('reason') or ''}" for r in sent] or ["- none"]
    if other:
        out += ["", "Recorded, not emailed: " + "; ".join(f"{k} {n}" for k, n in sorted(other.items())) + "."]
    return out


ROOT_CAUSES = "## Root causes"  # session 377: a person's or a session's section of a day's file, kept when it is rewritten


def kept_causes(path):
    """The "## Root causes" section of the day's file already there (to the next "## " heading or the end), or ""."""
    if not os.path.exists(path):
        return ""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    i = text.find("\n" + ROOT_CAUSES + "\n")
    if i < 0:
        return ""
    j = text.find("\n## ", i + 1)
    return text[i + 1:j + 1 if j >= 0 else len(text)].rstrip("\n") + "\n"


def summary(day, out_dir=None, rows=None, stale=None):
    rows = fetch(day) if rows is None else rows
    out_dir = out_dir or os.path.join(ROOT, "queue", "summary")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{day}-health.md")
    causes = kept_causes(path)
    own = out_dir == os.path.join(ROOT, "queue", "summary")
    if stale is None and own:  # session 2864: the first line, the jobs whose last success is older than allowed
        try:
            stale = stale_on_main()
        except Exception as exc:
            stale = f"{type(exc).__name__}: {str(exc)[:160]}"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(render(day, rows, stale) + ("\n" + causes if causes else ""))
    if out_dir == os.path.join(ROOT, "queue", "summary"):  # the repository's own summary: the record of days follows it
        try:
            write_days({day: rows})
        except Exception as exc:  # the summary is written whatever happens to the record
            print(f"::warning::site/data/health_days.json not written: {type(exc).__name__}: {str(exc)[:160]}")
    return path, rows


def alert_line(day, rows, run_id=None, workflow=None):
    """(subject, line) for the steps recorded as failed among `rows` (of one run when run_id is given), or None when
    none failed. The line names each step and the start of its reason, and stays within 300 characters."""
    mine = [r for r in rows if (not run_id or str(r.get("run_id") or "") == str(run_id)) and (not workflow or r["workflow"] == workflow)]
    fails = [r for r in mine if r["status"] == "failed"]
    # session 176: the steps the daily model cap skipped are told the same day too, after any failure
    capped = [r for r in mine if r["status"] == "skipped" and (r.get("reason") or "").startswith(CAP_MARK)]
    if capped:
        steps = ", ".join(dict.fromkeys(r["step"] for r in capped))
        m = [x for x in (r.get("reason") or "" for r in capped)][0]
        said = m[len(CAP_MARK):].split(";")[0].strip()  # "reached: USD 1.10 spent today (...) of USD 1.00 (DAILY_MODEL_USD)"
        plain = [r["step"] for r in capped if not (r.get("reason") or "").rstrip().endswith("not run")]  # written without the model
        tail = (f"The {CAP_MARK} {said}: {len(capped)} model step{'s' if len(capped) != 1 else ''} not run ({steps})"
                + (f"; written without the model: {', '.join(dict.fromkeys(plain))}" if plain else "") + ".")
        if not fails:
            return f"ERW: the daily model cap skipped {len(capped)} step{'s' if len(capped) != 1 else ''}", tail[:300]
        subject, line = alert_line(day, [r for r in mine if r not in capped], run_id, workflow)
        return subject + f", the model cap skipped {len(capped)}", (line[:150] + " " + tail)[:300]
    if not fails:
        return None
    what = sorted({r["workflow"] for r in fails})
    head = (f"{len(fails)} step{'s' if len(fails) != 1 else ''} of {', '.join(what)} failed on {day} UTC"
            + (f" (run {run_id})" if run_id else "") + ": ")
    room = max(40, (300 - len(head)) // len(fails) - 4)
    parts = [" ".join(f"{r['step']}: {(r.get('reason') or 'no reason recorded')}".split())[:room] for r in fails]
    return f"ERW: {len(fails)} scheduled step{'s' if len(fails) != 1 else ''} failed", (head + "; ".join(parts))[:300]


def alert(day, run_id=None, dry_run=False, rows=None, send=None):
    """Sends the line when a step failed. Returns the number of failed steps told of (0: nothing sent)."""
    rows = fetch(day) if rows is None else rows
    got = alert_line(day, rows, run_id)
    if got is None:
        print(f"health alert: no failed step recorded{' for run ' + str(run_id) if run_id else ''} on {day}; nothing sent")
        return 0
    subject, line = got
    # Session 243, the email rule (the owner's ruling of 12 October 2026): the line is printed into the run's log and
    # is not emailed. The failed steps are rows of erw_health already; scripts/alert.py failures sends the one email a
    # day for a red daily run. `send` is kept for a caller that hands one in; nothing in the repository does.
    if send is not None:
        send(subject, line, dry_run)
    print(f"health alert: recorded, not emailed (the email rule, session 243): {line}")
    return line.count(";") + 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW scheduled-job health (session 61)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--step", required=True)
    r.add_argument("--retries", type=int, default=1)
    r.add_argument("--wait", type=int, default=60)
    r.add_argument("--strict", action="store_true", help="exit 1 on a failure (a person's run)")
    rc = sub.add_parser("record")
    rc.add_argument("--step", required=True)
    rc.add_argument("--status", required=True, choices=["ok", "skipped", "retried", "failed"])
    rc.add_argument("--reason", default="")
    d = sub.add_parser("dedupe")
    d.add_argument("--workflow-file", required=True)
    d.add_argument("--minutes", type=int, default=10)
    s = sub.add_parser("summary")
    s.add_argument("--day", default="yesterday")
    s.add_argument("--out")
    dy = sub.add_parser("days")  # session 202
    dy.add_argument("--from", dest="first", required=True)
    dy.add_argument("--to", dest="last", required=True)
    dy.add_argument("--out", help="the file to write (default site/data/health_days.json)")
    al = sub.add_parser("alert")
    al.add_argument("--day", default="today")
    al.add_argument("--run-id", default="")
    al.add_argument("--dry-run", action="store_true")
    b = sub.add_parser("budget")  # session 176
    b.add_argument("--step", required=True)
    b.add_argument("--day", default="today")
    b.add_argument("--instead", default="", help="what the caller does at the cap in place of the step, for the row's "
                   "reason (the digest: 'written without the model-written parts'); default 'not run'")
    a, rest_ = ap.parse_known_args(argv)
    if a.cmd == "budget":
        if model_steps_off(a.step, a.instead):   # session 11802 (chain 790): before the day's spend is read
            return SKIP
        code, _ = budget(a.step, None if a.day == "today" else a.day, instead=a.instead)
        return code
    if a.cmd == "alert":  # session 119: never raises: an alert that cannot be sent must not fail the job it reports on
        try:
            day = a.day if a.day != "today" else dt.datetime.now(dt.timezone.utc).date().isoformat()
            alert(day, a.run_id or None, a.dry_run)
        except Exception as exc:
            print(f"health alert: not sent: {type(exc).__name__}: {str(exc)[:200]}")
        return 0
    if a.cmd == "run":
        cmd = rest_[1:] if rest_[:1] == ["--"] else rest_
        if not cmd:
            raise SystemExit("run: the command after --")
        code, _ = run(a.step, cmd, a.retries, a.wait, a.strict)
        return code
    if a.cmd == "record":
        record(a.step, a.status, a.reason)
        return 0
    if a.cmd == "dedupe":
        dedupe(a.workflow_file, a.minutes)
        return 0
    if a.cmd == "days":
        d, last, by_day = dt.date.fromisoformat(a.first), dt.date.fromisoformat(a.last), {}
        while d <= last:
            by_day[d.isoformat()] = fetch(d.isoformat())
            d += dt.timedelta(days=1)
        path, n, to = write_days(by_day, a.out)
        print(f"{os.path.relpath(path, ROOT)}: {len(by_day)} days written; green for {n} day{'s' if n != 1 else ''}, counted to {to}")
        return 0
    if a.cmd == "summary":
        day = a.day if a.day != "yesterday" else (dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=1)).isoformat()
        path, rows = summary(day, a.out)
        print(f"{os.path.relpath(path, ROOT)}: {len(rows)} steps recorded")
        return 0


if __name__ == "__main__":
    sys.exit(main())
