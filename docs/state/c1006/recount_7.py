from lib import *
import json
def peak():
    "item 73: ERCOT's busiest hours"
    d = q("SELECT EXTRACT(YEAR FROM ts_utc) y, MAX(value) v FROM {eia930_ba_demand_hourly} WHERE entity='eia930:ERCO' GROUP BY 1 ORDER BY 1"); z = q("SELECT variable, entity, EXTRACT(YEAR FROM ts_utc) y, value v FROM {eia930_demand_growth} WHERE entity='eia930:ERCO' AND variable='ytd_peak_demand_mw' ORDER BY y"); return d.to_string() + "\n" + z.to_string()
def gasnow():
    "item 154: Henry Hub since September, live set and draft"
    e = q("SELECT DISTINCT entity FROM {eia_fuel_spot_prices}").entity.tolist(); o = [str(e)]
    for x in [i for i in e if i in ("eia:henry_hub", "eia:brent")]:
        f = ser("eia_fuel_spot_prices", x); s = live("eia_fuel_spot_prices", x); j = pd.concat([f, s]); j = j[~j.index.duplicated(keep="last")].sort_index(); m = j.resample("MS").mean()
        o.append(f"{x} " + str({k.strftime('%Y-%m'): round(v, 2) for k, v in m['2025-09':].items()}) + f" last {j.index[-1].date()}; Mar to {j.index[-1].date()} 2026 {j['2026-03':].mean():.2f} against {j['2025-03-01':'2025-12-'+str(j.index[-1].day)].mean():.2f}")
    return "\n".join(o)
def lic():
    "public or not"
    l = json.load(open(r"C:\Users\lossa\Documents\erw-c1006\site\data\license_status.json", encoding="utf-8")); it = str(l["internal_tables"]); a = str(l["all"])
    return str({t: (l["tables"].get(t), f"'{t}'" in it, f"'{t}'" in a) for t in "wb_commodity_prices_monthly eia860m_planned_generators eia860m_retired_generators eurostat_electricity_consumption_annual eurostat_data_centre_electricity_annual ercot_large_load_status eia930_daily_demand eia_petroleum_stocks_weekly caiso_fuel_supply usgs_comcat_earthquakes_south_central".split()})
run([peak, gasnow, lic])
