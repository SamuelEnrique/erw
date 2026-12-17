"""Chain 920, Part AX, route 2: the headline figures of q941 to q960 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAX.json).

Written from questions_ax.md and the tables' shapes (runs/c920/shapes_ax1.txt and shapes_ax2.txt, read after the questions were
committed) before route 1's code was written. Each year so far is set against the same span of 2025, the span each table holds:
- France (rte_eco2mix): 1 January to 31 August, French local days (x_local_date); half hours, MW times 0.5.
- Britain (elexon): 1 January to 23 October. Spain (ree), Norway (ssb), the RINs (epa_rfs): January to September.
- Italy and Portugal (energy_charts): 1 January to 21 October, UTC days; Italy's rows weighted by their own interval (freq).
- Brazil (ons, the national system SIN): 1 January to 21 October, UTC days. Ontario (ieso): 1 January to 21 October, Eastern
  Standard Time days (UTC less 5 hours). Denmark (energinet, DK1 and DK2): 1 January to 12 October, UTC days.
- Finland (statfi): January to June. Coal (msha): the first two quarters. The Netherlands (cbs): July. Switzerland (bfe): the
  Wednesdays of January to June.
Refused as asked, by name:
- q958: smard_germany_monthly holds generation by source and the grid load, no imports or exports.
Answered in part, by name:
- q941: the newest month held is September 2026; "usual" is NOAA's own 1901 to 2000 mean for the state and month (x_mean_1901_2000),
  with the 2000 to 2025 mean of the table beside it.
- q942: CPC's population-weighted degree days for the lower 48 (cpc_dd:conus), not the grids' weather cities; 1 September to
  21 October, the autumn held.
- q944: physical_exchanges is France's net exchange; it is negative when France sends power out (checked below against the
  balance of consumption, production and pumping).
- q957: the newest month held is July 2026.
- q949, extended after round Y48: January to September of every year held (Statistics Norway's balance from 1993), and the net
  exports of each month of 2025 and 2026.

Usage: python count_csv_ax.py [--only q941,q943,...]   Writes count_check_ax.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_ax_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_ax_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
YRS = ("2025", "2026")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def pct(a, b):
    return 100 * (a / b - 1)


def shift(ts, hours):
    t = datetime.datetime.strptime(ts[:16], "%Y-%m-%dT%H:%M") + datetime.timedelta(hours=hours)
    return t.strftime("%Y-%m-%dT%H:%M")


# ---------------- AX1. The year's weather
def q941():
    t = {}; m20 = {}; nm = {}
    for r in rows("noaa_climdiv_state_monthly"):
        if r["variable"] == "temp_avg" and r["value"]:
            t[(r["entity"], r["ts_utc"][:7])] = float(r["value"]); nm[r["entity"]] = r["node"]
            if r["x_mean_1901_2000"]:
                m20[(r["entity"], r["ts_utc"][:7])] = float(r["x_mean_1901_2000"])
    last = max(m for _, m in t); put("q941", "last_month", last)
    es = sorted(e for e in nm if (e, last) in t and (e, last) in m20)
    an = {e: t[(e, last)] - m20[(e, last)] for e in es}
    put("q941", "states", len(es)); put("q941", "warmer_than_1901_2000", sum(a > 0 for a in an.values()))
    top = max(es, key=lambda e: (abs(an[e]), e)); put("q941", "top_state", nm[top]); put("q941", "top_anomaly_f", an[top])
    put("q941", "top_temp_f", t[(top, last)]); put("q941", "top_mean_1901_2000_f", m20[(top, last)])
    rec = {e: statistics.mean(t[(e, f"{y}-{last[5:]}")] for y in range(2000, 2026) if (e, f"{y}-{last[5:]}") in t) for e in es}
    put("q941", "top_mean_2000_2025_f", rec[top]); put("q941", "top_anomaly_vs_2000_2025_f", t[(top, last)] - rec[top])
    top2 = max(es, key=lambda e: (abs(t[(e, last)] - rec[e]), e)); put("q941", "top_state_vs_2000_2025", nm[top2]); put("q941", "top2_anomaly_f", t[(top2, last)] - rec[top2])
    put("q941", "warmer_than_2000_2025", sum(t[(e, last)] > rec[e] for e in es))
    put("q941", "top_rank_since_2000", sorted((t[(top, f"{y}-{last[5:]}")] for y in range(2000, 2027) if (top, f"{y}-{last[5:]}") in t), reverse=an[top] > 0).index(t[(top, last)]) + 1)
    for i, e in enumerate(sorted(es, key=lambda e: (-abs(an[e]), e))[:5]):
        put("q941", f"rank{i + 1}_state", nm[e]); put("q941", f"rank{i + 1}_anomaly_f", an[e])


def q942():
    h = collections.Counter(); st = collections.defaultdict(collections.Counter); last = "0"
    for r in rows("noaa_cpc_degree_days_daily"):
        if r["variable"] == "hdd" and r["value"]:
            d = r["ts_utc"][:10]; last = max(last, d)
            if d[:4] in YRS and "09-01" <= d[5:] <= "10-21":
                st[r["entity"]][d[:4]] += float(r["value"])
    put("q942", "last_day", last)
    for y in YRS:
        put("q942", f"conus_hdd_{y}", st["cpc_dd:conus"][y])
    put("q942", "conus_change_pct", pct(st["cpc_dd:conus"]["2026"], st["cpc_dd:conus"]["2025"]))
    ss = [e for e in st if len(e) == 9 and st[e]["2025"] > 0]
    put("q942", "states", len(ss)); put("q942", "states_colder", sum(st[e]["2026"] > st[e]["2025"] for e in ss))
    top = max(ss, key=lambda e: (st[e]["2026"] - st[e]["2025"], e)); put("q942", "top_state", top[7:]); put("q942", "top_state_add_hdd", st[top]["2026"] - st[top]["2025"])


# ---------------- AX2. Europe's year
def rte():
    v = collections.defaultdict(collections.Counter); per = collections.Counter()
    for r in rows("rte_eco2mix_france_halfhourly"):
        d = r["x_local_date"]
        if d[:4] in YRS and d[5:] <= "08-31" and r["value"]:
            v[d[:4]][r["variable"]] += 0.5 * float(r["value"]); per[(d[:4], r["variable"])] += 1
    return v, per


def q943():
    v, per = rte()
    for y in YRS:
        put("q943", f"nuclear_mwh_{y}", v[y]["nuclear"]); put("q943", f"consumption_mwh_{y}", v[y]["consumption"])
        put("q943", f"half_hours_{y}", per[(y, "nuclear")])
        prod = sum(v[y][k] for k in ("nuclear", "gas", "coal", "oil", "wind", "solar", "hydro", "bioenergy"))
        put("q943", f"production_mwh_{y}", prod); put("q943", f"nuclear_share_pct_{y}", 100 * v[y]["nuclear"] / prod)
    put("q943", "change_pct", pct(v["2026"]["nuclear"], v["2025"]["nuclear"]))


def q944():
    v, per = rte()
    for y in YRS:
        put("q944", f"net_exchange_mwh_{y}", v[y]["physical_exchanges"]); put("q944", f"net_export_mwh_{y}", -v[y]["physical_exchanges"])
        prod = sum(v[y][k] for k in ("nuclear", "gas", "coal", "oil", "wind", "solar", "hydro", "bioenergy"))
        put("q944", f"balance_gap_mwh_{y}", v[y]["consumption"] - (prod + v[y]["pumping"] + v[y]["physical_exchanges"]))
        put("q944", f"net_export_share_of_production_pct_{y}", -100 * v[y]["physical_exchanges"] / prod)
    put("q944", "change_pct", pct(v["2026"]["physical_exchanges"], v["2025"]["physical_exchanges"]))


def q945():
    v = {}
    for r in rows("elexon_gb_demand_daily"):
        if r["value"]:
            v[r["ts_utc"][:10]] = float(r["value"])
    last = max(v); put("q945", "last_day", last)
    for y in YRS:
        ds = [d for d in v if d[:4] == y and d[5:] <= last[5:]]
        top = max(ds, key=lambda d: (v[d], d)); put("q945", f"top_day_{y}", top); put("q945", f"top_mwh_{y}", v[top])
        put("q945", f"days_{y}", len(ds)); put("q945", f"mean_mwh_{y}", statistics.mean(v[d] for d in ds))
        put("q945", f"total_mwh_{y}", sum(v[d] for d in ds))
    put("q945", "top_change_pct", pct(R2["q945"]["top_mwh_2026"], R2["q945"]["top_mwh_2025"]))
    put("q945", "total_change_pct", pct(R2["q945"]["total_mwh_2026"], R2["q945"]["total_mwh_2025"]))


def q946():
    v = collections.defaultdict(collections.Counter); last = "0"
    for r in rows("ree_spain_balance_monthly"):
        if r["value"]:
            last = max(last, r["ts_utc"][:7])
            if r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "09":
                v[r["ts_utc"][:4]][r["variable"]] += float(r["value"])
    put("q946", "last_month", last)
    for y in YRS:
        gen = v[y]["renewable_generation"] + v[y]["non_renewable_generation"]
        for k in ("wind", "solar_photovoltaic", "combined_cycle", "nuclear", "hydro", "demand_at_busbars"):
            put("q946", f"{k}_mwh_{y}", v[y][k])
        put("q946", f"generation_mwh_{y}", gen); put("q946", f"wind_share_pct_{y}", 100 * v[y]["wind"] / gen)
        put("q946", f"solar_share_pct_{y}", 100 * v[y]["solar_photovoltaic"] / gen); put("q946", f"wind_of_demand_pct_{y}", 100 * v[y]["wind"] / v[y]["demand_at_busbars"])
    put("q946", "wind_change_pct", pct(v["2026"]["wind"], v["2025"]["wind"]))


ECG = {"energy_charts_italy_power": ("battery", "biomass", "fossil_coal_derived_gas", "fossil_gas", "fossil_hard_coal", "fossil_oil", "geothermal",
                                     "hydro_pumped_storage", "hydro_run_of_river", "hydro_water_reservoir", "other_renewables", "others", "solar", "waste",
                                     "wind_offshore", "wind_onshore"),
       "energy_charts_portugal_power": ("biomass", "fossil_gas", "fossil_hard_coal", "hydro_pumped_storage", "hydro_run_of_river", "hydro_water_reservoir",
                                        "others", "solar", "wind_offshore", "wind_onshore")}


def ec(table):
    v = collections.defaultdict(collections.Counter); fr = collections.Counter()
    for r in rows(table):
        d = r["ts_utc"][:10]
        if d[:4] in YRS and d[5:] <= "10-21" and r["value"]:
            w = {"PT15M": 0.25, "PT1H": 1.0}[r["freq"]]; fr[r["freq"]] += 1
            v[d[:4]][r["variable"]] += w * float(r["value"])
    return v, fr


def q947():
    v, fr = ec("energy_charts_italy_power")
    for y in YRS:
        gen = sum(v[y][k] for k in ECG["energy_charts_italy_power"])
        put("q947", f"generation_mwh_{y}", gen); put("q947", f"gas_mwh_{y}", v[y]["fossil_gas"]); put("q947", f"gas_share_pct_{y}", 100 * v[y]["fossil_gas"] / gen)
        put("q947", f"solar_share_pct_{y}", 100 * v[y]["solar"] / gen); put("q947", f"load_mwh_{y}", v[y]["load"])
        put("q947", f"net_import_mwh_{y}", v[y]["cross_border_electricity_trading"])
    put("q947", "gas_change_pct", pct(v["2026"]["fossil_gas"], v["2025"]["fossil_gas"]))
    put("q947", "rows_15min", fr["PT15M"]); put("q947", "rows_1h", fr["PT1H"])


def q948():
    v, fr = ec("energy_charts_portugal_power")
    REN = ("biomass", "hydro_run_of_river", "hydro_water_reservoir", "solar", "wind_offshore", "wind_onshore")
    for y in YRS:
        gen = sum(v[y][k] for k in ECG["energy_charts_portugal_power"]); ren = sum(v[y][k] for k in REN)
        put("q948", f"generation_mwh_{y}", gen); put("q948", f"renewable_mwh_{y}", ren); put("q948", f"renewable_share_pct_{y}", 100 * ren / gen)
        put("q948", f"gas_share_pct_{y}", 100 * v[y]["fossil_gas"] / gen); put("q948", f"load_mwh_{y}", v[y]["load"])
        put("q948", f"renewable_of_load_pct_{y}", 100 * ren / v[y]["load"])
        for k in ("solar", "wind_onshore", "hydro_water_reservoir"):
            put("q948", f"{k}_mwh_{y}", v[y][k])


def q949():
    v = collections.defaultdict(collections.Counter)
    for r in rows("ssb_norway_electricity_monthly"):
        if r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "09" and r["value"]:
            v[r["ts_utc"][:4]][r["variable"]] += float(r["value"])
    for y in YRS:
        for k in ("gross_electricity_consumption", "net_electricity_consumption", "consumption_in_households", "consumption_in_power_intensive_manufacturing",
                  "consumption_in_extraction_of_crude_petroleum_and_natural_gas", "export", "import", "total_electricity_generation", "hydro_power_generation", "wind_power_generation"):
            put("q949", f"{k}_mwh_{y}", v[y][k])
    put("q949", "gross_change_pct", pct(v["2026"]["gross_electricity_consumption"], v["2025"]["gross_electricity_consumption"]))
    put("q949", "net_export_mwh_2026", v["2026"]["export"] - v["2026"]["import"]); put("q949", "net_export_mwh_2025", v["2025"]["export"] - v["2025"]["import"])
    # extended after round Y48: every year held, January to September, and each month of 2025 and 2026
    w = collections.defaultdict(collections.Counter); mo = collections.defaultdict(dict)
    for r in rows("ssb_norway_electricity_monthly"):
        if r["value"] and r["variable"] in ("export", "import", "hydro_power_generation", "gross_electricity_consumption"):
            mo[r["ts_utc"][:7]][r["variable"]] = float(r["value"])
            if r["ts_utc"][5:7] <= "09":
                w[r["ts_utc"][:4]][r["variable"]] += float(r["value"])
    ys = sorted(y for y in w if all(f"{y}-{k:02d}" in mo for k in range(1, 10)))
    put("q949", "first_year", ys[0]); put("q949", "years", len(ys))
    for y in ys:
        put("q949", f"jan_sep_import_mwh_{y}", w[y]["import"]); put("q949", f"jan_sep_export_mwh_{y}", w[y]["export"])
        put("q949", f"jan_sep_hydro_mwh_{y}", w[y]["hydro_power_generation"]); put("q949", f"jan_sep_gross_use_mwh_{y}", w[y]["gross_electricity_consumption"])
    put("q949", "import_record_year", max(ys, key=lambda y: (w[y]["import"], y))); put("q949", "use_record_year", max(ys, key=lambda y: (w[y]["gross_electricity_consumption"], y)))
    put("q949", "import_second_year", sorted(ys, key=lambda y: (w[y]["import"], y))[-2])
    put("q949", "last_year_lower_net_export", max(y for y in ys if y != "2026" and w[y]["export"] - w[y]["import"] < w["2026"]["export"] - w["2026"]["import"]))
    put("q949", "last_year_less_hydro", max(y for y in ys if y != "2026" and w[y]["hydro_power_generation"] < w["2026"]["hydro_power_generation"]))
    put("q949", "import_change_pct", pct(w["2026"]["import"], w["2025"]["import"])); put("q949", "export_change_pct", pct(w["2026"]["export"], w["2025"]["export"]))
    put("q949", "hydro_change_pct", pct(w["2026"]["hydro_power_generation"], w["2025"]["hydro_power_generation"]))
    for y in ("2025", "2026"):
        for k in range(1, 10):
            x = mo[f"{y}-{k:02d}"]; put("q949", f"net_export_mwh_{y}-{k:02d}", x["export"] - x["import"])
    put("q949", "net_import_months_2026", ",".join(f"2026-{k:02d}" for k in range(1, 10) if mo[f"2026-{k:02d}"]["import"] > mo[f"2026-{k:02d}"]["export"]))
    put("q949", "net_import_months_2025", ",".join(f"2025-{k:02d}" for k in range(1, 10) if mo[f"2025-{k:02d}"]["import"] > mo[f"2025-{k:02d}"]["export"]))


def q950():
    v = collections.defaultdict(collections.Counter)
    for r in rows("statfi_finland_electricity_monthly"):
        if r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "06" and r["value"]:
            v[r["ts_utc"][:4]][r["variable"]] += float(r["value"])
    for y in YRS:
        for k in ("nuclear_power", "wind_power", "hydro_power", "solar_power", "total_electricity_generation", "total_electricity_consumption", "net_imports_of_electricity"):
            put("q950", f"{k}_mwh_{y}", v[y][k])
        put("q950", f"nuclear_share_pct_{y}", 100 * v[y]["nuclear_power"] / v[y]["total_electricity_generation"])
    put("q950", "nuclear_change_pct", pct(v["2026"]["nuclear_power"], v["2025"]["nuclear_power"]))
    put("q950", "wind_change_pct", pct(v["2026"]["wind_power"], v["2025"]["wind_power"]))


# ---------------- AX3. The Americas' year
def ons():
    v = collections.defaultdict(collections.Counter); load = {}
    for r in rows("ons_brazil_balance_hourly"):
        if r["entity"] == "ons:SIN" and r["value"]:
            d = r["ts_utc"][:10]
            if d[:4] in YRS and d[5:] <= "10-21":
                v[d[:4]][r["variable"]] += float(r["value"])
                if r["variable"] == "load":
                    load[r["ts_utc"][:13]] = float(r["value"])
    return v, load


def q951():
    v, load = ons()
    for y in YRS:
        gen = sum(v[y][k] for k in ("hydro", "solar", "thermal", "wind"))
        put("q951", f"solar_mwh_{y}", v[y]["solar"]); put("q951", f"generation_mwh_{y}", gen); put("q951", f"solar_share_pct_{y}", 100 * v[y]["solar"] / gen)
        put("q951", f"load_mwh_{y}", v[y]["load"]); put("q951", f"hydro_share_pct_{y}", 100 * v[y]["hydro"] / gen); put("q951", f"wind_share_pct_{y}", 100 * v[y]["wind"] / gen)
        put("q951", f"hours_{y}", sum(1 for k in load if k[:4] == y))
    put("q951", "solar_change_pct", pct(v["2026"]["solar"], v["2025"]["solar"]))


def q952():
    v, load = ons()
    for y in YRS:
        ks = [k for k in load if k[:4] == y]; top = max(ks, key=lambda k: (load[k], k))
        put("q952", f"peak_mw_{y}", load[top]); put("q952", f"peak_hour_utc_{y}", top); put("q952", f"peak_hour_brasilia_{y}", shift(top + ":00", -3)[:13])
    put("q952", "peak_change_pct", pct(R2["q952"]["peak_mw_2026"], R2["q952"]["peak_mw_2025"]))


def q953():
    v = {}
    for r in rows("ieso_ontario_demand_hourly"):
        if r["variable"] == "ontario_demand" and r["value"]:
            lt = shift(r["ts_utc"], -5)
            if lt[:4] in YRS and lt[5:10] <= "10-21":
                v[lt[:13]] = float(r["value"])
    for y in YRS:
        ks = [k for k in v if k[:4] == y]; top = max(ks, key=lambda k: (v[k], k))
        put("q953", f"peak_mw_{y}", v[top]); put("q953", f"peak_hour_est_{y}", top); put("q953", f"hours_{y}", len(ks)); put("q953", f"mean_mw_{y}", statistics.mean(v[k] for k in ks))
        s = [k for k in ks if "06-01" <= k[5:10] <= "09-30"]; ts = max(s, key=lambda k: (v[k], k)); put("q953", f"summer_peak_mw_{y}", v[ts]); put("q953", f"summer_peak_hour_est_{y}", ts)
    put("q953", "peak_change_pct", pct(R2["q953"]["peak_mw_2026"], R2["q953"]["peak_mw_2025"]))


def q954():
    v = collections.defaultdict(collections.Counter)
    for r in rows("ieso_generation_fuel_hourly"):
        if r["variable"].startswith("generation_") and r["value"]:
            lt = shift(r["ts_utc"], -5)
            if lt[:4] in YRS and lt[5:10] <= "10-21":
                v[lt[:4]][r["variable"][11:]] += float(r["value"])
    for y in YRS:
        tot = sum(v[y].values())
        put("q954", f"total_mwh_{y}", tot)
        for k in sorted(v[y]):
            put("q954", f"{k}_mwh_{y}", v[y][k]); put("q954", f"{k}_share_pct_{y}", 100 * v[y][k] / tot)
    put("q954", "gas_change_pct", pct(v["2026"]["gas"], v["2025"]["gas"]))


# ---------------- AX4. Fuel, credits and trade
def q955():
    v = collections.Counter(); mines = collections.defaultdict(set); st = collections.defaultdict(collections.Counter)
    for r in rows("msha_coal_production_quarterly"):
        if r["variable"] == "coal_production" and r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] in ("01", "04"):
            x = float(r["value"]); v[r["ts_utc"][:4]] += x; st[r["ts_utc"][:4]][r["geo"]] += x
            if x > 0:
                mines[r["ts_utc"][:4]].add(r["entity"])
    for y in YRS:
        put("q955", f"tons_{y}", v[y]); put("q955", f"mines_producing_{y}", len(mines[y]))
        top = max(st[y], key=lambda s: (st[y][s], s)); put("q955", f"top_state_{y}", top); put("q955", f"top_state_tons_{y}", st[y][top])
    put("q955", "change_pct", pct(v["2026"], v["2025"]))
    put("q955", "wy_tons_2026", st["2026"]["US-WY"]); put("q955", "wy_tons_2025", st["2025"]["US-WY"])


def q956():
    v = collections.defaultdict(collections.Counter); nm = {}; last = "0"
    for r in rows("epa_rfs_rins_monthly"):
        if r["variable"] == "rins_generated" and r["value"]:
            last = max(last, r["ts_utc"][:7]); nm[r["entity"]] = r["node"]
            if r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "09":
                v[r["ts_utc"][:4]][r["entity"]] += float(r["value"])
    put("q956", "last_month", last)
    for y in YRS:
        put("q956", f"total_{y}", sum(v[y].values()))
        for e in sorted(nm):
            put("q956", f"{e[8:]}_{y}", v[y][e])
    put("q956", "total_change_pct", pct(R2["q956"]["total_2026"], R2["q956"]["total_2025"]))
    top = max(nm, key=lambda e: (v["2026"][e], e)); put("q956", "top_fuel", nm[top]); put("q956", "top_share_pct_2026", 100 * v["2026"][top] / R2["q956"]["total_2026"])
    put("q956", "top_change_pct", pct(v["2026"][top], v["2025"][top]))


def q957():
    v = {}
    for r in rows("cbs_netherlands_electricity_monthly"):
        if r["value"]:
            v[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
    last = max(m for k, m in v if k == "net_wind"); yb = str(int(last[:4]) - 1) + last[4:]
    put("q957", "last_month", last)
    for m, tag in ((last, "now"), (yb, "year_before")):
        for k in ("net_wind", "net_wind_offshore", "net_wind_onshore", "net_solar", "net_natural_gas", "net_production", "net_consumption"):
            put("q957", f"{k}_mwh_{tag}", v[(k, m)])
        put("q957", f"wind_share_pct_{tag}", 100 * v[("net_wind", m)] / v[("net_production", m)])
    put("q957", "wind_change_pct", pct(v[("net_wind", last)], v[("net_wind", yb)]))
    put("q957", "offshore_change_pct", pct(v[("net_wind_offshore", last)], v[("net_wind_offshore", yb)]))


def q958():
    vs = sorted({r["variable"] for r in rows("smard_germany_monthly")})
    put("q958", "refused", "smard_germany_monthly holds no imports or exports"); put("q958", "variables", ",".join(vs))


def q959():
    v = collections.defaultdict(dict)
    for r in rows("bfe_ch_electricity_wednesdays"):
        if r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "06":
            v[r["ts_utc"][:10]][r["variable"]] = float(r["value"])
    for y in YRS:
        ds = sorted(d for d in v if d[:4] == y and "imports" in v[d] and "exports" in v[d])
        net = [v[d]["imports"] - v[d]["exports"] for d in ds]
        put("q959", f"wednesdays_{y}", len(ds)); put("q959", f"net_import_mwh_{y}", sum(net)); put("q959", f"days_net_import_{y}", sum(x > 0 for x in net))
        put("q959", f"imports_mwh_{y}", sum(v[d]["imports"] for d in ds)); put("q959", f"exports_mwh_{y}", sum(v[d]["exports"] for d in ds))
        put("q959", f"first_{y}", ds[0]); put("q959", f"last_{y}", ds[-1])
        w = [d for d in ds if d[5:7] <= "03"]; put("q959", f"net_import_q1_mwh_{y}", sum(v[d]["imports"] - v[d]["exports"] for d in w))
        s = [d for d in ds if d[5:7] >= "04"]; put("q959", f"net_import_q2_mwh_{y}", sum(v[d]["imports"] - v[d]["exports"] for d in s))


def q960():
    v = collections.defaultdict(collections.Counter)
    for r in rows("energinet_dk_production_hourly"):
        d = r["ts_utc"][:10]
        if d[:4] in YRS and d[5:] <= "10-12" and r["value"]:
            v[d[:4]][r["variable"]] += float(r["value"])
    for y in YRS:
        off = v[y]["offshore_wind_ge100mw"] + v[y]["offshore_wind_lt100mw"]; on = v[y]["onshore_wind_ge50kw"] + v[y]["onshore_wind_lt50kw"]
        sol = sum(v[y][k] for k in ("solar_power_ge10lt40kw", "solar_power_ge40kw", "solar_power_lt10kw", "solar_power_self_con"))
        put("q960", f"offshore_mwh_{y}", off); put("q960", f"onshore_mwh_{y}", on); put("q960", f"solar_mwh_{y}", sol)
        put("q960", f"consumption_mwh_{y}", v[y]["gross_consumption"])
        put("q960", f"offshore_of_consumption_pct_{y}", 100 * off / v[y]["gross_consumption"]); put("q960", f"wind_of_consumption_pct_{y}", 100 * (off + on) / v[y]["gross_consumption"])
    put("q960", "offshore_change_pct", pct(R2["q960"]["offshore_mwh_2026"], R2["q960"]["offshore_mwh_2025"]))


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(941, 961)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersAX.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            if isinstance(v, (str, bool)):
                ok_ = e_ == v
            else:
                ok_ = e_ is not None and not isinstance(e_, (str, bool)) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_ax.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
