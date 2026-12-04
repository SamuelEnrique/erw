"""Chain 805 (session 12410): the live catalogue as the site reads it (public, not in review), written to
runs/c805/catalogue_live.json, so About's counts can be computed as the page will show them. Reads only."""
import json
import psycopg

env = dict(l.strip().split("=", 1) for l in open("C:/Users/Shared/Documents/erw/.env", encoding="utf-8") if "=" in l and not l.startswith("#"))
with psycopg.connect(env["SUPABASE_DB_URL"]) as c:
    cur = c.execute("select * from public.catalogue order by table_name")
    cols = [d.name for d in cur.description]
    rows = [dict(zip(cols, r)) for r in cur.fetchall()]
rows = [r for r in rows if r.get("license") == "public" and r.get("in_live_set") != "review"]
json.dump(rows, open("runs/c805/catalogue_live.json", "w", encoding="utf-8"), default=str, indent=0)
print(len(rows), "rows; columns:", cols)
