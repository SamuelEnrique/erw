#!/usr/bin/env python3
"""The context benchmark, chain 980 parts F and K, chain 997: 144 questions, each key computed from the public live set, never typed. No model call.

    python docs/benchmark/build.py --pull <folder>     reads the tables a visitor can read (Supabase REST, the anon key, reads only)
    python docs/benchmark/build.py <folder>            computes every key and writes questions.yaml and keys.json beside this file
    python docs/benchmark/build.py --check <folder>    exit 1 when the keys on disk differ from a fresh computation, each one named

<folder>/live/<table>.csv.gz are the rows; <folder>/revs/<table>.csv (revised.py) the values the archive held before a revision.
The questions are in questions.py. A table held for a license, or flagged otherwise than public, stops the build."""
import csv, datetime as dt, gzip, json, os, sys, urllib.request, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..")); sys.path.insert(0, HERE)
KEYS = {"series": "entity,variable,ts_utc", "entities": "entity_id", "events": "event_id"}

def reader():
    env = {}
    for p in (os.path.join(ROOT, ".env"), os.path.join(ROOT, "..", "erw", ".env")):
        if os.path.exists(p): env = dict(l.strip().split("=", 1) for l in open(p, encoding="utf-8") if "=" in l and l[0] != "#"); break
    env.update({k: os.environ[k] for k in ("SUPABASE_URL", "SUPABASE_ANON_KEY") if k in os.environ})
    base = env["SUPABASE_URL"].strip('"').rstrip("/").removesuffix("/rest/v1") + "/rest/v1/"; key = env["SUPABASE_ANON_KEY"].strip('"')
    def get(q):
        for a in range(4):
            try: return json.load(urllib.request.urlopen(urllib.request.Request(base + q, headers={"apikey": key, "Authorization": "Bearer " + key}), timeout=90))
            except Exception:
                if a == 3: raise
                time.sleep(2 * (a + 1))
    return get

