#!/usr/bin/env python3
"""The ERW connector, a first working version (chain 980 part G): a local MCP server over the public live set.

Energy Research Warehouse (ERW). An AI client (Claude Desktop, Claude Code or any other that speaks the Model Context Protocol)
starts this file and talks to it over standard input and output, one JSON message a line. It answers with the figure, its table, its
publisher, the license and the day the publisher's terms were read, the vintage and the time of retrieval. A table held for a
license is refused by name. Reads only, with the anon key a visitor's browser uses. The standard library only: nothing to install.

    python connector/erw_mcp.py          (connector/METHOD.md has the settings a client needs)

ERW_LIVE_URL and ERW_LIVE_KEY, or SUPABASE_URL and SUPABASE_ANON_KEY, from the environment or the repository's .env."""
import csv, datetime as dt, json, os, re, sys, urllib.error, urllib.parse, urllib.request
from zoneinfo import ZoneInfo
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
import license_hold as hold   # the site's own hold and MISO's pause, one copy of the rule
VERSIONS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"]; PAGE, MAX_ROWS, LIST_ROWS = 1000, 40000, 100
STEP = {"PT1H": dt.timedelta(hours=1), "P1D": dt.timedelta(days=1), "P1W": dt.timedelta(days=7), "PT15M": dt.timedelta(minutes=15), "PT5M": dt.timedelta(minutes=5)}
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

class Warehouse:
    def __init__(self, get=fetch): self.get, self._cat, self._lic = get, None, None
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
            out.append({"publisher": p, "license": (x or {}).get("verdict") or "not recorded by itself", "terms_read": r["read_at"][:10] if r else None, "terms_url": r["url"] if r else None})
        return out or [{"publisher": "not recorded", "license": "not recorded", "terms_read": None, "terms_url": None}]
    def open(self, table, entity=None):
        """the table's catalogue row, or a refusal that names the table and says why"""
        if not isinstance(table, str) or not re.fullmatch(r"[a-z0-9_]{1,80}", table): raise Refusal("Give the table's name as find_tables writes it.")
        try: grid = hold.held_grid_of(table, entity)
        except ValueError: raise Refusal(f"{table}: MISO is paused while its terms are reviewed (since 4 October 2026). No figure is given.") from None
        if hold.held_whole(table) or hold.own_grid(table) or grid or hold.miso_own(entity) or (hold.license_needed(table) and not entity):
            who = "; ".join(hold.publishers(table)) or "its publisher"
            raise Refusal(f"{table} is held: license needed. {who}: the publisher's own page asks for permission and none is recorded. No figure is given.")
        c = self.catalogue().get(table)
        if not c: raise Refusal(f"{table} is not a public table of the ERW's live set. find_tables lists those that are.")
        return c

def _shape(c): return {"snapshot": "entities", "event": "events"}.get(c["interval"], "series")
def _num(x): return float(f"{x:.10g}")
def _terms(w, t, rows):
    v = sorted({r["vintage"] for r in rows if r.get("vintage")}); g = sorted({r["retrieved_at"] for r in rows if r.get("retrieved_at")})
    return {"table": t, "publishers": w.terms(t), "table_license": "public", "vintage": (v[0] if len(v) == 1 else [v[0], v[-1]]) if v else "none given by the publisher: the time of retrieval stands for it", "retrieved": {"first": g[0], "last": g[-1]} if g else None, "method": f"docs/methods/{t}.md"}

def find_tables(w, words="", limit=20):
    q = words.lower().split(); out = []
    for t, c in w.catalogue().items():
        text = " ".join([t.replace("_", " "), c.get("sector") or "", c.get("iso") or "", " ".join(p["publisher"] for p in w.terms(t))]).lower()
        n = sum(x in text for x in q)
        if q and not n: continue
        out.append((-n, t, {"table": t, "publisher": "; ".join(p["publisher"] for p in w.terms(t)), "sector": c.get("sector"), "interval": c["interval"], "from": (c.get("ts_min") or "")[:10], "to": (c.get("ts_max") or "")[:10], "status": "held: license needed, no figure is given" if hold.license_needed(t) else "public"}))
    out.sort(key=lambda x: x[:2]); return {"found": len(out), "tables": [x[2] for x in out[:max(1, min(int(limit), 100))]]}

