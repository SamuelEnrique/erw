"""Chain 805 (session 12410): are the months the starters now name whole in the live set? Reads only (SUPABASE_DB_URL,
public.series)."""
import psycopg

env = dict(l.strip().split("=", 1) for l in open("C:/Users/Shared/Documents/erw/.env", encoding="utf-8") if "=" in l and not l.startswith("#"))
Q = {
    "cost_of_power_monthly ercot:HB_HUBAVG, from September": """
        select to_char(ts_utc, 'YYYY-MM') m, variable, round(value::numeric, 4) from public.series
        where table_name = 'cost_of_power_monthly' and entity = 'ercot:HB_HUBAVG' and ts_utc >= '2026-09-01'
        and (variable ilike '%rt%' or variable ilike '%hour%' or variable ilike '%n_%') order by 1, 2""",
    "carbon_intensity_hourly SPP: hours by local month": """
        select to_char(ts_utc at time zone 'America/Chicago', 'YYYY-MM') m, entity, count(distinct ts_utc) from public.series
        where table_name = 'carbon_intensity_hourly' and (entity ilike '%swpp%' or entity ilike '%spp%') and ts_utc >= '2026-09-01'
        group by 1, 2 order by 1, 2""",
    "curtailment tables in the live set": """
        select table_name, min(ts_utc), max(ts_utc), count(*) from public.series where table_name ilike '%curtail%' group by 1""",
    "caiso curtailment, monthly rows from September": """
        select table_name, to_char(ts_utc, 'YYYY-MM'), entity, variable, round(value::numeric, 1) from public.series
        where table_name ilike '%curtail%monthly%' and ts_utc >= '2026-09-01' order by 1, 2, 3, 4""",
}
with psycopg.connect(env["SUPABASE_DB_URL"]) as c:
    for k, q in Q.items():
        print("==", k)
        try:
            for r in c.execute(q).fetchall()[:60]:
                print("  ", r)
        except Exception as e:
            print("  error:", str(e).splitlines()[0])
            c.rollback()
