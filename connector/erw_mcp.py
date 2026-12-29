#!/usr/bin/env python3
"""The ERW connector (chain 980 part G; chain 997): a local MCP server over the public live set and the warehouse's public table files.

Energy Research Warehouse (ERW). An AI client (Claude Desktop, Claude Code or any other that speaks the Model Context Protocol)
starts this file and talks to it over standard input and output, one JSON message a line. It answers with the figure, its table, its
publisher, the license and the day the publisher's terms were read, the vintage and the time of retrieval. A table held for a
license is refused by name. Reads only, with the anon key a visitor's browser uses. The standard library only: nothing to install.

The live set holds some of the public tables, and only the latest part of the long ones. The rest is read from the warehouse's own files
(chain 997, session 41301): the folder ERW_TABLES names, or warehouse/output of the repository or of the main checkout beside it.

    python connector/erw_mcp.py          (connector/METHOD.md has the settings a client needs)

ERW_LIVE_URL and ERW_LIVE_KEY, or SUPABASE_URL and SUPABASE_ANON_KEY, from the environment or the repository's .env."""
import csv, datetime as dt, json, os, re, sys, urllib.error, urllib.parse, urllib.request
from zoneinfo import ZoneInfo
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
import license_hold as hold   # the site's own hold and MISO's pause, one copy of the rule
VERSIONS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"]; PAGE, MAX_ROWS, LIST_ROWS = 1000, 40000, 100; BIG = 300_000_000   # a larger file is described from the live set's latest rows
STEP = {"PT1H": dt.timedelta(hours=1), "P1D": dt.timedelta(days=1), "P1W": dt.timedelta(days=7), "PT15M": dt.timedelta(minutes=15), "PT5M": dt.timedelta(minutes=5), "PT30M": dt.timedelta(minutes=30), "PT3H": dt.timedelta(hours=3)}
# chain 1010, AIE-08: a sum of power is energy, and a price, a share, an intensity or a rate a day is not added at all
ENERGY = {"MW": "MWh", "GW": "GWh", "kW": "kWh"}; RATE_UNIT = re.compile(r"/|%|\bper\b|pct|percent|share|ratio|index|factor|\bdeg", re.I); RATE_WORD = {"price", "share", "rate", "intensity", "pct", "percent", "factor", "index", "lmp", "temperature", "spread", "yield"}
def _not_added(variable, unit): return bool(RATE_UNIT.search(unit or "")) or (unit or "") in ("F", "C", "K") or bool(RATE_WORD & set(re.split(r"[^a-z]+", (variable or "").lower())))
def _no_sum(variable, unit): return Refusal(f"{variable} ({unit}) is not added: a price, a share, an intensity or a rate a day adds up to no quantity. Ask for the mean, the min or the max, or for the rows.")
def _span(step): m = step.total_seconds() / 60; return f"{m:g} minutes" if m < 60 else ("1 hour" if m == 60 else f"{m / 60:g} hours") if m < 1440 else ("1 day" if m == 1440 else f"{m / 1440:g} days")
def _energy(unit, step):
    """the factor and the words that turn a sum of power into energy, or a refusal when the rows have no one step in hours"""
    if not step: raise Refusal(f"A sum of {unit} is energy only when every row has one step of a known length in hours: ask for the mean, or for the rows.")
    return step.total_seconds() / 3600, f"energy: each row's {unit} times its step of {_span(step)}"
NOT_ABOUT = re.compile(r"^(Rebuilt from|Retrieved:|Run log:|Raw files|access:|document list:|File holds|Files read|Rows read|Energy Research Warehouse|Source:|License|Derived from: runs)", re.I)
AGG = ["value", "sum", "mean", "min", "max", "count", "list"]; OPS = {"eq", "neq", "gt", "gte", "lt", "lte", "like", "in"}

class Refusal(Exception): """said to the client in words, never a figure"""

def _env():
    env = {}
    for p in (os.path.join(ROOT, ".env"), os.path.join(ROOT, "..", "erw", ".env")):
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f: env = dict(l.strip().split("=", 1) for l in f if "=" in l and not l.startswith("#"))
            break
    env.update(os.environ); u, k = env.get("ERW_LIVE_URL") or env.get("SUPABASE_URL"), env.get("ERW_LIVE_KEY") or env.get("SUPABASE_ANON_KEY")
    if not u or not k: raise Refusal("The connector has no address or key for the live set: set ERW_LIVE_URL and ERW_LIVE_KEY.")
    p = urllib.parse.urlparse(u.strip().strip('"')); return f"{p.scheme}://{p.netloc}/rest/v1/", k.strip().strip('"')