def _near(w, table, entity):
    """the entities of the table's latest rows whose name has the last part of the one asked for: ERCO or US-TX for eia930:ERCO or eia:TX"""
    t = re.split(r"[^A-Za-z0-9]+", str(entity).strip())[-1].lower(); r = w.get("series", [("select", "entity"), ("table_name", f"eq.{table}"), ("order", "ts_utc.desc,entity,variable"), ("limit", str(PAGE))])
    n = [e for e in sorted({x["entity"] for x in r}) if t and t in re.split(r"[^a-z0-9]+", e.lower()) and not hold.miso_own(e) and not hold.held_grid_of(table, e)][:20]
    return f" Entities with {t.upper()} in their name: {', '.join(n)}." if n else ""

def describe_table(w, table, entity=None):
    c = w.open(table, entity); s = _shape(c); f = [("select", "*"), ("table_name", f"eq.{table}")]
    if s == "series":
        if entity: f.append(("entity", f"eq.{entity}"))
        r = w.get("series", f + [("order", "ts_utc.desc,entity,variable"), ("limit", str(PAGE))]); r = [x for x in r if not hold.miso_own(x["entity"])]
        if not r: raise Refusal(f"The live set holds no rows of {entity or 'any entity'} in {table}." + (_near(w, table, entity) if entity else "") + " describe_table without an entity shows what it holds, unless the table is held for some grids.")
        sees = {(x["entity"], x["variable"]): {"entity": x["entity"], "variable": x["variable"], "unit": x["unit"], "step": x["freq"], "latest": x["ts_utc"][:16]} for x in reversed(r)}
        body = {"series_in_the_latest_rows": [sees[k] for k in sorted(sees)][:300], "note": "Read from the latest 1,000 rows. Name an entity to see all of its series. ts_utc is UTC and the start of the step."}
    else:
        r = w.get(s, f + [("limit", "50")]); x = {}
        for y in r: x.update({k: str(v)[:80] for k, v in {**y, **(y.get("extra") or {})}.items() if v not in (None, "", {}) and k not in x and k != "extra"})
        body = {"columns_with_an_example": x, "count_with": "count_rows"}
    return {"table": table, "shape": s, "interval": c["interval"], "record_from": c.get("ts_min"), "record_to": c.get("ts_max"), "record_rows": c.get("n_rows"), **body, **{"source": _terms(w, table, r)}}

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
    a, b = _window(start, end, timezone); T = lambda d: d.strftime("%Y-%m-%dT%H:%M:%SZ")
    r = w.rows("series", [("select", "ts_utc,value,unit,freq,source,vintage,retrieved_at"), ("table_name", f"eq.{table}"), ("entity", f"eq.{entity}"), ("variable", f"eq.{variable}"), ("ts_utc", "gte." + T(a)), ("ts_utc", "lt." + T(b))], "ts_utc")
    r = [x for x in r if x["value"] is not None]
    if not r: raise Refusal(f"The live set holds no {variable} of {entity} in {table} from {T(a)} to {T(b)}. describe_table shows what it holds; the live set keeps only the latest part of a long table.")
    if len({x["unit"] for x in r}) > 1: raise Refusal("The rows carry more than one unit: no figure is made of them.")
    v = [float(x["value"]) for x in r]; st = {x["freq"] for x in r}; step = STEP.get(next(iter(st))) if len(st) == 1 else None; missing = None; f = next(iter(st)) if len(st) == 1 else None
    if step and c["interval"] != "irregular": want = round((b - a) / step) if step < dt.timedelta(days=1) else (b.astimezone(ZoneInfo(timezone or "UTC")).date() - a.astimezone(ZoneInfo(timezone or "UTC")).date()).days // step.days; missing = max(0, want - len(v))
    elif f == "P1M": x, y = a.astimezone(ZoneInfo(timezone or "UTC")), b.astimezone(ZoneInfo(timezone or "UTC")) - dt.timedelta(days=1); missing = max(0, (y.year - x.year) * 12 + y.month - x.month + (x.day == 1) - len(v))
    out = {"variable": variable, "entity": entity, "unit": r[0]["unit"], "aggregate": aggregate, "window_utc": [T(a), T(b)], "rows_used": len(v), "steps_missing_in_the_window": missing}
    if aggregate == "value":
        if len(v) != 1: raise Refusal(f"{len(v)} rows match, not one. Ask for one step, or for an aggregate (sum, mean, min, max) or list.")
        out["figure"] = _num(v[0])
    elif aggregate == "list": out["figures"] = [[x["ts_utc"][:16], _num(float(x["value"]))] for x in r[:LIST_ROWS]]; out["listed"] = f"{min(len(r), LIST_ROWS)} of {len(r)}"
    else:
        out["figure"] = {"sum": lambda: _num(sum(v)), "mean": lambda: _num(sum(v) / len(v)), "min": lambda: _num(min(v)), "max": lambda: _num(max(v)), "count": lambda: len(v)}[aggregate]()
        if aggregate in ("min", "max"): out["at_utc"] = [x["ts_utc"][:16] for x in r if _num(float(x["value"])) == out["figure"]][:5]
    if missing: out["warning"] = f"{missing} steps of the window are not in the live set: say so with the figure."
    return {**out, "source": _terms(w, table, r)}

