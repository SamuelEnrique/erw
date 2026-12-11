"""Second probe: hourly hub price tables and the AVERT tables in the live set."""
from live import q

for pat in ("iso_%hub%", "%avert%", "ercot_all%", "%curtail%", "%marginal%"):
    for shape in ("series", "entities", "events"):
        for row in q(f"select table_name, count(*) from public.{shape} where table_name like %s group by 1 order by 1", (pat,)):
            print(shape, row)
for row in q("select entity, node, market, variable, count(*), min(ts_utc), max(ts_utc) from public.series where table_name='iso_dam_hub_prices' and (entity ilike '%%ercot%%' or node ilike '%%HUBAVG%%') group by 1,2,3,4"):
    print(row)