def fetch(path, params):
    base, key = _env()
    r = urllib.request.Request(base + path + "?" + urllib.parse.urlencode(params, safe=",.():*"), headers={"apikey": key, "Authorization": "Bearer " + key, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=60) as h: return json.loads(h.read().decode("utf-8"))
    except urllib.error.HTTPError as e: raise Refusal(f"The live set answered HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:200]}") from None
    except urllib.error.URLError as e: raise Refusal(f"The live set could not be reached: {e.reason}") from None

def _csv(name):
    with open(os.path.join(ROOT, "warehouse", "metadata", name), encoding="utf-8") as f: return list(csv.DictReader(f))

def tables_folder():
    """where the warehouse's table files are on this computer, or None"""
    for p in (os.environ.get("ERW_TABLES"), os.path.join(ROOT, "warehouse", "output"), os.path.join(ROOT, "..", "erw", "warehouse", "output")):
        if p and os.path.exists(os.path.join(p, "eia_gas_storage_weekly.csv")): return p

class Warehouse:
    def __init__(self, get=fetch, files=None): self.get, self.files, self._cat, self._lic, self._pub, self._book = get, files, None, None, None, None
    def public(self):
        """every table the record flags public, whether or not the live set has it (warehouse/metadata/coverage.csv), as catalogue rows"""
        if self._pub is None: self._pub = {r["table"]: {**r, "table_name": r["table"]} for r in _csv("coverage.csv") if r["license"] == "public"} if self.files else {}
        return self._pub
    def about(self, table):
        """what a row is and how its codes read: the codebook's words and the table file's own notes"""
        if self._book is None:
            try:
                with open(os.path.join(ROOT, "package", "src", "erw", "data", "codebook.json"), encoding="utf-8") as f: self._book = json.load(f)["tables"]
            except (OSError, ValueError, KeyError): self._book = {}
        b = self._book.get(table) or {}; return {"a_row_is": b.get("row"), "time": b.get("time")}
    def method(self, table):
        """the address of the table's method note: the codebook's, else the note of the table's own name, and only a file that is there (chain 1010, AIE-09)"""
        self.about(table)
        for p in ((self._book.get(table) or {}).get("method"), f"docs/methods/{table}.md"):
            if p and re.fullmatch(r"docs/[A-Za-z0-9_./-]+", p) and ".." not in p and os.path.isfile(os.path.join(ROOT, p)): return p
    def path(self, table):
        p = os.path.join(self.files, table + ".csv") if self.files else ""; return p if p and os.path.exists(p) else ""
    def head(self, table):
        """the notes at the top of a table's file, its columns and the line its rows begin after"""
        notes = []
        with open(self.path(table), encoding="utf-8", newline="") as f:
            for i, l in enumerate(f):
                if not l.startswith("#"): return notes, next(csv.reader([l])), i + 1
                notes.append(l[1:].strip())
        raise Refusal(f"The file of {table} holds no rows.")
    def scan(self, table, entity=None, variable=None, words=()):
        """the rows of a table's file, one at a time; MISO's own are left out. A text every row asked for must hold is looked for first, since a file can be a gigabyte"""
        _, cols, skip = self.head(table); need = [x for x in (entity, variable, *words) if x and not re.search(r'[",\n]', x)]; line = need and cols[:4] == ["entity", "variable", "ts_utc", "value"]
        with open(self.path(table), encoding="utf-8", newline="") as f:
            for _ in range(skip): next(f)
            for r in csv.reader(l for l in f if all(n in l for n in need)) if line else csv.reader(f):
                x = dict(zip(cols, r))
                if (entity and x.get("entity") != entity) or (variable and x.get("variable") != variable) or hold.miso_own(x.get("entity")): continue
                yield x
    def rows(self, path, params, order):
        out = []
        while True:
            p = self.get(path, params + [("order", order), ("limit", str(PAGE)), ("offset", str(len(out)))]); out += p
            if len(p) < PAGE: return out
            if len(out) >= MAX_ROWS: raise Refusal(f"More than {MAX_ROWS:,} rows match. Ask for a shorter window or one series: no figure is given from a part.")
    def catalogue(self):
        if self._cat is None: self._cat = {r["table_name"]: r for r in self.rows("catalogue", [("select", "*")], "table_name") if r.get("license") == "public"}
        return self._cat
    def terms(self, table):
        """who published it, what the terms allow, and the day the terms were read (warehouse/metadata)"""
        if self._lic is None: self._lic = ({r["table"]: r["publishers"] for r in _csv("license_tables.csv")}, {r["key"]: r for r in _csv("license_verdicts.csv")}, {r["n"]: r for r in _csv("license_reads.csv")})
        t, v, n = self._lic; out = []
        for p in filter(None, (t.get(table) or "").split("; ")):
            x = v.get(p); r = n.get(x["read"]) if x else None
            out.append({"publisher": p, "license": (x or {}).get("verdict") or "not recorded by itself", "commercial_use": (x or {}).get("if_commercial") or "not recorded by itself", "terms_read": r["read_at"][:10] if r else None, "terms_url": r["url"] if r else None})   # chain 1010, AIE-07: commercial_use
        return out or [{"publisher": "not recorded", "license": "not recorded", "commercial_use": "not recorded", "terms_read": None, "terms_url": None}]
    def open(self, table, entity=None):
        """the table's catalogue row, or a refusal that names the table and says why"""
        if not isinstance(table, str) or not re.fullmatch(r"[a-z0-9_]{1,80}", table): raise Refusal("Give the table's name as find_tables writes it.")
        try: grid = hold.held_grid_of(table, entity)
        except ValueError: raise Refusal(f"{table}: MISO is paused while its terms are reviewed (since 4 October 2026). No figure is given.") from None
        if hold.held_whole(table) or hold.own_grid(table) or grid or hold.miso_own(entity) or (hold.license_needed(table) and not entity):
            who = "; ".join(hold.publishers(table)) or "its publisher"
            raise Refusal(f"{table} is held: license needed. {who}: the publisher's own page asks for permission and none is recorded. No figure is given.")
        c = self.catalogue().get(table) or (self.public().get(table) if self.path(table) else None)
        if not c and table in self.public(): raise Refusal(f"{table} is public, but its file is not on this computer and the live set does not hold it.")
        if not c: raise Refusal(f"{table} is not a public table of the ERW. find_tables lists those that are.")
        return c

def _shape(c): return {"snapshot": "entities", "event": "events"}.get(c["interval"], "series")
def _num(x): return float(f"{x:.10g}")
def _terms(w, t, rows):
    v = sorted({r["vintage"] for r in rows if r.get("vintage")}); g = sorted({r["retrieved_at"] for r in rows if r.get("retrieved_at")})
    return {"table": t, "publishers": w.terms(t), "table_license": "public", "vintage": (v[0] if len(v) == 1 else [v[0], v[-1]]) if v else "none given by the publisher: the time of retrieval stands for it", "retrieved": {"first": g[0], "last": g[-1]} if g else None, "method": w.method(t)}

def find_tables(w, words="", limit=20):
    q = words.lower().split(); out = []
    for t, c in {**w.public(), **w.catalogue()}.items():
        name = t.replace("_", " ").lower(); row = w.about(t)["a_row_is"] or ""; text = " ".join([name, c.get("sector") or "", c.get("iso") or "", " ".join(p["publisher"] for p in w.terms(t)), row]).lower()
        n = sum((x in text) + (x in name) for x in q)
        if q and not n: continue
        out.append((-n, t, {"table": t, "publisher": "; ".join(p["publisher"] for p in w.terms(t)), "a_row_is": row[:200] or None, "interval": c["interval"], "from": (c.get("ts_min") or "")[:10], "to": (c.get("ts_max") or "")[:10], "status": "held: license needed, no figure is given" if hold.license_needed(t) else "public"}))
    out.sort(key=lambda x: x[:2]); return {"found": len(out), "tables": [x[2] for x in out[:max(1, min(int(limit), 100))]]}

def _near(w, table, entity):
    """the entities of the table's latest rows whose name has the last part of the one asked for: ERCO or US-TX for eia930:ERCO or eia:TX"""
    t = re.split(r"[^A-Za-z0-9]+", str(entity).strip())[-1].lower(); r = w.get("series", [("select", "entity"), ("table_name", f"eq.{table}"), ("order", "ts_utc.desc,entity,variable"), ("limit", str(PAGE))])
    n = [e for e in sorted({x["entity"] for x in r}) if t and t in re.split(r"[^a-z0-9]+", e.lower()) and not hold.miso_own(e) and not hold.held_grid_of(table, e)][:20]
    return f" Entities with {t.upper()} in their name: {', '.join(n)}." if n else ""

def describe_table(w, table, entity=None):
    c = w.open(table, entity); s = _shape(c); f = [("select", "*"), ("table_name", f"eq.{table}")]
    if w.path(table) and (table not in w.catalogue() or os.path.getsize(w.path(table)) < BIG): r, body = _describe_file(w, table, s, entity)
    elif s == "series":
        if entity: f.append(("entity", f"eq.{entity}"))
        r = w.get("series", f + [("order", "ts_utc.desc,entity,variable"), ("limit", str(PAGE))]); r = [x for x in r if not hold.miso_own(x["entity"])]
        if not r: raise Refusal(f"The live set holds no rows of {entity or 'any entity'} in {table}." + (_near(w, table, entity) if entity else "") + " describe_table without an entity shows what it holds, unless the table is held for some grids.")
        sees = {(x["entity"], x["variable"]): {"entity": x["entity"], "variable": x["variable"], "unit": x["unit"], "step": x["freq"], "latest": x["ts_utc"][:16]} for x in reversed(r)}
        body = {"series_in_the_latest_rows": [sees[k] for k in sorted(sees)][:300], "note": "Read from the latest 1,000 rows. Name an entity to see all of its series. ts_utc is UTC and the start of the step."}
    else:
        r = w.get(s, f + [("limit", "50")]); x = {}
        for y in r: x.update({k: str(v)[:80] for k, v in {**y, **(y.get("extra") or {})}.items() if v not in (None, "", {}) and k not in x and k != "extra"})
        body = {"columns_with_an_example": x, "count_with": "count_rows"}
    return {"table": table, "shape": s, "interval": c["interval"], "record_from": c.get("ts_min"), "record_to": c.get("ts_max"), "record_rows": c.get("n_rows"), **{k: v for k, v in w.about(table).items() if v}, **body, **{"source": _terms(w, table, r)}}

def _describe_file(w, table, shape, entity):
    """a table's file whole: every series with its first and last step, or every column with an example, and the file's own notes"""
    notes = [n[:1800] for n in w.head(table)[0] if n and not NOT_ABOUT.match(n)][:8]; r = {}; last = []
    if shape == "series":
        for x in w.scan(table, entity):
            k = (x["entity"], x["variable"]); y = r.get(k)
            if y is None: y = r[k] = {"entity": k[0], "variable": k[1], **{o: x[c] for o, c in (("name", "node"), ("place", "geo"), ("unit", "unit"), ("step", "freq")) if x.get(c)}, "first": x["ts_utc"], "last": x["ts_utc"], "rows": 0}
            y["rows"] += 1; y["first"] = min(y["first"], x["ts_utc"])
            if x["ts_utc"] >= y["last"]: y["last"] = x["ts_utc"]; y["_"] = x
        if not r:
            t = re.split(r"[^A-Za-z0-9]+", str(entity).strip())[-1].lower(); n = sorted({x["entity"] for x in w.scan(table) if t and t in re.split(r"[^a-z0-9]+", x["entity"].lower())})[:20]
            raise Refusal(f"{table} holds no rows of {entity}." + (f" Entities with {t.upper()} in their name: {', '.join(n)}." if n else "") + " describe_table without an entity shows what it holds.")
        last = [y.pop("_") for y in r.values()]; v = [{**r[k], "first": r[k]["first"][:16], "last": r[k]["last"][:16]} for k in sorted(r)]
        return last, {"series_found": len(v), "series": v[:300], "notes_of_the_file": notes, "read_from": "the warehouse's table file, whole. ts_utc is UTC and the start of the step."}
    x = {}; n = 0
    for y in w.scan(table):
        n += 1; last = last or [y]
        for k, v in y.items():
            if v and k not in x: x[k] = v[:80]
        if n >= 2000: break
    return last, {"columns_with_an_example": x, "count_with": "count_rows", "notes_of_the_file": notes, "read_from": "the warehouse's table file"}

def _long(f): return bool(f) and f.startswith("P") and not f.startswith("PT")   # a step of a day or longer: P1D, P1W, P1M, P3M, P1Y

def _window(start, end, tz):
    try: z = ZoneInfo(tz or "UTC")
    except Exception: raise Refusal(f"{tz} is not a time zone, for example America/Chicago.") from None
    def one(x, last):
        try: d = dt.datetime.fromisoformat(x)
        except (TypeError, ValueError): raise Refusal(f"Give dates as YYYY-MM-DD, not {x!r}.") from None
        if last and len(x) == 10: d += dt.timedelta(days=1)
        return (d.replace(tzinfo=z) if d.tzinfo is None else d).astimezone(dt.timezone.utc)
    a, b = one(start, False), one(end or start, True)
    if a >= b: raise Refusal("The window ends before it starts.")
    return a, b

def get_figure(w, table, entity, variable, start, end=None, aggregate="value", timezone="UTC"):
    c = w.open(table, entity)
    if _shape(c) != "series": raise Refusal(f"{table} is a table of things, not of a series: use count_rows.")
    if aggregate not in AGG: raise Refusal(f"aggregate is one of {', '.join(AGG)}.")
    if hold.miso_own(entity): raise Refusal("MISO is paused while its terms are reviewed. No figure is given.")
    # chain 1010, AIE-01: a row of a day or longer is stamped at 00:00 UTC of its date, so a table of such rows is read by date whatever zone is asked
    kinds = [s for s in (c.get("interval") or "").split(";") if s]; dated = bool(kinds) and all(_long(s) for s in kinds); zoned = _window(start, end, timezone) != _window(start, end, "UTC")
    zone = "UTC" if dated else (timezone or "UTC"); a, b = _window(start, end, zone); T = lambda d: d.strftime("%Y-%m-%dT%H:%M:%SZ")
    r = w.rows("series", [("select", "ts_utc,value,unit,freq,source,vintage,retrieved_at"), ("table_name", f"eq.{table}"), ("entity", f"eq.{entity}"), ("variable", f"eq.{variable}"), ("ts_utc", "gte." + T(a)), ("ts_utc", "lt." + T(b))], "ts_utc") if table in w.catalogue() else []
    came = "the live set"; steps = round((b - a) / STEP[c["interval"]]) if c["interval"] in STEP else None
    if w.path(table) and (not r or steps is None or len(r) < steps):   # not in the live set, or only a part of the window is
        g = sorted((x for x in w.scan(table, entity, variable) if T(a) <= x["ts_utc"] < T(b)), key=lambda x: x["ts_utc"])
        if len(g) > len(r): r, came = [{**x, "value": x["value"] or None} for x in g], "the warehouse's table file"
    r = [x for x in r if x["value"] is not None]
    if not r: raise Refusal(f"The {'warehouse' if w.path(table) else 'live set'} holds no {variable} of {entity} in {table} from {T(a)} to {T(b)}. describe_table shows what it holds" + ("." if w.path(table) else "; the live set keeps only the latest part of a long table."))
    if len({x["unit"] for x in r}) > 1: raise Refusal("The rows carry more than one unit: no figure is made of them.")
    if zoned and not dated and any(_long(x.get("freq")) for x in r): raise Refusal(f"{table} holds steps of more than one length, and the rows read here are of a day or longer: they are stamped by date, not by the hour. Ask again without a time zone.")
    if aggregate != "list" and len({x["ts_utc"] for x in r}) < len(r): raise Refusal(f"Several rows of {variable} stand under one time stamp in {table}: no figure is made of them. Ask for list to see the rows.")
    v = [float(x["value"]) for x in r]; st = {x["freq"] for x in r}; step = STEP.get(next(iter(st))) if len(st) == 1 else None; missing = None; f = next(iter(st)) if len(st) == 1 else None; notes = []
    if step and c["interval"] != "irregular":
        d0, d1 = a.astimezone(ZoneInfo(zone)).date(), b.astimezone(ZoneInfo(zone)).date(); want = round((b - a) / step) if step < dt.timedelta(days=1) else (d1 - d0).days // step.days
        if step == dt.timedelta(days=1) and all(dt.date.fromisoformat(x["ts_utc"][:10]).weekday() < 5 for x in r):   # a series of trading days has no row on a weekend, and misses none there
            wk = sum((d0 + dt.timedelta(days=i)).weekday() < 5 for i in range((d1 - d0).days))
            if wk < want: want = wk; notes.append("No row read falls on a Saturday or a Sunday, so the series is taken for one of trading days and the weekends of the window are not counted as missing.")
        missing = max(0, want - len(v))
    elif f == "P1M": x, y = a.astimezone(ZoneInfo(zone)), b.astimezone(ZoneInfo(zone)) - dt.timedelta(days=1); missing = max(0, (y.year - x.year) * 12 + y.month - x.month + (x.day == 1) - len(v))
    out = {"variable": variable, "entity": entity, "unit": r[0]["unit"], "aggregate": aggregate, "window_utc": [T(a), T(b)], "first_row": r[0]["ts_utc"][:16], "last_row": r[-1]["ts_utc"][:16], "rows_used": len(v), "steps_missing_in_the_window": missing, "read_from": came}
    if dated and zoned: notes.append(f"The rows of {table} are of a day or longer and are stamped by date, so the window was read as dates and the time zone {timezone} was set aside.")
    if notes: out["note"] = " ".join(notes)
    if aggregate == "sum" and _not_added(variable, out["unit"]): raise _no_sum(variable, out["unit"])
    if aggregate == "sum" and out["unit"] in ENERGY: k, out["sum_is"] = _energy(out["unit"], step); out["figure"] = _num(sum(v) * k); out["unit"] = ENERGY[out["unit"]]
    elif aggregate == "value":
        if len(v) != 1: raise Refusal(f"{len(v)} rows match, not one. Ask for one step, or for an aggregate (sum, mean, min, max) or list.")
        out["figure"] = _num(v[0])
    elif aggregate == "list": out["figures"] = [[x["ts_utc"][:16], _num(float(x["value"]))] for x in r[:LIST_ROWS]]; out["listed"] = f"{min(len(r), LIST_ROWS)} of {len(r)}"
    else:
        out["figure"] = {"sum": lambda: _num(sum(v)), "mean": lambda: _num(sum(v) / len(v)), "min": lambda: _num(min(v)), "max": lambda: _num(max(v)), "count": lambda: len(v)}[aggregate]()
        if aggregate in ("min", "max"): out["at_utc"] = [x["ts_utc"][:16] for x in r if _num(float(x["value"])) == out["figure"]][:5]
    if missing: out["warning"] = f"{missing} steps of the window are not in {came}: say so with the figure."
    return {**out, "source": _terms(w, table, r)}

def _things(w, table, s):
    """the rows of a table of things: the live set's, or the file's when the live set has not got the table"""
    r = w.rows(s, [("select", "*"), ("table_name", f"eq.{table}")], "entity_id" if s == "entities" else "event_id") if table in w.catalogue() else []
    if not r and w.path(table): r = list(w.scan(table))
    return [{**x, **(x.pop("extra", None) or {})} for x in r]

def _ok(x, k, op, val):
    """whether a row meets one condition: a number as a number, a date by as much of it as is given"""
    y = x.get(k)
    if y in (None, ""): return False
    if op == "in": return str(y) in [str(z) for z in (val if isinstance(val, list) else [val])]
    if op == "like": return str(val).lower() in str(y).lower()
    try: y, z = float(y), float(val)
    except ValueError: y, z = str(y), str(val); y = y[:len(z)] if re.match(r"\d{4}-\d\d", z) else y
    return {"eq": y == z, "neq": y != z, "gt": y > z, "gte": y >= z, "lt": y < z, "lte": y <= z}[op]

def read_table(w, table=None, words="", where=None, columns=None, limit=50, offset=0, aggregate=None, of=None, by=None):
    """every table anyone may read, with its publisher and license; or the rows of one, or one number a group of them"""
    limit, offset = max(1, min(int(limit), 200)), max(0, int(offset))
    if not table:
        t = [{"table": n, "publisher": "; ".join(p["publisher"] for p in w.terms(n)), "license": "; ".join(sorted({p["license"] for p in w.terms(n)})), "a_row_is": (w.about(n)["a_row_is"] or "")[:160], "from": (c.get("ts_min") or "")[:10], "to": (c.get("ts_max") or "")[:10], "rows": c.get("n_rows")}
             for n, c in sorted({**w.public(), **w.catalogue()}.items()) if not hold.license_needed(n) and (w.path(n) or n in w.catalogue())]
        q = str(words).lower().split(); t = [x for x in t if all(z in json.dumps(x, ensure_ascii=False).lower().replace("_", " ") for z in q)]
        return {"found": len(t), "listed": f"{offset + 1 if t else 0} to {min(offset + limit, len(t))}", "tables": t[offset:offset + limit], "left_out": "tables held for a license, whole or for some grids: find_tables names them"}
    tests = [(i.get("column"), i.get("op", "eq"), i.get("value")) for i in where or []]; eq = {k: str(v) for k, op, v in tests if op == "eq"}
    c = w.open(table, eq.get("entity")); s = _shape(c)
    if any(op not in OPS or v is None for _, op, v in tests): raise Refusal(f"op is one of {', '.join(sorted(OPS))}, with a value.")
    if w.path(table): have = w.head(table)[1]; rows = w.scan(table, eq.get("entity"), eq.get("variable"), [v[:10] for k, v in eq.items() if k == "ts_utc"]); came = "the warehouse's table file"
    else:
        q = [("select", "*"), ("table_name", f"eq.{table}")] + [(k, "eq." + v) for k, v in eq.items() if k in ("entity", "variable") and s == "series"] + [("ts_utc", f"{op}.{v}") for k, op, v in tests if k == "ts_utc" and op in ("gt", "gte", "lt") and s == "series"]
        rows = [x for x in w.rows("series", q, "ts_utc,entity,variable") if not hold.miso_own(x["entity"])] if s == "series" else _things(w, table, s); have = sorted({k for x in rows for k in x if k != "table_name"}); came = "the live set"
    for k in [k for k, _, _ in tests] + list(columns or []) + [x for x in (of, by) if x]:
        if k not in have: raise Refusal(f"{table} has no column {k}. It has: {', '.join(have)}.")
    if aggregate and aggregate not in ("count", "sum", "mean", "min", "max"): raise Refusal("aggregate is one of count, sum, mean, min, max.")
    if aggregate and aggregate != "count" and not of: raise Refusal("Name the column to work on in of.")
    n = 0; shown = []; seen = []; g = {}; kinds = set(); freqs = set()
    for x in rows:
        if not all(_ok(x, *t) for t in tests): continue
        n += 1
        if len(seen) < 5000: seen.append({"vintage": x.get("vintage"), "retrieved_at": x.get("retrieved_at")})
        if aggregate:
            z = x.get(of) if of else 1
            if z in (None, ""): continue
            try: z = float(z)
            except ValueError: raise Refusal(f"{of} is not a number in every row.") from None
            if of == "value": kinds.add((x.get("variable"), x.get("unit")))
            if len(kinds) > 1: raise Refusal("The rows carry more than one variable or unit: add a condition on variable. No figure is made of them.")
            if aggregate == "sum" and kinds and _not_added(*next(iter(kinds))): raise _no_sum(*next(iter(kinds)))
            y = g.setdefault(str(x.get(by) or "") if by else "", [0, 0.0, z, z, set()]); y[0] += 1; y[1] += z; y[2] = min(y[2], z); y[3] = max(y[3], z)
            if of == "value": freqs.add(x.get("freq")); len(y[4]) < 2 and y[4].add(x.get("ts_utc"))
        elif offset < n <= offset + limit: shown.append({k: x.get(k) for k in columns} if columns else {k: v for k, v in x.items() if v not in (None, "") and k not in ("table_name", "source_url")})
    if not n: raise Refusal(f"No row of {table} meets the conditions. describe_table shows how its values are written.")
    out = {"table": table, "rows_that_match": n, "where": where or [], "read_from": came}
    if aggregate:
        unit = next(iter(kinds))[1] if kinds else None; e = 1.0
        if aggregate == "sum" and unit in ENERGY and any(len(y[4]) > 1 for y in g.values()):   # added across time: MW times the step is MWh. Across entities in one step it stays MW
            e, out["sum_is"] = _energy(unit, STEP.get(next(iter(freqs))) if len(freqs) == 1 else None); unit = ENERGY[unit]
        f = {k: _num({"count": y[0], "sum": y[1] * e, "mean": y[1] / y[0], "min": y[2], "max": y[3]}[aggregate]) for k, y in g.items()}; out.update({"aggregate": aggregate, "of": of, **({"unit": unit} if kinds else {})})
        if by: o = sorted(f.items(), key=lambda x: (-x[1], x[0])); out.update({"by": by, "groups_found": len(o), "groups": [{by: k, "figure": v, "rows": g[k][0]} for k, v in o[offset:offset + limit]], "order": "largest first"})
        else: out["figure"] = f.get("")
    else: out.update({"rows_shown": f"{offset + 1} to {offset + len(shown)}", "rows": shown, "order": "as the table holds them"})
    return {**out, "source": _terms(w, table, seen)}

def count_rows(w, table, where=None, sum_of=None):
    c = w.open(table); s = _shape(c); tests = []
    if s == "series": raise Refusal(f"{table} is a series: use get_figure.")
    r = _things(w, table, s); have = {k for x in r for k in x}
    for i in where or []:
        k, op, val = i.get("column"), i.get("op", "eq"), i.get("value")
        if op not in OPS or val is None: raise Refusal(f"op is one of {', '.join(sorted(OPS))}, with a value.")
        if k not in have: raise Refusal(f"{table} has no column {k}. describe_table lists them.")
        tests.append((k, op, val))
    m = [x for x in r if all(_ok(x, *t) for t in tests)]; out = {"rows_in_table": len(r), "figure": len(m), "unit": "rows", "where": where or []}
    if sum_of:
        if sum_of not in have: raise Refusal(f"{table} has no column {sum_of}.")
        z = [x[sum_of] for x in m if x.get(sum_of) not in (None, "")]
        try: out.update({"sum": _num(sum(map(float, z))), "sum_of": sum_of, "rows_without_it": len(m) - len(z)})
        except ValueError: raise Refusal(f"{sum_of} is not a number in every row.") from None
    return {**out, "source": _terms(w, table, m or r)}

def list_values(w, table, column, contains=None):
    """the values one column of a table of things holds, each as it is written, with its rows: a publisher may write one fuel three ways"""
    c = w.open(table); s = _shape(c)
    if s == "series": raise Refusal(f"{table} is a series: describe_table lists its entities and variables.")
    r = _things(w, table, s)
    if column not in {k for x in r for k in x}: raise Refusal(f"{table} has no column {column}. describe_table lists them.")
    n = {}
    for x in r: v = x.get(column); v = "" if v is None else str(v); n[v] = n.get(v, 0) + 1
    m = sorted(((v, k) for v, k in n.items() if v and (not contains or str(contains).lower() in v.lower())), key=lambda x: (-x[1], x[0]))
    return {"column": column, "contains": contains, "values_found": len(m), "values": [{"value": v[:120], "rows": k} for v, k in m[:LIST_ROWS]], "rows_without_a_value": n.get("", 0), "rows_in_table": len(r), "note": "Values are as the publisher writes them. The same thing may stand under several spellings: give count_rows every one, with in.", "source": _terms(w, table, r)}

S = lambda d, **k: {"type": "string", "description": d, **k}
WHERE = {"type": "array", "description": "conditions, all of which must hold", "items": {"type": "object", "properties": {"column": S("a column"), "op": S("eq, neq, gt, gte, lt, lte, like (contains) or in", enum=sorted(OPS)), "value": {"description": "a text, a number, or a list for in"}}, "required": ["column", "value"]}}
TOOLS = {
 "find_tables": (find_tables, "Find tables of the Energy Research Warehouse by words in their name, publisher, sector, grid or in what a row is. The best match comes first. Says which are held for a license.", {"words": S("words, for example: battery california"), "limit": {"type": "integer", "description": "at most 100, 20 by default"}}, []),
 "describe_table": (describe_table, "What a table holds: its series (entity, variable, unit, step) or its columns, its period, publisher and license.", {"table": S("the table's name"), "entity": S("one entity, to see all of its series")}, ["table"]),
 "get_figure": (get_figure, "One figure from a series table, with its table, publisher, license, vintage and time of retrieval. Dates are whole days of the time zone given, both ends included. Rows of a day, a week, a month, a quarter or a year are read by date whatever the time zone, and the answer says when a zone was set aside; a month is asked for by its first day. Every answer names its first and last row.",
   {"table": S("the table's name"), "entity": S("the entity, as describe_table writes it"), "variable": S("the variable"), "start": S("first day, YYYY-MM-DD"), "end": S("last day, YYYY-MM-DD; the first day by default"), "aggregate": S("value for one row, or a sum, mean, min, max, count, or list", enum=AGG), "timezone": S("for hourly rows, for example America/Chicago")}, ["table", "entity", "variable", "start"]),
 "list_values": (list_values, "The values one column of a table of things holds, with the rows of each. Use it before count_rows on a status, fuel or technology: publishers write one thing several ways.",
   {"table": S("the table's name"), "column": S("the column, as describe_table writes it"), "contains": S("only values that contain this text, in any case, for example wind")}, ["table", "column"]),
 "count_rows": (count_rows, "Count the rows of a table of things (projects, generators) that meet every condition, and add up one column if asked.",
   {"table": S("the table's name"), "where": WHERE, "sum_of": S("a column of numbers to add up, for example capacity_mw")}, ["table"]),
 "read_table": (read_table, "Without a table: list every table anyone may read, each with its publisher and license. With a table: read its rows, or one figure of them, across all its entities: for example every reactor on one day (where ts_utc eq 2026-12-01), or the mean by entity. Dates here are UTC; for a local day of hourly rows use get_figure.",
   {"table": S("the table's name; leave it out to list the tables"), "words": S("for the list: only tables whose line holds all these words"), "where": WHERE, "columns": {"type": "array", "items": {"type": "string"}, "description": "only these columns"}, "limit": {"type": "integer", "description": "at most 200, 50 by default"}, "offset": {"type": "integer", "description": "rows, tables or groups to pass over"},
    "aggregate": S("one figure of the rows that match", enum=["count", "sum", "mean", "min", "max"]), "of": S("the column it is made of, for example value"), "by": S("one figure for each value of this column, for example entity")}, []),
}
INSTRUCTIONS = "Figures of the US energy system from the Energy Research Warehouse. Give every figure with its table, publisher and time of retrieval, as the result writes them. When a tool refuses, say so in its words and give no figure from memory in its place. A figure that needs two tables takes two calls. When commercial_use says permission is needed, say so with the figure."

def handle(msg, w):
    """the answer to one message, or None for a notification"""
    if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or not isinstance(msg.get("method"), str): return {"jsonrpc": "2.0", "id": msg.get("id") if isinstance(msg, dict) else None, "error": {"code": -32600, "message": "Invalid Request"}}
    if "id" not in msg: return None
    say = lambda r: {"jsonrpc": "2.0", "id": msg["id"], "result": r}; err = lambda c, m: {"jsonrpc": "2.0", "id": msg["id"], "error": {"code": c, "message": m}}; m, p = msg["method"], msg.get("params") or {}
    if m == "initialize": v = p.get("protocolVersion"); return say({"protocolVersion": v if v in VERSIONS else VERSIONS[0], "capabilities": {"tools": {}}, "serverInfo": {"name": "erw", "title": "Energy Research Warehouse", "version": "0.3.0"}, "instructions": INSTRUCTIONS})
    if m == "ping": return say({})
    if m == "tools/list": return say({"tools": [{"name": n, "description": d, "inputSchema": {"type": "object", "properties": pr, "required": rq, "additionalProperties": False}, "annotations": {"readOnlyHint": True, "openWorldHint": True}} for n, (_, d, pr, rq) in TOOLS.items()]})
    if m != "tools/call": return err(-32601, f"Method not found: {m}")
    n, a = p.get("name"), p.get("arguments") or {}
    if n not in TOOLS: return err(-32602, f"Unknown tool: {n}")
    fn, _, pr, rq = TOOLS[n]; bad = [k for k in a if k not in pr] + [k for k in rq if a.get(k) in (None, "")]
    if bad: return err(-32602, f"{n}: check these arguments: {', '.join(bad)}")
    try: r, e = fn(w, **a), False
    except Refusal as x: r, e = {"refused": str(x)}, True
    except Exception as x: r, e = {"refused": f"The connector failed ({type(x).__name__}). No figure is given."}, True; print(f"{n}: {type(x).__name__}: {x}", file=sys.stderr)
    return say({"content": [{"type": "text", "text": json.dumps(r, ensure_ascii=False)}], "structuredContent": r, "isError": e})

def main():
    w = Warehouse(files=tables_folder()); sys.stdin.reconfigure(encoding="utf-8"); sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    for line in sys.stdin:
        if not line.strip(): continue
        try: a = handle(json.loads(line), w)
        except ValueError: a = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        if a is not None: print(json.dumps(a, ensure_ascii=False), flush=True)
if __name__ == "__main__": main()