def count_rows(w, table, where=None, sum_of=None):
    c = w.open(table); s = _shape(c); q = [("select", "*"), ("table_name", f"eq.{table}")]; tests = []
    if s == "series": raise Refusal(f"{table} is a series: use get_figure.")
    r = w.rows(s, q, "entity_id" if s == "entities" else "event_id"); r = [{**x, **(x.pop("extra", None) or {})} for x in r]; have = {k for x in r for k in x}
    for i in where or []:
        k, op, val = i.get("column"), i.get("op", "eq"), i.get("value")
        if op not in OPS or val is None: raise Refusal(f"op is one of {', '.join(sorted(OPS))}, with a value.")
        if k not in have: raise Refusal(f"{table} has no column {k}. describe_table lists them.")
        tests.append((k, op, val))
    def ok(x, k, op, val):
        y = x.get(k)
        if y in (None, ""): return False
        if op == "in": return str(y) in [str(z) for z in (val if isinstance(val, list) else [val])]
        if op == "like": return str(val).lower() in str(y).lower()
        try: y, z = float(y), float(val)
        except ValueError: y, z = str(y), str(val); y = y[:len(z)] if re.match(r"\d{4}-\d\d", z) else y
        return {"eq": y == z, "neq": y != z, "gt": y > z, "gte": y >= z, "lt": y < z, "lte": y <= z}[op]
    m = [x for x in r if all(ok(x, *t) for t in tests)]; out = {"rows_in_table": len(r), "figure": len(m), "unit": "rows", "where": where or []}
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
    r = w.rows(s, [("select", "*"), ("table_name", f"eq.{table}")], "entity_id" if s == "entities" else "event_id"); r = [{**x, **(x.pop("extra", None) or {})} for x in r]
    if column not in {k for x in r for k in x}: raise Refusal(f"{table} has no column {column}. describe_table lists them.")
    n = {}
    for x in r: v = x.get(column); v = "" if v is None else str(v); n[v] = n.get(v, 0) + 1
    m = sorted(((v, k) for v, k in n.items() if v and (not contains or str(contains).lower() in v.lower())), key=lambda x: (-x[1], x[0]))
    return {"column": column, "contains": contains, "values_found": len(m), "values": [{"value": v[:120], "rows": k} for v, k in m[:LIST_ROWS]], "rows_without_a_value": n.get("", 0), "rows_in_table": len(r), "note": "Values are as the publisher writes them. The same thing may stand under several spellings: give count_rows every one, with in.", "source": _terms(w, table, r)}

