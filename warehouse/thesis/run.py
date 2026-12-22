#!/usr/bin/env python3
"""Thesis Builder as a tool of the site (session 135): one run, from a niche to the report /thesis draws.

Energy Research Warehouse (ERW), platform tool 27. warehouse/thesis/build.py (session 25) writes a workbook from the
command line. This module is the server side of the page /thesis: a person types a niche there, a row is queued in
the internal table public.thesis_runs (migration 024), and this runs it and writes the report back into that row.
Runs and their results stay in that table: nothing is merged into energy_companies or any public table, nothing goes
to Redivis, and no file under site/ or docs/ is written.

    python warehouse/thesis/run.py --run-id <id>            # the workflow: one queued run
    python warehouse/thesis/run.py --queue                  # every queued run, oldest first
    python warehouse/thesis/run.py --niche "..." [--stage ...] [--geography ...] --store      # a run started here
    python warehouse/thesis/run.py --niche "..." --landscape-from <state.json> --store        # the landscape stage again
                                                                                               # on a saved run's trends
    python warehouse/thesis/run.py --niche "..." --landscape-from bucket:<name> --store       # session 158: the same, from
                                                                                               # a state kept in the private
                                                                                               # bucket (the runner holds no
                                                                                               # file of an earlier run)

The order of work (the full method is internal: docs/methods/thesis_builder.md; what a reader may know is in
docs/methods/thesis.md):

  1. Research the niche's scope, definitions and trends (web search and the warehouse's read-only tools).
  2. Write the scope and exactly five trends as data; each trend names its own search phrases.
  3. The company landscape, from three kinds of source:
       a. the warehouse: energy_companies and energy_deals, rows matching the niche's own words (no model);
       b. web search by a STATED QUERY PLAN: fixed niche-level queries and two queries per trend, built here in code
          from the niche and the trends' phrases, run once each, in order. The plan is saved with the run's state;
       c. the PitchBook stage: a request this run writes for the user's own Claude connector (the ERW cannot sign in
          to PitchBook). Its answer arrives later and is kept beside the report, every figure labeled PitchBook's.
  4. Every organisation found is a row of the deal funnel. The SELECTION RULE is code, not the model's opinion:
       found -> a private company -> fits the stage and geography asked for -> tied to at least one of the five
       trends by a fetched source that the row cites -> on the landscape -> on the pipeline map when its
       confidence is 60 or more (at most ten, most trends served first).
     A row states the stage it reached and why it stopped.
     Session 142: "tied to a trend" is no longer the model's opinion. It is decided by warehouse/thesis/tie.py from
     saved evidence: a fixed order of evidence (the warehouse's tables, then the text of the sources fetched, then
     sentences reported from the web), a scoring a person can redo by hand, and a fixed tie-break. The evidence of a
     niche is kept in a store (--evidence-dir) that every later run of the niche reads, and each run's state records
     what changed since the run before (state["tie"]). None of it is sent to a reader.
  5. Capital, incumbents, risks, policy (the warehouse's policy_actions, as build.py does).
  6. Every number is checked against the fetched passages its row cites (build.check_numbers): one that is not
     there is not written.

Costs: every model call is logged (api_cost_ledger, step thesis). A run stops at --max-usd; --spent-file and
--session-cap hold several runs under one ceiling.
"""

import argparse
import datetime as dt
import json
import os
import re
import secrets
import signal
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)


def _load(name, path):
    """A neighbouring module by its path, under a name of its own: "build" and "run" are names other folders use too."""
    import importlib.util
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


tb = _load("erw_thesis_build", os.path.join(HERE, "build.py"))      # also puts the warehouse's folders on the path
tie = _load("erw_thesis_tie", os.path.join(HERE, "tie.py"))         # session 142: the tie of a company to a trend, in code
pg = _load("erw_thesis_pages", os.path.join(HERE, "pages.py"))      # session 147: the pages a run cites, fetched in code
es = _load("erw_thesis_store", os.path.join(HERE, "store.py"))      # session 147: where the evidence store is kept
pv = _load("erw_thesis_providers", os.path.join(HERE, "providers.py"))   # session 150: the data providers of the fetch stage
sr = _load("erw_thesis_series", os.path.join(HERE, "series.py"))     # session 169: the real series a trend is drawn with
ev = _load("erw_thesis_events", os.path.join(HERE, "events.py"))     # chain 845: the year's events, found before the writer
ft = _load("erw_thesis_fit", os.path.join(HERE, "fit.py"))          # chain 905: the niche's own series, checked before the writer
el = _load("erw_thesis_empty_lines", os.path.join(HERE, "empty_lines.py"))   # chain 950: the lines that say nothing, taken out in code
lr = _load("erw_thesis_last_read", os.path.join(HERE, "last_read.py"))   # chain 975: the finished report beside its own pages
mn = _load("erw_thesis_money", os.path.join(HERE, "money.py"))      # chain 950: the rule for the money section (mend 5 of the diagnosis of 17 December)
import iso_prices as ip  # noqa: E402
st_ = _load("erw_thesis_store_run", os.path.join(HERE, "store_run.py"))      # chain 975: the niche's checked store in a run
sy_ = _load("erw_thesis_store_year", os.path.join(HERE, "store_year.py"))

TABLE_DIR = None                # --in-dir: read the warehouse's tables from another folder (a working copy has few of them)


class Refused(RuntimeError):
    """Chain 905: the fit check refused the niche before any call was paid for (warehouse/thesis/fit.py). Its text is the
    refusal a reader is given: the niche by name, its question, and what the warehouse holds nearest."""

FORMAT = pv.PITCHBOOK.format     # "erw-pitchbook-1": the request a run writes is PitchBook's, as before session 150
RUN_USD = 1.0                   # one run's hard stop unless --max-usd says less (session 169: the owner lowered it from 2.00)
DAY_USD = 8.0                   # the tool's spend in a UTC day, counted from thesis_runs, for runs the page starts
PIPELINE_MIN, PIPELINE_MAX = 60, 10
STATE_DIR = os.path.join(ip.OUT_DIR, "thesis_state")
STOP = {"the", "and", "for", "with", "from", "that", "this", "into", "their", "new", "not", "general", "only", "based", "using",
        "technologies", "technology", "companies", "company", "startups", "startup", "market", "markets", "energy", "power"}
RULE = "A company is on this map when it is a private company that fits the stage and geography asked for and a fetched source ties it to at least one of the five trends."
VENDOR_MARK = "vendor page"      # session 158: shown beside a "Why it is here" sentence that comes from a data vendor's public page
VENDOR_NOTE = "This sentence is from a public page of a data vendor ({vendor}), not from the company or the press."
# Session 160: shown beside a "Why it is here" sentence read from a page's last good text, kept because the page did
# not give its text when it was asked again. The mark is the day the text was retrieved; the hover says why.
KEPT_MARK = "retrieved {day}"
KEPT_NOTE = "This sentence is from the page as it was read on {day}. The page did not give its text when it was asked again on {again}."
MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")


def day_words(day):
    """A day (YYYY-MM-DD) as a reader sees it: 7 October 2026. A value that is not a day is returned as it is."""
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", str(day or "")[:10])
    return f"{int(m.group(3))} {MONTHS[int(m.group(2)) - 1]} {m.group(1)}" if m and 1 <= int(m.group(2)) <= 12 else str(day or "")
NOTE = {
    "not_disclosed": "No fetched source gives this.",
    "not_confirmed": "A figure was offered but does not appear in a fetched source, so it is not shown.",
    "tam": "No fetched source sizes this company's market.",
    "access": "Asked of PitchBook: the company's lead investors, the usual route to its founders. Shown when the PitchBook answer is submitted.",
}

S, IDS, obj = tb.S_STR, tb.S_IDS, tb.obj
INT = {"type": "integer"}
BOOL = {"type": "boolean"}
SCHEMA_A = obj({
    "scope": obj({"definition": S, "definition_sources": IDS,
                  "value_chain": {"type": "array", "items": obj({"stage": S, "what_happens": S, "sources": IDS})},
                  "excluded": {"type": "array", "items": obj({"niche": S, "why_excluded": S})},
                  "definitions": {"type": "array", "items": obj({"term": S, "meaning": S, "sources": IDS})}}),
    "trends": {"type": "array", "items": obj({
        "title": S, "fact": S, "table": tb.TABLE, "chart": tb.CHART, "unit": S,
        "search_phrases": {"type": "array", "items": S}, "sources": IDS})},
    "market_size": obj({"value": S, "what_it_measures": S, "sources": IDS}),
})
SCHEMA_L = obj({
    "fact": S, "fact_sources": IDS,
    "organisations": {"type": "array", "items": obj({
        "name": S, "website": S, "description": S,
        "kind": {"type": "string", "enum": ["private company", "public company", "subsidiary of a public company", "acquired",
                                            "university or national laboratory", "government or nonprofit", "investor", "other"]},
        "country": S, "location": S, "founders": S, "stage": S, "raised": S, "signal": S,
        "fits_stage": {"type": "string", "enum": ["yes", "no", "not stated"]},
        "trends": {"type": "array", "items": INT}, "trend_reason": S,
        "tam": S, "sources": IDS, "found_by": {"type": "array", "items": S},
        "independent_sources": INT, "latest_source_year": S, "stage_primary": BOOL, "raised_primary": BOOL,
        "evidence": {"type": "array", "items": obj({"quote": S, "source": S})}})},
})


# ---------------------------------------------------------------------------------------------
# the plan and the warehouse's own candidates (no model)
# ---------------------------------------------------------------------------------------------

def head_of(niche):
    """The niche's own name: the words before its first comma, colon or bracket."""
    return re.split(r"[,:;(]", niche, maxsplit=1)[0].strip()


# Session 169: the short words of the domain. words_of kept only words of four letters or more, so "oil" and "gas" (and
# "EV", "AI", "LNG") were never looked for: a niche named with them matched on its other words alone. A short word is
# kept when it is one of these and stands as a whole word; every longer word is read exactly as before.
SHORT = tb.SHORT
_WORD = re.compile(r"[a-z][a-z-]{3,}|(?<![a-z0-9-])(?:" + "|".join(SHORT) + r")(?![a-z0-9-])")


def words_of(text):
    return [w for w in _WORD.findall(text.lower()) if w not in STOP]


def has_word(text, w):
    """Is the word in the (lower case) text? A long word anywhere, as before; a short domain word only as a whole
    word ("oil" is not in "soil", "ev" is not in "development")."""
    return tb.short_in(text, w) if w in SHORT else w in text


def query_plan(niche, geography, trends):
    """The stated query plan: six niche-level queries and two per trend. [(id, query, what it is for)]."""
    head = head_of(niche)
    geo = f" {geography}" if geography else ""
    year = dt.date.today().year
    plan = [
        (f"{head} startups{geo}", "the niche by name"),
        (f"{head} startup funding round {year - 1} OR {year}", "recent rounds"),
        (f"{head} seed OR \"Series A\" company{geo}", "early-stage companies"),
        (f"{head} DOE OR ARPA-E OR SBIR OR NSF award company", "federal awards"),
        (f"{head} accelerator OR incubator cohort startup", "accelerators and incubators"),
        (f"{head} university OR national laboratory spinout company", "spinouts"),
    ]
    for i, t in enumerate(trends, 1):
        phrases = [p.strip() for p in (t.get("search_phrases") or []) if p.strip()][:2] or [t["title"]]
        plan.append((f"{phrases[0]} startup{geo}", f"trend {i}"))
        plan.append((f"{phrases[-1] if len(phrases) > 1 else phrases[0]} company raises funding", f"trend {i}"))
    return [(f"Q{n}", q, why) for n, (q, why) in enumerate(plan, 1)]


def read_table(name):
    import pandas as pd
    path = os.path.join(TABLE_DIR or ip.OUT_DIR, name + ".csv")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        skip = sum(1 for ln in f if ln.startswith("#"))
    return pd.read_csv(path, skiprows=skip, dtype=str, keep_default_na=False)


def warehouse_candidates(niche, r, log, cap=40):
    """Rows of energy_companies and energy_deals that carry the niche's own words: the longest word of its name must
    be there, and a row with more of the name's words comes first. Each becomes a numbered ERW source the model may cite."""
    head = words_of(head_of(niche))
    if not head:
        return []
    anchor = max(head, key=len)
    out = []
    comp = read_table("energy_companies")
    if comp is not None:
        for x in comp.to_dict("records"):
            text = f"{x.get('description', '')} {x.get('niche_tags', '')} {x.get('sector', '')} {x.get('name', '')}".lower()
            if has_word(text, anchor):
                out.append((sum(has_word(text, w) for w in head), "energy_companies",
                            {k: x.get(k, "") for k in ("name", "description", "niche_tags", "stage", "raised", "location", "founders", "website", "source_url")}))
    deals = read_table("energy_deals")
    if deals is not None:
        for x in deals.to_dict("records"):
            text = f"{x.get('technology', '')} {x.get('asset', '')} {x.get('parties', '')} {x.get('deal_type', '')}".lower()
            if has_word(text, anchor):
                out.append((sum(has_word(text, w) for w in head), "energy_deals",
                            {k: x.get(k, "") for k in ("event_id", "event_date", "deal_type", "parties", "asset", "technology", "state", "country", "dollars", "status", "source", "source_url")}))
    out.sort(key=lambda t: -t[0])
    rows = []
    for _, table, row in out[:cap]:
        eid = f"E{len(r.erw) + 1}"
        r.erw.append({"id": eid, "tool": "query", "args": {"table": table}, "result": row, "error": False})
        rows.append((eid, table, row))
    log(f"  warehouse candidates: {len(rows)} rows carrying {anchor!r} (energy_companies and energy_deals), of {len(out)} matching")
    return rows


# ---------------------------------------------------------------------------------------------
# the selection rule (code)
# ---------------------------------------------------------------------------------------------

STAGES = [("found", "Found"), ("private", "A private company"), ("fits", "Fits the stage and geography asked for"),
          ("trend", "Tied to a trend: on the landscape"), ("pipeline", "On the pipeline map")]
US = {"us", "usa", "u.s.", "u.s.a.", "united states", "united states of america", "america"}
US_STATES = ["alabama", "alaska", "arizona", "arkansas", "california", "colorado", "connecticut", "delaware", "florida", "georgia", "hawaii",
             "idaho", "illinois", "indiana", "iowa", "kansas", "kentucky", "louisiana", "maine", "maryland", "massachusetts", "michigan",
             "minnesota", "mississippi", "missouri", "montana", "nebraska", "nevada", "new hampshire", "new jersey", "new mexico", "new york",
             "north carolina", "north dakota", "ohio", "oklahoma", "oregon", "pennsylvania", "rhode island", "south carolina", "south dakota",
             "tennessee", "texas", "utah", "vermont", "virginia", "washington", "west virginia", "wisconsin", "wyoming", "district of columbia"]


def geo_fits(asked, country, location):
    """True, False or None (the sources do not say) for a company against the geography asked for."""
    a = (asked or "").strip().lower()
    if not a:
        return True
    c, loc = (country or "").strip().lower(), (location or "").strip().lower()
    blank = ("not disclosed", "not stated", "unknown", "n/a")
    c, loc = ("" if c in blank else c), ("" if loc in blank else loc)
    if not c and not loc:
        return None
    if a in US or a.startswith("us ") or a.startswith("united states"):
        if c:
            return c in US
        if re.search(r"\b(usa|u\.s\.a?\.?|united states)\b", loc) or any(re.search(rf"\b{re.escape(s)}\b", loc) for s in US_STATES):
            return True
        return None           # a city alone does not say which country
    return (a in c or c in a) if c else (True if a in loc else None)


def select(orgs, stage_asked, geo_asked, n_trends, known_ids):
    """Every organisation with the funnel stage it reached and why it stopped. Returns the rows in the order found."""
    rows, seen = [], {}
    for o in orgs:
        key = tb.name_key(o.get("name", ""))
        if not key:
            continue
        if key in seen:                                   # the same company twice: the row with more sources stays
            if len(o.get("sources") or []) <= len(seen[key].get("sources") or []):
                continue
            rows.remove(seen[key])
        o = dict(o)
        o["sources"] = [i for i in (o.get("sources") or []) if i in known_ids]
        o["trends"] = sorted({int(t) for t in (o.get("trends") or []) if isinstance(t, int) and 1 <= t <= n_trends})
        reached, stopped = "found", ""
        if o.get("kind") != "private company" or tb.is_public(o):
            stopped = f"not a private company ({o.get('kind') or 'kind not stated'})"
        else:
            reached = "private"
            g = geo_fits(geo_asked, o.get("country"), o.get("location"))
            if g is None:
                stopped = "no fetched source gives its location"
            elif not g:
                stopped = f"outside the geography asked for ({o.get('country') or o.get('location')})"
            elif stage_asked and o.get("fits_stage") == "no":
                stopped = "outside the stage asked for"
            else:
                reached = "fits"
                if not o["sources"]:
                    stopped = "no fetched source is cited for it"
                elif not o["trends"] or not (o.get("trend_reason") or "").strip():
                    stopped = "no fetched source ties it to one of the five trends"
                else:
                    reached = "trend"
        o["reached"], o["stopped"] = reached, stopped
        o["score"], o["clause"] = tb.confidence(o)
        seen[key] = o
        rows.append(o)
    on_map = sorted((o for o in rows if o["reached"] == "trend" and o["score"] >= PIPELINE_MIN), key=rank)
    for o in on_map[:PIPELINE_MAX]:
        o["reached"] = "pipeline"
    for o in rows:
        if o["reached"] == "trend" and not o["stopped"]:      # session 142: a reader is told why, never the threshold or the cap
            o["stopped"] = "its confidence is too low for the pipeline map" if o["score"] < PIPELINE_MIN else "the pipeline map is full"
    return rows


def rank(o):
    """Session 142, the tie-break (tie.py, rule 4): the total score of its ties, then its best evidence tier, then its
    normalized name. The same evidence gives the same order every time."""
    return (-(o.get("tie") or 0), o.get("tier_rank", len(tie.TIER_ORDER)), tb.name_key(o.get("name", "")))


# ---------------------------------------------------------------------------------------------
# session 142: who is tied to a trend is decided by tie.py from saved evidence, never by the model
# ---------------------------------------------------------------------------------------------

def store_path(evidence_dir, niche, stage, geography):
    """The local file of a niche's store (session 147: the same name is the object's name in the bucket, store.py)."""
    return os.path.join(evidence_dir, es.store_name(niche, stage, geography) + ".json")


def cited_addresses(orgs, store):
    """Session 147: the web addresses a run asks for, in order: those its own rows cite (a row's sources and the
    pages of its quoted sentences), a to z; then those the rows already in the niche's store cite, a to z. An address
    the store holds from the run's day is not asked for again (pages.fetch_run)."""
    web = lambda a: bool(a) and re.match(r"https?://", str(a), re.I) is not None
    own = sorted({a for o in orgs for a in list(o.get("source_urls") or []) + [q.get("address") for q in (o.get("evidence") or [])] if web(a)})
    kept = sorted({a for x in store.get("rows") or [] for a in x["row"].get("source_urls") or [] if web(a)} | {q["address"] for q in store.get("quotes") or [] if web(q["address"])})
    return own + [a for a in kept if a not in set(own)]


def warehouse_rows():
    """The warehouse tier of the evidence, read whole from the tables as they are now (no model)."""
    out = {}
    for name in ("energy_companies", "energy_deals"):
        t = read_table(name)
        out[name] = t.to_dict("records") if t is not None else []
    return out


def address_book(r):
    """{source id of this run: its address}. A web source's address is its URL; a warehouse row's is erw:<table>/<row>."""
    book = {s["id"]: s["url"] for s in r.sources.values()}
    for e in r.erw:
        row, table = e.get("result"), (e.get("args") or {}).get("table")
        if e.get("tool") != "query" or not isinstance(row, dict):
            continue
        if table == "energy_companies" and row.get("name"):
            book[e["id"]] = f"erw:energy_companies/{row['name']}"
        elif table == "energy_deals" and row.get("event_id"):
            book[e["id"]] = f"erw:energy_deals/{row['event_id']}"
    return book


def run_day(run_id):
    """The run's day (UTC): the day in its id (YYYYMMDDTHHMMSSZ-...), else today's."""
    m = re.match(r"(\d{4})(\d{2})(\d{2})T", run_id or "")
    return f"{m.group(1)}-{m.group(2)}-{m.group(3)}" if m else dt.datetime.now(dt.timezone.utc).date().isoformat()


def tied_rows(r, run_id, niche, stage, geography, trends, land, evidence_path, log, fetch=None, read="pages"):
    """The landscape's rows from the evidence store and the rule. Returns (rows for select(), context for tie_done()).

    This run's fetched sources and the rows the model structured are added to the niche's store; the rule (tie.judge)
    then reads the whole store and the warehouse's tables. The model's own opinion of which trends a company serves
    (its "trends" and "trend_reason") is kept in the state for comparison and decides nothing.

    Session 147. evidence_path: a path (the local file), a store handle (store.py: the bucket or the file), or None.
    fetch: None (no page is asked for: the rule reads the pages the store already holds), or the keyword arguments of
    pages.fetch_run (count, raw_dir, get, the ceilings): the run then asks, in code, for every web address its rows
    cite, and the page texts are saved in the store before the rule reads them. No model call is made here.
    read: "pages", always, for a run; "quotes" is session 142's reading, for a comparison on saved answers only."""
    today = dt.date.today().isoformat()
    book = address_book(r)
    handle = es.handle_of(evidence_path)
    store = handle.load(niche, stage, geography) if handle is not None else tie.empty_store(niche, stage, geography)
    before = store.get("last")
    restored = pg.restore_kept(store)                    # session 160: a store written before it holds a refused page's good text in its history
    if restored:
        log(f"  pages: {len(restored)} pages whose last good text was in their history are kept pages again: " + "; ".join(restored))
    orgs = []
    for o in land["organisations"]:
        o = dict(o)
        o["source_urls"] = [book[i] for i in (o.get("sources") or []) if i in book]
        # a sentence the model attributes to a warehouse row is not evidence: the rule reads the warehouse itself
        o["evidence"] = [{"quote": q.get("quote", ""), "address": book.get((q.get("source") or "").strip(), "")} for q in (o.get("evidence") or [])
                         if not book.get((q.get("source") or "").strip(), "erw:").startswith("erw:")]
        orgs.append(o)
    changed = tie.add_run(store, run_id, today, [dict(s) for s in r.sources.values()], orgs)
    pull = None
    if fetch is not None:                                # session 147: the pages, asked for in code; a failure here never costs the run its paid answers
        try:
            pull = pg.fetch_run(store, cited_addresses(orgs, store), run_id, run_day(run_id), log, **fetch)
        except Exception as exc:
            pull = {"error": f"{type(exc).__name__}: {str(exc)[:300]}"}
            log(f"  pages: THE PULL FAILED ({pull['error']}); the rule reads the pages already saved")
    wh = warehouse_rows()
    judged = tie.judge(store, wh, niche, trends, read=read, vendors=pg.labeled_vendors())      # session 158: a data vendor's page is labeled
    ids = {addr: i for i, addr in sorted(book.items(), key=lambda kv: (kv[0][0], int(kv[0][1:]) if kv[0][1:].isdigit() else 0), reverse=True)}
    by_name = {x.get("name", ""): x for x in wh["energy_companies"]}
    by_event = {x.get("event_id", ""): x for x in wh["energy_deals"]}

    def id_of(addr):
        if addr in ids:
            return ids[addr]
        if addr.startswith("erw:"):
            table, _, rest = addr[4:].partition("/")
            row = by_name.get(rest) if table == "energy_companies" else by_event.get(rest)
            if row is None:
                return None
            keep = (("name", "description", "niche_tags", "stage", "raised", "location", "founders", "website", "source_url") if table == "energy_companies"
                    else ("event_id", "event_date", "deal_type", "parties", "asset", "technology", "state", "country", "dollars", "status", "source", "source_url"))
            ids[addr] = f"E{len(r.erw) + 1}"
            r.erw.append({"id": ids[addr], "tool": "query", "args": {"table": table}, "result": {k: row.get(k, "") for k in keep}, "error": False})
            return ids[addr]
        s = store["sources"].get(addr)
        if s is None:
            return None
        ids[addr] = r.source(addr, s.get("title", ""), s.get("page_age", ""))
        r.sources[addr]["retrieved"] = s.get("fetched") or r.sources[addr]["retrieved"]      # the day it was fetched, not today
        for c in s.get("cited") or []:
            if c not in r.sources[addr]["cited"]:
                r.sources[addr]["cited"].append(c)
        return ids[addr]

    model = {}
    for o in land["organisations"]:                      # the model's own opinion, for the state only
        model.setdefault(tie.name_key(o.get("name", "")), sorted({t for t in (o.get("trends") or []) if isinstance(t, int)}))
    rows = []
    for c in judged:
        o = dict(c["row"], name=c["name"])
        tying = [x["address"] for n in c["trends"] for x in c["ties"][n]["lines"]]
        addresses = list(dict.fromkeys(tying + c["row"]["source_urls"]))
        o["sources"] = [i for i in (id_of(a) for a in addresses) if i]
        o["independent_sources"] = len({tie.domain(a) for a in addresses if not a.startswith("erw:") and tie.domain(a)}) + (1 if any(a.startswith("erw:") for a in addresses) else 0)
        o["trends"], o["tie"] = list(c["trends"]), c["tie"]
        o["tier_rank"] = tie.TIER_ORDER.index(c["tier"]) if c["tier"] else len(tie.TIER_ORDER)
        best = c["reason"]
        o["trend_reason"] = "" if not best else (f"\"{best['text'].strip().rstrip('.')}\" " + ("(ERW companies and deals tables)" if best["address"].startswith("erw:") else f"({tie.domain(best['address']) or 'web'})"))
        o["model_trends"] = sorted({t for k in c["aliases"] for t in model.get(k, [])})
        if best and best.get("vendor"):                  # session 158: the sentence a reader is shown comes from a data vendor's public page
            o["reason_vendor"] = best["vendor"]
        if best and best.get("kept"):                    # session 160: the sentence a reader is shown is from a page's last good text
            o["reason_kept"] = best["kept"]
        # session 160: the company's other names, as written. A name that differs from the one shown only by its legal
        # form or its punctuation ("Thermofilic" beside "Thermofilic, LLC") is the same name and is not repeated
        also = [n for n in c.get("also") or [] if tie.name_key(n) != c["key"]]
        if also:
            o["also_written"] = also
        rows.append(o)
    held = sum(1 for p in (store.get("pages") or {}).values() if tie.page_holds(p))
    log(f"  the rule: {len(judged)} companies in the store of this niche ({len(store['rows'])} rows of {len(store['runs'])} runs, {len(store['sources'])} fetched sources, "
        f"{len(store.get('pages') or {})} pages asked for, {held} holding text, {len(store['quotes'])} reported sentences that decide nothing); "
        f"tied to a trend {sum(1 for c in judged if c['trends'])}; fetched sources whose text changed {len(changed)}; "
        f"warehouse rows read: energy_companies {len(wh['energy_companies'])}, energy_deals {len(wh['energy_deals'])}")
    return rows, {"store": store, "handle": handle, "before": before, "judged": judged, "changed": changed, "run_id": run_id, "pull": pull, "restored": restored,
                  "warehouse": {k: len(v) for k, v in wh.items()}}


def tie_done(ctx, orgs, log):
    """After select(): what this run rested on, what changed since the run before, and the store saved."""
    placed = {tie.name_key(o["name"]): (o["reached"], o["score"]) for o in orgs}
    snap = tie.snapshot(ctx["run_id"], ctx["judged"], placed)
    d = tie.diff(ctx["before"], snap)
    ctx["store"]["last"] = snap
    handle, where, kind = ctx.get("handle"), "", ""
    if handle is not None:
        try:
            where = handle.save(ctx["store"])            # the bucket, or the local file; a refused bucket write falls back to the file and says so
            kind = handle.kind
            log(f"  evidence store saved ({kind}): {where}")
        except Exception as exc:                         # the run's report and state are still written: nothing paid for is lost
            where, kind = f"NOT SAVED ({type(exc).__name__}: {str(exc)[:200]})", "none"
            log(f"  EVIDENCE STORE {where}")
    checks = tie.quote_check(ctx["store"])
    quotes = {"reported": len(checks), "page_held": sum(1 for q in checks if q["page"] == "held"), "found_on_the_saved_page": sum(1 for q in checks if q["found"]),
              "not_found_on_the_saved_page": sum(1 for q in checks if q["page"] == "held" and not q["found"]),
              "page_not_held": sum(1 for q in checks if q["page"] != "held")}
    pages = ctx["store"].get("pages") or {}
    page_states = {}
    for p in pages.values():
        k = "fetched" if tie.page_holds(p) else (p.get("reason") or p.get("state") or "not held")
        page_states[k] = page_states.get(k, 0) + 1
    if ctx["before"]:
        log(f"  against run {d['from_run']}: {len(d['new_companies'])} new companies, {len(d['moved'])} moved, {d['evidence_changes']} evidence lines added or removed; "
            f"moved without an explanation: {sum(1 for m in d['moved'] if not m['explained'])}")
    trace = [{"name": c["name"], "key": c["key"], "aliases": c["aliases"], "trends": c["trends"], "tie": c["tie"], "tier": c["tier"],
              "reached": placed.get(c["key"], ("", None))[0], "confidence": placed.get(c["key"], ("", None))[1], "facts": {f: c["row"].get(f) for f in tie.FACTS},
              "ties": {str(n): t for n, t in c["ties"].items() if t["lines"]}, "evidence": c["evidence"],
              "name_rule": c.get("name_rule"), "near_duplicates": c.get("near_duplicates") or [],
              "also": c.get("also") or [], "merged_by_domain": c.get("merged_by_domain")} for c in ctx["judged"]]
    disagreements = [dict(x, name=c["name"]) for c in ctx["judged"] for x in c["row"].get("disagreements") or []]
    # session 158, for the run's record: the names matched as proper nouns only, the remarks counted once, the vendor pages
    proper = [dict(c["name_rule"], name=c["name"], reached=placed.get(c["key"], ("", None))[0]) for c in ctx["judged"] if c.get("name_rule")]
    merged = [dict(m, name=c["name"]) for c in ctx["judged"] for m in c.get("near_duplicates") or []]
    vendor_lines = [{"name": c["name"], "trend": n, "address": x["address"], "vendor": x["vendor"], "points": x["points"], "tied": t["tied"]}
                    for c in ctx["judged"] for n, t in c["ties"].items() for x in t["lines"] if x.get("vendor")]
    names = pg.labeled_vendors()
    vendors = {"pages": {u: {"vendor": tie.vendor_of(u, names), "holds_text": tie.page_holds(p), "state": p.get("reason") or p.get("state")}
                         for u, p in sorted(pages.items()) if tie.vendor_of(u, names)},
               "sentences_labeled": sum(1 for c in ctx["judged"] for e in c["evidence"] if e.get("vendor")), "lines": vendor_lines,
               "reasons_shown": [c["name"] for c in ctx["judged"] if (c.get("reason") or {}).get("vendor") and placed.get(c["key"], ("", None))[0] in ("trend", "pipeline")]}
    # session 160, for the run's record: the kept pages and their age, the titles not counted, the names merged by domain
    kept_pages = {u: dict(tie.page_kept(p), retrieved_at=p.get("retrieved_at"), refused_at=(p.get("refusal") or {}).get("at"), refusals=len(p.get("refusals") or []))
                  for u, p in sorted(pages.items()) if p.get("state") == tie.KEPT}
    kept_lines = [{"name": c["name"], "trend": n, "address": x["address"], "points": x["points"], "tied": t["tied"], "retrieved": x["kept"]["retrieved"], "age_days": x["kept"]["age_days"]}
                  for c in ctx["judged"] for n, t in c["ties"].items() for x in t["lines"] if x.get("kept")]
    kept = {"pages": kept_pages, "restored_from_history": list(ctx.get("restored") or []), "age_limit": None,
            "sentences": sum(1 for c in ctx["judged"] for e in c["evidence"] if e.get("kept")), "lines": kept_lines,
            "reasons_shown": [c["name"] for c in ctx["judged"] if (c.get("reason") or {}).get("kept") and placed.get(c["key"], ("", None))[0] in ("trend", "pipeline")]}
    titles = [dict(x, name=c["name"]) for c in ctx["judged"] for x in c.get("titles_not_counted") or []]
    by_domain = [dict(c["merged_by_domain"], name=c["name"], reached=placed.get(c["key"], ("", None))[0], kind=c["row"].get("kind"), read_by=c["row"].get("read_by") or {})
                 for c in ctx["judged"] if c.get("merged_by_domain")]
    log(f"  session 160: pages kept with their last good text {len(kept_pages)}"
        + ("" if not kept_pages else " (" + "; ".join(f"{u}: retrieved {k['retrieved']}, refused {k['refused']} ({k['reason']}), {k['age_days']} days" for u, k in kept_pages.items()) + ")")
        + f", {kept['sentences']} sentences read from them, {len(kept_lines)} scoring lines, {len(kept['reasons_shown'])} shown as a reason; "
        f"search results' titles that name a company and are not counted: {len(titles)}; companies merged by domain: {len(by_domain)}"
        + ("" if not by_domain else " (" + "; ".join(f"{x['name']} = {', '.join(x['names'][1:])} [{', '.join(x['domains'])}]" for x in by_domain) + ")"))
    log(f"  the name rule (session 158): {len(proper)} companies whose name is made of the niche's own words"
        + ("" if not proper else ": " + "; ".join(f"{x['name']} (counted {x['counted']}, not counted {x['not_counted']})" for x in proper))
        + f"; remarks printed twice and counted once: {len(merged)} pairs; sentences from data vendors' pages: {vendors['sentences_labeled']} labeled, "
        f"{len(vendor_lines)} scoring lines, {len(vendors['reasons_shown'])} shown as a reason")
    return {"store": where, "store_kind": kind, "diff": d, "changed_sources": ctx["changed"], "disagreements": disagreements, "trace": trace,
            "pull": ctx.get("pull"), "pages": page_states, "quotes": quotes, "quote_checks": checks, "warehouse": ctx.get("warehouse"),
            "name_rule": {"companies": proper, "sentences_not_counted": sum(x["not_counted"] for x in proper)},
            "near_duplicates": {"pairs": len(merged), "list": merged, "same_share": tie.NEAR_SAME, "least_words": tie.NEAR_MIN_WORDS},
            "vendor_pages": vendors,
            "kept_pages": kept, "titles_not_counted": {"count": len(titles), "list": titles}, "merged_by_domain": by_domain}


def confidence_note(o):
    n = max(0, min(3, int(o.get("independent_sources") or len(o.get("sources") or []))))
    year = str(o.get("latest_source_year") or "").strip()[:4]
    parts = [f"{n} independent source{'s' if n != 1 else ''}" + (f", the latest from {year}" if year.isdigit() else ", undated")]
    sp, rp = bool(o.get("stage_primary")), bool(o.get("raised_primary"))
    if sp and rp:
        parts.append("its stage and funding are confirmed by the company or an investor")
    elif sp or rp:
        parts.append(f"its {'stage' if sp else 'funding'} is confirmed by the company or an investor")
    else:
        parts.append("nothing is confirmed by the company or an investor")
    return "; ".join(parts) + "."


# ---------------------------------------------------------------------------------------------
# the report
# ---------------------------------------------------------------------------------------------

def cell(text, r, ids, log, where):
    """A cell as the page draws it: the checked text, or a placeholder with the reason on hover."""
    t = (text or "").strip()
    if not t or t.lower() in ("not disclosed", "n/a", "unknown", "none", "not stated", "undisclosed"):
        return {"missing": "not_disclosed", "note": NOTE["not_disclosed"]}
    t = tb.check_numbers(r, t, ids, log, where)
    if t == "not confirmed":
        return {"missing": "not_confirmed", "note": NOTE["not_confirmed"]}
    return clean(t)


def clean(t):
    return re.sub(r"\s+", " ", (t or "").replace(tb.EM, ", ")).strip()


def text(t, r, ids, log, where):
    ids = [i for i in (ids or [])]
    return {"text": clean(tb.check_numbers(r, t or "", ids, log, where)), "sources": ids}


def sourcing_of(o, plan):
    """Where a company was found, in words a reader may see: never the queries themselves."""
    out = []
    why = {q[0]: q[2] for q in plan}
    for f in o.get("found_by") or []:
        f = f.strip()
        if f.upper().startswith("E") or "erw" in f.lower() or "warehouse" in f.lower():
            label = "ERW companies and deals tables"
        elif f.upper() in why:
            label = "Web search: " + why[f.upper()]
        else:
            label = "Web search"
        if label not in out:
            out.append(label)
    if any(i.startswith("E") for i in o.get("sources") or []) and "ERW companies and deals tables" not in out:
        out.append("ERW companies and deals tables")
    return out or ["Web search"]


def build_report(niche, stage, geography, r, a, land, rest, pol, plan, log):
    known = {s["id"] for s in r.sources.values()} | {e["id"] for e in r.erw}
    keep = lambda ids: [i for i in (ids or []) if i in known]
    used = set()

    def T(t, ids, where):
        ids = keep(ids); used.update(ids)
        return text(t, r, ids, log, where)

    def C(t, ids, where):
        ids = keep(ids); used.update(ids)
        return cell(t, r, ids, log, where)

    sc = a["scope"]
    scope = {"definition": T(sc["definition"], sc["definition_sources"], "scope definition"),
             "value_chain": [{"stage": clean(v["stage"]), "what": T(v["what_happens"], v["sources"], "value chain")} for v in sc["value_chain"] if keep(v["sources"])],
             "excluded": [{"niche": clean(x["niche"]), "why": clean(x["why_excluded"])} for x in sc["excluded"]],
             "definitions": [{"term": clean(d["term"]), "meaning": T(d["meaning"], d["sources"], "definition")} for d in sc.get("definitions", []) if keep(d["sources"])]}
    trends = []
    for n, t in enumerate(a["trends"][:5], 1):
        ids = keep(t["sources"])
        if not ids:
            log(f"    trend {n} {t['title']!r}: no source, not written")
            continue
        used.update(ids)
        rows = [[cell(c, r, ids, log, f"trend {n} table") for c in row] for row in t["table"]["rows"]]
        ch = t["chart"]
        trends.append({"n": n, "title": clean(t["title"]), "fact": text(t["fact"], r, ids, log, f"trend {n} fact"),
                       "table": {"columns": [clean(c) for c in t["table"]["columns"]], "rows": rows},
                       "chart": {"kind": ch["kind"], "title": clean(ch["title"]), "category": ch["category_column"], "values": ch["value_columns"], "unit": clean(t.get("unit", ""))},
                       "sources": ids})
    orgs = select(land["organisations"], stage, geography, len(a["trends"][:5]), known)
    place = {clean(o["name"]): n for n, o in enumerate(sorted(orgs, key=rank))}      # session 142: the rule's order (tie.py, rule 4)
    kept_n = {t["n"] for t in trends}
    companies, funnel, pipeline = [], [], []
    for o in orgs:
        ids = o["sources"]; used.update(ids)
        srcg = sourcing_of(o, plan)
        funnel.append({"name": clean(o["name"]), "reached": dict(STAGES)[o["reached"]], "stopped": o["stopped"],
                       "score": o["score"] if o["reached"] != "found" else None, "sourcing": srcg, "sources": ids})
        if o["reached"] not in ("trend", "pipeline"):
            continue
        row = {"name": clean(o["name"]), "website": (o.get("website") or "").strip(), "description": clean(tb.check_numbers(r, o.get("description", ""), ids, log, f"landscape {o['name']}")),
               "founders": C(o.get("founders"), ids, f"founders {o['name']}"), "stage": C(o.get("stage"), ids, f"stage {o['name']}"),
               "raised": C(o.get("raised"), ids, f"raised {o['name']}"), "location": C(o.get("location"), ids, f"location {o['name']}"),
               "signal": clean(tb.check_numbers(r, o.get("signal", ""), ids, log, f"signal {o['name']}")),
               "trends": [t for t in o["trends"] if t in kept_n], "reason": clean(tb.check_numbers(r, o.get("trend_reason", ""), ids, log, f"reason {o['name']}")),
               "sources": ids, "confidence": o["score"], "confidence_note": confidence_note(o), "sourcing": srcg}
        if o.get("reason_vendor"):                       # session 158: a short mark with a hover, drawn beside the sentence
            row["reason_vendor"] = {"mark": VENDOR_MARK, "note": VENDOR_NOTE.format(vendor=clean(o["reason_vendor"]))}
        if o.get("reason_kept"):                         # session 160: the day the kept text was retrieved, a short mark with a hover
            k = o["reason_kept"]
            row["reason_kept"] = {"mark": KEPT_MARK.format(day=day_words(k.get("retrieved"))), "retrieved": str(k.get("retrieved") or ""),
                                  "note": KEPT_NOTE.format(day=day_words(k.get("retrieved")), again=day_words(k.get("refused")))}
        if o.get("also_written"):                        # session 160: one company under several names is one row
            row["also"] = [clean(n) for n in o["also_written"]]
        companies.append(row)
        if o["reached"] == "pipeline":
            tam = C(o.get("tam"), ids, f"tam {o['name']}")
            if isinstance(tam, dict):
                tam = {"missing": "not_held", "note": NOTE["tam"]}
            pipeline.append({"name": row["name"], "founders": row["founders"], "signal": row["signal"],
                             "access": {"missing": "pitchbook_pending", "note": NOTE["access"]}, "tam": tam,
                             "trends": row["trends"], "confidence": o["score"], "sources": ids})
    companies.sort(key=lambda c: place.get(c["name"], len(place)))
    pipeline.sort(key=lambda c: place.get(c["name"], len(place)))
    order = [s for s, _ in STAGES]
    counts = [{"id": sid, "label": label, "n": sum(1 for o in orgs if order.index(o["reached"]) >= i)} for i, (sid, label) in enumerate(STAGES)]

    cap = rest.get("capital", {"fact": "", "fact_sources": [], "rounds": []})
    if rest.get("incumbents", {}).get("players"):      # session 12410 (T5): tickers and status from the SEC's list
        rest = dict(rest, incumbents=dict(rest["incumbents"], players=tb.incumbents_checked(rest["incumbents"]["players"], log)))
    rounds = []
    # session 12410 (T1): no Seed or Series round for a company the report's incumbents or the SEC's list give as listed
    for x in tb.listed_rounds(cap["rounds"], rest.get("incumbents", {}).get("players", []), log):
        ids = keep(x["sources"])
        if not ids:
            continue
        used.update(ids)
        x = dict(x, sources=ids)
        date, investors = tb.capital_checked(r, x, log)
        x["amount"] = tb.amount_in_currency(r, x, log)      # session 12410 (T13): an amount its source writes in the currency
        rounds.append({"date": cell(date, r, ids, log, "capital date"), "company": clean(x["company"]), "kind": clean(x["kind"]),
                       "amount": cell(amount_words(x["amount"], x["currency"]), r, ids, log, f"capital {x['company']}"),
                       "investors": cell(investors, r, ids, log, "capital investors"), "sources": ids})
    inc = rest.get("incumbents", {"fact": "", "fact_sources": [], "players": []})
    players = [{"name": clean(p["name"]), "kind": clean(p["kind"]), "ticker": clean(p["ticker"]), "metric": clean(p["metric"]),
                "value": C(p["value"], p["sources"], f"incumbent {p['name']}"), "as_of": clean(p["as_of"]), "sources": keep(p["sources"])}
               for p in inc["players"] if keep(p["sources"])]
    risks = [{"risk": clean(x["risk"]), "how": clean(tb.check_numbers(r, x["how_it_breaks_the_thesis"], keep(x["sources"]), log, "risk")),
              "not_known": clean(x["not_known"]), "sources": keep(x["sources"])} for x in rest.get("risks", {}).get("risks", []) if keep(x["sources"])]
    for x in risks + players:
        used.update(x["sources"])
    policy = {"fact": clean(rest.get("policy", {}).get("fact", "")), "actions": []}
    if pol is not None and len(pol):
        by = {x["event_id"]: x for x in pol.to_dict("records")}
        reads = read_table("policy_reads")
        read_by = {x["event_id"]: x for x in reads.to_dict("records")} if reads is not None and "event_id" in reads.columns else {}
        for x in rest.get("policy", {}).get("actions", []):
            p = by.get(x["event_id"])
            if p:
                rd = read_by.get(x["event_id"], {})
                policy["actions"].append({"date": p.get("event_date", "")[:10], "agency": p.get("agency", ""), "title": clean(p.get("title", "")),
                                          "why": clean(x["why_it_matters"]), "url": p.get("source_url", ""), "read": clean(rd.get("read", "") or rd.get("plain_read", ""))})
    report = {"version": 1, "niche": niche, "stage": stage, "geography": geography, "built": ip.utc_iso(dt.datetime.now(dt.timezone.utc)),
              "sources": [], "scope": scope, "trends": trends,
              "landscape": {"fact": T(land.get("fact", ""), land.get("fact_sources"), "landscape fact"), "rule": RULE, "companies": companies},
              "funnel": {"stages": counts, "companies": funnel}, "pipeline": {"companies": pipeline},
              "capital": {"fact": T(cap["fact"], cap["fact_sources"], "capital fact"), "rounds": rounds},
              "incumbents": {"fact": T(inc["fact"], inc["fact_sources"], "incumbents fact"), "players": players},
              "risks": risks, "policy": policy}
    # the sources the report cites, and only those, once every part has named its own
    by_id = {s["id"]: s for s in r.sources.values()}
    erw = {e["id"]: e for e in r.erw}
    for i in sorted(used, key=lambda s: (s[0], int(s[1:]) if s[1:].isdigit() else 0)):
        if i in by_id:
            s = by_id[i]
            report["sources"].append({"id": i, "kind": "web", "title": clean(s["title"])[:200], "url": s["url"], "retrieved": s.get("retrieved", "")})
        elif i in erw:
            report["sources"].append({"id": i, "kind": "erw", "title": f"ERW table {erw[i]['args'].get('table') or 'query'}", "url": "", "retrieved": dt.date.today().isoformat()})
    return report, orgs


# ---------------------------------------------------------------------------------------------
# the PitchBook stage: the request, and the text a person pastes into a Claude chat
# ---------------------------------------------------------------------------------------------

LOOKUPS = ["company profile: legal name, headquarters, year founded, one-line description, employees",
           "financing status and the last financing: date, type, size, post-money valuation where PitchBook shows one",
           "total raised to date", "investors, with the lead investors named", "founders and the chief executive"]


def pitchbook_request(run_id, niche, geography, orgs, trends, key):
    asked = [o for o in orgs if o["reached"] != "found"][:60]
    companies = [{"name": tb_clean_name(o["name"]), "website": (o.get("website") or "").strip(), "lookups": LOOKUPS} for o in asked]
    kw = [head_of(niche)] + [p for t in trends for p in (t.get("search_phrases") or [])[:1]]
    discover = {"keywords": list(dict.fromkeys(k.strip() for k in kw if k.strip()))[:8], "hq": geography or "any"}
    names = "\n".join(f"{i}. {c['name']}" + (f" ({c['website']})" if c["website"] else "") for i, c in enumerate(companies, 1))
    if not companies:          # session 169: the ERW does not search for companies; the list is PitchBook's own (part B)
        names = "(This run names no company: the ERW does not search for companies. Return \"companies\": [] and put every company in \"additional_companies\".)"
    paste = f"""You have a PitchBook connector. Please pull the following from PitchBook for an ERW Thesis Builder run and answer with ONE JSON code block in the exact format below, and nothing else after it.

Run: {run_id}
Key: {key}
Niche: {niche}

A. For each company in this list, look it up in PitchBook by name (use the website to pick the right one) and return:
   - {LOOKUPS[0]}
   - {LOOKUPS[1]}
   - {LOOKUPS[2]}
   - {LOOKUPS[3]}
   - {LOOKUPS[4]}

{names}

B. Then search PitchBook for companies this list is missing: keywords {", ".join(repr(k) for k in discover["keywords"])}; headquarters: {discover["hq"]}; private, venture-backed or grant-backed, founded 2012 or later. Return up to {25 if companies else 60} that are not in the list above, as "additional_companies", each with "why": the keyword or PitchBook industry that matched.

Rules: report only what PitchBook shows. If PitchBook has no record of a company, return it with "found": false and nothing else. Leave out any field PitchBook does not show; do not estimate, and do not fill a field from memory or from the web. Money is in millions of US dollars as numbers (12.5, not "$12.5M"). Dates are YYYY-MM-DD, or YYYY-MM, or YYYY.

Format:
```json
{{
  "format": "{FORMAT}",
  "run_id": "{run_id}",
  "key": "{key}",
  "pulled_on": "YYYY-MM-DD",
  "companies": [
    {{
      "name": "the name exactly as in the list above",
      "found": true,
      "pitchbook_name": "the name PitchBook uses",
      "hq": "City, State, Country",
      "founded_year": 2019,
      "description": "one line",
      "employees": 25,
      "financing_status": "Venture Capital-Backed",
      "last_round": {{ "date": "2025-03-01", "type": "Series A", "size_usd_m": 12.5, "post_valuation_usd_m": 60.0 }},
      "total_raised_usd_m": 20.1,
      "investors": ["Investor One", "Investor Two"],
      "lead_investors": ["Investor One"],
      "founders": ["First Founder", "Second Founder"]
    }},
    {{ "name": "a company PitchBook does not hold", "found": false }}
  ],
  "additional_companies": [
    {{ "name": "A company not in the list", "found": true, "why": "keyword: ...", "hq": "City, State, Country", "total_raised_usd_m": 3.0 }}
  ]
}}
```"""
    return {"format": FORMAT, "run_id": run_id, "companies": companies, "discover": discover, "paste_text": paste}


def tb_clean_name(name):
    return clean(re.sub(r"\s*\(.*?\)\s*", " ", name or ""))[:120]


# ---------------------------------------------------------------------------------------------
# one run
# ---------------------------------------------------------------------------------------------

# What each stage has cost at most in the runs of 6 October 2026, rounded up: the spend a stage must find under the
# run's ceiling BEFORE it starts. Session 135's last run was stopped by the old rule, which looked only after a call was
# paid: it paid for every stage, then threw the finished landscape away and passed the session's ceiling by USD 0.12.
# Session 142: the structure call of the landscape also copies each organisation's quoted sentences, so its reserve is
# raised from 0.26; and the research of the landscape now copies whole source sentences into its notes, so its reserve
# is raised from 0.66: the first run of 7 October 2026 paid USD 0.7262 for it (and 0.2199 for the structure call).
STAGE_USD = {"research a": 0.45, "structure a": 0.16, "landscape": 0.85, "risks": 0.12, "structure landscape": 0.34, "structure rest": 0.16}


class Careful(tb.Researcher):
    """A Researcher that asks before a stage whether the stage fits under the ceiling, and never discards a paid answer."""

    def charge(self, resp, what, model=None):
        try:
            super().charge(resp, what, model) if model else super().charge(resp, what)
        except tb.Budget:
            self.log(f"  the ceiling of USD {self.max_usd:.2f} is passed at USD {self.cost:.4f}: the answer is kept, and no further stage starts")

    on_stage = None      # chain 805: told each stage before it starts (one() writes it into the run's note, for the page)

    def guard(self, stage):
        need = STAGE_USD[stage] if stage in STAGE_USD else (getattr(self, "needs", None) or MARKET_USD)[stage]      # session 169: the market run's stages
        if self.cost + need > self.max_usd:
            raise tb.Budget(f"{stage} needs up to USD {need:.2f} and USD {self.max_usd - self.cost:.4f} is left under the ceiling of USD {self.max_usd:.2f}; not started")
        if self.on_stage is not None:
            try:
                self.on_stage(stage)
            except Exception as exc:      # the page's progress line is never worth a run
                self.log(f"  the stage could not be written to the run's row ({type(exc).__name__})")


TREND_RULE = ("Each of the five trends must be about how the niche's own work is changing: a technology, a method, a data "
              "source, a kind of buyer, a business model or a source of money that is rising or falling, such that one can "
              "say of a company that it serves the trend or does not. A general fact about the wider industry (its total "
              "capacity, its geography, its age) is background for the scope, never a trend.")


def execute(r, run_id, niche, stage, geography, log, searches=8, landscape_from=None, retrend=False, landscape_only=False, evidence_path=None, fetch=None):
    """The whole run, on a Researcher the caller made (so its spend is known even when the run fails).
    Returns (report, pitchbook_request, key, state)."""
    log(f"run {run_id}: niche {niche!r}; stage {stage or 'any'}; geography {geography or 'any'}; model {r.model}; stop at USD {r.max_usd:.2f}")
    sysm = tb.base_system(niche, stage, geography)
    structure_a = (
        f"Niche: {niche}. Write the scope (the definition, the value chain, the adjacent niches kept out, and the "
        "terms a newcomer needs with their meanings), exactly five trends, and the market size if a source gives one. "
        + TREND_RULE + " Each trend: a short title; a Fact paragraph of two to four sentences; a table whose rows are years or "
        "categories and whose value columns hold numbers exactly as the sources give them; the chart that fits it "
        "(bar for categories, line for years) with its unit; and two search_phrases of two to five words that name "
        "the technology or business the trend favours, the words a company in it would use about itself.")
    if landscape_from:
        st = json.load(open(landscape_from, encoding="utf-8"))
        r.sources, r.erw, notes_a, a = st["sources"], st["erw"], st["notes_a"], st["a"]
        if retrend:
            r.guard("structure a")
            a = r.structure("structure (scope, trends)", structure_a, notes_a + "\n\n" + st.get("notes_b", ""), SCHEMA_A)
            a["trends"] = a["trends"][:5]
            log(f"  the research is taken from {os.path.basename(landscape_from)}; the scope and trends are written again from it")
        else:
            log(f"  scope and trends taken from {os.path.basename(landscape_from)} (no new call for them)")
    else:
        r.guard("research a")
        notes_a = r.research("research: scope, definitions, trends", sysm, (
            "Research (1) what this niche is exactly, the terms a newcomer needs defined, its value chain from input to "
            "customer, and the adjacent niches an investor should keep out of scope. (2) Its market size, with the "
            "warehouse first for any energy number it holds. (3) The five trends that most shape where a new company can "
            "win in this niche over the next five years, each with the numbers behind it over time (a small table of "
            "years or categories against values). " + TREND_RULE + " Write notes: one fact per sentence, cited."), searches)
        r.guard("structure a")
        a = r.structure("structure (scope, trends)", structure_a, notes_a, SCHEMA_A)
        a["trends"] = a["trends"][:5]
    plan = query_plan(niche, geography, a["trends"])
    cands = warehouse_candidates(niche, r, log)
    for qid, q, why in plan:
        log(f"  plan {qid} ({why}): {q}")
    trend_lines = "\n".join(f"{i}. {t['title']}" for i, t in enumerate(a["trends"], 1))
    cand_lines = "\n".join(f"[ERW source {eid}] {table}: {json.dumps(row, default=str)[:500]}" for eid, table, row in cands) or "(none)"
    capital_too = not landscape_from and not landscape_only
    lookups = 6 if geography else 0          # a location matters to the rule only when a geography was asked for
    r.guard("landscape")
    notes_b = r.research("research: landscape" + (", capital, incumbents" if capital_too else ""), sysm, (
        "Find every company working in this niche. Run each of these web searches once, in this order. For every "
        "organisation a result names as working in the niche write ONE compact note line of at most 60 words: its name; "
        "website; what it does; whether it is a private company (or public, a subsidiary, acquired, a university or "
        "laboratory, a nonprofit); the country and city of its headquarters; founders; stage; amount raised; the signal "
        "that surfaced it (a round, a grant, a pilot, a customer, a patent); and the id of the search that found it (Q1, "
        "Q2, ...). Then, for that organisation, go through the five trends below one by one and name each trend it serves "
        "with the source's own sentence that shows it, whole and word for word in quotation marks, and the page it is on. "
        "Do not skip a company because little is disclosed about it. Then "
        "judge each warehouse candidate below the same way (cite it by its ERW source id). "
        + ("Then, for up to six private companies whose headquarters country no result gave, run one search each to find it. " if lookups else "")
        + ("Then, with up to three more searches, the capital in the niche (rounds, grants, project finance, M&A with dates, "
           "amounts and investors) and the incumbents and public comparables with the one metric that matters for each. " if capital_too else "")
        + "Prefer primary sources. Cite every line.\n\nThe five trends:\n" + trend_lines +
        "\n\nThe searches:\n" + "\n".join(f"{qid}: {q}" for qid, q, _ in plan) + "\n\nWarehouse candidates:\n" + cand_lines),
        len(plan) + lookups + (3 if capital_too else 0), erw_tools=False)
    r.partial = {"run_id": run_id, "niche": niche, "notes_b": notes_b, "sources": r.sources, "erw": r.erw}      # session 142: a paid answer is kept even when a later stage is refused
    if not (landscape_from or landscape_only):
        r.guard("risks")
    notes_c = "" if (landscape_from or landscape_only) else r.research("research: risks", sysm, (
        "Research what could break an investment thesis in this niche: technical, market, regulatory and financing "
        "risks, and what is not known yet. Cite each. Write notes: one fact per sentence, cited."), 3, erw_tools=False)
    r.guard("structure landscape")
    land = r.structure("structure (landscape)", (
        f"Niche: {niche}. Stage asked for: {stage or 'any'}. Geography asked for: {geography or 'any'}. Write one row for EVERY "
        "organisation the notes name as working in or next to the niche, including those that will turn out public, "
        "foreign, acquired or out of scope: none is left out here. Keep each description to one line of at most 25 "
        "words. kind: what the sources say it is. country: the country of its headquarters as the sources give it, or "
        "\"not stated\". fits_stage: whether it fits the stage asked for, from the sources. trends: go through the five "
        "trends below one by one for each organisation and give the numbers (1 to 5) of every trend that a cited source "
        "shows it serving; trend_reason: one sentence, from that source, saying how. Leave both empty only when no "
        "source shows it serving any of the five. tam: the size of the company's own addressable market only if a cited "
        "source states it, else empty. found_by: the ids of the searches (Q1, Q2, ...) or ERW sources (E1, ...) that "
        "surfaced it. evidence: up to six sentences about this organisation that the notes give in quotation marks as a "
        "source's own words (what it does, builds, sells, was awarded or raised), each copied whole and word for word, "
        "never a sentence of your own and never a fragment of two or three words, each with the id of the one web "
        "source (S#) whose page it is from; leave it empty when the notes quote nothing. Public companies stay in this "
        "list with their kind.\n\nThe five trends:\n"
        + "\n".join(f"{i}. {t['title']}: {t['fact'][:240]}" for i, t in enumerate(a["trends"], 1))), notes_b, SCHEMA_L)
    r.partial["land"] = land                             # session 147: the structured rows are paid for too, and what follows now reaches the network
    words = tb.policy_words(head_of(niche), {"merchant", "operators", "software", "mapping", "sensing"})      # session 169: the short domain words too
    pol = tb.policy_candidates(words or [niche])
    keys = ["capital", "incumbents", "risks"]
    extra = f"Niche: {niche}."
    if len(pol):
        keys.append("policy")
        extra += (" For the policy sheet, pick from these candidate policy actions (the ERW table policy_actions) only those "
                  "that bear on the niche, by event_id.\n\nCandidate policy actions:\n" +
                  "\n".join(f"{x['event_id']} | {x['agency']} {x['action_type']} {x['event_date']} | {cut_words(x['title'], 200)} | significance {x['significance']}" for x in pol.to_dict("records")))
    if landscape_only:
        rest = {}          # the landscape's run: capital, incumbents, risks and policy are not researched
    elif landscape_from:
        rest = st["rest"]
    else:
        r.guard("structure rest")
        rest = r.structure_groups("structure", keys, extra, f"{notes_b}\n\n{notes_c}")
    # session 142: who is tied to a trend is the rule's (tie.py), read from the niche's saved evidence and this run's
    # session 147: the pages the rows cite are asked for in code (fetch) and the web tier is read from their saved text
    rows, ctx = tied_rows(r, run_id, niche, stage, geography, a["trends"][:5], land, evidence_path, log, fetch=fetch)
    report, orgs = build_report(niche, stage, geography, r, a, dict(land, organisations=rows), rest, pol, plan, log)
    tied = tie_done(ctx, orgs, log)
    key = secrets.token_urlsafe(32)
    request = pitchbook_request(run_id, niche, geography, orgs, a["trends"], key)
    state = {"run_id": run_id, "niche": niche, "stage": stage, "geography": geography, "model": r.model, "cost": r.cost, "calls": r.calls,
             "searches": r.searches, "sources": r.sources, "erw": r.erw, "notes_a": notes_a, "notes_b": notes_b, "notes_c": notes_c,
             "a": a, "land": land, "rest": rest, "plan": plan, "tie": tied,
             "funnel": [{k: o.get(k) for k in ("name", "kind", "country", "reached", "stopped", "score", "trends", "found_by", "tie", "model_trends")} for o in sorted(orgs, key=rank)]}
    return report, request, key, state


# ---------------------------------------------------------------------------------------------
# session 169: the market research is the ERW's work; companies come from a connector
# ---------------------------------------------------------------------------------------------
#
# The owner's ruling of 8 October 2026: "The ERW does not search for companies. Companies, the deal funnel, the
# pipeline, success stories and investors come from PitchBook or Harmonic once a connector works." The report keeps
# scope and definitions, five trends each drawn with a real series, where capital goes (public sources only), policy
# (the policy monitor's tables first), risks, the incumbents the sources name, timing and the references. No point of
# view: it never argues who the winners are. Classification and extraction on the small model, writing on the run's
# Sonnet-class model with the literal-number check (build.check_numbers), RUN_USD 1.00.
#
# COMPANY_SEARCH is the one switch. False (the ruling): no web search for companies, no tie checks, no page fetch;
# the five connector tabs are placeholders until a provider's answer is pasted. True: the run as it was before this
# session (execute above, kept whole), reversible by this one line.

COMPANY_SEARCH = False
# Chain 825 (session 15201, Samuel's word of 10 December 2026: "Batteries are back for niches and questions"): the rules of
# 6 December that kept batteries and storage out of a report (no series, trend, company, round or sentence about them) stand
# off. They stay in the code behind this switch, so that a ruling the other way is one line.
BATTERIES_SHOWN = True
SMALL = "claude-haiku-4-5"         # the small model the site's gate and the Ask planner already use
REPORT_VERSION = 2
# What each stage of the market run may cost at most, rounded up from the small call measured on 9 October 2026 (the
# session's spend plan, runs/session169/spend_plan.md): the spend a stage must find under the run's ceiling before it starts
# Session 14500 (6 December 2026): a second research pass (the companies with their status and latest round, the last
# twelve months, the open questions) and the companies written by the run's writer model. The ceilings are set from the
# measured calls (a run of 5 December cost USD 0.37 in all) and still sum to no more than RUN_USD.
MARKET_USD = {"market research": 0.30, "market research companies": 0.25, "market structure": 0.13, "market structure rest": 0.14,
              "series pick": 0.04, "market write": 0.10, "policy pick": 0.03}
MARKET_STAGES = ("market research", "market research companies", "market structure", "market structure rest", "series pick", "market write", "policy pick")
# Session 14500: a run written from the research earlier runs kept (--research-from). It pays for no first or second
# reading pass, only for one short pass on what the kept research lacks; its two structure calls read the notes of
# several runs, so each may cost more than a plain run's. Measured on the runs of 6 December (a structure call about
# USD 3 a million tokens read and 15 written): three runs' notes and cited sources are about 49,000 tokens read.
# Chain 825: measured on the pooled runs of 10 December, each structure call cost about USD 0.14; the two ceilings are
# lowered so that the pass asking whether the companies still operate fits under the same USD 0.80.
POOLED_USD = {"market research gaps": 0.18, "market research companies alive": 0.06, "market structure": 0.22, "market structure rest": 0.20, "series pick": 0.02,
              "market write": 0.06, "policy pick": 0.03}
CONNECTOR_NOTE = "Connect PitchBook or Harmonic to fill this"
COMPANY_COLUMNS = ["Company", "What it sells", "Founders", "Stage", "Raised", "Investors", "Founded", "Location", "Signal", "Source"]
# The owner: "for the funnel: the MCJ workbook's columns". The workbook is not on this machine (session 169 looked);
# these stand in for its columns until it is, and the session's report says so.
FUNNEL_COLUMNS = ["Company", "What it sells", "Stage", "Funnel stage", "Date sourced", "Sourced by", "Next step", "Status", "Notes", "Source"]
CONNECTOR_TABS = {
    "landscape": COMPANY_COLUMNS, "funnel": FUNNEL_COLUMNS, "pipeline": COMPANY_COLUMNS,
    "success": ["Company", "What it sells", "Outcome", "Date", "Raised before", "Investors", "Source"],
    "investors": ["Investor", "Companies backed in this niche", "Lead in", "Latest round seen", "Source"],
}
NO_SERIES = "No real series that measures this trend was found in the warehouse or at the EIA, so it is not drawn."
# chain 825: the warehouse tables of power plants waiting to connect (the supply side), never a chart in a niche about loads
SUPPLY_TABLES = {"interconnection_durations_summary", "interconnection_queue_summary", "interconnection_agreements_by_grid", "interconnection_queue"}
_HOW_COUNTED = {"count", "mw", "mwt", "mwe", "gw", "mwh", "cumulative", "total", "sum", "simultaneous", "nonsimultaneous", "share", "pct"}


def measure_key(series_id):
    """Chain 845: what a series measures, without how it is counted: its table, its entity and its variable less the
    words of counting ("approved_count_cumulative" and "approved_mwt_cumulative" are both "approved")."""
    parts = str(series_id).split("|")
    var = "_".join(w for w in parts[-1].lower().split("_") if w not in _HOW_COUNTED)
    return "|".join(parts[:-1] + [var])


MIN_DRAWN = 2                   # session 14500: with this many trends drawn, the undrawn ones are left out of the report; chain 875 (datacenter
# try 8, run ac6036: two trends drawn from ERCOT's large loads and a third written with "Chart: none"; the brief's line 2 asks
# that every trend have a chart from a real series): 3 until then
# chain 875: a niche about a part of a fleet (its restarts, uprates, renewals, repowering), whose fleet-wide series are
# a neighbouring subject
PART_OF_FLEET = r"\b(?:restarts?|uprates?|relicens\w*|licen[cs]e renewals?|life extensions?|repower\w*|retrofits?)\b"


def whole_fleet(series_id):
    """Chain 875: a series of a whole fleet: its table or entity names the fleet, or its entity ends in all
    ("erw:nuclear_fleet_status|nuclear_fleet:US|reactors", "erw:eia_capacity_factors_annual|eia_epa_cf:nuclear:all|capacity_factor")."""
    parts = str(series_id or "").split("|")
    entity = parts[1] if len(parts) > 1 else ""
    # chain 875 (reader A of nuclear try 9: "Nuclear rose in 2025", US net generation from nuclear, all sectors, under a
    # niche of uprates and restarts): a fuel's whole generation of the country is the whole fleet's
    return bool(re.search(r"fleet", parts[0] + " " + entity, re.I) or re.search(r":all$", entity, re.I)
                or re.fullmatch(r"eia:generation:[A-Z]{2,4}", str(series_id or "")))

ARR = lambda items: {"type": "array", "items": items}      # noqa: E731
SCHEMA_M1 = obj({
    "scope": obj({"definition": S, "definition_sources": IDS,
                  "in_scope": ARR(obj({"item": S, "sources": IDS})),
                  "out_of_scope": ARR(obj({"item": S, "why": S})),
                  "sub_segments": ARR(obj({"name": S, "what": S, "sources": IDS})),
                  "definitions": ARR(obj({"term": S, "meaning": S, "sources": IDS}))}),
    "trends": ARR(obj({"title": S, "claim": S, "sources": IDS, "measure": S, "series": S})),      # series: chain 805, the [W..] id of the series the trend is about
    "timing": obj({"stage": {"type": "string", "enum": ["being installed", "deploying", "its parts stand at different stages"]},
                   "evidence": ARR(obj({"text": S, "sources": IDS})),
                   # session 14500: what changed in the last twelve months, each event dated and cited
                   "changed": ARR(obj({"date": S, "what": S, "sources": IDS}))}),
    "policy_fact": S, "policy_fact_sources": IDS,
    "open_questions": ARR(obj({"question": S, "why_open": S, "sources": IDS})),      # session 14500
})
# Session 14500: a company row says what the company is (listed or private) and, for a private one, its latest announced
# round where a source gives it. "Not stated" when the notes do not say; the SEC's list of tickers decides a listed one.
STATUSES = ("Public", "Private", "Subsidiary", "State-owned", "Government", "Nonprofit", "Not stated")
PLAYER = obj({"name": S, "kind": S, "status": {"type": "string", "enum": list(STATUSES)}, "ticker": S, "metric": S, "value": S, "as_of": S,
              "sources": IDS, "latest_round": S, "latest_round_sources": IDS})
SCHEMA_M2 = obj({"capital": tb.SCHEMAS["capital"], "incumbents": obj({"fact": S, "fact_sources": IDS, "players": ARR(PLAYER)}),
                 "risks": tb.SCHEMAS["risks"]})
SCHEMA_PICK = obj({"picks": ARR(obj({"trend": INT, "series_id": S, "why": S}))})
SCHEMA_WRITE = obj({"trends": ARR(obj({"n": INT, "fact": S, "title": S})), "timing": S, "capital": S, "incumbents": S})
# Chain 845 (both readers of nuclear try 4: a listing was "withdrawn on 25 September" in the company's row, "kept on
# file" in a risk and "postponed, and a later source reports it withdrew" in an open question; one sentence on a plant
# stood in six places): one event has one state, the latest the notes give, and a fact is said where it belongs.
ONE_STATE = ("An event that more than one place of your answer tells (a row, a risk, an open question, the list of the year) has one state, "
             "the latest the notes give: where a later passage supersedes an earlier one (a filing later withdrawn, a pause later lifted, "
             "a plan later closed), every place gives the later state as a fact with its date, and none gives the earlier state as today's "
             "or hedges it (\"a later source reports\"). Say a fact once, in the place it belongs; do not repeat a sentence across places. ")

SCHEMA_POLICY = obj({"fact": S, "actions": ARR(obj({"event_id": S, "why_it_matters": S}))})

NEUTRAL = ("The report is neutral: it describes the market and never argues which company or approach will win, never "
           "ranks companies and never recommends an investment.")
# chain 805 (session 12407): the house style (docs/brand.md), in the report's own sentences; a source's title or a
# quoted passage stays as it was published
HOUSE = (" In the report's own sentences write \"datacenter\" as one word, and money as USD before the figure with \"per\" for a rate (USD 600 per kW, USD 1.2 billion), never a dollar sign."
         " In a sentence write a date in words (29 October 2026, October 2026), never as 2026-10-29; a field named date or as_of holds"
         " YYYY-MM-DD, YYYY-MM or YYYY and nothing else. Never write a market size, a growth rate to a future year"
         " or any forecast of a market's value, whoever published it." + ("" if BATTERIES_SHOWN else " The report leaves batteries and energy storage out:"
         " no trend, company, round or sentence about them.") + " Never write \"the notes\", \"the sources\" or \"the niche\" as"
         " the subject of a sentence: state the fact itself."
         # chain 825 (session 15201), the verdict on run b8277f: "EDF's Section 1706 authority" read as the French utility
         " Write a body's or a program's name in full the first time (the Office of Energy Dominance Financing), never a bare"
         " abbreviation a reader could take for another body. A count of things (reactors, plants, units) changes by a number,"
         " never by a percent: write \"one more than in 2025\", never \"up 1.1%\"."
         # chain 825, the verdicts on runs 1a6cba and 53088e: "the same grid studies and upgrades govern datacenter loads" under
         # a series of generators' waits; "Uprates have added" over the whole fleet's capacity
         " A trend's title and Fact say what its series measures and nothing more: when the series measures a neighbouring"
         " thing (generators' time in a queue, the whole fleet's capacity), say what it measures and never that it measures,"
         " governs or was caused by the niche's own subject; a title gives no cause and no comparison its series cannot show.")
# Session 14500: which pages a careful investor trusts. The run of 6 December cited a seller of market reports the list
# of blocked hosts did not know, an options-flow site's blog and a company-profile aggregator.
GOOD_SOURCES = ("Cite the page that first reports a fact: the company's own announcement, a regulator, an agency, a national "
                "laboratory, a filing, a utility or grid operator, or the established business and trade press. Never cite a "
                "seller of market reports, a stock or options tip site, a company-profile aggregator, or a page that only "
                "summarises other pages; when only such a page gives a fact, search again for the page it came from.")

MARKET_RESEARCH = (
    "Research this niche for an investor who is new to it, with web search. Find and cite: (1) what the niche is exactly: "
    "its definition, what is in scope and what is out, its sub-segments, and the terms a newcomer needs; (2) the five "
    "trends that most shape it now, each with the measurable statistic that shows it (what is measured, by whom, the "
    "numbers over time), preferring trends that a public US statistic tracks over the years (the EIA's, an ISO's, the "
    "interconnection queues', the Census Bureau's) and naming that statistic; (3) where capital goes, from public sources only: federal and state programs, grants, loans, "
    "project finance, and funding rounds the press or the companies announced, with dates, amounts and who gave them; "
    "(4) the established companies (incumbents) the sources name as active in it; (5) the policy that bears on it; "
    "(6) the risks; (7) timing: whether the market is still being installed (research, pilots, first demonstrations) or "
    "already deploying at scale, with the evidence. " + NEUTRAL + " Do not search for lists of startups. " + GOOD_SOURCES + " Write notes: "
    "one fact per sentence, each cited, numbers exactly as the source gives them.")

# Session 14500 (6 December 2026, the owner's bar for a report a venture investor reads: the companies named are right,
# each with its true status and its latest round where a source gives it; what changed in the last twelve months is
# stated; the open questions are named). A second pass on the small model, after the market pass: it looks for what the
# first pass was not asked for. It still reads no licensed database and no report mill (the search's blocked hosts).
MARKET_RESEARCH_2 = (
    "Today is {today}. A first research pass on this niche has been made (its notes are below, for names and context only: "
    "do not repeat them). With web search, find and cite three more things. (1) What changed in this niche in the last "
    "twelve months, from {since} to today: decisions, permits, first deployments, contracts, financings, rule changes, "
    "closures, each with its date (month and year at least) and its number as the source gives it. (2) The companies "
    "active in the niche, the established ones and the newer venture-backed ones a source ties to the niche by what they "
    "sell: for each, whether it is listed on an exchange (which one, its ticker) or privately held, as the company or "
    "the press states it, and for a private company its latest announced funding round: the round's name, the amount, "
    "the month and year, and the lead investors, from the company's own announcement or the press. Quote the sentence "
    "that gives each. Never guess a status or a round; a company whose status no source states is written without one. "
    "State a status for every company the first pass's notes name: listed (the exchange and ticker), privately held, a "
    "subsidiary or joint venture (of whom), or owned by a state (which); search for the ones the notes leave without one. "
    "Cover the whole twelve months, the earlier half as well as the latest weeks: search for the niche's events of each "
    "half, and give each event's day or month, never the year alone. "
    # chain 930 (C104, reader b of geothermal try 5 of chain 930: a well blowout at Cape Station, reported 28 May 2026,
    # in neither the twelve months nor the risks)
    "Search too for an incident at one of the niche's plants, wells or sites in the twelve months (a blowout, a fire, "
    "an accident, a long outage), with its date. "
    # chain 930 (C98, both readers of curtailment try 5 of chain 930: "no venture or growth round of December 2025 or
    # later was found" for the companies that take up surplus power, while Antora Energy closed a Series C of USD 550
    # million on 30 July 2026)
    "For each sub-segment of the niche, search by the sub-segment's own words for the rounds of the twelve months of "
    "the private companies whose product serves it. "
    # chain 825 (session 15201, the verdicts on runs d29458 and b8277f: a listing of April, an IPO filing of July and the
    # year's largest offtake agreements were missing; a risk asked whether Congress would extend a credit it had kept a year before)
    "Search each company the first pass's notes name, by its name, for its last twelve months, the latest first: a listing "
    "or a filing to list (and whether that listing completed, was postponed or was withdrawn, with the date), a round or a "
    "loan, a construction start, a first operation, a supply or offtake agreement with a buyer (a technology company's "
    "power purchase agreement names the plant, the MW and the month). "
    # chain 930 (C34, reader a of RNG try 2 of chain 930: Montauk Renewables' credit facility of up to USD 200 million of
    # March 2026, in its own 10-Q, missing while a risk named the facility; the writer of the window read each listed
    # company's 8-Ks and 10-Qs and found the year's financings there)
    "For a listed company, read its own filings of the twelve months (a current report, a quarterly report) for its credit "
    "facilities, notes, preferred stock and sales of tax credits, each with its size, its lender or buyer and its date as "
    "the filing gives them. "
    # chain 930 (C78, both readers of curtailment try 4 of chain 930: "Black Hills Corp., NYSE: BKH", while it had
    # completed its merger with NorthWestern on 16 November 2026 and traded as Bright Horizon Energy, NYSE: HZN)
    "Read them too for a merger, a new name or a new ticker that took effect in the year, with its date: the company is "
    "written by its name and ticker of today, its former name beside it. "
    # chain 930 (C46, both readers of EV try 4 of chain 930: Revel written as independent "as of" February 2025, while it
    # had agreed on 26 May 2026 to combine with Voltera and was part of Voltera from 30 June 2026)
    "For a private company, read its own news of the twelve months for a merger, an acquisition or a new owner, with the "
    "date it closed; a company merged or bought is written as part of its new owner from that date. "
    # chain 930 (C99, both readers of curtailment try 5 and of geothermal try 5 of chain 930: Avantus's latest round
    # "not disclosed" while it closed a USD 1.05 billion corporate credit facility in August 2026; XGS Energy's Series A
    # of May 2024 given as its latest while a USD 13 million round followed in March 2025); with C54, the latest round
    # stays a round of equity and a credit facility a capital row
    "Read each private company's own news page, the newest first, for every financing it announced, with its date: its "
    "latest round of equity of any year (a seed, a Series, a bridge of shares or convertible notes), and its credit "
    "facilities and loans of the twelve months. "
    # chain 930 (C102, both readers of geothermal try 5 of chain 930: Fervo Energy shown through its listing of May
    # 2026, while a short seller's report of 6 October 2026 sent its shares 46% below the offering price and a
    # securities class action followed on 19 November)
    "For a company that listed its shares in the twelve months, find its share price of today against its offering "
    "price, and any short seller's report or securities class action against it, each with its date. "
    # chain 930 (C49, both readers of uranium try 2 of chain 930: Centrus's target of 96 cascades of 8 December 2026,
    # Cameco's agreement to buy GLE's output and the HALEU contracts of September to November, none yet in a quarterly
    # report, missing)
    "For each company named, read its own news releases of the last sixty days, which no quarterly report yet holds, "
    "for a contract, a plant's start or stop, a purchase or a new target, each with its date. "
    # chain 825 (the verdicts on run 1a6cba: "32 uprates expected through 2026" was the regulator's 32 applications expected
    # through 2032; the uprate suppliers, where venture money enters, were absent)
    "Where the niche's projects pass through a regulator or an agency with its own published list or count (applications "
    "expected, under review, approved), cite that list itself, with its date and the period it covers. Name the suppliers "
    "the niche buys from (equipment, fuel, engineering and services) as well as the companies that own or operate, and the "
    "privately held ones among them. "
    "(3) The open questions the sources themselves raise about this market: what is not yet known or not yet decided. "
    "(4) The law as it stands today: the federal and state laws, tax credits, loan authorities and rules in force that bear "
    "on the niche, each with the date it was enacted or last changed, so that no question a law has since answered is "
    "written as open; "
    # chain 930 (C103, both readers of geothermal try 5 of chain 930: the act of 3 December 2026, with nine sections on
    # geothermal leasing and permits, missing from Policy, which held a docket of 2024 and a state bill of 2025)
    "every federal or state law signed from {since} to today, read in its enacted text for its sections on the niche, "
    "with the day it was signed; "
    # chain 930 (C34, both readers of EV try 3 of chain 930: the charger credit (30C), ended for property placed in service
    # after 30 June 2026, was missing from Policy, Risks and the twelve months)
    "and every credit, grant program or rule bearing on the niche that ended, expired or was repealed from {since} to "
    "today, with the date it ended as the law or the agency gives it. "
    + NEUTRAL + " " + GOOD_SOURCES + " Write notes: one fact per sentence, each cited, numbers and dates exactly as the source gives them.\n\n"
    "The first pass's notes:\n{notes}")

MARKET_SERIES = (
    " Chain 805: choose the five trends among the activities the niche serves or depends on that one of the public series below measures over the years (its generation, capacity, drilling, queue, demand, price or emissions), and for each find what the sources say about that activity and why it matters to the niche, with numbers as the sources give them. Name the series by its id (for example W3). The list names series; it is not a source and holds no number.\n\nThe series:\n")

def ask_json(r, what, system, user, schema, model=None, max_tokens=8000):
    """One call that answers JSON in the schema given, charged to the run (the cost ledger records it too)."""
    m = model or r.model
    resp = r.client.messages.create(
        model=m, max_tokens=max_tokens, system=system, messages=[{"role": "user", "content": user}],
        output_config={**({} if "haiku" in m else {"effort": "medium"}), "format": {"type": "json_schema", "schema": schema}})
    r.charge(resp, what, model)
    if resp.stop_reason != "end_turn":
        raise RuntimeError(f"{what}: stop_reason {resp.stop_reason}")
    return json.loads(next(b.text for b in resp.content if b.type == "text"))


def plain_num(v):
    """A value as the table holds it: never in exponent form, never rounded."""
    return str(int(v)) if float(v).is_integer() else f"{v:.6f}".rstrip("0").rstrip(".")


def browse_url(s):
    """The address a reader may open for a series: the publisher's own browser page (the API needs a key)."""
    if s["source"] == "EIA" and s["url"].startswith("https://api.eia.gov/v2/"):
        route = s["url"].split("?", 1)[0][len("https://api.eia.gov/v2/"):].rstrip("/")
        route = route[:-len("/data")] if route.endswith("/data") else route
        return "https://www.eia.gov/opendata/browser/" + route
    if s["source"] == "FRED" and s["url"].startswith(sr.FRED_CSV):      # session 175: the series' own page, as FRED's citation names it
        return "https://fred.stlouisfed.org/series/" + s["url"][len(sr.FRED_CSV):]
    return s["url"]


def us_geo(geography):
    """Chain 805: is the geography asked for the United States (or not given)? Then the US series are offered first."""
    g = (geography or "").strip().lower()
    return not g or bool(re.search(r"(?<![a-z])(us|u\.s\.?|usa|united states|america)(?![a-z])", g))


def pick_series(r, trends, cat, log):
    """The classification call: one catalog id a trend, or none. Ids not in the catalog are none."""
    ids = {e["id"] for e in cat}
    trend_lines = "\n".join(f"{n}. {t['title']}: {t['claim'][:300]} (what would measure it: {t.get('measure', '')[:200]})" for n, t in enumerate(trends, 1))
    got = ask_json(r, "classify: a series for each trend", (
        "You match each trend of a market report to at most one statistical series from a catalog. Pick the series that "
        "measures the trend itself, or else the activity in the niche's own market that the trend is about (for example US "
        "geothermal generation for a trend about geothermal deployment, or US natural gas vented and flared for a trend "
        "about methane emissions from oil and gas), in the United States or for the whole market. Answer \"none\" when no "
        "series in the catalog is about the same activity: a series about something else is never picked to fill a gap. "
        "When an ERW series and an outside series fit equally, pick the ERW one. Use each series for one trend at most. "
        # chain 825 (both readers of datacenter try 2: two of four charts were power plants waiting in a queue)
        "A series of the supply side (power plants, generators waiting to connect) is not about the demand side (large "
        "loads, datacenters, customers waiting for power), and is never picked for a trend about it, nor the other way round."),
        f"Trends:\n{trend_lines}\n\nCatalog (id | publisher | title | unit | frequency; span):\n{sr.lines(cat)}", SCHEMA_PICK, max_tokens=2000)      # session 14500: the run's model
    out, used = {}, set()
    for p in got.get("picks") or []:
        n, sid = p.get("trend"), (p.get("series_id") or "").strip()
        if isinstance(n, int) and 1 <= n <= len(trends) and sid in ids and sid not in used:
            out[n] = {"id": sid, "why": clean(p.get("why", ""))[:300]}
            used.add(sid)
    log(f"  series picked: {', '.join(f'trend {n}: {v['id']}' for n, v in sorted(out.items())) or 'none'}")
    return out


def write_missing(w, drawn):
    """What a writing answer lacks, in words ("" when it is whole): a Fact for each drawn trend, none broken off, the timing."""
    facts = {x.get("n"): (x.get("fact") or "").strip() for x in w.get("trends") or []}
    lacks = [f"no Fact for trend {n}" for n in drawn if len(facts.get(n, "")) < 30]
    lacks += [f"the Fact of trend {n} breaks off" for n, f in facts.items() if f.endswith("...") or f.endswith(chr(0x2026))]
    if len((w.get("timing") or "").strip()) < 20:
        lacks.append("no timing sentence")
    return "; ".join(lacks)


SCHEMA_WORDS = obj({"series_words": ARR(S), "tables": ARR(S)})
_BROAD_WORDS = {"energy", "power", "electricity", "electric", "total", "annual", "monthly", "us", "national", "data", "market", "price", "prices", "cost", "costs"}


# chain 825 (transmission run 160bf1: a US niche was offered and picked the UK's interconnector flows, Eurostat, Germany's
# SMARD and Spain's REE): the publishers outside the US, by the first word of a table's name, and the world tables
NON_US_TABLE = re.compile(
    r"^(abs|aeso|amm|aneel|arse|arsel|asli|asub|bchydro|bcrp|bfe|cbs|cea|ceb|cence|censtatd|cer|cisos|cosit|cso|csp|czso|derk|"
    r"desnz|destatis|dfe|dosm|dst|econtrol|edf|eec|eehc|eles|elexon|emi|enercal|energinet|ens|epe|epra|erb|erc|eru|esco|eso|"
    r"eurostat|ewa|gastat|gfz|grenada|hagstofa|hagstova|hops|ieso|ilr|imf|ine|inseed|instat|irena|je|kpx|makstat|nawec|nbs|"
    r"ncsi|nsi|nso|nspower|nve|ons|ope|owid|pse|ree|ren|rte|sbs|scb|siea|singstat|slu|smard|sne|sors|ssb|stat|statai|statat|"
    r"statbank|statbel|statcan|statec|statee|statfi|statgl|statnett|statsbots|statsmu|svk|vmme|wb|zimstat)_|^eia_world_")


def table_list(cat, us=False):
    """The warehouse tables of a catalog, each with what it holds (its header's first line), for the table pick; for a
    US niche, no table of a publisher outside the US (chain 825)."""
    names = sorted({e["table"] for e in cat if e.get("source") == "ERW" and e.get("table") and not (us and NON_US_TABLE.search(e["table"]))})
    return [(n, table_about(n)[:170]) for n in names]


def from_tables(cat, tables, words_text, us, per=8):
    """The series of the picked tables, in the pick's order: all of a small table, else its US-wide series and those
    that share the most words with the niche, `per` a table."""
    want, out = sr._words(words_text), []
    for name in tables:
        sub = [e for e in cat if e.get("table") == name]
        if len(sub) > per:
            def score(e):
                have = sr._words(f"{e.get('entity', '')} {e.get('variable', '')} {e.get('title', '')}")
                wide = 1 if us and re.search(r"(^|[^a-z])(us|usa|nus|national)([^a-z]|$)", str(e.get("entity", "")).lower()) else 0
                return (-wide, -len(want & have), -e.get("n", 0), e["id"])
            sub = sorted(sub, key=score)[:per]
        out += sub
    return out


def series_words(r, niche, log, tables=(), geography=""):
    """Up to twelve single words that the titles of public series about the niche's own activity, and the activity it
    serves or depends on, would hold, closest first; [] when the call fails (the niche's own words are then used
    alone, as before). One call on the small model, charged to the run."""
    try:
        got = ask_json(r, "classify: the words of the niche's series", (
            "A market report on a niche of the energy system draws public statistical series: yearly or monthly figures from "
            "the EIA, grid operators, Berkeley Lab's interconnection queue data, the NRC and the like. Name up to twelve single "
            "lowercase words that the titles of the series measuring this niche's own activity, and then the activity it serves "
            "or depends on, would contain, closest first. For example, for \"grid-enhancing technologies for transmission\": "
            "transmission, congestion, curtailment, curtailed, interconnection, queue, durations, wind, solar. Never a broad word "
            "(energy, power, electricity, total, price) and never a company's name. Then, in tables, name up to six of the "
            "tables listed below, by their names exactly, whose series measure this niche most directly: a table of the "
            "niche's own activity first (for datacenter grid access, a table of large loads connecting before a table of "
            "power plants waiting in a queue), then tables of what it serves or depends on. Name no table that bears on "
            "the niche only loosely; an empty list is a fair answer."),
            f"Niche: {niche}\nGeography: {geography or 'any, US first'} (name only tables of that geography's data)\n\n"
            "Tables (name: what it holds):\n" + ("\n".join(f"{n}: {a}" for n, a in tables) or "none"),
            SCHEMA_WORDS, model=SMALL, max_tokens=500)
    except Exception as exc:      # noqa: BLE001  the run goes on with the niche's own words
        log(f"  series words: the call failed ({type(exc).__name__}: {str(exc)[:120]}); the niche's own words are used alone")
        return [], []
    words = []
    for w in got.get("series_words") or []:
        w = re.sub(r"[^a-z0-9]", "", str(w).lower())
        if len(w) >= 3 and w not in _BROAD_WORDS and w not in words:
            words.append(w)
    known = {n for n, _ in tables}
    picked = [str(x).strip() for x in got.get("tables") or [] if str(x).strip() in known]
    picked = list(dict.fromkeys(picked))[:6]
    log(f"  series words: {', '.join(words[:12]) or 'none'}")
    log(f"  tables picked for the niche: {', '.join(picked) or 'none'}")
    return words[:12], picked


MARKET_RESEARCH_GAPS = (
    "Below are research notes kept from earlier runs on this niche, newest first. Today is {today}. Do not repeat them. With at "
    "most six searches, find only what they lack, in this order: (1) for each privately held company the notes name with no "
    "funding round, or with a round cited only to a blog or a list, its latest announced round (name, amount, month, lead "
    "investors) from the company's own release or the established press; (2) a company the notes call private or planning a "
    "listing that has since listed, or has filed to list, with the exchange, the ticker and the date, and whether a listing "
    "filed or launched was completed, postponed or withdrawn; (3) what happened in the "
    "niche in the last twelve months that the notes do not hold, the latest sixty days first (a licence or permit, a "
    "construction start, a first operation, a loan or award, a round, a listing, a supply or offtake "
    "agreement with a buyer, an acquisition of a company in the niche, and any order of a governor, a regulator or a grid "
    "operator that paused, froze or lifted connections, approvals or permits in the niche, a grid operator's market design "
    "going live that changes how the niche is paid, a federal agency's guidance on a credit, and a tariff that took effect, "
    "each with its day and whether it is "
    "still in force today), each with its day; (4) for each risk or open question the notes raise about a law, a credit "
    "or a loan authority, the law as it stands today, with its date; (5) the largest private rounds of the last twelve "
    "months in each sub-segment the notes name, whether or not the notes name the company (name, amount, month, lead "
    "investors); (6) for each company the notes name, whether it still operates today or has shut down, entered liquidation "
    "or bankruptcy, or been acquired, with the date; and for a law signed in the twelve months what its "
    "text provides, from the law's text or the established press, not from a page written before it was signed (chain 825). One search "
    "can serve several companies (name two or three in it). Cite the page that first reports each fact: the company's "
    "release, an agency's release or the established press, never a blog, a stock-tip letter or a list of companies. Write "
    "one short dated passage for each fact found, with its figures exactly as the source gives them, and write nothing about "
    "a fact you did not find.\n\nThe notes:\n{notes}")


MARKET_RESEARCH_ALIVE = (
    "Below are research notes on a niche of the energy system. Today is {today}. With at most three searches, find for the "
    "privately held companies the notes name, those whose newest dated fact in the notes is the oldest first, whether each "
    "still operates today, or has shut down, ceased operations, entered liquidation or bankruptcy, or been acquired, and "
    "the date. One search can serve two or three companies. Cite the established press or the company's own page. Write "
    "one short dated passage for each company found to have stopped operating or to have been acquired, naming the company "
    "in the passage, and write nothing about a company still operating or one you did not find.\n\nThe notes:\n{notes}")


# Chain 845 (all four readers of datacenter and storage try 4: the sub-segment the report called the largest had no
# company; the run of storage try 5 named Jupiter Power, NextEra Energy Resources, Vistra Energy, Arevon and Georgia
# Power Company as the owners of the batteries, and each row was left out because no source stated its status). The
# second research pass already searches the status of each company the first pass names; kept research is not searched
# again, so the companies the structure call names without a status had none looked for. One short pass looks for
# theirs alone: it finds no company (the ruling of 8 October stands), only what a page says a named company is.
STATUS_SEARCH = (
    "Today is {today}. Research notes on a niche of the energy system name the companies below and do not say what each "
    "is. For each, find with web search the sentence, on the company's own page, its owner's page, a regulator's page or "
    "the established press, that says it: listed on an exchange (which exchange, its ticker), privately held (and who "
    "owns or backs it, where the page says), a subsidiary or unit of another company (which), or owned by a state. One "
    "search can serve a company; search by its name. For each company write its name and quote that sentence word for "
    "word, with its citation. "
    # chain 930 (C79, both readers of time to connect try 4 and of curtailment try 4 of chain 930: GridUnity, Grid United,
    # Arevon, MN8 Energy and BHE Montana "Not stated"; the readers found each private, or its parent, on the company's
    # own releases and in the SEC's records)
    "Read also the closing paragraph of the company's own latest release (its \"About\" paragraph), which names its owner "
    "or its backers, and the SEC's EDGAR record of its filings (a Form D is a private company's sale of shares; a filer "
    "with no ticker is not listed). "
    "Never guess and never answer from memory: a company for which no page says it is written "
    "as \"no page found\".\n\nThe companies:\n{names}")
SCHEMA_STATUS = tb.obj({"companies": {"type": "array", "items": tb.obj({
    "name": tb.S_STR, "status": {"type": "string", "enum": ["Public", "Private", "Subsidiary", "State-owned", "no page found"]},
    "owner": tb.S_STR, "ticker": tb.S_STR, "sources": {"type": "array", "items": tb.S_STR}})}})
_OWNED = (r"privately[- ](?:held|owned)|\bprivate(?:ly)? (?:company|developer|owner|operator|firm)|portfolio company|[- ]backed\b|\bbacked by\b|"
          r"\bowned by\b|-owned\b|private equity|\bfunds? managed by\b|\bsubsidiar(?:y|ies)\b|\b(?:unit|arm|division|affiliate|part) of\b|wholly[- ]owned|"
          r"\bparent company\b")
_STATUS_WORDS = {
    "Private": re.compile(_OWNED, re.I),
    "Subsidiary": re.compile(_OWNED, re.I),
    "State-owned": re.compile(r"state[- ]owned|\bowned by the (?:state|government|province|kingdom|republic)\b|government[- ]owned|sovereign", re.I),
}
# a passage that says another party bought or owns the company says so with the company after the verb
_BOUGHT = r"\b(?:buys|bought|acquires|acquired|snaps up|acquisition of|completes? (?:its )?(?:purchase|acquisition) of|also owns|owns|sells)\b[^.;]{{0,90}}\b{head}\b"
_LISTED = (r"\((?:NYSE|Nasdaq|NASDAQ|NYSE American)\s*:\s*([A-Z]{1,5})\)|\b(?:NYSE|Nasdaq|NASDAQ)\s*:\s*([A-Z]{1,5})\b|"
           r"listed on the (?:New York Stock Exchange|Nasdaq[\w ]*)[^.]{0,60}?(?:symbol|ticker)[^A-Za-z]{0,6}([A-Z]{1,5})\b")
_MONTH_WORDS = {"January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December", "The", "This", "That"}


def stage_twin(part, iso, ids, events):
    """The stage's event a Risk's dated sentence tells of: one of the same month (by its month alone, or on the same
    day) that shares a page with the Risk and the most names with the sentence (one at least), else None."""
    caps = lambda t: set(re.findall(r"\b[A-Z][A-Za-z]{2,}\b", t or "")) - _MONTH_WORDS      # noqa: E731
    best, n = None, 0
    for y in events:
        if y["date"][:7] != iso[:7] or (len(y["date"]) > 7 and y["date"] != iso) or not set(y.get("ids") or []) & set(ids or []):
            continue
        k = len(caps(y.get("what")) & caps(part))
        if k > n:
            best, n = y, k
    return best


def day_from_own_text(changed, log):
    """A line the list holds by its month whose own sentence names a day of that month ("ordered ... on 14 October
    2026") is listed on that day (datacenter run 41dc6a: the same order stood on 2026-10 and, from a Risk, on 2026-10-14)."""
    for x in changed:
        if len(x["date"]) != 7:
            continue
        for d, mon, y in re.findall(r"\bon (\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December) (\d{4})\b", x["text"]["text"]):
            iso = dt.datetime.strptime(f"{d} {mon} {y}", "%d %B %Y").date().isoformat()
            if iso[:7] == x["date"]:
                log(f"    last twelve months: a line of {x['date']} names its own day; listed on {iso}: {x['text']['text'][:80]!r}")
                x["date"] = iso
                break
    return changed


def no_remark_parts(investors):
    """Chain 845 (storage run 9406ae, a Capital row's investors: "HSBC (arranged the debt facility); equity investors not
    named in this passage"): a part of the cell that is the writer's remark about its notes names no one and is taken out."""
    if not isinstance(investors, str):
        return investors
    parts = [p.strip() for p in investors.split(";")]
    kept = [p for p in parts if p and not re.search(r"\bnot (?:named|stated|given|disclosed|identified)\b|\bthis passage\b|\bthe (?:notes|passages?|sources?)\b", p, re.I)]
    return "; ".join(kept) if len(kept) != len(parts) else investors


_QUANTITY_WORDS = {"two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "several", "many", "most", "major", "all",
                   "some", "multiple", "various", "numerous"}
_STOP_WORDS = {"the", "a", "an", "of", "to", "in", "on", "and", "for", "with", "by", "at", "its", "their", "from", "as", "or", "that",
               "is", "was", "were", "be", "has", "have", "had", "it", "this", "into", "up", "per", "than", "about"}
_TITLE_WORDS = {"The", "Governor", "Governor-elect", "President", "Democrat", "Republican", "Senator", "Secretary", "Chairman", "Chair",
                "Corp", "Corp.", "Inc", "Inc.", "Co", "Co.", "LLC", "Ltd", "Corporation", "Company", "of", "and", "&"}


def _maker(text):
    """The last two names of the run of capitalized words a line opens with, less titles and company endings ("Texas
    Governor Greg Abbott" and "Governor Greg Abbott": ("Greg", "Abbott"); "Vistra Corp.": ("Vistra",))."""
    run = []
    for w in re.findall(r"[\w.'&-]+", text or ""):
        if w[:1].isupper() or w in ("of", "and", "&"):
            run.append(w)
        else:
            break
    names = [w.rstrip(".") for w in run if w not in _TITLE_WORDS and w.rstrip(".") not in _TITLE_WORDS]
    return tuple(names[-2:])


_DONE = re.compile(r"\b(?:\w{3,}ed|said|told|signed|won|made|set|put|held|took|gave|chose|led|sold|bought|began|wrote|found|met|ran|paid)\b", re.I)


def is_plan(text):
    """A sentence whose maker only will act ("Commission Staff will present a recommended adoption order ..."): "will"
    among its first fourteen words, and no word of an act done before it ("Google announced it will acquire" is the
    announcement, an event)."""
    m = re.search(r"\bwill\b", text or "")
    if not m or len(re.findall(r"\S+", text[:m.start()])) > 14:
        return False
    return not _DONE.search(text[:m.start()])

_CITED = re.compile(r",? (?:according to|as stated in|per) (?:the|its) (?:cited |quoted )?(?:passages?|pages?|sources?|excerpts?)(?=[.;,]|$)", re.I)


def _own_words(line):
    """A line's words of five letters or more in lower case, not small words."""
    return {w for w in re.findall(r"[a-z][a-z'-]{4,}", line["text"]["text"]) if w not in _STOP_WORDS}


def one_line_an_event(changed, log):
    """Chain 845 (storage run 9406ae: the flare-up at Moss Landing stood twice in the year's list, once on its day from
    a Risk's sentence and once on its month from the stage's): two lines of one month that open with the same eight
    words are one event; the line with the whole day stays, with the other's sources."""
    out = []
    words = lambda t: re.findall(r"[\w'-]+", t.lower())      # noqa: E731

    def same(x, y):
        a, b = words(x["text"]["text"]), words(y["text"]["text"])
        if y["date"][:7] != x["date"][:7]:
            return False
        if len(a) >= 8 and a[:8] == b[:8]:
            return True
        # chain 875 (reader B of datacenter try 6, "two events are listed twice", and try 7's list: "Texas Governor Greg
        # Abbott ordered the state's environmental regulator to halt..." in September beside the same order of 21
        # September; "Five grid operators filed proposals..." beside "Major grid operators filed proposals..." in November):
        # a line of the month alone that opens with the same six words as a line of a day in that month is that day's
        # event; and two lines that open with a word of number or quantity followed by the same four words are one event
        if (len(x["date"]) == 7) != (len(y["date"]) == 7) and len(a) >= 6 and a[:6] == b[:6]:
            return True
        if len(a) >= 5 and len(b) >= 5 and a[0] in _QUANTITY_WORDS and b[0] in _QUANTITY_WORDS and a[1:5] == b[1:5]:
            return True
        # try 7 again: "Most major US grid operators filed proposals on 13 and 16 November" (the model's line, of the 16th)
        # and "Five grid operators filed proposals on November 13 and 16" (the stage's, of the month), on the same pages: two
        # lines citing a page in common and sharing four words in a row in lower case, three of them not small words
        # both readers of datacenter try 7 (5 and 5): "Texas Governor Greg Abbott announced a moratorium ... until regulatory
        # agencies audit" (3 August) beside "Governor Greg Abbott directed the Public Utility Commission of Texas and ERCOT to
        # complete a verification and audit" (August), and the Commission's show cause orders (18 June) beside "the Commission
        # found that major grid operators' rules ... appeared to be inadequate" (June): a line of the month alone by the
        # same maker as a line of a day in that month, sharing two words of their own, is that day's event; and two lines
        # of the month alone, each naming the other's maker ("Vistra ... with Meta Platforms", "Meta ... deals with Vistra")
        ax, ay = _maker(x["text"]["text"]), _maker(y["text"]["text"])
        if ax and ay and (len(x["date"]) == 7) != (len(y["date"]) == 7) and ax == ay and len(_own_words(x) & _own_words(y)) >= 2:
            return True
        if ax and ay and ax != ay and len(x["date"]) == 7 and len(y["date"]) == 7 \
                and re.search(rf"\b{re.escape(ax[-1])}\b", y["text"]["text"]) and re.search(rf"\b{re.escape(ay[-1])}\b", x["text"]["text"]):
            return True
        # (both open with the same word, or both with a word of quantity: "Meta signed a power purchase agreement" and
        # "Google signed a power purchase agreement" on one roundup's page are two events; the four words stand among the
        # first eight of each)
        if (a[:1] == b[:1] or (a[:1] and b[:1] and a[0] in _QUANTITY_WORDS and b[0] in _QUANTITY_WORDS)) \
                and set(x["text"].get("sources") or []) & set(y["text"].get("sources") or []):
            runs_ = lambda t: {tuple(ws[i:i + 4]) for ws in [re.findall(r"[\w'-]+", t)] for i in range(min(len(ws) - 3, 5))}      # noqa: E731
            return any(all(w.islower() for w in r_) and sum(w not in _STOP_WORDS for w in r_) >= 3
                       for r_ in runs_(x["text"]["text"]) & runs_(y["text"]["text"]))
        return False

    for x in changed:
        # chain 975 (time to connect: two orders of one day on two grids' fast tracks merged; EV: an agreement merged with an
        # outlook): two events the store holds apart are two
        twin = next((y for y in out if not (x.get("ev") and y.get("ev")) and same(x, y)), None)
        if twin is None:
            out.append(x)
            continue
        figures = lambda z: len(re.findall(r"\d+", z["text"]["text"]))      # noqa: E731
        keep_, drop = ((x, twin) if (len(x["date"]), figures(x)) > (len(twin["date"]), figures(twin)) else (twin, x))
        keep_["text"] = dict(keep_["text"], sources=list(dict.fromkeys(keep_["text"]["sources"] + drop["text"]["sources"])))
        out[out.index(twin)] = keep_
        log(f"    last twelve months: one event on two lines ({drop['date']} and {keep_['date']}); the line with the day, else with more figures, stays: {keep_['text']['text'][:80]!r}")
    return out


STATUS_USD = 0.15      # what the status pass may cost: one short search on the small model and one small call


def no_status_names(m2):
    """The companies the structure call named and gave no status ("Not stated", or none of the statuses)."""
    return [clean(p.get("name") or "") for p in (m2.get("incumbents") or {}).get("players") or []
            if clean(p.get("status") or "") in ("", "Not stated") or clean(p.get("status") or "") not in STATUSES]


def _head(name):
    return next((w for w in re.findall(r"[A-Za-z][\w&-]+", name) if len(w) >= 4 and w.lower() not in _GENERAL_WORDS), "")


def status_read(name, x, sources, pool=()):
    """What the status pass found for one company, kept only where a passage says it: a passage of the pages the answer
    cites, else of the pass's other pages (pool, their ids), names the company and holds the words of the status
    (privately held, backed by, a subsidiary of, owned by; another party that bought or owns it, the company after the
    verb), or the company's ticker beside an exchange. Returns {"status", "owner", "ticker", "sources"} or None. Public
    is never taken from here: the ticker goes to the SEC list's check, which decides."""
    head, status = _head(name), x.get("status")
    if not head or status not in ("Public", "Private", "Subsidiary", "State-owned"):
        return None
    by_id = {s["id"]: s for s in sources.values()}
    bought = re.compile(_BOUGHT.format(head=re.escape(head)), re.I)
    for i in list(dict.fromkeys(list(x.get("sources") or []) + list(pool))):
        s = by_id.get(i)
        for passage in ([s.get("title") or ""] + list(s.get("cited") or [])) if s else []:
            if not re.search(rf"\b{re.escape(head)}\b", passage, re.I):
                continue
            if status == "Public":
                m = re.search(_LISTED, passage)
                tick = next((g for g in m.groups() if g), "") if m else ""
                if tick and clean(x.get("ticker") or "").upper().endswith(tick):
                    return {"status": "", "owner": "", "ticker": tick, "sources": [i]}
                continue
            if _STATUS_WORDS[status].search(passage) or (status != "State-owned" and bought.search(passage)):
                owner = clean(x.get("owner") or "")
                owner = owner if owner and _head(owner) and re.search(rf"\b{re.escape(_head(owner))}\b", passage) and len(owner.split()) <= 6 else ""
                return {"status": status, "owner": owner, "ticker": "", "sources": [i]}
    return None


def status_pass(r, names, sysm, log, today=None, search=True):
    """One short search for what each named company is, and one small call that reads the answers; status_read keeps
    what a passage says. search False: no search, the run's own pages that name the companies are read (a pass paid for
    once is read again for nothing). Returns {name: {...}}; the new pages are sources of the run."""
    names = list(dict.fromkeys(n for n in names if n))[:8]
    if not names:
        return {}
    today = today or dt.date.today()
    notes = ""
    if search:
        notes = r.research("research: what the companies without a status are", sysm,
                           STATUS_SEARCH.format(today=day_words(today.isoformat()), names="\n".join(f"- {n}" for n in names)), min(8, len(names) + 2),
                           erw_tools=False, model=SMALL)
    heads = [h for h in (_head(n) for n in names) if h]
    naming = re.compile(r"\b(?:" + "|".join(re.escape(h) for h in heads) + r")\b", re.I) if heads else None
    pool = [s for s in r.sources.values() if naming and any(naming.search(c or "") for c in [s.get("title") or ""] + list(s.get("cited") or []))]
    if not pool:
        log(f"    companies without a status: {len(names)} asked; no page of the run names one of them")
        return {}

    def lines(s):
        told = [clean(c)[:400] for c in (s.get("cited") or []) if naming.search(c or "")][:3]
        return f"{s['id']} | {clean(s.get('title') or '')[:140]} | " + " / ".join(told)
    pages = "\n".join(lines(s) for s in pool)
    try:
        got = _status_answers(r, names, notes, pages)
    except Exception as exc:      # the rows stay as they were: a report is never lost for this pass
        log(f"    companies without a status: the answers could not be read ({type(exc).__name__}); nothing is taken")
        return {}
    found = {}
    for x in got.get("companies") or []:
        name = next((n for n in names if tb.corp_keys(n) & tb.corp_keys(clean(x.get("name") or ""))), None)
        hit = status_read(name, x, r.sources, [s["id"] for s in pool]) if name else None
        if hit:
            found[name] = hit
            log(f"    company {name}: a page says what it is: {hit['status'] or 'listed, ' + hit['ticker']}"
                f"{' (' + hit['owner'] + ')' if hit['owner'] else ''} [{', '.join(hit['sources'])}]")
        elif name:
            log(f"    company {name}: the status pass gave {x.get('status')!r}; no passage says it; nothing is taken")
    return found


def _status_answers(r, names, notes, pages):
    return ev.ask_json(r, "companies without a status: the answers read",
                      "You read the titles and passages of pages that name companies. For each company asked about, give the status those "
                      "titles and passages state: Public (listed on an exchange, with its ticker), Private (privately held; also when the "
                      "page says an investor, a fund or an asset manager bought, owns or backs it: owner is that party), Subsidiary (an "
                      "operating company owns it: owner is that company), State-owned, or \"no page found\" when no title or passage says "
                      "it. A title counts as the page's own words. sources: the ids of the pages that say it. Use nothing you know beyond "
                      "the titles and passages.",
                      f"Companies: {'; '.join(names)}\n\n" + (f"Notes of the search:\n{notes[:6000]}\n\n" if notes else "")
                      + f"Pages (id | title | passages that name a company):\n{pages[:30000]}",
                      SCHEMA_STATUS, model=SMALL, max_tokens=2000)


_STATUS_LIST = re.compile(r"^(?:Expected|Pending|Approved) Applications for\b|^Status of .*\bApplications\b")
STATUS_GET = None      # tests: the transport of pages.fetch_run


def status_lists(pairs, log, get=None):
    """Chain 875 (both readers of nuclear try 8: "three applications expected in 2026" and "Constellation's first extended
    uprate application expected Q4 2026" came from an undated search snippet of the NRC's list of expected applications;
    the list as it read that day showed none in 2026 and Constellation's first in Q1 2027): a list a government publisher
    keeps current (its expected, pending or approved applications), carried from an earlier run's research, is read again
    in code (pages.fetch_run: robots.txt first and obeyed, one plain GET) and carried as it reads today, from its title on.
    Returns {url: today's text, or "" when the page gave none}, for the pairs (url, title) that name such a list."""
    want = [(u, t) for u, t in pairs if _STATUS_LIST.search(t or "") and re.search(r"\.gov$", pg.host_of(u) or "")]
    if not want:
        return {}
    store = {"pages": {}, "robots": {}}
    try:
        pg.fetch_run(store, [u for u, _ in want], "status-lists", dt.date.today().isoformat(), log=log, get=get or STATUS_GET, max_run=8)
    except Exception as exc:      # a failure is every list's: none is carried from its old copy
        log(f"  status lists: the pages could not be read ({type(exc).__name__}: {str(exc)[:160]}); none is carried")
        return {u: "" for u, _ in want}
    out = {}
    for u, title in want:
        p = store["pages"].get(u) or {}
        text = p.get("text") or "" if pg.holds_good(p) else ""
        at = text.rfind(title) if title else -1
        body = re.sub(r"\s*\n\s*", " | ", (text[at:] if at >= 0 else text).strip())[:3000]
        out[u] = f"{body} (read on {day_words(dt.date.today().isoformat())})" if body else ""
        log(f"  status list {title!r}: {'read as it stands today, ' + str(len(body)) + ' characters' if body else 'no text today; not carried'}")
    return out


def pooled_research(r, paths, log, max_chars=76000):
    """Session 14500: the research earlier runs of one niche kept (each saved state's notes, and the sources those notes
    cite with the passages cited from them), read again as one body of notes, newest run first. A source on the blocked
    list as it stands today is not carried, so a passage cited only to it reaches the writer with no source and is not
    written. Source ids are numbered again for this run; a run whose notes would pass max_chars is left out whole.
    Returns (notes, [{run_id, usd, searches}]): the runs whose research the report rests on, with what each cost."""
    states = sorted((json.load(open(p, encoding="utf-8")) for p in paths), key=lambda st: st.get("run_id", ""), reverse=True)
    parts, kept, size, today_lists = [], [], 0, {}
    for st in states:
        text = st.get("notes") or ""
        if not text or size + len(text) > max_chars:
            log(f"  kept research of run {st.get('run_id')}: left out ({'no notes' if not text else 'the notes would pass the size read in one call'})")
            continue
        cited = set(re.findall(r"\bS\d+\b", text))
        ids, dropped = {}, 0
        live = status_lists([(u, s.get("title", "")) for u, s in st["sources"].items() if s.get("id") in cited], log)
        for url, s in st["sources"].items():
            if s.get("id") not in cited:
                continue
            new = None
            passages = s.get("cited") or [None]
            if url in live:
                # chain 875: a list the publisher keeps current is carried as it reads today, or not at all
                if not live[url]:
                    dropped += 1
                    continue
                passages = [live[url]]
            for passage in passages:
                new = r.source(url, s.get("title", ""), s.get("page_age", ""), passage)
            if new is None:
                dropped += 1
                continue
            r.sources[url]["retrieved"] = s.get("retrieved") or r.sources[url]["retrieved"]
            ids[s["id"]] = new
            if live.get(url):
                today_lists[url] = (s.get("title", ""), new, live[url])
                r.sources[url]["retrieved"] = dt.date.today().isoformat()

        def again(m):
            got = [ids[x] for x in re.findall(r"S\d+", m.group(0)) if x in ids]
            return f"[{', '.join(dict.fromkeys(got))}]" if got else ""
        text = re.sub(r"\[\s*S\d+(?:\s*[,;]\s*S\d+)*\s*\]", again, text)
        day = re.match(r"(\d{4})(\d{2})(\d{2})T", st.get("run_id", ""))
        parts.append(f"Research kept from the run of {day_words('-'.join(day.groups())) if day else 'an earlier day'} ({st.get('run_id')}):\n{text}")
        kept.append({"run_id": st.get("run_id"), "usd": round(float(st.get("cost") or 0), 4), "searches": int(st.get("searches") or 0)})
        size += len(text)
        log(f"  kept research of run {st.get('run_id')}: {len(text)} characters of notes, {len(ids)} sources carried, {dropped} not carried (blocked today)")
    if not parts:
        raise RuntimeError("no kept research could be read: nothing to write a report from")
    head = (f"These notes are the research of {len(parts)} earlier runs on this niche, newest first. Where two passages differ on one "
            "fact, the one dated later stands; a count or a status is true as of its passage's date, and an older passage is no "
            "evidence that something has not happened since.\n\n")
    if today_lists:      # chain 875: the lists read again today, which stand over every earlier passage on them
        parts.append("Lists read again today, as their publisher shows them now; each stands over any earlier passage on the same list:\n"
                     + "\n".join(f"- {t} [{i}]: {b}" for t, i, b in today_lists.values()))
    return head + "\n\n".join(parts), kept


ASKED_BACK = re.compile(r"(?i)\b(before I proceed|need (?:your )?clarification|please clarify|should I:|could you clarify|I need to pause)")


def asked_back(notes, what):
    """Chain 825 (run 160bf1: the market research paused to ask which niche was meant, with no search): research that asks
    a question instead of answering stops the run, before a report is written from nothing."""
    m = ASKED_BACK.search(notes or "")
    if m:
        raise RuntimeError(f"{what}: the research asked a question instead of answering ({m.group(0)!r}); no report is written from it")


_PART_OF = re.compile(r"_(?:foreign|us|domestic|imported)_origin$|_from_[a-z_]+$")


def on_the_niche(pol, niche, fit, log, store):
    """Chain 975 (the writers of four rehearsals: forty candidates, "mostly NRC licences and EPA rules", none of the niche,
    taken for a common word of its name, public or power): of a niche with a checked store, only an action that holds a word
    of the niche few actions hold (at most 3 in 100 of the monitor's), at most forty. None left: the call is not made."""
    if not store or not len(pol):
        return pol
    text = " ".join([niche, fit.get("name") or ""] + list(fit.get("names") or [])).lower()
    words = {w for w in re.findall(r"[a-z0-9]{3,}", text) if w not in _GENERAL_WORDS and w not in tb.COMMON_POLICY_WORDS}
    pat = re.compile(r"\b(?:" + "|".join(re.escape(w[:-1] if w.endswith("s") and len(w) > 4 else w) for w in sorted(words)) + r")", re.I) if words else None
    hold = [bool(pat and pat.search(f"{x['title']} {x['abstract']}")) for x in pol.to_dict("records")]
    left = pol[hold].head(40)
    log(f"  policy candidates: {len(left)} of {len(pol)} hold a word of the niche's own ({', '.join(sorted(words))})")
    return left


_PART = r"\d[\d,]*(?:\.\d+)? (?:million|billion)"


def whole_price(amount):
    """Chain 975 (both LNG readers of try 3: Commonwealth's USD 9.75 billion led as the largest deal above Sempra's "4.56
    billion in cash at closing, 4.14 billion and 1.20 billion in notes USD", USD 9.90 billion): the sum of an amount told in
    its parts, in millions; None when the cell gives one amount, or one amount and a part of it."""
    if not isinstance(amount, str) or re.search(r"\b(?:of which|includ|part of|out of|up to|valu|raised|from|to|or|reduced|cut|then)\b", amount) or re.search(r"[€£]|\b(?:EUR|GBP|CAD|AUD)\b", amount):
        return None
    parts = re.findall(_PART, amount)
    if len(parts) < 2 or not re.search(r"\bUSD\b", amount):
        return None
    return round(sum(float(p.split()[0].replace(",", "")) * (1000 if p.endswith("billion") else 1) for p in parts), 2)


def in_parts(row, log):
    """An amount in parts, its whole first and its currency once: "USD 9.90 billion: 4.56 billion in cash at closing, 4.14 billion
    and 1.20 billion in notes"."""
    n = whole_price(row.get("amount"))
    if not n or re.match(r"USD [\d.,]+ (?:million|billion):", row["amount"]):
        return row
    words = f"{n / 1000:.2f} billion" if n >= 1000 else f"{n:g} million"
    said = re.sub(r"\s{2,}", " ", re.sub(r"\bUSD\b", "", row["amount"])).strip(" ,")
    log(f"    capital: an amount told in parts has its whole: {row['company']}, USD {words}")
    return dict(row, amount=f"USD {words}: {said}")


def beside_niche(rounds, neighbors):
    """(the rows a niche's Capital lead may name, the companies left out of it). Chain 975 (both readers of uranium try 4: "the
    largest private round below is Antares'", a reactor maker, in a report whose scope leaves reactors out; reader b of EV try 4: fleet
    depots leading public charging): the store names the companies beside the niche, whose rows stay in the table (aside.json)."""
    names = [n.lower() for n in (neighbors or {}).get("names") or []]
    out = [x for x in rounds if any(re.match(rf"{re.escape(n)}\b", str(x.get("company") or "").lower()) for n in names)]
    return [x for x in rounds if x not in out], list(dict.fromkeys(re.sub(r"\s*\([^)]*\)", "", str(x["company"])).strip() for x in out))


def lead_of_rows(rounds, log, neighbors=None):
    """Chain 975 (every rehearsal's writer: "Among the public money found is in federal loans", "Among the new money is
    Aemetis Biogas' amendment", a lead that cited pages of other rows): the Capital lead of a niche with a checked store,
    written from the table under it: its largest private round, its largest public award, its largest other deal, each by
    the row's own words and pages. "Below" is all it claims."""
    rounds, beside = beside_niche(rounds, neighbors)
    def of(rows, name):
        best = max(((whole_price(x["amount"]) or max(usd_amounts(x["amount"]) or [0]), x) for x in rows), key=lambda t: t[0], default=(0, None))
        if not best[0]:
            return None
        x = best[1]
        same_ = [y for y in rows if y["amount"] == x["amount"]]      # one contract of three was signed months later (uranium try 3)
        months_ = list(dict.fromkeys(iso_in_words(str(y["date"])[:7]) for y in sorted(same_, key=lambda y: str(y["date"]))))
        if name.startswith("public") and len(same_) > 1:      # chain 975 (uranium: one of three awards of USD 900 million named as the largest)
            return (f"The largest {name.split(',')[0].replace('award or loan', 'awards or loans').replace('commitment', 'commitments')} below are of {re.sub('^(.*) USD$', 'USD ' + chr(92) + '1', x['amount'])} each, "
                    f"in {' and '.join(months_)}: {', '.join(y['company'] for y in same_[:-1])} and {same_[-1]['company']}.", dict(x, sources=list(dict.fromkeys(i for y in same_ for i in y["sources"][:1]))))
        whole_ = whole_price(x["amount"])
        amount = f"USD {whole_ / 1000:.2f} billion in all" if whole_ and whole_ >= 1000 else f"USD {whole_:g} million in all" if whole_ else re.sub(r"^((?:(?:up to|more than|over|about|nearly|almost|at least|approximately) )*)(.*) USD$", r"\1USD \2", x["amount"])
        when = iso_in_words(str(x["date"]))
        when = when.split(" ", 1)[1] if re.match(r"\d{1,2} [A-Z]", when) else when
        who = x["investors"] if isinstance(x["investors"], str) and not re.search(r"not (?:named|disclosed|stated)|none named|^(?:the )?(?:buyers|public)\b", x["investors"]) else ""
        # chain 975 (five writers of try 5: "from arranged by Founders First Advisory", "from Centaurus Capital (lead); New System
        # Ventures (lead)", "from U.S. Department of Energy"): the leads are named as leads, an arranger as one
        leads_ = [m_.group(1).strip() for m_ in (re.match(r"(.*?)\s*\((?:co-)?leads?\b[^)]*\)", p_.strip()) for p_ in who.split(";")) if m_]
        who = re.sub(r"\s*\(buyer\)", "", who)
        if leads_:
            who = ", led by " + (" and ".join([", ".join(leads_[:-1]), leads_[-1]]) if len(leads_) > 1 else leads_[0])
        elif re.match(r"arranged by\b", who):
            who = ", " + who
        else:
            who = f", from {'the ' if re.match(r'U\.?S\.? (?:Department|Government)', who) else ''}{who}" if who and len(who) <= 90 else ""
        now_ = re.search(r"\b(?:raised|enlarged|increased) to ((?:about |up to |more than )?USD [\d.,]+ (?:million|billion))(?: on (\d{1,2} [A-Z][a-z]+ \d{4}))?", str(x["kind"]))
        if now_:      # both crude readers: Japan's loan led at its first USD 104 million, "raised to about USD 283 million" in its own row
            when += f", since raised to {now_.group(1)}"
        # (curtailment try 5: the whole Crusoe expects of its Series F, told as money raised; EV: a facility of "a minimum" of 130 million)
        if re.search(r"\banticipated\b|\bexpected total\b|\btotal (?:is )?expected\b", str(x["kind"])):
            when += ", the whole it anticipates and not the part closed"
        if re.search(r"\ba minimum\b", str(x["kind"])) and re.match(r"USD", amount):
            amount = "at least " + amount
        kind = re.sub(r"\s*\(.*?\)", "", str(x["kind"])).split(":")[0]
        whole_part = re.search(r"\b(first|second|third|last) part\b", str(x["kind"]), re.I)
        kind = re.split(r",(?!\d{3})", kind)[0].strip()      # home solar try 3: "agreements of 38," for 38,706
        if whole_part and re.search(r"\bloan\b", kind, re.I) and "part" not in kind:
            kind = f"the {whole_part.group(1).lower()} part of a {kind[:1].lower() + kind[1:]}"
        with_ = re.search(r"\b(?:counted )?together with (an? [^,;()]*\bgrants?\b)", str(x["kind"]), re.I)      # both renewable diesel readers of try 4: USD 47 million of a round and a UK grant, told as the round's
        if with_:
            when += f", a sum that also counts {with_.group(1)}"
        # chain 975 (both renewable gas readers: "the largest deal" of USD 180 million above a row of no stated amount, USD 400 million)
        silent = " with its amount stated in dollars" if any(isinstance(y.get("amount"), str) and re.search(r"\d", y["amount"]) and not usd_amounts(y["amount"]) for y in rounds) else " with its amount stated" if any(not isinstance(y.get("amount"), str) or not usd_amounts(y["amount"]) for y in rounds) else ""
        if re.search(r"\(committed", str(x["kind"])):
            amount += " committed"
        if re.match(r"(?:acquisition|purchase) of (?:the|its|a|an) ", kind, re.I) or re.match(r"acquisition\b", kind, re.I):      # "Tallgrass Energy's crude oil business': acquisition ..., from Enbridge"
            part_ = re.match(r"(?:acquisition|purchase) of (an? [^,;]*?(?:interest|stake|share))\b", kind, re.I)      # "the acquisition of Sempra Infrastructure Partners", of 45% of it
            return (f"The largest {name.split(',')[0]} below{silent} is the {'purchase' if part_ and kind[:8].lower() == 'purchase' else 'acquisition'} of {part_.group(1) + ' in ' if part_ else ''}{x['company']}{who.replace(', from ', ' by ')}, {amount} in {when}.", x)
        return (f"The largest {name.split(',')[0]} below{silent}{', w' + name.split(', w', 1)[1] if ', w' in name else ''} is {'that of the j' + x['company'][1:] if x['company'].startswith('Joint venture') else x['company'] + ("'" if x['company'].endswith('s') else "'s")}: {kind if kind[:6] in ('Series',) or kind.isupper() else kind[:1].lower() + kind[1:]}, "
                f"{amount} in {when}{who}.", x)
    dated = [x for x in rounds if isinstance(x.get("amount"), str) and isinstance(x.get("date"), str)]
    not_yet = re.compile(r"\b(?:letters? of (?:interest|intent)|no loan signed|conditional|proposed|potential|not closed|(?:still )?to be negotiated|offer to|terms not settled|not settled|not (?:yet )?final|waiting on|announced national|possible|no firm offer|in (?:advanced )?talks)\b", re.I)
    waits = [x for x in dated if not_yet.search(str(x["kind"]))]
    dated = [x for x in dated if x not in waits]
    private_payer = re.compile(r"\b(?:CAISO|ERCOT|Independent System Operator)\b")      # curtailment try 4: a grid operator's guarantee is no public money
    payer = re.compile(r"\b(?:loan guarantees?|grants?|awards?|cost-shared?|JBIC|Japan Bank for International Cooperation|DOE|US ?DA|Department of|federal|government|Export-Import Bank)\b")
    # chain 975 (biodiesel try 2: an equity round led as the largest public award, for a ministry among its seven investors; LNG
    # try 3: notes sold by private placement led as the largest private round): shares are private money, paper is not a round
    paper = re.compile(r"\b(?:notes?|bonds?|loans?|facility|debt)\b", re.I)
    shares_ = lambda x: re.search(r"\bseries [a-h]\b|\bseed\b|\bequity (?:round|raise|investment|financing|commitments?|and (?:a )?(?:credit|loan|debt))|\bgrowth (?:investment|equity)\b|^investment\b(?! commitment to (?:buy|finance))", str(x["kind"]), re.I) is not None      # noqa: E731
    part_ = re.compile(r"\b(first|second|third|last) part\b", re.I)      # renewable diesel try 5, reader a: a part paid out in the year is money of the year
    public = [x for x in dated if (not re.search(r"\b(?:amended|reduced|cut)\b", str(x["kind"]), re.I) or part_.search(str(x["kind"]))) and not shares_(x) and not private_payer.search(str(x["investors"])) and payer.search(f"{x['kind']} {x['investors'] if isinstance(x['investors'], str) else ''}")]
    replaced = re.compile(r"\b(?:refinanc\w*|amend\w*|redemption|redeem\w*|repurchase|repay\w*)\b", re.I)
    # (nor is a joint venture of two listed companies a round: reader b of home solar try 3, Sunrun and HASI)
    private = [x for x in dated if x not in public and not re.match(r"joint venture\b", str(x["company"]), re.I) and not replaced.search(str(x["kind"])) and (shares_(x) or not paper.search(str(x["kind"])) and (tb.VENTURE.search(str(x["kind"])) or re.search(r"\b(?:private placement|equity (?:round|investment|and (?:a )?(?:credit|loan|debt))|growth investment)\b", str(x["kind"]), re.I)))]
    # money that replaces money, or a price paid later, leads nothing (RNG rehearsal: Aemetis Biogas' amended units)
    old_ = re.compile(r"\b(?:refinanc\w*|amend\w*|redemption|redeem\w*|repurchase|repay\w*|extension|extended)\b", re.I)
    cut_rows = [x for x in dated if x not in public and payer.search(f"{x['kind']} {x['investors'] if isinstance(x['investors'], str) else ''}") and (re.search(r"\b(?:reduced|cut|lowered|to a lower)\b", str(x["kind"]), re.I))]
    # chain 975 (renewable diesel try 3: Montana Renewables' reduced loan led twice, as the largest public commitment and as the largest other deal)
    other = [x for x in dated if x not in public and x not in private and x not in cut_rows and (not old_.search(str(x["kind"])) or re.search(r"\bpart(?:ly)?\b|^(?:acquisition|purchase|merger|sale)\b", str(x["kind"]), re.I))]      # LNG try 5: Chart, bought for USD 14.8 billion "debt repayment included"
    # (home solar try 5: a merger paid in the buyer's shares led over USD 800 million of money in the row above it)
    cash_ = [x for x in other if not re.search(r"\bpaid in\b.{0,40}\bshares\b", str(x["kind"]), re.I)]
    other = cash_ or other
    reduced = [x for x in dated if x not in public and payer.search(f"{x['kind']} {x['investors'] if isinstance(x['investors'], str) else ''}") and re.search(r"\b(?:reduced|cut|lowered|to a lower)\b", str(x["kind"]), re.I) and not re.search(r"\b(?:first|second|third|last) part\b", str(x["kind"]), re.I)]      # renewable diesel try 5: the second part of a loan, USD 34 million of 815.8, as the largest commitment
    most_ = lambda rows: max((max(usd_amounts(x["amount"]) or [0]) for x in rows), default=0)      # noqa: E731
    cut_ = of(reduced, "public commitment, which was cut in the year,") if reduced and most_(reduced) > 2 * most_(public) else None      # both EV readers: a guarantee of USD 750 million under a lead of USD 150 million
    bought_ = lambda x: re.match(r"Purchase of (?:existing )?shares\b", str(x["kind"])) is not None      # noqa: E731
    private = private + [x for x in other if bought_(x)]
    other = [x for x in other if not bought_(x)]
    # (the writer of geothermal try 3: an award of USD 35 million led as the largest public money above a conditional commitment of USD 4.8 billion)
    public_waits = [x for x in waits if payer.search(f"{x['kind']} {x['investors'] if isinstance(x['investors'], str) else ''}") and not re.search(r"\bletters? of\b", str(x["kind"]), re.I)]
    waiting_ = of(public_waits, "public commitment, with no money received yet,") if public and not cut_ and most_(public_waits) > most_(public) else None
    # (reader a of geothermal try 3: "a USD 2.2 billion share sale is not an 'other' deal beside a USD 180 million equity round")
    top_ = max(other, key=lambda x: max(usd_amounts(x["amount"]) or [0]), default=None)
    sold_ = top_ and re.search(r"\binitial public offering\b|\bIPO\b|\bpublic (?:share )?offering\b|\bshare offering\b", str(top_["kind"]), re.I) and not paper.search(str(top_["kind"]))
    said = [y for y in (of(private, "private deal" if any(bought_(x) for x in private) else "equity round" if private and all(shares_(x) for x in private) else "private round"), waiting_, None if waiting_ and most_(public) < 0.05 * most_(public_waits) else cut_ or of(public, "public award or loan") or of([x for x in waits if payer.search(f"{x['kind']} {x['investors'] if isinstance(x['investors'], str) else ''}")], "public commitment, with no money received yet,"), of(other, "public sale of shares" if sold_ else ("other closed deal" if private or public else "closed deal") if most_(waits) > most_(other) else "other deal" if private or public else "deal")) if y]
    if not said:
        return None
    # (geothermal try 4: "with its amount stated" in each of four sentences): once, in the first
    said = [y if n_ == 0 or y is None else (re.sub(r" with its amount stated(?: in dollars)?", "", y[0], count=1), y[1]) for n_, y in enumerate(said)]
    ids = list(dict.fromkeys(i for _, x in said for i in x["sources"][:2]))
    log(f"    capital fact: written from the table's own rows ({len(said)} sentence(s))")
    if beside:
        log(f"    capital fact: {', '.join(beside)} stand beside the niche; their rows lead nothing")
        # chain 975 (uranium try 5: "The row of Antares, which build or run reactors"): the kind first, the names after it; and before the
        # comparison, not after it (the writer of uranium try 6: "largest" of USD 105 million above rows of 470, explained at the end)
        said[0] = (f"Leaving aside the companies {re.sub('^which ', 'that ', neighbors['as'])} ({' and '.join([', '.join(beside[:-1]), beside[-1]] if len(beside) > 1 else beside)}), "
                   f"{said[0][0][:1].lower() + said[0][0][1:]}", said[0][1])
    # the writer of crude try 4: Enbridge's purchase of USD 2.55 billion, agreed and not closed, told by no sentence above a table it leads
    agreed = [x for x in waits if re.search(r"\bagreed\b", str(x["kind"])) and re.match(r"(?:acquisition|purchase|merger|sale)\b", str(x["kind"]), re.I)]
    # (geothermal try 4: a merger with a listed shell, at an enterprise value, led as the largest deal: no money changes hands at that sum)
    agreed = [x for x in agreed if not re.search(r"\benterprise value\b", f"{x['kind']} {x['amount']}")]
    if agreed and most_(agreed) > max(most_(private), most_(public), most_(other)):
        more_ = of(agreed, "deal agreed and not closed")
        if more_ and more_[1]["company"] not in " ".join(t for t, _ in said):
            said.append(more_)
            ids = list(dict.fromkeys([*ids, *more_[1]["sources"][:2]]))
    # both EV readers of try 5: a facility of USD 130 million led as the largest deal, above an offer for the whole of EVgo at USD 2.00 a share
    by_share = list(dict.fromkeys(str(x["company"]) for x in rounds if isinstance(x.get("amount"), str) and re.search(r"\bper share\b|\ba share\b", x["amount"])))
    whole_ = (neighbors or {}).get("offers") or {}
    if len(by_share) == 1 and by_share[0] in whole_ and not any(v > whole_[by_share[0]]["millions"] for v in [most_(other), most_(private)]):
        # both EV readers of try 6: "the largest deal" of USD 130 million above an offer the report itself sizes at about USD 270 million
        x_ = next(x for x in rounds if x["company"] == by_share[0] and re.search(r"\bshare\b", str(x["amount"])))
        buyer_ = x_["investors"] if isinstance(x_.get("investors"), str) else ""
        first_ = (f"The largest deal below is the offer for {by_share[0]}{', by ' + buyer_ if buyer_ else ''}: {x_['amount']} in {iso_in_words(str(x_['date'])[:7])}, about USD {whole_[by_share[0]]['millions']:,} million for the shares it does not hold{whole_[by_share[0]].get('note') or ''}.", x_)
        said = [first_] + [(t.replace("The largest deal below", "The largest other deal below").replace("the largest deal below", "the largest other deal below"), y) for t, y in said]
        ids = list(dict.fromkeys([*x_["sources"][:2], *ids]))
    elif by_share:
        said.append((f"The offer for {' and '.join(by_share)} is priced by the share, so its whole size is not compared here.", None))
    return {"text": " ".join(t for t, _ in said), "sources": ids}


def buyers_words(row):
    """Chain 975 (writers and rehearsals of try 0: thirteen Capital rows of LNG and uranium with investors "not disclosed",
    of notes, bank loans and public offerings, which name none by their nature): who took the paper, as far as the kind of
    financing says it. A round whose cited page names nobody says that, and not "not disclosed": both readers of geothermal try 3
    found the investors of one in the press."""
    # (the writer of geothermal try 5: "not disclosed; BBVA is the arranger" lost the bank its page names): what follows stays
    also = re.match(r"not (?:disclosed|stated); (.+)$", str(row.get("investors") or "").strip(), re.I)
    if also:
        plain = buyers_words(dict(row, investors="not disclosed"))
        return dict(plain, investors=f"{plain['investors']}; {also.group(1)}")
    if isinstance(row.get("investors"), str) and row["investors"].strip().lower() not in ("not disclosed", "not stated", "unknown", ""):
        return row
    kind = str(row.get("kind") or "").lower()
    if re.search(r"\b(?:notes|bonds?)\b", kind):
        who = "buyers of the notes, none named"
    elif re.search(r"\b(?:term loan|loan|credit (?:facility|agreement)|project financing)\b", kind):
        who = "lenders, none named"
    elif re.search(r"\bpublic (?:share |stock )?offering\b|(?<!private )\b(?:share|stock) offering\b|\b(?:new )?shares sold on the market\b|\bipo\b|\bat.the.market\b|\bregistered direct\b", kind):
        who = "buyers in a public offering"
    elif re.search(r"\bsales? of tax credits\b", kind):
        who = "buyers of the credits, none named"
    elif row.get("sources"):
        who = "not named"      # (all six readers of geothermal tries 3 to 5: "on the page cited" is the tool talking of itself)
    else:
        return row
    return dict(row, investors=who)


def values_of(e, log):
    """Chain 975 (all five writers of try 0: "call 1 asks for each series' rise or fall, its highest and lowest, but shows
    none"): a marked series' latest value, the one a year before, its highest and its lowest, for the first call; "" for a
    series that is not the warehouse's, or cannot be read."""
    if e.get("source") != "ERW":
        return ""
    try:
        s = sr.pull(e, {}, TABLE_DIR or ip.OUT_DIR, lambda *_: None)
    except Exception as exc:
        log(f"    {e['id']}: its values could not be read for the first call ({type(exc).__name__})")
        return ""
    pts = [(str(p[0]), float(p[1])) for p in s["points"] if p[1] is not None]
    if len(pts) < 2:
        return ""
    monthly = str(s.get("freq", "")).upper() in ("P1M", "MONTHLY")
    day = lambda p: p[:7] if monthly else p[:4] if str(s.get("freq", "")).upper() in ("P1Y", "ANNUAL") else p[:10]      # noqa: E731
    last = pts[-1]
    before = next((p for p in reversed(pts[:-1]) if p[0][:7] == f"{int(last[0][:4]) - 1}{last[0][4:7]}"), None)
    if len(last[0]) == 10 and last[0][8:10] != "01":      # a weekly or daily series: the day nearest to a year before (RNG rehearsal: 54.23 for 58.02)
        day_ = dt.date.fromisoformat(last[0]) - dt.timedelta(days=364)
        near_ = [p for p in pts[:-1] if len(p[0]) == 10 and abs((dt.date.fromisoformat(p[0]) - day_).days) <= 7]
        before = min(near_, key=lambda p: abs((dt.date.fromisoformat(p[0]) - day_).days)) if near_ else None
    hi, lo = max(pts, key=lambda p: p[1]), min(pts, key=lambda p: p[1])
    # chain 975 (the diesel price, weekly from 1994, "lowest 3.451 in 2025-06-02", of its latest 240 weeks alone; crude's weekly
    # net imports the same): a series drawn from its latest values has the highest and the lowest of those, and says so
    from_ = re.match(r"\d{4}(?:-\d\d)?", str(e.get("span") or ""))
    cut_ = bool(from_) and from_.group(0) < pts[0][0][:len(from_.group(0))]
    return (f" values: latest {plain_num(last[1])} in {day(last[0])}" + (f", a year before {plain_num(before[1])}" if before else "")
            + (f"; of the {len(pts)} values read, from {day(pts[0][0])}" if cut_ else "") + f"; highest {plain_num(hi[1])} in {day(hi[0])}; lowest {plain_num(lo[1])} in {day(lo[0])}")


def shares_of(s, ws):
    """Chain 975 (the writer of uranium try 0: "It was 93% of all the uranium they bought in 2025, against 92% in 2024", the
    share C48 asks for, cut as a number no source holds): the part's share of its whole in the last years of both, computed."""
    whole = {str(p[0])[:10]: p[1] for p in ws.get("points") or [] if p[1]}
    got = [(str(p[0])[:10], 100.0 * p[1] / whole[str(p[0])[:10]]) for p in s.get("points") or [] if p[1] is not None and whole.get(str(p[0])[:10])]
    return "The part's share of its whole: " + "; ".join(f"{d}: {v:.0f}% ({v:.1f}%)" for d, v in got[-14:])      # fourteen: a month's share stands beside its own of the year before (pellets try 4)


def whole_of(pid, by_id):
    """Chain 930 (C59, the writer of uranium try 3 of chain 930 read all uranium and all enrichment bought from EIA's
    pages to give the foreign-origin shares C48 asks for, while the same ERW table holds both totals and the writer was
    given their names alone): the id of the whole a series is a part of, in the same table and for the same entity
    (purchased_foreign_origin in purchased_total), when the catalog lists it; else None."""
    head, sep, var = (pid or "").rpartition("|")
    buyer = re.fullmatch(r"(erw:census_wood_pellet_exports_monthly\|census_wood_pellets:)\d+", head)
    if buyer:      # chain 975 (session 31014): one country's part of all pellets exported
        k = f"{buyer.group(1)}all|{var}"
        return k if k in by_id else None
    buyer = re.fullmatch(r"(erw:eia_petroleum_exports_by_destination\|eia_petroleum_exports:NUS-)N[A-Z]{2}(:EPC0)", head)
    if buyer:      # chain 975 (crude try 3: "and its share" cut from a title over exports to Japan): all US crude exports
        k = f"{buyer.group(1)}Z00{buyer.group(2)}|{var}"
        return k if k in by_id else None
    if not sep or not _PART_OF.search(var):
        return None
    stem = _PART_OF.sub("", var)
    for cand in (f"{stem}_total", stem):
        k = f"{head}|{cand}"
        if k != pid and k in by_id:
            return k
    return None


def own_subject(m1, near, named, log):
    """Chain 845 asked it in words and chain 875 found it not followed (both readers of datacenter try 7, 5 and 5: three
    charts of power plants' waits, "(power plants, not loads)" in the series' own titles, while ERCOT's large-load series
    stood in the list and drew no trend). A series whose title says it does not count X, where X is a word of the scope's
    own lines (its definition and in-scope items), is a neighbour of the niche; while a listed series names X, holds five
    values or more and draws no trend, the neighbour's trend is drawn on that series instead. The writer then writes the
    trend's Fact and its title beside the series it is drawn on, as for every trend. Changes named in place."""
    sc_ = m1.get("scope") or {}
    own_text = " ".join([clean(sc_.get("definition") or "")] + [clean(x.get("item") or "") for x in sc_.get("in_scope") or []]).lower()
    by_id = {e["id"]: e for e in near}
    used = {v["id"] for v in named.values()}
    for n in sorted(named):
        title_ = (by_id.get(named[n]["id"]) or {}).get("title", "").lower()
        mx = re.search(r"\bnot ([a-z]{3,})\)", title_)
        if not mx or not re.search(rf"\b{re.escape(mx.group(1))}\b", own_text):
            continue
        x_ = mx.group(1)
        own_ = next((e for e in near if e["id"] not in used and int(e.get("n") or 0) >= 5
                     and re.search(rf"\b{re.escape(x_)}\b", e["title"].lower()) and not re.search(rf"\bnot {re.escape(x_)}\b", e["title"].lower())), None)
        if own_ is None:
            log(f"  trend {n}: its series counts what the niche is not ({mx.group(0)}); no listed series of the niche's own {x_} is left, it stays")
            break
        log(f"  trend {n}: its series {named[n]['id']} says {mx.group(0)!r}, and the scope is about {x_}; drawn on {own_['id']} ({own_['title'][:70]}) instead")
        used.discard(named[n]["id"])
        used.add(own_["id"])
        named[n] = {"id": own_["id"], "why": f"the niche's own subject ({x_}), in place of a neighbour's series"}
        # the trend was written about the neighbour: it takes the series' own words, and its claim about the neighbour
        # goes (the writer writes the Fact and the title from the series' values, and a series is drawn only beside a
        # title that names its subject)
        t_ = m1["trends"][n - 1]
        t_["title"] = own_["title"][:1].upper() + own_["title"][1:]
        t_["measure"] = own_["title"]
        t_["claim"] = ""


def execute_market(r, run_id, niche, stage, geography, log, series_count=None, raw_dir=None, research_from=(), events_from=None):
    """The run since session 169. Returns (report, pitchbook_request, key, state). Chain 845: events_from names the
    events store of the niche (events.py): its events, each read on a primary page, head the notes."""
    log(f"run {run_id}: niche {niche!r}; stage {stage or 'any'}; geography {geography or 'any'}; the market research (no company search); "
        f"writer {r.model}, small model {SMALL}; stop at USD {r.max_usd:.2f}")
    sysm = (f"You research one niche for an investor's market report, for the Energy Research Warehouse (ERW). Niche: {niche}. "
            f"Stage of interest: {stage or 'any'}. Geography: {geography or 'any, US first'}. Rules: state facts with their numbers "
            "exactly as the source gives them, and cite them. Write \"not disclosed\" where a source does not give a figure. Never "
            "invent a company, a number, a round or an investor. No one reads your reply before the report is built and no one can "
            "answer a question: never ask one or wait for one. Where the series offered do not measure the niche, research the "
            "niche as it is named and say which series, if any, bear on it.")
    # chain 805: the series the warehouse holds nearest the niche, named to the research so that the five trends it
    # looks for are ones a real series measures (the activity the niche serves or depends on), not market-report shares
    cat = sr.catalog(TABLE_DIR or ip.OUT_DIR, log)
    n_cat = len(cat)
    cat = [e for e in cat if not HELD_SERIES.search(f"{e['id']} {e.get('title', '')}")]      # session 14500: no series of a held grid
    cat = [e for e in cat if not NOT_SHOWN_SUBJECT.search(f"{e['id']} {e.get('title', '')}".replace("_", " "))]      # nor one about batteries or storage
    log(f"  series catalog: {n_cat - len(cat)} series of grids held for a license are not offered")
    # chain 905 (review-2026-12-11-thesis.md: twenty-seven tries failed the bar's line 2, no series of the niche's own
    # question being held): the fit check, before any call is paid for. A niche with fewer than two current series that
    # measure its own question is refused by name, with what the warehouse holds nearest (THESIS_FIT=off runs it anyway,
    # the check logged)
    fit = ft.check(niche, cat, dt.date.today(), TABLE_DIR or ip.OUT_DIR)
    for ln_ in ft.lines(fit):
        log("  " + ln_)
    r.fit = fit
    if not fit["ok"] and os.environ.get("THESIS_FIT", "on") != "off":
        raise Refused(fit["refusal"])
    # chain 905 (run 986cdd drew 2 of 4 trends: battery MW and MWh, one measure, and a third chart of one table): the series
    # a run can draw come first, and each is marked with its measure
    own_ids_ = [f["id"] for f in fit["drawable"] + fit["fits"]] if fit["how"] == "listed" else []
    measure_of = {f["id"]: f.get("measure") or "" for f in fit["fits"]} if fit["how"] == "listed" else {}
    own_first = [next(e for e in cat if e["id"] == i) for i in dict.fromkeys(own_ids_) if any(e["id"] == i for e in cat)]
    # session 14500: the words a series about this niche would carry, from one small call. The niche's own words find
    # "transmission" for grid-enhancing technologies and miss the curtailment and queue series that measure what it
    # serves; three runs of 6 December drew one trend or none for that reason.
    words, picked = series_words(r, niche, log, table_list(cat, us_geo(geography)), geography)
    near = sr.narrow(cat, f"{geography} {' '.join(words[4:])}", n=80, us_first=us_geo(geography), primary=f"{niche} {' '.join(words[:4])}")
    # the picked tables' series first (the ERCOT large-load table for datacenter grid access: no word of its name is in
    # the niche), then the series found by words, then the EIA's own
    first = from_tables(cat, picked, f"{niche} {' '.join(words)}", us_geo(geography))
    outside = [e for e in near if e.get("source") != "ERW"]
    seen = set()
    near = [e for e in first + [e for e in near if e.get("source") == "ERW"] if not (e["id"] in seen or seen.add(e["id"]))][:max(0, 80 - len(outside))] + outside
    if own_first:      # chain 905: the niche's own series first, each once, then the rest as before
        mine = {e["id"] for e in own_first}
        near = own_first + [e for e in near if e["id"] not in mine]
    # what each offered table holds, in its own header's words, so that a trend and a term say what is counted
    held = list(dict.fromkeys(e["table"] for e in near if e.get("source") == "ERW" and e.get("table")))[:14]
    table_lines = "\n".join(f"{n}: {table_about(n, full=True)}" for n in held)
    mine_ = {e["id"] for e in own_first}
    near_lines = "\n".join(f"[W{i}] {e['title']} ({e.get('table') or e['source']}, {e.get('unit') or 'unit not stated'}, {e.get('span') or e['freq']})"
                           + ((f" (the niche's own series: {measure_of[e['id']]})" if measure_of.get(e["id"]) else " (the niche's own series)")
                              if e["id"] in mine_ else "") + (values_of(e, log) if e["id"] in mine_ else "") for i, e in enumerate(near, 1))
    # chain 905 (storage run cd5f81 wrote three trends and left both reserve-price series aside): the series a run can draw
    # are named by their numbers, one trend each, in the order the fit check gives
    w_of = {e["id"]: i for i, e in enumerate(near, 1)}
    order_ = [w_of[f["id"]] for f in fit["drawable"] if f["id"] in w_of][:4] if own_first else []
    order_words = (" Write " + ", ".join(f"trend {k} on [W{w}]" for k, w in enumerate(order_, 1))
                   + ": each is a different measure of the niche's own question, and a run can draw it; write each of these trends even "
                   "where the notes say little of it, about what its series shows over the years it holds (its rise or fall, its "
                   "highest and lowest), and never on another series in its place. " if len(order_) >= 2 else " ")
    own_rule = (f"The series marked \"the niche's own series\" measure this niche's own question ({fit['question']}):{order_words}Write the trends on "
                "them, one trend a series and each on a different measure (the words after \"the niche's own series:\"; two series of one "
                "measure are one measure, and the second is not drawn), before any other series; a trend is written on an unmarked "
                "series only when every marked one has a trend. "
                + ("At most two trends are drawn from one table (the name in brackets after each series): a third trend on the same "
                   "table is not drawn, so choose the marked series of the other tables before a third of one table. "
                   if fit.get("per_table", 2) == 2 else
                   f"At most {fit['per_table']} trends are drawn from one table (the name in brackets after each series). ")   # chain 930 (C21)
                if own_first else "")
    today = dt.date.today()
    since = today - dt.timedelta(days=365)
    # chain 845 (the eighteen verdicts of 10 December: the events of the year a principal opens the report for were
    # missing): the events the stage before the writer found, each read on a primary page and kept in the niche's store
    # with its date, its address and the passage, are sources of this run and head the notes both structure calls read
    offered, block = [], ""
    # chain 975: the niche's store, each cell read on a primary page and checked by a second reader, when it is filled
    store_list, store_events = st_.find(niche)
    if events_from is None and store_events:
        events_from = store_events
    if store_list:
        st_.set_aside(store_list, None, log)
    if events_from:
        ev_store = ev.load_store(events_from)
        if store_list and events_from == store_events:
            st_.set_aside({"key": store_list.get("key"), "companies": []}, ev_store, lambda *_: None)
        ev.told_by_its_maker(ev_store, ev.sibling_stores(events_from), log)      # in this run's copy only: the store's file is not written
        _STAGE_PAGES.clear()
        _STAGE_PAGES.update(ev.load_pages(events_from))      # chain 875: the pages the stage read, for the days they carry
        offered = ev.register(r, ev_store, today, pages=_STAGE_PAGES)
        block = ev.notes_block(offered, ev_store)
        log(f"  the year's events: {len(offered)} of the store's {len(ev_store.get('events') or [])} offered (rank 1: {sum(1 for e in offered if e['rank'] == 1)}); "
            f"store {os.path.relpath(events_from, ROOT) if os.path.isabs(events_from) else events_from}")
    r.year_events = offered
    r.older_events = []
    n_events = max(12, min(28, sum(1 for y in offered if y.get("rank") == 1)))      # chain 975
    comp_block, r.store_rows = st_.notes(r, store_list) if store_list else ("", [])
    # registered after the companies' pages, so that a page numbered before keeps its number (pellets try 3, re-assembled)
    r.older_events = ev.register(r, ev_store, today, pages=_STAGE_PAGES, older=True) if store_events and events_from == store_events else []
    if r.older_events:
        block += "\n\nFrom before the twelve months, checked, and still in force or running (never an event of the year; the report tells a law of these under Policy):\n" + "\n".join(
            f"- {e['date']}: {sy_.plain(e['what'])} {sy_.stands(e)} [{', '.join(e['ids'])}]" for e in r.older_events)
    r.store_key = str((store_list or {}).get("key") or "")
    st_.newest(r.store_rows, offered, tb.corp_keys)
    figs_ = st_.figures(r.store_key, offered + r.older_events, {x["id"] for x in r.sources.values() if x.get("checked")})
    if figs_:
        comp_block += ("\n\nThe niche's key figures, checked, which the report prints under Timing. A risk, a trend or an open question that turns on one of them gives it, "
                       "and nothing given here is called unknown:\n" + "\n".join(f"- {x['text']} [{', '.join(x['sources'])}]" for x in figs_))
    checked_ = {x["id"] for x in r.sources.values() if x.get("checked")}
    owns_year = bool(r.store_rows) and sum(1 for e in offered if int(e.get("rank") or 3) <= 2 and set(e["ids"]) & checked_) >= 13
    if store_list:
        log(f"  the niche's store: {len(r.store_rows)} of {len(store_list['companies'])} companies hold a checked cell; they head the notes")
    if research_from:
        # session 14500: the report is written from the research earlier runs of this niche kept (pooled_research), and
        # one short pass of searches looks only for what that research lacks; no search is paid for twice
        notes, kept_runs = pooled_research(r, research_from, log)
        r.partial = {"run_id": run_id, "niche": niche, "notes": notes, "sources": r.sources, "erw": r.erw, "research_from": kept_runs}
        r.guard("market research gaps")
        notes3 = r.research("research: what the kept research lacks", sysm,
                            MARKET_RESEARCH_GAPS.format(today=day_words(today.isoformat()), notes=(block + "\n\n" + notes) if block else notes), 6, erw_tools=False, model=SMALL)
        notes = (f"Newest pass ({day_words(today.isoformat())}; where it and an older passage differ on one fact, this pass stands):\n" + notes3
                 + "\n\n" + notes)
        r.partial["notes"] = notes
        # chain 825 (both readers of storage tries 1 and 2: Natron Energy, which shut down in September 2025, stood as a live
        # maker): one short pass asks whether the companies the notes name still operate
        r.guard("market research companies alive")
        notes4 = r.research("research: whether the companies still operate", sysm,
                            MARKET_RESEARCH_ALIVE.format(today=day_words(today.isoformat()), notes=notes[:14000]), 3, erw_tools=False, model=SMALL)
        if notes4.strip():
            notes = f"Companies that stopped operating or were acquired ({day_words(today.isoformat())}):\n" + notes4 + "\n\n" + notes
            r.partial["notes"] = notes
    else:
        r.guard("market research")
        notes = r.research("research: the market", sysm, MARKET_RESEARCH + MARKET_SERIES + near_lines, 8, erw_tools=False, model=SMALL)
        asked_back(notes, "research: the market")
        r.partial = {"run_id": run_id, "niche": niche, "notes": notes, "sources": r.sources, "erw": r.erw}      # a paid answer is kept
        # session 14500: the second pass (the companies' status and latest round, the last twelve months, the open questions)
        r.guard("market research companies")
        notes2 = r.research("research: companies, the last twelve months, open questions", sysm,
                            MARKET_RESEARCH_2.format(today=day_words(today.isoformat()), since=day_words(since.isoformat()), notes=notes[:6000]),
                            8, erw_tools=False, model=SMALL)
        notes = notes + "\n\nSecond pass (companies, the last twelve months, open questions):\n" + notes2
        r.partial["notes"] = notes
    for head_ in (comp_block, block):      # the year's events first, then the companies
        if head_:
            notes = head_ + "\n\n" + notes
            r.partial["notes"] = notes
    # chain 805: the series the warehouse holds that share words with the niche and the notes, offered before the trends
    # are written, so that a trend is one a real series can draw where the notes support it (the run of 4 December 2026
    # at 09:23 UTC drew none of its five: they were market-report shares no public series measures)
    r.guard("market structure")
    m1 = r.structure("structure (scope, trends, timing)", (
        f"Niche: {niche}. Write the scope (definition; what is in scope and out; the sub-segments; the terms a newcomer needs "
        "with their meanings), the trends, "
        # chain 975 (writers of try 0: "five trends" asked of niches with three drawable series; the rest were dropped after)
        + (f"{len(order_)}, one on each series the last paragraph names" if len(order_) >= 2 else "five where the series listed below allow") +
        " (a short title; the claim in one or two sentences as the sources state it; "
        "what statistic measures it), the timing (is the market still being installed or already deploying, and the "
        "evidence sentences from the notes), and one sentence on the policy that bears on it. "
        # chain 875 (both readers of nuclear try 7: "Stage: still in pilots" beside the NRC's 172 approved uprates; true of
        # restarts, false of uprates); both readers of try 8: "deploying at scale" beside its own flat count since 2021 and
        # no application under review): a market whose parts stand at two stages has no one stage, and its timing line
        # says where each part stands
        # chain 930 (C90, both readers of time to connect try 5 and reader a of curtailment try 4 of chain 930: "Stage: not
        # clear from the sources." read as a filler sentence before the line that says where each part stands): the stage
        # names what the sources do show
        "When the niche's parts stand at different stages (one done many times before and not now, one at its first projects), "
        "the stage is that its parts stand at different stages, and the timing sentence says where each part stands. A sub-segment is "
        "defined by what it is, never by one plant's or one company's history. "
        # chain 930 (C93, reader a of time to connect try 5 of chain 930: permits put out of scope while the charted wait,
        # from request to operation, counts permitting and building)
        "What is out of scope never takes out a step that a trend's measure counts (a wait from request to operation counts "
        "the permits and the building). "
        # chain 930 (C97, both readers of time to connect try 5 of chain 930: "Generation projects have reached operation
        # through interconnection queues in every year from 2004 to 2025.", read as a filler sentence)
        "The timing sentence never says that a thing happened in every year a series runs: it says what stands now and "
        "what is new. "
        # chain 845 (both readers of nuclear try 5: "launched under Executive Order 14300", an order one page gives and a
        # programme another page gives, joined by the writer; the programme's own page names another order)
        "That policy sentence states what one page of the notes states: it does not join an order, a law or a rule to a "
        "programme unless a page itself says the one was made under the other, and it gives an order's or a law's number "
        "only as that page gives it. "
        # chain 930 (C73, both readers of geothermal try 4 of chain 930: "The Department of the Interior states that the
        # Bureau of Land Management's geothermal lease sales are consistent with Executive Order 14154, Unleashing American
        # Energy, and help meet the energy needs of US citizens", the agency's own words, read as a filler sentence)
        "The policy sentence says what the act does for the niche's projects (a credit and its years, a lease, a fee, a "
        "deadline); never the agency's own account of why it acted (that it follows an order or meets the nation's needs). "
        # session 14500: the last twelve months and the open questions
        # chain 975 (all nine writers of tries 2 and 3: 22 to 39 events told again by the rules below, then not used, since a
        # checked store's own lines are the year's list): with such a store the list is not asked for
        + ("Leave timing's field changed an empty list: the tool prints the checked events of the year itself, each with where it "
           "stands now. " if owns_year else
        f"In timing's field changed, write what changed in the niche from {day_words(since.isoformat())} to {day_words(today.isoformat())}, "
        "as the notes give it: at most ten events, newest first, each one sentence with its number as the source gives it, its date "
        "as YYYY-MM (or YYYY-MM-DD) taken from the cited source, and its sources; an event the notes do not date inside that span is "
        "left out, and so is one the notes date by its year alone. Take first the events an investor asks about: a company's listing "
        "or its largest round, a federal loan or award, a licence or permit, a construction start, a first operation, a supply or "
        "offtake agreement with a named buyer (the buyer, the MW and the plant), spread across the whole span, not the latest "
        "months alone (chain 825: the verdicts on run 1a6cba missed agreements of January and September); when the notes "
        "hold more than ten, the larger and the later stand. "
        # chain 930 (C76, both readers of geothermal try 4 of chain 930: three of the ten lines were the Bureau of Land
        # Management's lease sales, while Fervo Energy's listing of May 2026 and the year's largest rounds stood out)
        "Several acts of one kind by one agency in the span (its lease sales, its auctions) are one event with their "
        "count, their dates and their total, so that the year's listings, rounds and agreements keep their places; "
        # chain 930 (C107, both readers of geothermal try 5 of chain 930: the lease sales' line spelled out its sum)
        "the total is stated once, never with the sum's working. "
        # chain 930 (C85, both readers of RNG try 5 of chain 930: four of the ten lines of the year were executives'
        # changes, while landfill projects, a fuel partnership and a raised guidance were left out)
        "Changes of executives take one line together, at most, with their names and dates. "
        # chain 930 (C87, both readers of LNG try 5 of chain 930: the Strait of Hormuz told up to 18 March, while
        # Qatar's first cargo went back through it on 10 May and QatarEnergy extended its force majeure through September)
        "An event that runs on (a closure, a force majeure, an outage, a suspension) is told to its latest state a dated "
        "page gives, with that date, never only its start. "
        # chain 930 (C40, both readers of time to connect try 2 of chain 930: a law of 3 December 2026 given by one section,
        # on AI in interconnection studies, while its cited page set out three more that bear on the niche: a single decision
        # point with withdrawal penalties, dynamic line ratings, grid data for studies)
        "When a cited passage sets out several sections or provisions of one law, rule or order that bear on the niche, the "
        "event names each of them in a clause, not the first alone. "
        # chain 930 (C81, both readers of time to connect try 4 and reader a of curtailment try 4 of chain 930: the law
        # signed on 3 December 2026 written as an "enrolled bill", and its fee told as "moved from a zonal fee", a change
        # from a draft of the bill taken from a trade article)
        "A bill signed into law is named a law, with the day it was signed; its provisions are told from its own text as "
        "enacted, never as changes from a draft of the bill. "
        # chain 930 (C41, both readers of time to connect try 2 of chain 930: FERC's six show-cause orders of 18 June 2026,
        # one to each grid operator it regulates, written as one to PJM)
        "When an agency acts on one day toward several parties in the same matter (an order to each grid operator, a grant "
        "to each state), the event says so and names how many, never one party's order alone as if it were the whole act. "
        # chain 930 (C44, both readers of curtailment try 2 of chain 930: "two Pacific Northwest entities have committed" to
        # Markets+, while the cited release named the utilities of the Desert Southwest that signed for its launch)
        "When a cited passage names the parties that signed, joined or committed to a market, a program or a deal, the event "
        "gives how many there are and names them as the passage does, never fewer and never by one region alone. "
        # chain 845: the stage before the writer found the year's events on primary pages and ranked them
        + ("The notes open with \"The year's events\": take timing's changed from that list first, every line of rank 1, then "
           "the lines of rank 2, each as the line's own sentence with its date and its sources as the list gives them, before "
           # chain 975 (all four writers of rehearsal 1: "a line of rank 1 is never left out" beside "the most is twelve",
           # with 16 to 21 lines of rank 1): the count follows the list
           f"any other event of the notes; with that list the most is {n_events} events, not ten, and a line of rank 1 is never "
           "left out for a later event of lower rank. " if block else ""))
        + ONE_STATE
        + "An out-of-scope line names a neighbouring subject and why it is left "
        "out, never the geography again. In open_questions, name the three to six questions about this market that the sources leave open (what is not yet "
        "known, decided or proven), each as a question, with one sentence on why it is open and the sources that raise it. "
        # chain 930 (both readers of LNG try 10: a FERC rule's final form and one arbitration's damages; the session's agent
        # writer asked how long the Hormuz closure lasts, who buys the capacity decided in 2026, and whether exports pass their high)
        "Each question is about the market as a whole: its supply, demand, prices, capacity, costs, or who buys and who pays, "
        "or what the year's largest event leaves open for them; never a regulator's next procedural step (a comment period, "
        "a final rule's wording, a hearing's date), the damages of one dispute, or one project's next decision. "
        # chain 845 (both readers of storage try 4: "Will deployments fall in 2026?" rested on a forecast of 2025 while
        # the notes held nine months of 2026 counted; "now face USD 55 per kW" was a quotation a year old)
        "A question the notes themselves answer with a later count, decision or filing is not open: ask what that later "
        "fact leaves open instead. A forecast is never set against a later count of the same thing, and a figure is "
        "given with the month and year its source gives it for, never as \"now\". "
        + NEUTRAL + HOUSE
        + f" Write {'up to five' if len(order_) < 2 else len(order_)} trends, each about a subject that one of the series listed below measures over the years (the generation, "
        "capacity, drilling, queue, demand, price or emissions of the activity the niche serves), where the notes support them; a "
        "development no listed series measures belongs in timing's changed events or in the capital rows, not in a trend. "
        # session 14500: two runs of 6 December wrote three trends no listed series measures, and the report drew two
        f"Start from the list: first choose the {'five' if len(order_) < 2 else len(order_)} listed series that bear most directly on this niche (its own activity first, "
        "then what it serves or depends on), then write each trend about what its series measures and what the notes say of it. "
        # chain 845 (both readers of datacenter try 4: three charts of power plants' queues, which the report's own scope
        # called a neighbouring subject, while the list held the large loads' own series; readers of nuclear try 5: two
        # of three trends measured the whole fleet)
        "A series that counts the niche's own subject (for a niche about loads, the loads approved, energized or requested; "
        "for a niche about uprates, the uprates) is named before any series of a neighbouring subject or of the whole fleet "
        "or market, and a trend is written on a neighbouring series only when no listed series of the niche's own subject is "
        "left without a trend. "
        "A trend that names no series id is deleted from the report, so every trend names one; when fewer than five listed series "
        "bear on the niche, write only as many trends as there are such series. A trend's "
        "title says in plain words what is happening to its subject, and states no figure. No sentence of yours names a source "
        "by its id (S10, E2): the ids go in the sources fields only. In each "
        "trend's field series, write the id of the series that measures that trend's own subject, for example W3, or none. Never name a "
        "series that measures something other than the trend's subject: a trend about funding, research, patents or companies is never "
        "drawn with a generation, consumption or capacity series. Use each id once. Never state a number from this list: it names "
        "series, it is not a source; where a series' latest value, its high, its low and the year before stand beside it, say in "
        "words where the latest value stands against them, and no source is needed for that. Below the list, each table says what its series count: write a trend, and a term of the "
        "scope, about exactly that (a queue of power plants waiting to connect is not a queue of datacenters; utilities' "
        "purchases of enrichment are not HALEU production), and where the series is a neighbour of the niche's own subject, "
        "say in the claim why it bears on the niche. " + own_rule + "\n\nThe series:\n" + (near_lines or "none")
        + "\n\nWhat the tables hold:\n" + (table_lines or "none")),
        notes, SCHEMA_M1, model=None)       # chain 805: the run's writer model, which follows the list; the small one named no series in two runs of three
    # session 14500: no trend or title about batteries or storage (the owner's word of 6 December 2026): such a trend is deleted
    for t in [t for t in m1["trends"] if NOT_SHOWN_SUBJECT.search(t.get("title", ""))]:
        log(f"  trend deleted, its title is about batteries or storage: {t['title']!r}")
    m1["trends"] = [t for t in m1["trends"] if not NOT_SHOWN_SUBJECT.search(t.get("title", ""))][:5]
    named = {}       # chain 805: the series each trend was written about, by the id it names (mapped here, in code)
    for n, t in enumerate(m1["trends"], 1):
        m = re.search(r"\bW(\d{1,3})\b", f"{t.get('series', '')} {t.get('measure', '')}")
        if m and 1 <= int(m.group(1)) <= len(near) and near[int(m.group(1)) - 1]["id"] not in {v["id"] for v in named.values()}:
            named[n] = {"id": near[int(m.group(1)) - 1]["id"], "why": "the series the trend was written about"}
        t["measure"] = re.sub(r"\s*\[W\d{1,3}\]\s*", " ", t.get("measure", "")).strip()
    own_subject(m1, near, named, log)
    log(f"  series named with the trends: {', '.join(f'trend {n}: {v['id']}' for n, v in sorted(named.items())) or 'none'}")
    r.partial["m1"] = m1
    r.guard("market structure rest")
    n_store = sum(1 for x in getattr(r, "store_rows", None) or [] if x["role"] and x["status"])      # chain 975
    m2 = r.structure("structure (capital, incumbents, risks)", (
        f"Niche: {niche}. Geography: {geography or 'any'}. The report's scope, already written: in scope: "
        + "; ".join(tb.title_cut(clean(x["item"]), 220) for x in m1["scope"]["in_scope"][:8])
        + ". Sub-segments: " + "; ".join(clean(x["name"]) for x in m1["scope"]["sub_segments"][:8])
        + ". Out of scope: " + "; ".join(tb.title_cut(clean(x["item"]), 160) for x in m1["scope"]["out_of_scope"][:6])
        + ". A company or a capital row belongs in the report only when what it does is in that scope and in the geography "
        "(a maker of fuel is not in a report whose scope leaves fuel out; a company that builds elsewhere is not in a US "
        "report), and the companies cover every sub-segment the notes give a company for. A capital row is one award, loan "
        "or round that one named recipient received: never a program, an appropriation, a funding opportunity or a group "
        "of applicants; investors names who pays (for a federal award, the agency); and each award of a set is its own "
        "row. A company's latest round and its capital row say the same thing (the same date, amount and lead investors). "
        # chain 930 (both readers of EV try 2 of chain 930, 5 and 5: four loans of 2024 and 2025 and no deal of the year in
        # Capital, while LS Power's offer to take EVgo private and Revel's combination with Voltera stood elsewhere or not at
        # all; "other lenders not named" for a loan whose release names BMO, RBC, ING and Investec)
        f"An offer to buy a company that works in the niche or to take it private, and a merger of two such companies, made from "
        f"{day_words(since.isoformat())} on, is a capital row too: kind says which, as its source states it, and amount is the "
        "price or the value the source gives. " + ("A round older than that span is the company's latest_round, never a capital row. " if n_store
                                                 else "The capital rows of that span come before older ones. ") +
        # chain 930 (C27, both readers of LNG try 2 of chain 930: Sempra's sale of 45% of Sempra Infrastructure Partners
        # written as its USD 4.56 billion of cash at closing, where the 8-K adds USD 5.34 billion of notes; Delfin's USD 5
        # billion, the project's cost at its investment decision, written as a round)
        "A sale's or a merger's amount is its whole price as the cited filing gives it, cash and notes and debt taken on "
        "together (\"USD 4.56 billion in cash at closing and USD 5.34 billion of promissory notes\"), never the cash at closing "
        "alone when the passage gives more; a project's cost at its final investment decision is kind \"final investment "
        "decision (project cost)\", and its cost at the start of construction kind \"start of construction (project cost)\" "
        # chain 930 (C43, both readers of curtailment try 2 of chain 930: Arevon's USD 600 million Cormorant start of
        # construction written as a round)
        "(chain 930), never a round or a financing (the report tells such a row among the twelve months' events, not in the "
        "Capital table, and the capital lead never names a project's cost as money raised), and the financing of it is a row of its own when a passage "
        "gives one. "
        # chain 930 (C33, both readers of RNG try 2 of chain 930: Aemetis's USD 22.4 million sale of 45Z credits filed as a
        # round, while Clean Energy's larger sale of credits stood only in the timeline; both readers of EV try 3: two state
        # grants of under USD 1 million each to Tesla, a listed company, as two of six capital rows)
        "A sale or transfer of tax credits is kind \"sale of tax credits\", never a round, and every such sale the notes give "
        "for the span is a row, not some; a grant program's award to a listed company is a fact of the last twelve months or of "
        "policy, not a capital row. "
        # chain 930 (both readers of LNG try 1 of chain 930: NextDecade's USD 3.5 billion notes, which repaid Phase 1 bank
        # borrowings, and Cheniere Partners' notes for general purposes read as new money for capacity)
        "A bond or a loan whose cited passage says it repays, refinances or redeems earlier debt says so in kind "
        "(\"senior notes, refinancing Phase 1 bank debt\"), and is never written as money for new capacity. A loan's lenders are "
        "named as its cited passage names them, never \"not named\" when a passage names them. "
        + ("Every loan, guarantee, award, round or project financing among the lines of \"The year's events\" that heads the "
           "notes, to one named recipient in scope, is a capital row with that line's date, amount and sources; and a company "
           "such a line names as acting in the niche has a row among the companies. " if block else "") + ONE_STATE +
        "Capital: where money goes in this niche, from public sources only (programs, grants, loans, project "
        "finance, announced rounds), each row dated and cited. Incumbents: every company the notes name as active in the "
        "niche, the established ones and the newer ones, and never fewer private venture-backed companies than the notes "
        "name with a funding round: a reader of this table is a venture investor; "
        # chain 845 (all four readers of datacenter and storage try 4: no company for the sub-segment the report itself
        # called the largest; Jupiter Power in Capital with no row; no engine or turbine supplier)
        "each sub-segment the scope names has a company where the notes name one that works in it (for storage on a grid, "
        "the owners and operators of the batteries there and the makers whose systems they install), and a company a capital "
        "row names that builds, owns or operates in the niche has a row here too; "
        # chain 930 (C29, both readers of LNG try 2 of chain 930: Freeport LNG and Cove Point, two of the nine operating
        # terminals, had no row while the notes named them)
        "the owner of every operating asset of the niche the notes or the series name (each terminal, plant, mine or "
        "network) has a row, with the asset named in value; "
        # chain 930 (C89, both readers of LNG try 5 of chain 930: Sempra and Port Arthur LNG had no row, while a cited
        # page named Port Arthur Phase 2 among the year's decisions to build)
        "so has the owner of every asset a cited passage names as under construction or decided on in the twelve months; "
        "kind is what the company is in the niche (for example \"Reactor "
        "developer\"); metric is \"Role in the niche\" and value is one line from the sources on what it does there, in "
        "words: a figure is written in it only when the figure is the point of the line and a cited passage gives it. "
        # session 14500: the company's status and its latest round, only as the notes state them
        "status is Public when the notes say the company is listed on an exchange (then ticker is its ticker, else empty), "
        "Private when the notes say it is privately held or give it a venture round and no listing, or when a listing it filed "
        # chain 930 (both readers of EV try 2: IONNA, a joint venture of eight automakers, written "Subsidiary")
        "or launched was postponed or withdrawn (say so in value, with the month); a joint venture that several companies own "
        "together is Private, never Subsidiary, and value names its owners as the notes give them; "
        # chain 930 (C71, both readers of RNG try 4: BerQ RNG, "a portfolio company of Lotus Infrastructure Partners" in its
        # own cited page, stood "Not stated"; Enverus, backed by Blackstone's funds, written Subsidiary in time to connect try 4)
        "a company that investment funds own (a portfolio company of a private equity or infrastructure firm, a company "
        "backed by its funds) is Private, and value names the firm as the notes give it; "
        "Subsidiary when the notes "
        "say another company owns it (name the owner in value), State-owned, Government or Nonprofit as the notes say, and "
        "\"Not stated\" when the notes do not say: never guess a status. latest_round, for a company that is not listed: its "
        "latest announced funding round exactly as the notes give it, in the form \"Series B, USD 60 million, March 2026, led "
        "by <investor>\" with only the parts the notes give, and latest_round_sources the sources that give it; empty for a "
        "listed company and when the notes give no round. "
        # chain 930 (C54, both readers of geothermal try 3 of chain 930: Zanskar's latest round written as its USD 40
        # million credit facility of April 2026, while its Series C of USD 115 million in January 2026 was its latest
        # equity; Sage Geosystems "Not stated" while its SEC Form D filings record its sales of shares)
        "latest_round is a round of equity (a seed, a Series, a growth round, a convertible note sold to investors); a "
        "credit facility, a loan or a grant is a capital row, never the latest round; a company that filed an SEC Form D "
        "is Private unless the notes say it is listed or owned by another, and the Form D's total sold is a round only "
        "with its date. "
        # chain 930 (C65, reader a of RNG try 4 of chain 930: OPAL's USD 180 million preferred stock facility of March 2026,
        # in the release the report cited, missing while USD 9.4 million of OPAL's tax-credit sales stood as its row)
        "Every financing of the twelve months the notes give for a company of the table (a round, notes, a credit facility, "
        "preferred stock) is a capital row; a company's larger raise is never left out while a smaller one stands. "
        # chain 930 (C70, reader a of LNG try 4 of chain 930: Wilmington Trust, the term loan's agent, written as its investor)
        "An agent, a trustee or an arranger of a loan is named as such, never as its investor or lender. "
        # chain 930 (C60, reader b of EV try 5 of chain 930: EVgo's 5,530 stalls written as its own public stalls while
        # its release splits them into 4,020 public, 1,390 run for partners and 120 for robotaxis; the rows counted in
        # six units, stations, stalls, chargers, locations, sites and stores, while the series' own publisher counts
        # public ports by network)
        "When a page splits a company's figure into parts inside and outside the niche's scope (public and fleet, owned "
        "and run for others), value gives the part inside the scope and names what it counts. When the notes give the "
        "niche's own measure by company from the publisher of the niche's series (ports by network), each row gives "
        "that count first, in that unit, beside any count of the company's own. In a capital row, amount holds one figure and its scale and nothing else (2.7 billion, up to 1.9 billion); what "
        "it is for goes in kind, and a row is one award or round to one recipient. A company one state owns in majority (Orano) is "
        "State-owned, never Public; a company that states and companies own together with no state holding half "
        # chain 930 (C67, both readers of uranium try 3 of chain 930, 7 and 7: Urenco written State-owned, "privately held:
        # one third each by the UK government, the Dutch government, and E.ON and RWE")
        "(Urenco) is Private, its owners and their shares in value; a company listed outside the United States is Public with its exchange in ticker "
        "(\"LSE: GTC\"). The round's name is the source's own (\"Series B\", \"growth equity\", \"financing\"): never a remark "
        "of yours about it. "
        # chain 930 (C95, both readers of LNG try 5 of chain 930: Delfin's amount "not disclosed", while the cited release
        # is titled "$5 Billion Final Investment Decision")
        "An amount is \"not disclosed\" only when no cited page gives it, the page's title included. "
        "value says what the company makes or does in the niche, never that a page names or lists it; "
        "a company of which the notes say nothing more than its name is left out. as_of is the date of the newest fact in the row. "
        + (f"Every company of the niche's store has its row, {n_store} of them, and a company the store lacks only when the notes say much of it" if n_store
           else "At most eighteen companies (when the notes name more, those the notes say most about, with every private "
                "venture-backed one that has a round)") +
        f" and at most {'twenty' if n_store else 'twelve'} capital rows (the largest and the latest, private rounds "
        "among them). Where the notes give a company two rounds, latest_round is the later one; where two sources give one "
        "round, cite the company's release or the established press before a list or a blog. "
        f"Risks: what could go wrong for the market as it stands on {day_words(today.isoformat())}, each cited: a risk that a "
        "later law, ruling or event in the notes has settled is not a risk (where the notes say a credit was kept to 2033, "
        "never ask whether it will be extended); not_known names the one thing still open today that a reader could look "
        "up. "
        # chain 930 (C92, both readers of time to connect try 5 of chain 930: "Automated review so far covers the intake of
        # applications, not the studies", from one grid operator's tool, while the report's own company rows run studies)
        "A risk never says a practice or a technology does not yet do what a company row of these notes says it does: it "
        "names whose practice it holds for. "
        # chain 930 (C94, reader a of time to connect try 5 of chain 930: a 452 GW queue set against one quarter's 4.0 GW of
        # new plants, while the operator's own page puts 37.8% of the queue in another kind)
        "A risk never sets a stock (a queue, a total in place) against one period's flow (a quarter's new plants) as if one "
        "measured the other, and a total that its cited page splits by kind is given with the split when a kind is outside "
        "the niche. "
        # chain 930 (C100, both readers of curtailment try 5 of chain 930: a release's "construction expected to start in
        # 2027" read as missing the tax law's date for beginning construction, which work or spending can meet earlier)
        "A company's planned construction start is never read as a law's test (beginning of construction, placed in "
        "service): a risk to a named company from a law's date cites the company's own words on that test. "
        # chain 930 (C96, both readers of LNG try 5 of chain 930: "whether any Chinese tariff on US LNG still applies" read
        # from a fact sheet that suspends only the measures announced since 4 March 2025, while the tariff dates from
        # 4 February 2025)
        "A page that suspends, lifts or keeps measures by their dates (those announced since a day) covers only the measures "
        "of those dates: one dated before that day is not said lifted, and not said open, from that page. "
        "Write a lender's or an agency's name in full the first time. " + NEUTRAL + HOUSE), notes, SCHEMA_M2, model=None)      # session 14500: the run's writer model
    m2 = st_.join(m2, r.store_rows, tb.corp_keys, log, r, str((store_list or {}).get("key") or ""))      # chain 975: the checked cells, before anything is looked up or cut
    # chain 845: what the companies the structure call left without a status are, looked up once (status_pass)
    r.status_found = {}
    lacking = no_status_names(m2)
    if lacking and r.cost + STATUS_USD <= r.max_usd:
        r.status_found = status_pass(r, lacking, sysm, log, today)
    elif lacking:
        log(f"    companies without a status: {len(lacking)}; USD {STATUS_USD:.2f} is not left under the ceiling; not looked up")
    # session 14500 (the owner's word of 6 December 2026: nothing about batteries or storage): a round or a company whose
    # row is about them is left out here, before the writing, so that no sentence is written from it
    def about_storage(x, keys):
        return NOT_SHOWN_TEXT.search(" ".join(str(x.get(k) or "") for k in keys))
    for x in [x for x in m2["capital"]["rounds"] if about_storage(x, ("company", "kind"))]:
        log(f"  capital row left out, it is about batteries or storage: {x['company']!r}, {x['kind'][:80]!r}")
    for x in [x for x in m2["incumbents"]["players"] if about_storage(x, ("name", "kind", "value"))]:
        log(f"  company left out, its row is about batteries or storage: {x['name']!r}")
    m2 = dict(m2, capital=dict(m2["capital"], rounds=[x for x in m2["capital"]["rounds"] if not about_storage(x, ("company", "kind"))]),
              incumbents=dict(m2["incumbents"], players=[x for x in m2["incumbents"]["players"] if not about_storage(x, ("name", "kind", "value"))]))
    m2 = dict(m2, incumbents=dict(m2["incumbents"], players=tb.incumbents_checked(m2["incumbents"]["players"], log)))
    m2 = dict(m2, capital=dict(m2["capital"], rounds=[x for x in tb.listed_rounds(m2["capital"]["rounds"], m2["incumbents"]["players"], log)
                                                        if not NOT_A_RECIPIENT.search(f"{x.get('company', '')} | {x.get('kind', '')}")]))
    m2 = dict(m2, capital=dict(m2["capital"], rounds=capital_of_the_year(m2["capital"]["rounds"], m2["incumbents"]["players"], today, log)))
    r.partial["m2"] = m2
    # the series: the warehouse's first, then the EIA's; one classification call on the entries nearest the niche and its
    # trends (chain 805: the whole catalog is about 19,500 lines), then the pulls in code
    trend_text = " ".join(f"{t['title']} {t['claim']} {t.get('measure', '')}" for t in m1["trends"])
    offered = sr.narrow(cat, f"{trend_text} {' '.join(words)}", us_first=us_geo(geography), primary=niche)
    log(f"  series offered to the pick: {len(offered)} of {len(cat)}")
    picks = dict(named)
    rest = [n for n in range(1, len(m1["trends"]) + 1) if n not in named]
    if rest:         # a trend written without a series is offered to the classification call, as before
        r.guard("series pick")
        used = {v["id"] for v in named.values()}
        got = pick_series(r, [m1["trends"][n - 1] for n in rest], [e for e in offered if e["id"] not in used], log)
        for k, v in got.items():
            picks[rest[k - 1]] = v
    by_id = {e["id"]: e for e in cat}
    # chain 805: a series is drawn beside a trend only when it names the trend's subject (series.shares_subject).
    # chain 905 (run b25435: "Annual capacity additions level off" beside ERCOT's battery power added in twelve months,
    # refused for its words): a series the fit check judged one of the niche's own is not refused for its title's words;
    # the writer titles the trend again beside its series, as for every drawn trend
    mine_ids = {f["id"] for f in fit["fits"]} if fit["how"] == "listed" else set()
    for n in list(picks):
        e = by_id.get(picks[n]["id"])
        if e is not None and picks[n]["id"] not in mine_ids and not sr.shares_subject(m1["trends"][n - 1]["title"], e):
            log(f"  trend {n}: {picks[n]['id']} does not name the trend's subject ({m1['trends'][n - 1]['title']!r}); the trend is not drawn")
            del picks[n]
    picks = sr.one_chart_a_measure(picks, by_id, log) if fit.get("per_table", 2) == 2 else \
        sr.one_chart_a_measure(picks, by_id, log, per_table=fit["per_table"])      # session 12410 (T10): one chart a measure; chain 930 (C21): a niche's own cap
    count = series_count or sr.Count(None)
    series, pulls = {}, []
    for n, p in sorted(picks.items()):
        try:
            s = sr.pull(by_id[p["id"]], count, TABLE_DIR or ip.OUT_DIR, log, raw_dir)
            # session 14500: a series that ends more than two years back says nothing of the market now (a run of 6
            # December drew a peak load series that ended in 2016), and a second series with the same latest value for
            # the same period is the same measure under another publisher's name (two charts of nuclear generation)
            last = next((q for q in reversed(s["points"]) if q[1] is not None), None)
            year = None if by_id[p["id"]].get("table") in sr.SETTLED_TO else ends_before(s, dt.date.today())      # chain 975
            if year is not None:
                log(f"  trend {n}: the series {p['id']} ends in {year}; the trend is not drawn")
                pulls.append({"trend": n, "id": p["id"], "ok": False, "error": f"ends in {year}"})
                continue
            # chain 975 (curtailment try 3: solar cut in all, and solar cut for local lines, nearly one in November): two variables
            # of one table are two measures, whatever their last values
            twin = next((k for k, o in series.items() if o["points"] and by_id[picks[k]["id"]].get("table") != (by_id[p["id"]].get("table") or "") and str(o["points"][-1][0])[:4] == str(last[0])[:4] and o["points"][-1][1]
                         and abs(o["points"][-1][1] - last[1]) <= 0.001 * abs(o["points"][-1][1]) and clean(o["unit"]).lower()[:8] == clean(s["unit"]).lower()[:8]), None)
            if twin is not None:
                log(f"  trend {n}: the series {p['id']} holds the same latest value as trend {twin}'s chart; the trend is not drawn")
                pulls.append({"trend": n, "id": p["id"], "ok": False, "error": f"the same measure as trend {twin}"})
                continue
            series[n] = dict(s, why=p["why"])
            pulls.append({"trend": n, "id": p["id"], "ok": True, "points": len(s["points"])})
        except Exception as exc:
            pulls.append({"trend": n, "id": p["id"], "ok": False, "error": f"{type(exc).__name__}: {str(exc)[:200]}"})
            log(f"  trend {n}: the series {p['id']} could not be pulled ({type(exc).__name__}: {str(exc)[:160]}); the trend is not drawn")
    # each series is a source of the run: its numbers are the text its sentence is checked against
    series_ids = {}
    for n, s in series.items():
        if s["source"] == "ERW":
            eid = f"E{len(r.erw) + 1}"
            r.erw.append({"id": eid, "tool": "series", "args": {"table": s["url"][4:]}, "result": sr.describe(s) + in_millions(s), "error": False})
            series_ids[n] = eid
        else:
            series_ids[n] = r.source(browse_url(s), f"{s['note']}: {s['title']}", cited=sr.describe(s))
            r.sources[browse_url(s)]["retrieved"] = s["retrieved"]
    # chain 930 (C59): the whole a drawn series is a part of, from the same table, given beside it
    wholes = {}
    for n, s in series.items():
        wid = whole_of(picks[n]["id"], by_id) if s["source"] == "ERW" and n in picks else None
        if not wid:
            continue
        try:
            ws = sr.pull(by_id[wid], count, TABLE_DIR or ip.OUT_DIR, log, raw_dir)
        except Exception as exc:
            log(f"  trend {n}: the whole its series is a part of, {wid}, could not be pulled ({type(exc).__name__}: {str(exc)[:120]})")
            continue
        wholes[n] = sr.describe(ws, for_writer=True)
        e_ = next((x for x in r.erw if x["id"] == series_ids.get(n)), None)
        if e_ is not None:
            e_["result"] = f"{e_['result']}\nThe whole it is a part of, {ws.get('title') or wid}: {sr.describe(ws)}\n{shares_of(s, ws)}"
            s["whole"] = wid
        wholes[n] += "\n" + shares_of(s, ws)
        log(f"  trend {n}: the whole its series is a part of is given beside it: {wid}")
    # the writing: one call on the run's model, every number from the material given
    blocks = []
    for n, t in enumerate(m1["trends"], 1):
        passages = " | ".join(x[:400] for x in r.texts_of(t["sources"])[:6])
        # session 14500: what the series' table holds, in the table's own words, so that the Fact says what is counted
        about = table_about(series[n]["url"][4:], full=True) if n in series and series[n]["source"] == "ERW" else ""
        # chain 930 (both readers of LNG try 9: the Strait of Hormuz closed from 28 February 2026, which set the March
        # export peak the first trend draws, and the report never said so): the year's events of the month of a drawn
        # series' highest value, or of the month before it, are named in its block with their passages
        peak = peak_events(series[n], getattr(r, "year_events", None) or []) if n in series else []
        peak_lines = "".join(f"\n- {e['date']} | rank {e['rank']} | {e['what']} [{', '.join(e['ids'])}]: "
                             + (" | ".join(" ".join(x.split())[:400] for x in r.texts_of(e["ids"])[:3]) or "no passage") for e in peak)
        blocks.append(f"Trend {n}: {t['title']}\nClaim (cited): {t['claim']}\nCited passages: {passages or 'none'}\n"
                      f"Series: {sr.describe(series[n], for_writer=True) if n in series else 'none'}" + (f"\nWhat the series' table holds: {about}" if about else "")
                      + (f"\nThe whole the series is a part of, from the same table (C48: the part's share of it in both years): {wholes[n]}" if n in wholes else "")
                      + (f"\nThe year's events of the month of its highest value or the month before:{peak_lines}" if peak_lines else ""))
    cap_lines = "\n".join(f"- {x['date']} {x['company']} {x['kind']} {x['amount']} {x['currency']} ({', '.join(x['sources'])})" for x in m2["capital"]["rounds"][:20])
    # chain 975 (four writers: "the list stops at 20 of 28; my sentence omits line equipment and engineering firms")
    inc_lines = "\n".join(f"- {x['name']} ({x['kind']}): {x['value']}" for x in m2["incumbents"]["players"][:60])
    tim = m1["timing"]
    r.guard("market write")
    w_system = (
        "You write short, plain sentences for an investor's market report. Use only the numbers given in the material, "
        "copied exactly as written there (you may round a value to fewer digits, never change it). Never invent a number, "
        "a company or a date. " + NEUTRAL + HOUSE + " No em dashes.")
    w_user = (
        f"Niche: {niche}\n\nFor each trend write the trend's Fact, two sentences at most. The first states the trend with its number: from "
        "the series when one is given (its latest value, the change from a year earlier, and one longer change: over five or ten "
        "years when the series' lines give it, else since its highest value, never from a first year decades back; each as the "
        "series' own lines give it; a monthly or weekly value is compared with the same "
        "period a year earlier, never with the period just before it), else from the cited passages. The "
        "second, only when the cited passages support it, says what they report this means for the niche, with their number; "
        "when a trend's block names the year's events of the month of its highest value, the second sentence names the event "
        "that bears on it (what happened, its date) as its line and passages give it, with their sources, and never sets a "
        "passage's other figure for the series' own measure beside the series' value. "
        "State each figure plainly, as a publisher would (what is counted, its value and unit, the period), and say exactly what "
        "the series counts, in the words of its table's description when one is given, never as something broader; never "
        "write the words \"the series\", \"the passages\", \"the cited passages\" or \"the sources report\", and write a date "
        "in words (19 June 2026), never as 2026-06-19. "
        "Take every number from the series or the cited passages only, never from the claim alone: a number that is not "
        "in them is not written. Write a series' values rounded to whole numbers with thousands separators (1,503,310), or to "
        "one decimal below 100, in the series' own unit; a price or a rate per unit (USD per Mcf, USD per MWh, cents per kWh) "
        "keeps the decimals its series gives (USD 6.95 per Mcf, never 7.0); compare its latest value with an earlier year it holds that is not zero. "
        "When a passage gives a figure for the same thing as the series in another unit or scope, write the series' figure and say "
        "what the series counts; never set two figures that disagree side by side. When a series is given, every value of "
        "its own measure in the Fact (each year's level, each change) is the series' value for that year; a passage's other "
        "value for the same measure and year, even one close to it, is not written. "
        "For each trend that has a series also write its title again, in title: at most twelve words, sentence case, no figure, "
        "saying what the series' own figures show and in the direction they show it. A title that says rising or growing "
        "over figures that fell or stood still is wrong; so is a title that names a subject the series does not count "
        "(datacenters over a series of generation projects, new reactors over a count of the operating fleet): name what "
        "is counted. For a trend with no series, title is empty. A yearly value is the value for that year (\"in 2025\"), "
        "never for its first day. "
        # chain 930 (both readers of EV try 2 of chain 930: three titles saying "rose every year" over yearly series that
        # end in 2025, while the year's own news was fewer new fast ports and fewer EVs sold)
        # chain 930 (reader a of LNG try 1 of chain 930: September 2026's total set 7.1% below March's, a month of 30 days
        # against one of 31; per day the gap was 4.0%)
        "A month's total (a volume, an output, a count of the month) is set against the same month of another year or a month "
        "of the same number of days, and never ranked as the highest or lowest among months of other lengths: a total of 30 "
        "days below one of 31 says nothing of the rate. "
        # chain 930 (C42, both readers of curtailment try 2 of chain 930: "fell from April's high", the spring peak of a
        # share that peaks each spring, titled as a trend, while October against October a year before was the year's change)
        "A monthly series that peaks in the same season each year (a share, a total, a price) is titled by its latest month "
        "against the same month a year before, never by a fall from or a rise to the same year's seasonal peak. "
        # chain 930 (C58, both readers of curtailment try 3 of chain 930: "a rise of 747%" from November 2025, the lowest
        # November since 2017, while November 2026 stood about 35% above November 2024)
        "When the month a year before is the lowest of that month in five years or more, the Fact also gives the change "
        "against the same month two years before and the year to date against the same months of the year before, and the "
        "title follows the year to date. "
        # chain 930 (C69, both readers of LNG try 4 of chain 930: "Plaquemines LNG exports up more than a third on the
        # year" against September 2025, while the terminal was ramping up and its exports have been flat since October 2025)
        "When the series begins less than two years before its latest value (a plant or a program starting up), the change "
        "from a year before measures the start-up: the Fact says so and gives the level of the last twelve months (flat "
        "since a month, or still rising), and the title follows that level. "
        # chain 930 (C74, both readers of geothermal try 4 of chain 930: "The fleet yields less electricity per MW than in
        # 2018", measured from 76.0% in 2018, the series' high, while 2019 to 2023 stood level at 69.0 to 69.8% and the fall
        # came in 2024)
        "A change is never measured from a year or a month that stands apart from those beside it (the series' high with "
        "the years after it level below): the Fact, or the risk, measures from the level that follows and names the year "
        "apart as such. "
        # chain 930 (C101, reader a of curtailment try 5 of chain 930: November 2026 set against November 2024 and 2021,
        # with the year-earlier month, the lowest November since 2017, given without its change: read as picked years)
        "A Fact on a monthly series always gives the change from the same month a year earlier; when that month stands "
        "apart, the Fact says so beside it and gives a longer change as well. "
        # chain 930 (C86, both readers of LNG try 5 of chain 930: "US LNG exports rose on a year to their highest
        # September", while March 2026, 573,089 MMcf, was the highest month the chart draws and the Fact called it "close
        # to" December 2025)
        "When the series' highest value falls inside the twelve months, the Fact names it as the highest, with its month, "
        "and no title calls a lower month a high. "
        # chain 930 (C88, both readers of LNG try 5 of chain 930: Sabine Pass's export price in USD per Mcf at the
        # terminal set beside Europe's and Asia's benchmark averages in USD per MMBtu where the gas arrives)
        "Two prices are compared only in one unit and at one point of sale: a price at the plant or the terminal and a "
        "price where the buyer takes delivery are said to be at different points, and their units are never mixed. "
        # chain 930 (C61, reader a of EV try 5 of chain 930: EVgo's quarter told by its use per stall falling from 295
        # to 283 kWh a day and its revenue, while the same release gave charging revenue up 29% and use per stall up 7%
        # without the automakers' charging programs)
        "When a cited passage gives a company's or a market's figure two ways (in total and without one part, reported "
        "and adjusted), the sentence gives both, never only the one that falls or only the one that rises. "
        # chain 930 (C80, both readers of time to connect try 4 of chain 930: 549,988 MW entering the queues in 2025
        # beside 549 GW holding interconnection agreements in one Fact, "a copy error" to a reader)
        "A Fact never sets beside its figure another figure of nearly the same size that counts a different thing: that "
        "figure goes where its own subject is told, or is left out. "
        # chain 930 (C106, reader a of curtailment try 5 of chain 930: 21,112 MW of batteries "in California", a figure
        # that counts about 2,000 MW in Nevada and Arizona)
        "A figure is written for the area its page gives it for: a total that counts neighbouring states is never one "
        "state's. "
        # chain 930 (C26, both readers of LNG try 2 of chain 930: "the March high came after the Strait of Hormuz closed",
        # while March was 0.7% a day above December 2025, before the closure)
        "A series' value is never joined to an event by words of time (\"after\", \"following\", \"since\", \"as\") unless a "
        "cited passage says the event moved that measure; when the series stood near the same level before the event, the "
        "Fact says so with that earlier value. "
        # chain 930 (C39, both readers of geothermal try 2 of chain 930: "capacity in operation fell slightly after years of
        # rises" on a change of 9.0 MW (0.3%), "noise, read as a turn")
        "A change of less than one percent between the two values a title compares is written as little changed, never as a "
        "rise, a fall or a turn; the Fact gives its figure. "
        # chain 930 (C35, reader b of wood pellets try 2 of chain 930: "edged up over the year" from the table's May 2026,
        # while the cited EIA page gave September 2026's export price, 4.4% below September 2025's)
        "When a cited passage gives the same measure for a month later than the series' last value, the Fact gives that "
        "month's value with its date beside the series' own. "
        # chain 930 (C35, amended: both readers of geothermal try 3 of chain 930 read a title about September 2026 above a
        # chart that ends in December 2025 as a title its chart does not show)
        "The title is of the chart's own values; when the later value runs the other way, the title ends with that "
        "month's direction in words (\", before a fall in September 2026\"), so no title's direction is one the later "
        "value contradicts. "
        # chain 930 (C47, both readers of EV try 4 of chain 930: "rose most in the latest year" for fast ports, while the
        # cited count to 15 December 2026 gave 13,422 ports added in 2026 against 17,206 in 2025)
        "When a cited page gives a running count for the current year (a stock or a total to a day), the Fact sets the "
        "year's gain so far against the whole gain of the year before, and a title never says the latest year rose most "
        "when the gain so far is smaller. "
        # chain 930 (C48, both readers of uranium try 2 of chain 930: "foreign-origin uranium fell by about a sixth" while
        # all purchases fell 16% and the US share slipped from 8% to 7%; "foreign enrichment fell by a fifth" while
        # Russia's share of it rose from 20% to 26%)
        "When a trend's series is a part of a whole the notes or the tables also give (a part by origin, by source, by "
        "kind), the Fact gives the part's share of the whole in both years beside its amount, and the title follows the "
        "share when the whole moved too: a part that fell only as the whole fell is never titled as a fall; when the notes "
        "give a named part (one country, one fuel) whose share moved the other way, the Fact says so with both shares. "
        # chain 930 (C48 amended, reader a of uranium try 3 of chain 930, 7: "the title is about the foreign-origin share,
        # but the chart draws pounds bought")
        "Such a title names what the chart draws first and its share after it (\"Foreign-origin uranium bought fell with "
        "all purchases, its share near 93%\"), never the share alone. "
        # chain 930 (C68, both readers of uranium try 3 of chain 930, 7 and 7: EIA's third-quarter output, down 78%, used
        # as evidence while EIA says the report is under review for inconsistencies)
        "When a cited page says its own figure is under review, preliminary and to be revised, or inconsistent, the "
        "sentence gives that with the figure, or the figure is not used. "
        # chain 930 (C50, both readers of RNG try 3 of chain 930: "USD 162.71 in the week of 11 April 2022, the highest of
        # the 240 weeks drawn", the first week of the window, while the table runs from 2015 with higher weeks before it)
        "When the highest or lowest of the values drawn is the first value drawn, the Fact never names it as a high or a "
        "low: the series runs before the window. "
        # chain 930 (C91, both readers of time to connect try 5 of chain 930: "the highest since 2004" of a series whose
        # first year is 2004, read as if 2004 stood higher)
        "A high or a low is named against the span it is drawn from (\"the highest of any year from 2004 to 2025\"), "
        "never as \"since\" the first year or month drawn, which reads as if that one stood higher. "
        # chain 930 (C51, both readers of RNG try 3 of chain 930: Montauk's default written as a D3 price below USD 1.00,
        # while its 10-Q joins that price to trailing EBITDA below USD 10 million)
        "When a cited passage sets a condition of several parts (a covenant, a default, a trigger, a test), the sentence "
        "gives every part, never one alone. "
        # chain 930 (C63, reader b of RNG try 4 of chain 930: Montauk's expected default of 31 December told by its covenant
        # of a D3 price below USD 1.00 and trailing EBITDA below USD 10 million, while the report's own D3 price stood at
        # USD 2.47; the same 10-Q holds its leverage, coverage and liquidity covenants)
        "When a filing says a default or a breach is expected, the sentence gives the covenant or the cause the filing "
        "itself names; a condition the material's own figures show is not met is never written as the cause, and when "
        "the filing names none, the sentence says the filing does not name it. "
        # chain 930 (C31, reader b of RNG try 2 of chain 930: August 2026's D3 RINs set against August 2021's across EPA's
        # rule of 2025 that counts renewable natural gas's RINs at pipeline injection)
        "When the notes say a series' counting rule or definition changed in a year, its longer change is taken from that "
        "year on, never across the change, and the Fact names the change with its date. "
        # chain 930 (C30, reader b of curtailment try 1 of chain 930: "the release does not say what drives the rest", where
        # it does; "which further utilities have dates to join" as not known, where two cited pages name them)
        "A risk's \"not known\" and an open question never ask what a cited passage answers: read every passage of the "
        "notes on that subject first, and ask what is left open after it. "
        # chain 930 (C66, reader a of RNG try 4 of chain 930: "will 2026's D3 generation meet the 1.36 billion requirement?"
        # while the report's own monthly values already passed it by 0.07 to 0.18 billion)
        "Nor does an open question ask what the material's own figures answer (a requirement set against the year's "
        "values so far): work the sum first. "
        # chain 930 (C84, both readers of RNG try 5 of chain 930: D3 RINs of January to August 2026 already 73% of EPA's
        # 1.36 billion for the year, a pace near 1.49 billion, the oversupply behind the falling D3 price, never said)
        "When a cited requirement, mandate or target for the year stands beside a series of the same unit, the Fact sets "
        "the year to date against it: the share met so far and the pace of the months held. "
        # chain 930 (C75, both readers of geothermal try 4 of chain 930: "Who will buy new geothermal power other than
        # technology companies?" given two deals with Meta as its evidence, while the report's own timeline named NV Energy
        # as a buyer and CC Power had signed with XGS)
        "An open question's evidence bears on what it asks: a question on who else buys gives the buyers the notes name "
        "beside those it sets apart, never only the deals of those it sets apart. "
        # chain 930 (C105, both readers of geothermal try 5 of chain 930: NV Energy given as a buyer "beyond technology
        # companies", while its agreements with Ormat and Zanskar serve Google and Amazon through a tariff)
        "A buyer through a utility's tariff or contract for a named customer is that customer, and is written so. "
        "No two titles say the same thing in the same words: each says how its own series moved (by how much in words, "
        "faster or slower than before, from when). A yearly series whose last value is for a year before this one says, in "
        "its Fact's second sentence, what a cited passage gives of this year's change in the same subject, with its date, "
        "when one does. "
        "A passage's count \"since\" a year or \"so far\" is as of the passage's own date: write it with that date, or "
        "leave it out; never as today's. Say what kind of thing a series counts (power plants, reactors, utilities' "
        "purchases), so that no reader takes a neighbouring measure for the niche's own. "
        f"Then: timing, two sentences of evidence that the market is {tim['stage']}: the stage is printed beside them, so "
        "never write \"the market is ...\" or name the stage; give the two facts that show it; capital, two sentences on where money goes, from the rows: a row whose kind says it refinances earlier debt is named as a refinancing and not counted as new money; the first on the largest public money (loans, awards, grants of a government) when the rows hold any, and nothing of public money when they hold none (a private equity firm's commitment and a bank's loan are private money), the second on the largest private rounds when the rows hold any, each with its amount and month; " + (
        # chain 930 (C77, both readers of geothermal try 4 of chain 930: the capital lead gave DOE's selection and Fervo's
        # Series E, and left out the year's three largest raises in its own rows: Fervo's initial public offering of USD
        # 2.174 billion and Ormat's notes of USD 1 billion and shares of USD 592.9 million)
        "when the rows hold a listing or a listed company's offering of shares or notes, a third sentence on the largest of "
        "them, with its amount and month; "
        # chain 930 (C98, both readers of curtailment try 5 of chain 930: "no venture or growth round ... was found for a
        # California company that takes up surplus solar", from two newsrooms)
        "a sentence that no round was found names the companies whose pages were read, never a whole kind of company; ") + "incumbents, one sentence on who the "
        "companies are and what kinds they fall into (write \"companies\", never the word \"incumbents\").\n\n"
        + "\n\n".join(blocks) + "\n\nTiming evidence:\n" + "\n".join(f"- {e['text']}" for e in tim["evidence"][:8])
        + f"\n\nCapital rows:\n{cap_lines or 'none'}\n\nIncumbents:\n{inc_lines or 'none'}")
    w = ask_json(r, "write: facts, timing, capital, incumbents", w_system, w_user, SCHEMA_WRITE, max_tokens=4000)
    # session 14500: a run of 6 December got 78 tokens back (one Fact that broke off in three dots, no timing): an answer
    # that is not whole is asked for once more, and the run goes on with the better of the two
    missing = write_missing(w, sorted(series))
    if missing:
        log(f"  the writing came back incomplete ({missing}); asked once more")
        w2 = ask_json(r, "write: facts, timing, capital, incumbents (again)", w_system,
                      w_user + f"\n\nAn earlier answer was incomplete ({missing}). Write every field in full: one Fact for each of the "
                      f"{len(m1['trends'])} trends, then the timing, capital and incumbents sentences. Never end a sentence with an ellipsis.",
                      SCHEMA_WRITE, max_tokens=4000)
        if len(write_missing(w2, sorted(series))) < len(missing):
            w = w2
    facts = {x["n"]: x["fact"] for x in w.get("trends") or [] if isinstance(x.get("n"), int)}
    # session 14500: a drawn trend's title as the writer wrote it again beside the series (a title of the structure step
    # said "is growing" over a series that stood still, and "datacenter waits" over a series of generation projects)
    for x in w.get("trends") or []:
        n, new = x.get("n"), clean(x.get("title") or "").rstrip(".")
        if isinstance(n, int) and n in series and 1 <= n <= len(m1["trends"]) and 12 <= len(new) <= 110 and not re.search(r"\d", re.sub(r"\b(?:19|20)\d\d\b", "", new)) \
                and not NOT_SHOWN_SUBJECT.search(new) and since_first(new, series[n]) and since_first(new, series[n]) != m1["trends"][n - 1]["title"]:
            new = year_before_named(since_first(new, series[n]), series[n])
            log(f"  trend {n}: titled again beside its series: {m1['trends'][n - 1]['title']!r} -> {new!r}")
            m1["trends"][n - 1]["title"] = new
    # policy: the policy monitor's tables first (policy_actions), the small model picks those that bear on the niche
    words = tb.policy_words(head_of(niche), {"merchant", "operators", "software", "mapping", "sensing"})
    pol = on_the_niche(tb.policy_candidates(words or [niche], **({"most": 400} if getattr(r, "store_rows", None) else {})), niche, fit, log, bool(getattr(r, "store_rows", None)))
    chosen = {"fact": m1.get("policy_fact", ""), "actions": []}
    if len(pol):
        r.guard("policy pick")
        # session 14500: at most ten actions, one a docket, each with a plain line on what it does (the run of 6 December
        # listed 22, seven of them notices of one docket, each with a line of judgment words)
        chosen = ask_json(r, "classify: policy actions", "You pick, from a list of policy actions, those that bear directly on a niche, by event_id. "
                          "Pick at most ten, the ones that bear on it most directly, and never two notices of the same docket or project "
                          "(keep the newest). "
                          # chain 930 (both readers of LNG try 1 of chain 930: the Policy section listed applications and notices
                          # of comment, left out the decisions, and its why lines restated the titles)
                          "An order, a final rule, an authorization or a court's decision is picked before an application, a notice "
                          "of intent or a request for comments on the same subject; a notice is picked only when nothing decided bears on it. "
                          "why_it_matters is at most sixteen words that say what the action does and to whom (the plant, the company or the rule it names), taken from its title, and never the title's own words in the same order: "
                          "a plain statement, with no word of judgment (signals, demonstrates, momentum, validates, major). Leave fact empty. "
                          "An action bears directly only when it names the niche's own subject: its technology, its product or the rule "
                          "that governs it. An action about a neighbouring technology, another fuel, a single project elsewhere or the "
                          "grid at large is not picked; three that bear on the niche are better than ten that pad, and none is an answer. "
                          # chain 825 (both verdicts on run 1a6cba: six of ten actions were licence renewals in a report on restarts and uprates)
                          "An action that keeps things as they are (a licence renewed, ownership transferred in a merger, a plant's "
                          "continued operation) is not picked unless the niche itself names renewals, ownership or that plant's restart. " + NEUTRAL,
                          f"Niche: {niche}\n\nCandidate policy actions (the ERW table policy_actions):\n" + "\n".join(
                              f"{x['event_id']} | {x['agency']} {x['action_type']} {x['event_date']} | {cut_words(x['title'], 200)}" for x in pol.to_dict("records")),
                          SCHEMA_POLICY, max_tokens=2000)      # session 14500: on the run's model (the small one picked reactor permits for a datacenter niche)
    report = market_report(niche, stage, geography, r, m1, m2, series, series_ids, facts, w, chosen, pol, log)
    last = {}
    if getattr(r, "store_rows", None) and os.environ.get("THESIS_LAST_READ", "1") != "0":
        # chain 975: the finished report beside its own pages and the checked facts, read once more (last_read.py says why)
        try:
            r.guard("last read")
            last = ask_json(r, "last read: the report against its pages", lr.SYSTEM + " " + NEUTRAL, lr.message(report, list(r.sources.values()) + list(r.erw), getattr(r, "year_events", None)), lr.SCHEMA, max_tokens=6000)
        except (RuntimeError, ValueError) as exc:      # the report stands without it
            log(f"  last read: not made ({exc})")
    if last:
        report = read_last(report, last, r, log)
    key = secrets.token_urlsafe(32)
    request = pitchbook_request(run_id, niche, geography, [], [{"search_phrases": [t["title"]]} for t in m1["trends"]], key)
    state = {"run_id": run_id, "niche": niche, "stage": stage, "geography": geography, "model": r.model, "small_model": SMALL, "cost": r.cost, "calls": r.calls,
             "searches": r.searches, "sources": r.sources, "erw": r.erw, "notes": notes, "m1": m1, "m2": m2, "picks": picks, "pulls": pulls,
             "series_requests": count.n, "write": w, "policy": chosen, "company_search": COMPANY_SEARCH,
             "scope_check": getattr(r, "scope_record", None) or {}, "status_pass": getattr(r, "status_found", None) or {},
             "fit": {k: fit.get(k) for k in ("key", "name", "how", "question", "ok")} | {"drawable": [f["id"] for f in fit["drawable"]], "fits": [f["id"] for f in fit["fits"]]}}
    state["store_key"] = r.store_key
    state["store_rows"] = r.store_rows      # chain 975: the checked companies, by this run's own source ids
    state["last_read"] = last
    if events_from:      # chain 845: the events offered, by this run's own source ids, for a later assembly with no model
        state["year_events"], state["events_from"] = r.year_events, str(events_from)      # not "offered": the series pick reuses that name
    if research_from:
        state["research_from"] = report["research_from"] = r.partial.get("research_from") or []
    return report, request, key, state


# Session 14500 (6 December 2026): a sentence holding a number no cited source holds is cut, not shown with a tag. The
# reports of 4 and 5 December carried "(not confirmed: 835)" after a company's line and "not confirmed" in a third of the
# Capital cells: a reader saw the figure and the doubt together. Now every figure a report shows is in a passage its row
# cites, and what was cut is in the run's log. A sentence without a figure stays.
_ABBR = re.compile(r"(?:\b[A-Z]|\b(?:Inc|Corp|Co|Ltd|No|Nos|vs|St|Dr|Mr|Ms|Jr|Sr|approx|est|Fig))\.$")
# a name's own number: "Unit 1", "Hermes 2", "Vogtle 3", "Part 53" (never a figure with a unit after it)
_NAMED_NUM = re.compile(r"\b([A-Z][a-z]{2,})\s\d{1,2}\b(?![.,]\d)(?!\s*(?:%|percent|million|billion|trillion|thousand|hundred|[kMGT]?Wh?\b|kV\b|"
                        r"years?\b|months?\b|weeks?\b|days?\b|hours?\b|reactors?\b|units?\b|plants?\b|projects?\b|companies\b|states?\b|times\b|of\b))")
# Session 14500 (the owner's bar of 6 December: "no held grid's figure"). PJM, MISO, NYISO, ISO-NE and SPP are held for
# a license: no series of theirs is offered to a trend, and a sentence or clause that names one of them beside a
# measured quantity is cut, whoever published the figure. What is said of them without a quantity stays.
HELD_GRID = re.compile(r"\b(PJM|MISO|Midcontinent ISO|Midcontinent Independent System Operator|NYISO|New York ISO|New York Independent System Operator|"
                       r"ISO-NE|ISO New England|ISONE|SPP|Southwest Power Pool)\b")
HELD_SERIES = re.compile(r"(?:^|[:_|/\s,(])(?:pjm|miso|nyiso|nyis|isone|isne|iso-ne|iso_ne|spp|swpp)(?:[:_|.\-/\s,)]|$)", re.I)
MEASURED = re.compile(r"\d[\d,.]*\s*-?\s*(?:%|percent|[kMGT]W\b|[kMGT]Wh\b|kV\b|megawatt|gigawatt|terawatt|million|billion|trillion|months?\b|projects\b|requests\b"
                      r"|days?\b|weeks?\b|years?\b|hours?\b)"
                      # chain 930 (C55, reader a of time to connect try 3 of chain 930: "Over 700 New Generation Projects
                      # Accepted", a count with words between the figure and what it counts)
                      r"|\d[\d,.]*\s+(?:[A-Za-z-]+\s+){1,2}(?:projects|requests|plants|units|applications|generators)\b"
                      r"|(?:USD|US\$|\$)\s*\d", re.I)
# a market size or a forecast of one (the report mills' figure, whoever repeats it) is never written
PROJECTION = re.compile(r"\bCAGR\b|\bcompound annual\b|\bmarket (?:size|value(?! of (?:its|the|their|all)\b[^.;]{0,30}\b(?:shares|stock|securities|equity)\b)|is valued|was valued|is worth)\b|\bmarket\b[^.;]{0,60}\b(?:valued at|worth|reach|grow to)\b[^.;]{0,30}\d"
                        r"|\b(?:projected|forecast|forecasted|expected|estimated|anticipated|poised|set) to (?:reach|grow to|hit|exceed|surpass)\b[^.;]{0,40}(?:billion|million|trillion)"
                        r"|(?:billion|million|trillion)\b[^.;]{0,40}\bby 20(?:2[7-9]|[3-9]\d)\b[^.;]{0,40}\b(?:market|forecast|CAGR)"
                        # chain 905 (storage run cd5f81: "USD 17 per kW projected for 2025" in a trend's Fact)
                        r"|\d[\d,.]*[^.;]{0,40}\b(?:projected|forecast|forecasted) (?:for|in|by|through) (?:19|20)\d\d\b", re.I)
# the owner's word of 6 December 2026: no trend or title about batteries or storage, and so no series about them
NOT_SHOWN_SUBJECT = re.compile(r"\bbatter(?:y|ies)\b|\bstorage\b|\bBESS\b", re.I)
# in a sentence or a row (a company, a round): batteries and energy storage, never a reactor's fuel or waste storage
NOT_SHOWN_TEXT = re.compile(r"\bbatter(?:y|ies)\b|\bBESS\b|\b(?:energy|grid-scale|grid|behind-the-meter|stationary|long-duration|solar and)[ -]storage\b"
                            r"|\bstorage (?:developer|supplier|provider|project|projects|system|systems|asset|assets|capacity)\b", re.I)
# chain 825 (session 15201): with batteries back (BATTERIES_SHOWN), the two rules match nothing: every filter that reads them
# lets batteries and storage through, and the rules of 6 December come back by setting the switch to False
NOT_SHOWN_RULES = (NOT_SHOWN_SUBJECT, NOT_SHOWN_TEXT)
if BATTERIES_SHOWN:
    NOT_SHOWN_SUBJECT = NOT_SHOWN_TEXT = re.compile(r"(?!)")
# a Capital row is an award to a named recipient: never a program, an appropriation, an opportunity or a group
NOT_A_RECIPIENT = re.compile(r"^(?:Applicants?|Recipients?|Awardees|Selectees|Multiple|Various|Several|Single|Unnamed|\d+)\b"
                             r"|^[^|]*\b(?:Program|Programme|Initiative|recipients|applicants|projects|consortia)\b[^|(]*(?:\([^|]*\))?\s*\|"
                             r"|\b(?:funding|grant) opportunit|\bappropriation\b", re.I)
# a bracketed remark of the writer's about its own notes ("(not named in the notes)", "(stage not independently confirmed)")
_REMARK = re.compile(r"\s*\((?![^)]*\b(?:anticipated|expected|planned)\b)[^)]*\b(?:the notes|not (?:independently )?confirmed|not named|not stated|unconfirmed)\b[^)]*\)", re.I)
# the writer's own machinery, never a reader's words: "The passages report that ..." is written as what they report
_TOOL_SPEAK = re.compile(r"^(?:The|These) (?:cited )?(?:passages?|sources?|notes) (?:also )?(?:reports?|states?|says?|notes?|shows?|adds?|indicates?) (?:that )?", re.I)
_NOT_A_NAME = {"The", "And", "For", "From", "Since", "Until", "Over", "Under", "About", "Around", "Nearly", "Almost", "Some", "With", "After",
               "Before", "During", "Through", "Between", "Among", "Roughly", "Approximately", "Only", "Just", "Than", "Into", "Onto", "Within",
               "Another", "Each", "Every", "All", "Its", "Their", "These", "Those", "Was", "Were", "Had", "Has", "Have", "Are", "Added",
               "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December",
               "Jan", "Feb", "Mar", "Apr", "Jun", "Jul", "Aug", "Sep", "Sept", "Oct", "Nov", "Dec"}


def sentences(t):
    """The text in sentences: split after . ! ? before a capital, a digit, a quote or a bracket, never after an
    abbreviation (U.S., Inc., No.)."""
    out = []
    for p in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"(])", t or ""):
        if out and _ABBR.search(out[-1]):
            out[-1] += " " + p
        elif p.strip():
            out.append(p.strip())
    return out


_LEANS = re.compile(r"^(?:Next|Then|These|Those|This|That|Such|It|They|Its|Their|The rest|Both|Either|Neither)\b|"
                    r"\b(?:th(?:ose|ese)|such|that|the same) (?:targets?|figures?|amounts?|loans?|deadlines?|dates?|reviews?|plans?|"
                    r"projects?|applications?|commitments?|numbers?|limits?|goals?)\b")


_SIZING = re.compile(r",?\s+(?:(?:that|which) (?:would |will |also |aims? (?:for|to) |is expected to )*(?:add|bring|return|total|reach)s?\b|"
                     r"adding\b|totall?ing\b|to add\b|supporting (?:about|some|nearly|up to)\b|aiming (?:for|at)\b)(?:[^.;]|\.(?=\d))*\d(?:[^.;]|\.(?=\d))*")


_EXPECT = re.compile(r"\b(?:expected|planned|anticipated|scheduled|due|slated|targeted|set)\b[^.;]{0,60}?\b(?:(?:in|by|for) (?:the )?"
                     r"(?P<q>first|second|third|fourth) quarter of (?P<qy>20\d\d)|(?:in|by|for) Q(?P<qn>[1-4]) (?P<qny>20\d\d)|(?:in|by) (?P<m>January|"
                     r"February|March|April|May|June|July|August|September|October|November|December) (?P<my>20\d\d)|by the end of (?P<ey>20\d\d))\b")
_QUARTER = {"first": 1, "second": 2, "third": 3, "fourth": 4}


def expectation_end(m):
    """The last day of the period an expectation names (_EXPECT's match)."""
    if m.group("q") or m.group("qn"):
        q, y = (_QUARTER[m.group("q")], int(m.group("qy"))) if m.group("q") else (int(m.group("qn")), int(m.group("qny")))
        return dt.date(y + (q == 4), 1 if q == 4 else 3 * q + 1, 1) - dt.timedelta(days=1)
    if m.group("m"):
        mo, y = MONTHS.index(m.group("m")) + 1, int(m.group("my"))
        return dt.date(y + (mo == 12), 1 if mo == 12 else mo + 1, 1) - dt.timedelta(days=1)
    return dt.date(int(m.group("ey")), 12, 31)


def _expects(text):
    """The expectations a text holds (_EXPECT). Chain 975 (crude try 3: "One planned port gave up its license in December 2026" and
    "Exports set their record while ..., and by September 2026 were below a year before", cut as expectations): "planned" before
    the thing itself, "set" as a verb, and a clause that tells what happened expect nothing."""
    done = re.compile(r"\b(?:gave|was|were|had|has|have|did|signed|won|got|received|closed|ended|fell|rose|began|became|lost|withdrew|vacated|denied|approved)\b", re.I)
    return [m for m in _EXPECT.finditer(text or "") if not done.search(m.group(0)) and not re.match(r"set\b(?! (?:to|for|in|by)\b)", m.group(0), re.I)]


def past_expectations(t, ids, r, log, where, today=None):
    """Chain 875 (both readers of nuclear try 8, and try 9's Risks: "Constellation's first extended uprate application is
    expected in the fourth quarter of 2026", from a page of late October, written on 11 December, while the NRC's list read
    that day expects it in the first quarter of 2027): an expectation for a period that has ended, or ends within thirty
    days, is news only from a page read in those last weeks; from an older page the clause is not written (the thing has
    happened or slipped, and the page cannot say which)."""
    today = today or dt.date.today()
    if not t or not _expects(t):
        return t
    fresh = any(days_old(x) is not None and days_old(x) <= 30 for x in r.sources.values() if x["id"] in (ids or []) and _EXPECT.search(" ".join(x["cited"])))
    if fresh:
        return t
    out = []
    for sent in sentences(t):
        parts = re.split(r"(?<=;)\s+", sent)
        keep_ = [c for c in parts if not any(expectation_end(m) <= today + dt.timedelta(days=30) for m in _expects(c))]
        if "not known" in where:      # chain 975: what an old page expected and nobody has told since is what is not known
            keep_ = parts
        if len(keep_) < len(parts):
            log(f"    {where}: an expectation for a period ended or ending within thirty days, from a page older than that; not written: {sent[:140]!r}")
        if keep_ and keep_[0] is parts[0]:
            out.append(" ".join(keep_).rstrip(";") + ("" if " ".join(keep_).rstrip().endswith((".", "?", "!")) else "."))
    return " ".join(out)


def days_old(source, today=None):
    """Chain 875: how old a source's page was when the run read it, in days, from its page age ("43 days ago"); None
    when the search gave none."""
    m = re.match(r"(\d+) days? ago", str(source.get("page_age") or ""))
    if m:
        return int(m.group(1))
    return None


def in_full(number, line, texts):
    """Chain 975 (biodiesel try 1: "USD 50 million" cut beside a page's "$50,000,000"): is a figure of millions, billions or
    thousands written out in full in a cited passage?"""
    m = re.search(rf"(?<![\d.,]){re.escape(number)}\s+(thousand|million|billion)\b", line, re.I)
    if not m:
        return False
    try:
        whole = float(number.replace(",", "")) * {"thousand": 1e3, "million": 1e6, "billion": 1e9}[m.group(1).lower()]
    except ValueError:
        return False
    return whole == int(whole) and any(re.search(rf"(?<![\d,]){int(whole):,}(?![\d,]*\d)", t) for t in texts or [])


_VERBED = re.compile(r"\b(?:is|are|was|were|has|have|had|stood|came|rose|fell|made|exported|imported|sold|paid|cost|priced|generated|\w{3,}ed)\b")
_SAID_STATUS = {}      # a company's status as its notes gave it, before a match by name on the SEC's list made it public


def summed(sentence, bad, pool, held):
    """The figures of `bad` that are the sentence's own sum: a percentage that is one held figure of the sentence over another, or a
    gap between a held figure of the sentence and a figure its sources hold (exact, a thousand or more). held(f): the sources hold f."""
    num = r"(\d[\d,]*(?:\.\d+)?)( (?:thousand|million|billion|trillion)\b)?"
    big = {"": 1, "thousand": 1e3, "million": 1e6, "billion": 1e9, "trillion": 1e12}
    val = lambda m: float(m.group(1).replace(",", "")) * big[(m.group(2) or "").strip()]      # noqa: E731
    flat_ = [b.replace(",", "") for b in bad]
    own = [(m, val(m)) for m in re.finditer(num, sentence) if m.group(1).replace(",", "") not in flat_ and not re.match(r"\s*(?:%|percent)", sentence[m.end():]) and val(m) >= 1000 and not re.fullmatch(r"(?:19|20)\d\d", m.group(0).strip())]
    own = [v for m, v in own if held(m.group(0))]
    out = []
    for b in bad:
        raw = b.replace(",", "")
        try:
            x = float(raw)
        except ValueError:
            continue
        dec = len(raw.split(".")[1]) if "." in raw else 0
        if re.search(rf"(?<![\d.,]){re.escape(b)}\s*(?:%|percent)\s+of\b", sentence):
            if any(d and abs(100 * n / d - x) <= 0.5 * 10 ** -dec + 1e-9 for n in own for d in own if n is not d):
                out.append(b)
        elif x >= 1000 and dec == 0 and re.search(rf"(?<![\d.,]){re.escape(b)}\b[^.;]{{0,40}}\b(?:more|fewer|less|higher|lower) than\b", sentence):
            if any(held(f"{int(v + d * x):,}") for v in own for d in (1, -1) if v + d * x >= 1000):
                out.append(b)
    return out


_TENS = {w: 10 * i for i, w in enumerate(["twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"], 2)}
_ONES = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split())}


def in_digits(text):
    """The numbers a text spells out, ten and over, in digits with the word after each ("eighty-eight percent" as "88 percent"); "" when it
    spells none. For the number check alone: no report prints it."""
    out = []
    for m in re.finditer(rf"\b(?:({'|'.join(_TENS)})(?:[- ]({'|'.join(list(_ONES)[1:10])}))?|({'|'.join(list(_ONES)[10:])}))\b(?!\s+hundred)(?: (percent|million|billion|thousand|[a-z]+))?", text or "", re.I):
        n = _TENS[m.group(1).lower()] + (_ONES[m.group(2).lower()] if m.group(2) else 0) if m.group(1) else _ONES[m.group(3).lower()]
        out.append(f"{n} {m.group(4) or ''}".strip())
    return "; ".join(out)


def only_confirmed(r, t, ids, log, where):
    """(the text without the sentences that hold a number no cited source holds, how many were cut). `ids` is the row's
    own list of sources: a source added because it holds a sentence's figures is appended to it."""
    import ask as chat_ask
    t = clean(t)
    if "notes" in t.lower():
        # "..., and the notes record no decision", "; the notes' own figure is from one source": the writer on its material
        t = re.sub(r"(?:[,;]\s*(?:and |but |though |while )?|\s+(?:and|but)\s+)the notes\b[^.;]*(?=[.;]|$)", "", t, flags=re.I)
        t = " ".join(s1 for s1 in sentences(t) if not re.search(r"\bthe notes\b", s1, re.I))
    if NOT_SHOWN_TEXT.search(t):
        gone = [s1 for s1 in sentences(t) if NOT_SHOWN_TEXT.search(s1)]
        log(f"    {where}: a sentence about batteries or storage is not written: {gone[0][:120]!r}")
        t = " ".join(s1 for s1 in sentences(t) if not NOT_SHOWN_TEXT.search(s1))
    if where.startswith("timing") and re.search(r"(?:^|(?<=[.!?] ))(?:The|This) niche\b", t):
        t = " ".join(s1 for s1 in sentences(t) if not re.match(r"(?:The|This) niche\b", s1))      # a line about the niche itself is no evidence
    t = past_expectations(t, ids, r, log, where)
    if _TOOL_SPEAK.search(t) or " The passages " in t or " The sources " in t or "series" in t:
        # "The passages report that X" is written as X; a sentence about "the series" itself (what it is, that its latest
        # value is its highest) is the writer talking about its material and is not written
        t = " ".join((lambda s2: s2[:1].upper() + s2[1:])(_TOOL_SPEAK.sub("", s1)) for s1 in sentences(t) if not re.match(r"(?:The|This) series\b", s1))
    if not t or not re.search(r"\d", t):
        return t, 0
    pool = [re.sub(r"\b(USD|US\$|EUR|GBP|CAD|AUD)(?=\d)", r"\1 ", t) for t in r.texts_of(ids)]      # chain 975: "USD138 million" on JBIC's page was not read as 138
    pool += [d for d in (in_digits(t) for t in pool) if d]      # (renewable gas try 6: "88 percent" cut, "eighty-eight percent" in the checked fact)
    kept, cut = [], 0
    # a sentence is read clause by clause (a semicolon ends a clause): a later clause that fails is cut alone; when the
    # first clause fails, the sentence's own statement is gone and the whole sentence is cut
    clauses = [(i, c) for sent in sentences(t) for i, c in enumerate(re.split(r"(?<=;)\s+", sent))]
    lost = False
    for i, s in clauses:
        if i == 0:
            # chain 825 (run 1a6cba): a sentence that leans on the one just cut ("Reviews that run past those targets
            # would push uprate capacity later", "Next come ...") no longer says anything alone and goes with it
            if lost and _LEANS.search(s):
                cut += 1
                log(f"    {where}: a sentence leans on the one cut before it; cut: {s[:140]!r}")
                continue
            lost = False
        if lost:
            continue
        if not re.search(r"\d", s):
            kept.append(s)
            continue
        if PROJECTION.search(s):
            cut += 1
            lost = i == 0
            log(f"    {where}: a {'sentence' if lost else 'clause'} gives a market size or a forecast of one; cut: {s[:140]!r}")
            continue
        if HELD_GRID.search(s) and MEASURED.search(s):
            # chain 845: a company's own event that only stands in the grid (an agreement for the output of plants "in
            # PJM") is written without the grid's name; a sentence the grid acts in, or one holding what a grid
            # measures (a price, an auction, load, a queue), is cut as before (events.place_only)
            placed = ev.place_only(s)
            # chain 905 (time to connect run 5b0781: "for PJM Interconnection's Cycle 1 review" became "in less than a day's
            # Cycle 1"): a grid named as an owner ("PJM's Cycle 1") is no place, and its sentence is not rewritten
            if re.search(r"\b(?:PJM|MISO|NYISO|ISO-NE|ISO New England|SPP|Southwest Power Pool|Midcontinent \w+(?: \w+)?)(?: Interconnection)?['\u2019]s\b", s):
                placed = s
            if placed != s and not HELD_GRID.search(placed):
                log(f"    {where}: a held grid ({HELD_GRID.search(s).group(1)}) is only the place of a company's own figure; written without its name: {placed[:140]!r}")
                s = placed
        # chain 975 (queue and time to connect try 0: FERC's "file again within 60 days" cut as a figure of PJM's): the
        # days an order gives are the regulator's, not what a grid measures
        # chain 975 (time to connect try 3: "its projects only in August 2026 and the ... joint process" read as 2026 projects)
        # chain 975 (time to connect try 4: "due within 18 months of the December 2026 law", a law's deadline, beside "PJM began its own in 2026")
        # (the writer of queue try 6: five rulings lost the sentence that names the company and kept "The case turned on ...")
        if HELD_GRID.search(s) and not ev.RULING.search(s) and MEASURED.search(re.sub(r"\bwithin (?:\d+|[a-z]+) (?:months?|days?|years?) of the\b|\b(?:in|by|since|until) (?:(?:%s) )?20\d\d\b" % "|".join(MONTHS), " ", s)) and MEASURED.search(re.sub(r"\b(?:(?:\d{1,2} )?(?:%s)|in|by|since|until) 20\d\d\b" % "|".join(MONTHS), " then ", s)) and MEASURED.search(re.sub(r"\b(?:with)?in (?:\d+|sixty|thirty) days\b", "", s) if re.search(r"\b(?:FERC|Commission|court|order(?:ed)?)\b", s) else s):
            cut += 1
            lost = i == 0
            log(f"    {where}: a {'sentence' if lost else 'clause'} gives a figure of a grid held for a license ({HELD_GRID.search(s).group(1)}); cut: {s[:140]!r}")
            continue
        # a number inside an identifier (CVE-2022-29303, a docket number) is a name, not a figure (session 12410, T11)
        ident = {n for m in re.findall(r"\b[A-Z][A-Za-z]*-\d+(?:-\d+)+\b", s) for n in re.findall(r"\d+", m)}
        # what is checked: the clause with a name's own number taken out ("Unit 1", "Hermes 2", "Part 53": a capitalized
        # word, not a preposition or a month, then one or two digits and no unit) and an ISO date written as a source
        # writes it ("2026-06-04" as "June 4, 2026"), so that its day and year are looked for, not "06" and "04"
        q = _NAMED_NUM.sub(lambda m: m.group(0) if m.group(1) in _NOT_A_NAME else m.group(1), s)
        # chain 975 (renewable diesel try 3: "the 45Z credit" cut a question as a number no source holds): a section of the tax
        # code and a kind of fuel credit are names
        q = re.sub(r"\b(?:25[CDE]|30[CD]|40[AB]|45[A-Z]|48[A-E]|179D|D[3-7])\b(?= (?:tax |production |fuel |clean )*(?:credits?|RINs?|rules?|price|market))", "the", q)
        q = re.sub(r"\b(\d{4})-(\d{2})-(\d{2})\b", lambda m: f"{MONTHS[int(m.group(2)) - 1]} {int(m.group(3))}, {m.group(1)}" if 1 <= int(m.group(2)) <= 12 else m.group(0), q)
        q = re.sub(r"\b(\d{4})-(\d{2})\b(?!-)", lambda m: f"{MONTHS[int(m.group(2)) - 1]} {m.group(1)}" if 1 <= int(m.group(2)) <= 12 else m.group(0), q)
        # chain 975 ("on 21 December 2026", the run's own day, "in 2027" of a question, cut as numbers no source holds): the
        # run's day, the running year in a date, and a year to come in what is not known are no figures of a source
        now_ = dt.date.today()
        q = re.sub(rf"\b{now_.day} {MONTHS[now_.month - 1]} {now_.year}\b", "today", q)
        if re.search(r"not known|question", where):
            q = re.sub(r"\b20[2-5]\d\b(?!\s*(?:MW|GW|MWh|million|billion|percent|%))", lambda m: "a year" if int(m.group(0)) >= now_.year else m.group(0), q)
        elif where.startswith("timing"):
            q = re.sub(rf"\b((?:{'|'.join(MONTHS)}) ){now_.year}\b", r"\1", q)
        # (crude try 4: the Japanese state bank writes "USD104 million", and a true sentence with USD 104 million was cut)
        loose = lambda texts: [re.sub(r"\b(USD|EUR|GBP|JPY|CAD|AUD)(?=\d)", r"\1 ", str(t)) for t in texts]      # noqa: E731
        check_one = lambda f_, texts: chat_ask.unverified(f_, loose(texts)) if texts else [f_]      # noqa: E731
        check = lambda texts: [b for b in (chat_ask.unverified(q, loose(texts)) if texts else re.findall(r"\d[\d,.]*", q)) if b.replace(",", "") not in ident and not in_full(b, q, texts)]      # noqa: E731
        bad = check(pool)
        # chain 975 (the writers of renewable diesel and EV try 6: "7,649,299,403, about 84% of the 9.07 billion", "82,392 ..., 15,692 more
        # than" a year before, each a sum of figures the sources do hold): the share or the gap of held figures is no figure without a source
        if bad:
            own_sum = summed(s, bad, pool, lambda f_: not check_one(f_, pool))
            if own_sum:
                log(f"    {where}: {own_sum} worked out from figures its sources hold: {s[:100]!r}")
                bad = [b for b in bad if b not in own_sum]
        if bad:
            # a figure the row's own sources do not hold may stand in a passage another source of the run gives: that
            # source is then added to the row's sources (at most two), so the figure still stands beside a source that
            # holds it. A source is taken for a figure of three or more characters it holds (a bare 2 or 25 is in any
            # text); when the missing figures are all short ones, only a single source that holds every one of them and
            # also names two of the clause's own proper nouns.
            strong = [b for b in bad if len(b.replace(",", "").replace(".", "")) >= 3 or "." in b]
            # chain 975 (crude try 2: "USD 138 million" of a Japanese loan took the weekly exports of 1991, "02/08 138", as its
            # source): an amount of money is held only by a page that gives it as one
            money_ = {b: m_.group(1)[0].lower() for b in strong for m_ in [re.search(rf"(?:USD|\$) ?{re.escape(b)} (million|billion)\b", s)] if m_}
            gives_ = lambda texts: all(b in chat_ask.unverified(q, texts) or any(re.search(rf"(?<![\d.,]){re.escape(b)}0*\s*-?(?:{u}(?:illion|n)?\b)", t, re.I) for t in texts) for b, u in money_.items())      # noqa: E731
            # chain 875 (datacenter try 6: a page on Antin's purchase of NorthC, dated a year before, was added to the
            # rows of Bloom Energy, Giga Energy, VoltaGrid and Emerald AI for figures its sidebar of other headlines
            # held): a source is taken for a long figure only when its own title names one of the clause's own names
            own = {w for w in re.findall(r"\b[A-Z][A-Za-z0-9&-]{2,}\b", s) if w not in _TITLE_GENERIC}
            others = [(x["id"], x["cited"] + [x["title"]]) for x in r.sources.values() if x["id"] not in ids and x["cited"]]
            titled = {x["id"] for x in r.sources.values() if not own or any(re.search(rf"\b{re.escape(w)}\b", x["title"] or "") for w in own)}
            # (crude try 4: a page the store's second reader opened, whose passage names the bank and the loan, and whose title names neither)
            titled |= {x["id"] for x in r.sources.values() if x.get("checked") and len(own) >= 2 and sum(1 for w in own if any(re.search(rf"\b{re.escape(w)}\b", str(t)) for t in x["cited"])) >= min(4, len(own))}
            of_ = re.match(r"capital (.+?) amount\b", where)      # (LNG try 6: Cheniere's notes of USD 1.75 billion sourced to Venture Global's loan of that size)
            if of_:
                first_ = re.split(r"[\s,(]", of_.group(1))[0].lower()
                others = [(i, t) for i, t in others if any(first_ in str(x_).lower() for x_ in t)]
            more, added = list(pool), []
            if strong:
                cands = []
                for sid, texts in [(i, t) for i, t in others if i in titled and gives_(t)]:
                    left = check(pool + texts)
                    if any(b not in left for b in strong):
                        # (crude try 4, reader b: a loan of 17 April beside the bank's page of August, which names its first sum in passing)
                        days_ = re.findall(rf"\b(\d{{1,2}}) ({'|'.join(MONTHS)})\b", s)
                        on_ = all(any(re.search(rf"\b(?:{d_} {m_}|{m_} {d_})\b", str(t)) for t in texts) for d_, m_ in days_)
                        cands.append((len(left), 0 if on_ else 1, sid, texts))
                cands.sort(key=lambda c: c[:2])
                for _, _, sid, texts in cands:
                    if len(added) == 2 or not bad:
                        break
                    left = check(more + texts)
                    if len(left) < len(bad):
                        more, bad = more + texts, left
                        added.append(sid)
            else:
                names = set(re.findall(r"\b[A-Z][a-z]{4,}\b", s[1:]))
                for sid, texts in others:
                    joined = " ".join(texts)
                    if sum(1 for w in names if w in joined) >= 2 and not check(pool + texts):
                        more, bad, added = more + texts, [], [sid]
                        break
            if not bad and added:
                ids.extend(added)
                pool = more
                log(f"    {where}: its figures stand in {', '.join(added)}, added to its sources: {s[:100]!r}")
        if bad and "without its sizing clause" not in where:
            # chain 825 (run 1a6cba): "... to Vistra for uprates at Beaver Valley, Davis-Besse and Perry that would add
            # 433 MW" lost the whole event for its closing size; the clause that only sizes what the sentence said goes,
            # and the rest is read again
            shorn = _SIZING.sub("", s).rstrip(" ,")
            if shorn != s and len(shorn.split()) >= 6:
                shorn = shorn if re.search(r"[.;!?]$", shorn) else shorn + ("." if s.rstrip().endswith(".") else "")
                again, n = only_confirmed(r, shorn, ids, log, f"{where} without its sizing clause")
                if again and not n:
                    log(f"    {where}: a closing clause sized it with numbers no cited source holds {bad[:6]}; the clause is cut: {s[:140]!r}")
                    kept.append(again)
                    continue
        if bad and not re.search(r"share cut", where):
            # (LNG try 6: a trend's first sentence lost for its last clause, "and its share of all US LNG exports ...")
            at_ = max((m_.start() for m_ in re.finditer(r"(?:,|;) (?:and|while) ", s)), default=0)
            if at_ and len(s[:at_].split()) >= 8 and re.search(r"\d", s[:at_]) and _VERBED.search(s[:at_]):
                again, n = only_confirmed(r, s[:at_].rstrip(" ,;") + ".", ids, log, f"{where} share cut")
                if again and not n:
                    log(f"    {where}: its last clause holds numbers no cited source holds {bad[:6]}; the clause is cut: {s[at_:at_ + 120]!r}")
                    kept.append(again)
                    continue
        if bad:
            cut += 1
            lost = i == 0
            log(f"    {where}: a {'sentence' if lost else 'clause'} holds numbers no cited source holds {bad[:6]}; cut: {s[:140]!r}")
        else:
            kept.append(s)
    out = re.sub(r";(?= [A-Z][a-z]* )(?! [A-Z][a-z]+ [A-Z])", ".", " ".join(kept).strip()) if cut else " ".join(kept).strip()      # the clause after the semicolon was cut
    out = out[:1].upper() + out[1:]
    return iso_in_words(out[:-1] + "." if out.endswith(";") else out), cut


def iso_in_words(t):
    """A date written 2026-10-29 or 2026-10 inside a sentence, in words (29 October 2026, October 2026)."""
    t = re.sub(r"\b(\d{4})-(\d{2})-(\d{2})\b", lambda m: f"{int(m.group(3))} {MONTHS[int(m.group(2)) - 1]} {m.group(1)}" if 1 <= int(m.group(2)) <= 12 else m.group(0), t)
    return re.sub(r"(?<![\w-])(\d{4})-(\d{2})(?![\w-])", lambda m: f"{MONTHS[int(m.group(2)) - 1]} {m.group(1)}" if 1 <= int(m.group(2)) <= 12 and 1990 <= int(m.group(1)) <= 2100 else m.group(0), t)


_GENERAL_WORDS = {"international", "energy", "power", "technologies", "technology", "holdings", "group", "global", "industries", "electric",
                  "corporation", "resources", "systems", "solutions", "enterprises", "worldwide", "companies", "company", "co", "corp", "plc",
                  "nv", "sa", "ag", "se", "ltd", "inc", "the", "holding"}
_GOVERNMENT = {"tennessee valley authority", "bonneville power administration", "western area power administration", "new york power authority",
               "u s department of energy", "department of energy"}
_MONTH_NO = {m.lower(): i for i, m in enumerate(MONTHS, 1)} | {m[:3].lower(): i for i, m in enumerate(MONTHS, 1)} | {"sept": 9}


def iso_of(date):
    """A date as YYYY, YYYY-MM or YYYY-MM-DD, from that form or from words ("14 October 2026", "October 14, 2026",
    "Oct. 2026", "late 2026"); "" when it holds no year."""
    d = clean(date or "")
    m = re.fullmatch(r"(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?", d)
    if m:
        return d
    y = re.search(r"\b((?:19|20)\d{2})\b", d)
    if not y:
        return ""
    mo = re.search(r"\b(" + "|".join(sorted(_MONTH_NO, key=len, reverse=True)) + r")\b\.?", d, re.I)
    if not mo:
        return y.group(1)
    n = _MONTH_NO[mo.group(1).lower()]
    day = re.search(r"\b(\d{1,2})(?:st|nd|rd|th)?\s+" + re.escape(mo.group(0)), d, re.I) or re.search(re.escape(mo.group(0)) + r"\s+(\d{1,2})\b(?!\d)", d, re.I)
    return f"{y.group(1)}-{n:02d}" + (f"-{int(day.group(1)):02d}" if day and 1 <= int(day.group(1)) <= 31 else "")


STALE_YEARS = 3               # session 14500: a series whose latest value is this many calendar years back, or more, is not drawn


def ends_before(s, today):
    """The year a series ends in when that is STALE_YEARS or more before today's year, else None."""
    last = next((q for q in reversed(s["points"]) if q[1] is not None), None)
    year = int(str(last[0])[:4]) if last and str(last[0])[:4].isdigit() else None
    return year if year is not None and year <= today.year - STALE_YEARS else None


def peak_events(s, offered, ranks=(1, 2)):
    """Chain 930 (both readers of LNG try 9: the Strait of Hormuz closure, from 28 February 2026, set the March export
    peak the first trend draws, and the report never named it; the session's agent writer named it from the store's own
    line once shown the month): the year's events (run.year_events, as events.register offers them) dated in the month
    of a monthly series' highest value or in the month before it, of rank 1 or 2, rank first. A yearly series, a series
    whose highest value is not in the events' months, or no events: []."""
    pts = [q for q in s.get("points") or [] if q[1] is not None]
    if not pts or not offered:
        return []
    top = max(pts, key=lambda q: q[1])
    m = re.fullmatch(r"(\d{4})-(\d{2})-\d{2}", str(top[0])[:10])
    if not m or str(s.get("freq") or "").upper() in ("P1Y", "A", "ANNUAL", "YEARLY") or all(str(q[0])[4:10] == "-01-01" for q in pts):
        return []      # a yearly series: its highest year is no month
    y, mo = int(m.group(1)), int(m.group(2))
    prev = f"{y - (mo == 1):04d}-{12 if mo == 1 else mo - 1:02d}"
    months = {f"{y:04d}-{mo:02d}", prev}
    hit = [e for e in offered if str(e.get("date", ""))[:7] in months and int(e.get("rank") or 3) in ranks]
    return sorted(hit, key=lambda e: (int(e.get("rank") or 3), str(e.get("date", ""))))[:3]


# Chain 930 (both readers of LNG try 10: the two open questions were the final form of a FERC rule and the damages of one
# arbitration; the agent writer's three questions on the Hormuz closure's length, buyers for the capacity decided in
# 2026 and the export high were the market's): a question about a procedure's next step, one dispute or one project's
# next decision, and about no measure of the market, is not an open question of the market
PROCEDURE_Q = re.compile(r"\b(?:final rule|proposed rule|rulemaking|comment period|comments? (?:are )?(?:due|close)|docket|hearing|damages|"
                         r"arbitrat\w*|compliance filing|scoping|environmental (?:assessment|impact statement)|"
                         r"(?:take|reach|make) (?:a|its|their) final investment decision|what form will|adopt(?:ed)? the|"
                         r"be (?:adopted|finalized|issued|approved)|authoriz\w*|edition|data (?:file|set)|petition)\b", re.I)
MARKET_Q = re.compile(r"\b(?:prices?|costs?|demand|supply|supplies|capacity|buyers?|offtake|contracts?|contracted|volumes?|exports?|"
                      r"imports?|utiliz\w*|share|withdraw\w*|invest\w*|financ\w*|margins?|spread|glut|oversuppl\w*|shortages?|"
                      r"waits?|queues?|deployments?|sales|growth|output|generation|production|consumption|customers?|revenues?)\b", re.I)


# Chain 930 (both readers of LNG try 10: "Arbitration awards against Venture Global", its Not known "The size of damages",
# while the 8-K it cites caps them at USD 170 million, a figure the cited passage cut; the agent writer, whose material
# gave no size, left the risk out): a risk about one dispute (an arbitration, a lawsuit, its damages) whose size its
# sources do not give, and whose Not known asks that size, says nothing a reader can weigh
_DISPUTE = re.compile(r"\b(?:arbitrat\w*|damages|lawsuits?|litigation|suits? (?:filed|brought)|claims? (?:for|of) (?:breach|damages))\b", re.I)


def unsized_dispute(risk):
    """Chain 930: True for a risk row about one dispute with no amount in its How and a Not known that asks its size."""
    text = f"{risk.get('risk', '')} {risk.get('how', '')}"
    if not _DISPUTE.search(text) or re.search(r"(?:USD|US\$|\$|EUR|GBP)\s?\d", text):      # chain 975 (LNG try 5: BP's USD 3.7 to 6.0 billion stood in the risk's own words)
        return False
    return bool(re.search(r"\b(?:size|amount|how much|scale|value) of\b|\bhow (?:much|large)\b|\bdamages\b", risk.get("not_known") or "", re.I))


def cut_words(text, n):
    """Chain 930 (both readers of LNG try 1 of chain 930: Policy titles "Notice of Public Scopi", "Non-Free Trade Agre"):
    text up to n characters, cut at the last whole word with an ellipsis when longer."""
    text = str(text or "")
    if len(text) <= n:
        return text
    cut = text[:n].rsplit(" ", 1)[0].rstrip(" ,;:")
    return cut + " ..."


def procedural_question(q):
    """Chain 930: True for an open question about a procedure, a dispute or one project's next step that names no
    measure of the market (supply, demand, price, capacity, buyers, money)."""
    return bool(PROCEDURE_Q.search(q or "")) and not MARKET_Q.search(q or "")


def table_about(table, full=False):
    """What a warehouse table holds, in its own header's first line (less the ERW's name and the session), or "".
    full: with the header's second line, which says what each variable is."""
    path = os.path.join(TABLE_DIR or ip.OUT_DIR, table + ".csv")
    waiting = os.path.join(os.environ.get("THESIS_TABLE_OVER") or ".", table + ".csv")
    if os.environ.get("THESIS_TABLE_OVER") and os.path.exists(waiting):      # chain 975: a table that waits to land describes itself
        path = waiting
    try:
        with open(path, encoding="utf-8") as f:
            line = f.readline()
            # chain 906 (Part D: the writer was told "Rebuilt from the ERW archive by warehouse/restore_tables.py ..." of
            # the LCFS credit price; 106 of the data machine's 734 tables open so): a table rebuilt from the archive opens
            # with the restore's note, and its own header follows
            while line.startswith("# Rebuilt from the ERW archive"):
                line = f.readline()
            more = f.readline() if full else ""
    except OSError:
        return ""
    if not line.startswith("#"):
        return ""
    line = re.sub(r"^#\s*(Energy Research Warehouse \(ERW\):?\s*)?", "", line.strip())
    line = re.sub(r"\s*\((?:session|chain)[^)]*\)\s*$", "", line)[:400]
    if full and more.startswith("# Shape:"):
        more = re.sub(r"^#\s*Shape:\s*series\s*\([^)]*\)\.?\s*", "", more.strip())
        line = f"{line}. {more[:520]}"
    return line


def no_second_figure(text, s, log, where, every=False, own=None):
    """A drawn Fact without a later sentence that gives another figure for the series' own measure: a number within 5
    percent of the series' latest value, not equal to it at the number's own precision, with one of the series title's
    nouns or its unit just after it (95 operating reactors from the series, then "94 operating commercial reactors"
    from a passage). The series' figure stays; the sentence that disagrees with it is not written."""
    pts = [p for p in s["points"] if p[1] is not None]
    if not pts or not pts[-1][1]:
        return text
    latest = float(pts[-1][1])
    nouns = {w for w in re.findall(r"[a-z]{4,}", f"{s['title']} {s['unit']}".lower())} - {"united", "states", "from", "that", "year", "began", "with", "total", "count", "number"}
    unit = clean(s["unit"]).lower()
    if unit in ("percent", "pct", "%"):
        # chain 845 (nuclear run 655576: a capacity factor of 91.1 percent, and "94 operating commercial nuclear reactors"
        # read as a second figure for it): this rule reads counts and sizes; a number written as a percent is skipped
        # below by design, so a series in percent has no twin this rule can name
        return text
    out = []
    for i, sent in enumerate(sentences(text)):
        twin = None
        for m in re.finditer(r"(?<![\w.,-])(\d[\d,]*(?:\.\d+)?)(?![\d%])", sent) if (i or every) else ():
            raw = m.group(1).rstrip(",")
            x = float(raw.replace(",", ""))
            places = len(raw.split(".")[1]) if "." in raw else 0
            after = sent[m.end():m.end() + 45].lower()
            # the series' own value for an earlier period the sentence names ("down 2% from 10,000,000 SWU in 2020") is no
            # second figure: the final round of 6 December lost two such sentences to this rule
            near = lambda v: abs(float(v) - x) <= 0.5 * 10 ** -places + 1e-9      # noqa: E731
            if any(near(v) and str(p)[:4] in sent for p, v in pts[:-1]):
                continue
            # read beside another trend's series (every): a value of this trend's own series is its own figure
            if own and any(v is not None and near(v) for _, v in own["points"]):
                continue
            if x and abs(x - latest) / abs(latest) <= 0.05 and not near(latest) and not re.match(r"\s*(?:million|billion|trillion|percent)", after) \
                    and ((unit and len(unit) > 1 and re.match(rf"\s*{re.escape(unit)}\b", after)) or any(re.search(rf"\b{w}", after) for w in nouns)):
                twin = raw
                break
        if twin:
            log(f"    {where}: a sentence sets {twin} beside the series' {plain_num(latest)} for the same measure; not written: {sent[:140]!r}")
        else:
            out.append(sent)
    return " ".join(out)


_SCOPE_STOP = {"ercot", "texas", "rules", "rule", "process", "approves", "approved", "power", "grid", "electricity", "market",
               "markets", "energy", "projects", "project", "from", "with", "that", "their", "other", "into", "requests", "users",
               "manage", "new", "commission", "utility", "public", "puct", "and", "the", "for"}


def scope_words(text):
    """Chain 905: a scope line's or a title's content words, a datacenter written one way ("data centers" is "datacenter")."""
    t = re.sub(r"\bdata[ -]?cent(?:er|re)s?\b", "datacenter", clean(str(text)).lower())
    t = re.sub(r"\blarge[ -]loads?\b", "largeload", re.sub(r"\blarge power users?\b", "largeload", t))
    t = re.sub(r"\bco-?located loads?\b|\bco-?location arrangements?\b", "largeload", t)      # chain 905: a load beside a plant is a large load (time to connect try 2)
    return {w.rstrip("s") for w in re.findall(r"[a-z]{4,}", t)} - _SCOPE_STOP


def scope_out(item, text, own=frozenset()):
    """Chain 905: does a text fall under a scope's out line? Two of the line's words, the niche's own taken out, or one
    of the two-word names written as one ("data centers", "large loads")."""
    hit = (scope_words(item) - set(own)) & scope_words(text)
    return len(hit) >= 2 or bool(hit & {"datacenter", "largeload"})


def head_out(item, text, own=frozenset()):
    """Chain 905: the out line's head word (its first word of six letters or more that only qualifies nothing and is not
    the niche's own: "Transmission" of "Transmission planning and permitting") in a text."""
    m = next((w for w in re.findall(r"[A-Za-z]{6,}", clean(item)) if w.lower() not in _QUALIFIERS), None)
    w = m.lower().rstrip("s") if m else ""
    return bool(w) and w not in set(own) and w not in {"interconnection", "connection", "project", "company", "companies"} \
        and bool(re.search(rf"\b{re.escape(w)}", clean(text), re.I))


_SCALE = {"mw": {"kw": 1e-3, "mw": 1.0, "gw": 1e3}, "mwh": {"kwh": 1e-3, "mwh": 1.0, "gwh": 1e3, "twh": 1e6}}


def scaled_twin(text, s, log, where):
    """Chain 905 (both readers of storage try 2: "Installed capacity was 14.96 GW at the end of the first quarter of 2026"
    and "18.7 GW in the third quarter" beside a chart of 15,667 MW in March and 19,195 MW in September, from another
    count, never reconciled): a later sentence of a drawn Fact that gives the series' own measure in a scaled unit (GW
    for a series in MW), within a tenth of one of the series' values and not equal to it, is another count of the same
    thing; it is not written. The series' figure stays."""
    unit = clean(s.get("unit") or "").lower()
    scales = _SCALE.get(unit)
    vals = [float(v) for _, v in s.get("points") or [] if v not in (None, 0)]
    if not scales or not vals:
        return text
    out = []
    leaving = re.compile(r"\bwithdr[ae]wn?\b|\bwithdrawals?\b|\bleft the queues?\b", re.I)
    of_leaving = bool(leaving.search(f"{s.get('title') or ''} {s.get('id') or ''}"))
    for i, sent in enumerate(sentences(text)):
        twin = None
        # (the writers of queue and time to connect try 6: "over 750 GW withdrew" cut as another count of the requests that came in)
        for m in re.finditer(r"(?<![\w.,-])(\d[\d,]*(?:\.\d+)?)\s*(kW|MW|GW|kWh|MWh|GWh|TWh)\b", sent) if i and (of_leaving or not leaving.search(sent)) else ():
            # (the writer of geothermal try 3: Fervo's 396 MW sold to Google, cut as another count of the requests of 2002 to 2025)
            if re.match(r"[^.;]{0,30}\b(?:contract\w*|sold|agreement)\b", sent[m.end():]) and not re.search(r"\bcontract|\bagreement|\bsold\b", str(s.get("title")), re.I):
                continue
            # (the writer of geothermal try 6: the 60.0 MW plants plan to add, cut as another count of what started)
            if re.search(r"\b(?:plans?|planned|expect(?:s|ed)?) to (?:add|start|build)\b[^.;]{0,20}$", sent[:m.start()]) and not re.search(r"\bplan", str(s.get("title")), re.I):
                continue
            k = scales.get(m.group(2).lower())
            if k is None:
                continue
            raw = m.group(1).replace(",", "")
            x = float(raw) * k
            places = len(raw.split(".")[1]) if "." in raw else 0
            same = lambda v: abs(v - x) <= 0.5 * 10 ** -places * k + 1e-9      # noqa: E731
            if any(same(v) for v in vals):
                continue
            if any(abs(x - v) / abs(v) <= 0.10 for v in vals):
                twin = m.group(0)
                break
        if twin:
            log(f"    {where}: a sentence gives {twin} for the series' own measure, another count beside the series' values; not written: {sent[:140]!r}")
        else:
            out.append(sent)
    return " ".join(out)


def place_of_code(text, s, log=None, where=""):
    """Chain 905 (LNG run a50a44: "Monthly export volume at one US LNG terminal (series code YCAM-Z00)"): a series whose
    title names its place ("LNG exports from Cameron, LA in the month") is not written as "one terminal" by its code."""
    m = re.search(r"\bfrom (.+?) in the month\b", str(s.get("title") or ""))
    if not m or not text:
        return text
    place = m.group(1)
    out = re.sub(r"\b[Oo]ne (?:US |U\.S\. )?(?:LNG )?(?:export )?terminal's\b", re.sub(r"\s*\(.*\)|,.*", "", place) + "'s", text)
    out = re.sub(r"\b[Oo]ne (?:US |U\.S\. )?(?:LNG )?(?:export )?terminal(?: \(series code [^)]*\))?", place, out)
    out = re.sub(r"\s*\(series code [^)]*\)", "", out)
    # chain 975 (pellets try 4: "The US: US pellet exports rose", "The US to the United Kingdom: exports to the United Kingdom")
    if where.endswith("title") and place.split(",")[0] not in out and not re.match(r"the (?:US|United States)\b", place):      # a title on one place's series names it, as one grid's does
        out = f"{place}: {out[:1].lower() + out[1:] if re.match(r'[A-Z][a-z]+ [a-z]', out) else out}"
    if out != text and log:
        log(f"    {where}: the series' place is named, not 'one terminal' by its code: {out[:100]!r}")
    return out[:1].upper() + out[1:] if text[:1].isupper() else out


def series_again(text, s, log, where):
    """Chain 905 (time-to-connect run eced76: "The median time ... at California ISO was 110 months in 2025 ... from 63
    months in 2015", then "Nationally, the median project built in 2025 took 110 months ..., compared to 63 months in
    2015", one grid's figures given again as the nation's): a later sentence of a drawn Fact that holds the series'
    latest value and another of its values says the series again, under whatever name it gives; it is not written."""
    vals = [float(v) for _, v in s.get("points") or [] if v is not None]
    if len(vals) < 2:
        return text
    latest = vals[-1]
    out = []
    for i, sent in enumerate(sentences(text)):
        nums = []
        for m in re.finditer(r"(?<![\w.,-])(\d[\d,]*(?:\.\d+)?)(?![\d%])", sent) if i else ():
            raw = m.group(1).rstrip(",").replace(",", "")
            if re.fullmatch(r"(?:19|20)\d\d", raw):
                continue
            places = len(raw.split(".")[1]) if "." in raw else 0
            nums.append((float(raw), 0.5 * 10 ** -places + 1e-9))
        own = lambda v: any(abs(x - v) <= tol for x, tol in nums)      # noqa: E731
        if nums and own(latest) and any(own(v) for v in vals[:-1] if abs(v - latest) > 1e-9):
            log(f"    {where}: a later sentence gives the series' own figures again; not written: {sent[:140]!r}")
            continue
        out.append(sent)
    return " ".join(out)


def unit_figure_off_series(text, s, log, where):
    """Chain 825 (both readers of run fec0ae: "Of the 9,456 MW approved to energize, ERCOT observed a non-simultaneous
    monthly peak of 5,115 MW in October" under a chart whose values are 8,927 and 3,900): a later sentence of a drawn
    Fact that writes a figure in the series' own unit which is no value of the series, and that names the series' measure
    (two of its title's words), sets a figure from a page beside the chart's own for the same measure, and is not written."""
    pts = [v for _, v in s.get("points") or [] if v is not None]
    unit = clean(s.get("unit", ""))
    if pts and unit.lower() in ("month", "months"):
        # chain 875 (reader A of datacenter try 6: "the average time from request to commercial operation had risen to
        # nearly five years" beside the chart's median of 62.7 months): a duration in years or months, in figures or in
        # words, that is no value of the series, is a second figure for the same measure
        number = {w: i for i, w in _SMALL_WORDS.items()}
        stems = {w[:5] for w in words_of(clean(s.get("title", ""))) if len(w) >= 5} - {"unite", "state", "added", "total", "which", "their", "years", "month"}
        out = []
        for i, sent in enumerate(sentences(text)):
            named = {w[:5] for w in words_of(sent.lower()) if len(w) >= 5} & stems
            spans = [(float(n) if n[0].isdigit() else number.get(n.lower(), 0)) * (12 if u.lower().startswith("year") else 1)
                     for n, u in re.findall(r"(?<![\w.,-])(\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten)\s+(years?|months?)\b", sent, re.I)]
            if i and len(named) >= 2 and any(x_ and not any(abs(x_ - float(v)) <= 0.5 for v in pts) for x_ in spans):
                log(f"    {where}: a sentence gives a duration for the series' measure that is no value of its series; not written: {sent[:140]!r}")
                continue
            out.append(sent)
        return " ".join(out)
    if not pts or not unit or unit.lower() in _COUNT_UNITS or len(unit) < 2:
        return text
    stems = {w[:5] for w in words_of(clean(s.get("title", ""))) if len(w) >= 5} - {"unite", "state", "added", "total", "which", "their", "years"}
    out = []
    for i, sent in enumerate(sentences(text)):
        if i:
            low = sent.lower()
            named = {w[:5] for w in words_of(low) if len(w) >= 5} & stems
            figs = [m.group(1) for m in re.finditer(rf"(?<![\w.,-])(\d[\d,]*(?:\.\d+)?)\s*{re.escape(unit)}\b", sent)]
            off = [f for f in figs if not any(abs(float(f.replace(",", "")) - float(v)) <= 0.5 for v in pts)]
            if unit == "MW":      # storage try 2: "48 GW of operating battery storage as of April 2026" beside 49,100 MW drawn
                off += [f"{g} GW (in MW)" for g in (m.group(1) for m in re.finditer(r"(?<![\w.,-])(\d[\d,]*(?:\.\d+)?)\s*GW\b", sent))
                        if not any(abs(float(g.replace(",", "")) * 1000 - float(v)) <= 500 for v in pts)]
            # chain 975 (queue and time to connect try 5: "over 750 GW withdrew in 2025", cut under a chart of new requests)
            leaves = re.compile(r"\bwithdr[ae]w\w*|\bleft the queues?\b|\bretir\w+|\bcancel\w+", re.I)
            if off and leaves.search(sent) and not leaves.search(clean(s.get("title", ""))):
                off = []
            if off and len(named) >= 2:
                log(f"    {where}: a sentence writes {', '.join(off)} {unit} for the series' measure, no value of its series; not written: {sent[:140]!r}")
                continue
        out.append(sent)
    return " ".join(out)


_CLAUSE = re.compile(r":\s+|\s+\(|;\s+|,?\s+(?:and|at|with|after|following|including|while|which)\s+(?=[^.]*\d)")


def lead_confirmed(r, raw, ids, log, where, min_words=5):
    """What a sentence says before the clause that holds a figure no cited source holds: the longest such beginning that
    is confirmed, as a sentence of its own, or "" (a colon, a bracket, a semicolon or a joining word before a figure ends
    a beginning)."""
    raw = clean(raw)
    for at in reversed([m.start() for m in _CLAUSE.finditer(raw)]):
        lead = raw[:at].rstrip(" ,")
        if len(lead.split()) < min_words:
            continue
        # chain 825 (storage run 6db7fe: "Projects starting construction in 2026 must source."): a beginning that ends on
        # a modal and its verb, or on a word that needs what follows, says nothing of its own
        if re.search(r"\b(?:must|should|shall|will|would|can|could|may|might|to)\s+\w+$|\b(?:the|a|an|of|to|and|or|with|from|by|for|than|as|be|is|are|was|were|that|which|least|most)$", lead, re.I):
            continue
        out, _ = only_confirmed(r, lead + ".", ids, log, where)
        if out:
            return out
    return ""


def pages_of_the_fact(trends, series_ids, r, log):
    """Chain 975 (reader b of pellets try 4: a trend of US output citing Enviva's plant page, and one of customs figures citing two
    EIA pages): a drawn trend whose Fact stands on its series alone cites the series alone. A page stays when it holds a figure of
    the Fact that the series does not; every page stays when a sentence of the Fact gives no figure, or one that neither holds."""
    by_id, erw = {x["id"]: x for x in r.sources.values()}, {x["id"]: x for x in r.erw}
    figures = lambda t: {f.rstrip(".,").replace(",", "") for f in re.findall(r"(?<![\w.])\d[\d,.]*", t)} - {str(y) for y in range(1900, 2100)}      # noqa: E731
    for item in trends:
        own, ids, text = series_ids.get(item["n"]), item["fact"]["sources"], item["fact"]["text"]
        if own not in erw or own not in ids or len(ids) < 2 or not re.search(r"\d", text):
            continue
        held = figures(erw[own]["result"])
        whole = {str(round(float(h))) for h in held if re.fullmatch(r"\d+(?:\.\d+)?", h)} | {f"{float(h):.{p}f}" for h in held if re.fullmatch(r"\d+(?:\.\d+)?", h) for p in (1, 2, 3)}
        others = [{f for f in figures(sent) if len(f) >= 3 and f not in held and f not in whole} for sent in sentences(text)]
        # a figure in words ("a gain of nearly sixteen thousand", EV try 5) is held by no series as text: its page stays
        if re.search(r"\b(?:one|two|three|four|five|six|seven|eight|nine|ten|\w+teen|\w+ty|hundred)[ -](?:thousand|million|billion)\b", text, re.I):
            continue
        # a sentence with no figure of the series is told from a page (home solar: the credit that ended on 31 December 2025)
        if any(not o and not any(f in held or f in whole for f in figures(sent) if len(f) >= 3) for o, sent in zip(others, sentences(text))):
            continue
        want = set().union(*others) if others else set()
        shares_ = set(re.findall(r"(?<![\d.,])\d+(?:\.\d+)?(?=%| percent)", text))      # (LNG try 6: "94% of the volume their export permits allow", its page dropped)
        keep_ = [i for i in ids if i == own or i not in by_id or want & figures(" ".join(by_id[i]["cited"]))
                 or shares_ & set(re.findall(r"(?<![\d.,])\d+(?:\.\d+)?(?=%| percent)", " ".join(str(t) for t in by_id[i]["cited"])))]
        if len(keep_) < len(ids) and want <= set().union(*[figures(" ".join(by_id[i]["cited"])) for i in keep_ if i in by_id], set()):
            log(f"    trend {item['n']}: its Fact stands on its series; {len(ids) - len(keep_)} page(s) that hold none of its figures are not cited")
            item["fact"], item["sources"] = dict(item["fact"], sources=keep_), keep_
    return trends


def other_figure(r, s, ids, log, where):
    """Session 14500 (the verdict on run d29458: a chart of 95 reactors stood above a cited page that writes 94, and the
    report said nothing of it). When a passage the trend cites gives another figure for the series' own measure (the
    test of no_second_figure), the Fact ends with that page's own sentence, quoted, so that a reader sees both."""
    import urllib.parse
    by_id = {x["id"]: x for x in r.sources.values()}
    for i in ids or []:
        x = by_id.get(i)
        for passage in (x["cited"] if x else []):
            for line in str(passage).split("\n"):
                line = re.sub(r"\^\d+|\[\d+\]", "", re.sub(r"^[#>*\s]+", "", line))      # a footnote mark is not part of the sentence
                for sent in sentences(clean(line)):
                    sent = re.sub(r"^(?:Tables?|Figures?|Summary|Overview)\s+(?=The\b)", "", sent)
                    if str(passage).startswith("Checked on this page by"):      # chain 975: the store's claim, not the page's words
                        break
                    # chain 975 (a reader of time to connect try 4: "hovers around 30 months", a line on the wait from request to
                    # agreement, quoted under the wait after it; the passage held it in pieces, with no word of the stage): a
                    # passage kept in pieces, or one copied for another claim that a second reader checked, is not quoted here
                    if x.get("checked") or " ..." in sent:
                        break
                    if not tb.established(x.get("url")):      # chain 825 (storage try 2): a vendor blog's figure is not set beside the series
                        break
                    if 30 <= len(sent) <= 220 and not NOT_SHOWN_TEXT.search(sent) and no_second_figure(sent, s, lambda *_: None, where, every=True) != sent:
                        host = re.sub(r"^www\.", "", (urllib.parse.urlsplit(x.get("url") or "").hostname or ""))
                        log(f"    {where}: a cited passage of {i} gives another figure for the series' measure; quoted after the Fact: {sent[:120]!r}")
                        return f'A cited page ({host}) writes: "{sent.rstrip(".")}."'
    return ""


def series_sentence(s):
    """A drawn trend's figures in one sentence, written in code from the series itself: its latest value and its first."""
    pts = [p for p in s["points"] if p[1] is not None]
    first, last = pts[0], pts[-1]
    annual = str(s.get("freq", "")).lower() in ("p1y", "annual", "a", "yearly")
    when = lambda p: str(p)[:4] if annual else day_words(str(p)[:10]) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(p)[:10]) else str(p)      # noqa: E731
    # chain 906 (Part D, the ready niches' sentences: "532,547 MMcf in 1 September 2026"): a monthly series' value is its
    # month's, and is written as the month
    if str(s.get("freq", "")).lower() in ("p1m", "monthly", "m"):
        by_day = when
        when = lambda p: day_words(str(p)[:10]).split(" ", 1)[1] if re.fullmatch(r"\d{4}-\d{2}-01", str(p)[:10]) else by_day(p)      # noqa: E731
    num = lambda v: f"{v:,.0f}" if abs(v) >= 100 or float(v).is_integer() else f"{v:,.1f}" if abs(v) >= 10 else plain_num(round(v, 3))      # noqa: E731
    # against the same period a year earlier when the series holds it, else its first value
    ago = str(last[0])
    ago = f"{int(ago[:4]) - 1}{ago[4:]}" if ago[:4].isdigit() else ""
    then = next((p for p in pts if str(p[0]) == ago), first)
    title = clean(s["title"])
    unit = clean(s["unit"])
    if unit.lower() in ("pct", "percent", "%"):      # chain 975 (queue try 0: "8.273 percent in 2018, against 13.7 in 2017")
        num = lambda v: f"{v:,.1f}"      # noqa: E731
    unit = {"pct": "percent"}.get(unit, unit).replace("_", " ")      # chain 906: "2.734 pct", "206 USD/short_ton" read as codes
    unit = "" if unit.lower() in ("count", "number", "units", "unit not stated") or unit.lower() in title.lower() else " " + unit
    if not annual and any(re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(p[0])[:10]) and str(p[0])[8:10] != "01" for p in pts):
        # chain 825 (run fec0ae: "8,927 MW in 19 June 2026"): a series of reports' days says "in the report of"
        return (f"{title[:1].upper() + title[1:]}: {num(last[1])}{unit} in the report of {when(last[0])}, against {num(then[1])} "
                f"in the report of {when(then[0])}.")
    return f"{title[:1].upper() + title[1:]}: {num(last[1])}{unit} in {when(last[0])}, against {num(then[1])} in {when(then[0])}."


_LED_BY = re.compile(r"\b(?:co-)?led by ((?:[A-Z][\w&.'-]*(?:\s+(?:of|and|&)\s+|\s+|,\s+(?=[A-Z]))?){1,12})")


def lead_from_page(r, company, figure, ids):
    """Chain 825 (session 15201, the verdict on run b8277f: Aalo's Series B "[not disclosed]" beside a cited release that
    says "led by Valor Equity Partners"): the lead investors of a round, from a sentence of a cited passage that names the
    company, holds the round's own figure and says who led it. Returns (names, source id) or ("", "")."""
    keys = [k for k in tb.corp_keys(company) if len(k) >= 4]
    fig = figure.rstrip(".,")
    if not keys or not fig:
        return "", ""
    by_id = {x["id"]: x for x in r.sources.values()}
    for i in ids or []:
        x = by_id.get(i)
        for passage in (x["cited"] if x else []):
            for sent in sentences(clean(str(passage).replace("\n", " "))):
                low = sent.lower()
                if not any(re.search(rf"\b{re.escape(k)}\b", low) for k in keys):
                    continue
                if not re.search(rf"(?<![\d.,]){re.escape(fig)}(?![\d,]|\.\d)", sent):
                    continue
                m = _LED_BY.search(sent)
                if m:
                    names = re.sub(r"(?:,\s*|\s+(?:and|&)\s*)$", "", m.group(1).strip()).strip(" ,")
                    if 3 <= len(names) <= 120 and not re.search(r"\d", names):
                        return names, i
    return "", ""


_COUNT_UNITS = ("count", "number", "units", "reactors", "plants", "projects", "requests")
_SMALL_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}


def count_changes(text, s, log=None, where=""):
    """Chain 825 (session 15201, the verdict on run b8277f: "95 operating reactors in 2026, up 1.1% from 94 in 2025"): a
    change in a count of things is written as a number of them, never as a percent. "up 1.1% from 94 in 2025" becomes
    "one more than the 94 of 2025"; the percent is taken out only where the count it compares with is the series' own value
    for the year named, and the latest value is the series' own."""
    # chain 825 (run 6dd2ca: "94 in 2025, no change from 2024 (a difference of 0), and 94 in 2020, also a difference of 0
    # over five years"): a difference of nothing is not written
    text = re.sub(r"\s*\(a difference of 0(?:\.0+)?\)", "", text)
    text = re.sub(r",?\s*(?:also |again )?a difference of 0(?:\.0+)?(?: over (?:the )?(?:five|ten|\d+) years)?(?=[,.;])", "", text)
    if not s:
        return text
    pts = {str(p)[:4]: v for p, v in s["points"] if v is not None}
    last = next((v for _, v in reversed(s["points"]) if v is not None), None)
    if last is None:
        return text

    # chain 825 (run 74ecd0: "98,408 MW, which is 98,023 MW more than in 2024"): a difference written as the other year's
    # own value is written again as the series' own difference from that value
    def diff(m):
        said, year = float(m.group(1).replace(",", "")), m.group(4)
        then = pts.get(year)
        if then is None or abs(said - then) > max(0.5, 0.0005 * abs(then)) or abs(said - abs(last - then)) <= max(0.5, 0.0005 * abs(then)):
            return m.group(0)
        d = last - then
        if abs(d) <= 1e-9 * max(1.0, abs(then)):
            new = f"the same as the {m.group(1)}{m.group(2) or ''} of {year}"
        else:
            nd = f"{abs(d):,.0f}" if abs(d) >= 100 else plain_num(round(abs(d), 1))
            new = f"{nd}{m.group(2) or ''} {'more' if d > 0 else 'less'} than the {m.group(1)}{m.group(2) or ''} of {year}"
        if log:
            log(f"    {where}: a difference was written as {year}'s own value; written again: {new!r}")
        return new
    text = re.sub(r"\b([\d,]+(?:\.\d+)?)((?: [A-Za-z]+){0,2})? (more|less|fewer|higher|lower) than (?:in|at the end of|the [\w ]+ of) (\d{4})\b", diff, text)
    if clean(s.get("unit", "")).lower() not in _COUNT_UNITS or abs(last) >= 10000:
        # a measure's percent change from a year's value the series holds is the series' own change (run b8277f kept "up
        # 0.9% from 99,220 MW in 2025" after its 2026 value was read again as 99,286): written again from the series
        def pct(m):
            said_pct, then_w, words_, year = m.group(2), float(m.group(3).replace(",", "")), m.group(4), m.group(5)
            then = pts.get(year)
            if then is None or not then or abs(then - then_w) > max(0.5, 0.0005 * abs(then)):
                return m.group(0)
            ch = (last - then) / abs(then) * 100
            places = max(1, len(said_pct.split(".")[1]) if "." in said_pct else 0)
            if round(abs(ch), places) == 0:
                return f"about the same as the {m.group(3)}{words_} of {year}"
            return f"{'up' if ch > 0 else 'down'} {abs(ch):.{places}f}% from {m.group(3)}{words_} in {year}"
        out = re.sub(r"\b(up|down) (\d+(?:\.\d+)?)% from ([\d,]+(?:\.\d+)?)((?: [A-Za-z]+){0,3}) in (\d{4})\b", pct, text)
        if out != text and log:
            log(f"    {where}: a percent change written again from the series' own values")
        return out

    def swap(m):
        year = m.group(4)
        if year not in pts:
            return m.group(0)
        then = pts[year]      # the series' own value for the year named (a written "94 in 2021" over a series of 93 is the series')
        d = round(last - then)
        was = f"{then:,.0f}"
        if d == 0:
            return f"the same as the {was} of {year}"
        n = _SMALL_WORDS.get(abs(d), f"{abs(d):,}")
        return f"{n} {'more' if d > 0 else 'fewer'} than the {was} of {year}"
    out = re.sub(r"\b(up|down) (\d+(?:\.\d+)?)%(?: \(\d+(?:\.\d+)?%\))? from ([\d,]+)(?: [a-z]+){0,2} in (\d{4})\b", swap, text)
    if out != text and log:
        log(f"    {where}: a count's change written as a number, not a percent")
    return out


_SPAN_WORDS = {"a decade": 10, "ten years": 10, "five years": 5, "a year": 1}
_NUM_WORDS = {v: k for k, v in _SMALL_WORDS.items()}


def relative_span(text, s, log=None, where=""):
    """Chain 875 (reader A of nuclear try 6 of chain 845: "The count was 99 at the end of 2015, 5 fewer than a decade
    earlier", of a series that begins in 2007; the 5 was 2025's difference from 2015, set on the wrong year): a change
    "than a decade (ten years, five years, a year) earlier" stands only where the series holds the year that many years
    before the year the sentence names, and the series' own difference is the figure written, in its direction; else
    the clause is cut."""
    if not s or not text:
        return text
    pts = {str(p)[:4]: v for p, v in s["points"] if v is not None}
    out, at = [], 0
    rx = re.compile(r",?\s*(?:and\s+)?\b(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten)((?: [A-Za-z]+){0,2}) "
                    r"(more|fewer|less|higher|lower) than (a decade|ten years|five years|a year) (?:earlier|before|ago)", re.I)
    for m in rx.finditer(text):
        start_sentence = max(text.rfind(". ", 0, m.start()) + 1, 0)
        years = re.findall(r"\b(?:19|20)\d\d\b", text[start_sentence:m.start()])
        word = m.group(1).lower()
        said = float(_NUM_WORDS[word]) if word in _NUM_WORDS else float(word.replace(",", "")) if re.match(r"\d", word) else None
        ok = False
        if years and said is not None:
            y = years[-1]
            back = str(int(y) - _SPAN_WORDS[m.group(4).lower()])
            if y in pts and back in pts:
                d = pts[y] - pts[back]
                up = m.group(3).lower() in ("more", "higher")
                ok = abs(abs(d) - said) <= max(0.05, 0.0005 * abs(pts[y])) and (d > 0) == up and d != 0
        if not ok:
            out.append(text[at:m.start()])
            at = m.end()
            if log:
                log(f"    {where}: a change from {m.group(4)} earlier that the series' own values do not give; cut: {m.group(0).strip()!r}")
    out.append(text[at:])
    return "".join(out)


_UP = re.compile(r"\b(?:ris(?:e|es|ing)|rose|grow(?:s|ing|n)?|grew|climb(?:s|ing|ed)?|increas(?:e|es|ing|ed)|up\b|edg(?:e|es|ing) up|tick(?:s|ing)? up|gain(?:s|ing|ed)?|expand(?:s|ing|ed)?|surg(?:e|es|ing|ed)|jump(?:s|ing|ed)?|recover(?:s|ing|ed)?)", re.I)
_PUT_DOWN = re.compile(r"\bputs?\b(?:(?! but | while |[;,]).)*?\bdown to\b")      # a cause, not a fall
_DOWN = re.compile(r"\b(?:fall(?:s|ing)?|fell|declin(?:e|es|ing|ed)|drop(?:s|ping|ped)?|shrink(?:s|ing)?|shrank|down\b|slid(?:e|es|ing)?|eas(?:e|es|ing|ed)|contract(?:s|ing|ed)?|los(?:e|es|ing)|lost)", re.I)


_REACH = re.compile(r"\b(?:of all|than (?:any|all|every)|among all|all (?:other )?(?:power |energy )?sources|top of|highest of any|"
                    r"thanks to|driven by|because|as a result|have added|has added|added by|lifted by|pushed by|led by|"
                    r"keeps? adding|(?:are|is) adding|points? to|signals?|set to|poised|on track|will\b|would\b|could\b|planned|expected|"
                    r"while \w+ (?:help|keep|lift|drive|add)\w*|help(?:s|ed|ing)? (?:the )?(?:fleet|grid|market|industry|sector)|"
                    r"as \w+ (?:approach|near|loom|arrive|come)\w*|despite|after years)\b", re.I)


_HIGH = re.compile(r"\b(?:(?:remain|stay|hold|keep)(?:s|ed|ing)? (?:high|strong|elevated)|stayed high|still high|near (?:its|a|the) (?:record|peak|high)|at (?:a|its) (?:record|peak|high))\b", re.I)


def base_after_percent(text):
    """Chain 845 (storage run b36e21: "747% (22,747 MWh) more than in November 2025", where 22,747 MWh is November
    2025's own value and reads as the difference): the earlier value is written after the comparison, as the value of
    its period ("747% more than the 22,747 MWh of November 2025")."""
    return re.sub(r"(\d[\d,.]*%) \((\d[\d,.]*(?: [A-Za-z]+)?)\) (more|less|higher|lower|above|below) than in ((?:[A-Z][a-z]+ )?\d{4})\b", r"\1 \3 than the \2 of \4", text or "")


def says_gaps(text, s, log, where):
    """Chain 975 (uranium, both readers: a chart "2003 to 2025" with 2019, 2020 and 2022 missing and nothing said; pellets:
    12 months of 2019): a yearly or monthly series with periods its publisher left out inside its span says which."""
    days = [str(p[0]) for p in s.get("points") or [] if p[1] is not None]
    if len(days) < 6 or not text or re.search(r"\bno (?:value|figure)s? for\b", text):
        return text
    yearly = all(re.match(r"\d{4}(?:-01-01)?$", d[:10]) for d in days)
    if yearly:
        have = {int(d[:4]) for d in days}
        lost = [str(y) for y in range(min(have), max(have)) if y not in have]
    elif s.get("freq") in ("P1M", "monthly") or all(re.match(r"\d{4}-\d\d(?:-01)?$", d[:10]) for d in days):
        have = {int(d[:4]) * 12 + int(d[5:7]) - 1 for d in days}
        gone = [m for m in range(min(have), max(have)) if m not in have]
        whole = [y for y in sorted({m // 12 for m in gone}) if sum(m // 12 == y for m in gone) == 12]
        lost = [str(y) for y in whole] + [f"{MONTHS[m % 12]} {m // 12}" for m in gone if m // 12 not in whole]
    else:
        return text
    if not lost or len(lost) > 4:
        return text
    add = "The series drawn has no value for " + (lost[0] if len(lost) == 1 else ", ".join(lost[:-1]) + " or " + lost[-1]) + "."
    log(f"    {where}: {add}")
    return text.rstrip() + " " + add


def says_open(text, s, log, where):
    """Chain 975 (both queue readers: "a smaller share reached operation", where a fifth of the later year's capacity had
    neither left nor started): a share of the requests of one year says how much of that year is still undecided."""
    m = re.search(r"queue_outcomes_annual\|([^|]+)\|cohort_(operating|withdrawn)_mw_pct$", str(s.get("id")))
    if not m or not text:
        return text
    try:
        d = sr.table_now("queue_outcomes_annual")
        last = str(s["points"][-1][0])[:4]
        got = d[(d["entity"] == m.group(1)) & (d["ts_utc"].astype(str).str[:4] == last)]
        pick = {v: float(x) for v, x in zip(got["variable"], got["value"])}
        left = 100 - pick["cohort_operating_mw_pct"] - pick["cohort_withdrawn_mw_pct"]
    except Exception as exc:      # a table not at hand: the Fact stands as it is
        log(f"    {where}: the share still undecided was not read ({type(exc).__name__})")
        return text
    if left < 2 or re.search(r"\bneither\b|\bcan still (?:rise|change)\b|\bundecided\b", text):
        return text
    add = f"Another {left:.1f}% of the {last} MW had neither withdrawn nor begun operating by then, so the share can still rise."
    log(f"    {where}: {add}")
    return text.rstrip() + " " + add


def sample_moved(text, s, log, where):
    """Chain 975 (both readers of time to connect try 6: "eased" and "fell" over medians whose projects came from other regions a year
    before; and 44.8 + 30.8 months beside a whole of 60.8): a median of Berkeley Lab's projects says when the regions behind its last
    two years differ by ten points or more in any one, and that the steps' medians, of different projects, do not add up. No region
    is named and no figure given: most are grids held for a license."""
    sid = str(s.get("id"))
    whole = re.search(r"interconnection_durations_summary\|lbnl_durations:us\|median_months$", sid)
    step = re.search(r"interconnection_phases_annual\|queue:us:all\|(request_to_agreement|agreement_to_operation)_median_months$", sid)
    if not text or not (whole or step) or len(s.get("points") or []) < 2:
        return text
    try:
        years = [str(p[0])[:4] for p in s["points"][-2:]]
        d = sr.table_now("interconnection_durations_summary" if whole else "interconnection_phases_annual")
        if whole:
            d = d[(d["variable"] == "projects") & (d["entity"] != "lbnl_durations:us")]
            key = d["entity"].astype(str)
        else:
            d = d[(d["entity"] == "queue:us:all") & d["variable"].astype(str).str.startswith(step.group(1) + "_projects_")]
            key = d["variable"].astype(str)
        n = [{k: float(v) for k, y, v in zip(key, d["ts_utc"].astype(str).str[:4], d["value"]) if y == year} for year in years]
        gap = max(abs(100 * n[1].get(k, 0) / sum(n[1].values()) - 100 * n[0].get(k, 0) / sum(n[0].values())) for k in {*n[0], *n[1]})
    except Exception as exc:      # a table not at hand: the Fact stands as it is
        log(f"    {where}: the regions behind the median were not read ({type(exc).__name__})")
        return text
    add = []
    if gap >= 10 and not re.search(r"\b(?:sample|mix)\b", text):
        add.append(f"The projects counted for {years[1]} came from another mix of regions than those of {years[0]}, so part of the change may be the sample's.")
    if step and step.group(1) == "agreement_to_operation" and "add up" not in text:
        add.append("The medians of the two steps are of different projects, so they do not add up to the whole wait.")
    if add:
        log(f"    {where}: the regions behind its last two years differ by up to {gap:.0f} points; {len(add)} sentence(s) say what the median is")
    return " ".join([text.rstrip(), *add])


def title_says_open(title, fact, told_before, log, where):
    """Chain 975 (reader b of queue try 5: "less than a decade earlier" at the head of a trend whose last year is 21.8% undecided:
    "A partner who reads only titles takes away the wrong conclusion"): a title on such a share says how much is still open. The Fact's
    own sentence on it, word for word the one an earlier trend gave, is not told twice. Returns (title, fact)."""
    m = re.search(r" ?Another (\d+(?:\.\d+)?)% of the (\d{4}) MW had neither withdrawn nor begun operating by then, so the share can still rise\.", fact or "")
    if not m:
        return title, fact
    if float(m.group(1)) >= 10 and not re.search(r"\b(?:undecided|unresolved|still open)\b", title):
        log(f"    {where}: {m.group(1)}% of its last year is undecided; the title says so")
        n_ = float(m.group(1))      # (the writer of queue try 6: a figure in a title, and "of the requests" for a share of their capacity)
        part_ = next((w for lo, hi, w in ((9, 11, "a tenth"), (18, 23, "about a fifth"), (23, 28, "about a quarter"), (30, 37, "about a third")) if lo <= n_ < hi), f"{n_:.0f}%")
        title = f"{title.rstrip('.')}, with {part_} of the capacity requested in {m.group(2)} still undecided"
    if any(m.group(0).strip() in t for t in told_before):
        fact = (fact[:m.start()] + fact[m.end():]).strip()
    return title, fact


_SPAN = r"from (?:(?:\d{1,2} )?[A-Z][a-z]+ )?\d{4} to (?:(?:\d{1,2} )?[A-Z][a-z]+ )?\d{4}"


def whole_record(text, s, log, where):
    """Chain 975 (both crude readers): "the highest of any week from May 2022 to December 2026" of a value that is the highest
    of the whole series, held since 1991: the high or low is said against all of it."""
    rec = (s or {}).get("record")
    pts = [p for p in (s or {}).get("points") or [] if p[1] is not None]
    if not rec or not pts or not text:
        return text
    since = str(rec["from"])[:4]
    out = text
    for word, pick, whole in ((r"highest|largest|most", max, rec["high"]), (r"lowest|smallest|fewest", min, rec["low"])):
        top = pick(pts, key=lambda p: p[1])
        if str(top[0]) == str(whole[0]):
            out = re.sub(rf"\b(the (?:{word}) of any (?:week|month|day)) {_SPAN}", rf"\1 since {since}", out)
            out = re.sub(rf"\b(the (?:{word})) of (?:that|the same) span\b", rf"\1 since {since}", out)
    if out != text:
        log(f"    {where}: its high or low is that of the whole series, held from {since}; said so")
    return out


def low_base(text, s, log, where):
    """Chain 975 (both readers of curtailment try 4: "747% more" than a November far below the ones around it): a monthly value that is
    twice or more its year-earlier one, when that one was itself less than three fifths of the value a year before it, says so."""
    pts = {str(p[0])[:7]: float(p[1]) for p in s.get("points") or [] if p[1] is not None}
    if str(s.get("freq", "")).lower() not in ("p1m", "monthly", "m") or not text or not pts:
        return text
    last = max(pts)
    ago, two = f"{int(last[:4]) - 1}{last[4:]}", f"{int(last[:4]) - 2}{last[4:]}"
    if not (pts.get(ago) and pts.get(two)) or pts[last] < 2 * pts[ago] or pts[ago] >= 0.6 * pts[two] or iso_in_words(two) in text:
        return text
    by = pts[last] / pts[two] - 1
    add = f"{iso_in_words(ago)} was itself a low month: against {iso_in_words(two)}, {iso_in_words(last)} was {abs(by) * 100:.0f}% {'higher' if by > 0 else 'lower'}."
    log(f"    {where}: {add}")
    return text.rstrip() + " " + add


def same_months(text, s, log, where):
    """Chain 975 (both readers of home solar try 2: "47% less" in September 2026 at the head of a year only 3% down): a monthly series
    whose latest month moved otherwise than its year so far, by ten points or more, gives the year so far beside it: the months both
    years hold, in line, up to the latest. A count that only grows (a stock) has no year so far."""
    pts = {str(p[0])[:7]: float(p[1]) for p in s.get("points") or [] if p[1] is not None}
    if str(s.get("freq", "")).lower() not in ("p1m", "monthly", "m") or not text or len(pts) < 20 or re.search(r"\bsame (?:\w+ )?months\b|\byear to date\b", text):
        return text
    last = max(pts)
    y, m = int(last[:4]), int(last[5:7])
    keys = sorted(pts)[-24:]
    if clean(s.get("unit", "")).lower() in ("pct", "percent", "%", "ratio") or all(pts[b] >= pts[a] for a, b in zip(keys, keys[1:])):
        return text
    both = [k for k in range(m, 0, -1) if f"{y}-{k:02d}" in pts and f"{y - 1}-{k:02d}" in pts]
    run = [k for i, k in enumerate(both) if k == m - i][::-1]
    if len(run) < 4 or run[-1] != m:
        return text
    now, was = (sum(pts[f"{x}-{k:02d}"] for k in run) for x in (y, y - 1))
    if was <= 0 or pts[f"{y - 1}-{m:02d}"] <= 0:
        return text
    year_, month_ = 100 * (now / was - 1), 100 * (pts[last] / pts[f"{y - 1}-{m:02d}"] - 1)
    # chain 975 (LNG try 4: "sold for somewhat more than a year before", of September alone, in a year whose price stood below the
    # one before): a month that rose in a year that fell says so whatever the size
    trough = [pts.get(f"{y - 2}-{k:02d}") for k in run]
    trough = None not in trough and sum(trough) > 0 and year_ >= 2 and now / sum(trough) <= 0.98
    if abs(year_ - month_) < 10 and not (year_ * month_ < 0 and min(abs(year_), abs(month_)) >= 0.95) and not trough:
        return text
    how = f"{abs(year_):.0f}% {'above' if year_ > 0 else 'below'}" if abs(year_) >= 0.95 else "level with"
    average = "the average of " if re.match(r"USD", clean(s.get("unit", ""))) else ""      # prices are not added up
    # renewable diesel try 5, reader a ("The trends measure growth from a trough and do not say so"): where the year before last turns the
    # comparison round, its own size stands beside it
    prior = [pts.get(f"{y - 2}-{k:02d}") for k in run]
    back = 100 * (now / sum(prior) - 1) if None not in prior and sum(prior) > 0 else 0
    two = f" and {abs(back):.0f}% {'above' if back > 0 else 'below'} {'that' if average else 'those'} of {y - 2}" if back * year_ < 0 and abs(back) >= 2 and abs(year_) >= 2 else ""
    # renewable diesel try 5, mended: "From January to November 2026 they generated ..., 18% more than a year before" and then "stands 18%
    # above the same months of 2025": the writer's own sentence stands, and only the year before last is added
    told = re.search(rf"\bJanuary to {MONTHS[m - 1]}(?: {y})?\b[^;]*?\b{abs(year_):.0f}% (?:more|less|higher|lower|above|below)\b(?! than in {MONTHS[m - 1]})", text)
    if told and run[0] == 1:
        if not two:
            return text
        add = f"Against the same months of {y - 2}, {average}{y} stands {abs(back):.0f}% {'above' if back > 0 else 'below'}."
        log(f"    {where}: {add}")
        return text.rstrip() + " " + add
    add = f"Over {MONTHS[run[0] - 1]} to {MONTHS[m - 1]}, {average}{y} stands {how} {'that of ' if average else ''}the same months of {y - 1}{two}."
    log(f"    {where}: {add}")
    return text.rstrip() + " " + add


def in_millions(s):
    """Chain 975 (renewable diesel try 4: "725 million D4 credits in November 2026", rounded as the rules allow, cut as a number no
    source holds): a series of counts in the millions is also held in its rounded forms, value by value, and in sums of a year."""
    vals = [float(p[1]) for p in s.get("points") or [] if p[1] is not None]
    if str(s.get("unit", "")).lower() not in ("count", "number") or not vals or max(vals) < 1e7:
        return ""
    forms = []
    for p in s["points"]:
        if p[1] is not None and float(p[1]) >= 1e6:
            v = float(p[1]) / 1e6
            forms.append(f"{str(p[0])[:7]}: {v:,.0f} million, {v:,.1f} million")
    pts = {str(p[0])[:7]: float(p[1]) for p in s["points"] if p[1] is not None}
    if str(s.get("freq", "")).lower() in ("p1m", "monthly", "m"):      # the months of a year so far, summed, for each year that holds them all
        m = int(max(pts)[5:7])
        for y in sorted({k[:4] for k in pts}):
            if all(f"{y}-{k:02d}" in pts for k in range(1, m + 1)):
                forms.append(f"January to {MONTHS[m - 1]} {y}: {sum(pts[f'{y}-{k:02d}'] for k in range(1, m + 1)) / 1e6:,.0f} million")
    return "\nRounded: " + "; ".join(forms)


def says_high(text, s, log, where):
    """Chain 975 (both queue readers: a share that "rose" on two of its lowest years, under a chart that falls from 92% to 70%):
    a yearly series far from its highest value, whose Fact names no high, says it."""
    pts = [(str(p[0])[:4], p[1]) for p in s.get("points") or [] if p[1] is not None]
    if len(pts) < 8 or str(s.get("freq", "")).lower() not in ("p1y", "annual", "a", "yearly") or not text or re.search(r"\b(?:highest|peak|record|(?:its|the|a) high|most (?:since|of any))\b", text, re.I):
        return text
    y, top = max(pts, key=lambda p: p[1])
    if y == pts[-1][0] or not pts[-1][1] or pts[-1][1] > 0.85 * top or pts[-1][1] <= 0:
        return text
    if re.search(rf"(?<![\d.,]){re.escape(f'{top:,.1f}')}\d*%?", text) and re.search(rf"\b{y}\b", text):      # queue try 5: 92.2% for 2008, given three sentences before
        return text
    pct = clean(s["unit"]).lower() in ("pct", "percent", "%")
    num = f"{top:,.1f}%" if pct else f"{top:,.0f}" if top >= 100 else f"{top:,.2f}"
    unit = "" if pct or clean(s["unit"]).lower() in ("count", "number", "unit not stated") else " " + clean(s["unit"]).replace("_", " ")
    per = re.fullmatch(r" USD ?(?:/|per )(.+)", unit)      # uranium try 3: "142 USD/SWU" beside "USD 108.70 per SWU", and "55,732,000 lb" beside pounds
    if per:
        num, unit = f"USD {top:,.2f}", " per " + {"lb": "pound", "bbl": "barrel", "gal": "gallon"}.get(per.group(1), per.group(1))
    elif unit == " lb":
        unit = " pounds"
    noun = "count" if clean(s["unit"]).lower() in ("count", "number") else "value"
    add = f"The highest {noun} from {pts[0][0]} on was {num}{unit}, in {y}."
    log(f"    {where}: {add}")
    return text.rstrip() + " " + add


def title_past_its_fact(title, fact, log, where, s=None):
    """Chain 975 (uranium, both readers: "..., lowering its share" over a Fact with no share; geothermal: "still below its
    high" over a Fact that gives none): the part of a title after its comma that speaks of a share, a high or a low the Fact
    does not give is not written."""
    parts = re.split(r",\s+(?=[^,]+$)", title or "")
    if len(parts) != 2:
        return title
    wants = [(r"\bshare\b", r"\bshare\b|% of (?:all|the)\b|percentage points?\b|% (?:had|have|of)\b"), (r"\b(?:high|peak)\b", r"\b(?:high(?:est)?|peak|most)\b"), (r"\b(?:low|bottom)\b", r"\b(?:low(?:est)?|least)\b")]
    # both queue readers: "..., and the withdrawn share rose", on two of its lowest years: a clause that says up over a value
    # below the middle of all the years drawn (or down over one above it) tells the wrong half of the chart
    vals = sorted(float(p[1]) for p in (s or {}).get("points") or [] if p[1] is not None)
    last = next((float(p[1]) for p in reversed((s or {}).get("points") or []) if p[1] is not None), None)
    turned = (len(vals) >= 8 and str(s.get("freq", "")).lower() in ("p1y", "annual", "a", "yearly")
              and ((re.search(r"\b(?:rose|risen|grew|up)\b", parts[1]) and last < vals[len(vals) // 2]) or (re.search(r"\b(?:fell|fallen|down)\b", parts[1]) and last > vals[len(vals) // 2])))
    if (turned or any(re.search(a, parts[1]) and not re.search(b, fact or "") for a, b in wants)) and len(parts[0].split()) >= 4:
        log(f"    {where}: its Fact gives no figure for {parts[1]!r}; written {parts[0]!r}")
        return parts[0]
    return title


def window_edge(text, s, log, where):
    """Chain 845 (a reader of nuclear try 5: "The highest count was 104 in 2007" under a series that begins in 2007; the
    publisher's own peak is 112, years before): a Fact that names a highest or a lowest in the first year its series
    holds says where the series begins, in a sentence of its own."""
    pts = [p for p in s.get("points") or [] if p[1] is not None]
    first = str(pts[0][0])[:4] if pts else ""
    if not first.isdigit() or re.search(rf"\b(?:begins?|starts?|since|from) (?:only )?(?:in )?(?:(?:\d{{1,2}} )?(?:{'|'.join(MONTHS)}) )?{first}\b", text):
        return text
    if re.search(rf"\bfrom (?:\d{{1,2}} )?(?:[A-Z][a-z]+ )?{first} (?:to|on)\b", text):      # (renewable gas try 5: "from 25 April 2022 to ... . The series begins in 2022.", of a series held from 2013)      # (crude try 4: "of the weeks from May 2022 on. The series begins in 2022.")      # chain 930 (C110): a span stated says where it begins
        return text
    if s.get("cut") and pts:
        # (both readers of renewable gas try 6: "29% below the USD 128.17 of the week beginning 9 May 2022", which is no peak but the first week drawn)
        day_ = str(pts[0][0])[:10]
        monthly_ = str(s.get("freq", "")).lower() in ("p1m", "monthly", "m")
        said_ = day_words(day_).split(" ", 1)[-1] if monthly_ else day_words(day_)
        m_ = re.search(re.escape(said_) + r"\b(?!,? the first)", text)
        if m_ and len(day_) == 10 and not re.search(r"\bfirst (?:week|month|day)\b", text):
            log(f"    {where}: measured from {said_}, the first value drawn; the Fact says so")
            rest_ = text[m_.end():]
            text = text[:m_.end()] + f", the first {'month' if monthly_ else 'week' if 'week' in text else 'day'} drawn" + ("" if re.match(r"[.,;)]", rest_) else ",") + rest_
    if s.get("cut"):      # (renewable gas try 6: "The series begins in 2022.", of a price held since 2013 and drawn for its last 240 weeks)
        return text
    out, added = [], False
    for sent in sentences(text):
        out.append(sent)
        if not added and re.search(r"\b(?:highest|lowest|peak(?:ed)?|record|most|fewest)\b", sent, re.I) and re.search(rf"\b{first}\b", sent):
            log(f"    {where}: a highest or lowest is named in {first}, the first year the series holds; the Fact says where the series begins")
            out.append(f"The series begins in {first}.")      # straight after the sentence it bears on
            added = True
    if added and len(out) > 2:      # chain 975 (LNG: "The series begins in 2024. Its first phase began ..."): never before a pronoun
        n_ = out.index(f"The series begins in {first}.")
        if n_ + 1 < len(out) and re.match(r"(?:Its?|They|Their|That|This|These)\b", out[n_ + 1]):
            out.append(out.pop(n_))
    return " ".join(out) if added else text


_SINCE_RANK = re.compile(r"\b((?:second |third )?(?:highest|lowest|largest|smallest|most|fewest))"
                         r"( (?:January|February|March|April|May|June|July|August|September|October|November|December))?"
                         r" since (\d{4})\b")


def since_first_year(text, s, log, where):
    """Chain 930 (C91, both readers of time to connect try 5 of chain 930: "the highest since 2004" of a series whose first
    year is 2004, read as if 2004 stood higher): a rank said "since" the first year of a series drawn whole is said
    against the span, from the first year to the last."""
    pts = [p for p in s.get("points") or [] if p[1] is not None]
    if not pts or s.get("cut"):
        return text
    first, last = str(pts[0][0])[:4], str(pts[-1][0])[:4]
    if not (first.isdigit() and last.isdigit()) or first == last:
        return text
    monthly = str(s.get("freq", "")).lower() in ("p1m", "monthly", "m")

    def again(m):
        if m.group(3) != first:
            return m.group(0)
        if m.group(2):      # "the lowest November since 2017"
            return f"{m.group(1)}{m.group(2)} from {first} to {last}"
        return f"{m.group(1)} of any {'month' if monthly else 'year'} from {first} to {last}"
    out = _SINCE_RANK.sub(again, text)
    if out != text:
        log(f"    {where}: a rank said since {first}, the first year the series holds, is said from {first} to {last}")
    return out


def high_inside_year(text, s, log, where):
    """Chain 930 (C110, C86 in code; both readers of LNG try 5 of chain 930: March 2026's 573,089 MMcf, the highest month
    the chart draws, never named as such while the title called September a high): when a monthly series' highest value
    falls in its last twelve months and the Fact does not name that month, a sentence names it, against the span drawn."""
    if str(s.get("freq", "")).lower() not in ("p1m", "monthly", "m"):
        return text
    pts = [p for p in s.get("points") or [] if p[1] is not None]
    if len(pts) < 13:
        return text
    top = max(float(p[1]) for p in pts)
    hi = next(p for p in pts if float(p[1]) == top)
    if hi not in pts[-12:] or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(hi[0])[:10]):
        return text
    month = day_words(str(hi[0])[:10]).split(" ", 1)[-1]
    if month in text:
        return text
    first, last = (day_words(str(p[0])[:10]).split(" ", 1)[-1] for p in (pts[0], pts[-1]))
    unit = clean(s.get("unit") or "")
    # chain 975 (curtailment rehearsal: "1361345.63 MWh", "15.81 pct"): as the Fact writes its figures
    val = f"{top:,.0f}" if abs(top) >= 100 or top.is_integer() else f"{top:,.1f}" if abs(top) >= 10 or unit.lower() in ("pct", "percent", "%") else plain_num(round(top, 3))
    unit = {"pct": "percent"}.get(unit, unit).replace("_", " ")
    log(f"    {where}: the series' highest month, {month}, is in the last twelve and the Fact does not name it; a sentence names it")
    return f"{text} {month}, at {val}{' ' + unit if unit else ''}, was the highest of any month from {first} to {last}.".strip()


_VERB = re.compile(r"\b(?:is|are|was|were|has|have|had|rose|fell|slipped|eased|stands?|stood|grew|climbed|dropped|jumped|declined|edged|came|sells?|sold|trades?|traded|remains?|"
                   r"stays?|stayed|ran|hit|reached|slid|sank|dipped|increased|decreased|costs?|averaged|moved|held|keeps?|kept)\b")


def turns(title):
    """Does a title say which way its series moves, or how it stands against another time? A level ("again brings in more crude than it
    sends out", crude try 5; "puts most of its curtailed solar down to ...") has no direction another span could turn."""
    said = _PUT_DOWN.sub("names", title)
    return bool(_UP.search(said) or _DOWN.search(said) or re.search(r"\b(?:above|below|higher|lower|larger|smaller|wider|narrower|more|less|fewer|half)\b[^,;]*\b(?:years?|months?|earlier|before|last|ago|level)\b", said))


def longer_run(title, way, span):
    """Chain 975 (both readers of crude try 4, on "slipped below a year earlier after a spring record, though higher over January to
    September": "after three of the four titles a partner cannot say which way the thing is moving"): a title says one thing. Where the
    latest month or week runs against the longer run, the longer run is the title, and the Fact gives both. None when the title's
    subject cannot be told from its words."""
    m = _VERB.search(title)
    subject = title[:m.start()].strip(" ,") if m else ""
    if len(subject.split()) < 2 or re.search(r"\b(?:in|after|since|than|though|while|as)$|,|\b20\d\d\b", subject):
        return None
    return f"{subject} {'rose' if way == 'higher' else 'fell'} over {span} from a year before"


def nearly_all(title, s, log, where):
    """Chain 975 (reader b of curtailment try 6: "CAISO puts nearly all its curtailed solar down to local congestion", true of July to
    November and not of January's 47.7%): "nearly all" stands over a monthly share only when every month of the latest year holds it."""
    m = re.search(r"\b(?:nearly|almost|virtually) all(?: of)?\b", title or "")
    pts = [p for p in (s or {}).get("points") or [] if p[1] is not None]
    if not m or not pts or clean(s.get("unit") or "").lower() not in ("pct", "percent", "%", "ratio") or str(s.get("freq", "")).lower() not in ("p1m", "monthly", "m"):
        return title
    big = 1 if clean(s["unit"]).lower() == "ratio" else 100
    year = [100 * float(p[1]) / big for p in pts if str(p[0])[:4] == str(pts[-1][0])[:4]]
    if min(year) >= 85:
        return title
    word = "most of" if sum(year) / len(year) > 50 else "much of"
    new = title[:m.start()] + (word[:1].upper() + word[1:] if m.start() == 0 else word) + title[m.end():]
    log(f"    {where}: {m.group(0)!r} of a share that stood at {min(year):.1f}% in one month of the latest year; written: {new!r}")
    return new


def quarter_so_far(title, fact, s, log, where):
    """Chain 975 (both renewable gas readers of try 4: "The D3 credit's price is below its level of a year before", one week of
    November against one, while the thirteen weeks to it stood 13% above those of the year before): a weekly series whose last
    thirteen weeks run the other way from its latest week, each against the year before, says both."""
    pts = [(dt.date.fromisoformat(str(p[0])[:10]), float(p[1])) for p in s.get("points") or [] if p[1] is not None and re.fullmatch(r"\d{4}-\d{2}-\d{2}.*", str(p[0]))]
    if len(pts) < 66:
        return title, fact
    last = pts[-1][0]
    span = lambda end: [v for d, v in pts if end - dt.timedelta(days=88) <= d <= end + dt.timedelta(days=3)]      # noqa: E731
    this, then = [v for d, v in pts if last - dt.timedelta(days=88) <= d <= last], span(last - dt.timedelta(days=364))
    near = [v for d, v in pts if abs((d - (last - dt.timedelta(days=364))).days) <= 3]
    if len(this) < 11 or len(then) < 11 or not near or min(near[-1], sum(then)) <= 0:
        return title, fact
    a, b = sum(this) / len(this), sum(then) / len(then)
    week, quarter = pts[-1][1] / near[-1] - 1, a / b - 1
    if week * quarter >= 0 or abs(week) < 0.01 or abs(quarter) < 0.01 or re.search(r"\bthirteen weeks\b", fact):
        return title, fact
    way, num = "higher" if quarter > 0 else "lower", lambda v: f"{v:,.0f}" if v >= 100 else f"{v:,.2f}"
    if not turns(title):
        return title, fact.rstrip() + f" The average of the thirteen weeks to {last.day} {MONTHS[last.month - 1]} {last.year} was {num(a)}, {abs(quarter) * 100:,.0f}% {way} than the {num(b)} of the same weeks a year before."
    log(f"    {where}: the latest week and the thirteen weeks to it run opposite ways ({week:+.0%}, {quarter:+.0%}); both are told")
    return (longer_run(title, way, "the last thirteen weeks") or f"{title.rstrip('.')}, though {way} over the last thirteen weeks",
            fact.rstrip() + f" The average of the thirteen weeks to {last.day} {MONTHS[last.month - 1]} {last.year} was {num(a)}, {abs(quarter) * 100:,.0f}% {way} than the {num(b)} of the same weeks a year before.")


def credits_made(text, s):
    """Chain 975 (both renewable gas readers of try 4: "The United States generated 1,268,669,745 RINs", a count that takes in the
    credits importers and foreign makers generate, above the report's own US-made count)."""
    if "epa_rfs_rins_monthly" not in str(s.get("id")):
        return text
    text = re.sub(r"\b(?:The United States|The US|US (?:producers|makers|plants|companies)|Producers in the United States) (generated|made)\b", r"Makers and importers \1", text or "")
    return re.sub(r"(?<=[a-z] )(?:the United States|the US|US (?:producers|makers|plants|companies)) (generated|made)\b", r"makers and importers \1", text)


def last_quarter(title, fact, s, log, where):
    """Chain 975 (both home solar readers of try 4: "Homes added about half as much solar capacity as a year before", one preliminary month
    of 161.5 MW against 305.5, while the quarter it closes was 20% down and the trade's own count 24%): an amount added or made "in the
    month" whose last month moved 15 points more than the three months to it, the same way, is told by the three months."""
    pts = {str(p[0])[:7]: float(p[1]) for p in s.get("points") or [] if p[1] is not None and re.match(r"\d{4}-\d{2}", str(p[0]))}
    label = clean(s.get("title") or "")
    if len(pts) < 15 or str(s.get("freq", "")).lower() not in ("p1m", "monthly", "m") or not re.search(r"\bin the month\b", label):
        return title, fact
    y, m = int(max(pts)[:4]), int(max(pts)[5:7])
    this, then = [pts.get(f"{y}-{i:02d}") for i in range(m - 2, m + 1)], [pts.get(f"{y - 1}-{i:02d}") for i in range(m - 2, m + 1)]
    if m < 3 or None in this or None in then or min(then) <= 0:
        return title, fact
    month, three = this[-1] / then[-1] - 1, sum(this) / sum(then) - 1
    if month * three <= 0 or abs(month) - abs(three) < 0.15 or abs(three) < 0.03:
        return title, fact
    span, way = f"{MONTHS[m - 3]} to {MONTHS[m - 1]}", "above" if three > 0 else "below"
    fact = f"{fact.rstrip()} Over {span} together it stood {abs(three) * 100:,.0f}% {way} the same months of {y - 1}."
    if turns(title) or re.search(r"\b(?:half|third|quarter|twice|double)\b", title):
        name = re.sub(r"\s*\([^)]*\)|,? (?:net|by month)\b", "", label)
        name = re.sub(r"\bin the month\b", f"in {span}", name).strip(" ,")
        log(f"    {where}: {MONTHS[m - 1]} moved {month:+.0%} and the three months to it {three:+.0%}; the title is told by the three months")
        title = f"{name[:1].upper() + name[1:]} was {abs(three) * 100:,.0f}% {way} a year before"
    return title, fact


def year_so_far(title, fact, s, log, where):
    """Chain 975 (both curtailment readers: "the share curtailed fell from a year before", October alone, above ten months
    that rose): a monthly series whose year so far runs the other way from its latest month says both, in the title and
    the Fact."""
    if str(s.get("freq", "")).lower() in ("p1w", "weekly", "w", "p7d"):
        return quarter_so_far(title, fact, s, log, where)
    # chain 975 (reader b of home solar try 3: "Far less home solar capacity was added than a year before", one month down 47% in a
    # year 3% down, which the Fact alone said): a title on one month gives the year's own size when that is a third of it or less
    title, fact = last_quarter(title, fact, s, log, where)
    told = re.search(r"\bOver ([A-Z][a-z]+ to [A-Z][a-z]+), (?:the average of )?(\d{4}) stands (?:(\d+)% (above|below)|(level with)) ", fact or "")
    held_ = [(str(p[0])[:7], float(p[1])) for p in s.get("points") or [] if p[1] is not None]
    before = dict(held_).get(f"{int(held_[-1][0][:4]) - 1}{held_[-1][0][4:]}") if held_ and re.match(r"\d{4}-", held_[-1][0]) else None
    if told and before and not re.search(r"\bthough\b|\bso far\b|\byear to date\b", title):
        month_, year_ = 100 * abs(held_[-1][1] / before - 1), float(told.group(3) or 0)
        if month_ - year_ >= 15 and year_ <= month_ / 3:
            log(f"    {where}: the latest month moved {month_:.0f}% and the year so far {year_:.0f}%; the title says both")
            tail = "level with the year before" if told.group(5) or not year_ else f"only {told.group(3)}% {'higher' if told.group(4) == 'above' else 'lower'}"
            title = f"{title.rstrip('.')}, though {told.group(1)} was {tail}"
    if str(s.get("freq", "")).lower() not in ("p1m", "monthly", "m"):
        return title, fact
    pts = {str(p[0])[:7]: float(p[1]) for p in s.get("points") or [] if p[1] is not None}
    if not pts:
        return title, fact
    y, m = int(max(pts)[:4]), int(max(pts)[5:7])
    this = [pts.get(f"{y}-{i:02d}") for i in range(1, m + 1)]
    then = [pts.get(f"{y - 1}-{i:02d}") for i in range(1, m + 1)]
    if m < 3 or None in this or None in then or not sum(then) or not then[-1]:
        return title, fact
    month, year = this[-1] / then[-1] - 1, sum(this) / sum(then) - 1
    if month * year >= 0 or abs(month) < 0.01 or abs(year) < 0.01 or re.search(r"\bso far\b|\bJanuary to\b", title):
        return title, fact
    way = "higher" if year > 0 else "lower"
    span = f"January to {MONTHS[m - 1]}"
    pct = clean(s["unit"]).lower() in ("pct", "percent", "%", "ratio")
    if pct:
        # chain 975 (the writer of curtailment try 5: "84.3%, against 90.3%", the months' shares averaged as if a month of 21,446 MWh
        # weighed as much as one of 1,361,346; the year's own share fell from 83.8 to 82.7): shares are counted, never averaged
        n_ = sum((a - b) * year > 0 for a, b in zip(this, then))
        if n_ <= m / 2 or re.search(r"\bof the (?:\w+ )?months\b", fact):
            return title, fact
        fact = f"{fact.rstrip()} In {n_} of the {m} months from {span} {y} it stood {way} than in the same month of {y - 1}."
        log(f"    {where}: the latest month and most of the year so far run opposite ways; the months are counted, their shares not averaged")
        if not turns(title):
            return title, fact      # (curtailment try 6: "puts nearly all ... down to local congestion, though lower in 6 of ...": a level, no direction to turn)
        return f"{title.rstrip('.')}, though {way} in {n_} of the year's {m} months", fact
    if not re.search(r"\bJanuary to\b", fact):
        fact = fact.rstrip() + f" Over {span} {y} it was {abs(year) * 100:,.0f}% {way} than in the same months of {y - 1}."
    log(f"    {where}: {MONTHS[m - 1]} and the year so far run opposite ways ({month:+.0%}, {year:+.0%}); both are told")
    # (crude try 5: "have fallen back from their May high", true of the months drawn, turned into "rose over January to September")
    top_ = re.search(r"\bfrom (?:its|their|an?|the) (?:\w+ )?(" + "|".join(MONTHS) + r") (?:high|peak|record)\b", title)
    if not turns(title) or (top_ and max(pts, key=pts.get)[5:7] == f"{MONTHS.index(top_.group(1)) + 1:02d}"):
        return title, fact
    return longer_run(title, way, span) or f"{title.rstrip('.')}, though {way} over {span}", fact


def title_of_a_moment(title, s):
    """Does a title tell a turn its series shows, by the month it names: "peaked in May 2026, then fell below a year earlier", "fell below
    zero for one week in April 2026"? (The writer of crude try 6: both written over with the last thirteen weeks and the year so far.)"""
    pts = [(str(p[0])[:10], float(p[1])) for p in s.get("points") or [] if p[1] is not None]
    m = re.search(r"\bin (" + "|".join(MONTHS) + r") (20\d\d)\b", title or "")
    if not m or len(pts) < 14:
        return False
    key = f"{m.group(2)}-{MONTHS.index(m.group(1)) + 1:02d}"
    there = [v for d, v in pts if d.startswith(key)]
    if not there:
        return False
    if re.search(r"\bbelow zero\b[^,;]*\bin " + m.group(1), title):
        one_week = re.search(r"\b(?:for|in) (?:one|a single) week\b", title)
        return min(there) < 0 and (not one_week or sum(1 for _, v in pts if v < 0) == 1) and not re.search(r"\bthen\b", title)
    if re.search(r"\bpeaked in " + m.group(1), title):
        since = [v for d, v in pts if d >= f"{int(key[:4]) - 2}{key[4:]}"]
        last, ago = pts[-1], next((v for d, v in pts if d == f"{int(pts[-1][0][:4]) - 1}{pts[-1][0][4:]}"), None)
        rest = title[m.end():]
        if max(there) < max(since) or last[1] >= max(there) or re.search(r"\d", rest):
            return False
        if re.search(r"\bbelow (?:a|the) year (?:earlier|before)\b", rest):
            return ago is not None and last[1] < ago
        return bool(re.fullmatch(r",?(?: and| then| and then)? (?:fell|have fallen|has fallen|came) (?:back|since)\.?", rest)) or not rest.strip(" .")
    return False


def title_direction(title, s, log=None, where=""):
    """Chain 825 (session 15201; the verdicts of rounds 5 and 6 flagged titles that say rising over figures that fell, and
    run b8277f's "ticks up" stood over a series read again at 94 and 94): a drawn trend's title that says its subject
    rises when the series' latest value is not above the value a year earlier (or falls when it is not below) is written
    again in code from the series: what it counts, and whether it rose, fell or held."""
    pts = [p for p in s.get("points") or [] if p[1] is not None]
    if len(pts) < 2:
        return title
    last = pts[-1]
    ago = str(last[0])
    ago = f"{int(ago[:4]) - 1}{ago[4:]}" if ago[:4].isdigit() else ""
    prev = next((p for p in pts if str(p[0]) == ago), pts[-2])
    annual_ = str(s.get("freq", "")).lower() in ("p1y", "annual", "a", "yearly")
    # chain 905 (both readers of storage try 1: "rose in August 2026" over a Fact of a 57% fall since January): a monthly
    # series with no value a year before its latest is read from its first value, and a title written again says so
    from_first = (str(s.get("freq", "")).lower() in ("p1m", "monthly", "m") and not any(str(p[0]) == ago for p in pts))
    if from_first:
        prev = pts[0]
    if not annual_ and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(last[0])[:10]) and str(last[0])[8:10] != "01":
        # chain 825 (a reader of run fec0ae: "the title says approvals fell; the series rose 30% over the year"): a series
        # of reports' days is read over the year to its latest report, against the report a year or more before (else
        # its first), not against the report before it
        cut = (dt.date.fromisoformat(str(last[0])[:10]) - dt.timedelta(days=330)).isoformat()
        prev = next((p for p in reversed(pts) if str(p[0])[:10] <= cut), pts[0])
    # chain 905 (time to connect run 5b0781: "Median request-to-operation time for new power plants rose over the decade",
    # 38 months in 2015 and 61 in 2025, written again as "fell in 2025" for the year's 63 to 61): a title that names its
    # span (over the decade, over ten or five years, since a year) is read over that span
    span_ = re.search(r"\bover (?:the )?(?:past |last )?(decade|ten years|five years)\b|\bsince ((?:19|20)\d\d)\b", title)
    if span_ and annual_ and str(last[0])[:4].isdigit():
        y0 = int(span_.group(2)) if span_.group(2) else int(str(last[0])[:4]) - (5 if span_.group(1) == "five years" else 10)
        prev = next((p for p in pts if str(p[0])[:4] == str(y0)), prev)
    # chain 975 (crude try 1: "net imports dipped below zero in April 2026, then rose", true of the weeks drawn, written again
    # as "fell in the report of 11 December 2026"): a title that says what came after a month it names is read from there
    then_ = re.search(r"\bin (" + "|".join(MONTHS) + r") (20\d\d)\b.*\b(?:then|since)\b(.*)", title)
    if then_:
        key_ = f"{then_.group(2)}-{MONTHS.index(then_.group(1)) + 1:02d}"
        there = [p for p in pts[:-1] if str(p[0])[:7] == key_]
        if there:
            falls = bool(re.search(r"\b(?:fell|fallen|dropped|declined|eased|down)\b", then_.group(3)))
            prev = (max if falls else min)(there, key=lambda p: float(p[1]))
    d = float(last[1]) - float(prev[1])
    # (curtailment try 6: "puts nearly all its curtailed solar down to local congestion" read as a fall)
    plain_ = _PUT_DOWN.sub("names", title)
    up, down = bool(_UP.search(plain_)), bool(_DOWN.search(plain_))
    flat = abs(d) <= 1e-9 * max(1.0, abs(float(prev[1])))
    # chain 825 (both verdicts on run 1a6cba): "Uprates have added to the licensed capacity" over the fleet's capacity
    # (whose rise was two new reactors), "stays at the top of all power sources" over a nuclear series alone. A title
    # that gives a cause or a comparison its series cannot show is written again from the series, as a wrong direction is
    reach = _REACH.search(title)
    # chain 845 (both readers of datacenter try 4: "Texas power plants connect faster than the California ones" over a
    # series of Texas alone): a comparison with a place the series' own title does not name is one it cannot show
    other = re.search(r"\bthan (?:in |the |those (?:in|of) )?([A-Z][A-Za-z]{3,})", title)
    if not reach and other and other.group(1) not in MONTHS and other.group(1).lower() not in clean(s.get("title", "")).lower():      # (home solar try 4: "in September than April")
        reach = other
    # chain 905 (both readers of storage try 1: "Ancillary services make up a smaller share of battery revenue" over the
    # level of ancillary revenue per MW): a share or a proportion is claimed only over a series that is one
    share = re.search(r"\b(?:share|proportion|percentage|fraction|portion) of\b|\bshare\b", title, re.I)
    if reach and s.get("whole") and re.match(r"(?:than|of) (?:all|every)", reach.group(0), re.I):      # chain 975: the whole is held beside it
        reach = None
    if (not reach and share and not s.get("whole") and str(s.get("unit") or "").lower() not in ("percent", "ratio", "%", "share")
            and not re.search(r"share|percent|proportion", clean(s.get("title", "")), re.I)):
        reach = share
    # chain 905 (storage run cd5f81: "Battery revenue per kW has fallen from its 2023 level" over a series of 2026 alone):
    # a year before the series' first value is a comparison the series cannot show
    first_y = str(pts[0][0])[:4]
    early = next((m for m in re.finditer(r"\b(?:19|20)\d\d\b", title) if first_y.isdigit() and int(m.group(0)) < int(first_y)), None)
    if not reach and early:
        reach = early
    # (home solar try 5: "Homes added by companies that file as solar owners", over the count of just those homes)
    if reach and reach.group(0).lower() == "added by" and re.search(r"\bowned by a company\b", clean(s.get("title", ""))) and re.match(r"\s+compan", title[reach.end():]):
        reach = None
    # datacenter run 41dc6a: "Approved large loads in ERCOT draw less than their approvals" over a series of the loads'
    # peaks alone: a comparison with a second quantity of the same things (their approvals, its capacity, its target) is
    # one a single series cannot show
    second = re.search(r"\b(?:less|more|fewer|lower|higher|smaller|larger|below|above|short of|behind|ahead of) (?:than )?(?:their|its) (?:own )?([a-z]{4,})", title)
    if not reach and second and second.group(1) not in clean(s.get("title", "")).lower() and second.group(1) not in ("peak", "high", "highest", "level", "value", "record"):
        reach = second
    # and "slightly below its longest", "below their earlier high" (time to connect and queue try 4): the series holds a higher value
    if reach and re.search(r"\bbelow (?:its|their) (?:own |earlier |recent |former )?(?:high|highs|highest|peak|longest|largest|record|most|levels?)\b", title) and max(float(p[1]) for p in pts) > float(last[1]) and (
            "recent" not in reach.group(0) or max(float(p[1]) for p in pts[-6:]) > float(last[1])):
        reach = None
    if reach and re.search(r"\bbelow its recent (?:high|peak)\b", title) and max(float(p[1]) for p in pts[-6:]) > float(last[1]):
        reach = None      # chain 975 (geothermal try 0): the series does show a recent value above its latest
    # (geothermal try 4: "jumped in 2025 after years near zero", over four years of less than a quarter of the latest)
    if reach and reach.group(0).lower() == "after years" and re.match(r" (?:near zero|of (?:little|almost none|very little)|low\b)", title[reach.end():]) and len(pts) > 4 and all(float(p[1]) < 0.25 * float(last[1]) for p in pts[-5:-1]):
        reach = None
    if reach and log:
        log(f"    {where}: the title claims {reach.group(0)!r}, which its series cannot show")
    # chain 845 (both readers of nuclear try 5: "remains high" stood over the two lowest values of the eleven drawn): a
    # title that says high or strong over a latest value among the two lowest of five or more is written from the series
    vals_ = sorted(float(p[1]) for p in pts)
    low_rank = vals_.index(float(last[1])) if len(vals_) >= 5 else 9
    high_claim = bool(_HIGH.search(title)) and low_rank <= 1
    # the same readers: two titles said "did not change in 2025" and one hid that the count has stood still since 2021
    run_from = last
    for p in reversed(pts[:-1]):
        if abs(float(p[1]) - float(last[1])) > 1e-9 * max(1.0, abs(float(last[1]))):
            break
        run_from = p
    long_flat = flat and str(run_from[0])[:4].isdigit() and str(last[0])[:4].isdigit() and int(str(last[0])[:4]) - int(str(run_from[0])[:4]) >= 3
    said_flat = bool(re.search(r"\bdid not change in \d{4}$", title))
    # chain 905 (time-to-connect run f622a6: "Capacity requested in ERCOT's queue each year is tracked"): a title that
    # says only that its series exists says nothing a reader can check; it is written from the series
    vague = not up and not down and bool(re.search(r"\b(?:is|are) (?:tracked|measured|recorded|counted|reported|monitored)\b|\byear by year$|\bvaried\b", title))
    if vague and log:
        log(f"    {where}: the title says no direction ({title!r})")
    # chain 905 (time to connect run 93ed5c: "has risen sharply year after year" over agreements that fell in 2022): a
    # title that says every year, over a series that moved the other way in one of its last six years, loses those words
    every = re.search(r",?\s*(?:year after year|every year|each year since \d{4}|in each of the last \w+ years|for \w+ consecutive years|without a break)\b", title)
    if every and (up or down):
        last6 = [float(p[1]) for p in pts[-7:]]
        # chain 975 (the writer of uranium try 6: "has risen each year since 2020", true of every year after 2020, cut for 2020's own fall)
        from_ = re.search(r"since (\d{4})", every.group(0))
        if from_:
            last6 = [float(p[1]) for p in pts if str(p[0])[:4] >= from_.group(1)]
        against = any((b < a) if up else (b > a) for a, b in zip(last6, last6[1:]))
        if against:
            trimmed = (title[:every.start()] + title[every.end():]).strip(" ,")
            if log:
                log(f"    {where}: the title says {every.group(0).strip(' ,')!r} and its series moved the other way in a recent year; written: {trimmed!r}")
            title = trimmed
    # chain 975 (both readers of queue try 6: "A smaller share of each later year's queue capacity reaches operation" over a share that
    # rose in five of the ten years drawn): "each later year's" is kept only over a series that never moved the other way
    later_ = re.search(r"\b(?:each|every) later year(?:'s)?\b", title)
    if later_:
        v_ = [float(p[1]) for p in pts]
        if any(b > a for a, b in zip(v_, v_[1:])) and any(b < a for a, b in zip(v_, v_[1:])):
            new_ = title[:later_.start()] + ("the latest year's" if later_.group(0).endswith("'s") else "the latest year") + title[later_.end():]
            if log:
                log(f"    {where}: the title says {later_.group(0)!r} and its series moved both ways; written: {new_!r}")
            title = new_
    # chain 905 (both readers of LNG try 1): "rose in September 2026" on a monthly series is read against August
    _mon = str(s.get("freq", "")).lower() in ("p1m", "monthly", "m")
    mom_against = (_mon and len(pts) >= 2 and bool(re.search(r"\bin (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4}\b", title))
                   and ((up and not down and float(last[1]) < float(pts[-2][1])) or (down and not up and float(last[1]) > float(pts[-2][1]))))
    if mom_against and log:
        log(f"    {where}: the title's month moved the other way from the month before ({plain_num(pts[-2][1])} to {plain_num(last[1])})")
    if not vague and not reach and not high_claim and not mom_against and not (long_flat and said_flat) and not ((up and not down and d <= 0) or (down and not up and d >= 0)):
        return title
    what = clean(s.get("title", ""))
    what = re.sub(r",\s*(?:United States|US|U\.S\.)(?:,.*)?$", "", what).strip()
    # chain 975 (geothermal try 0: "Geothermal rose in 2025", the title of EIA's generation series being a fuel's name and,
    # in brackets, what is measured): the measure is the title's subject
    fuel_ = re.fullmatch(r"([a-z][a-z ]+?)\s*\((US net generation), [^)]*\)", what, re.I)
    what = f"{fuel_.group(2)} from {fuel_.group(1).lower()}" if fuel_ else what
    what = re.sub(r"\s*\([^)]*\)$", "", what).strip()      # chain 825: the unit is the chart's, not the title's
    # chain 975 (time to connect try 4: "Median months ..., generation projects (power plants, not loads) that began operating fell in
    # 2025", cut at the comma inside its brackets)
    what = re.sub(r"\s*\([^()]*,[^()]*\)", "", what).strip()
    # chain 975 (uranium and pellets try 0: "... bought by US reactor owners and operators in the year fell in 2025",
    # "Utility wood pellets made in the US in the month was higher"): the title's own month or year stands at its end
    net_ = re.search(r",? added in the (month|year), net$", what)      # "Homes with solar owned by ..., added in the month, net rose"
    what = f"Net {net_.group(1)}ly additions of {what[:1].lower() + what[1:net_.start()]}" if net_ else what
    what = re.sub(r" in the (?:month|year)$|, (?:weekly|monthly|yearly)$", "", what).strip()
    be_ = "were" if re.match(r"(?:[A-Za-z-]+ ){0,4}?(?:pellets|services|exports|imports|projects|requests|deliveries|sales|purchases|prices)\b", what) else "was"
    # chain 845 (a reader of nuclear try 4: "... approved in total held level in 2025" is not an English sentence)
    verb = "did not change" if flat else ("rose" if d > 0 else "fell")
    annual = str(s.get("freq", "")).lower() in ("p1y", "annual", "a", "yearly")
    # chain 905 (storage run e56dba: "... rose in the report of 1 August 2026" over a monthly series): a month is its month
    monthly = str(s.get("freq", "")).lower() in ("p1m", "monthly", "m")
    # chain 905 (both readers of LNG try 1: "LNG export prices rose in September 2026", from 8.01 in August to 7.17, higher
    # only than September 2025): a monthly series read against the same month a year earlier says so
    yoy_ = ""
    if monthly and len(pts) >= 2 and str(prev[0])[:7] != str(pts[-2][0])[:7] and not from_first:
        yoy_ = (f"{be_} higher than a year earlier in" if d > 0 else f"{be_} lower than a year earlier in" if d < 0 else f"{be_} the same as a year earlier in")
    if mom_against and not yoy_:      # a title against its month, read month on month: what the month did
        yoy_ = f"{verb} from {day_words(str(pts[-2][0])[:10]).split(' ', 1)[-1]} to"
    if mom_against and vague is False:      # the writer's subject stays, as for a vague title
        vague = True
    on_day = not annual and not monthly and bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(last[0])[:10]))
    year = (str(last[0])[:4] if annual else day_words(str(last[0])[:10]) if on_day
            else day_words(str(last[0])[:10]).split(" ", 1)[-1] if monthly and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(last[0])[:10]) else str(last[0]))
    if on_day:      # chain 825 (run 53088e: "fell in 19 June 2026"): a report's day is "in the report of", against the one before
        weeks_ = len(pts) >= 3 and (dt.date.fromisoformat(str(last[0])[:10]) - dt.date.fromisoformat(str(pts[-2][0])[:10])).days <= 8
        new = f"{what[:1].upper() + what[1:]} {verb} {'from a year before' if weeks_ else f'in the report of {year}'}" if what else title
    elif from_first and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(pts[0][0])[:10]):      # chain 905: read from the series' first month
        new = (f"{what[:1].upper() + what[1:]} {verb} from {day_words(str(pts[0][0])[:10]).split(' ', 1)[-1]} to {year}"
               if what else title)
    elif long_flat and annual:
        new = f"{what[:1].upper() + what[1:]} did not change from {str(run_from[0])[:4]} to {year}" if what else title
    else:
        new = f"{what[:1].upper() + what[1:]} {verb} in {year}" if what else title
        if yoy_ and what:
            new = f"{what[:1].upper() + what[1:]} {yoy_} {year}"
            # chain 975 (crude try 2: "exported to Japan was higher than a year earlier", 65% under its May 2026 high, and the
            # Netherlands' the same): a rise on the year well under a high of the last twelve months says both
            top_ = max(pts[-12:], key=lambda p: float(p[1]))
            if d > 0 and float(top_[1]) > 0 and float(last[1]) <= 0.75 * float(top_[1]) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(top_[0])[:10]):
                new += f", {round((1 - float(last[1]) / float(top_[1])) * 100)}% below {day_words(str(top_[0])[:10]).split(' ', 1)[-1]}"
        if high_claim and what and annual:
            # chain 930 (C91, both readers of time to connect try 5 of chain 930: "the highest since 2004", the first year
            # drawn, read as if 2004 stood higher): a rank is said against the years it is drawn from
            new += f", {'its lowest' if low_rank == 0 else 'its second lowest'} of any year from {str(pts[0][0])[:4]} to {year}"
    if vague and not reach and not high_claim:
        # the writer's own subject stays; what it did and when is said in place of "is tracked"
        subject = re.sub(r"\s+(?:(?:is|are) (?:tracked|measured|recorded|counted|reported|monitored)\b.*|year by year|varied\b.*|(?:rose|fell|grew|declined|increased|decreased|climbed|dropped)\b.*)$", "", title).strip(" ,")
        if yoy_ and re.search(r"(?<!s)s$", subject.split()[-1] if subject.split() else ""):      # "prices were", not "prices was"
            yoy_ = yoy_.replace("was ", "were ", 1)
        if len(subject) >= 12:
            new = f"{subject} {yoy_ + ' ' if yoy_ and not from_first else verb + ' '}{'from ' + day_words(str(pts[0][0])[:10]).split(' ', 1)[-1] + ' to ' if from_first and re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', str(pts[0][0])[:10]) else ('' if yoy_ else 'in ')}{year}"
    if log and new != title:
        said = "high" if high_claim else "no change in the year" if (long_flat and said_flat) else "no direction" if vague else "a rise" if up else "a fall"
        log(f"    {where}: the title says {said} and the series' latest change is {plain_num(round(d, 3))}; written again: {new!r}")
    return new


def states_latest(text, s):
    """Does the text state the series' latest value (at any rounding the text chose)? A drawn trend's Fact must: a
    Fact with only a passage's figure under a chart of something else leaves the chart without its number."""
    pts = [p for p in s["points"] if p[1] is not None]
    if not pts:
        return True
    v = float(pts[-1][1])
    for m, scale in re.findall(r"(?<![\w.])(\d[\d,]*(?:\.\d+)?)( million| billion)?", text or ""):
        d = len(m.split(".")[1]) if "." in m else 0
        try:
            if abs(float(m.replace(",", "")) - v) <= 0.5 * 10 ** (-d) + 1e-9:
                return True
            # chain 975 (renewable diesel try 4): "725 million" of a series that counts credits one by one
            if scale and v >= 1e6 and abs(float(m.replace(",", "")) - v / (1e6 if "m" in scale[:2] else 1e9)) <= 0.5 * 10 ** (-d) + 1e-9:
                return True
        except ValueError:
            continue
    return False


def month_written(text, y, mo):
    """Does a text write a day or the month of YYYY-MM: "September 2026", "Sept. 2026", "August 14, 2026", "14 August
    2026", "2026-08-14"?"""
    name = tb.MONTHS[int(mo) - 1][:3]
    return bool(re.search(rf"\b{name}[a-z]*\.?,?\s+(?:\d{{1,2}}(?:st|nd|rd|th)?,?\s+)?{y}\b|\b\d{{1,2}}(?:st|nd|rd|th)?\s+{name}[a-z]*\.?,?\s+{y}\b|\b{y}-{mo}(?:-\d\d)?\b",
                          text or ""))


def page_dates(r, ids):
    """The days the cited pages carry themselves: a day in a page's address (/2026/07/27/, a release numbered
    20260727...) and the age the search gave for the page ("132 days ago"), counted back from the day it was read."""
    out = set()
    by_id = {s["id"]: s for s in r.sources.values()}
    for i in ids or []:
        s = by_id.get(i)
        if not s:
            continue
        for m in re.finditer(r"/(20\d\d)[/-](0[1-9]|1[0-2])[/-](0[1-9]|[12]\d|3[01])(?!\d)|/(20\d\d)(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{4,}/|/(20\d\d)(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])/", s.get("url") or ""):
            g = [x for x in m.groups() if x]
            out.add("-".join(g[:3]))
        m = re.fullmatch(r"(\d+) days? ago", (s.get("page_age") or "").strip())
        if m and s.get("retrieved"):
            try:
                out.add((dt.date.fromisoformat(str(s["retrieved"])[:10]) - dt.timedelta(days=int(m.group(1)))).isoformat())
            except ValueError:
                pass
        # chain 875 (datacenter try 6: VoltaGrid's raise lost its Capital row, "no cited source dates it", while its page
        # as the stage read it carries "May 12, 2026" under the headline): the dateline of the page the stage read whole
        day = ev.dateline(_STAGE_PAGES.get(s.get("url") or "", ""))
        if day:
            out.add(day)
    return out


_STAGE_PAGES = {}      # chain 875: {url: text} of the pages the events stage read for this run's store (events.load_pages)


def own_days(r, ids):
    """Chain 875: the days the cited pages carry themselves (page_dates), with a page's own day where the run holds it as
    a day (the dateline the events stage read on the fetched page)."""
    by_id = {s["id"]: s for s in r.sources.values()}
    out = set(page_dates(r, ids))
    for i in ids or []:
        age = str((by_id.get(i) or {}).get("page_age") or "").strip()
        if re.fullmatch(r"\d{4}-\d\d-\d\d", age):
            out.add(age)
    return sorted(out)


def date_elsewhere(r, date, ids, log, where, figure="", text=""):
    """The month of a date its own sources do not write, from another source of the run: a passage that writes the month
    and holds the row's own figure ("In September 2026 the DOE closed a loan of up to $1.9 billion"), or, for an event
    with no figure, at least two of the event's own names (BWRX-300, Clinch). Returns (YYYY-MM, source id) or ("", "")."""
    m = re.fullmatch(r"(\d{4})-(\d{2})(?:-\d{2})?", iso_of(date))
    if not m:
        return "", ""
    y, mo = m.groups()
    names = {w for w in re.findall(r"\b[A-Z][A-Za-z0-9&-]{2,}\b", text or "")} - {
        "The", "NRC", "DOE", "United", "States", "Department", "Energy", "Nuclear", "Power", "Commission", "Regulatory", "USD", "Unit", "Plant",
        "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"}
    fig = figure.rstrip(".,")
    first = next((w for w in re.findall(r"\b[A-Z][A-Za-z0-9&-]{2,}\b", text or "") if w in names), "")      # chain 875: the event's actor
    for s in r.sources.values():
        if s["id"] in (ids or []):
            continue
        for passage in s["cited"]:
            if not month_written(passage, y, mo):
                continue
            tied = (fig and re.search(rf"(?<![\d.,]){re.escape(fig)}(?![\d,]|\.\d)", passage)) or (not fig and sum(1 for w in names if re.search(rf"\b{re.escape(w)}\b", passage)) >= 2)
            if tied and fig and first and not re.search(rf"\b{re.escape(first)}\b", passage):
                # chain 875 (datacenter try 6: VoltaGrid's "USD 1 billion" of May 2026 was dated by ERCOT's monthly
                # report, which names no party of it): a figure ties a passage only beside the first of the event's names, its actor
                # ("Technology", of Propell Energy Technology, was the name the monthly report held)
                tied = None
            if tied:
                log(f"    {where}: its month ({y}-{mo}) stands in {s['id']}, added to its sources: {passage[:90]!r}")
                return f"{y}-{mo}", s["id"]
    return "", ""


def date_as_sourced(r, date, ids):
    """A date (YYYY, YYYY-MM or YYYY-MM-DD) at the precision a cited passage writes it: the day when a passage gives the
    day, else the month and year, else the year alone, else "" (session 14500: a model's "2024-09-01" for a source's
    "September 2024" was then failed by the number check for its 01, and the cell read "not confirmed"). A date the
    model wrote in words ("14 October 2026") is read the same way."""
    m = re.fullmatch(r"(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?", iso_of(date))
    if not m:
        return ""
    y, mo, d = m.groups()
    pool = tb._norm(" ".join(r.texts_of(ids)))
    if mo and d and any(tb._norm(f) in pool for f in tb.date_forms(f"{y}-{mo}-{d}")[:6]):
        return f"{y}-{mo}-{d}"
    # chain 875 (fuel loading at Palisades "on 30 August", written so on a page of 17 September 2026, was left out of
    # try 7's list as dated by its year alone): a day and month with no year, on a page of that year up to 180 days later
    if mo and d and ev.day_without_year(y, mo, d, r.texts_of(ids), own_days(r, ids)):
        return f"{y}-{mo}-{d}"
    if mo and 1 <= int(mo) <= 12 and any(tb._norm(f) in pool for f in tb.date_forms(f"{y}-{mo}")):
        return f"{y}-{mo}"
    # session 14500 (the run written from kept research): "August 14, 2026" in a passage writes August 2026, and so does
    # the day the cited page carries itself (a release of 27 July 2026 for a round the model dated 2026-07-27)
    if mo and 1 <= int(mo) <= 12 and (month_written(" ".join(r.texts_of(ids)), y, mo) or any(p.startswith(f"{y}-{mo}") for p in page_dates(r, ids))):
        return f"{y}-{mo}"
    return y if y in pool else ""


def month_in_passages(r, y):
    """Chain 875: does a passage of an offered event's own pages write its month and year (y["date"], YYYY-MM) in words?
    The day a page carries as its own date does not count: a page can tell of an event months after it."""
    m = re.fullmatch(r"(\d{4})-(\d{2})", str(y.get("date") or ""))
    if not m or not 1 <= int(m.group(2)) <= 12:
        return False
    text = " ".join(r.texts_of(y.get("ids") or []))
    pool = tb._norm(text)
    return any(tb._norm(f) in pool for f in tb.date_forms(m.group(0))[:3]) or bool(month_written(text, m.group(1), m.group(2)))


_ROW_PLAIN = _GENERAL_WORDS | {"federal", "loan", "loans", "funding", "round", "series", "restart", "cost-shared", "private", "government",
                               "energy", "power", "nuclear", "department", "demonstration", "reactor", "plant", "for", "the"}


def row_already_listed(row, changed):
    """Chain 930 (C72, both readers of geothermal try 4 of chain 930: Fervo Energy's initial public offering of May 2026,
    USD 2.174 billion, the year's largest raise, stood in the Capital table and not among the twelve months, while other
    lines named Fervo for its agreements): a Capital row is already told by a line of the twelve months when that one line
    names the company and what the row is (a word of its kind), or names what the row is for (a proper name of its kind,
    Duane Arnold), or holds the row's amount in the row's month. A line that names the company for another act does not:
    the row is then listed."""
    words = lambda t: re.findall(r"[a-z][a-z0-9-]{3,}", (t or "").lower())
    comp = [w for w in words(row.get("company")) if w not in _ROW_PLAIN]
    kind = [w for w in words(row.get("kind")) if w not in _ROW_PLAIN and w not in comp]
    proper = [w.lower() for w in re.findall(r"\b[A-Z][a-z]{3,}\b", str(row.get("kind") or "")) if w not in _TITLE_GENERIC]
    has = lambda w, t: re.search(rf"\b{re.escape(w)}\b", t)
    fig = re.search(r"\d[\d,]*(?:\.\d+)?", str(row.get("amount") or ""))
    for x in changed:
        t = (x["text"]["text"] or "").lower()
        if comp and any(has(w, t) for w in comp[:3]) and (not kind or any(has(w, t) for w in kind[:4])):
            return True
        if proper and all(has(w, t) for w in proper[:2]):
            return True
        if fig and str(x.get("date") or "")[:7] == str(row.get("date") or "")[:7] and re.search(
                rf"(?<![\d.,]){re.escape(fig.group(0))}(?![\d,]|\.\d)", x["text"]["text"] or ""):
            return True
    return False


_TITLE_AMOUNT = re.compile(r"(?:US\$|\$|USD ?)(\d[\d,]*(?:\.\d+)?) ?(billion|million|bn|mn)\b", re.I)


def amount_from_title(r, x, log):
    """Chain 930 (C95, both readers of LNG try 5 of chain 930: Delfin's amount "not disclosed" while the cited release is
    titled "$5 Billion Final Investment Decision"): a Capital row with no amount takes the one amount in US dollars that the
    title of a cited page naming its company gives; with none, or two different amounts, the row stays as written."""
    if re.search(r"\d", str(x.get("amount") or "")):
        return x
    head = next((w for w in re.findall(r"[A-Za-z][A-Za-z0-9-]{3,}", x.get("company") or "") if w.lower() not in _GENERAL_WORDS), "")
    if not head:
        return x
    found = {}
    for src in r.sources.values():
        title = str(src.get("title") or "")
        if src.get("id") not in (x.get("sources") or []) or not re.search(rf"\b{re.escape(head)}\b", title, re.I):
            continue
        for m in _TITLE_AMOUNT.finditer(title):
            unit = "billion" if m.group(2).lower() in ("billion", "bn") else "million"
            found.setdefault((m.group(1).replace(",", ""), unit), src.get("id"))
    if len(found) != 1:
        return x
    (n, unit), sid = next(iter(found.items()))
    log(f"    capital {x.get('company')}: no amount written, while the title of {sid} gives USD {n} {unit}; the row takes it")
    return dict(x, amount=f"{n} {unit}", currency="USD")


def capital_of_the_year(rounds, players, today, log):
    """Chain 930 (C83, reader b of time to connect try 4 and reader a of RNG try 5 of chain 930: GridUnity's federal
    grant of October 2024 and BerQ RNG's bonds of January 2025 stood in the Capital table, under a lead about the last
    twelve months; reader b of EV try 2: four loans of 2024 and 2025 and no round of the year): the Capital table holds
    the rows of the twelve months. An older row of a company the table of companies names, with no latest round of its
    own, becomes that company's latest round (a private company's, in the notes' words); otherwise it is left out.
    A row whose date cannot be read stays."""
    keep = []
    for x in rounds or []:
        d = x.get("date")
        if not isinstance(d, str) or not re.fullmatch(r"\d{4}(?:-\d{2}(?:-\d{2})?)?", iso_of(d) or "") or in_last_year(d, today) \
                or (re.fullmatch(r"\d{4}", iso_of(d)) and int(iso_of(d)) >= today.year - 1):      # a year alone may fall in the span
            keep.append(x)
            continue
        p = next((p for p in players or [] if str(p.get("name") or "").lower() == str(x.get("company") or "").lower()), None)
        if p is not None and str(p.get("status") or "") not in ("Public", "Subsidiary") and not clean(p.get("latest_round") or ""):
            amt = amount_words(str(x.get("amount") or ""), str(x.get("currency") or ""))
            p["latest_round"] = ", ".join(t for t in (str(x.get("kind") or "").strip(), amt, iso_in_words(d) if len(d) >= 7 else d) if t)
            p["latest_round_sources"] = list(x.get("sources") or [])
            log(f"    capital: {x.get('company')}'s row of {d} is older than the twelve months; it becomes the company's latest round")
        else:
            log(f"    capital: {x.get('company')}'s row of {d} is older than the twelve months; not a Capital row")
    return keep


# chain 930 (C90): the stage of a niche whose parts stand at different stages; it was "not clear from the sources",
# which both readers of time to connect try 5 read as a filler sentence
STAGE_APART = "its parts stand at different stages"


def in_last_year(date, today):
    """Is a date written YYYY, YYYY-MM or YYYY-MM-DD inside the twelve months that end today? A year alone counts when
    it is today's year."""
    m = re.fullmatch(r"(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?", iso_of(date))
    if not m:
        return False
    y, mo, d = int(m.group(1)), m.group(2), m.group(3)
    if not mo:
        return y == today.year
    try:
        day = dt.date(y, int(mo), int(d) if d else 1)
    except ValueError:
        return False
    since = today - dt.timedelta(days=365)
    return dt.date(since.year, since.month, 1) <= day <= today


_NOT_SUBJECT = {"The", "NRC", "DOE", "United", "States", "Department", "Energy", "Nuclear", "Power", "Commission", "Regulatory", "USD", "Unit",
                "Plant", "Office", "Series", "Federal", "January", "February", "March", "April", "May", "June", "July", "August",
                "September", "October", "November", "December", "Workers", "Congress", "This", "That"}


def subject_of(text):
    """The first proper name of a sentence that is not a body every page names (DOE, NRC) or a month: its subject."""
    return next((w for w in re.findall(r"\b[A-Z][A-Za-z0-9-]{3,}\b", text or "") if w not in _NOT_SUBJECT), "")


_MONEY_KINDS = ("loan", "grant", "guarantee", "award", "series", "seed", "round", "funding", "financing", "investment", "commitment",
                "bond", "credit", "offering", "acquisition", "merger")


def money_kind_held(kind, text):
    """Chain 875 (both readers of nuclear try 6: the row of DOE's conditional loan commitment of up to USD 5 billion to
    Constellation was cited to "Constellation to Sell 4.4 GW of PJM Gas Power Assets to LS Power for $5B", a sale of gas
    plants seven months earlier): a page put under a Capital row names what the money is (a loan, a round, a grant) when
    the row says it. True when the row names no such word."""
    words = [w for w in _MONEY_KINDS if re.search(rf"\b{w}", kind or "", re.I)]
    return not words or any(re.search(rf"\b{w}", text or "", re.I) for w in words)


def resourced(r, name, t, ids, date, log, where, kind=""):
    """Session 14500 (the verdict on run d29458: unknown blogs and a stock-tip page stood under the report's largest
    figures while established pages the same run had found stated them in their titles). The sources of a row about
    `name` whose text `t` holds a figure: when its own sources are pages a reader does not know (or are no longer read),
    the run's established pages whose title names `name` and that hold a figure of `t` take their place, with one page
    whose own day is in the row's month when none of those carries it. With no established page: a row left with no
    source takes up to two of the run's pages that name it and hold its figure; a row with sources keeps them. A row is
    never moved to pages that write its date less exactly than its own did."""
    import ask as chat_ask
    by_id = {x["id"]: x for x in r.sources.values()}
    weak = [i for i in ids if i in by_id and not by_id[i].get("checked") and not tb.established(by_id[i].get("url"))]      # chain 975: a checked page is the row's own (curtailment try 3: Alphabet, the buyer, lost with its page)
    head = next((w for w in re.findall(r"[A-Za-z][A-Za-z0-9-]{3,}", name or "") if w.lower() not in _GENERAL_WORDS), "")
    if (ids and not weak) or not head or not re.search(r"\d", t or ""):
        return ids
    none = len(chat_ask.unverified(t, [" "]))
    cands = []
    for x in r.sources.values():
        if x["id"] in ids or not re.search(rf"\b{re.escape(head)}\b", x.get("title") or "", re.I):
            continue
        if not money_kind_held(kind, " ".join(x["cited"] + [x["title"]])):
            continue
        left = len(chat_ask.unverified(t, x["cited"] + [x["title"]]))
        if left < none:
            cands.append((left, x["id"]))
    cands = [i for _, i in sorted(cands, key=lambda c: c[0])]
    est = [i for i in cands if tb.established(by_id[i].get("url"))][:2]
    month = iso_of(date)[:7]
    dated = [i for i in cands if len(month) == 7 and any(p.startswith(month) for p in page_dates(r, [i]))]
    if est:
        new = est + [i for i in dated[:1] if not any(e in dated for e in est)]
        strong = [i for i in ids if i not in weak]
        if ids and date and len(date_as_sourced(r, date, strong + new)) < len(date_as_sourced(r, date, ids)):
            out = ids + est[:1]      # the weaker page writes the date: the established one stands beside it
        else:
            out = strong + new
    elif not ids:
        out = (dated[:1] + [i for i in cands if i not in dated])[:2]
    else:
        return ids
    if out != ids:
        log(f"    {where}: cited to {', '.join(out) or 'nothing'} (was {', '.join(ids) or 'a page not read today'}): the run's pages that name {head} and hold its figure")
    return out


_PUBLIC_MONEY = re.compile(r"\b(?:loans?|loan guarantees?|commitments?|grants?|awards?|cost-shared?|DOE|Department of Energy|federal|government)\b", re.I)


def usd_amounts(text):
    """Every USD amount a text states, in millions; an amount the text gives as a valuation is not one."""
    out = []
    for m in re.finditer(r"(?:USD |\$)(\d[\d,]*(?:\.\d+)?) (million|billion)|(\d[\d,]*(?:\.\d+)?) (million|billion) USD", text or ""):
        if re.search(r"valu\w*\s+(?:at|of)\s+(?:about |roughly |up to |more than )?$", text[max(0, m.start() - 30):m.start()], re.I) or re.match(r"\s+valuation", text[m.end():], re.I):
            continue
        n, unit = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        out.append(float(n.replace(",", "")) * (1000 if unit == "billion" else 1))
    # chain 975 (home solar try 2: "the largest equity round" of USD 102 million above a row of "163,252,859 USD", an SEC form's
    # amount in whole dollars, which was not read as one)
    out += [int((m.group(1) or m.group(2)).replace(",", "")) / 1e6 for m in re.finditer(r"(?:USD |\$)(\d{1,3}(?:,\d{3}){2,})(?![\d,.]*\d)(?! (?:million|billion))|(?<![\d,.])(\d{1,3}(?:,\d{3}){2,}) USD", text or "")]
    return out


def two_parts(amount, passages):
    """An amount in dollars that is exactly the sum of two one passage gives, as the row prints it, marked as computed; else ""."""
    want = usd_amounts(amount if re.search(r"USD|\$", amount) else amount + " USD")
    if len(want) != 1 or want[0] <= 0:
        return ""
    for t in passages:
        got = sorted(set(usd_amounts(str(t))))
        if any(abs(a + b - want[0]) < 1e-6 for i, a in enumerate(got) for b in got[i + 1:]):
            return (f"{want[0] / 1000:g} billion" if want[0] >= 1000 else f"{want[0]:g} million") + " USD (computed)"
    return ""


def one_amount_form(amount):
    """Chain 975 (both renewable gas readers of try 5: "2,970,672,573 USD" beside "400.0 million USD", "one format, please"): a Capital
    amount of a million dollars or more is told in millions or billions, to four figures; a smaller one, and any other text, stays."""
    if not isinstance(amount, str):
        return amount

    def word(m):
        n = int(m.group(0).replace(",", ""))
        if n < 1_000_000:
            return m.group(0)
        size, unit = (n / 1e9, "billion") if n >= 1_000_000_000 else (n / 1e6, "million")
        return f"{float(f'{size:.4g}'):,.10g} {unit}"
    out = re.sub(r"(?<![\d,.])\d{1,3}(?:,\d{3}){2,}(?![\d,.]*\d)(?! ?(?:million|billion))", word, amount)
    return re.sub(r"(?<![\d,.])(\d[\d,]*\.\d*?)0+(?= (?:million|billion)\b)", lambda m: m.group(1).rstrip("."), out)


def latest_is(s, word):
    """Chain 975: whether a series' latest value is itself the highest (or the lowest) of the values drawn."""
    vals = [float(p[1]) for p in s.get("points") or [] if p[1] is not None]
    return bool(vals) and vals[-1] == (min if word in ("lowest", "shortest", "least") else max)(vals)


def since_first(title, s):
    """Chain 975 (the writer of geothermal try 5: "far more grid connections than ever before" over a series that begins in 2001):
    "than ever" is told against the chart's own first year when the latest value is the highest of it; "" when it is not."""
    if not re.search(r"\bthan ever(?: before)?\b", title or "", re.I):
        return title
    pts = [p for p in s.get("points") or [] if p[1] is not None]
    if len(pts) < 3 or not latest_is(s, "highest"):
        return ""
    per = "year" if str(s.get("freq", "")).upper() == "P1Y" else "month" if str(s.get("freq", "")).upper() in ("P1M", "MONTHLY") else "period"
    return re.sub(r"\bthan ever(?: before)?\b", f"than in any {per} since {str(pts[0][0])[:4]}", title, flags=re.I)


def still_below(title, fact, s):
    """Chain 975 (both readers of geothermal try 6: "jumped in 2025, still below 2008" over a Fact that tells USD 42.4 million for 2026
    against USD 28.0 million in 2008): the title does not say "still" below a year when its own Fact gives a later year more."""
    m = re.search(r",? (?:but |though |and )?still (?:well |far )?(?:below|under) (?:its |the |that of )?((?:19|20)\d\d)\b[^,]*$", title or "")
    pts = [p for p in s.get("points") or [] if p[1] is not None]
    if not m or not pts:
        return title
    last, amount = int(str(pts[-1][0])[:4]), r"(\d[\d,]*(?:\.\d+)?) (million|billion|thousand)?"
    size = lambda x: float(x.group(1).replace(",", "")) * {"thousand": 1e3, "million": 1e6, "billion": 1e9}.get(x.group(2), 1)      # noqa: E731
    then = re.search(amount + rf"[^.;\d]{{0,30}} in {m.group(1)}\b", fact or "")
    # the later figure must be of the same kind: money beside money, and told for a year after the chart's last
    later = [x for sent in sentences(fact or "") for x in re.finditer(r"USD " + amount, sent)
             if any(int(y) > last for y in re.findall(r"\b(20\d\d)\b", sent)) and str(last) not in sent]
    if then and "USD " + then.group(1) in fact and any(size(x) > size(then) for x in later):
        return title[:m.start()].rstrip(" ,")
    return title


def sale_under_plan(text, told):
    """Chain 975 (both readers of geothermal try 6: "an officer of the company sold shares at USD 12.90", with no word of the plan the
    filing names): an officer's sale that a checked fact tells as made under a trading plan is told with it."""
    m = re.search(r"\b(?:officer|director|executive|insider)\b[^.;]{0,60}\bsold\b[^.;]{0,40}?(USD \d[\d,]*\.\d+)(?: each| a share)?(?: (?:in|on) (?:\d{1,2} )?[A-Z][a-z]+ \d{4})?", text or "", re.I)
    if not m or re.search(r"\bplan\b", re.split(r"(?<=[a-z\d])[.;] ", text[m.start():])[0]):
        return text
    for fact in told:
        plan = re.search(r"\bunder a trading plan(?: (?:set|adopted|made) in (?:[A-Z][a-z]+(?: \d{4})?|\d{4}|advance))?", fact or "")
        if plan and m.group(1) in fact:
            return text[:m.end()] + " " + plan.group(0) + text[m.end():]
    return text


def bids_and_receipts(text, s):
    """Chain 975 (both readers of geothermal tries 4 and 5: the chart's bonus bids set beside "USD 42.4 million in geothermal lease
    sales"): the Bureau of Land Management tells a sale's total receipts, a wider count than the bonus bids alone, and the Fact says so."""
    if "geothermal_bonus_bids" not in str(s.get("id") or "") or not re.search(r"\blease sales?\b", text or "") or "total receipts, " in text:
        return text
    return text.rstrip() + " The Bureau counts a sale's total receipts, which is more than the bonus bids of the chart."


def year_before_named(title, s):
    """Chain 975 (reader a of geothermal try 5: "Less new geothermal capacity started than in the year before" names no year): the
    year before is told by its number, after the year it is set against."""
    pts = [p for p in s.get("points") or [] if p[1] is not None]
    if len(pts) < 2 or str(s.get("freq", "")).upper() != "P1Y" or re.search(r"\b20\d\d\b", title or ""):
        return title
    last = int(str(pts[-1][0])[:4])
    return re.sub(r"\bthan (?:in )?(?:the|a) year (?:before|earlier)\b", f"in {last} than in {last - 1}", title or "")


def last_year_words(text, points_of, year):
    """Chain 975 (the writer of geothermal try 5: a question lost whole for the "2025" of a drawn series, which no page holds):
    the last year of a series the report draws, when it is the year before this one, is written "last year"."""
    if not any(p and str(p[-1][0])[:4] == str(year - 1) for p in points_of):
        return text
    return re.sub(rf"\bin {year - 1}\b(?!-)", "last year", text or "")


def whole_span(text, s):
    """Chain 975 (both the writer and reader a of geothermal try 4: "the highest of any year from 2013 to 2025", over a chart from 2001
    whose latest value is the highest of all): the span of a high or a low is the chart's own when it holds over the whole of it."""
    pts = [p for p in s.get("points") or [] if p[1] is not None]
    if len(pts) < 3 or str(s.get("freq", "")).upper() != "P1Y":
        return text
    first, last = str(pts[0][0])[:4], str(pts[-1][0])[:4]

    def put(m):
        one = {"highest": max, "largest": max, "most": max, "lowest": min, "smallest": min, "least": min}[m.group(2).lower()](float(p[1]) for p in pts)
        return f"{m.group(1)}{m.group(2)} of any year from {first} to {last}" if m.group(4) == last and int(m.group(3)) > int(first) and float(pts[-1][1]) == one else m.group(0)
    return re.sub(r"(\bthe )(highest|largest|most|lowest|smallest|least) of any year from (\d{4}) to (\d{4})\b", put, text or "")


def without_far_percent(said):
    """Chain 975 (the writer of geothermal try 4: "USD 17.1 million more than in 2024 ..., though 36% less than in 2008" replaced whole
    by a percent of 16,209): a first sentence that also tells a change from a near year keeps it, and loses only the clause that sets a
    percent against a year more than ten years back. None when there is no such near year before it."""
    sents = sentences(said or "")
    parts = re.split(r"((?:,? (?:though|but|while|and) )|, )", sents[0]) if sents else []
    year = lambda t: [int(y) for y in re.findall(r"\b(19\d\d|20\d\d)\b", t)]      # noqa: E731
    last = max(year(sents[0]), default=0) if sents else 0
    at = next((i for i in range(0, len(parts), 2) if "%" in parts[i] and any(last - y > 10 for y in year(parts[i]))), None)
    head = "".join(parts[:at - 1]) if at else ""
    if not head or not re.search(r"\b(?:than|against)\b", head) or not any(0 < last - y <= 10 for y in year(head)) or any(last - y > 10 for y in year(head)):
        return None
    return " ".join([head.rstrip(" ,") + ".", *sents[1:]])


def long_span_lead(said, s, log, where):
    """Chain 825 (the laptop's row FV2: "549,988 MW in 2025, up from 8,749 MW in 1997, a rise of 6,186%" led a report on
    software): a Fact's first sentence that sets a percent against a year more than ten years before is not the lead; the
    series' own five-year change is written in its place, from its points (the same month five years before), and when
    the series holds no such point the sentence is left out."""
    sents = sentences(said or "")
    if not sents:
        return said
    first = sents[0]
    # chain 975 (curtailment rehearsal: "the highest of any month from June 2014 to November 2026" read as a percent against
    # a year twelve years back): the years of a span drawn are not what a percent is taken against
    first = re.sub(r"\b(?:by|at|through|until) the end of (?:19|20)\d\d\b", " ", first)      # the day a cohort is counted at
    first_ = re.sub(r"\b(?:from|since|between|starting in|years)\b[^,.;%]{0,20}\b(?:19|20)\d\d(?:\s+(?:to|and|through)\b[^,.;%]{0,20}\b(?:19|20)\d\d)?", " ", first)
    years = [int(y) for y in re.findall(r"\b(19\d\d|20\d\d)\b", first_)]
    if len(years) < 2 or max(years) - min(years) <= 10 or "%" not in first:
        return said
    near = without_far_percent(said)
    if near:
        log(f"    {where}: a percent against a year {max(years) - min(years)} years back is left out; the nearer change stands")
        return near
    pts = [(str(p)[:10], float(v)) for p, v in (s.get("points") or [])]
    new = ""
    if pts:
        last_p, last_v = pts[-1]
        target = f"{int(last_p[:4]) - 5}{last_p[4:]}"
        prev = next((v for p, v in pts if p == target), None)
        if prev:
            annual = str(s.get("freq", "")).upper() == "P1Y"
            label = (lambda p: p[:4] if annual else dt.date.fromisoformat(p).strftime("%B %Y"))      # noqa: E731
            num = (lambda v: f"{v:,.0f}" if abs(v) >= 100 or v == int(v) else f"{v:,.1f}")      # noqa: E731
            unit = {"pct": "%", "count": ""}.get(s.get("unit", ""), " " + str(s.get("unit", "")))
            pct = (last_v - prev) / prev * 100
            new = (f"{s['title'][:1].upper()}{s['title'][1:]}: {num(last_v)}{unit} in {label(last_p)}, "
                   + (f"against {num(prev)}{unit} in {label(target)}." if pct > 500 else      # sixteen thousand percent says less than its two values
                      f"{abs(pct):.0f}% {'more' if pct >= 0 else 'less'} than the {num(prev)}{unit} of {label(target)}."))
    log(f"    {where}: a percent against a year {max(years) - min(years)} years back is not the lead; "
        + (f"the five-year change written in its place: {new!r}" if new else "the series holds no point five years back; the sentence is left out"))
    return " ".join([new] + sents[1:]).strip() if new else " ".join(sents[1:]).strip()


def short_figures(report):
    """Chain 975 (pellets try 3: "6,822,397,943 kilograms ..., close to 7 million tonnes, worth GBP 1,170,860,389"): a weight in
    kilograms of a thousand million and more is written in million tonnes, and a sum of money of as many in billions, to the
    hundredth; the rounder figure beside it then says nothing. The series a chart draws is not touched."""
    def words(t):
        n = lambda m: float(m.group(1).replace(",", ""))      # noqa: E731
        t = re.sub(r"\b(\d{1,3}(?:,\d{3}){3,}) kilograms\b", lambda m: f"{n(m) / 1e9:,.2f} million tonnes", t)
        t = re.sub(r"(million tonnes[^.;]{0,90}?),? (?:close to|about) \d+ million tonnes,?", r"\1,", t).replace(",.", ".")
        return re.sub(r"\b((?:USD|GBP|EUR)) (\d{1,3}(?:,\d{3}){3})(?![\d.,]*\d)", lambda m: f"{m.group(1)} {float(m.group(2).replace(',', '')) / 1e9:,.2f} billion", t)

    def walk(x, key=""):
        if isinstance(x, dict):
            return {k: (v if k in ("sources", "series", "chart", "table", "url") else walk(v, k)) for k, v in x.items()}
        if isinstance(x, list):
            return [walk(v, key) for v in x]
        return words(x) if isinstance(x, str) else x
    return walk(report)


def cited_ids(report):
    """Every source id a finished report cites: each list under a key named sources, wherever it stands, and the page
    of each Policy action when it is one of the run's sources (an action is cited by its address)."""
    out = set()

    def walk(x, key=""):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ("sources", "fact_sources") and isinstance(v, list) and all(isinstance(i, str) for i in v):
                    out.update(i for i in v if re.fullmatch(r"[SE]\d+", i))
                elif k not in ("sources", "fact_sources"):      # LNG try 5: the Policy sentence cited S23, which no reference listed
                    walk(v, k)
        elif isinstance(x, list):
            for v in x:
                walk(v, key)
    walk({k: v for k, v in report.items() if k != "sources"})
    return out


_NO_TITLE = re.compile(r"^(?:.*[~<>].*|the [a-z]+ (?:a|an|the) [a-z]+$|\W*(?:nrc|doe|ferc|pdf|untitled|document|home|news|press release)\W*|(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4}|"
                       r"This section of the FEDERAL REGISTER.*|\[?\d{4}-\d{2}-P\]?.*|Microsoft Word - .*)$", re.I)


HELD_HOSTS = re.compile(r"(?:^|\.)(?:pjm\.com|misoenergy\.org|nyiso\.com|iso-ne\.com|spp\.org)$", re.I)
_TITLE_FIGURE = re.compile(r"(?:\b(?:over|more than|nearly|about|almost|some|up to)\s+)?(?<![\w./-])(?!(?:19|20)\d\d\b)\d[\d,.]*\+?"
                           r"(?:\s*(?:%|percent\b|[kMGT]Wh?\b))?\s*", re.I)
_NAME_NUMBER = {"cycle", "no", "order", "section", "phase", "docket", "part", "title", "tranche", "batch", "stage", "train", "unit",
                "trains", "units", "rule", "form", "volume", "item", "attachment", "schedule", "appendix", "table", "q"}


def held_figure_out_of_title(title, url, log):
    """Chain 930 (C55, reader a of time to connect try 3 of chain 930: two references titled "Over 800 New Generation
    Projects Seek to Connect Under PJM's Reformed Process" and "Over 700 New Generation Projects Accepted into First
    Cycle", a held grid's counts in the References): a title that names a held grid, or a page on a held grid's own
    host, is written without its figures. A number that names a thing (Cycle 1, Order No. 2023, a year, a docket) stays."""
    import urllib.parse
    host = (urllib.parse.urlsplit(url or "").hostname or "")
    if not title or not (HELD_GRID.search(title) or HELD_HOSTS.search(host)):
        return title
    # chain 975 (the writer of queue try 6: "They are batteries of and and a wind farm of", an act of several checked sentences read as a
    # title): each sentence by itself, and only one that names the grid and is no ruling on a company's own project
    parts_ = sentences(title)
    if len(parts_) > 1 or ev.RULING.search(title):
        return " ".join(p_ if ev.RULING.search(p_) or not HELD_GRID.search(p_) else held_figure_out_of_title(p_, "", log) for p_ in parts_)

    def cut(m):
        before = title[:m.start()].split()
        # chain 975 (queue: "on 15 October 2026 ... to file again within 60 days" written "on October 2026 ... within days"):
        # a day of a month and an order's deadline are no figures of the grid
        if re.match(r"\s*(?:days?|years?|weeks?|months?)\b|\s*(?:%s)\b" % "|".join(MONTHS), title[m.end():]) or re.search(r"(?:%s) $" % "|".join(MONTHS), title[:m.start()]):
            return m.group(0)
        if before and before[-1].rstrip(".:#").lower() in _NAME_NUMBER:
            return m.group(0)
        return ""
    out = re.sub(r"\s{2,}", " ", _TITLE_FIGURE.sub(cut, title)).strip(" ,;:-")
    if out != title:
        out = out[:1].upper() + out[1:]
        log(f"    references: a held grid's figure is not written in a title: {title[:100]!r} -> {out[:100]!r}")
    return out


def page_title(title, url):
    """A reference's title as a reader can use it: a page whose own title is its publisher's initials, a month or a
    file's boilerplate ("Nrc", "January 2026", "This section of the FEDERAL REGISTER": readers of nuclear try 5) is
    named by its host and its file."""
    import urllib.parse
    twice = re.fullmatch(r"(.+?): \1", (title or "").strip())      # chain 975: "Cameco: Cameco", a company's page read for the store
    if twice:      # its filing when the page is the SEC's or the company's release on a wire
        host_ = (urllib.parse.urlsplit(url or "").hostname or "")
        return f"{twice.group(1)}, " + ("filing with the SEC" if host_.endswith("sec.gov") else "press release" if re.search(r"(?:prnewswire|globenewswire|businesswire|accessnewswire)\.com$", host_) else "company page")
    if title and not _NO_TITLE.match(title.strip()) and len(title.split()) >= 2:
        return title
    parts = urllib.parse.urlsplit(url or "")
    host = re.sub(r"^www\.", "", parts.hostname or "")
    leaf = urllib.parse.unquote(parts.path.rstrip("/").rsplit("/", 1)[-1])
    if re.search(r"\.(?:ashx|php|aspx|cfm|jsp)$", leaf, re.I):      # "eia.gov: LeafHandler.ashx" (crude try 1): a program's name is no title
        return {"www.eia.gov": "Today in Energy" if "/todayinenergy/" in parts.path else "EIA data page"}.get(parts.hostname or "", host)
    slug = re.sub(r"\.html?$", "", leaf, flags=re.I)
    if slug.count("-") >= 3 and re.search(r"[a-z]", slug):      # "enbridge-declares-3-dividend-increase-...-302954676.html"
        words_ = re.sub(r"(?:-\d{6,}|(?:-[a-z0-9]*\d[a-z0-9]*|-[bcdfghjklmnpqrstvwxz]{5,})+)$", "", slug).replace("-", " ").strip()
        return f"{host}: {words_[:1].upper() + words_[1:]}"
    return f"{host}: {leaf}" if host and leaf else (host or title)


def same_action(action, date, actor):
    """An action the Policy section lists already, for an event of the year: the same whole day, and the same body by its
    name, by its initials (PUCT for the Public Utility Commission of Texas) or by a name its title opens with."""
    if len(str(date)) != 10 or action.get("date") != date or not actor:
        return False
    initials = lambda s: "".join(w[0] for w in re.findall(r"[A-Z][\w.&'-]*", s))      # noqa: E731
    names = {clean(action.get("agency") or ""), ev.opens_with(action.get("title") or "")} - {""}
    return any(n.lower() == actor.lower() or n == initials(actor) or initials(n) == actor or n.lower() in actor.lower() or actor.lower() in n.lower() for n in names)


def round_row(name, got, sources):
    """A Capital row from a company's confirmed latest round ("Series A, USD 33 million, February 2026, led by
    Playground Global"): its name, its amount, its month and its lead investors as the round's own words give them.
    None when the words hold no amount in USD or no month."""
    m = re.search(r"\bUSD (\d[\d,.]*) (million|billion)\b", got)
    # chain 975 (uranium try 4: "more than USD 300 million" stood as "300 million USD", in a row of a month whose announcement
    # was days before the twelve months begin): the bound stays with the amount, and the day where the words give it
    bound = re.search(r"\b(up to|more than|over|about|nearly|almost|at least|approximately) USD " + re.escape(m.group(1)), got) if m else None
    day_ = re.search(r"\b(\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d)\b", got)
    when = re.search(r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d\b", got)
    month = iso_of(when.group(0)) if when else ""
    if day_ and iso_of(day_.group(1))[:7] == month[:7]:
        month = iso_of(day_.group(1))
    if not m or len(month) < 7:
        return None
    kind = re.split(r",|\s+of USD\b|\s+USD\b", got)[0].strip()
    if not kind or re.search(r"\d", kind):
        kind = "Funding round (its name not stated)"
    lead = re.search(r"\b(?:(?:co-)?led by|from|with investors including) ((?:\b[A-Z]\.|\b(?:Inc|Co|Corp|Ltd|Jr|St)\.|[^.;])+)", got)
    return {"date": month, "company": name, "kind": kind, "amount": f"{bound.group(1) + ' ' if bound else ''}{m.group(1).rstrip('.,')} {m.group(2)} USD",
            "investors": lead.group(1).strip() if lead else {"missing": "not_disclosed", "note": NOTE["not_disclosed"]}, "sources": list(sources)}


def capital_lead(fact, rounds, log):
    """Chain 825 (run 148211: "The only private-round rows are absent, so the other public items are ..."): when every
    Capital row is public money, the lead is written in code from the rows, each with its amount, company and month, so
    no sentence about rows the writer could not see is left half cut."""
    private = [x for x in rounds or [] if not _PUBLIC_MONEY.search(f"{x.get('kind', '')} {x.get('investors') if isinstance(x.get('investors'), str) else ''}")]
    if private and re.search(r"\bno private rounds?\b", fact.get("text") or "", re.I):
        # chain 845 (nuclear run 655576): the lead said "The rows hold no private rounds" above a row of Alva Energy's
        # Series A, which the Companies table's confirmed round had made a row. The sentence goes; the rows say it
        x = private[0]
        amt = re.sub(r"^(up to |more than |about )?([\d.,]+) (million|billion) USD$", lambda m: f"{m.group(1) or ''}USD {m.group(2)} {m.group(3)}", x["amount"]) if isinstance(x["amount"], str) else ""
        when = iso_in_words(x["date"]) if isinstance(x.get("date"), str) else ""
        kept = [s_ for s_ in sentences(fact["text"]) if not re.search(r"\bno private rounds?\b", s_, re.I)]
        if amt and isinstance(x.get("kind"), str):
            kept.append(f"{'One private round is' if len(private) == 1 else 'Private rounds are'} among the rows{'' if len(private) == 1 else ', the latest'}: "
                        f"{x['company']}'s {x['kind']} of {amt}" + (f" ({when})." if when else "."))
        log(f"    capital fact: the lead said no private round and the rows hold {len(private)}; written from the rows: {kept[-1][:120]!r}")
        return {"text": " ".join(kept), "sources": sorted(set(fact.get("sources") or []) | set(x["sources"]))}
    if not rounds or private:
        return fact
    if not re.search(r"\b(?:rows?|absent|only|other|Next come)\b", fact.get("text", "")) and fact.get("text"):
        return fact
    parts = []
    for x in rounds[:4]:
        amt = re.sub(r"^(up to |more than |about )?([\d.,]+) (million|billion) USD$", lambda m: f"{m.group(1) or ''}USD {m.group(2)} {m.group(3)}", x["amount"]) if isinstance(x["amount"], str) else ""
        when = iso_in_words(x["date"]) if isinstance(x.get("date"), str) else ""
        parts.append(f"{amt} to {x['company']}" + (f" ({when})" if when else ""))
    lead = (", ".join(parts[:-1]) + " and " + parts[-1]) if len(parts) > 1 else parts[0]
    text = f"The Capital rows are public money: {lead}. No private round is among them."
    log(f"    capital fact: every row is public money; the lead is written from the rows: {text[:140]!r}")
    return {"text": text, "sources": sorted({i for x in rounds[:4] for i in x["sources"]})}


def _usd(amount):
    m = re.search(r"([\d.,]+) (million|billion)", amount) if isinstance(amount, str) else None
    return float(m.group(1).replace(",", "")) * (1e3 if m.group(2) == "billion" else 1) if m else None


def _months(date):
    m = re.match(r"(\d{4})-(\d{2})", date) if isinstance(date, str) else None
    return int(m.group(1)) * 12 + int(m.group(2)) if m else None


def _firm(name):
    return re.sub(r"[^a-z0-9 ]", "", re.sub(r",?\s+(?:LLC|L\.?L\.?C\.?|Inc\.?|Corp\.?|LP|L\.P\.|Ltd\.?)$", "", clean(name), flags=re.I).lower()).strip()


def part_of_larger(rounds, texts_of, log):
    """Chain 905 (both readers of storage try 3: Jupiter Power's USD 536 million facility of July listed beside the USD
    1.4 billion of September, which it is part of): a company's smaller round, dated up to six months before its larger
    one, whose amount the larger round's own passages give, is a part of it; it is not a row of its own."""
    out = []
    for x in rounds:
        a, t = _usd(x.get("amount")), _months(x.get("date"))
        whole = None
        for y in rounds:
            b, u = _usd(y.get("amount")), _months(y.get("date"))
            # a month later at least: two rounds of one month (esVolta's loan and its tax equity of one release) are two
            if y is x or None in (a, b, t, u) or b <= a or not 1 <= u - t <= 6 or _firm(y.get("company", "")) != _firm(x.get("company", "")):
                continue
            small = re.escape(re.search(r"[\d.,]+", x["amount"]).group(0)) + r"\s*(?:million|m\b)"
            large = re.escape(re.search(r"[\d.,]+", y["amount"]).group(0)) + r"\s*(?:million|billion|bn\b|m\b)"
            # the larger's passages give the smaller as a part, or the smaller's own passages stand in the larger's account
            # two rows that name different holders are two loans (home solar try 3: ARC's USD 20 million to Silfab in September, and
            # the lenders' facility of up to USD 50 million in December, whose papers tell of both)
            names = [set(re.findall(r"\b[A-Z][A-Za-z]{2,}\b", z["investors"])) - {"Lenders", "Buyers", "Funds", "Not", "Capital", "Management", "Partners", "The"} if isinstance(z.get("investors"), str) else set() for z in (x, y)]
            if all(names) and not names[0] & names[1]:
                continue
            # (home solar try 5: Fairtide's USD 800 million "additional" to its 750 million of June: two sums on one page, not a part)
            both_ = " ".join(texts_of(list(dict.fromkeys([*(y.get("sources") or []), *(x.get("sources") or [])]))))
            if re.search(r"\b(?:additional|further|another)\s+(?:USD\s*|\$)?" + large, both_, re.I):
                continue
            if (re.search(small, " ".join(texts_of(y.get("sources") or [])), re.I)
                    or re.search(large, " ".join(texts_of(x.get("sources") or [])), re.I)):
                whole = y
                break
        if whole:
            log(f"    capital {x.get('company')}: its {x.get('amount')} of {x.get('date')} is given in the passages of its {whole.get('amount')} of {whole.get('date')} as part of it; one row")
            continue
        out.append(x)
    return out


def lead_sources_of_rows(fact, rounds, log):
    """Chain 905 (both readers of time to connect try 3: the Capital lead on Critical Loop's and Piq Energy's rounds cited
    the pages of two transmission loans whose rows the scope had left out): a Capital lead whose every sentence names a
    row's company cites the pages of the rows it names, not the pages of rows left out."""
    text = fact.get("text") if isinstance(fact, dict) else ""
    if not text or not rounds:
        return fact
    named = []
    for sent in sentences(text):
        rows_ = [x for x in rounds if any(re.search(rf"\b{re.escape(k)}\b", sent.lower()) for k in tb.corp_keys(x.get("company", "")) if len(k) >= 4)]
        if not rows_:
            return fact
        named += rows_
    ids = sorted({i for x in named for i in x.get("sources") or []})
    if ids and set(ids) != set(fact.get("sources") or []):
        log(f"    capital fact: cites the pages of the rows it names ({', '.join(ids)}), not {', '.join(sorted(set(fact.get('sources') or []) - set(ids)))[:80]}")
        return dict(fact, sources=ids)
    return fact


_PUBLIC_OFFERING = re.compile(r"(?i)\b(?:initial )?public offering\b|\boffering of (?:its )?(?:class [a-z] )?common stock\b|\bat-the-market\b|\blisting\b")
_PRIVATE_WORDS = [(re.compile(r"\s+from private investors\b"), ""), (re.compile(r"\bprivate (financings?|rounds?|capital|money|funding)\b"), r"\1"),
                  (re.compile(r"\b(financings?|money|funding) from private (?:sources|markets)\b"), r"\1")]


def public_offering_not_private(fact, rounds, log):
    """Chain 930 (C53, reader b of uranium try 2 of chain 930: Centrus's USD 500 million public offering called "the
    largest private financing"; reader b of geothermal try 3: Fervo's listing and Ormat's offering of shares called
    "financings from private investors"): money raised on a public market is not private. A sentence of the capital
    lead that names a company whose Capital row is a public offering of its shares, and calls the money private, is
    written without the word."""
    text = fact.get("text") if isinstance(fact, dict) else ""
    if not text:
        return fact
    public = [str(x.get("company") or "") for x in rounds if _PUBLIC_OFFERING.search(str(x.get("kind") or ""))]
    keys = [re.split(r"[\s,(]", c.strip(), maxsplit=1)[0] for c in public if c.strip()]
    if not keys:
        return fact
    out = []
    for sent in sentences(text):
        if any(re.search(rf"\b{re.escape(k)}\b", sent) for k in keys) and re.search(r"\bprivate\b", sent):
            again = sent
            for rx, to in _PRIVATE_WORDS:
                again = rx.sub(to, again)
            if again != sent:
                log(f"    capital fact: a public offering is not private money; written: {again[:120]!r}")
                sent = again
        out.append(sent)
    return dict(fact, text=" ".join(out))


def financings_word(fact, rounds, log):
    """Chain 905 (both readers of curtailment try 1: "Among the private rounds found are IPX Power's committed project
    financing"): when every row is a financing (debt, a loan, a credit facility, project finance) and none a round of
    equity, the lead says financings, not rounds."""
    text = fact.get("text") if isinstance(fact, dict) else ""
    if not text or not rounds or not re.search(r"\brounds\b", text):
        return fact
    kinds = [str(x.get("kind") or x.get("round") or "") for x in rounds]
    if all(re.search(r"(?i)financ|loan|debt|credit facility|\bnotes?\b|\bbonds?\b|offering", k) and not re.search(r"(?i)\bseries\b|\bseed\b|\bequity\b|\bventure\b", k) for k in kinds):
        out = re.sub(r"\brounds\b", "financings", text)
        out = re.sub(r"\bprivate financings\b", "financings", out)      # LNG try 1: a listed company's notes are not private
        log("    capital fact: every row is a financing, none a round of equity: 'rounds' written as 'financings'")
        return dict(fact, text=out)
    return fact


def gone_from_lead(fact, players, log):
    """Chain 905 (both readers of time to connect try 3: the Companies lead named Grid United, Pattern Energy and AEP Texas,
    whose Capital rows the scope had left out): in the Companies lead, a company the scope or a rule left out, with no row
    of its own, is taken out of the list it stands in ("X, Y and Z" or "such as X and Y"); a sentence left naming none goes."""
    text = fact.get("text", "") if isinstance(fact, dict) else ""
    held = {k for p in players or [] for k in tb.corp_keys(p.get("name", ""))}
    gone = [g for g in list(_SCOPE_GONE) + list(_ROWS_GONE) if not tb.corp_keys(g) & held]
    if not text:
        return fact
    out = text
    for g in dict.fromkeys(gone):
        nm = re.escape(clean(g).split(" (")[0])
        if len(nm) < 4 or not re.search(rf"\b{nm}(?!\w)", out):
            continue
        for pat in (rf",\s*{nm}(?!\w)(?!\s+and\b)", rf",?\s+and\s+(?:the\s+)?{nm}(?!\w)", rf"\b{nm},\s*", rf"\b{nm}\s+and\s+"):
            got = re.sub(pat, "", out, count=1)
            if got != out:
                out = got
                break
        else:      # the list's only company: its group goes ("and wind developers such as AEP Texas")
            got = re.sub(rf",?\s*(?:and\s+)?(?:[a-z][\w-]*\s+){{0,8}}(?:such as|including|like)\s+{nm}\b", "", out, count=1)
            if got == out:      # else the sentence that names it
                got = " ".join(x_ for x_ in sentences(out) if not re.search(rf"\b{nm}\b", x_))
            out = got
    # chain 905 (curtailment run c71e2d: "... and and the California Independent System Operator as grid operator."): a grid
    # operator named in the lead is the market, not a company of it; a doubled "and" left by a cut is one
    out = re.sub(r",?\s*(?:and\s+)?(?:the\s+)?(?:[A-Z][a-z]+\s+){0,3}(?:Independent System Operator|Interconnection|Power Pool|ISO|RTO)\b(?:\s*\([A-Z-]+\))?\s+as\s+(?:the\s+)?(?:grid|system|market) operator\b", "", out)
    out = re.sub(r",?\s*(?:\band\s+)?(?<!\w)as\s+(?:the\s+)?(?:grid|system|market) operator\b", "", out)      # its name cut before
    out = re.sub(r"\band\s+and\b", "and", out)
    out = re.sub(r",?\s+and\s*([.;])", r"\1", out)
    # a "such as" list a cut left with commas and no "and" gets its "and" back
    out = re.sub(r"(such as (?:(?!\band\b)[^.;])*?), ((?:(?!\band\b)[^,.;])+)(?=[.;]|$)", r"\1 and \2", out)
    out = re.sub(r"\s{2,}", " ", re.sub(r",\s*,", ",", out)).strip()
    if out != text:
        log(f"    companies fact: companies left out by the scope or a rule, with no row, taken out of its lists: {out[:120]!r}")
        return dict(fact, text=out)
    return fact


def no_rows_talk(fact, log):
    """Chain 905 (reader a of storage try 2: "The rows hold no public money" reads as a machine's): a Capital sentence
    about the table's rows rather than the money is not written; the rows are below it for a reader to see."""
    text = fact.get("text") or ""
    # chain 930 (C52: "No row holds public money: the largest sums are private, ..." in the capital lead of RNG try 3 of
    # chain 930): a sentence that goes on after its words on the rows says what was found, of the money
    again = re.sub(r"\bNo (?:Capital )?rows? (?:holds?|has|have|shows?|contains?) (public|private) (money|funding)\s*[:;,]\s*",
                   lambda m: f"No {m.group(1)} {m.group(2)} was found; ", text)
    if again != text:
        log(f"    capital fact: a sentence on the rows written of the money: {again[:100]!r}")
        text = again
        fact = dict(fact, text=text)
    kept = [s_ for s_ in sentences(text) if not re.match(r"(?:The|These|Its) (?:Capital )?rows (?:hold|have|show|contain|include) no\b|No (?:public|private) (?:money|funding|round)s? (?:appears?|is shown|is found) in the rows\b", s_)
            and not re.search(r"\b(?:not present|none|nothing|no \w+(?: \w+)?) in the rows\b|\bin the rows, which hold no\b|\bthe rows(?:, which)? hold no\b", s_)]
    if len(kept) < len(sentences(text)):
        log(f"    capital fact: a sentence about the rows, not the money, is not written: {text[:100]!r}")
        return dict(fact, text=" ".join(kept), sources=fact.get("sources", []) if kept else [])      # no sentence, no source list
    return fact


_SEARCH_TALK = [(re.compile(r"\bNo page (?:read|found|cited)(?: today)?\b"), "No source cited"),
                (re.compile(r"\bno page (?:read|found|cited)(?: today)?\b"), "no source cited"),
                (re.compile(r"\bThe pages? (?:read|found)(?: today)?\b"), "The sources cited"),
                (re.compile(r"\bthe pages? (?:read|found)(?: today)?\b"), "the sources cited"),
                (re.compile(r"\b(pages?) read(?: today)?\b"), r"\1")]
_SEARCH_TALK_SKIP = {"url", "id", "sources", "series_id", "kind", "retrieved"}


def no_search_talk(o, log, key=""):
    """Chain 930 (C56, both readers of time to connect try 3 of chain 930: "no page read" five times; reader b of LNG
    try 3: "No page read gives a date"; EV try 5: "the pages read give no US count"): a report speaks of its sources,
    never of the tool's own reading. "No page read gives" is written "No source cited gives", "the pages read" "the
    sources cited" (reader b of EV try 5 of chain 930: "no source gives a US count" claimed what the series' own publisher
    disproves, so the words keep to the report's own sources); every string of the finished report is read, its urls
    and ids aside."""
    if isinstance(o, dict):
        return {k: (v if k in _SEARCH_TALK_SKIP else no_search_talk(v, log, k)) for k, v in o.items()}
    if isinstance(o, list):
        return [no_search_talk(v, log, key) for v in o]
    if isinstance(o, str) and re.search(r"\bpages? (?:read|found|cited)\b", o, re.I):
        out = o
        for rx, to in _SEARCH_TALK:
            out = rx.sub(to, out)
        if out != o:
            log(f"    {key or 'text'}: the tool's own reading is not written: {o[:80]!r} -> {out[:80]!r}")
        return out
    return o


_COUNT_NOUNS = {"sum": "sums", "round": "rounds", "loan": "loans", "grant": "grants", "financing": "financings",
                "investment": "investments", "award": "awards", "deal": "deals", "facility": "facilities",
                "commitment": "commitments", "raise": "raises", "offering": "offerings", "bond": "bonds", "transaction": "transactions"}


def among_found(m):
    """Chain 930 (C62, the window's own check of LNG try 4, RNG try 4, EV try 5 and uranium try 3: "Among the sum of the
    last twelve months found are Montauk's facility", "Among the public money found are DOE's USD 2.7 billion"): "The
    largest X (of the year) is Y" is written "Among the Xs found (in the year) is Y", the verb agreeing with Y as the
    sentence's own verb did, a singular count noun made plural, a time phrase put after "found"."""
    what, verb = m.group(1).strip(), m.group(2).lower()
    when = ""
    t = re.search(r"\s+(?:of|in|during) (the year|the last twelve months|the twelve months|the past year|\d{4})$", what)
    if t:
        what, when = what[:t.start()], f" in {t.group(1)}"
    words = what.split()
    if words and words[-1].lower() in _COUNT_NOUNS:
        words[-1] = _COUNT_NOUNS[words[-1].lower()]
    return f"Among the {' '.join(words)} found{when} {'is' if verb in ('is', 'was') else 'are'} "


def found_not_largest(fact, log):
    """Chain 825 (both readers of datacenter try 2: "the largest private rounds are Emerald AI's USD 150 million" while
    VoltaGrid raised USD 1 billion in May): the Capital rows are what the run found, not the whole market. "The largest X
    is (are) Y" is written "Among the X found are Y"; a sentence that still claims a largest is not written."""
    out = []
    for sent in sentences(fact.get("text", "")):
        if re.search(r"\blargest\b", sent, re.I):
            # chain 930 (C52, geothermal try 3 of chain 930: "The largest public money in these rows is ...")
            again = re.sub(r"^The largest ([^,.;]{3,60}?) (?:in|among) (?:the|these) (?:Capital )?rows (is|was|are|were) ", among_found, sent)
            again = re.sub(r"^The largest ([^,.;]{3,60}?) (is|was|are|were) ", among_found, again)
            # chain 845: one thing found "is" among them ("Among the public money found are a conditional loan commitment")
            again = re.sub(r"^(Among the [^,.;]{3,60}? found) are (?=(?:a|an|one)\b)(?![^.]*\band (?:a|an|the|one)\b)", r"\1 is ", again)
            if re.search(r"\blargest\b", again, re.I):
                log(f"    capital fact: a largest the search cannot back is not written: {sent[:120]!r}")
                continue
            if again != sent:
                log(f"    capital fact: written as found, not largest: {again[:120]!r}")
            sent = again
        # chain 875 (both readers of nuclear try 6: "up to USD 5 billion to Constellation Energy in October 2026, followed
        # by up to USD 4.2 billion to Vistra in October 2026", when Vistra's came three weeks first): rows named in order
        # of size are not put in an order of time
        if re.search(r",? followed by ", sent):
            sent = re.sub(r",? followed by ", ", and ", sent)
            log(f"    capital fact: 'followed by' is an order of time the rows do not give; written with 'and': {sent[:120]!r}")
        out.append(sent)
    return dict(fact, text=" ".join(out))


def largest_checked(fact, rounds, changed, log):
    """Session 14500 (the verdict on run d29458): the Capital lead said "The largest public money is a federal loan of up
    to USD 1.9 billion" above a list of the last twelve months that held a commitment of USD 17.5 billion. A sentence
    that names the largest amount of public money, or the largest private round, is cut when the report's own Capital
    rows or its events of the twelve months state a larger amount of the same kind."""
    pool = []
    for row in rounds:
        if isinstance(row["amount"], str):
            line = f"{row['kind']} {row['investors'] if isinstance(row['investors'], str) else ''}"
            pool += [(a, bool(_PUBLIC_MONEY.search(line)), f"the Capital row of {row['company']}") for a in usd_amounts(row["amount"])]
    for e in changed:
        pool += [(a, bool(_PUBLIC_MONEY.search(e["text"]["text"])), f"the event of {e['date']}") for a in usd_amounts(e["text"]["text"])]
    # chain 975 (geothermal try 0: the sentence on private rounds cut because a listing was larger, though the prompt asks
    # for each apart): a sentence on private rounds is held against rounds alone
    not_round = re.compile(r"\b(?:offering|listing|IPO|merger|acqui\w+|purchase|bought|loan|notes|bonds?|debt|credit|facility|lenders?|sale|sold|contract|proposed|investment decision)\b", re.I)
    round_pool = [(a, pub, where) for row in rounds if isinstance(row["amount"], str) and not not_round.search(str(row["kind"]))
                  for a, pub, where in [(a, bool(_PUBLIC_MONEY.search(f"{row['kind']} {row['investors'] if isinstance(row['investors'], str) else ''}")), f"the Capital row of {row['company']}")
                                        for a in usd_amounts(row["amount"])]]
    kept = []
    for sent in sentences(fact["text"]):
        mine = usd_amounts(sent)
        # chain 845 (storage run a58af6: "The largest public money in the rows is the Liminal Energy capital commitments of
        # USD 200 million in January 2026, backed by private equity"): a sentence on public money that itself names
        # private money is not written
        if re.search(r"\bpublic money\b", sent, re.I) and re.search(r"\b(?:private equity|venture capital|private investors?|private credit)\b", sent, re.I):
            log(f"    capital fact: a sentence on public money names private money; cut: {sent[:120]!r}")
            continue
        if re.search(r"\blargest\b", sent, re.I) and mine:
            public = bool(re.search(r"\b(?:public|federal|government)\b", sent, re.I))
            rounds_only = bool(re.search(r"\bprivate (?:rounds?|raises?|placements?)\b", sent, re.I))
            more = [(a, where) for a, pub, where in (round_pool if rounds_only else pool) if pub == public and a > mine[0] * 1.001]
            if more:
                a, where = max(more)
                # chain 825 (run 1a6cba): cutting it left "Next come ..." with nothing before it. "The largest X is Y" is
                # written "Among the X is Y", which is true of an amount the rows hold; any other form is cut
                # chain 845: "Among the private round in the rows is ..." (one round, not rounds) reads "One private round ..."
                again = re.sub(r"^The largest ([^,.;]{3,60}?) (?:are|were) ", r"Among the \1 found are ", sent)      # chain 975
                again = re.sub(r"^The largest ([^,.;]{3,60}?) (?:is|was) ",
                               lambda m: f"One {m.group(1)} is " if re.search(r"\b(?:round|loan|award|grant|deal|commitment)\b", m.group(1))
                               else f"Among the {m.group(1)} is ", again)
                if again != sent and not re.search(r"\blargest\b", again, re.I):
                    log(f"    capital fact: a sentence names the largest amount ({mine[0]:g} million USD) and {where} states {a:g} million; written: {again[:120]!r}")
                    kept.append(again)
                    continue
                log(f"    capital fact: a sentence names the largest amount ({mine[0]:g} million USD) and {where} states {a:g} million; cut: {sent[:120]!r}")
                continue
        kept.append(sent)
    return dict(fact, text=" ".join(kept))


def market_report(niche, stage, geography, r, m1, m2, series, series_ids, facts, w, chosen, pol, log):
    """The report of a run since session 169 (version 2). It keeps every key of version 1, so a page that reads only
    those still draws it: the connector tabs' keys hold empty lists."""
    known = {s["id"] for s in r.sources.values()} | {e["id"] for e in r.erw}
    keep = lambda ids: [i for i in (ids or []) if i in known]      # noqa: E731
    used = set()

    def T(t, ids, where):
        """Session 14500: the text with every sentence of an unconfirmed figure cut; "not confirmed" when nothing is left."""
        ids = keep(ids)
        out, _ = only_confirmed(r, t or "", ids, log, where)
        used.update(ids)
        return {"text": out or ("not confirmed" if (t or "").strip() else ""), "sources": ids}

    def kept(items):
        """The list without the texts of which nothing confirmed is left."""
        return [x for x in items if x["text"] and x["text"] != "not confirmed"]

    def C(t, ids, where):
        """A cell: the confirmed text, or the placeholder that says why there is none."""
        t = (t or "").strip()
        if not t or t.lower() in ("not disclosed", "n/a", "unknown", "none", "not stated", "undisclosed"):
            return {"missing": "not_disclosed", "note": NOTE["not_disclosed"]}
        out, _ = only_confirmed(r, t, ids, log, where)
        return out or {"missing": "not_confirmed", "note": NOTE["not_confirmed"]}

    sc = m1["scope"]
    scope = {"definition": T(sc["definition"], sc["definition_sources"], "scope definition"),
             "value_chain": [], "excluded": [{"niche": clean(x["item"]), "why": clean(x["why"])} for x in sc["out_of_scope"]],
             "definitions": [d for d in ({"term": clean(d["term"]), "meaning": T(d["meaning"], d["sources"], "definition")} for d in sc["definitions"] if keep(d["sources"]))
                             if d["meaning"]["text"] != "not confirmed"],
             "in_scope": kept([T(x["item"], x["sources"], "in scope") for x in sc["in_scope"] if keep(x["sources"])]),
             "sub_segments": [x for x in ({"name": clean(x["name"]), "what": T(x["what"], x["sources"], "sub-segment")} for x in sc["sub_segments"] if keep(x["sources"]))
                              if x["what"]["text"] != "not confirmed"]}
    trends, checked = [], {"facts": 0, "unconfirmed": 0}
    for n, t in enumerate(m1["trends"], 1):
        s = series.get(n)
        ids = keep(t["sources"]) + ([series_ids[n]] if n in series_ids else [])
        if s and facts.get(n):      # session 12410 (T6, T15): a figure stated as the drawn series' value is the series' value
            facts = {**facts, n: series_checked(facts[n], s, log, f"trend {n} fact")}
        # session 14500: the written Fact with its unconfirmed sentences cut; when nothing with a figure is left, the cited
        # claim the same way; a drawn trend with no confirmed figure left takes its figures from the series, written in code
        checked["facts"] += 1
        said, cut = only_confirmed(r, facts.get(n) or "", ids, log, f"trend {n} fact")
        if cut:
            checked["unconfirmed"] += 1
        if not re.search(r"\d", said):
            claim, _ = only_confirmed(r, t["claim"], ids, log, f"trend {n} claim")
            said = claim if re.search(r"\d", claim) or not said else said
        if s and not states_latest(said, s):
            log(f"    trend {n}: its sentences do not state the drawn series' latest value; the series' own figures are written in code, first")
            said = (series_sentence(s) + " " + said).strip()
        if s:
            said = no_second_figure(said, s, log, f"trend {n} fact")
            said = unit_figure_off_series(said, s, log, f"trend {n} fact")
            said = scaled_twin(said, s, log, f"trend {n} fact")
            said = series_again(said, s, log, f"trend {n} fact")
            said = place_of_code(said, s, log, f"trend {n} fact")
        said = re.sub(r"(?<![\d.])\d+% \((\d+(?:\.\d+)?%)\)", r"\1", said)
        said = base_after_percent(said)
        if s:
            said = count_changes(said, s, log, f"trend {n} fact")
            said = relative_span(said, s, log, f"trend {n} fact")
            said = long_span_lead(said, s, log, f"trend {n} fact")
            said = since_first_year(said, s, log, f"trend {n} fact")      # chain 930 (C91)
            said = high_inside_year(said, s, log, f"trend {n} fact")      # chain 930 (C110)
            said = window_edge(said, s, log, f"trend {n} fact")
            said = says_gaps(said, s, log, f"trend {n} fact")
            said = says_open(said, s, log, f"trend {n} fact")
            said = sample_moved(said, s, log, f"trend {n} fact")
            said = says_high(said, s, log, f"trend {n} fact")
            said = low_base(said, s, log, f"trend {n} fact")
            said = same_months(said, s, log, f"trend {n} fact")
            if said and sr.metric_ton(s) is not None and not re.search(r"\bmetric tons?\b|\btonnes?\b", said):      # chain 975: export contracts are priced by the metric ton
                said = f"{said.rstrip()} That latest price is USD {sr.metric_ton(s):.2f} per metric ton, the unit export contracts are priced in."
            said = whole_record(said, s, log, f"trend {n} fact")
        if s and said:
            said = f"{said} {other_figure(r, s, ids, log, f'trend {n} fact')}".strip()
        fact = {"text": said or "not confirmed", "sources": ids}
        item = {"n": n, "title": clean(t["title"]), "fact": fact, "sources": ids, "table": {"columns": [], "rows": []},
                "chart": {"kind": "none", "title": "", "category": 0, "values": [1], "unit": ""}, "series": None, "no_series": NO_SERIES}
        if s:
            item["title"] = series_checked(item["title"], s, log, f"trend {n} title")      # session 12410 (T7): a title's figure too
            moment_ = title_of_a_moment(item["title"], s)      # true to its series as it stands: no other span is put in its place
            item["title"] = item["title"] if moment_ else title_direction(item["title"], s, log, f"trend {n} title")
            item["title"] = place_of_code(item["title"], s, log, f"trend {n} title")
            # chain 825 (both readers of storage try 1: the curtailment trends never said they were CAISO's)
            grid_ = re.match(r"(?:share of )?(CAISO|ERCOT|SPP|PJM|NYISO|ISO-NE|MISO)\b", clean(s["title"]))
            _STATE = {"CAISO": "California", "ERCOT": "Texas", "NYISO": "New York", "ISO-NE": "New England", "SPP": "Southwest Power Pool"}
            if grid_ and grid_.group(1) not in item["title"] and _STATE.get(grid_.group(1), "@") not in item["title"]:
                low_ = item["title"][:1].lower() + item["title"][1:] if not re.match(r"[A-Z][a-z]+ [A-Z]|[A-Z]{2,}", item["title"]) else item["title"]
                item["title"] = f"{grid_.group(1)}: {low_}"
                log(f"  trend {n} title: its series is one grid's; the title names it: {item['title']!r}")
                first = sentences(item["fact"]["text"])
                if first and grid_.group(1) not in first[0] and not re.match(r"[A-Z][a-z]+ [A-Z]", first[0]):
                    item["fact"] = dict(item["fact"], text=f"In {grid_.group(1)}, {first[0][:1].lower() + first[0][1:]}" + item["fact"]["text"][len(first[0]):])
            item["table"] = {"columns": ["Period", clean(s["title"])],"rows": [[p, plain_num(v)] for p, v in s["points"]]}
            item["chart"] = {"kind": "line", "title": clean(s["title"]), "category": 0, "values": [1], "unit": clean(s["unit"])}
            item["series"] = {"id": s["id"], "source": s["source"], "title": clean(s["title"]), "unit": clean(s["unit"]), "freq": s["freq"],
                              "url": browse_url(s) if s["source"] != "ERW" else "", "retrieved": s["retrieved"], "points": len(s["points"]), "cut": s["cut"],
                              "source_line": series_line(s), "source_id": series_ids.get(n, ""),
                              # chain 825, part C: the record names the license too, so that each figure opens to its table,
                              # publisher, license, read date and row (the row is the table's own, by entity, variable and period)
                              "license": table_license(s["url"][4:]) if s["source"] == "ERW" else ""}
            item["no_series"] = ""
        item["title"] = title_past_its_fact(item["title"], item["fact"]["text"], log, f"trend {n} title", s)
        if s and item["fact"]["text"] != "not confirmed":
            item["fact"] = dict(item["fact"], text=credits_made(item["fact"]["text"], s))
            as_was_ = item["title"]
            item["title"], told_ = year_so_far(item["title"], item["fact"]["text"], s, log, f"trend {n} title")
            if moment_ and item["title"] != as_was_:
                item["title"] = as_was_
                log(f"    trend {n} title: it names a month's turn, which its series shows; it stands, and the Fact gives the other span")
            # "1.9 months shorter than in 2024, the highest of any year from 2004 to 2025" reads as if the later year were the highest
            # (and geothermal try 4: "3,361 MW more than in 2015, the highest of any year", where the year just told is the highest)
            told_ = re.sub(r"(\bthan (?:in|for) (?:[A-Z][a-z]+ )?(\d{4})), the (highest|lowest|longest|shortest|most|least)\b",
                           lambda m: f"{m.group(1)}, {'and' if latest_is(s, m.group(3)) else 'which was'} the {m.group(3)}", told_)
            told_ = bids_and_receipts(whole_span(told_, s), s)
            item["title"] = still_below(item["title"], told_, s)
            item["title"] = nearly_all(item["title"], s, log, f"trend {n} title")
            item["title"], told_ = title_says_open(item["title"], told_, [x["fact"]["text"] for x in trends], log, f"trend {n} title")
            item["fact"] = dict(item["fact"], text=told_)
        trends.append(item)
    # the verdict on the final round of 6 December: one trend's series said 95 operating reactors and the next trend's
    # sentence "the 94 licensed reactors". A drawn series' figure stands in every trend, not only its own
    for item in trends:
        for n2, s2 in series.items():
            if n2 != item["n"] and s2 and item["fact"]["text"] != "not confirmed":
                # chain 825: a trend's own series sentence, written from its series and checked against it, is not read
                # against another trend's series (a difference is not a level)
                text_ = item["fact"]["text"]
                head_ = sentences(text_)[0] if series.get(item["n"]) and sentences(text_) else ""
                head_ = head_ if head_ and clean(series[item["n"]]["title"])[:20].lower() in head_.lower() else ""
                rest_ = text_[len(head_):].strip() if head_ else text_
                still = no_second_figure(rest_, s2, log, f"trend {item['n']} fact beside trend {n2}'s series", every=True,
                                         own=series.get(item["n"])) if rest_ else rest_
                still = f"{head_} {still}".strip() if head_ else still
                if still != item["fact"]["text"]:
                    item["fact"] = dict(item["fact"], text=still or "not confirmed")
    if getattr(r, "store_rows", None):
        trends = pages_of_the_fact(trends, series_ids, r, log)
    trends = st_.tell_later(trends, st_.later_figures((getattr(r, "store_key", "") or "")), getattr(r, "year_events", None) or [], {x["id"] for x in r.sources.values() if x.get("checked")}, log)
    log(f"  the literal-number check: {checked['facts']} trend facts, {checked['unconfirmed']} written with a sentence holding a number no source holds (cut)")
    r.checked = checked
    # session 14500 (the owner's bar: every trend has a real number, a chart from a real series and its source): when at
    # least MIN_DRAWN trends are drawn, a trend no real series measures is left out of the report and logged; its
    # sources' other facts stay in the Capital rows and the last twelve months. With fewer drawn, all five stay, each
    # undrawn one saying "no real series: not drawn" as before.
    # chain 825 (both readers of datacenter tries 2 and 3: two of four charts were power plants waiting to connect, in a
    # report on loads waiting for power): for a niche about loads, a trend drawn from a table of the supply side is left
    # out when at least two other trends stay drawn
    gone_n = getattr(r, "left_out_trends", None) or set()
    if gone_n:
        # chain 845 (datacenter run 41dc6a assembled again: the trend the run had left out for its supply-side series
        # came back with no chart, because a saved report holds no series for a trend it left out): a trend whose
        # series the run pulled and whose report did not show it stays out when the run is assembled again
        for t in [t for t in trends if t["n"] in gone_n]:
            log(f"  trend {t['n']} ({t['title']!r}): the run pulled a series for it and left it out of its report; it stays out")
        # chain 875 (reader B of nuclear try 7: "### 1.", "### 3.", "### 4.": the gap shows a trend was dropped): numbered again
        trends = [dict(t, n=i) for i, t in enumerate([t for t in trends if t["n"] not in gone_n], 1)]
    if re.search(r"data ?cent|large[- ]loads?|hyperscal", niche, re.I):
        supply = [t for t in trends if t["series"] and str(t["series"]["id"]).split("|")[0].split(":")[-1] in SUPPLY_TABLES]
        rest = [t for t in trends if t["series"] and t not in supply]
        if supply and len(rest) >= 2:
            for t in supply:
                log(f"  trend {t['n']} ({t['title']!r}): its series is of power plants, the supply side, in a niche about loads; left out of the report")
            trends = [dict(t, n=i) for i, t in enumerate([t for t in trends if t not in supply], 1)]
    # chain 875 (both readers of nuclear try 7: "two of the three trends measure the whole fleet, not the niche", the
    # reactors operating and the fleet's capacity factor, in a report on restarts and uprates; the brief asks that each
    # series bear on this niche rather than on a neighbouring subject): for a niche about a part of a fleet, a trend
    # drawn from a series of the whole fleet is left out while a trend of the niche's own series stays drawn. It runs
    # before the rule of one measure counted twice below, so the niche's own megawatts stay beside its count when the
    # fleet's series go (try 8 first ran it after, and kept one trend: both readers of try 7 asked for the megawatts)
    if re.search(PART_OF_FLEET, niche, re.I):
        whole = [t for t in trends if t["series"] and whole_fleet(t["series"]["id"])]
        if whole and any(t["series"] and t not in whole for t in trends):
            for t in whole:
                log(f"  trend {t['n']} ({t['title']!r}): its series is of the whole fleet, a neighbouring subject of a niche about a part of it; left out of the report")
            trends = [dict(t, n=i) for i, t in enumerate([t for t in trends if t not in whole], 1)]
    # chain 905 (the fit check, warehouse/thesis/fit.py; the bar's line 2 asks that each series bear on this niche rather
    # than on a neighbouring subject): for a niche whose own question and series are written down, a trend drawn from a
    # series that is not among them is left out while MIN_FIT trends of the niche's own series stay drawn
    # chain 905 (both readers of curtailment tries 1 and 2: "Energy charged by CAISO batteries"): the readers' bar admits no
    # trend about batteries or storage; such a trend is left out whatever stays
    batt_ = [t for t in trends if t["series"] and ft.BATTERY.search(f"{t['series']['id']} {t['series'].get('title', '')} {t['title']}")]
    for t in batt_:
        log(f"  trend {t['n']} ({t['title']!r}): about batteries or storage, which the readers' bar admits no trend about; left out of the report")
    if batt_:
        trends = [dict(t, n=i) for i, t in enumerate([t for t in trends if t not in batt_], 1)]
    is_own = ft.own_ids(niche)
    if is_own is not None:
        other = [t for t in trends if t["series"] and not is_own(t["series"]["id"])]
        if other and len([t for t in trends if t["series"] and is_own(t["series"]["id"])]) >= ft.MIN_FIT:
            for t in other:
                log(f"  trend {t['n']} ({t['title']!r}): its series {t['series']['id']} is not among the niche's own (fit.py); left out of the report")
            trends = [dict(t, n=i) for i, t in enumerate([t for t in trends if t not in other], 1)]
    # chain 845 (both readers of nuclear try 4: "trends 1 and 2 are one flat fact drawn twice", the megawatts thermal
    # and the count of the same approvals): of two trends drawn from one table and one entity whose variables differ
    # only in how the same thing is counted, the first stays, when two trends still stand without the second
    seen_, twice = {}, []
    for t in trends:
        if t["series"]:
            key = measure_key(t["series"]["id"])
            if key in seen_ and seen_[key]["series"]["id"] != t["series"]["id"]:
                twice.append((t, seen_[key]))
            else:
                seen_[key] = t
    for t, first_ in twice:
        if len([x for x in trends if x["series"]]) - 1 >= 2:
            log(f"  trend {t['n']} ({t['title']!r}): its series counts what trend {first_['n']}'s series counts, another way; left out of the report")
            trends = [x for x in trends if x is not t]
    if twice:
        trends = [dict(t, n=i) for i, t in enumerate(trends, 1)]
    drawn = [t for t in trends if t["series"]]
    if len(drawn) >= MIN_DRAWN and len(drawn) < len(trends):
        for t in trends:
            if not t["series"]:
                log(f"  trend {t['n']} ({t['title']!r}): no real series measures it; left out of the report")
        trends = [dict(t, n=i) for i, t in enumerate(drawn, 1)]
    for t in trends:
        used.update(t["sources"])
    cap = m2["capital"]
    # session 12410 (T5): each listed incumbent's ticker and status from the SEC's list of tickers (m2 itself is kept as written)
    m2 = dict(m2, incumbents=dict(m2["incumbents"], players=tb.incumbents_checked(m2["incumbents"]["players"], log)))
    rounds = []
    parts = []      # rows left out because the amount offered is in no cited passage: (place, row, sources, amount)
    # session 12410 (T1): no Seed or Series round for a company the report's incumbents or the SEC's list give as listed
    for x in tb.listed_rounds(cap["rounds"], m2["incumbents"]["players"], log):
        ids = resourced(r, x.get("company", ""), f"{x.get('amount') or ''} {x.get('currency') or ''}", keep(x["sources"]), x.get("date") or "", log,
                        f"capital {x.get('company')}", kind=str(x.get("kind") or ""))
        if not ids:
            continue
        x = dict(x, sources=ids)
        x = amount_from_title(r, x, log)      # chain 930 (C95)
        asked_amount, asked_payer = str(x.get("amount") or ""), str(x.get("investors") or "")
        date, investors = tb.capital_checked(r, x, log)
        if not re.match(r"(?:one|two|three|four|five|six|several|\d+|buyers|lenders|an?)\b[^;]*?,? (?:not|none) named\b", investors or "", re.I):      # chain 975: who holds it, as far as its page says
            investors = no_remark_parts(investors)
        if re.search(r"\d", x.get("amount") or ""):      # session 14500: a source of the run that holds the amount joins the row's sources
            only_confirmed(r, f"{x['amount']} {x['currency']}", ids, log, f"capital {x['company']} amount")
        if tb.amount_in_currency(r, x, lambda *_: None) == "not disclosed":
            # chain 825 (run 74ecd0 lost Constellation's USD 5 billion commitment from Capital while its twelve months
            # cited a page that writes it): another page of the run that names the company and writes the amount beside
            # its currency joins the row's sources
            head = next((w for w in re.findall(r"[A-Za-z][A-Za-z0-9-]{3,}", x.get("company") or "") if w.lower() not in _GENERAL_WORDS), "")
            for src in r.sources.values():
                if not head or src["id"] in ids or not src.get("cited") or not tb.established(src.get("url")):
                    continue
                if not re.search(rf"\b{re.escape(head)}\b", " ".join(src["cited"] + [src.get("title") or ""]), re.I):
                    continue
                if tb.amount_in_currency(r, dict(x, sources=[src["id"]]), lambda *_: None) != "not disclosed":
                    ids.append(src["id"])
                    x = dict(x, sources=ids)
                    log(f"    capital {x['company']}: its amount stands beside its currency in {src['id']}, added to its sources")
                    break
        # chain 975 (LNG try 3: Sempra's sale to KKR and Cheniere's June notes left out: "2034" and "2056", the years the paper
        # falls due, looked for as sums of money)
        if re.search(r"\bdue\b", x.get("amount") or "") and tb.amount_in_currency(r, x, lambda *_: None) == "not disclosed":
            x["amount"] = re.sub(r"\s*\bdue (?:in |by |by the end of |on )?(?:[A-Z][a-z]+ )?20\d\d\b", "", x["amount"]).strip()
        x["amount"] = tb.amount_in_currency(r, x, log)      # session 12410 (T13): an amount its source writes in the currency
        date = date_as_sourced(r, x["date"], ids)      # session 14500: the date at the precision a cited passage writes it
        # the company and the round's name in the source's words: a remark of the writer's about its notes is taken out,
        # and a figure in the round's name is held to the number check like any other
        kind, _ = only_confirmed(r, _REMARK.sub("", clean(x["kind"])), ids, log, f"capital {x['company']} round")
        row = {"date": date or {"missing": "not_confirmed", "note": NOTE["not_confirmed"]}, "company": _REMARK.sub("", clean(x["company"])), "kind": kind or "Funding",
               "amount": cell(amount_words(x["amount"], x["currency"]), r, ids, log, f"capital {x['company']}"),
               "investors": cell(investors, r, ids, log, "capital investors"), "sources": ids}
        if isinstance(row["investors"], str) and re.fullmatch(r"(?:Funds|Investors|Banks|Lenders|Accounts|Partners)", row["investors"].strip()):
            row["investors"] = {"missing": "not_disclosed", "note": NOTE["not_disclosed"]}      # chain 975: "Funds", all that was left of a name no passage holds
        # session 14500: a row whose amount was offered and is in no cited passage, or that has neither an amount nor a
        # date a passage gives, says nothing a reader can use
        if not isinstance(row["amount"], str) and (row["amount"]["missing"] == "not_confirmed" or not isinstance(row["date"], str)):
            log(f"    capital {x['company']} ({x['kind']}): its amount is in no cited passage (date {x['date']!r}); the row is left out")
            parts.append((len(rounds), x, ids, asked_amount))
            continue
        # the run written from kept research: two rows of one financing stood with "not disclosed" for the amounts the
        # model gave and no passage held; such a row says nothing a reader can use
        sold_ = re.search(r"\b(\d{1,3}(?:,\d{3})+) shares at (?:USD|\$) ?(\d+(?:\.\d+)?)", str(row["kind"]))
        if not isinstance(row["amount"], str) and sold_:
            # chain 975 (uranium try 4: X-energy's public offering, "44,254,659 shares at USD 23 each", left out for its
            # product, which no page prints): both factors stand in the row's checked words, and the row says it is computed
            got_ = float(sold_.group(1).replace(",", "")) * float(sold_.group(2)) / 1e6
            row["amount"] = f"{got_ / 1000:.2f} billion USD (computed)" if got_ >= 1000 else f"{got_:.0f} million USD (computed)"
            log(f"    capital {x['company']}: its amount is computed from its shares and their price: {row['amount']}")
        if not isinstance(row["amount"], str) and re.search(r"\d", asked_amount):
            total_ = two_parts(asked_amount, [t_ for s_ in r.sources.values() if s_["id"] in ids for t_ in s_.get("cited") or []])
            if total_:      # LNG try 6: Cheniere's June notes, USD 1 billion and USD 750 million in one sentence of its filing, left out for their sum
                row["amount"] = total_
                log(f"    capital {x['company']}: its amount is the sum of two in one passage: {total_}")
        if not isinstance(row["amount"], str) and re.search(r"\d", asked_amount):
            log(f"    capital {x['company']} ({x['kind'][:60]}): the amount offered ({asked_amount}) is in no cited passage; the row is left out")
            parts.append((len(rounds), x, ids, asked_amount))
            continue
        figure = re.search(r"\d[\d,.]*", row["amount"]) if isinstance(row["amount"], str) else None
        if figure and (not isinstance(row["date"], str) or re.fullmatch(r"\d{4}", row["date"])):
            month, sid = date_elsewhere(r, x["date"], ids, log, f"capital {x['company']}", figure=figure.group(0), text=x["company"])      # chain 875: its name ties the passage too
            if month:
                row["date"], ids = month, ids + [sid]
                row["sources"] = ids
        if not isinstance(row["investors"], str) and (
                re.search(r"\b(?:DOE|Department of Energy)\b", f"{row['kind']}")      # the round's own name says who pays
                or (re.search(r"\b(?:DOE|Department of Energy|Energy Department|Loan Programs Office)\b", asked_payer)
                    and re.search(r"\b(?:DOE|Department of Energy|Energy Department|Loan Programs Office|federal loan)\b", f"{row['kind']} {' '.join(r.texts_of(ids))}", re.I))):
            row["investors"] = "U.S. Department of Energy"
        if isinstance(row["investors"], str) and re.match(r"(?:the )?conversion of\b", row["investors"], re.I):      # chain 975: SAFEs that turn into shares are no investor
            row["investors"] = cell("", r, ids, lambda *_: None, "capital investors")
        if not isinstance(row["investors"], str) and figure:
            lead, sid = lead_from_page(r, row["company"], figure.group(0), ids)
            if lead:
                row["investors"] = lead
                log(f"    capital {row['company']}: its lead investors from the cited passage of {sid} that names it and its amount ({lead[:60]!r})")
        if isinstance(row["kind"], str) and re.fullmatch(r"(?:Early|Later|Late)[ -]Stage VC|Seed Round|Angel(?: \(individual\))?|Accelerator/Incubator", row["kind"].strip(), re.I):
            # chain 825 (run 16eda3: Prometheus Hyperscale's "Early Stage VC" from a data vendor's page beside its Form D):
            # a data vendor's deal class is not a round's name. A row with an SEC Form D among its sources is named as the
            # filing names it; else as a round whose name its sources do not give
            formd = any(re.search(r"form ?d\b|formd", f"{x.get('title', '')} {x.get('url', '')}", re.I) for x in r.sources.values() if x["id"] in ids)
            named_ = next((t_ for t_ in r.texts_of(ids) if re.search(rf"\b{re.escape(row['kind'].split()[0])}\b(?:[- ]stage)?[^.]{{0,40}}\bround\b", t_, re.I)), "") if re.match(r"Seed", row["kind"], re.I) else ""
            new_kind = "Exempt private placement (Form D)" if formd else "Seed round" if named_ else "Funding round (its name not stated)"
            log(f"    capital {row['company']}: the round's name {row['kind']!r} is a data vendor's deal class; written as {new_kind!r}")
            row["kind"] = new_kind
        used.update(ids)
        rounds.append(row)
    # session 14500 (the verdict on run d29458): a financing the model gave as two rows (USD 368 million from backers,
    # USD 275 million from the DOE) lost both, because the cited page writes their sum ("Raises $643 Million"). Rows of
    # one company and one month that were left out for their amounts are written as one row when a cited passage holds
    # the sum of the amounts beside the currency; the row names no payer
    groups = {}
    for at, x, ids, asked in parts:
        groups.setdefault((" ".join(sorted(tb.corp_keys(x["company"]))), iso_of(x["date"])[:7], x["currency"]), []).append((at, x, ids, asked))
    added = 0
    for (_, month, cur), group in groups.items():
        sizes = [re.fullmatch(r"(\d[\d,]*(?:\.\d+)?) (million|billion)", asked.strip()) for _, _, _, asked in group]
        if len(group) < 2 or not all(sizes) or len({m.group(2) for m in sizes}) != 1:
            continue
        total = f"{sum(float(m.group(1).replace(',', '')) for m in sizes):g} {sizes[0].group(2)}"
        ids = list(dict.fromkeys(i for _, _, ids_, _ in group for i in ids_))
        x = dict(group[0][1], amount=total, sources=ids)
        if tb.amount_in_currency(r, x, log) != total or not isinstance(cell(amount_words(total, cur), r, ids, log, f"capital {x['company']}, the sum"), str):
            continue
        date = date_as_sourced(r, x["date"], ids)
        lead = re.split(r":\s+|\s+\(|;\s+", _REMARK.sub("", clean(x["kind"])), maxsplit=1)[0]
        kind, _ = only_confirmed(r, lead, ids, log, f"capital {x['company']} round")
        row = {"date": date or {"missing": "not_confirmed", "note": NOTE["not_confirmed"]}, "company": _REMARK.sub("", clean(x["company"])), "kind": kind or "Funding",
               "amount": amount_words(total, cur), "investors": cell("", r, ids, log, "capital investors"), "sources": ids}
        log(f"    capital {x['company']}: {len(group)} rows left out for their amounts are written as one: their sum ({total} {cur}) stands in a cited passage")
        rounds.insert(group[0][0] + added, row)
        added += 1
        used.update(ids)
    cap_ids =sorted({i for x in rounds for i in x["sources"]})
    # session 14500: each company with its status and, for one that is not listed, its latest round where a source gives it
    sec = tb.sec_listed()
    players = []
    for p in m2["incumbents"]["players"]:
        ids = keep(p["sources"])
        if not ids:
            continue
        name = clean(p["name"])
        keys = tb.corp_keys(re.sub(r"\(.*?\)", " ", name))
        listed = any(k in sec for k in keys)
        if not listed:
            # a listed company named by its short name ("Honeywell" for Honeywell International): the one issuer of the SEC
            # list whose name begins with it, for a name of eight letters or more; two issuers decide nothing
            for k in keys:
                # only when what follows the name is a general word ("Centrus Energy", "Honeywell International"): "Radiant"
                # is not Radiant Logistics
                starts = [s for s in sec if s.startswith(k + " ") and set(s[len(k):].split()) <= _GENERAL_WORDS] if len(k) >= 6 else []
                if len(starts) == 1:
                    listed = True
                    log(f"    company {name}: the SEC list of tickers has one issuer whose name begins with it ({starts[0]!r}: {sec[starts[0]][:40]})")
        status = clean(p.get("status", ""))
        status = "" if status == "Not stated" or status not in STATUSES else status
        found = (getattr(r, "status_found", None) or {}).get(name)
        if not status and found and keep(found["sources"]):
            # chain 845: a page of the status pass says what the company is; a ticker it gives goes to the SEC list's check
            status = found["status"]
            ids = list(dict.fromkeys(ids + keep(found["sources"])))
            if found.get("ticker") and not clean(p.get("ticker") or ""):
                p = dict(p, ticker=found["ticker"])
            if found.get("owner") and status == "Subsidiary" and found["owner"].lower() not in clean(p.get("value") or "").lower():
                p = dict(p, value=clean(p.get("value") or "").rstrip(".") + f". Its owner is {found['owner']}.")      # the schema: the owner named in value
            log(f"    company {name}: status from the status pass: {status or 'its ticker ' + found.get('ticker', '')} [{', '.join(found['sources'])}]")
        if keys & _GOVERNMENT:      # a federal body whose bonds are on the SEC's list
            status = "Government"
        # chain 905 (time to connect run 5b0781: "Google-backed Tapestry", the interconnection software of Alphabet's X,
        # stood as Tapestry, Inc., TPR, the maker of Coach bags, by its name alone): a company a cited passage calls
        # "<someone>-backed" is a backed company, not the listed namesake; no ticker and no listed status by its name
        backed = backed_namesake(name, r)
        if backed and (listed or clean(p.get("ticker") or "") or status == "Public"):
            log(f"    company {name}: a cited passage calls it {backed!r}; not the listed company of that name: no ticker, no status by the name")
            listed, status, p = False, "" if status == "Public" else status, dict(p, ticker="")
        ticker = re.sub(r"^(?:NYSE|NASDAQ|Nasdaq|NYSEAMERICAN|AMEX|TSX|LSE|ASX)\s*:\s*", "", clean(p["ticker"]))      # chain 825: "NYSE: BEP"
        if status != "Subsidiary" and (listed or ticker):
            # chain 845 (nuclear run 922863: Georgia Power stood as "GPJA, Public"; GPJA is a note of Georgia Power, which
            # Southern Company owns): a company a cited passage calls a subsidiary of another is a subsidiary, whatever
            # security of its own the SEC list holds
            owned = owned_by(name, r)
            if owned:
                log(f"    company {name}: a cited passage says another company owns it ({owned[:110]!r}); status Subsidiary")
                status = "Subsidiary"
        jv = joint_venture(name, r) if status == "Subsidiary" else ""
        if jv:
            # chain 930 (C28, both readers of LNG try 2 of chain 930: Cameron LNG and Golden Pass, joint ventures, written
            # "Subsidiary"): a company a cited passage calls a joint venture is Private, its owners named in value
            log(f"    company {name}: a cited passage calls it a joint venture ({jv[:110]!r}); status Private, not Subsidiary")
            status = "Private"
        if not status and (listed or ticker) and operating_utility(name):
            # the same run, where no passage said who owns Georgia Power: an operating utility named for its state or
            # region is not made Public by a security of its own on the SEC list (its notes trade; its shares are its
            # parent's). With no status from a source the row is left out below, and what it did stays in the year's list
            log(f"    company {name}: an operating utility named for its state or region; the SEC list's {ticker or 'issuer'} is not taken as its listing")
            listed, ticker = False, ""
        if listed and not ticker:
            # chain 825 (run fec0ae: Fluence, found on the SEC list as Fluence Energy, stood as Public with no ticker): the
            # ticker the SEC list gives the issuer it matched
            hit = next((sec[k] for k in keys if k in sec), None) or next((sec[s_] for k in keys for s_ in sec if s_.startswith(k + " ")
                                                                           and set(s_[len(k):].split()) <= _GENERAL_WORDS and len(k) >= 6), None)
            first = (hit or "").split()[0] if hit else ""
            if first and tb.TICKER.fullmatch(first):
                ticker = first
                log(f"    company {name}: ticker {first} from the SEC list of tickers")
        if status == "Subsidiary" and (listed or ticker):
            # chain 825 (run 53088e): Tapestry, a Google X project, was given Tapestry Inc.'s ticker TPR because the two share
            # a name; a company the notes say another owns has no ticker of its own and is not made public by a name
            log(f"    company {name}: the notes say another company owns it; no ticker ({ticker or 'the SEC issuer of the same name'}) is taken for it")
            listed, ticker = False, ""
        ticker = ticker if tb.TICKER.fullmatch(ticker) and ticker.upper() not in ("NA", "NONE", "TBD") else ""
        ticker = re.sub(r"-P[A-Z]?$", "", ticker)      # a preferred share's ticker (PCG-PE) names the company's common one
        # a government body or a state-owned company whose bonds trade (the Tennessee Valley Authority) is not a public
        # company: the SEC list decides only between Public and Private, or where the notes gave no status
        if (listed or ticker) and status in ("Government", "State-owned", "Nonprofit"):
            ticker = ""
        elif (listed or ticker) and status != "Public":
            log(f"    company {name}: status {status!r} -> 'Public' ({'the SEC list of tickers has it on an exchange' if listed else 'its ticker ' + ticker + ' is in the SEC list'})")
            _SAID_STATUS[name] = status
            status = "Public"
        elif status == "Public" and not (listed or ticker):
            # "Public" with no ticker and no issuer on the SEC list is a guess (a run of 6 December gave it to Orano, which
            # the French state owns): no status is written
            log(f"    company {name}: status 'Public' with no ticker and no issuer on the SEC list; no status is written")
            status = ""
        # a line that says only that a page lists the company says nothing of what it does: the row is left out
        if (re.match(r"(?:Listed|Named|Included|Mentioned|Featured|Cited|Appears|Identified|Tracked)\b[^.]{0,40}\b(?:in|among|on|as|by)\b", clean(p["value"]))
                and len(clean(p["value"]).split()) <= 16) or re.match(r"(?:Not described|No description|Not stated|Nothing)\b", clean(p["value"])):
            log(f"    company {name}: its line says only where it is listed ({clean(p['value'])[:80]!r}); the row is left out")
            continue
        row = {"name": name, "kind": clean(p["kind"]), "ticker": ticker, "metric": clean(p["metric"]) or "Role in the niche",
               "value": C(p["value"], ids, f"company {name}"), "as_of": iso_of(p["as_of"]),
               "sources": ids, "status": status}
        if isinstance(row["value"], str):
            row["value"] = re.sub(r"(?<=[A-Za-z])\.\.$", ".", row["value"])      # "Subsidiaries of Southern Co.."
        if not isinstance(row["value"], str):
            # the final round of 6 December lost Centrus from an enrichment report this way (one figure, "up to 20%", in
            # no cited passage): what the line says before its first figure stays, when that is a statement of its own
            lead = re.split(r",?\s+(?:and|while|with|which|after|where)\s+(?=[^,;]*\d)|;\s*|\s*\(", _REMARK.sub("", clean(p["value"])), maxsplit=1)[0].strip(" ,")
            if len(lead.split()) >= 4 and not re.search(r"\d", lead) and not NOT_SHOWN_TEXT.search(lead):
                row["value"] = lead.rstrip(".") + "."
                log(f"    company {name}: its line's figure is in no cited passage; the line is kept up to that figure: {row['value'][:100]!r}")
        if not isinstance(row["value"], str):
            # the run written from kept research lost NextEra this way ("Restarting the 615 MW Duane Arnold plant ..."): a
            # size written as a modifier before the thing it sizes is taken out, and the line is read again
            bare = re.sub(r"\b\d[\d,.]*[- ]?(?:MWe?|GWe?|kW|megawatts?|gigawatts?)[- ]+(?=[A-Z])", "", _REMARK.sub("", clean(p["value"])))
            # chain 825 (run 1a6cba lost Constellation and Southern Company this way: "... uprates at plants in Illinois,
            # Maryland and Pennsylvania that would add nearly 1.1 GWe"): a closing clause that only sizes what the line
            # already said ("that would add ...", "totalling ...") is taken out with its figure
            bare = re.sub(r",?\s+(?:(?:that|which) (?:would |will |also )*(?:add|bring|return|total)s?\b|adding\b|totall?ing\b|to add\b)(?:[^.;]|\.(?=\d))*\d(?:[^.;]|\.(?=\d))*", "", bare)
            if bare != _REMARK.sub("", clean(p["value"])):
                again = C(bare, ids, f"company {name}, read again without its size")
                if isinstance(again, str) and len(again.split()) >= 4:
                    row["value"] = again
                    log(f"    company {name}: its line is kept without a size no cited passage holds: {again[:100]!r}")
        if not isinstance(row["value"], str):
            log(f"    company {name}: nothing of its line is in a cited passage; the row is left out")
            continue
        if re.match(r"(?:Its|Their) ", row["value"]):      # chain 825: a line read alone names whose it is
            row["value"] = re.sub(r"\s*\([^)]*\)$", "", name) + "'s " + row["value"].split(" ", 1)[1]
        asked = clean(p.get("latest_round", ""))
        if status != "Public":
            rids = keep(p.get("latest_round_sources"))
            if asked and re.search(r"\d", asked):      # session 14500: read in the run's established pages that state it, and the company's own
                rids = resourced(r, name, _REMARK.sub("", asked), rids, "", log, f"company {name} latest round")
                rids = rids + [i for i in ids if i not in rids]
            rids = rids or ids
            if asked and re.match(r"(?:Early|Later|Late)[ -]Stage VC\b", asked, re.I):
                # chain 825 (both readers of datacenter try 2: Prometheus Hyperscale's row said "Early Stage VC" beside its
                # Capital row's Form D): a data vendor's deal class is not a round's name
                cap_row = next((x for x in rounds if x.get("company") == name and isinstance(x.get("kind"), str)), None)
                new_ = re.sub(r"^(?:Early|Later|Late)[ -]Stage VC", cap_row["kind"] if cap_row else "Funding round (its name not stated)", asked, flags=re.I)
                log(f"    company {name}: its latest round {asked[:60]!r} names a data vendor's deal class; written {new_[:60]!r}")
                asked = new_
            if asked and asked.lower() not in ("not disclosed", "none", "n/a", "not stated", "unknown"):
                got, _ = only_confirmed(r, _REMARK.sub("", asked), rids, log, f"company {name} latest round")
                row["round"] = got or {"missing": "not_confirmed", "note": NOTE["not_confirmed"]}
                if got:
                    row["sources"] = list(dict.fromkeys(ids + rids))
                    if not status and tb.VENTURE.search(got):      # a venture round and no listing: a private company
                        row["status"] = "Private"
            else:
                row["round"] = {"missing": "not_disclosed", "note": NOTE["not_disclosed"]}
        elif asked:
            log(f"    company {name}: a listed company; its round {asked[:80]!r} is not written")
        players.append(row)
    # session 14500: a company's latest round and its Capital row say the same thing: where the confirmed round names
    # the lead investors or the month and the row lacks them, the row takes them (the amount ties the two)
    for row in rounds:
        figure = re.search(r"\d[\d,.]*", row["amount"]) if isinstance(row["amount"], str) else None
        for p in players:
            got = p.get("round")
            if not (figure and isinstance(got, str) and figure.group(0).rstrip(".,") in got and tb.corp_keys(row["company"]) & tb.corp_keys(p["name"])):
                continue
            # chain 825 (storage try 1: "T. Rowe Price" written "T"): an initial's or a company suffix's full stop is not a sentence's end
            # chain 905 (both readers of storage try 2: "Expanded debt facility, USD 325 million, June 2026, with Nuveen Energy
            # Infrastructure Credit, ..." in the Companies row, "not disclosed" in its Capital row): ", with" and a name is a lead too
            lead = re.search(r"(?:\b(?:(?:co-)?led by|from|with investors including)|,\s+with(?= [A-Z])) ((?:\b[A-Z]\.|\b(?:Inc|Co|Corp|Ltd|Jr|St)\.|\.(?=\d)|[^.;])+)", got)
            if lead and re.match(r"lenders\b[^,;]*\bnot name\b", lead.group(1)):      # chain 975 (LNG: "lenders the filing does not name, about USD 1")
                lead = None
            by_ = re.search(r", (arranged by [^.;]+)$", got)      # chain 975 (EV: WattUp's facility, "arranged by Founders First Advisory", once "from arranged by")
            if not lead and by_ and not isinstance(row["investors"], str):
                row["investors"] = by_.group(1).strip()
            if lead and not isinstance(row["investors"], str):
                row["investors"] = lead.group(1).strip()
                log(f"    capital {row['company']}: its investors from the company's confirmed round ({row['investors'][:60]!r})")
            when = re.search(r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d\b", got)
            if when and not isinstance(row["date"], str) and iso_of(when.group(0)):
                row["date"] = iso_of(when.group(0))
                log(f"    capital {row['company']}: its date from the company's confirmed round ({row['date']})")
    # chain 825 (run 53088e: "| [not confirmed] | TAR | Seed round | 27 million USD | [not disclosed] |"): a Capital row with
    # no date a source gives is not a row a reader can place; it is left out, as the verdicts of round 9 asked of blank cells
    for x in [x for x in rounds if isinstance(x.get("date"), dict)]:
        log(f"    capital {x['company']}: no cited source dates it; the row is left out")
        _ROWS_GONE.append(x["company"])      # chain 875: the Capital lead names no company whose row is left out
    rounds[:] = [x for x in rounds if not isinstance(x.get("date"), dict)]
    # chain 825 (run 6dd2ca: "| 2026 | Vistra Corp. | Funding | [not disclosed] | [not disclosed] |", and power purchase
    # agreements with no amount as Capital rows): a row is money raised, with its month; an agreement to buy power is an
    # event of the twelve months, not a round; a row with neither amount nor investor, or dated by its year alone, goes
    listed_now = {p["name"] for p in players if p.get("status") == "Public"}

    def _listed_round(x):
        # chain 825 (run 898a0e: "| 2026-12 | Applied Digital | Funding | 1.49 billion USD | [not disclosed] |", a listed
        # company): the bar's line 3, no listed company given a round; its debt or its offering is named as such, or left out
        keys = tb.corp_keys(re.sub(r"\(.*?\)", " ", x["company"]))
        listed = bool(keys & set(sec)) or any(tb.corp_keys(n) & keys for n in listed_now)
        if re.match(r"(?:an? )?(?:[\w-]+ ){0,4}(?:facility|notes?|loans?|bonds?)\b", str(x.get("kind", "")), re.I):
            return False      # chain 975: OPAL's preferred stock facility, whatever it repays, is a listed company's own financing
        return listed and not _PUBLIC_MONEY.search(str(x.get("kind", ""))) and bool(re.fullmatch(r"(?:Funding|Financing)?", str(x.get("kind", "")).strip()) or tb.VENTURE.search(str(x.get("kind", ""))) or re.search(r"\bround\b", str(x.get("kind", "")), re.I))

    def _no_row(x):
        if re.fullmatch(r"\d{4}", str(x.get("date", ""))):
            return "it is dated by its year alone"
        if not isinstance(x.get("amount"), str) and not isinstance(x.get("investors"), str):
            return "it gives neither an amount nor an investor"
        if not isinstance(x.get("amount"), str) and re.search(r"\b(?:purchase|offtake|supply|tolling|service) agreement|\bagreement\b|\bcontract\b", str(x.get("kind", "")), re.I) and not re.search(r"\b(?:merger|merge|acqui\w+|combination)\b", str(x.get("kind", "")), re.I):      # chain 975: SUNation's agreement to merge with Suniva
            return "it is an agreement to buy power or a service, with no money raised"
        if _listed_round(x):
            return "a listed company is given a round"
        return ""
    for x in rounds:
        if re.fullmatch(r"\d{4}", str(x.get("date", ""))) and getattr(r, "store_rows", None):      # chain 975: the store's event of it has its month
            fig = re.search(r"\d[\d,.]*\d|\d", x["amount"]) if isinstance(x.get("amount"), str) else None
            y = next((y for y in getattr(r, "year_events", None) or [] if fig and y["date"][:4] == x["date"] and fig.group(0) in y["what"] and opens_with_company(y["what"], x["company"])), None)
            if y:
                x["date"], x["sources"] = y["date"][:7], list(dict.fromkeys(x["sources"] + list(y["ids"])))
        why = _no_row(x)
        if why:
            log(f"    capital {x['company']}: {why}; the row is left out")
    rounds[:] = [x for x in rounds if not _no_row(x)]
    # session 14500 (the verdict on run d29458: Kairos Power's round read "not confirmed" beside a page titled "Raises
    # $643 Million"): a company that is not listed and has no confirmed round takes it from its own Capital row, when
    # that row is not public money alone: the row's name, amount and month
    for p in players:
        if p["status"] == "Public" or isinstance(p.get("round"), str):
            continue
        mine = [row for row in rounds if isinstance(row["amount"], str) and tb.corp_keys(row["company"]) & tb.corp_keys(p["name"])
                and not re.search(r"\b(?:loans?|grants?|awards?|cost-shared?)\b", row["kind"], re.I)
                and not (isinstance(row["investors"], str) and re.search(r"Department of Energy", row["investors"]))]
        mine.sort(key=lambda row: row["date"] if isinstance(row["date"], str) else "", reverse=True)
        if mine:
            row = mine[0]
            amount = re.sub(r"^((?:(?:up to|more than|over|about|nearly|almost|at least|approximately) )*)(.*) USD$", r"\1USD \2", row["amount"])
            p["round"] = ", ".join(x for x in (row["kind"], amount, iso_in_words(row["date"][:7]) if isinstance(row["date"], str) else "") if x)
            p["sources"] = list(dict.fromkeys(p["sources"] + row["sources"]))
            log(f"    company {p['name']}: its latest round from its own Capital row: {p['round'][:100]!r}")
    # chain 875 (reader B of nuclear try 8: "Alva Technologies ... not disclosed" while the stage's rounds check can find its
    # Series A of USD 33 million; both readers of datacenter try 5: Emerald AI's and TAR's Series A in no table): a company
    # that is not listed and has no round takes its latest from the stage's line of a private round that names it, with the
    # line's pages; the next rule writes its Capital row
    for p in players:
        if p["status"] == "Public" or isinstance(p.get("round"), str):
            continue
        # chain 975 (geothermal try 0: "NV Energy | Series B | 180 million USD", Quaise's round, whose event names NV Energy):
        # a company whose round the store settles, or for which it says none applies, takes none from a line
        x_ = st_.match(p["name"], getattr(r, "store_rows", None) or [], tb.corp_keys)
        if x_:      # uranium try 3: General Matter, whose round the store looked for and did not find, took Antares' Series D from a line that names it as a supplier
            continue
        got = stage_round(p["name"], getattr(r, "year_events", None) or [])
        if got:
            p["round"], ids_, actor_ = got
            if actor_ and actor_.lower() != p["name"].lower() and tb.corp_keys(actor_) & tb.corp_keys(p["name"]) and not re.search(r"\d", actor_):
                # readers of nuclear try 8: "Alva Technologies" is Alva Energy, as its own release names it
                log(f"    company {p['name']}: named as the stage's line of its round names it: {actor_!r}")
                p["name"] = actor_
            p["sources"] = list(dict.fromkeys(p["sources"] + ids_))
            log(f"    company {p['name']}: its latest round from the stage's line: {p['round'][:100]!r}")
    # chain 845 (nuclear run 655576: Alva Energy's row said "Series A, USD 33 million, February 2026, led by Playground
    # Global" under a Capital lead that said "No private round is among them"): a company's confirmed round with its
    # amount and its month, of the last twelve months, that no Capital row holds is a Capital row, on the same sources
    for p in players:
        got = p.get("round")
        if p["status"] == "Public" or not isinstance(got, str) or any(tb.corp_keys(row["company"]) & tb.corp_keys(p["name"]) for row in rounds):
            continue
        row = round_row(p["name"], got, p["sources"])
        from_ = (dt.date.today() - dt.timedelta(days=365)).isoformat()
        if row and row["date"] == from_[:7]:
            # home solar try 5: Haven's round "in December 2025", of 9 December by its page, in a table that starts on the 22nd
            y_, m_ = int(from_[:4]), MONTHS[int(from_[5:7]) - 1]
            cell_ = next((str(x_.get("round_date") or "") for x_ in getattr(r, "store_rows", None) or [] if x_["name"] == p["name"]), "")
            days_ = [int(d_) for t_ in r.texts_of(row["sources"]) for d_ in re.findall(rf"\b(?:{m_}|{m_[:3]})\.? (\d{{1,2}}), {y_}\b", t_)] + ([int(cell_[8:])] if len(cell_) == 10 and cell_[:7] == from_[:7] else [])
            if days_ and max(days_) < int(from_[8:]):
                log(f"    capital {p['name']}: its round is of {max(days_)} {m_} {y_}, before the twelve months; no Capital row")
                continue
        if row and row["date"] >= from_[:len(row["date"])]:
            rounds.append(row)
            rounds.sort(key=lambda x: x["date"] if isinstance(x["date"], str) else "", reverse=True)
            used.update(row["sources"])
            log(f"    capital {p['name']}: no Capital row held its confirmed round; a row is written from it: {got[:100]!r}")
    if getattr(r, "store_rows", None):
        rounds = st_.capital(rounds, r.store_rows, tb.corp_keys, (dt.date.today() - dt.timedelta(days=365)).isoformat(), {"missing": "not_disclosed", "note": NOTE["not_disclosed"]}, log)
        used.update(i for x in rounds for i in x["sources"])
    rounds = part_of_larger(rounds, r.texts_of, log)
    # the owner's bar: each company with its true status. With six or more whose status a source or the SEC's list
    # gives, a company left without one is not shown.
    # the verdict on the final round of 6 December: Global Laser Enrichment's row said "jointly-controlled venture between
    # Silex (51%) and Cameco (49%)" and had no status. A row's own confirmed line states it: a venture two companies own
    # is privately held; a company another owns is a subsidiary
    for p in players:
        line = f"{p.get('kind') or ''} {p['value'] if isinstance(p.get('value'), str) else ''}"
        if not p["status"] and re.search(r"\bjoint(?:ly)?[- ](?:controlled |owned )?venture\b|\bjointly owned\b", line, re.I):
            p["status"] = "Private"
            log(f"    company {p['name']}: no status given; its own line says a joint venture: Private")
        elif not p["status"] and re.search(r"\b(?:subsidiary|unit|division|affiliate) of\b|\bwholly[- ]owned by\b", line, re.I):
            p["status"] = "Subsidiary"
            log(f"    company {p['name']}: no status given; its own line names its owner: Subsidiary")
    if sum(1 for p in players if p["status"]) >= 4:      # chain 825: was 6
        for p in [p for p in players if not p["status"]]:
            log(f"    company {p['name']}: no source states its status; the row is left out")
            _ROWS_GONE.append(p["name"])      # chain 905: and the Companies lead names it no more
        players = [p for p in players if p["status"]]
    # chain 905 (both readers of time to connect try 1: "two of the six companies are grid operators", and try 2 called
    # PJM private): a grid operator is the market a niche's companies work in, not one of them; it is not a row
    grid_op = re.compile(r"\b(?:grid operator|system operator|regional transmission organi[sz]ation|independent system operator|RTO|ISO|regulator)\b", re.I)
    # time to connect try 3: the Federal Energy Regulatory Commission stood as a company, status "Government"
    not_firm = lambda p: bool(grid_op.search(f"{p.get('kind') or ''}") or (p.get("status") or "") == "Government")      # noqa: E731
    for p in [p for p in players if not_firm(p)]:
        log(f"    company {p['name']}: a grid operator or a government body, the market the companies work in, not a company of it; not a row")
        _ROWS_GONE.append(p["name"])
    players = [p for p in players if not not_firm(p)]
    # chain 905 (reader a of curtailment try 1: AES "as of 2023", from a blog of 2023, stood as listed on the NYSE a fortnight
    # after its sale took it private): a company whose row the pages date two years or more before the run, with no
    # round, says nothing of the last twelve months; it is not a row
    year_ = dt.datetime.now(dt.timezone.utc).year
    old_ = [p for p in players if re.match(r"(?:19|20)\d\d", str(p.get("as_of") or "")) and int(str(p["as_of"])[:4]) <= year_ - 2
            and not re.search(r"\d", str(p.get("latest_round") or ""))]
    for p in old_:
        log(f"    company {p['name']}: its row is as of {p['as_of']}, two years or more before the run, with no round; not a row")
        _ROWS_GONE.append(p["name"])
    players = [p for p in players if p not in old_]
    aside_ = {x["name"] for x in st_.aside(getattr(r, "store_key", "") or "")["companies"]}
    for p in [p for p in players if any(set(tb.corp_keys(p["name"])) & set(tb.corp_keys(n_)) for n_ in aside_)]:      # time to connect try 6: Pattern Energy, back from another niche's list
        log(f"    company {p['name']}: left aside for this niche in aside.json; not a row")
        players = [q for q in players if q is not p]
    players = st_.stand(players, getattr(r, "store_rows", None), tb.corp_keys, log, asked=m2["incumbents"]["players"], said=_SAID_STATUS, listed=lambda n_: st_.unlisted(r, n_, tb.sec_listed(), tb.corp_keys))      # chain 975: a checked cell stands
    inc_ids = sorted({i for p in players for i in p["sources"]})
    risks = []
    for x in m2["risks"]["risks"]:
        ids = keep(x["sources"])
        if not ids and x["sources"] and re.search(r"\d", x["how_it_breaks_the_thesis"]):
            # session 14500: its pages are not read today (the blocked list grew). It stays only when other pages of the
            # run hold its figures and one of them names its subject
            how, _ = only_confirmed(r, x["how_it_breaks_the_thesis"], ids, log, "risk, its pages not read today")
            who = subject_of(x["how_it_breaks_the_thesis"])
            if not (how and ids and who and re.search(rf"\b{re.escape(who)}\b", " ".join(r.texts_of(ids)))):
                log(f"    risk: its pages are not read today and no other page of the run holds it; left out: {clean(x['risk'])[:80]!r}")
                continue
        how, _ = only_confirmed(r, x["how_it_breaks_the_thesis"], ids, log, "risk") if ids else ("", 0)
        if ids and not how:
            # session 14500: three of six risks were lost whole for one figure each ("..., which expires in 2032"): what
            # the line says before that figure stays when it is a statement of its own
            how = lead_confirmed(r, x["how_it_breaks_the_thesis"], ids, log, "risk, up to a figure no source holds")
            if how:
                log(f"    risk {clean(x['risk'])[:60]!r}: kept up to the figure no cited passage holds: {how[:100]!r}")
        if ids and how:
            not_known, _ = only_confirmed(r, x["not_known"], ids, log, "risk, not known")      # session 14500: held to the same check
            if not not_known:      # chain 975 (geothermal try 3: ", about 96 MW (computed)," left the cell empty): the question without its aside
                plain_ = re.sub(r", (?:about |some |approximately )?(?:USD )?\d[\d,.]*[^,]{0,40},(?= )", "", str(x["not_known"] or ""))
                not_known = only_confirmed(r, plain_, ids, log, "risk, not known")[0] if plain_ != str(x["not_known"] or "") else ""
            # chain 825 (session 15201, the verdict on run b8277f: "Which companies will fail." stood as a risk's Not known):
            # a Not known that names nothing a reader could look for is not written
            if not_known and (len(not_known.split()) < 5 or re.fullmatch(r"(?:which|what|how many|whether)\b[^.?]{0,30}\b(?:companies|firms|players|projects)\b[^.?]{0,30}\b(?:fail|succeed|survive|win|lose)\w*[.?]?", not_known.strip(), re.I)):
                log(f"    risk {clean(x['risk'])[:60]!r}: its Not known names nothing a reader could look for; not written: {not_known!r}")
                not_known = ""
            row_ = {"risk": clean(x["risk"]), "how": how, "not_known": not_known, "sources": ids}
            if unsized_dispute(row_):
                log(f"    risk {row_['risk'][:60]!r}: one dispute whose size its sources do not give; left out")
                continue
            risks.append(row_)
    for x in risks + players:
        used.update(x["sources"])
    # session 14500: the open questions the sources leave open, each named as a question
    questions = []
    for q in (m1.get("open_questions") or [])[:6]:
        ask_ = clean(q.get("question", ""))
        if q.get("sources") and not keep(q.get("sources")):      # session 14500: every page it cited is off the list of pages read
            log(f"    open question: none of its pages is read today; left out: {ask_[:100]!r}")
            continue
        if re.search(r"\d", ask_):      # a question that states a figure is held to the same check
            whole_, (ask_, _) = ask_, only_confirmed(r, ask_, keep(q.get("sources")), log, "open question")
            if not ask_:      # chain 975 (geothermal try 3: "... over a contract of 15 years or more?" lost whole for its last words)
                short_ = re.sub(r",? (?:over|for|across|during|within|by|after) [^,?]*\d[^,?]*\?$", "?", whole_)
                ask_ = only_confirmed(r, short_, keep(q.get("sources")), log, "open question")[0] if short_ != whole_ and len(short_.split()) >= 6 else ""
        if not ask_:
            continue
        why = T(q.get("why_open", ""), q.get("sources"), "open question")
        if not why["text"] or why["text"] == "not confirmed":
            again_ = last_year_words(q.get("why_open", ""), [s_.get("points") for s_ in series.values()], dt.date.today().year)
            if again_ != q.get("why_open", ""):
                why = T(again_, q.get("sources"), "open question")
        if q.get("sources") and not why["sources"]:      # session 14500: every page it cited is off the list of pages read
            log(f"    open question: none of its pages is read today; left out: {ask_[:100]!r}")
            continue
        if not why["text"] or why["text"] == "not confirmed":
            # chain 825 (both readers of run 898a0e: "open questions with nothing under them"): a question whose every
            # reason was cut by the number check says nothing a reader can follow, and is left out
            log(f"    open question: its explanation was cut whole; left out: {ask_[:100]!r}")
            continue
        questions.append({"question": ask_, "why": why})
    # chain 930: a question about a procedure, one dispute or one project's next step is left out while two of the
    # market stand (procedural_question)
    of_market = [q for q in questions if not procedural_question(q["question"])]
    if len(of_market) >= 2:
        for q in questions:
            if procedural_question(q["question"]):
                log(f"    open question: about a procedure, not the market; left out: {q['question'][:100]!r}")
        questions = of_market
    # chain 905 (reader b of time to connect try 1: "Open questions:" stood empty, every reason cut by the checks): with
    # fewer than two left, a risk's Not known that is already a question (How, What, Which, When, Will ...) is one, its
    # reason the risk's own checked line, on the risk's sources
    for x in risks:
        if len(questions) >= 2:
            break
        nk = (x.get("not_known") or "").strip()
        # "Whether the rulemaking will change study capacity." is the question "Will the rulemaking change study capacity?"
        nk = nk.split(";")[0].strip()
        wh = re.match(r"Whether (.{8,}?) will (.+?)[.?]?$", nk)
        if wh:
            nk = f"Will {wh.group(1)} {wh.group(2)}?"
        if any(len(scope_words(nk) & scope_words(q["question"])) >= 4 for q in questions):
            continue      # the same subject as a question already standing
        if not re.match(r"(?:How|What|Which|When|Who|Will|Would|Does|Do|Is|Are|Can)\b", nk) or any(nk.rstrip(".?") in q["question"] for q in questions):
            continue
        if procedural_question(nk):      # chain 930: LNG try 10's "What form will ... take when it is final?" came this way
            continue
        ask_ = nk.rstrip(". ") + ("" if nk.endswith("?") else "?")
        questions.append({"question": ask_, "why": {"text": x["how"], "sources": x["sources"]}})
        log(f"    open question: fewer than two stood; a risk's Not known is one: {ask_[:100]!r}")
    # session 14500: the sentence above the actions is the one written from the notes; the pick's own sentence restated
    # the niche ("... niche encompasses regulatory approvals ...") and is no longer asked for
    policy = {"fact": clean(m1.get("policy_fact", "")), "actions": []}
    if policy["fact"] and keep(m1.get("policy_fact_sources")):      # chain 975: the one sentence of a report that named no page
        policy["fact_sources"] = keep(m1["policy_fact_sources"])
    if pol is not None and len(pol):
        by = {x["event_id"]: x for x in pol.to_dict("records")}
        reads = read_table("policy_reads")
        read_by = {x["event_id"]: x for x in reads.to_dict("records")} if reads is not None and "event_id" in reads.columns else {}
        dockets = set()
        for x in chosen.get("actions") or []:
            p = by.get(x.get("event_id"))
            # session 14500: at most ten, and one a docket (a title up to its second semicolon names the docket)
            docket = ";".join(clean(p.get("title", "")).lower().split(";")[:2]) if p else ""
            if p and (len(policy["actions"]) >= 10 or docket in dockets):
                continue
            dockets.add(docket)
            # chain 825 (both verdicts on nuclear try 2: "the DOE loans appear three times"): an agency's release of a
            # loan or award the Capital table already shows, by its amount, is not listed again under Policy
            shown = {round(a, 1) for row in rounds if isinstance(row.get("amount"), str) for a in usd_amounts(row["amount"])}
            if p and shown & {round(a, 1) for a in usd_amounts(clean(p.get("title", "")).lower())}:
                log(f"    policy: {clean(p.get('title', ''))[:90]!r} is a Capital row already; not listed again")
                continue
            # chain 825 (all four readers of storage tries 1 and 2: a complaint against ISO New England padded Policy in a report
            # whose trends are CAISO's and ERCOT's): an action naming a grid operator that no trend, Fact or scope line names
            # is not listed
            # chain 905 (curtailment run 4d021b: the PUCT's ERCOT large-load process under Policy in a report on California):
            # ERCOT, its regulator and CAISO and SPP as well, each read with its state's name
            grid_ = re.search(r"\b(ISO New England|ISO-NE|NYISO|New York Independent System Operator|MISO|Midcontinent|PJM|ERCOT|PUCT|Public Utility Commission of Texas|CAISO|California Independent System Operator|SPP|Southwest Power Pool)\b", clean(p.get("title", "")) if p else "")
            _ALSO = {"ERCOT": "ERCOT|Texas|PUCT", "PUCT": "ERCOT|Texas|PUCT", "Public": "ERCOT|Texas|PUCT", "CAISO": "CAISO|California",
                     "California": "CAISO|California", "SPP": "SPP|Southwest Power Pool", "Southwest": "SPP|Southwest Power Pool"}
            if p and grid_ and grid_.group(1).split()[0] in _ALSO:
                said = " ".join([str(sc.get("definition", "")), geography] + [str(x_.get("item", "")) for x_ in sc.get("in_scope") or []]
                                + [f"{t['title']} {t['fact']['text'] if isinstance(t['fact'], dict) else ''}" for t in trends])
                if not re.search(rf"\b(?:{_ALSO[grid_.group(1).split()[0]]})\b", said):
                    log(f"    policy: {clean(p.get('title', ''))[:90]!r} is about {grid_.group(1)}, which no trend, scope line or the geography names; not listed")
                    continue
                grid_ = None
            if p and grid_:
                said = " ".join([str(sc.get("definition", ""))] + [str(x_.get("item", "")) for x_ in sc.get("in_scope") or []]
                                + [f"{t['title']} {t['fact']['text'] if isinstance(t['fact'], dict) else ''}" for t in trends])
                if not re.search(rf"\b{re.escape(grid_.group(1).split()[0])}", said):
                    log(f"    policy: {clean(p.get('title', ''))[:90]!r} is about {grid_.group(1)}, which no trend or scope line names; not listed")
                    continue
            # chain 875 (both readers of nuclear try 7: the NRC's draft environmental assessment for Duane Arnold stood
            # under Policy, from the policy monitor, beside the same step in the year's list): one plant's licensing
            # step is that plant's event, not policy, from the monitor as from the year's list
            # chain 905 (both readers of storage try 2: "PUCT Approves New ERCOT Process to Manage Electricity Requests from
            # Data Centers" under Policy, in a report whose scope put large-load interconnection rules out): an action whose
            # title shares two words with one of the scope's own out-of-scope lines is not listed
            out_line = next((x_ for x_ in sc.get("out_of_scope") or [] if p and scope_out(x_.get("item", ""), p.get("title", ""), scope_words(f"{niche} {sc['definition']}"))), None)
            # chain 905 (both readers of time to connect try 2: a DOE award for reconductoring lines and a Texas loan for a
            # gas plant under Policy, in a report on interconnection waits): an action whose title shares no word with the
            # niche's name, definition or in-scope lines is padding; it is not listed
            niche_sw = scope_words(f"{niche} {sc['definition']} " + " ".join(str(y_.get("item", "")) for y_ in sc.get("in_scope") or []))
            # chain 905 (LNG run a50a44: "UNITED STATES OF AMERICA DEPARTMENT OF ENERGY" as an action's title): a title in
            # capitals only is a document's letterhead, not what the document does; not listed
            if p and re.fullmatch(r"[A-Z0-9 ,.&'()-]{6,}", clean(p.get("title", ""))):
                log(f"    policy: {clean(p.get('title', ''))[:90]!r} is a letterhead, not a title; not listed")
                continue
            if p and not out_line and not ((niche_sw - _POLICY_GENERIC) & scope_words(p.get("title", ""))):
                log(f"    policy: {clean(p.get('title', ''))[:90]!r} shares no word with the niche; not listed")
                continue
            if out_line:
                log(f"    policy: {clean(p.get('title', ''))[:90]!r} is what the scope leaves out ({clean(out_line['item'])[:60]!r}); not listed")
                continue
            if p and plant_decision(f"{clean(p.get('title', ''))} {clean(x.get('why_it_matters', ''))}", ev.KINDS[5], m2["incumbents"]["players"]):
                log(f"    policy: {clean(p.get('title', ''))[:90]!r} is a regulator's step on one plant, not policy; not listed")
                continue
            if p:
                rd = read_by.get(x["event_id"], {})
                policy["actions"].append({"date": p.get("event_date", "")[:10], "agency": p.get("agency", ""), "title": clean(p.get("title", "")),
                                          "why": clean(x.get("why_it_matters", "")), "url": p.get("source_url", ""), "read": clean(rd.get("read", "") or rd.get("plain_read", ""))})
    tim = m1["timing"]
    leaned_lines = []      # chain 875: the stage's lines the report's Risks or open questions lean on (date, pages)
    if getattr(r, "year_events", None):
        # chain 845 (nuclear try 5's own list: asked for every first-rank line of the stage, the model left out a loan
        # commitment of USD 4.2 billion and an agreement the companies' table names): the stage's lines of the first
        # rank, then the second, that the model's list does not hold are added in code, each as the stage wrote it with
        # its pages, and pass every check below as the model's own lines do
        have_ = [(c.get("date", ""), set(c.get("sources") or [])) for c in tim.get("changed") or []]

        def held_(y):      # the same day where both give one, else the same month, and a page in common
            return any((d_ == y["date"] if len(d_) == 10 and len(y["date"]) == 10 else d_[:7] == y["date"][:7]) and ids_ & set(y["ids"]) for d_, ids_ in have_)
        extra_ = []
        # chain 875: a second-rank line of the last 45 days ranks with the first (events.effective_rank). Datacenter
        # try 7 (a first run): 26 lines at most before the checks, which then cut 4, left out the governor's election of
        # 3 November, ERCOT's verification of 10 December and FERC's co-location order; 80 at most here, and the list is cut
        # by weight after the checks (keep_first_rank, YEAR_MOST at most)
        for y in sorted(r.year_events, key=lambda y: (ev.effective_rank(y), [-ord(c) for c in y["date"]])):
            if y["rank"] > 2 or len(have_) >= 80:
                break
            # a line of the second rank is added only with its day: a month alone can be the month of the page that told it;
            # chain 875 (nuclear try 6: Walmart and Constellation at Dresden, stored as June 2026, was never added) unless
            # a passage of its own pages writes that month and year (a page's own date alone does not count)
            if held_(y) or (y["rank"] == 2 and len(y["date"]) < 10 and not month_in_passages(r, y)):
                continue
            extra_.append({"date": y["date"], "what": y["what"], "sources": list(y["ids"])})
            have_.append((y["date"], set(y["ids"])))
        # chain 875 (both readers of nuclear try 6: "the year's list leaves out events the report itself relies on": the
        # NRC's chilled work environment finding at Palisades stood in Risks and in no line of the list): a stage line of
        # any rank whose page a Risks row or an open question cites is added as well
        # (the row shares at least three of the line's own common words, not names: the same page also told of an
        # inspection that found no violation, which no row leaned on)
        leaned = {}
        for x in (m2.get("risks") or {}).get("risks") or []:
            for i in x.get("sources") or []:
                leaned[i] = leaned.get(i, "") + " " + " ".join(str(x.get(k_) or "") for k_ in ("risk", "how_it_breaks_the_thesis", "not_known"))
        for q in m1.get("open_questions") or []:
            for i in q.get("sources") or []:
                leaned[i] = leaned.get(i, "") + " " + str(q.get("question") or "") + " " + str(q.get("why_open") or "")
        common = lambda t: set(re.findall(r"\b[a-z]{5,}\b", t or ""))      # noqa: E731  lower-case words: no names
        leaned_ = 0
        for y in sorted(r.year_events, key=lambda y: (y["rank"], [-ord(c) for c in y["date"]])):
            if y["rank"] <= 2 or len(have_) >= 84 or held_(y) or len(y["date"]) < 7:
                continue
            if not any(len(common(y["what"]) & common(leaned[i])) >= 3 for i in y["ids"] if i in leaned):
                continue
            extra_.append({"date": y["date"], "what": y["what"], "sources": list(y["ids"])})
            have_.append((y["date"], set(y["ids"])))
            leaned_lines.append((y["date"], set(y["ids"])))
            leaned_ += 1
        if extra_:
            log(f"    last twelve months: {len(extra_)} lines of the stage's first and second rank were not in the model's list; added before the checks"
                + (f" ({leaned_} of them of the third rank, whose page the report's Risks or open questions cite)" if leaned_ else ""))
            tim = dict(tim, changed=list(tim.get("changed") or []) + extra_)
    # session 14500: what changed in the last twelve months. An event is kept when its sources are known, its date is
    # inside the twelve months that end today and is written in a cited passage (the month and year, else the year
    # alone, which is then the date shown), and its sentence holds no figure the sources do not hold. Newest first.
    today = dt.date.today()
    # chain 975 (the nine writers of the second try): with a checked store the list is the store's own lines, each once
    owned = getattr(r, "store_rows", None) and sy_.lines(getattr(r, "year_events", None) or [], {x["id"] for x in r.sources.values() if x.get("checked")},
                                                         today - dt.timedelta(days=365)) or []
    figs_ = st_.figures(getattr(r, "store_key", ""), (getattr(r, "year_events", None) or []) + (getattr(r, "older_events", None) or []), {x["id"] for x in r.sources.values() if x.get("checked")}) if owned else []
    if figs_:
        owned = [x for x in owned if not any(x["ev"] is f_["ev"] for f_ in figs_)]
        log(f"    timing: the niche's {len(figs_)} key figures of the checked store are its evidence, and not again in the year's list")
    if len(owned) >= 5:
        log(f"    last twelve months: the {len(owned)} checked events of the store's first and second rank are the list, each once with where it stands now; the writer's {len(tim.get('changed') or [])} retellings are not used")
        tim = dict(tim, changed=owned)
    else:
        owned = []
    changed = []
    store_dated = set()      # chain 975: the lines whose day is the checked store's
    # session 14500 (the verdict on run d29458: the scope left uprates out and the list held a loan for uprates): the
    # first word of each out-of-scope line, when the niche's own words do not hold it, marks an event as outside
    own_words = f"{niche} {sc['definition']} {' '.join(str(x.get('item', '')) for x in sc['in_scope'])}".lower()
    outside = [m.group(0).lower().rstrip("s") for m in (re.match(r"[A-Za-z]{6,}", clean(x["item"])) for x in sc["out_of_scope"]) if m]
    # chain 845 (storage run a58af6: "Electric vehicles" in the out lines was read as the word "electric", which the
    # Electric Reliability Council of Texas carries in its name): a first word that only qualifies the next one marks
    # nothing alone; the line is matched by its two words ("electric vehicle")
    two = {m.group(1).lower(): f"{m.group(1).lower()} {m.group(2).lower().rstrip('s')}" for m in (re.match(r"([A-Za-z]{6,})[ -]([A-Za-z]{3,})", clean(x["item"])) for x in sc["out_of_scope"]) if m}
    outside = [two.get(w + "s", two.get(w, w)) if w in _QUALIFIERS else w for w in outside]
    outside = [w for w in outside if w not in _QUALIFIERS]
    outside = [w for w in outside if w not in own_words]
    own_sw = scope_words(f"{niche} {sc['definition']}")
    for e in tim.get("changed") or []:
        ids = keep(e.get("sources"))
        date = clean(e.get("date", ""))
        if not ids and e.get("sources"):      # its page is not read today: the run's pages that name its subject and hold its figure
            ids = resourced(r, subject_of(clean(e.get("what", ""))), clean(e.get("what", "")), ids, date, log, "last twelve months")
        if not ids or not in_last_year(date, today):
            log(f"    last twelve months: {date!r} is outside the span, or the event names no known source; left out: {clean(e.get('what', ''))[:100]!r}")
            continue
        hit = next((w for w in outside if re.search(rf"\b{w}", clean(e.get("what", "")), re.I)), "")
        # chain 975 (try 0 of three niches: Ormat's purchase of Coso lost for its two batteries, Urenco's first LEU+ for
        # "building", Delfin's rupture for "pipeline"): an event of the checked store is the niche's; whether the scope
        # leaves it out is the scope call's to say, not a shared word's
        by_src = {x["id"]: x for x in r.sources.values()}
        in_store = any((by_src.get(i) or {}).get("checked") for i in ids)
        if in_store:
            hit = ""
        # chain 845 (storage run a58af6: the launch of the Extended Day-Ahead Market, which the stage ranked first, was
        # left out for the word "transmission" in its sentence): a word of the scope's out lines does not leave out an
        # event the stage ranked first
        if hit and any(y["date"][:7] == iso_of(date)[:7] and set(y.get("ids") or []) & set(ids) for y in first_ranked(r)):
            log(f"    last twelve months: its sentence holds a word of the scope's out lines ({hit}) and the stage ranked it first; it stays: {clean(e.get('what', ''))[:90]!r}")
            hit = ""
        if hit:
            log(f"    last twelve months: the scope leaves {hit}s out; left out: {clean(e.get('what', ''))[:100]!r}")
            continue
        # chain 905 (time-to-connect run f622a6: the PUCT's Batch Zero process "for large loads of 75 MW or more" listed in
        # a report whose scope put large loads out, its first word "Interconnection" being the niche's own): an event that
        # shares two words with one out line is outside it, whatever rank the stage gave it
        out_line = next((x_ for x_ in sc["out_of_scope"] if scope_out(x_.get("item", ""), e.get("what", ""), own_sw)), None)
        if out_line and not in_store:
            log(f"    last twelve months: the scope leaves out {clean(out_line['item'])[:60]!r}; left out: {clean(e.get('what', ''))[:100]!r}")
            continue
        # chain 875 (the fourth written leads pass: "The large load interconnection queue reached 474 GW by the end of July,
        # according to the cited passage."): the stage's words about its own reading are not the event's
        e = dict(e, what=_CITED.sub("", e.get("what", "")))
        what = T(e.get("what", ""), ids, "last twelve months")
        if what["text"] == "not confirmed":
            # the verdict on run d29458: "Kairos Power lined up USD 643 million ...: USD 368 million from ..." was lost whole
            # for the parts after its colon. What an event says before a colon or a bracket stands on its own
            # (and before a clause that adds a figure: "... a USD 1 billion Series B at a reported USD 6 billion valuation")
            raw = clean(e.get("what", ""))
            cuts = [m.start() for m in re.finditer(r":\s+|\s+\(|;\s+|,?\s+(?:at|with|after|following|including|while|which)\s+(?=[^.]*\d)", raw)]
            for at in reversed(cuts):
                lead = raw[:at].rstrip(" ,")
                if len(lead.split()) < 6:
                    continue
                again = T(lead + ".", ids, "last twelve months, up to a figure no source holds")
                if again["text"] != "not confirmed":
                    what = again
                    break
        asked_date = date
        mine_ = e["ev"]["date"] if e.get("ev") else store_event(r, clean(e.get("what", "")), iso_of(asked_date), ids)      # chain 975: its day as the second reader checked it
        date = mine_ or date_as_sourced(r, date, what["sources"])
        if mine_:
            store_dated.add(what["text"])
        if (not date or re.fullmatch(r"\d{4}", date)) and what["text"] and what["text"] != "not confirmed":
            figure = re.search(r"(?<![\d.,-])\d[\d,]*\.?\d*(?= (?:million|billion))", what["text"])
            month, sid = date_elsewhere(r, asked_date, what["sources"], log, "last twelve months", figure=figure.group(0) if figure else "", text=what["text"])
            if month:
                date, what = month, dict(what, sources=what["sources"] + [sid])
        if not date or not in_last_year(date, today):
            log(f"    last twelve months: the date {clean(e.get('date', ''))!r} is in no cited passage inside the span; left out: {clean(e.get('what', ''))[:100]!r}")
            continue
        if re.fullmatch(r"\d{4}", date):      # the verdict on the final round: the list ended "2026: ..." with no month
            log(f"    last twelve months: an event dated by its year alone ({date}) is left out: {clean(e.get('what', ''))[:100]!r}")
            continue
        if what["text"] and what["text"] != "not confirmed":
            changed.append(dict({"date": date, "text": what}, **({"ev": e["ev"]} if e.get("ev") else {})))
    # chain 825 (session 15201, the verdicts on runs d29458 and b8277f: rounds of the year stood in Capital and not in the
    # last twelve months): a Capital row dated inside the twelve months whose company no listed event names is offered to
    # the list in the row's own words (its company, round, amount and lead), with the row's sources
    # chain 845 (storage run b36e21: "2026-12: In December 2026, Form Energy raised USD 750 million" above a Capital row
    # of August with the same page and the same amount; the stage had the month of the page that told it): a line that
    # shares a page and its amount with a Capital row takes the row's date, which a cited passage writes; and a line
    # does not open with its own date in words ("In July 2026, ...") after the date it stands under
    weighty = set()
    for x in changed:
        for row in rounds:
            fig_ = re.search(r"\d[\d,]*(?:\.\d+)?", row["amount"]) if isinstance(row.get("amount"), str) else None
            if not (fig_ and isinstance(row.get("date"), str) and len(row["date"]) >= 7 and set(row["sources"]) & set(x["text"]["sources"])
                    and re.search(rf"(?<![\d.,]){re.escape(fig_.group(0))}(?![\d,]|\.\d)", x["text"]["text"])):
                continue
            if row["date"][:7] != x["date"][:7] and x["text"]["text"] not in store_dated:
                log(f"    last twelve months: the line dated {x['date']} shares a page and its amount with the Capital row of {row['company']} ({row['date']}); it takes the row's date")
                x["date"] = row["date"]
            break
        opened = re.sub(r"^(?:In|On|During) (?:(?:early|mid|late)[- ])?(?:\d{1,2} )?(?:January|February|March|April|May|June|July|August|September|October|November|December)(?: \d{1,2},)? \d{4},? (?=\w)", "", x["text"]["text"])
        if opened != x["text"]["text"]:
            x["text"] = dict(x["text"], text=opened if re.match(r"bp\b", opened) else opened[:1].upper() + opened[1:])
    # chain 975 (EV, both readers: "EnviroSpark: equity offering reported on Form D, USD 3,013,128", a row of the table above
    # pasted as an event): beside a checked list the Capital table tells its own rows
    for row in [] if owned else rounds:
        if not (isinstance(row["date"], str) and re.fullmatch(r"\d{4}-\d{2}(?:-\d{2})?", row["date"]) and in_last_year(row["date"], today)
                and isinstance(row["amount"], str)):
            continue
        # the event already listed: one line names the company and what the row is, or what the row is for (Duane Arnold),
        # or holds the row's amount in the same month (C72: a line naming the company for another act does not)
        if row_already_listed(row, changed):
            continue
        if owned and any(x["date"][:7] == row["date"][:7] and opens_with_company(x["text"]["text"], row["company"]) or
                         (x["date"][:7] == row["date"][:7] and set(x["text"]["sources"]) & set(row["sources"])) for x in changed):
            continue      # the store's line of that month tells it
        if any(re.search(rf"\b{w}", f"{row['kind']} {row['company']}", re.I) for w in outside):
            continue
        amount = re.sub(r"^((?:(?:up to|more than|over|about|nearly|almost|at least|approximately) )*)(.*) USD$", r"\1USD \2", row["amount"])
        lead = f", led by {row['investors']}" if isinstance(row["investors"], str) and row["investors"] and "Department of Energy" not in row["investors"] else ""
        if re.search(r"\bnot (?:named|disclosed|given|stated)\b|none named|buyers in a", lead):      # chain 975: "led by not named on the form"
            lead = ""
        if "(lead" in lead or "," in lead[2:] or ";" in lead:      # chain 845: "led by Playground Global (lead), Gigascale Capital" names the lead twice
            lead = ", from " + row["investors"]
        payer = " from the U.S. Department of Energy" if isinstance(row["investors"], str) and "Department of Energy" in row["investors"] else ""
        text_ = f"{row['company']}: {row['kind']}, {amount}{payer}{lead}."
        changed.append({"date": row["date"], "text": {"text": text_, "sources": row["sources"]}})
        weighty.add((row["date"], text_))
        log(f"    last twelve months: the Capital row of {row['company']} ({row['date']}) is listed: {text_[:100]!r}")
    # chain 825 (both readers of run fec0ae: Governor Abbott's order of 3 August 2026 that paused ERCOT's large-load
    # approvals stood in Risks with its day and not in the list): a sentence of a Risk, already checked, that names a day
    # inside the twelve months is offered to the list with the Risk's sources, when no listed event holds that day
    _MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
    day_from_own_text(changed, log)
    for rk in [] if owned else risks:      # chain 975: a Risk's sentence is no event beside a checked list
        how_ = rk["how"]["text"] if isinstance(rk.get("how"), dict) else str(rk.get("how") or "")
        for sent in sentences(how_):
            m = re.search(rf"\b(\d{{1,2}}) ({_MONTHS}) (\d{{4}})\b", sent)
            if not m or re.match(r"(?:A|One|Another|The) (?:report|study|survey|analysis|estimate)\b", sent.strip()):
                continue      # a report's day is when it was written, not an event of the niche
            if re.search(rf"\b(?:as of|as at|by|through|until|before) {re.escape(m.group(0))}", sent):
                # chain 845 (nuclear run e9fb4e: "had no power uprate applications under review as of 15 September 2026"
                # stood in the list; readers of try 4 called the same line a stale status): the state of things on a day,
                # a deadline or a target is not an event of that day
                continue
            if re.search(r"\b(?:had|has|was|were|is|are|listed|showed|remain(?:s|ed)?) (?:no|not|none|still)\b", sent):
                # chain 875 (nuclear run a8ed36: "Uprate megawatts depend on ... approvals, but the agency had no power
                # uprate applications under review on 15 September 2026" stood in the list): a state on a day is not an event
                continue
            iso = dt.datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", "%d %B %Y").date().isoformat()
            if not in_last_year(iso, today) or any(x["date"] == iso for x in changed):
                continue
            ids_ = rk["how"].get("sources") if isinstance(rk.get("how"), dict) else rk.get("sources")
            # chain 845 (storage run b36e21: "Fires can close sites and raise safety and siting demands; workers spotted
            # a flare-up ... on 18 September 2026." stood in the list): of a sentence in two parts, the part with the day
            part = next((c.strip() for c in sent.split("; ") if m.group(0) in c), sent.strip()) if "; " in sent else sent.strip()
            # chain 875 (nuclear run a8ed36: "Holtec Nuclear Corporation withdrew its initial public offering on 25 September
            # 2026, so the Palisades restart owner has no public equity funding."): the event without the Risk's reading of it
            part = re.split(r",\s+(?:so|which|meaning|leaving|making)\s", part, maxsplit=1)[0].rstrip(".")
            part = part[:1].upper() + part[1:] + ("" if part.endswith(".") else ".")
            ids_ = list(ids_ or rk.get("sources") or [])
            # chain 845 (datacenter run 41dc6a: "Five grid operators filed responses to its show cause orders on 13 and 16
            # November 2026.", a part of a Risk's sentence whose "its" points at the sentence before; and the governor's
            # order stood twice, on its day from the Risk and on its month from the stage): where the stage holds the
            # event (the same month, a page in common), its own sentence is the line, on the Risk's day
            twin = stage_twin(part, iso, ids_, getattr(r, "year_events", None) or [])
            if twin:
                listed = next((x for x in changed if x["date"][:7] == iso[:7] and len(x["date"]) == 7 and set(x["text"]["sources"]) & set(twin["ids"])
                               and x["text"]["text"][:60] == clean(twin["what"])[:60]), None)
                if listed:
                    log(f"    last twelve months: a Risk's sentence gives the day ({iso}) of a line the list holds by its month: {listed['text']['text'][:90]!r}")
                    listed["date"] = iso
                    weighty.add((iso, listed["text"]["text"]))
                    continue
                part, ids_ = clean(twin["what"]), list(twin["ids"])
            changed.append({"date": iso, "text": {"text": part, "sources": ids_}})
            # both readers of datacenter try 4: the governor's audit, the commission's rule and the act of 3 December stood
            # in Risks and were cut from the list by leases and purchases of the stage's second rank
            weighty.add((iso, part))
            log(f"    last twelve months: a Risk's sentence names {iso} and is listed: {part[:100]!r}")
    # chain 825 (runs 898a0e and 74ecd0: "Vistra announced 20-year power purchase agreements."): an agreement whose buyer or
    # seller was cut from its sentence says nothing a reader can use, and is left out
    for e in [e for e in changed if re.search(r"\b(?:agreements?|contracts?|deals?)\.?$", e["text"]["text"].strip()) and " with " not in e["text"]["text"]
              and not any((by_src.get(i) or {}).get("checked") for i in e["text"]["sources"])]:
        log(f"    last twelve months: an agreement with no other party named is left out: {e['text']['text'][:100]!r}")
    changed[:] = [e for e in changed if e.get("ev") or not (re.search(r"\b(?:agreements?|contracts?|deals?)\.?$", e["text"]["text"].strip()) and " with " not in e["text"]["text"])]
    changed.sort(key=lambda x: x["date"] + "-00" * (2 - x["date"].count("-")), reverse=True)
    players[:], rounds[:] = gone_companies(r, players, rounds, log)
    players[:], rounds[:], changed[:] = out_of_scope(r, niche, sc, players, rounds, changed, log)
    for row in players:
        # chain 875 (reader A of datacenter try 6: Georgia Power and Alabama Power, subsidiaries of Southern Company, stood
        # with a latest round "not disclosed"): a subsidiary raises no round of its own; its cell says so, as a listed one's does
        if str(row.get("status") or "") == "Subsidiary" and isinstance(row.get("round"), dict) and row["round"].get("missing") == "not_disclosed":
            row["round"] = "not applicable (a subsidiary)"
        elif getattr(r, "store_rows", None) and str(row.get("status") or "") in ("Nonprofit", "Government", "State-owned") and not isinstance(row.get("round"), str):
            row["round"] = f"no round applies ({st_.WHY_WORDS[row['status'].lower()]})"
        if getattr(r, "store_rows", None) and row.get("round") == "not applicable (a subsidiary)":
            row["round"] = "no round applies (a subsidiary)"
    changed[:] = one_line_an_event(changed, log)
    # chain 875 (reader A of datacenter try 7: "Public Utility Commission of Texas Staff will present a recommended adoption
    # order ... in December 2026", a status report's timeline of 22 September, stood where the rule's adoption belonged): a
    # line whose maker only will act, with no act done before the "will", is a plan, not what changed
    for x in [x for x in changed if not x.get("ev") and is_plan(x["text"]["text"])]:
        log(f"    last twelve months: a plan, not an event, is left out: {x['text']['text'][:100]!r}")
    changed[:] = [x for x in changed if x.get("ev") or not is_plan(x["text"]["text"])]
    # chain 845 (datacenter run cd09e6: rows of October, February, May, August, March, September in that order): the
    # Capital rows are read newest first, a month alone after the days of that month
    rounds.sort(key=lambda x: (x["date"] + "-00" * (2 - x["date"].count("-"))) if isinstance(x.get("date"), str) else "", reverse=True)
    rounds[:] = one_row_a_round(rounds, log)
    rounds[:], changed[:] = project_costs_apart(rounds, changed, log)
    rounds[:] = amounts_in_millions(rounds, log)
    F = lambda x: x if x["text"] != "not confirmed" else {"text": "", "sources": x["sources"]}      # noqa: E731  a head sentence of which nothing is confirmed is not shown
    by_src = {x["id"]: x for x in r.sources.values()}
    # chain 875: a line the Risks or open questions lean on weighs as a dated sentence of a Risk does
    for x in changed:
        if any(x["date"][:7] == d_[:7] and ids_ & set(x["text"].get("sources") or []) for d_, ids_ in leaned_lines):
            weighty.add((x["date"], x["text"]["text"]))
    named_ = {id(e) for e in st_.musts(getattr(r, "store_key", ""), getattr(r, "year_events", None))} if owned else set()
    own_day = {x["date"]: [y for y in owned if y["date"] == x["date"] and id(y["ev"]) in named_] for x in owned or []}
    must_ = {x["text"]["text"] for x in changed if any(set(x["text"].get("sources") or []) & set(y["ev"]["ids"]) and x["text"]["text"][:40] == y["what"][:40] for y in own_day.get(x["date"], []))}
    stage_ = tim["stage"]
    if stage_ == "not clear from the sources":
        stage_ = STAGE_APART      # chain 930 (C90): a state stored before the word changed
    many = stage_ == "being installed" and many_done(trends)
    if many:
        # chain 875 (both readers of nuclear try 7: "still in pilots" beside its own trend of 172 approved uprates; both
        # readers of try 8, where this rule made it "deploying": "deploying at scale" beside a count flat since 2021)
        log(f"    timing: the stage was 'being installed', and the report's own series counts {many}; the stage is '{STAGE_APART}'")
        stage_ = STAGE_APART
    # chain 975: a line of the year whose matter moved on, or is still open, says where it stands, from the page checked for it
    for x in [] if owned else changed:
        y = next((y for y in getattr(r, "year_events", None) or [] if y["date"][:7] == x["date"][:7] and x["text"]["text"].strip()[:60] == clean(y["what"])[:60]), None)
        s_ = (y or {}).get("state") or {}
        if s_.get("is") in ("followed", "still open") and s_.get("what") and not says_it(x["text"]["text"], s_["what"]):
            now_ = T(s_["what"], s_["ids"], "last twelve months, where it stands now")
            if now_["text"] and now_["text"] != "not confirmed":
                was_ = (x["date"], x["text"]["text"])
                x["text"] = {"text": x["text"]["text"].rstrip() + " " + now_["text"], "sources": list(dict.fromkeys(x["text"]["sources"] + now_["sources"]))}
                if was_ in weighty:
                    weighty.add((x["date"], x["text"]["text"]))
    if owned:
        fact_ = policy.get("fact")
        # the laws from before the span that still govern it, told under Policy with their own day and never in the year's list;
        # a law of the span's first days, which the month brought in and the day left out, among them
        first_ = today - dt.timedelta(days=365)
        old_ = [x for x in sy_.lines((getattr(r, "older_events", None) or []) + [y for y in getattr(r, "year_events", None) or [] if y["date"] < first_.isoformat() and len(y["date"]) == 10],
                                     {x["id"] for x in r.sources.values() if x.get("checked")}, dt.date(2000, 1, 1), most_rank=1)
                if x["date"] < first_.isoformat()[:len(x["date"])] and sy_.is_policy(x["ev"], x["what"]) and not any(x["ev"] is f_["ev"] for f_ in figs_)]
        changed.extend({"date": x["date"], "text": {"text": x["what"], "sources": x["sources"]}, "ev": x["ev"]} for x in old_)
        policy["actions"], changed[:] = sy_.policy(changed, policy["actions"], clean(str(fact_.get("text") if isinstance(fact_, dict) else fact_ or "")), by_src, log)
        changed[:] = [x for x in changed if not any(x.get("ev") is y["ev"] for y in old_)]
        # EV try 3: the end of the section 30C credit in the paragraph, and again as the action of the same law and day
        said_ = clean(str(fact_.get("text") if isinstance(fact_, dict) else fact_ or ""))
        marks_ = set(re.findall(r"Public Law \d+-\d+|H\.R\. ?\d+|Order (?:No\. )?\d+", said_))
        if marks_ and any(marks_ & set(re.findall(r"Public Law \d+-\d+|H\.R\. ?\d+|Order (?:No\. )?\d+", a["title"])) and sy_.in_words(a["date"]) in said_ for a in policy["actions"]):
            log(f"    policy: the paragraph tells the same law and day as an action under it; the action stays: {said_[:90]!r}")
            policy["fact"] = ""
            policy.pop("fact_sources", None)
        # a brand written small opens a line as its owner writes it ("EnCore Energy began")
        for n_ in {str(x_["name"]) for x_ in getattr(r, "store_rows", None) or [] if re.match(r"[a-z]+[A-Z]", str(x_["name"]))}:
            for x in changed:
                if x["text"]["text"].startswith(n_[:1].upper() + n_[1:]):
                    x["text"] = dict(x["text"], text=n_ + x["text"]["text"][len(n_):])
    # chain 975 (uranium and EV try 3: two sentences on seven and on twelve sources, of which two and four hold them): the
    # paragraph cites the evidence whose words it says
    says_ = [e for e in tim["evidence"] if owned and max((sy_.share(e["text"], t_) for t_ in sentences(w.get("timing", ""))), default=0) >= 0.4]
    timing = {"stage": stage_, "text": F(T(w.get("timing", ""), sorted({i for e in tim["evidence"] for i in e["sources"]}), "timing")),
              "evidence": kept([T(e["text"], e["sources"], "timing evidence") for e in tim["evidence"] if keep(e["sources"])
                                and (not re.search(r"\d", e.get("text", "")) or any((by_src.get(i) or {}).get("checked") or tb.established((by_src.get(i) or {}).get("url")) for i in keep(e["sources"])))]),
              # chain 845: with the stage's events the list is cut by weight, not by recency (events.keep_first_rank);
              # chain 875 (cause B of docs/state/c875/missing_year.md: with 25 events of the niche's first and second rank
              # standing, the cut at 14 left out events the report's own Policy and Risks name): at most 20
              "changed": ev.keep_first_rank(told_in_capital(changed, rounds, log, must_) if owned else changed, r.year_events, OWNED_YEAR_MOST if owned else YEAR_MOST, rounds, weighty, must_ if owned else None, sy_.is_count if owned else None) if getattr(r, "year_events", None) else changed[:10]}
    told_twice = sentences(timing["text"]["text"]) if owned and timing["evidence"] else []
    if told_twice:
        # chain 975 (geothermal, EV and pellets: the stage's paragraph said again in the evidence under it, nearly word for
        # word; and both queue readers of a bare "Stage: its parts stand at different stages."): the paragraph stays, and the
        # evidence under it keeps only what it does not say
        more = [e for e in timing["evidence"] if max(sy_.share(e["text"], t_) for t_ in told_twice) < 0.6]
        if len(more) < len(timing["evidence"]):
            log(f"    timing: {len(timing['evidence']) - len(more)} line(s) of evidence say what the stage's paragraph says; left out")
            timing["text"]["sources"] = list(dict.fromkeys([*timing["text"].get("sources", []), *(i for e in timing["evidence"] if e not in more for i in e["sources"])]))
            timing["evidence"] = more
        few = list(dict.fromkeys(i for e in says_ for i in keep(e["sources"])))
        # chain 975 (the writer of uranium try 6: a sentence of three clauses from three pages, of which one was cited): the pages of
        # each clause the paragraph takes from another line of evidence stand too
        for c_ in [c_ for t_ in told_twice for c_ in re.split(r";|, and |, while |, but ", t_) if len(c_.split()) >= 5]:
            best_ = max(tim["evidence"], key=lambda e: sy_.share(e["text"], c_), default=None)
            if few and best_ and sy_.share(best_["text"], c_) >= 0.6:
                few += [i for i in keep(best_["sources"]) if i not in few]
        # chain 975 (queue try 4: the paragraph's sentence on PJM and ERCOT, whose evidence no line kept, was left with two pages that do
        # not say it): the list is shortened only when every sentence of the paragraph is told by a line of evidence
        if any(max((sy_.share(e["text"], t_) for e in says_), default=0) < 0.4 for t_ in told_twice):
            few = []
        if few and len(few) < len(timing["text"]["sources"]):
            log(f"    timing: its paragraph cites the {len(few)} source(s) of the evidence it says, not all {len(timing['text']['sources'])}")
            timing["text"]["sources"] = few
    if figs_:      # the store's figures first; of the writer's lines those that say something else
        fewer_ = st_.told_by_trends(figs_, [str((t_.get("fact") or {}).get("text") or "") if isinstance(t_.get("fact"), dict) else str(t_.get("fact") or "") for t_ in trends])
        if len(fewer_) < len(figs_):
            log(f"    timing: {len(figs_) - len(fewer_)} key figure(s) whose numbers a trend above gives, not told twice")
            figs_ = fewer_
        # with four figures or more the writer's lines only tell the stage's paragraph again (six writers of try 3 said so)
        more = [] if len(figs_) >= 4 else [e for e in timing["evidence"] if max(sy_.share(f_["text"], e["text"]) for f_ in figs_) < 0.5]
        timing["evidence"] = [{"text": f_["text"], "sources": f_["sources"]} for f_ in figs_] + more[:3]
        used.update(i for f_ in figs_ for i in f_["sources"])
    if getattr(r, "year_events", None) and len(changed) > len(timing["changed"]):      # (wood pellets try 6: five lines gone and no word of it)
        log(f"    last twelve months: {len(changed)} lines stand, the {len(timing['changed'])} of most weight are listed")
        listed_ = {(x["date"], x["text"]["text"]) for x in timing["changed"]}
        for x in changed:
            if (x["date"], x["text"]["text"]) not in listed_:
                log(f"    last twelve months: left out by weight: {x['date']} {x['text']['text'][:90]!r}")
    # chain 875 (reader A of nuclear try 9: "Stage: not clear from the sources." followed by a sentence its next bullet
    # repeats word for word): a timing sentence an evidence bullet already says is not written twice; the bullet stays
    said = {s_.strip() for e in timing["evidence"] for s_ in sentences((e or {}).get("text", "")) if s_.strip()}
    if isinstance(timing["text"], dict) and said:
        # chain 905 (reader a of time to connect try 2: the sentence again after a bullet's "The queue is in continuous
        # use:"): a sentence a bullet holds after its own lead-in is the same sentence
        flat_ = lambda t_: re.sub(r"[^a-z0-9]+", " ", t_.lower()).strip()      # noqa: E731
        bullets_ = [flat_(b_) for b_ in said]
        own = [s_ for s_ in sentences(timing["text"].get("text", "")) if s_.strip() not in said
               and not (len(flat_(s_)) >= 40 and any(flat_(s_) in b_ for b_ in bullets_))]
        if len(own) < len(sentences(timing["text"].get("text", ""))):
            log(f"    timing: {len(sentences(timing['text'].get('text', ''))) - len(own)} sentence(s) an evidence bullet already says; not written twice")
            timing["text"] = dict(timing["text"], text=" ".join(own), sources=timing["text"].get("sources", []) if own else [])
    # chain 845 (both readers of nuclear try 4: "the Policy section is two lines and misses the niche's own federal
    # programme"): an event of the year's list that the stage found as a programme, an order, a law or a rule, on a page
    # of the agency or of the press, is listed under Policy as well, with that page; a loan to one company stays a
    # Capital row and is not listed again
    for e in [] if owned else timing["changed"]:
        if len(policy["actions"]) >= 10:
            break
        ids_ = set(e["text"].get("sources") or [])
        hit = next((y for y in getattr(r, "year_events", None) or [] if y["date"][:7] == e["date"][:7] and ids_ & set(y["ids"])
                    and y.get("kind") in ev.POLICY_KINDS), None)
        heads_ = [w for w in (next((w for w in re.findall(r"[A-Za-z][A-Za-z0-9-]{3,}", str(x.get("company") or "")) if w.lower() not in _GENERAL_WORDS), "")
                              for x in rounds) if w]
        if not hit or (re.search(r"USD|\$", e["text"]["text"]) and any(re.search(rf"\b{re.escape(w)}\b", e["text"]["text"]) for w in heads_)):
            continue      # money to a company the Capital table names is a Capital row, not policy
        if hit.get("kind") == ev.KINDS[1] and loan_to_company(e["text"]["text"]):
            # chain 875 (datacenter try 7: the Department of Energy's loan commitment "across Constellation Energy's plants"
            # stood under Policy, its maker named "Constellation Energy"): a loan to one company is money, not policy
            log(f"    policy: the year's event of {e['date']} is a loan to one company, not policy; it stays in the year's list: {e['text']['text'][:90]!r}")
            continue
        if plant_decision(e["text"]["text"], hit.get("kind"), players):
            log(f"    policy: the year's event of {e['date']} is a regulator's decision on one company's plant, not policy; it stays in the year's list: {e['text']['text'][:90]!r}")
            continue
        page = next((by_src[i] for i in hit["ids"] if i in by_src and i in ids_), None)
        actor = hit.get("actor") or ev.opens_with(e["text"]["text"])
        if page and any(same_action(a, e["date"], actor) for a in policy["actions"]):
            # datacenter run 51e9b8: the Texas commission's approval of 18 June stood twice, once from the policy monitor
            # and once from the year's list
            log(f"    policy: the year's event of {e['date']} is an action the section already lists that day by {actor}; not listed again")
            continue
        if fact_tells(policy.get("fact"), e["text"]["text"]):
            # chain 875 (both readers of nuclear try 7: "The Nation's Nuclear Reactor Fleet Is on the Rise", an article's
            # headline, stood under the paragraph that already told the programme it announced)
            log(f"    policy: the year's event of {e['date']} is what the Policy paragraph already tells; not listed again: {e['text']['text'][:90]!r}")
            continue
        if page and not any(a.get("url") == page["url"] for a in policy["actions"]):
            # readers of nuclear try 5 and storage try 4: "the Policy section only repeats the timeline", word for word.
            # The action is named as its page names it (the document's own title), as the monitor's actions are; the
            # sentence stays in the year's list
            named = page_title(clean(page.get("title") or "")[:200], page["url"])
            # a letter's first line is not its title ("1 Department of Energy Washington, DC 20585 July 16, 2026")
            # datacenter run 41dc6a: a press page's headline is not the action's name ("AI data centers just got a
            # government-mandated fast lane to the grid" for the Commission's orders): the title of the maker's own page only
            # chain 875 (try 7: "Federal Register, Volume 91 Issue 211 (Tuesday, November 3, 2026)" stood as a rule's name)
            # chain 875 (both readers of nuclear try 7, and run a8ed36 again: "The Nation's Nuclear Reactor Fleet Is on the
            # Rise", the headline of an agency's article, stood as the name of the programme it announced): an article's
            # headline is not a document's name; the line is the stage's sentence
            # chain 875 (reader A of datacenter try 6: "interchange.puc.texas.gov: 59142 52 1675838", a name made of a host
            # and the numbers of a file, stood as an action's title): a host's name followed by words is no title
            # chain 875 (datacenter try 7: "~* TEX>~ PUBL~ 4 Filing Receipt Filed Date - 2026-09-22 09:48:04 AM", a docket's
            # stamp read as text, stood as a title): marks no title holds, a filing receipt and a clock time are no title
            titled = (len(named.split()) >= 3 and not re.match(r"\d|Federal Register,? Vol", named) and not re.match(r"[\w-]+(?:\.[\w-]+)+: ", named) and not re.search(r"\b[A-Z]{2} \d{5}\b|: [\w%.-]+\.(?:pdf|htm|html)$", named)
                      and not re.search(r"[~<>{}|^]|\bFiling Receipt\b|\b\d\d:\d\d:\d\d\b", named)
                      and not re.fullmatch(r"[A-Z0-9 ,.&'()_-]{6,}", named)      # chain 905 (LNG run a50a44): a letterhead in capitals
                      and ev.primary_kind(page["url"]) in ("agency or regulator", "grid operator")
                      and not re.search(r"/(?:articles?|news|blog|stories|newsroom|press-releases?)/", page["url"], re.I))
            if not titled:
                # chain 875 (reader A of datacenter try 7: "seven of the ten Policy lines repeat that list"): an action whose
                # page gives it no document's name is told once, in the year's list, and not again under Policy
                log(f"    policy: the year's event of {e['date']} has no document's name on its page; it stays in the year's list only: {e['text']['text'][:90]!r}")
                continue
            # chain 975 (all five writers of try 0: Policy left with one sentence, every law taken out as told again by the year's
            # list): where the act stands now, from the page checked for it, is said under Policy, what happened in the list
            stands = str((hit.get("state") or {}).get("what") or "").strip()
            stands = "" if fact_tells(policy.get("fact"), stands) else stands
            if stands and e["text"]["text"].rstrip().endswith(stands) and len(e["text"]["text"]) > len(stands) + 20:
                e["text"] = dict(e["text"], text=e["text"]["text"].rstrip()[:-len(stands)].rstrip())
            policy["actions"].append({"date": e["date"], "agency": actor, "title": named, "why": stands, "url": page["url"], "read": "", "event": e["text"]["text"]})
            log(f"    policy: the year's event of {e['date']} ({hit['kind']}) is listed under Policy with its page: {e['text']['text'][:90]!r}")
    if isinstance(timing["text"], dict) and timing["text"].get("text") and re.search(r"\d", timing["text"]["text"]) \
            and not any((by_src.get(i) or {}).get("checked") or tb.established((by_src.get(i) or {}).get("url")) for i in timing["text"].get("sources") or []):
        log(f"    timing: its line's figures stand on no page a reader knows; not written: {timing['text']['text'][:100]!r}")
        timing["text"] = {"text": "", "sources": []}
    if (not clean(timing["text"].get("text", "") if isinstance(timing["text"], dict) else "") and changed):
        # chain 825 (run 6dd2ca: "Stage: deploying." and nothing after it): the stage's line, when every sentence of it was
        # cut, is the latest dated event of the twelve months, with its date
        e = (timing["changed"] or changed)[0]
        on_ = "on" if len(e["date"]) == 10 else "in"      # chain 845: "in 25 November 2026" (storage run b36e21)
        timing["text"] = {"text": f"The latest event, {on_} {iso_in_words(e['date'])}: {e['text']['text'][:1].lower() + e['text']['text'][1:]}"
                          if re.match(r"(?:The|A|An|This|These|Its|Their|One|Two|Three|Four|Five|In|On|At|By|For|After|Before|Under)\b", e["text"]["text"]) else f"The latest event, {on_} {iso_in_words(e['date'])}: {e['text']['text']}",
                          "sources": e["text"]["sources"]}
        log(f"    timing: every sentence of its line was cut; the latest event stands in its place: {timing['text']['text'][:100]!r}")
    risks[:], questions[:], trends = figure_floor(risks, questions, trends, by_src, log)
    timing["changed"] = [{k: v for k, v in x.items() if k != "ev"} for x in timing["changed"]]
    for a_ in policy.get("actions") or []:      # chain 930 (C55): a held grid's figure is in no Policy title either
        if isinstance(a_.get("title"), str):
            a_["title"] = held_figure_out_of_title(a_["title"], a_.get("url") or "", log)
    if getattr(r, "store_rows", None):
        rounds = [dict(x, amount=one_amount_form(x["amount"])) for x in settled_rounds(rounds, r.store_rows, log)]
    report = {"version": REPORT_VERSION, "niche": niche, "stage": stage, "geography": geography, "built": ip.utc_iso(dt.datetime.now(dt.timezone.utc)),
              "sources": [], "scope": scope, "trends": trends,
              "landscape": {"fact": {"text": "", "sources": []}, "rule": "", "companies": []}, "funnel": {"stages": [], "companies": []}, "pipeline": {"companies": []},
              "capital": {"fact": (lead_of_rows(rounds, log, st_.aside(getattr(r, "store_key", ""))["neighbors"]) if getattr(r, "store_rows", None) else None) or public_offering_not_private(financings_word(lead_sources_of_rows(capital_lead(gone_named(no_rows_talk(found_not_largest(largest_checked(F(T(w.get("capital", "") or cap["fact"], cap_ids or cap["fact_sources"], "capital fact")), rounds, changed, log), log), log), log, rounds), rounds, log), rounds, log), rounds, log), rounds, log), "rounds": [in_parts(buyers_words(x), log) if getattr(r, "store_rows", None) else buyers_words(x) for x in rounds]},
              "incumbents": {"fact": gone_from_lead(named_have_rows(F(T(w.get("incumbents", "") or m2["incumbents"]["fact"], inc_ids or m2["incumbents"]["fact_sources"], "incumbents fact")), players, log), players, log), "players": players},
              "risks": risks, "policy": policy, "timing": timing, "open_questions": questions,
              "connector_tabs": {"note": CONNECTOR_NOTE, "columns": CONNECTOR_TABS}}
    # chain 950 (mend 2 of docs/reviews/thesis-diagnosis-2026-12-17.md: a line that says nothing was named in 62 of chain
    # 930's 64 verdicts and held the score down in 46): a lead that only counts its table, a Policy line with no link to
    # the niche and a second telling of one act are taken out here, before the references are read off the report
    report, _, _ = el.take_out(report, {s["id"]: s["url"] for s in r.sources.values()}, log)
    report = short_figures(report)
    by_id = {s["id"]: s for s in r.sources.values()}
    erw = {e["id"]: e for e in r.erw}
    # chain 950 (mend 5 of the same diagnosis: the money section was named thin or holding the wrong things in 57 of the
    # 64 verdicts and held the score down in 29): the rule the writer was told is kept here whatever it wrote. New money
    # of the twelve months leads the table and the lead; a refinancing, a grant or a project's cost is labelled as such;
    # where no venture round is among the rows the lead says so and says where the tool looked, in the report's own sources
    # chain 975: beside a checked store the lead is the table's own largest rows (lead_of_rows): no sentence opens it anew,
    # and none counts the report's sources
    st_.rounds_of_table(report["incumbents"].get("players") or [], report["capital"].get("rounds") or [], tb.corp_keys, log, r.texts_of)
    report["capital"], _ = mn.by_rule(report["capital"], players, mn.where_looked([by_id[i] for i in cited_ids(report) if i in by_id and not getattr(r, "store_rows", None)], players),
                                      lambda ids: [t for i in ids if i in by_id for t in (by_id[i].get("cited") or [])], dt.date.today(), log,
                                      led=bool(getattr(r, "store_rows", None)) and str(report["capital"]["fact"].get("text") or "").startswith("The largest "))
    # chain 845 (both readers of nuclear try 5: "64 sources cited" over eleven references no line cites, three of them
    # about a deal the scope check had cut, and S85 cited by a line and not listed): the references are the sources the
    # finished report cites, read off the report itself, no more and no fewer
    cited_ = cited_ids(report)
    if cited_ != used:
        log(f"    references: {len(used - cited_)} sources no line of the finished report cites are not listed"
            + (f"; {len(cited_ - used)} cited by a line and not counted before are listed ({', '.join(sorted(cited_ - used)[:6])})" if cited_ - used else ""))
    for i in sorted(cited_, key=lambda s: (s[0], int(s[1:]) if s[1:].isdigit() else 0)):
        if i in by_id:
            s = by_id[i]
            report["sources"].append({"id": i, "kind": "web", "title": held_figure_out_of_title(page_title(clean(s["title"])[:200], s["url"]), s["url"], log), "url": s["url"], "retrieved": s.get("retrieved", "")})
        elif i in erw:
            report["sources"].append({"id": i, "kind": "erw", "title": f"ERW table {erw[i]['args'].get('table') or 'query'}", "url": "", "retrieved": dt.date.today().isoformat()})
    report = no_search_talk(report, log)      # chain 930 (C56)
    return pages_read_here(report) if getattr(r, "store_rows", None) else report


def pages_read_here(x):
    """Every string of a report with a claim on all that was ever published cut to the pages it read (reader b of crude try 5, on
    "nothing published since shows what would bring the trade back": "two data tables cannot support it", and a page of 14 December did)."""
    if isinstance(x, str):
        x = numerals(x)
        return re.sub(r"\bnothing published (?:since |yet |so far )?(shows|says|tells|gives|names|explains)\b", r"no page read here \1", x)
    if isinstance(x, list):
        return [pages_read_here(y) for y in x]
    return {k: v if k == "sources" and v and isinstance(v[0], str) else public_link(v) if k == "url" else pages_read_here(v) for k, v in x.items()} if isinstance(x, dict) else x


def public_link(url):
    """The page a reader opens for a document read through the Federal Register's data service (both home solar readers: "raw machine data")."""
    m = re.match(r"https://www\.federalregister\.gov/api/v1/documents/([\w-]+)\.json", str(url or ""))
    return f"https://www.federalregister.gov/d/{m.group(1)}" if m else url


_SPELL = "|".join([*list(_ONES)[1:], *_TENS])
_SPELLED = re.compile(rf"(?<![\w-])(?:{_SPELL})\b(?!-(?!(?:{_SPELL})\b))(?:(?:[- ]| and |[- ]hundred and |[- ]thousand and )(?:{_SPELL}|hundred|thousand)\b)*(?:[- ](?:hundred|thousand)\b)?", re.I)


def numerals(text):
    """A number of ten or more that a sentence spells out, in digits ("twelve hundred and sixty-nine million" as "1,269 million"): four
    readers of the last two niches took the words for "a program avoiding its own number check"."""
    def as_digits(m):
        total = part = 0
        for w in re.findall(r"[a-z]+", m.group(0).lower()):
            if w in _ONES or w in _TENS:
                n = _ONES.get(w, _TENS.get(w, 0))
                if part % 100 and not (part % 100 >= 20 and part % 10 == 0 and n < 10):
                    return m.group(0)      # "nine ten", two numbers and not one
                part += n
            elif w == "hundred":
                part *= 100
            elif w == "thousand":
                total, part = total + part * 1000, 0
        n = total + part
        # one word alone stays a word ("eleven sites"), unless a measure follows it
        after = m.string[m.end():]
        if re.search(rf"\b(?:{_SPELL}) (?:or|to) $", m.string[:m.start()], re.I):      # "one or two hundred"
            return m.group(0)
        if n < 10 or (" " not in m.group(0) and "-" not in m.group(0) and not re.match(r" (?:percent|million|billion|thousand|[kMGT]Wh?\b)", after)):
            return m.group(0)
        return f"{n:,}"
    return _SPELLED.sub(as_digits, text)


def settled_rounds(rounds, held, log):
    """The Capital rows of a niche with a checked store: a sum announced whose terms are not settled is no row (reader b of LNG try 6: "the
    largest number on the page and it is not capital"; the year's list tells it), and shares bought from their holders are called so,
    as the company's checked cell does (both readers of crude try 5: Kpler, "the largest equity round")."""
    out = []
    for x in rounds:
        if re.search(r"\bterms (?:are |is )?not (?:yet )?settled\b", str(x.get("kind") or ""), re.I):
            log(f"    capital {x['company']}: announced and its terms not settled; no row of Capital: {str(x['kind'])[:80]!r}")
            continue
        c = next(((h.get("cell") or {}) for h in held or [] if h["name"] == x.get("company") and str(h.get("round_date") or "")[:7] == str(x.get("date"))[:7]), {})
        if re.match(r"Purchase of (?:existing )?shares\b", c.get("kind") or "") and not re.search(r"\bshares\b", str(x["kind"])):
            log(f"    capital {x['company']}: {str(x['kind'])[:50]!r} is, by its checked cell, {c['kind']!r}")
            x = dict(x, kind=c["kind"])
        # both readers of renewable gas try 6: HASI's USD 400 million, a commitment of which 233.8 million was paid at closing
        paid_ = re.match(r"USD ([\d.,]+ [mb]illion) committed\b[:,;]?\s*(USD [\d.,]+ [mb]illion)?[^.;,]*?\b(paid|closing)?", str(c.get("amount") or ""))
        if paid_ and "committed" not in str(x["kind"]) and [float(n.replace(",", "")) for n in re.findall(r"[\d.,]*\d", str(x.get("amount")))[:1]] == [float(paid_.group(1).split()[0].replace(",", ""))]:
            x = dict(x, kind=f"{x['kind']} (committed{'; ' + paid_.group(2) + ' paid at closing' if paid_.group(2) and 'closing' in str(c['amount']) else ''})")
        # both readers of home solar try 5: Suniva's merger, paid in shares, shown as USD 700 million put in by the buyer
        if re.search(r"\bmerger\b", str(x["kind"]), re.I) and re.search(r"\bpaid in\b.{0,40}\bshares\b", str(x["kind"]), re.I):
            x = dict(x, investors="none: paid in shares, no money raised")
        out.append(x)
    return out


_GONE = re.compile(r"\b(?:ceased (?:all )?operations|wound down|is winding down|winding down (?:its|the company)|entered (?:into )?liquidation|"
                   r"(?:is|was|began|begun|being) liquidat\w*|filed for (?:Chapter 7|Chapter 11|bankruptcy)|went out of business|closed its doors|"
                   r"shut down (?:operations|the company|its business)|has shut down|abruptly shut down|announced (?:it|that it) (?:would|will) shut down)\b", re.I)


_UTILITY_PLACE = re.compile(r"^(?:Alabama|Appalachian|Arizona|Arkansas|Carolina|Florida|Georgia|Gulf|Idaho|Indiana|Kentucky|Louisiana|Michigan|Mississippi|Nevada|Ohio|Oklahoma|"
                            r"Pacific|Southwestern|Tampa|Texas|Virginia|Wisconsin|Northern States|Public Service|Consumers|Commonwealth|Union)\b.*\b"
                            r"(?:Power|Electric|Light|Gas|Edison|Service|Energy)\b|^(?:Entergy|Duke Energy|Dominion Energy) [A-Z]\w+(?: [A-Z]\w+)?$")


def operating_utility(name):
    """An operating utility named for its state or region (Georgia Power, Alabama Power, Duke Energy Carolinas): a
    company whose shares are its parent's. A parent's own name (a Group, a Corporation, Holdings) is not one."""
    return bool(_UTILITY_PLACE.search(name or "")) and not re.search(r"\b(?:Group|Corp|Corporation|Holdings|Enterprise|Inc|Co)\b\.?", name or "")


def backed_namesake(name, r):
    """Chain 905: "<Google>-backed <Name>" in a page of the run; the words, or ""."""
    rx = re.compile(rf"\b[A-Z][\w.&]*(?:\s[A-Z][\w.&]*)?-backed {re.escape(name)}\b")
    for s_ in getattr(r, "sources", {}).values():
        for t_ in [s_.get("title") or ""] + list(s_.get("cited") or []):
            m = rx.search(t_ or "")
            if m:
                return m.group(0)
    return ""


def owned_by(name, r):
    """The words of a cited passage that call the company a subsidiary of another ("Georgia Power, a subsidiary of
    Southern Company", "Southern Company subsidiaries Georgia Power and Alabama Power"), else ""."""
    n = re.escape(name)
    pats = [rf"\b{n}\b,? (?:is |was )?(?:a |an |the )?(?:wholly[- ]owned |regulated |utility |operating |indirect )*(?:subsidiary|unit|arm|affiliate) of\b[^.;]{{0,60}}",
            rf"\b[A-Z][\w&. ]{{2,40}}?(?:'s)? (?:wholly[- ]owned |regulated |utility |operating )*(?:subsidiar(?:y|ies)|units?),? (?:[A-Z][\w&. ]{{2,40}}(?:,| and) )*{n}\b",
            rf"\bsubsidiar(?:y|ies) of [^.;]{{0,60}}?[:,] (?:[A-Z][\w&. ]{{2,40}}(?:,| and) )*{n}\b"]
    for x in r.sources.values():
        for passage in [x.get("title") or ""] + list(x.get("cited") or []):
            for pat in pats:
                m = re.search(pat, passage)
                if m:
                    return m.group(0)
    return ""


def joint_venture(name, r):
    """Chain 930 (C28): the words of a cited passage that call the company a joint venture ("Golden Pass LNG was developed by
    a joint venture of QatarEnergy and ExxonMobil", "Cameron LNG, a joint venture of Sempra, TotalEnergies, Mitsui and
    Japan LNG Investment", "the joint venture IONNA"), else "". A company that formed a joint venture is not one."""
    n = re.escape(name)
    pats = [rf"\b{n}\b,? (?:is |was )?(?:a |an |the )?(?:[\w%/-]+ ){{0,3}}joint venture\b(?! with| partner| interest| stake| agreement)",
            rf"\b{n}\b (?:is |was )?(?:developed|owned|built|formed|operated) by a joint venture\b",
            rf"\bjoint venture,? {n}\b"]
    for x in r.sources.values():
        for passage in [x.get("title") or ""] + list(x.get("cited") or []):
            for pat in pats:
                m = re.search(pat, passage)
                if m:
                    return m.group(0)
    return ""


_A_PLANT = re.compile(r"\b(?:plant|station|center|centre|unit|reactor|facility|site|mine|refinery|mill|factory|line|project)\b", re.I)


def gone_says(head, sent):
    """Chain 845 (nuclear try 4: Constellation Energy was left out of its own niche because the NRC's page for the Crane
    Clean Energy Center names it as operator in the sentence that says the plant "permanently ceased operations" in
    2019): the sentence says it of the company only when the company's name stands just before the words (within sixty
    characters) with no plant, unit or project named between them. A plant that closed is not a company that closed."""
    for g in _GONE.finditer(sent):
        for m in re.finditer(rf"\b{re.escape(head)}\b", sent[:g.start()]):
            between = sent[m.end():g.start()]
            if len(between) <= 60 and not _A_PLANT.search(between):
                return True
    return False


def known_page(url, text=""):
    """Is an address a page a reader knows (build.established) or a primary page for the sentence it is cited beside
    (events.primary_kind: an agency, a grid operator, a newswire, the trade press, a host that carries the name of a
    party the sentence names)?"""
    return bool(tb.established(url) or ev.primary_kind(url, text))


def store_event(r, text, date, ids):
    """The checked day of the store's event a line tells: the event of the line's month that shares a page with it and most
    of its words, or "" (curtailment and time to connect rehearsals: H.R. 2347 left out as "dated by its year alone", the
    start of Arevon's works given the day of its financing)."""
    got = [y for y in getattr(r, "year_events", None) or [] if y["date"][:7] == str(date)[:7] and set(y.get("ids") or []) & set(ids)
           and any((x or {}).get("checked") for x in r.sources.values() if x["id"] in y["ids"])]
    toks = lambda t: set(re.findall(r"\d[\d,.]*\d|\d|[a-z]{4,}", str(t).lower()))      # noqa: E731
    want = toks(text)
    got = sorted(got, key=lambda y: -len(want & toks(y["what"])) / max(1, min(len(want), len(toks(y["what"])))))
    return got[0]["date"] if got and len(want & toks(got[0]["what"])) / max(1, min(len(want), len(toks(got[0]["what"])))) >= 0.4 else ""


def says_share(text, state):
    """The share of a sentence's words and numbers that another holds."""
    toks = lambda t: set(re.findall(r"\d[\d,.]*\d|\d|[a-z]{4,}", str(t).lower()))      # noqa: E731
    want = toks(state)
    return len(want & toks(text)) / len(want) if want else 0.0


def says_it(text, state):
    """Chain 975 (four writers of try 0: "the loan is not closed. The loan is not closed: ..."): does a line hold what its
    present state says, seven of ten of the state's words and numbers?"""
    toks = lambda t: set(re.findall(r"\d[\d,.]*\d|\d|[a-z]{4,}", str(t).lower()))      # noqa: E731
    want = toks(state)
    return not want or len(want & toks(text)) / len(want) >= 0.6


def figure_floor(risks, questions, trends, by_src, log):
    """Chain 845 (both readers of storage try 5 and of datacenter try 5, the same fault in every try before them: a
    town count from vendors' blogs, a revenue figure from one unnamed report, a fuel cell's delivery time from a
    newsletter, a queue's size from an unsigned post when the laboratory's own page exists): a Risk or an open question
    that gives a figure stands on at least one page a reader knows or a primary page, as the stage's line has since
    chain 825, or it is left out and logged; and a trend with no series whose Fact stands on no such page is left out
    whatever the count of trends drawn. A source the warehouse gives (a series, E1) is such a page. Nothing is cut
    for a weak page that stands beside a known one."""
    def ok(ids, text):
        # chain 975: a page a second reader opened and checked is a page the report may stand on (try 0 of pellets lost
        # three risks on "no page a reader knows (www.gov.uk)")
        return any(not re.match(r"S\d", str(i)) or (by_src.get(i) or {}).get("checked") or known_page((by_src.get(i) or {}).get("url"), text) for i in ids or [])

    def hosts(ids):
        return ", ".join(sorted({ev.host_of((by_src.get(i) or {}).get("url")) for i in ids or []} - {""})) or "no page"
    out_r, out_q, out_t = [], [], []
    for x in risks:
        text = f"{x.get('risk', '')}: {x.get('how', '')}"
        if re.search(r"\d", str(x.get("how", ""))) and not ok(x.get("sources"), text):
            log(f"    risks: a risk whose figures stand on no page a reader knows ({hosts(x.get('sources'))}) is left out: {str(x.get('risk'))[:90]!r}")
            continue
        out_r.append(x)
    for q in questions:
        why = q.get("why") if isinstance(q.get("why"), dict) else {}
        if re.search(r"\d", str(why.get("text", ""))) and not ok(why.get("sources"), f"{q.get('question', '')} {why.get('text', '')}"):
            log(f"    open questions: a question whose figures stand on no page a reader knows ({hosts(why.get('sources'))}) is left out: {str(q.get('question'))[:90]!r}")
            continue
        out_q.append(q)
    for t in trends:
        fact = t.get("fact") if isinstance(t.get("fact"), dict) else {}
        if not t.get("series") and not ok(fact.get("sources"), str(fact.get("text", ""))):
            log(f"    trend {t.get('n')} ({t.get('title')!r}): no series, and its Fact stands on no page a reader knows ({hosts(fact.get('sources'))}); left out of the report")
            continue
        out_t.append(t)
    if len(out_t) < len(trends):
        out_t = [dict(t, n=i) for i, t in enumerate(out_t, 1)]
    return out_r, out_q, out_t


_ROUND_NAME = re.compile(r"\b(?:pre-)?(?:series [a-k]\d?|seed)\b", re.I)


_PROJECT_COST = re.compile(r"\(project cost\)|^\s*(?:final investment decision|start of construction)\b", re.I)


def project_costs_apart(rounds, changed, log):
    """Chain 930 (C45, both readers of LNG try 3 of chain 930: "The capital table puts project costs among the money
    raised", Caturus's USD 13 billion and Delfin's USD 5 billion beside the term loans, Commonwealth three times): a
    project's cost at its final investment decision or at its start of construction is not money raised. Its row leaves
    the Capital table; when no event of the twelve months in the same month names its company, it is told there, with
    its amount, its investors and its sources. Returns the rows and the events."""
    keep, events = [], list(changed)
    for row in rounds:
        kind = row["kind"] if isinstance(row.get("kind"), str) else ""
        if not _PROJECT_COST.search(kind):
            keep.append(row)
            continue
        company, date = str(row.get("company") or ""), str(row.get("date") or "")
        key = re.split(r"[\s,(]", company.strip(), maxsplit=1)[0]
        told = [e for e in events if e["date"][:7] == date[:7] and key and re.search(rf"\b{re.escape(key)}\b", e["text"]["text"])]
        amount = row["amount"] if isinstance(row.get("amount"), str) else ""
        if told:
            e = told[0]
            # chain 930 (the writer of curtailment try 3: Cormorant's USD 600 million left the table, and the event of its
            # month did not carry it): the event takes the cost when its own line does not state it
            figure = re.search(r"\d[\d,.]*", amount or "")
            if amount and figure and figure.group(0) not in e["text"]["text"]:
                e["text"] = dict(e["text"], text=e["text"]["text"].rstrip().rstrip(".") + f", at a project cost of {amount}.",
                                 sources=list(dict.fromkeys(list(e["text"].get("sources") or []) + list(row.get("sources") or []))))
                log(f"    capital {company}: its {kind[:40]!r} is a project's cost, not money raised; told in the event of {e['date']}, which now states the cost")
            else:
                log(f"    capital {company}: its {kind[:40]!r} is a project's cost, not money raised; told in the event of {e['date']}, the row is left out")
            continue
        investors = row["investors"] if isinstance(row.get("investors"), str) else ""
        if not (amount and date):
            log(f"    capital {company}: its {kind[:40]!r} is a project's cost, not money raised; the row is left out")
            continue
        what = "started construction" if re.search(r"start of construction", kind, re.I) else "took its final investment decision"
        text = f"{company} {what}, at a project cost of {amount}" + (f"; investors: {investors}" if investors and investors not in ("not disclosed", "not stated") else "") + "."
        events.append({"date": date, "text": {"text": text, "sources": list(row.get("sources") or [])}})
        log(f"    capital {company}: its {kind[:40]!r} is a project's cost, not money raised; told among the twelve months: {text[:100]!r}")
    events.sort(key=lambda e: e["date"], reverse=True)
    return keep, events


def amounts_in_millions(rounds, log):
    """Chain 930 (C64, reader b of RNG try 4 of chain 930: "USD 9,381 thousand", a filing's table unit copied into the
    Capital table): an amount of a thousand thousands or more is written in millions, its digits kept (9,381 thousand is
    9.381 million), so the figure still reads as its source gives it."""
    out = []
    for row in rounds:
        amount = row.get("amount")
        if isinstance(amount, str):
            def to_m(m):
                whole = m.group(1).replace(",", "")
                if len(whole) < 4:
                    return m.group(0)
                head, tail = whole[:-3], (whole[-3:] + (m.group(2) or "").lstrip(".")).rstrip("0")
                return f"{int(head):,}" + (f".{tail}" if tail else "") + " million"
            new = re.sub(r"\b(\d{1,3}(?:,\d{3})+|\d{4,})(\.\d+)?\s+thousand\b", to_m, amount)
            if new != amount:
                log(f"    capital {row.get('company')}: {amount!r} written in millions: {new!r}")
                row = dict(row, amount=new)
        out.append(row)
    return out


def told_in_capital(changed, rounds, log, must=()):
    """Chain 975 (curtailment try 4: ten of the year's 28 lines were rounds and purchases the Capital table tells, two pages above, and
    readers of every niche name the repetition): the year's list without the money events that have a Capital row, of the same
    company and month, with the row's amount in the line."""
    kept = []
    for x in changed:
        text = x["text"]["text"]
        row = next((y for y in rounds if isinstance(y.get("date"), str) and isinstance(y.get("amount"), str) and y["date"][:7] == x["date"][:7]
                    and any(opens_with_company(text, n_) for n_ in [str(y["company"])] + ([y["investors"]] if isinstance(y.get("investors"), str) else []))
                    and set(usd_amounts(y["amount"])) & set(usd_amounts(text))), None)
        # a line that says more than the row can (LanzaJet's value before the money, the new holder of a stake) stays
        if row is None or text in must or len(sentences(text)) > 2 or re.search(r"\bvalu(?:es?|ed|ing|ation)\b", text):
            kept.append(x)
        else:
            log(f"    last twelve months: told by the Capital row of {row['company']}, {row['date']}; not told twice: {text[:90]!r}")
    return kept


def one_row_a_round(rounds, log):
    """Chain 845 (both readers of storage try 5: Peak Energy's one Series B stood as two Capital rows, its first close
    of October and its extension of November): two rows of one company whose kinds name the same round (Series B) are
    one round. The later row stays, since it gives the round's total, and takes the earlier row's investors where its
    own name none that led or invested (an arranger of debt alone), with the earlier row's sources. Rows come newest
    first."""
    out, seen = [], {}
    for x in rounds:
        kind = x.get("kind") if isinstance(x.get("kind"), str) else ""
        m = _ROUND_NAME.search(kind)
        key = (str(x.get("company", "")).strip().lower(), m.group(0).lower()) if m and isinstance(x.get("company"), str) else None
        if key and key in seen:
            first = seen[key]
            inv, mine = x.get("investors"), first.get("investors")
            if isinstance(inv, str) and inv and (not isinstance(mine, str) or not mine or re.search(r"\((?:arranged|debt)", mine)):
                first["investors"] = inv + ("; " + mine if isinstance(mine, str) and mine else "")
                first["sources"] = list(dict.fromkeys(list(first.get("sources") or []) + list(x.get("sources") or [])))
            log(f"    capital: {x.get('company')}'s {m.group(0)} is one round; the row of {x.get('date')} is told in the row of {first.get('date')}")
            continue
        if key:
            seen[key] = x
        out.append(x)
    return out


def gone_companies(r, players, rounds, log):
    """Chain 825 (both readers of storage try 1: Natron Energy stood as a private sodium-ion maker building a factory; it
    ceased operations in September 2025): a company that a passage the run cited says has shut down, entered liquidation
    or filed for bankruptcy is left out of the companies, and its Capital rows with it. The passage must name the company
    in the same sentence."""
    gone = {}
    for p in players:
        head = next((w for w in re.findall(r"[A-Za-z][A-Za-z0-9-]{2,}", p["name"]) if w.lower() not in _GENERAL_WORDS), "")
        if not head:
            continue
        for x in r.sources.values():
            for passage in [x.get("title") or ""] + list(x.get("cited") or []):
                for sent in sentences(passage):
                    if re.search(rf"\b{re.escape(head)}\b", sent) and _GONE.search(sent) and gone_says(head, sent):
                        gone[p["name"]] = (x["id"], sent.strip())
                        break
                if p["name"] in gone:
                    break
            if p["name"] in gone:
                break
    # chain 975 (home solar try 2: SunPower, listed, left out for the bankruptcy of the older SunPower Corporation, and Freedom Forever,
    # whose bankruptcy the reader should see): a company of the checked store keeps its row, and its line says so from the checked event
    held = {k for x in getattr(r, "store_rows", None) or [] if x.get("status") for k in tb.corp_keys(x["name"])}
    for p in players:
        if p["name"] in gone and tb.corp_keys(p["name"]) & held:
            sid, sent = gone.pop(p["name"])
            e = next((e for e in getattr(r, "year_events", None) or [] if p["name"] in sentences(e["what"])[0] and _GONE.search(sentences(e["what"])[0]) and not re.search(r"\b(?:original|former|old)\b", e["what"])), None)
            if e is not None and isinstance(p.get("value"), str) and not re.search(r"\b(?:Chapter (?:7|11)|bankrupt\w*|liquidat\w*)\b", p["value"]):
                said_ = sentences(e["what"])[0]
                p["value"] = f"{p['value'].rstrip()} On {iso_in_words(e['date'])}, {said_[:1].lower() + said_[1:] if re.match(r'(?:The|A|An) ', said_) else said_}"
                p["sources"] = list(dict.fromkeys(list(p.get("sources") or []) + list(e["ids"])))
            log(f"    company {p['name']}: a passage of {sid} says a company of that name has stopped; its checked row stays" + (", with the event" if e is not None else ""))
    for name, (sid, sent) in gone.items():
        log(f"    company {name}: {sid} says it has stopped operating ({sent[:120]!r}); left out, with its Capital rows")
    keys = [tb.corp_keys(n) for n in gone]
    return ([p for p in players if p["name"] not in gone],
            [x for x in rounds if not any(k & tb.corp_keys(x["company"]) for k in keys)])


SCHEMA_SCOPE = obj({"companies": ARR(obj({"n": INT, "in_scope": BOOL, "why": S})), "events": ARR(obj({"n": INT, "in_scope": BOOL, "why": S}))})


def out_of_scope(r, niche, sc, players, rounds, changed, log):
    """Chain 825 (both readers of storage try 1: a home-battery maker, a thermal-storage maker and a battery recycler
    stood among the companies and the year's events of a report whose scope left all three out): one call on the small
    model reads the report's own scope lines against each company and each event of the twelve months, and those it
    places outside are left out, with their Capital rows. A failed call leaves everything as it was."""
    if not (players or changed) or not sc.get("out_of_scope"):
        return players, rounds, changed
    held_ = getattr(r, "store_rows", None) or []
    if held_ and any(e.get("ev") for e in changed):
        # chain 975 (curtailment: a line the writer put out of scope took Intersect, its USD 5.9 billion purchase and two
        # first-rank events out of a list built for the niche): what a second reader's store holds for this niche is in it;
        # the check is asked only of what the writer added
        mine = [p for p in players if st_.match(p["name"], held_, tb.corp_keys)]
        rest = [p for p in players if p not in mine]
        if rest:
            stay, rounds, _ = out_of_scope_asked(r, niche, sc, rest, rounds, [], log)
            players = [p for p in players if p in mine or p in stay]
        return players, rounds, changed
    return out_of_scope_asked(r, niche, sc, players, rounds, changed, log)


def out_of_scope_asked(r, niche, sc, players, rounds, changed, log):
    """The one call of out_of_scope and its answer applied."""
    rec = getattr(r, "scope_record", None)
    if rec and getattr(r, "client", None) is None:      # assembled again: the run's own answers, by company and by event
        out_c = {n: rec["companies"][p["name"]][1] for n, p in enumerate(players, 1) if (rec.get("companies") or {}).get(p["name"], [True])[0] is False}
        out_e = {n: rec["events"][e["text"]["text"][:160]][1] for n, e in enumerate(changed, 1) if (rec.get("events") or {}).get(e["text"]["text"][:160], [True])[0] is False}
        return _scope_kept(r, sc, players, rounds, changed, out_c, out_e, log)
    lines = "\n".join(f"- in: {clean(x.get('item', ''))}" for x in sc.get("in_scope") or []) + "\n" + \
        "\n".join(f"- out: {clean(x.get('item', ''))}" for x in sc.get("out_of_scope") or [])
    comp = "\n".join(f"{n}. {p['name']}: {p.get('kind', '')}; {p.get('role', '') if isinstance(p.get('role'), str) else ''}" for n, p in enumerate(players, 1))
    ev = "\n".join(f"{n}. {e['date']}: {e['text']['text'][:300]}" for n, e in enumerate(changed, 1))
    try:
        got = ask_json(r, "classify: companies and events against the scope", (
            "A market report on a niche of the energy system states its scope: what is in, and what is out. For each company and "
            "each event listed, say whether it falls inside the scope. A company is outside when its main business is a "
            "technology or activity the scope puts out (use what you know of the company when its line says little); an "
            "event is outside when it is about such a company or activity. When in doubt, it is inside."),
        # chain 875 (datacenter tries 7, runs 285a2c and 532f8f: with the stage's lines added up to 80 the answer ran past 2,500
        # tokens, the call failed and nothing was left out; SB Energy's listing and a datacenter's purchase stood in the list)
            f"Niche: {niche}\n\nScope:\n{lines}\n\nCompanies:\n{comp or '(none)'}\n\nEvents:\n{ev or '(none)'}", SCHEMA_SCOPE, model=SMALL, max_tokens=8000)
    except Exception as exc:      # noqa: BLE001  the check is a filter: without it the lists stand as they were
        log(f"    scope check: the call failed ({type(exc).__name__}); nothing left out")
        return players, rounds, changed
    out_c = {x["n"]: clean(x.get("why", "")) for x in got.get("companies") or [] if isinstance(x.get("n"), int) and x.get("in_scope") is False}
    out_e = {x["n"]: clean(x.get("why", "")) for x in got.get("events") or [] if isinstance(x.get("n"), int) and x.get("in_scope") is False}
    r.scope_record = {"companies": {p["name"]: [n not in out_c, out_c.get(n, "")] for n, p in enumerate(players, 1)},
                      "events": {e["text"]["text"][:160]: [n not in out_e, out_e.get(n, "")] for n, e in enumerate(changed, 1)}}
    return _scope_kept(r, sc, players, rounds, changed, out_c, out_e, log)


OWNED_YEAR_MOST = 16      # chain 975 (readers of uranium, crude and curtailment: 28 lines, "about 15 wanted"): of a checked store, the 16 of most weight
YEAR_MOST = 28      # chain 875: the most lines of the last twelve months a report lists (14 in chain 845; 20 until reader A of
# datacenter try 6 named FERC's PJM co-location order of 18 December 2025 and Google's purchase of Intersect, both held first-rank; 24 until datacenter try 7, where 27 lines of the first rank stood
# after the checks and the newest of the second rank, both readers' first fault, were cut)
_OWN_CAPITAL = re.compile(r"initial public offering|\bipo\b|\bs-1\b|go(?:ing)? public|listing|\bround\b|series [a-h]\b|raised|"
                          r"financing|private placement|bankrupt|chapter (?:7|11)\b|ceased operations|wound down")


_POLICY_WORDS = re.compile(r"\b(?:rules?|rulemaking|regulations?|guidance|polic(?:y|ies)|programmes?|programs?|initiative|tariffs?|laws?|acts?|bills?|executive order)\b", re.I)


_TITLE_GENERIC = {"The", "USD", "MW", "GW", "MWh", "Energy", "Power", "Department", "Data", "Center", "Centers", "United", "States",
                  "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
                  "December", "Series", "Inc", "Corp", "LLC", "Company", "Group", "Nuclear", "Electric", "Grid", "Federal", "State"}
_STAGE_ROUND = re.compile(r"\b(Series [A-H](?:-\d)?|[Ss]eed(?: round)?|[Pp]re-seed|[Ss]trategic (?:funding )?round|[Gg]rowth round|[Bb]ridge round)\b")
_USD_AMOUNT = re.compile(r"\bUSD (\d[\d,.]*(?: (?:million|billion))?)")


def stage_round(name, year_events):
    """Chain 875: a private company's latest round as the stage's lines of a private round tell it ("Series A, USD 33
    million, February 2026"), with the lines' source ids; None when no line of the kind names the company by its key
    word, or the line gives no round's name or no amount."""
    keys = tb.corp_keys(name)
    mine = [y for y in year_events if y.get("kind") == ev.KINDS[2] and keys & tb.corp_keys(str(y.get("actor") or ""))
            or y.get("kind") == ev.KINDS[2] and any(re.search(rf"\b{re.escape(k)}\b", y.get("what") or "", re.I) for k in keys if len(k) >= 3)]
    mine.sort(key=lambda y: y["date"], reverse=True)
    for y in mine:
        kind, amount = _STAGE_ROUND.search(y["what"]), _USD_AMOUNT.search(y["what"])
        if kind and amount:
            k = kind.group(1)
            return ", ".join([k[:1].upper() + k[1:], f"USD {amount.group(1)}", iso_in_words(y["date"][:7])]), list(y["ids"]), str(y.get("actor") or "")
    return None


MANY_DONE = 50      # chain 875: a market whose own count of things done has passed this is past its pilots
_FIVE = re.compile(r"[a-z]{5,}")      # chain 875: a word of five letters or more, for fact_tells


def many_done(trends):
    """Chain 875: the latest value of a drawn trend that counts the niche's own things done (a variable of a count, not of
    the whole fleet), with its title, when it has passed MANY_DONE; else ""."""
    for t in trends or []:
        s = t.get("series") or {}
        sid = str(s.get("id") or "")
        if not sid or whole_fleet(sid) or not re.search(r"count", sid.split("|")[-1], re.I):
            continue
        rows = ((t.get("table") or {}).get("rows")) or []
        try:
            last = float(str(rows[-1][1]).replace(",", ""))
        except (IndexError, ValueError, TypeError):
            continue
        if last >= MANY_DONE:
            return f"{last:g} ({t.get('title')})"
    return ""


def fact_tells(fact, text):
    """Chain 875: does the Policy paragraph already tell this event? Most of the event's words of five letters or more
    (three at least) and every figure it gives are in the paragraph."""
    fact = fact.get("text", "") if isinstance(fact, dict) else str(fact or "")
    words = set(_FIVE.findall((text or "").lower())) - _GENERAL_WORDS
    if not fact or len(words) < 3:
        return False
    have = set(_FIVE.findall(fact.lower()))
    figures = ev.quantities(text)
    return len(words & have) >= 0.6 * len(words) and figures <= ev.quantities(fact)


_LOAN_TO = re.compile(r"\bloan\b(?:[^.]|\.(?=\d))*?\b(?:to|across|for) (?:the )?(?:[A-Z][\w&.-]+ ){1,3}[A-Z][\w&.-]+'s\b"
                      r"|\bloan\b(?:[^.]|\.(?=\d))*?\bto (?:[A-Z][\w&.-]+ ){0,2}(?:Energy|Power|Electric|Corp(?:oration)?|Inc|Company|LLC|Cooperative)\b")


def loan_to_company(text):
    """Chain 875: a sentence of a loan, a loan guarantee or a loan commitment to one company, named by its possessive
    ("across Constellation Energy's plants") or after "to" with a company's word ("to Georgia Power and Alabama Power")."""
    return bool(_LOAN_TO.search(text or ""))


def plant_decision(text, kind, players):
    """Chain 875 (reader A of nuclear try 6: "approved Holtec's emergency request to remove a tilted fuel assembly" is
    "not policy at all", and three of the five Policy lines repeated the year's list): a regulator's decision on one
    company of the Companies table, with no rule, programme or law in it, is that company's event, not policy."""
    if kind != ev.KINDS[5] or _POLICY_WORDS.search(text or ""):
        return False
    if re.search(r"\b(?:[2-9]|\d{2,}) (?:[\w-]+ ){0,3}projects\b", text or "", re.I):      # geothermal try 4: "$99 Million for 21 Projects" is a program's round
        return False
    # try 7 of chain 875: the NRC's assessments for the Crane and Duane Arnold restarts name the plant, not its owner
    if _ONE_PLANT.search(text or ""):
        return True
    # chain 905 (time to connect try 3: the Federal Energy Regulatory Commission stood as a "company", and every FERC
    # order, the year's queue rules among them, was read as "a decision on one company's plant" by its word "Federal"):
    # a government body is not a company here, and a word that only qualifies is no company's key
    return any(re.search(rf"\b{re.escape(k.split()[0])}\b", text or "", re.I)
               for p in players or [] if not _GOV_BODY.search(f"{p.get('name', '')} {p.get('status') or ''}")
               for k in tb.corp_keys(p.get("name", "")) if k and len(k.split()[0]) >= 4 and k.split()[0].lower() not in _QUALIFIERS)


# chain 905 (time to connect try 3: "Speed to Power Investments ... to Lower Electricity Costs" kept for "cost", which the
# niche's "network upgrade costs" holds): words any agency's release holds say nothing of the niche
_POLICY_GENERIC = {"cost", "price", "state", "investment", "reliability", "improve", "lower", "announce", "support", "department",
                   "federal", "national", "billion", "million", "program", "fund", "funding", "plan", "rule", "order", "year", "time"}
_GOV_BODY = re.compile(r"\b(?:Government|Commission|Department of|Agency|Administration|Regulatory|Federal Energy|Bureau|Ministry|Office of)\b")


_ONE_PLANT = re.compile(r"\b(?:power plant|nuclear plant|reactor(?: vessel)?|units? \d|energy center|generating station|nuclear station|clean energy center)\b", re.I)


def opens_with_company(text, name):
    """Chain 875 (nuclear try 6 of chain 845: "Holtec Nuclear Corporation postponed the initial public offering" and
    "Holtec withdrew its initial public offering registration" were left out of the list while the row "Holtec
    International" stood; every reader of tries 4 to 6 named the offering missing): an event is a kept company's own when
    it opens with the company's whole name, or with the key word of its name and is about that company's own capital or
    survival (a listing, a round, a financing, a bankruptcy); its purchase of another business is not (the same assembly
    kept Constellation's purchase of Calpine, a gas company, which a reader of try 5 called off the niche)."""
    low = (text or "").lower()
    if low.startswith(name.lower() + " "):
        return True
    first = " ".join(re.findall(r"[a-z0-9]+", low)[:4])
    return bool(_OWN_CAPITAL.search(low)) and any(re.match(rf"(?:the )?{re.escape(k.split()[0])}\b", first)
                                                 for k in tb.corp_keys(name) if k and len(k.split()[0]) >= 4)
_QUALIFIERS = {"electric", "electrical", "residential", "commercial", "industrial", "general", "federal", "private", "public", "utility",
               "distributed", "traditional", "conventional", "existing", "offshore", "onshore", "foreign", "domestic", "retail", "wholesale"}
_RULE_KIND = re.compile(r"^(?:order or decision|law, tax guidance|market design)")


def stage_keeps(r, changed, out_e, log, players=None, out_c=None):
    """Chain 845 (storage run 9406ae: the scope check left Treasury's Notice 2026-15 out of the year's list, "regulatory
    in nature and does not describe an event"; the stage had read it on the IRS's page and ranked it first): an order, a
    law, a tax guidance or a market rule the stage ranked first is the niche's own, and the scope check, which reads the
    line alone, does not leave it out."""
    events = first_ranked(r)
    kept = dict(out_e)
    for n, e in enumerate(changed, 1):
        if n in kept and any(y["date"][:7] == e["date"][:7] and set(y.get("ids") or []) & set(e["text"]["sources"]) for y in events):
            log(f"    last twelve months: the scope check placed a rule the stage ranked first outside ({kept[n][:80]}); it stays: {e['text']['text'][:90]!r}")
            del kept[n]
    # storage run a58af6: the same check left out Form Energy's round ("funding driven by data center demand") and kept
    # the company's row, so the report gave the round in the row and not in Capital or the year's list: an event that
    # opens with the name of a company the check kept inside is that company's, and stays
    if players is not None:
        inside = [p["name"] for n, p in enumerate(players, 1) if n not in (out_c or {})]
        for n, e in enumerate(changed, 1):
            who = next((x for x in inside if n in kept and opens_with_company(e["text"]["text"], x)), "")
            if who:
                log(f"    last twelve months: the scope check placed an event of {who} outside ({kept[n][:80]}) and kept the company; the event stays: {e['text']['text'][:90]!r}")
                del kept[n]
    return kept


def first_ranked(r):
    """The orders, laws, tax guidance and market rules the stage ranked first: the niche's own."""
    return [y for y in getattr(r, "year_events", None) or [] if int(y.get("rank") or 3) == 1 and _RULE_KIND.match(str(y.get("kind") or ""))]


def stage_keeps_company(r, sc, players, out_c, log):
    """Chain 845 (storage run a58af6): a company the scope check placed outside stays when the scope's own lines name it
    (its in-scope items or its sub-segments: "Thermal batteries such as Antora Energy's")."""
    lines = " ".join(clean(str(x.get(k, ""))) for part in ("in_scope", "sub_segments") for x in sc.get(part) or [] if isinstance(x, dict) for k in ("item", "name", "what"))

    def named(name, text):
        return any(re.search(rf"\b{re.escape(k)}\b", text.lower()) for k in tb.corp_keys(name) if len(k) >= 4)
    kept = dict(out_c)
    for n, p in enumerate(players, 1):
        if n in kept and named(p["name"], lines):
            log(f"    company {p['name']}: the scope check placed it outside ({kept[n][:80]}); the scope's own lines name it; it stays")
            del kept[n]
    return kept


def _scope_kept(r, sc, players, rounds, changed, out_c, out_e, log):
    """The scope check's answers, less what the scope's own lines and the stage overrule, applied."""
    out_c = stage_keeps_company(r, sc, players, out_c, log)
    # chain 905 (both readers of time to connect try 1: GridCARE, whose platform helps data centers reach power, stood
    # among the companies of a report whose scope put large loads out, and two transmission loans led Capital in a report
    # whose scope put transmission out): what the model's check let stand, the scope's own words leave out, a company by
    # two of an out line's words or one two-word name, a Capital row by the line's head word as well
    own_ = scope_words(f"{sc.get('definition', '')} " + " ".join(str(x.get("item", "")) for x in sc.get("in_scope") or []))
    # chain 975 (rehearsals: Voltera, Paces and Splight left out by a word of an out line, though the check itself had placed
    # them inside): a company of the checked store is the check's to place, not a shared word's
    held_ = getattr(r, "store_rows", None) or []
    for n, p in enumerate([] if held_ else players, 1):      # (Emerald AI, answered inside by the check, went by a shared word)
        line_ = next((x["item"] for x in sc.get("out_of_scope") or [] if scope_out(x.get("item", ""), f"{p.get('kind') or ''} {p.get('role') or p.get('metric') or ''} {p['value'] if isinstance(p.get('value'), str) else ''}", own_)), None)
        if n not in out_c and line_:
            out_c[n] = f"the scope leaves out {clean(line_)[:80]}"
    kept_ = list(rounds) if held_ else []
    for x in [] if held_ else rounds:
        text_ = f"{x.get('company', '')} {x.get('kind', '')}"
        line_ = next((y["item"] for y in sc.get("out_of_scope") or [] if scope_out(y.get("item", ""), text_, own_) or head_out(y.get("item", ""), text_, own_)), None)
        if line_:
            log(f"    capital {x['company']}: its row falls under the scope's out line {clean(line_)[:70]!r}; left out")
            _ROWS_GONE.append(x["company"])
            continue
        kept_.append(x)
    return _scope_apply(players, kept_, changed, out_c, stage_keeps(r, changed, out_e, log, players, out_c), log)


def _scope_apply(players, rounds, changed, out_c, out_e, log):
    """The companies and events the scope check placed outside, left out (with a company's Capital rows), each logged."""
    gone = [p["name"] for n, p in enumerate(players, 1) if n in out_c]
    for n, p in enumerate(players, 1):
        if n in out_c:
            log(f"    company {p['name']}: outside the report's scope ({out_c[n][:120]}); left out, with its Capital rows")
    for n, e in enumerate(changed, 1):
        if n in out_e:
            log(f"    last twelve months: outside the report's scope ({out_e[n][:100]}); left out: {e['text']['text'][:100]!r}")
    def named(name, text):
        return any(re.search(rf"\b{re.escape(k)}\b", text.lower()) for k in tb.corp_keys(name) if len(k) >= 4)
    out_texts = [e["text"]["text"] for n, e in enumerate(changed, 1) if n in out_e]
    rounds_ = []
    for x in rounds:
        if any(named(g, x["company"]) or named(x["company"], g) for g in gone) or any(named(x["company"], t) for t in out_texts):
            log(f"    capital {x['company']}: its company is outside the report's scope; the row is left out")
            gone.append(x["company"])
            continue
        rounds_.append(x)
    _SCOPE_GONE[:] = list(dict.fromkeys(gone))
    return ([p for n, p in enumerate(players, 1) if n not in out_c], rounds_,
            [e for n, e in enumerate(changed, 1) if n not in out_e and not any(named(g, e["text"]["text"]) for g in gone)])


_SCOPE_GONE = []      # the companies the scope check left out in this run, for the Capital lead
_ROWS_GONE = []       # chain 875: the companies whose Capital row a rule left out in this run (no source dates it)


def gone_named(fact, log, rounds=None):
    """Chain 825 (storage run aef123: the Capital lead named Base Power's round after its row was left out): a sentence of
    the Capital lead that names a company the scope check left out is not written. Chain 875 (datacenter try 6: "Among the
    private rounds found are VoltaGrid's USD 1 billion investment" over a table whose VoltaGrid row no source dated): nor
    one that names a company whose Capital row was left out and that has no other row."""
    held = {k for x in rounds or [] for k in tb.corp_keys(x["company"])}
    # chain 975 (pellets try 3: Albioma, a buyer in the table, had no row under Companies, and the lead's sentence went)
    held |= {k for x in rounds or [] if isinstance(x.get("investors"), str) for n_ in re.split(r",| and |;|\(", x["investors"]) if n_.strip() for k in tb.corp_keys(n_)}
    # chain 975 (pellets try 4: "Albioma bought 80 percent of Archer Forest Products from Fram" went for its seller's missing
    # row, and "No funding round was found for Enviva, Highland Pellets, Fram ..."): the seller of a deal that has a row, or a
    # company named to say that nothing was found, takes no sentence out
    gone = [g for g in [*_SCOPE_GONE, *_ROWS_GONE] if not tb.corp_keys(g) & held] if rounds else list(_SCOPE_GONE) + list(_ROWS_GONE)
    if not gone or not isinstance(fact, dict) or not fact.get("text"):
        return fact
    keep_, cut = [], []
    for sent in sentences(fact["text"]):
        hit = "" if re.match(r"No (?:[\w-]+ ){0,4}(?:rounds?|money|financing)\b", sent) else next(
            (g for g in gone if any(re.search(rf"(?<!from )(?<!from the )\b{re.escape(k)}\b", sent.lower()) for k in tb.corp_keys(g) if len(k) >= 4)), "")
        (cut if hit else keep_).append(sent)
    if cut:
        log(f"    capital fact: {len(cut)} sentence(s) naming a company outside the scope or with no Capital row not written: {cut[0][:100]!r}")
    return dict(fact, text=" ".join(keep_), sources=fact.get("sources", []) if keep_ else [])      # no sentence, no source list


def named_have_rows(fact, players, log):
    """Chain 825 (both readers of datacenter try 3: "Vistra and Applied Digital are named in the prose but have no rows";
    storage run 6db7fe named eight companies whose rows were left out): in the companies' lead, a company named in a
    bracketed list ("developers (Liminal Energy, Jupiter Power, Arevon)") that has no row is taken out of the list, and a
    group left with no company goes with it."""
    text = fact.get("text", "") if isinstance(fact, dict) else ""
    if not text or not players:
        return fact
    have = [tb.corp_keys(p["name"]) for p in players]
    gone = []

    def group(m):
        names = [n.strip() for n in re.split(r",\s*|\s+and\s+", m.group(2)) if n.strip()]
        # chain 845: "NextEra Energy at Duane Arnold" is NextEra Energy, which has a row (the name up to "at", "in", "for")
        kept = [n for n in names if any(tb.corp_keys(re.split(r"\s+(?:at|in|for|with|of)\s+", n)[0]) & k for k in have)]
        gone.extend(n for n in names if n not in kept)
        if not kept:
            return "\x00"
        return f"{m.group(1)} ({', '.join(kept[:-1]) + ' and ' + kept[-1] if len(kept) > 1 else kept[0]})"
    again = re.sub(r"([A-Za-z][A-Za-z ,'-]{2,80}?) \(([^()]{3,300})\)", group, text)
    if not gone:
        return fact
    # chain 875 (reader B of datacenter try 8: the Companies section opened ", a utility group (Southern Company), ...",
    # its first group, "The companies are nuclear and other power producers (Constellation Energy, Vistra Corp.)", gone
    # with the words that began the sentence): when the first group goes, the sentence's opening stays
    opening = re.match(r"((?:The|Its|Their|Those) [\w ,'-]{0,40}?\b(?:are|include|includes)\b) ", text)
    if again.startswith("\x00") and opening:
        again = opening.group(1) + " " + re.sub(r"^\x00(?:,\s*(?:and\s+)?|\s+and\s+|\s+)?", "", again)
    again = re.sub(r"(?:,\s*(?:and\s+)?|\s+and\s+|\s+)?\x00", "", again)
    if ") and " not in again:      # the list's last two groups joined again
        # chain 845: "(A and B), and a developer (C)." was written ") and and a developer"; the list's own "and" is taken
        again = re.sub(r"\), (?:and )?([^()]*\([^()]*\))(\s*\.)", r") and \1\2", again, count=1)
    again = re.sub(r"\binclude\s*,\s*", "include ", again)
    if "\x00" in again or len(again.split()) < 6:
        log(f"    companies' lead: it named companies with no row ({', '.join(gone)[:120]}) and nothing of it stands; not written")
        return dict(fact, text="")
    log(f"    companies' lead: companies with no row taken out of it ({', '.join(gone)[:120]}): {again[:140]!r}")
    return dict(fact, text=again)


def amount_words(amount, currency):
    """Session 12410 (window 3's hostile read T14): a round's amount with its currency once ("66 million USD", never
    "66 million USD USD"), and nothing for an amount with no figure in it ("not disclosed"), which the cell then marks."""
    a, c = (amount or "").strip(), (currency or "").strip()
    if not re.search(r"\d", a):
        return ""
    # session 14500: one form for every row ("1.52 billion USD", never "$1.52 billion USD" or "$370M USD")
    if c.upper() in ("USD", "US$", "$", "") and (c or "$" in a or re.search(r"\bUSD\b", a)):
        a = re.sub(r"(?:US\$|\$)\s*", "", a)
        a = re.sub(r"\s*\bUSD\b\s*", " ", a).strip()
        a = re.sub(r"(\d)\s*(bn|mm|B|M|K)\b", lambda m: f"{m.group(1)} {({'b': 'billion', 'bn': 'billion', 'm': 'million', 'mm': 'million', 'k': 'thousand'})[m.group(2).lower()]}", a)
        c = "USD"
    m = re.fullmatch(r"((?:up to|more than|about|at least) )?([\d.,]+) (a|per) (share|unit|warrant)", a, re.I)
    if m and c:      # chain 975 (EV try 3: "2.00 a share USD")
        return f"{m.group(1) or ''}{c} {m.group(2)} {m.group(3)} {m.group(4)}"
    return a if not c or re.search(rf"\b{re.escape(c)}\b", a) else f"{a} {c}"


# Session 12410 (window 3's hostile read T6, T7, T15): a figure stated as the drawn series' value for a year that the series
# itself gives otherwise ("The 2025 median build took 61 months" over a chart of 65.3). A number written in the series' own
# unit and tied to a period (in 2025, in December 2025, or a title's leading "The 2025") that the series holds is compared
# with the series' value there at the number's own precision; a figure that differs is replaced by the series' value, and
# logged. No model is called: a figure in another unit (a capacity factor beside a series in MWh) is not read here.
MONTH_RX = "January|February|March|April|May|June|July|August|September|October|November|December"
_PERIOD = rf"(?:({MONTH_RX})\s+)?(\d{{4}})\b"


def unit_rx(unit):
    """The ways a sentence writes a series' unit, as a pattern; None for a unit it cannot be told by."""
    u = (unit or "").strip()
    low = u.lower()
    if not u or low in ("count", "number", "index"):
        return None
    if low in ("pct", "percent", "%"):
        return r"%|\s?percent\b"
    if low in ("month", "months", "year", "years"):
        return rf"\s{low.rstrip('s')}s?\b"
    if low.endswith("mw"):
        return r"\s" + re.escape(u) + r"(?![A-Za-z])"
    return r"\s" + re.escape(u) + r"s?\b"


def series_checked(t, s, log, where):
    """The text with each figure it states as the series' value for a period the series holds set to that value."""
    rx_u = unit_rx(s.get("unit"))
    if not rx_u and clean(s.get("unit", "")).lower() in _COUNT_UNITS:
        # chain 825 (session 15201, run b8277f's "95 operating reactors in 2026" beside a series that holds 94): a count is
        # told by the thing it counts, the plural nouns of its title, up to two words after the figure
        things = [w for w in re.findall(r"[a-z]{4,}s\b", clean(s.get("title", "")).lower()) if w not in ("states", "years", "months", "hours", "days")]
        if things:
            rx_u = r"(?:\s+[a-z-]+){0,2}\s+(?:" + "|".join(re.escape(w.rstrip("s")) for w in things) + r")s?\b"
    if not t or not rx_u or not s.get("points"):
        return t
    by = {}
    for p, v in s["points"]:
        by.setdefault(str(p)[:4], []).append((str(p)[:7], v))
    out, shift = t, 0
    for m in re.finditer(rf"(?<![\w.,])(\d[\d,]*(?:\.\d+)?)(?:{rx_u})", t, re.I):      # chain 975: the 4 of "D4 credits" is a name
        # the period in the same clause: after the figure, or just before it ("in 2025 at 65.3 months"); never across a comma
        after = re.match(rf"[^\d;,.]{{0,40}}?\b(?:in|for|during|as of|by)\s+{_PERIOD}", t[m.end():m.end() + 70], re.I)
        lead = r"|^(?:the\s+)?" if m.start() <= 90 else ""      # a title's leading year, only at the text's own start
        before = re.search(rf"(?:\b(?:in|for|during|as of)\s+{lead}){_PERIOD}[^\d;,.]{{0,30}}$", t[max(0, m.start() - 90):m.start()], re.I) \
            if not after else None
        g = after or before
        if not g:
            continue
        month, year = g.group(1), g.group(2)
        pts = by.get(year, [])
        if month:
            pts = [x for x in pts if x[0] == f"{year}-{MONTH_RX.split('|').index(month.capitalize()) + 1:02d}"]
        if len(pts) != 1 or pts[0][1] is None:
            continue
        # chain 975 (time to connect: "1.9 months shorter than in 2024" written "62.7 months shorter than in 2024"): a change
        # against a year is no level of that year; it is held against the difference by relative_span and the number check
        # (home solar try 3: "47 percent (144 MW) less than in September 2025" printed as 306 MW, the level: the bracket hid it)
        if re.match(r"\s*\)?\s*(?:more|fewer|less|higher|lower|longer|shorter|above|below|later|earlier)\b", t[m.end():], re.I):
            continue
        num = m.group(1)
        d = len(num.split(".")[1]) if "." in num else 0
        w, v = float(num.replace(",", "")), float(pts[0][1])
        if abs(w - v) <= 0.5 * 10 ** -d + 1e-9:
            continue
        new = f"{v:,.{d}f}" if ("," in num or (d == 0 and abs(v) >= 10000)) else f"{v:.{d}f}"
        log(f"    {where}: {num} for {(month + ' ') if month else ''}{year} is not the series' value there ({plain_num(v)} {s.get('unit')}); written {new}")
        a, b = m.start(1) + shift, m.end(1) + shift
        out = out[:a] + new + out[b:]
        shift += len(new) - len(num)
    return out


def table_license(table):
    """Chain 825 (part C): a table's license as the coverage file states it, and the publishers held under a license the
    ERW does not have (license_status.csv); "" when the table is in neither."""
    import csv
    lic, held = "", ""
    path = os.path.join(ROOT, "warehouse", "metadata", "coverage.csv")
    if os.path.exists(path):
        with open(path, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                if row.get("table") == table:
                    lic = (row.get("license") or "").strip()
                    break
    path = os.path.join(ROOT, "warehouse", "metadata", "license_status.csv")
    if os.path.exists(path):
        with open(path, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                if row.get("table") == table and row.get("status") == "license needed":
                    held = (row.get("publishers") or "").strip()
                    break
    return lic + (f" (held: {held})" if held else "")


def table_publishers(table):
    """Session 12410 (T12): a table's publishers as the license record resolves them, through the tables a derived table
    is computed from (warehouse/metadata/license_tables.csv, written by scripts/licenses.py); [] when it names none."""
    import csv
    path = os.path.join(ROOT, "warehouse", "metadata", "license_tables.csv")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("table") == table:
                return [p.strip() for p in (row.get("publishers") or "").split(";") if p.strip() and not p.strip().startswith(("ERW", "Energy Research Warehouse"))]
    # chain 975 (crude try 4, reader a: "its source line does not name EIA as the other three charts' lines do"): a new table waits for
    # its license record; what its publisher is stands in its own name
    return ["EIA"] if table.startswith("eia_") or table in ("crude_price_gap_monthly", "geothermal_additions_annual") else []


def series_line(s):
    """The source line under a trend's chart, in the words each publisher's terms ask for."""
    if s["source"] == "ERW":
        # session 12410 (T12): the table's own publishers first, as their licenses ask (Berkeley Lab's CC BY 4.0)
        who = table_publishers(s["url"][4:])
        # chain 825 (storage try 1: "CAISO, ERCOT and SPP" under a series of CAISO alone): a series of one publisher's
        # entity names that publisher
        ent = str(s.get("id", "")).split("|")[1].split(":")[0] if str(s.get("id", "")).count("|") >= 2 else ""
        mine = [w for w in who if ent and w.lower() == ent.lower()]
        # chain 930 (queue try 1: "CAISO, ERCOT and SPP" under requests withdrawn from CAISO's queue, entity
        # iso_queue:caiso): a publisher named by any part of the entity after the table's own prefix
        parts = [p for p in re.split(r"[:_]", str(s.get("id", "")).split("|")[1])[1:] if p] if str(s.get("id", "")).count("|") >= 2 else []
        mine = mine or [w for w in who if any(w.lower() == p.lower() for p in parts)]
        who = mine or who
        by = (who[0] if len(who) == 1 else ", ".join(who[:-1]) + " and " + who[-1]) + ", via " if who else ""
        # chain 875: a series computed from an events table says how (the NRC's megawatts, its list's rows summed)
        how = next((e.get("how") for e in sr.EVENT_SERIES if e["id"] == s.get("id") and e.get("how")), "")
        return f"Source: {by}ERW table {s['url'][4:]}" + (f" ({how})" if how else "") + (f", retrieved {day_words(s['retrieved'])}" if s.get("retrieved") else "") + "."
    if s["source"] == "EIA":
        return f"Source: U.S. Energy Information Administration ({day_words(s['retrieved'])}), {s['title']}."
    if s["source"] == "FRED":        # session 175: the form FRED's "Cite" tab gives
        sid = s["url"][len(sr.FRED_CSV):] if s["url"].startswith(sr.FRED_CSV) else s["id"].split(":", 1)[-1]
        return (f"Source: {s['title']} [{sid}], retrieved from FRED, Federal Reserve Bank of St. Louis; "
                f"https://fred.stlouisfed.org/series/{sid}, {day_words(s['retrieved'])}.")
    return f"Source: {s['source']}, {s['title']}, retrieved {day_words(s['retrieved'])}."


# ---------------------------------------------------------------------------------------------
# the internal table (service connection; never the site's public key)
# ---------------------------------------------------------------------------------------------

def db():
    import psycopg
    url = os.environ.get("SUPABASE_DB_URL")
    if not url:
        try:
            from dotenv import dotenv_values
            url = dotenv_values(os.path.join(ROOT, ".env")).get("SUPABASE_DB_URL")
        except ImportError:
            url = None
    if not url:
        raise RuntimeError("SUPABASE_DB_URL is not set: the run cannot be stored")
    return psycopg.connect(url, autocommit=True, connect_timeout=30)


def claim(conn, run_id):
    """Mark a queued run as running and return (niche, stage, geography), or None when it is not there or not queued."""
    row = conn.execute("update public.thesis_runs set status = 'running', started_at = now() where run_id = %s and status = 'queued' "
                       "returning niche, stage, geography", (run_id,)).fetchone()
    return row


def spent_today(conn):
    return float(conn.execute("select coalesce(sum(usd), 0) from public.thesis_runs where (requested_at at time zone 'utc')::date = (now() at time zone 'utc')::date").fetchone()[0])


GATE_WHY = ("few_words", "sector_only", "open", "command_line")


def gate_of(conn, run_id):
    """Session 169: what the gate on the niche stored with a run that was started with "Run anyway" (thesis_runs.gate,
    migration 026; site/lib/thesis/niche.ts), as the report carries it: {"forced": True, "why", "topic", "at"}, or
    None for a run that passed the gate. A database that does not hold the column yet answers with an error: the run
    then has no flag, as every run before the migration."""
    if conn is None:
        return None
    try:
        row = conn.execute("select gate from public.thesis_runs where run_id = %s", (run_id,)).fetchone()
    except Exception:
        return None
    return gate_flag(row[0] if row else None)


def gate_flag(g):
    """The stored gate as the report's flag, read as data: only a forced run has one, and only these four fields."""
    if isinstance(g, str):
        try:
            g = json.loads(g)
        except ValueError:
            return None
    if not isinstance(g, dict) or g.get("forced") is not True:
        return None
    why = g.get("why") if g.get("why") in GATE_WHY else "open"
    topic = g.get("topic") if isinstance(g.get("topic"), str) and re.fullmatch(r"[a-z_]{1,40}", g["topic"]) else None
    at = g.get("at") if isinstance(g.get("at"), str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}T[\d:.]{8,15}Z", g["at"]) else ""
    return {"forced": True, "why": why, "topic": topic, "at": at}


def finish(conn, run_id, report, request, key, usd):
    from psycopg.types.json import Jsonb
    conn.execute("update public.thesis_runs set status = 'done', finished_at = now(), usd = %s, report = %s, pitchbook_request = %s, "
                 "pitchbook_key = %s, note = '' where run_id = %s", (usd, Jsonb(report), Jsonb(request), key, run_id))


def fail(conn, run_id, note, usd):
    conn.execute("update public.thesis_runs set status = 'failed', finished_at = now(), usd = %s, note = %s where run_id = %s", (usd, note[:300], run_id))


BUCKET_STATE = "bucket:"        # --landscape-from bucket:<name>: a saved state kept in the private bucket (store.py, states/<name>.json.gz)


def ledger_rows():
    """This process's rows of the cost ledger, as the ledger wrote them. On the runner the ledger's file is the runner's
    own and is discarded with it, so a run's rows travel in its state (session 158). [] when the ledger is off."""
    try:
        import llm
        rows = llm.read_ledger()
        mine = os.environ.get("ERW_RUN_ID", "").strip() or llm._START
        return rows[rows["run_id"] == mine].to_dict("records")
    except Exception:
        return []


def keep_in_bucket(handle, in_bucket, name, state, log):
    """Session 158: a run whose evidence store is the bucket (the runner) keeps its state there too. The runner's files
    are discarded with it; the state holds the answers the run paid for (the notes, the structured rows) and its rows
    of the cost ledger. A refusal is logged and never costs the run: the local file is already written."""
    if not in_bucket or handle is None or not hasattr(handle, "keep_state"):
        return ""
    try:
        where = handle.keep_state(name, dict(state, ledger=ledger_rows()))
        log(f"state kept (bucket): {where}")
        return where
    except Exception as exc:
        log(f"STATE NOT KEPT IN THE BUCKET ({type(exc).__name__}: {str(exc)[:200]}); it is in the local file only")
        return ""


def one(conn, run_id, niche, stage, geography, args, log):
    """Run one claimed run and store it. Returns the spend."""
    cap = min(args.max_usd, RUN_USD)
    if args.spent_file:
        spent = json.load(open(args.spent_file))["usd"] if os.path.exists(args.spent_file) else 0.0
        cap = min(cap, args.session_cap - spent)
    elif conn is not None:
        cap = min(cap, DAY_USD - spent_today(conn))
    market = not COMPANY_SEARCH and not args.landscape_from and not args.landscape_only      # session 169
    pooled = list(getattr(args, "research_from", None) or [])
    first = (sum(POOLED_USD.values()) if market and pooled else sum(MARKET_USD[k] for k in MARKET_STAGES) if market else
             STAGE_USD["landscape"] + STAGE_USD["structure landscape"] + (0 if args.landscape_from else STAGE_USD["research a"] + STAGE_USD["structure a"]))
    if cap < first:          # a run that cannot reach its landscape is not started: nothing is spent on a report that cannot be written
        if conn is not None:
            fail(conn, run_id, "The spending limit for Thesis Builder is reached. The run did not start.", 0)
        log(f"run {run_id}: the spending limit is reached; not started")
        return 0.0
    t0, usd, r = time.time(), 0.0, None
    in_bucket, handle = False, None
    try:
        r = Careful(log, cap)
        if market and pooled:
            r.needs = POOLED_USD
        if conn is not None:      # chain 805: the stage reached, for the page's progress line (site/lib/thesis/progress.ts)
            r.on_stage = lambda stage: conn.execute("update public.thesis_runs set note = %s where run_id = %s and status = 'running'",
                                                    (f"stage: {stage}", run_id))
        state_dir = getattr(args, "state_dir", None) or STATE_DIR
        evidence_dir = getattr(args, "evidence_dir", None) or os.path.join(state_dir, "evidence")
        # session 147: the store is the private bucket when the service key is set (the runner has it), else the local file
        handle = None if (getattr(args, "no_evidence", False) or market) else es.open_store(evidence_dir, niche, stage, geography, mode=getattr(args, "evidence_store", "file"), log=log)
        if getattr(handle, "kind", "") == "bucket":
            handle.ensure_bucket()
            handle.load(niche, stage, geography)         # read once before anything is paid for: a store that cannot be read stops the run here
        if handle is not None:
            log(f"  evidence store ({handle.kind}): {handle.where}")
        in_bucket = getattr(handle, "kind", "") == "bucket"      # session 158: asked before the run, since a refused write turns the handle to the file
        landscape_from = args.landscape_from
        if landscape_from and str(landscape_from).startswith(BUCKET_STATE):
            # session 158: the saved state of an earlier run, read from the private bucket before anything is paid for
            name = str(landscape_from)[len(BUCKET_STATE):]
            os.makedirs(state_dir, exist_ok=True)
            landscape_from = os.path.join(state_dir, f"from_bucket_{name}.json")
            json.dump(es.read_state(name), open(landscape_from, "w", encoding="utf-8"), default=str)
            log(f"  the saved state {name} is read from the private bucket ({es.BUCKET}/{es.state_object(name)})")
        fetch = None if getattr(args, "no_fetch", True) else {"count": pg.Count(getattr(args, "fetch_count_file", None)), "raw_dir": getattr(args, "raw_dir", None),
                                                              "max_session": getattr(args, "fetch_session_cap", None) or pg.MAX_ADDRESSES_SESSION}
        if market:          # session 169: the market research; no company search, no tie checks, no page fetch
            report, request, key, state = execute_market(r, run_id, niche, stage, geography, log,
                                                         series_count=sr.Count(getattr(args, "series_count_file", None), getattr(args, "series_cap", None) or sr.MAX_REQUESTS_RUN),
                                                         raw_dir=getattr(args, "raw_dir", None), research_from=pooled,
                                                         events_from=getattr(args, "events_from", None))
        else:
            report, request, key, state = execute(r, run_id, niche, stage, geography, log, searches=args.searches, landscape_from=landscape_from, retrend=args.retrend, landscape_only=args.landscape_only,
                                                  evidence_path=handle, fetch=fetch)
        usd = r.cost
        # session 169: a run started with "Run anyway" on a niche the gate refused carries the flag on its report
        flag = gate_flag({"forced": True, "why": "command_line"}) if getattr(args, "run_anyway", False) else gate_of(conn, run_id)
        if flag:
            report["gate"] = flag
            log(f"  the gate: this run was started with Run anyway ({flag['why']}); its report is flagged")
        os.makedirs(state_dir, exist_ok=True)
        slug = re.sub(r"[^a-z0-9]+", "-", head_of(niche).lower()).strip("-")[:50]
        path = os.path.join(state_dir, f"{slug}_{run_id}.json")
        json.dump(dict(state, report=report), open(path, "w", encoding="utf-8"), default=str)
        log(f"state saved: {os.path.relpath(path, ROOT)}")
        keep_in_bucket(handle, in_bucket, f"{slug}_{run_id}", dict(state, report=report), log)
        if conn is not None:
            finish(conn, run_id, report, request, key, usd)
        f = report["funnel"]["stages"]
        drawn = sum(1 for t in report["trends"] if t.get("series"))
        line = (f"thesis run {run_id}: {r.calls} calls, {r.searches} searches, USD {usd:.4f}, {(time.time() - t0) / 60:.1f} min; trends {len(report['trends'])}"
                + (f" ({drawn} drawn with a real series)" if market else "") + f"; funnel {' > '.join(str(s['n']) for s in f) or 'a connector tab'}; state {os.path.relpath(path, ROOT)}")
        log(line); print(line)
    except Refused as exc:      # chain 905: refused by the fit check before any call was paid for
        usd = r.cost if r is not None else 0.0
        log(f"run {run_id} REFUSED by the fit check: {exc}")
        if conn is not None:
            fail(conn, run_id, str(exc), usd)
        print(f"thesis run {run_id} REFUSED: {exc}")
    except tb.Budget as exc:
        usd = r.cost if r is not None else 0.0
        log(f"run {run_id} stopped at its spending limit: {exc}")
        if getattr(r, "partial", None):               # session 142: the research already paid for is saved, not thrown away
            keep_dir = getattr(args, "state_dir", None) or STATE_DIR
            os.makedirs(keep_dir, exist_ok=True)
            keep = os.path.join(keep_dir, f"partial_{run_id}.json")
            json.dump(r.partial, open(keep, "w", encoding="utf-8"), default=str)
            log(f"the research this run paid for is kept: {os.path.relpath(keep, ROOT)}")
            keep_in_bucket(handle, in_bucket, f"partial_{run_id}", r.partial, log)
        if conn is not None:
            fail(conn, run_id, "The run reached its spending limit before it finished. Nothing partial is shown.", usd)
        print(f"thesis run {run_id} STOPPED at its spending limit", file=sys.stderr)
    # SystemExit: a guard that refuses to start (the data lock) exits; KeyboardInterrupt and SystemExit from stopped(): a run
    # interrupted halfway (chain 805: a cancelled GitHub job sends SIGINT, then SIGTERM). The row must not stay "running".
    except (Exception, SystemExit, KeyboardInterrupt):
        usd = r.cost if r is not None else 0.0
        trace = ip.redact(traceback.format_exc())
        log(f"run {run_id} FAILED after USD {usd:.4f}:\n{trace}")
        if getattr(r, "partial", None):               # session 147: whatever was paid for before the failure is kept
            keep_dir = getattr(args, "state_dir", None) or STATE_DIR
            os.makedirs(keep_dir, exist_ok=True)
            keep = os.path.join(keep_dir, f"partial_{run_id}.json")
            json.dump(r.partial, open(keep, "w", encoding="utf-8"), default=str)
            log(f"the answers this run paid for are kept: {os.path.relpath(keep, ROOT)}")
            keep_in_bucket(handle, in_bucket, f"partial_{run_id}", r.partial, log)
        if conn is not None:
            fail(conn, run_id, "The run failed before it finished. Nothing partial is shown.", usd)
        print(f"thesis run {run_id} FAILED: {trace.strip().splitlines()[-1][:300]}", file=sys.stderr)
    if args.spent_file:
        spent = json.load(open(args.spent_file))["usd"] if os.path.exists(args.spent_file) else 0.0
        json.dump({"usd": round(spent + usd, 4)}, open(args.spent_file, "w"))
    return usd


def read_last(report, answer, r, log):
    """The report with the mends of the last read (last_read.mend), and its references read off it again."""
    report, done = lr.mend(report, answer, r, only_confirmed, sentences, log, events=getattr(r, "year_events", None))
    told = [words for _, words, _ in lr.facts_of(getattr(r, "year_events", None))]
    for _, holder, key, _, free in lr.slots(report):
        if free and holder[key] != sale_under_plan(holder[key], told):
            holder[key] = sale_under_plan(holder[key], told)
            log("    an officer's sale of shares is told with the trading plan its filing names")
    if done:
        cited, by_id = cited_ids(report), {s["id"]: s for s in r.sources.values()}
        report["sources"] = [s for s in report["sources"] if s["id"] in cited]
        have = {s["id"] for s in report["sources"]}
        for i in sorted(cited - have, key=lambda i: int(i[1:])):
            if i in by_id:
                s = by_id[i]
                report["sources"].append({"id": i, "kind": "web", "title": held_figure_out_of_title(page_title(clean(s["title"])[:200], s["url"]), s["url"], log), "url": s["url"], "retrieved": s.get("retrieved", "")})
        report["sources"].sort(key=lambda s: (s["id"][0], int(s["id"][1:])))
    return report


def assemble_again(path, log, repull=False):
    """Session 14500: a saved run's report assembled again by this checkout's checks, with no call to a model and no
    search. The research, the structured rows and the writing are the saved run's own, word for word; each drawn series
    is the one the saved report holds, value for value; only the checks and the assembly (market_report) are today's.
    For a check mended after a run was paid for: the run is not paid for twice. Returns (report, state); the report
    names the run it was assembled from (assembled_from) and, when that run was written from kept research, those runs."""
    st = json.load(open(path, encoding="utf-8"))
    if st.get("company_search") or "m1" not in st or "write" not in st:
        raise RuntimeError("the saved state is not a market run's (no m1, no writing): nothing to assemble again")
    old = st["report"]
    r = tb.Researcher.__new__(tb.Researcher)
    r.sources, r.erw, r.log = st["sources"], st["erw"], log
    r.scope_record = st.get("scope_check") or {}      # chain 825: the scope check's answers, used again with no model
    r.status_found = st.get("status_pass") or {}      # chain 845: what the status pass read on a page, used again
    _STAGE_PAGES.clear()
    if st.get("events_from") and os.path.exists(st["events_from"]):
        _STAGE_PAGES.update(ev.load_pages(st["events_from"]))      # chain 875: the pages the stage read, for the days they carry
    r.year_events = [e for e in st.get("year_events") or [] if "date" in e and "ids" in e]      # chain 845: the events the run's list was ranked by
    r.store_rows = st.get("store_rows") or []
    r.store_key = st.get("store_key") or ""
    if not r.year_events and st.get("events_from") and os.path.exists(st["events_from"]):
        # run 5e0157 kept the offered series under this key by a slip of a name: the store itself is read again
        r.year_events = ev.register(r, ev.load_store(st["events_from"]), pages=ev.load_pages(st["events_from"]))
    gone = [k for k, x in r.sources.items() if tb.blocked_host(x.get("url"))]
    if gone:      # a page put on the blocked list since the run is not read: its rows are read in the run's other pages
        log(f"  {len(gone)} of the run's sources are on the blocked list today and are not read: {', '.join(sorted({tb.blocked_host(r.sources[k].get('url')) for k in gone}))}")
        r.sources = {k: x for k, x in r.sources.items() if k not in gone}
    drawn = {t["series"]["id"]: t for t in old["trends"] if t.get("series")}
    r.left_out_trends = {int(x["trend"]) for x in st.get("pulls") or [] if isinstance(x, dict) and x.get("ok") and x.get("id") not in drawn
                         and str(x.get("trend", "")).isdigit()} if not st.get("assembled_from") else set()
    series, series_ids = {}, {}
    for n, pick in sorted((st.get("picks") or {}).items()):      # the trends' own numbers, as the structure call gave them
        t = drawn.get((pick or {}).get("id"))
        if not t:
            continue
        s = t["series"]
        series[int(n)] = {"id": s["id"], "source": s["source"], "title": s["title"], "unit": s["unit"], "freq": s["freq"],
                          "url": ("erw:" + s["id"][4:].split("|")[0]) if s["source"] == "ERW" else s["url"], "retrieved": s["retrieved"],
                          "points": [(row[0], float(row[1])) for row in t["table"]["rows"]], "cut": s["cut"], "note": ""}
        series_ids[int(n)] = s["source_id"]
    if repull:
        # chain 825 (session 15201): each drawn series of the warehouse read again from its table as it stands (or from the
        # corrected copy THESIS_TABLE_OVER names), and the run's record of that series written again from it, so that a
        # table mended since the run is what the report shows and what its Fact is checked against
        for n, s in list(series.items()):
            if s["source"] != "ERW":
                continue
            table, entity, variable = s["id"][4:].split("|")
            title = sr.title_of(table, entity, variable)      # the title's words as the catalog gives them today
            entry = {"id": s["id"], "source": "ERW", "table": table, "entity": entity, "variable": variable, "unit": s["unit"],
                     "freq": s["freq"], "title": title}
            new = sr.pull(entry, sr.Count(None), TABLE_DIR or ip.OUT_DIR, log)
            series[n] = dict(new, title=title)
            for e in r.erw:
                if e["id"] == series_ids.get(n):
                    e["result"] = sr.describe(series[n])
            log(f"  trend {n}: {s['id']} read again from its table: latest {new['points'][-1] if new['points'] else 'none'} (was {s['points'][-1] if s['points'] else 'none'})")
    log(f"assembled again from run {st['run_id']}: {len(series)} drawn series read from its report, {len(st['sources'])} sources, no model call")
    # the policy actions the saved run picked, looked up in the policy monitor's table as the run did
    pol = tb.policy_candidates(tb.policy_words(head_of(st["niche"]), {"merchant", "operators", "software", "mapping", "sensing"}) or [st["niche"]])
    report = market_report(st["niche"], st.get("stage", ""), st.get("geography", ""), r, st["m1"], st["m2"], series, series_ids,
                           {x["n"]: x["fact"] for x in st["write"].get("trends") or []}, st["write"], st["policy"], pol if len(pol) else None, log)
    if st.get("last_read"):
        report = read_last(report, st["last_read"], r, log)
    report["assembled_from"] = st["run_id"]
    if st.get("research_from"):
        report["research_from"] = st["research_from"]
    return report, st


def stopped(signum, frame):
    """Chain 805: a run stopped from outside (the job cancelled, its time up) ends as a failure the page can show, not a
    row left "running": SIGTERM is turned into SystemExit, which one() catches and records."""
    raise SystemExit(f"stopped by signal {signum}")


def main(argv=None):
    signal.signal(signal.SIGTERM, stopped)
    ap = argparse.ArgumentParser(description="ERW Thesis Builder: one run for the page /thesis")
    ap.add_argument("--run-id")
    ap.add_argument("--queue", action="store_true")
    ap.add_argument("--niche")
    ap.add_argument("--stage", default="")
    ap.add_argument("--geography", default="")
    ap.add_argument("--store", action="store_true", help="with --niche: keep the run in the internal table")
    ap.add_argument("--landscape-from", help="a saved state: its scope and trends are reused and the landscape stage runs again "
                                             "(a file, or bucket:<name> for a state kept in the private bucket)")
    ap.add_argument("--retrend", action="store_true", help="with --landscape-from: write the scope and trends again from the saved research")
    ap.add_argument("--landscape-only", action="store_true", help="scope, trends and the landscape only: no capital, incumbents, risks or policy")
    ap.add_argument("--run-anyway", action="store_true", help="with --niche: flag the report as a run started with Run anyway (session 169)")
    ap.add_argument("--max-usd", type=float, default=RUN_USD)
    ap.add_argument("--searches", type=int, default=8)
    ap.add_argument("--spent-file", help="a file holding what a session has spent, raised by this run")
    ap.add_argument("--session-cap", type=float, default=6.0)
    ap.add_argument("--state-dir", help="where the run's state is saved (default: warehouse/output/thesis_state)")
    ap.add_argument("--evidence-dir", help="where the niche's evidence store is kept (default: <state dir>/evidence)")
    ap.add_argument("--no-evidence", action="store_true", help="read and save no evidence store: the rule sees this run's evidence only")
    ap.add_argument("--evidence-store", choices=["auto", "bucket", "file"], default="auto",
                    help="where the niche's evidence store is kept: the private storage bucket when SUPABASE_URL and SUPABASE_SERVICE_KEY are set (auto), else the local file")
    ap.add_argument("--no-fetch", action="store_true", help="ask for no page: the rule reads the pages the store already holds")
    ap.add_argument("--fetch-count-file", help="a file holding the addresses and requests a session has made, raised by this run")
    ap.add_argument("--fetch-session-cap", type=int, help=f"the session's ceiling of addresses with --fetch-count-file (default {pg.MAX_ADDRESSES_SESSION})")
    ap.add_argument("--raw-dir", help="keep each page as received (bytes) in this folder, named by its SHA-256")
    ap.add_argument("--in-dir", help="read the warehouse's tables from this folder instead of warehouse/output")
    ap.add_argument("--series-count-file", help="session 169: a file holding the series requests a session has made, raised by this run")
    ap.add_argument("--research-from", nargs="+", metavar="STATE.json",
                    help="session 14500: write the report from the research these saved runs of the niche kept, and search only for what it lacks")
    ap.add_argument("--events-from", metavar="EVENTS.json",
                    help="chain 845: the niche's events store (warehouse/thesis/events.py): its events, each read on a primary page, head the notes")
    ap.add_argument("--assemble-from", metavar="STATE.json",
                    help="session 14500: assemble a saved run's report again by this checkout's checks (no model call); with --store it is kept as a new run")
    ap.add_argument("--status-pass", metavar="STATE.json",
                    help="chain 845: look up once what the companies a saved run left without a status are; the answer is kept in a copy of the state")
    ap.add_argument("--status-reread", action="store_true", help="chain 845: with --status-pass, no search: the saved run's own pages are read again")
    ap.add_argument("--repull", action="store_true", help="chain 825: with --assemble-from, read each drawn warehouse series again from its table (or THESIS_TABLE_OVER)")
    ap.add_argument("--series-cap", type=int, help=f"session 169: the ceiling of series requests (default {sr.MAX_REQUESTS_RUN}, one run's)")
    args = ap.parse_args(argv)
    if args.in_dir:
        global TABLE_DIR
        TABLE_DIR = tb.TABLE_DIR = os.path.abspath(args.in_dir)
    os.makedirs(ip.LOG_DIR, exist_ok=True)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = ip.Log(os.path.join(ip.LOG_DIR, f"thesis_run_{stamp}.log"))
    rc = 0
    try:
        if args.status_pass:
            # chain 845: a saved run's companies without a status, looked up once; the answer is kept in a copy of the
            # state, which --assemble-from then reads (the run is not paid for twice for a pass added after it)
            st = json.load(open(args.status_pass, encoding="utf-8"))
            r = Careful(log, min(args.max_usd, STATUS_USD * 2))
            r.sources = st["sources"]
            sysm = (f"You research companies for an investor's market report, for the Energy Research Warehouse (ERW). Niche: {st['niche']}. "
                    "Cite every statement to the page that makes it. " + GOOD_SOURCES)
            found = status_pass(r, no_status_names(st["m2"]), sysm, log, search=not args.status_reread)
            path = args.status_pass[:-5] + "_status.json"
            json.dump(dict(st, sources=r.sources, status_pass=dict(st.get("status_pass") or {}, **found)), open(path, "w", encoding="utf-8"), default=str)
            line = (f"thesis status pass on run {st['run_id']}: {len(found)} of {len(no_status_names(st['m2']))} companies without a status read on a page; "
                    f"{r.calls} calls, {r.searches} searches, USD {r.cost:.4f}; state {os.path.relpath(path, ROOT)}")
            log(line); print(line)
        elif args.assemble_from:
            # session 14500: no model call, no search: the saved run's report under today's checks, kept as a run of its own
            report, st = assemble_again(args.assemble_from, log, repull=args.repull)
            run_id = stamp + "-" + secrets.token_hex(3)
            key = secrets.token_urlsafe(32)
            request = pitchbook_request(run_id, st["niche"], st.get("geography", ""), [], [{"search_phrases": [t["title"]]} for t in st["m1"]["trends"]], key)
            state_dir = args.state_dir or STATE_DIR
            os.makedirs(state_dir, exist_ok=True)
            slug = re.sub(r"[^a-z0-9]+", "-", head_of(st["niche"]).lower()).strip("-")[:50]
            path = os.path.join(state_dir, f"{slug}_{run_id}.json")
            json.dump(dict(st, report=report, run_id=run_id, assembled_from=st["run_id"], cost=0.0, calls=0, searches=0), open(path, "w", encoding="utf-8"), default=str)
            if args.store:
                conn = db()
                conn.execute("insert into public.thesis_runs (run_id, niche, stage, geography, status, started_at) values (%s, %s, %s, %s, 'running', now())",
                             (run_id, st["niche"], st.get("stage", ""), st.get("geography", "")))
                finish(conn, run_id, report, request, key, 0.0)      # no model spend: the run it was assembled from holds the cost
            drawn = sum(1 for t in report["trends"] if t.get("series"))
            line = (f"thesis run {run_id}: assembled again from {st['run_id']}, no model call; trends {len(report['trends'])} ({drawn} drawn with a real series); "
                    f"state {os.path.relpath(path, ROOT)}")
            log(line); print(line)
        elif args.niche:
            run_id = stamp + "-" + secrets.token_hex(3)
            conn = db() if args.store else None
            if conn is not None:
                conn.execute("insert into public.thesis_runs (run_id, niche, stage, geography, status, started_at) values (%s, %s, %s, %s, 'running', now())",
                             (run_id, args.niche, args.stage, args.geography))
            one(conn, run_id, args.niche, args.stage, args.geography, args, log)
        else:
            conn = db()
            if args.run_id:
                ids = [args.run_id]
            else:
                ids = [x[0] for x in conn.execute("select run_id from public.thesis_runs where status = 'queued' order by requested_at").fetchall()]
            if not ids:
                print("thesis: nothing is queued")
            for run_id in ids:
                row = claim(conn, run_id)
                if row is None:
                    print(f"thesis: run {run_id} is not queued (already taken, or unknown)")
                    continue
                one(conn, run_id, row[0], row[1], row[2], args, log)
    except Exception:
        trace = ip.redact(traceback.format_exc())
        log(f"FAILED:\n{trace}")
        print(f"thesis FAILED: {trace.strip().splitlines()[-1][:300]}", file=sys.stderr)
        rc = 1
    log.close()
    return rc


if __name__ == "__main__":
    sys.exit(main())
