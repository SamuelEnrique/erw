"""Chain 805 (session 12410): the five showcase reports as stored (thesis_runs), written to runs/c805/thesis/<run_id>.json
for window 3's hostile read T rows. Reads only."""
import json
import os
import psycopg

RUNS = ["20261204T100301Z-02cf36", "20261204T100520Z-0b17c1", "20261204T103130Z-e22561", "20261204T122522Z-fdd20e", "20261204T122831Z-9ff98f"]
env = dict(l.strip().split("=", 1) for l in open("C:/Users/Shared/Documents/erw/.env", encoding="utf-8") if "=" in l and not l.startswith("#"))
os.makedirs("runs/c805/thesis", exist_ok=True)
with psycopg.connect(env["SUPABASE_DB_URL"]) as c:
    cols = [r[0] for r in c.execute("select column_name from information_schema.columns where table_schema='public' and table_name='thesis_runs'").fetchall()]
    print(cols)
    for run in RUNS:
        r = c.execute("select report from public.thesis_runs where run_id = %s", (run,)).fetchone()
        json.dump(r[0] if r else None, open(f"runs/c805/thesis/{run}.json", "w", encoding="utf-8"), indent=1, default=str)
        print(run, "held" if r and r[0] else "none")