S = lambda d, **k: {"type": "string", "description": d, **k}
TOOLS = {
 "find_tables": (find_tables, "Find tables of the Energy Research Warehouse by words in their name, sector, grid or publisher. Says which are held for a license.", {"words": S("words, for example: battery california"), "limit": {"type": "integer", "description": "at most 100, 20 by default"}}, []),
 "describe_table": (describe_table, "What a table holds: its series (entity, variable, unit, step) or its columns, its period, publisher and license.", {"table": S("the table's name"), "entity": S("one entity, to see all of its series")}, ["table"]),
 "get_figure": (get_figure, "One figure from a series table, with its table, publisher, license, vintage and time of retrieval. Dates are whole days of the time zone given, both ends included. Daily and monthly rows are read in UTC (the default); a month is asked for by its first day.",
   {"table": S("the table's name"), "entity": S("the entity, as describe_table writes it"), "variable": S("the variable"), "start": S("first day, YYYY-MM-DD"), "end": S("last day, YYYY-MM-DD; the first day by default"), "aggregate": S("value for one row, or a sum, mean, min, max, count, or list", enum=AGG), "timezone": S("for hourly rows, for example America/Chicago")}, ["table", "entity", "variable", "start"]),
 "list_values": (list_values, "The values one column of a table of things holds, with the rows of each. Use it before count_rows on a status, fuel or technology: publishers write one thing several ways.",
   {"table": S("the table's name"), "column": S("the column, as describe_table writes it"), "contains": S("only values that contain this text, in any case, for example wind")}, ["table", "column"]),
 "count_rows": (count_rows, "Count the rows of a table of things (projects, generators) that meet every condition, and add up one column if asked.",
   {"table": S("the table's name"), "where": {"type": "array", "description": "conditions, all of which must hold", "items": {"type": "object", "properties": {"column": S("a column"), "op": S("eq, neq, gt, gte, lt, lte, like (contains) or in", enum=sorted(OPS)), "value": {"description": "a text, a number, or a list for in"}}, "required": ["column", "value"]}}, "sum_of": S("a column of numbers to add up, for example capacity_mw")}, ["table"]),
}
INSTRUCTIONS = "Figures of the US energy system from the Energy Research Warehouse. Give every figure with its table, publisher and time of retrieval, as the result writes them. When a tool refuses, say so in its words and give no figure from memory in its place. A figure that needs two tables takes two calls."

def handle(msg, w):
    """the answer to one message, or None for a notification"""
    if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or not isinstance(msg.get("method"), str): return {"jsonrpc": "2.0", "id": msg.get("id") if isinstance(msg, dict) else None, "error": {"code": -32600, "message": "Invalid Request"}}
    if "id" not in msg: return None
    say = lambda r: {"jsonrpc": "2.0", "id": msg["id"], "result": r}; err = lambda c, m: {"jsonrpc": "2.0", "id": msg["id"], "error": {"code": c, "message": m}}; m, p = msg["method"], msg.get("params") or {}
    if m == "initialize": v = p.get("protocolVersion"); return say({"protocolVersion": v if v in VERSIONS else VERSIONS[0], "capabilities": {"tools": {}}, "serverInfo": {"name": "erw", "title": "Energy Research Warehouse", "version": "0.2.0"}, "instructions": INSTRUCTIONS})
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
    w = Warehouse(); sys.stdin.reconfigure(encoding="utf-8"); sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    for line in sys.stdin:
        if not line.strip(): continue
        try: a = handle(json.loads(line), w)
        except ValueError: a = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        if a is not None: print(json.dumps(a, ensure_ascii=False), flush=True)
if __name__ == "__main__": main()
