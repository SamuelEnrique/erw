"""Chain 805 (session 12410): November's CAISO curtailment days, and the monthly row's hour counts. Reads only."""
import psycopg

env = dict(l.strip().split("=", 1) for l in open("C:/Users/Shared/Documents/erw/.env", encoding="utf-8") if "=" in l and not l.startswith("#"))
with psycopg.connect(env["SUPABASE_DB_URL"]) as c:
    print(c.execute("""select count(distinct ts_utc::date), min(ts_utc), max(ts_utc) from public.series where table_name = 'caiso_curtailment_daily'
                       and ts_utc >= '2026-11-01' and ts_utc < '2026-12-01'""").fetchone())
    for r in c.execute("""select variable, value from public.series where table_name = 'iso_curtailment_monthly' and entity = 'caiso:ISO'
                          and ts_utc = '2026-11-01' order by 1""").fetchall():
        print(r)
