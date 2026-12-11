"""List the live set's tables this audit needs, with row counts and time spans."""
from live import q

for pat in ("carbon_intensity_hourly", "epa_avert%", "ercot%hub%", "ercot%price%", "eia930%"):
    for name, n, lo, hi in q("select table_name, count(*), min(ts_utc), max(ts_utc) from public.series where table_name like %s group by 1 order by 1", (pat,)):
        print(name, n, lo, hi)
print(q("select column_name from information_schema.columns where table_name='series' and table_schema='public'"))