def pull(folder, tables):
    get = reader(); os.makedirs(folder + "/live", exist_ok=True)
    cat = {c["table_name"]: c for c in get("catalogue?select=*&limit=1000")}; json.dump(list(cat.values()), open(folder + "/catalogue.json", "w", encoding="utf-8"))
    def one(t):
        s = {"snapshot": "entities", "event": "events"}.get(cat[t]["interval"], "series"); rows, o = [], 0
        while len(p := get(f"{s}?select=*&table_name=eq.{t}&order={KEYS[s]}&limit=1000&offset={o}")) or not o:
            rows += p; o += 1000
            if len(p) < 1000: break
        for r in rows: r.update({k: v for k, v in (r.pop("extra", None) or {}).items() if k not in r})
        cols = list(dict.fromkeys(c for r in rows for c in r if c not in ("source_url", "table_name")))
        with gzip.open(f"{folder}/live/{t}.csv.gz", "wt", encoding="utf-8", newline="") as h: w = csv.DictWriter(h, cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
        return t, len(rows)
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(one, tables): print(*r, flush=True)

def license_of(table, _c={}):
    """publisher, the verdict's own sentence and the day its page was read, from warehouse/metadata"""
    if not _c:
        R = lambda f: list(csv.DictReader(open(os.path.join(ROOT, "warehouse", "metadata", f), encoding="utf-8")))
        _c["t"] = {r["table"]: r["publishers"] for r in R("license_tables.csv")}; _c["v"] = {r["key"]: r for r in R("license_verdicts.csv")}; _c["r"] = {r["n"]: r for r in R("license_reads.csv")}
    out = []
    for p in _c["t"][table].split("; "):
        v = _c["v"].get(p); r = _c["r"].get(v["read"]) if v else None
        out.append({"publisher": p, "verdict": v["verdict"] if v else None, "read": r["read_at"][:10] if r else None, "terms": r["url"] if r else None})
    return out

PREAMBLE = ("The figures asked for are those of EIA, CAISO, ERCOT or SPP as they stood on {day}, after any revision, not as first published. US stocks, retail fuel prices and spot prices are EIA's. "
            "Carbon intensity of electricity used is EIA's hourly CO2 emissions from electricity consumed over EIA's reported hourly demand (EIA's own printed intensity divides by electricity consumed instead); of generation, CO2 emissions generated over net generation. "
            "What batteries discharge and take in is netted within each hour; ERCOT's is from EIA's hourly grid data. California's curtailment counts every reason, economic and ordered by the operator. A percentage change is from the earlier figure.")
def pd_day(keys): d = dt.date.fromisoformat(max(s["retrieved"] for k in keys.values() for s in k["sources"])[:10]); return f"{d.day} {d:%B %Y}"

def main(argv):
    from questions import Q, Data, TABLES, MONTH
    check = "--check" in argv; args = [a for a in argv if not a.startswith("--")]; folder = args[0].rstrip("/")
    if "--pull" in argv: return pull(folder, TABLES)
    cat = {c["table_name"]: c for c in json.load(open(folder + "/catalogue.json", encoding="utf-8"))}
    held = json.load(open(os.path.join(ROOT, "site", "data", "license_status.json"), encoding="utf-8"))["tables"]
    now, old = Data(folder), Data(folder, before=True); keys, bad = {}, []
    for q in Q:
        now.used, now.first = {}, []
        for t in q["tables"]:
            if t in held or cat[t]["license"] != "public" or cat[t]["in_live_set"] != "yes": raise SystemExit(f"{q['id']}: {t} is not a public table of the live set")
        try: v = q["key"](now)
        except Exception as e: bad.append(f"{q['id']}: {type(e).__name__} {e}"); continue
        if set(now.used) != set(q["tables"]): bad.append(f"{q['id']}: names {sorted(q['tables'])}, reads {sorted(now.used)}")
        if q["id"] in MONTH and now.used[MONTH[q["id"]][0]]["vintage"] != MONTH[q["id"]][1]: bad.append(f"{q['id']}: names the inventory of {MONTH[q['id']][1]}, the table holds {now.used[MONTH[q['id']][0]]['vintage']}")
        w = isinstance(v, str); k = {"group": q["group"], "key": v if w else float(f"{v:.6g}"), "unit": q["unit"]}
        # half a percent; a percentage always allows an answer given to one decimal; a difference or a preliminary total carries its own (tol)
        if not w: k["tolerance"] = q["tol"] or float(f"{max(abs(v) * .005, 10 ** -q['dp'] / 2, .05 if q['unit'] == 'pct' else 0):.3g}")
        if q["group"] == "revised":
            b = q["key"](old); k["before_revision"] = b if w else float(f"{b:.6g}")
            if not w: k["tolerance"] = float(f"{min(k['tolerance'], abs(v - b) / 3):.3g}")
            if (v == b) if w else abs(v - b) < .004 * abs(v): bad.append(f"{q['id']}: the revision moves it from {b} to {v} only")
        k["sources"] = [{"table": t, "publishers": license_of(t), "license": cat[t]["license"], "retrieved": now.used[t]["retrieved"], "vintage": now.used[t]["vintage"]} for t in q["tables"]]
        for s in k["sources"]:
            for p in s["publishers"]:
                if p["verdict"] != "may be public": bad.append(f"{q['id']}: {s['table']}: {p['publisher']}: {p['verdict']}")
        k["stands_until"] = min(now.first) if now.first else None; keys[q["id"]] = k
    if len({q["id"] for q in Q}) != len(Q) or len({q["q"] for q in Q}) != len(Q): bad.append("an id or a question stands twice")
    n = {g: sum(q["group"] == g for q in Q) for g in ("recent", "join", "revised")}; print(len(Q), n)
    for b in bad: print("STOP", b)
    if bad: return 1
    p = os.path.join(HERE, "keys.json")
    if check:
        was = json.load(open(p, encoding="utf-8"))["keys"]
        diff = [i for i in keys if i not in was or (was[i]["key"] != keys[i]["key"] if isinstance(keys[i]["key"], str) or isinstance(was[i]["key"], str) else abs(was[i]["key"] - keys[i]["key"]) > was[i]["tolerance"])]
        for i in diff: print("MOVED", i, was.get(i, {}).get("key"), "->", keys[i]["key"])
        return 1 if diff else 0
    json.dump({"computed": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "keys": keys}, open(p, "w", encoding="utf-8", newline="\n"), indent=1)
    J = lambda s: json.dumps(s, ensure_ascii=False)
    with open(os.path.join(HERE, "questions.yaml"), "w", encoding="utf-8", newline="\n") as h:
        h.write(f"# The context benchmark: {len(Q)} questions. Written by build.py from questions.py; keys.json holds each key's full record. Do not edit here.\n# preamble: given to every model with every question\npreamble: {J(PREAMBLE.format(day=pd_day(keys)))}\nquestions:\n")
        for q in Q:
            k = keys[q["id"]]; w = isinstance(k["key"], str)
            h.write(f"- id: {q['id']}\n  group: {q['group']}\n  asker: {q['asker']}\n  question: {J(q['q'])}\n  expected: {J([] if w else [k['key']])}\n  text: {J([k['key']] if w else [])}\n  unit: {J(q['unit'])}\n")
            if not w: h.write(f"  tolerance: {k['tolerance']}\n")
            if "before_revision" in k: h.write(f"  before_revision: {J(k['before_revision'])}\n")
            h.write(f"  tables: {J(q['tables'])}\n  publishers: {J(sorted({p['publisher'] for s in k['sources'] for p in s['publishers']}))}\n  license: public\n  retrieved: {J(max(s['retrieved'] for s in k['sources']))}\n  stands_until: {J(k['stands_until'])}\n  how: {J(q['how'])}\n")
    return 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
