#!/usr/bin/env python3
"""Chain 1003: a second count of the problem sets and the two games (/learn/problems, /play/battery, /play/ev).
  learn.py a|a2|b|b_raw|d|event|event_raw|price_raw|country|industry|authority|hub|e|e_battery|ties|game|game_ca|ev     each prints its own figures from the warehouse tables; nothing is written.
The site's code is not imported. No figure of a held grid is typed here."""
import sys, json, math
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
import polars as pl
sys.stdout.reconfigure(encoding="utf-8")
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
SITE = "C:/Users/Shared/Documents/erw-c1003/site/data/"
CT, PT = ZoneInfo("America/Chicago"), ZoneInfo("America/Los_Angeles")
def rows(t, *f, cols=("entity", "variable", "ts_utc", "value")):
    q = pl.scan_csv(OUT + t + ".csv", comment_prefix="#", infer_schema_length=0)
    for x in f: q = q.filter(x)
    return q.select(cols).with_columns(pl.col("value").cast(pl.Float64, strict=False)).collect()
c = pl.col
def T(s): return datetime.fromisoformat(s.replace("Z", "+00:00"))

def a():
    lo = "2026-11-08"
    st = rows("eia930_all_storage", c("entity") == "eia930:ERCO", c("ts_utc") >= lo)
    print("ERCOT battery variables", st["variable"].unique().to_list())
    byd = {}
    for e, v, t, x in st.iter_rows():
        if v != "net_generation_battery_mw": continue
        l = T(t).astimezone(CT); byd.setdefault(str(l.date()), {})[l.hour] = x
    for d in ["2026-11-08","2026-11-09","2026-11-10","2026-11-11","2026-11-12","2026-11-13","2026-11-14"] + ["2026-12-%02d" % k for k in range(12, 24)]:
        h = byd.get(d, {}); 
        if h: print(d, "hours", len(h), "out", sum(x for x in h.values() if x > 0), "in", -sum(x for x in h.values() if x < 0), "peak in h", min(h, key=h.get), "peak out h", max(h, key=h.get), [int(h.get(k, -9)) for k in range(24)] if d in ("2026-11-14", "2026-12-21") else "")
    ca = rows("caiso_battery_storage", c("variable") == "batteries_mw", c("ts_utc") >= "2026-11-14")
    cd = {}
    for e, v, t, x in ca.iter_rows():
        l = T(t).astimezone(PT); cd.setdefault(str(l.date()), {}).setdefault(l.hour, []).append(x)
    for d in ("2026-11-14", "2026-12-20", "2026-12-21", "2026-12-22", "2026-12-23"):
        h = cd.get(d, {}); m = {k: sum(v) / len(v) for k, v in h.items()}
        print("CAISO own batteries", d, "hours", len(m), "out", round(sum(x for x in m.values() if x > 0), 2), "5-min out", round(sum(x for v in h.values() for x in v if x > 0) / 12, 1), "in", round(sum(x for x in m.values() if x < 0), 1))
    dm = rows("eia930_all_demand", c("entity").is_in(["eia930:ERCO", "eia930:CISO"]), c("variable") == "demand_mw", c("ts_utc") >= "2026-11-14")
    for d in ("2026-11-19", "2026-12-23", "2026-12-24"):
        for e in ("eia930:ERCO", "eia930:CISO"):
            x = dm.filter((c("entity") == e) & c("ts_utc").str.starts_with(d)).sort("value")
            print("demand", d, e, len(x), "max", x["value"][-1] if len(x) else None, x["ts_utc"][-1] if len(x) else None)
    for d, off in (("2026-11-14", 6), ("2026-12-21", 6)):
        a0 = datetime.fromisoformat(d + "T00:00").replace(tzinfo=CT)
        x = [v for e, _, t, v in dm.iter_rows() if e == "eia930:ERCO" and a0 <= T(t) < a0 + timedelta(hours=24)]
        print("ERCOT demand, Central day", d, len(x), sum(x))
    g = rows("eia930_all_generation", c("entity").is_in(["eia930:ERCO", "eia930:CISO"]), c("ts_utc").str.starts_with("2026-12-24") | c("ts_utc").str.starts_with("2026-11-19"))
    p = g.with_columns(c("ts_utc").str.slice(0, 10).alias("d")).group_by("d", "entity", "variable").agg(c("value").sum(), pl.len()).sort("d", "entity", "variable")
    for r in p.iter_rows(): print(r)
    o = rows("caiso_outlook_demand", c("ts_utc") >= "2026-11-19")
    for d in ("2026-11-19", "2026-12-23", "2026-12-24"):
        for v in o["variable"].unique().sort().to_list():
            x = o.filter((c("variable") == v) & c("ts_utc").str.starts_with(d))
            h = x.with_columns(c("ts_utc").str.slice(0, 13).alias("h")).group_by("h").agg(c("value").mean()).sort("value")
            if len(h): print("CAISO own demand", d, v, "hours", len(h), "highest hour mean", round(h["value"][-1], 1), h["h"][-1])
    f = rows("caiso_fuel_supply", c("ts_utc") >= "2026-11-19")
    for d in ("2026-11-19", "2026-12-24"):
        x = f.filter(c("ts_utc").str.starts_with(d)).group_by("variable").agg(c("value").sum(), pl.len()).sort("variable")
        print("CAISO own supply", d, x.rows())
    ci = rows("carbon_intensity_daily", c("variable") == "intensity_generation", c("ts_utc") >= "2026-11-14")
    print(ci.filter(c("entity").is_in(["eia930:ERCO", "eia930:CISO"])).sort("ts_utc").tail(6).rows())

def a2():
    """California's own demand on the days the set asks of: supply of every kind and imports, batteries as they are (charging is below zero)."""
    f = rows("caiso_fuel_supply", c("ts_utc") >= "2026-11-18")
    print("own supply ends", f["ts_utc"].max())
    for d in ("2026-11-19", "2026-12-21", "2026-12-22", "2026-12-23"):
        x = f.filter(c("ts_utc").str.starts_with(d))
        h = x.group_by("ts_utc").agg(c("value").sum()).sort("value"); b = x.filter((c("variable") == "batteries_mw") & (c("value") < 0))
        noch = x.with_columns(pl.when((c("variable") == "batteries_mw") & (c("value") < 0)).then(0).otherwise(c("value")).alias("value")).group_by("ts_utc").agg(c("value").sum()).sort("value")
        if len(h): print(d, len(h), "highest hour, charging taken off", round(h["value"][-1], 1), h["ts_utc"][-1], "| charging left in", round(noch["value"][-1], 1), noch["ts_utc"][-1])
    l = rows("caiso_area_load_hourly", c("entity").str.contains("ISO-TAC"), c("ts_utc") >= "2026-11-18")
    print("CA ISO-TAC load ends", l["ts_utc"].max(), l["entity"].unique().to_list())
    for d in ("2026-11-19", "2026-12-23", "2026-12-24"):
        x = l.filter(c("ts_utc").str.starts_with(d)).sort("value")
        if len(x): print(d, len(x), x["value"][-1], x["ts_utc"][-1])

def b():
    M = rows("cost_of_power_monthly", c("ts_utc") >= "2026-07")
    pub = [e for e in M["entity"].unique().sort().to_list() if e.split(":")[0] in ("caiso", "ercot", "spp")]
    print("public entities", pub)
    g = lambda e, v, m: next(iter(M.filter((c("entity") == e) & (c("variable") == v) & c("ts_utc").str.starts_with(m))["value"]), None)
    for m in ("2026-08", "2026-09", "2026-10", "2026-11", "2026-12"):
        for e in pub: print(m, e, {v: g(e, v, m) for v in ("rt_load_hours", "rt_hours", "hours_in_month", "rt_load_weighted", "rt_simple_mean", "rt_shape_premium")})
    P = rows("cost_of_power_hourly_profile", c("entity") == "ercot:HB_HUBAVG", c("ts_utc") >= "2026-10")
    for m in ("2026-10", "2026-11"):
        x = P.filter(c("ts_utc").str.starts_with(m) & c("variable").str.starts_with("rt_mean_h")).sort("value")
        if not len(x): continue
        lo, hi = x["value"][0], x["value"][-1]; n = 13.5 / math.sqrt(.9); d = 13.5 * math.sqrt(.9)
        print(m, len(x), "low", x.row(0)[1], lo, "high", x.row(-1)[1], hi, "spread", hi - lo, "| one cycle all in one hour", (d * hi - n * lo) / 1000)
        v = x["value"].to_list()
        def fill(prices, kwh):
            s = 0
            for q in prices:
                t = min(5, kwh); s += t * q; kwh -= t
                if kwh <= 0: break
            return s
        print("   at 5 kW, over the cheapest and dearest hours it needs:", (fill(v[::-1], d) - fill(v, n)) / 1000, "hours to fill", n / 5, "to empty", d / 5)

def b_raw():
    """The simple and the load-weighted price of the latest whole month, from the 15-minute prices and ERCOT's hourly demand."""
    r = rows("iso_rtm_hub_prices", c("entity") == "ercot:HB_HUBAVG", c("variable") == "spp_rtm", c("ts_utc") >= "2026-10-01")
    dm = rows("eia930_all_demand", c("entity") == "eia930:ERCO", c("variable") == "demand_mw", c("ts_utc") >= "2026-10-01")
    D = {T(t): v for _, _, t, v in dm.iter_rows()}
    for y, m, e in ((2026, 10, (2026, 11)), (2026, 11, (2026, 12))):
        s0, s1 = datetime(y, m, 1, tzinfo=CT), datetime(*e, 1, tzinfo=CT); H = {}
        for _, _, t, v in r.iter_rows():
            if s0 <= T(t) < s1: H.setdefault(T(t).replace(minute=0), []).append(v)
        hp = {k: sum(v) / len(v) for k, v in H.items()}; w = [k for k in hp if k in D]
        print(y, m, "hours", len(hp), "with demand", len(w), "simple", round(sum(hp.values()) / len(hp), 4), "weighted", round(sum(hp[k] * D[k] for k in w) / sum(D[k] for k in w), 4))
        pr = {}
        for k, v in hp.items(): pr.setdefault(k.astimezone(CT).hour, []).append(v)
        q = sorted((sum(v) / len(v), k) for k, v in pr.items()); print("   profile low", q[0], "high", q[-1])

def d():
    for e in ("eia:wti_cushing", "eia:henry_hub"):
        s = rows("eia_fuel_spot_prices", c("entity") == e, c("variable") == "spot_price", c("ts_utc") >= "2026-07-01").sort("ts_utc")
        print(e, "newest", s.tail(1).rows())
        for m in ("2026-08", "2026-09", "2026-10", "2026-11", "2026-12"):
            x = s.filter(c("ts_utc").str.starts_with(m)); 
            if len(x): p = x["value"].mean(); print(" ", m, len(x), len(set(x["ts_utc"])), p, "TX %.2f LA %.2f NM 7.14%% %.2f" % (46 * p, 125 * p, 71.4 * p) if "wti" in e else "TX gas 2,400 Mcf at 7.5%% %.2f" % (2400 * .075 * p))
    st = rows("storage_daily_cycle", c("entity") == "eia930:ERCO", c("ts_utc") >= "2026-12-15")
    f = lambda v: sum(x for _, vv, _, x in st.iter_rows() if vv == v)
    print("seven days", f("mwh_discharged"), f("mwh_charged"), 100 * f("mwh_discharged") / f("mwh_charged"))
    al = rows("storage_daily_cycle", c("entity") == "eia930:ERCO", c("variable").is_in(["peak_charge_hour", "peak_discharge_hour"]))
    k = {}
    for _, v, t, x in al.iter_rows(): k.setdefault(t[:10], {})[v] = x
    neg = [q for q, z in sorted(k.items()) if len(z) == 2 and z["peak_discharge_hour"] < z["peak_charge_hour"]]
    print("days", len(k), "with the discharge peak before the charge peak", len(neg), "since 2026-11-04", len([q for q in neg if q >= "2026-11-04"]), neg[-8:])

def event():
    """Set C from the event table, and again from the raw hours behind it."""
    E = pl.scan_csv(OUT + "event_window_daily.csv", comment_prefix="#", infer_schema_length=0).select("entity", "variable", "ts_utc", "value", "event").with_columns(c("value").cast(pl.Float64)).collect()
    for ev, e, v in (("uri_2021", "eia930:ERCO", "demand_max_mw"), ("uri_2021", "ercot:HB_HUBAVG", "rt_max"), ("elliott_2022", "eia930:PJM", "demand_max_mw"), ("caiso_heat_2020", "eia930:CISO", "demand_max_pct_vs_baseline"), ("caiso_heat_2020", "eia930:CISO", "demand_max_mw"), ("ercot_heat_2023", "ercot:HB_HUBAVG", "rt_max"), ("ercot_heat_2023", "eia930:ERCO", "demand_max_mw")):
        x = E.filter((c("event") == ev) & (c("entity") == e) & (c("variable") == v)).with_columns(c("ts_utc").str.slice(0, 10).alias("d")).sort("d")
        by = {}
        for r in x.iter_rows(): by.setdefault(r[5][:4], []).append((r[3], r[5]))
        print(ev, e, v, {y: (len(z), z[0][1], z[-1][1], sorted(z)[-4:]) for y, z in by.items()})
    x = E.filter((c("event") == "elliott_2022") & (c("entity") == "eia930:PJM") & c("ts_utc").str.contains("12-2[2-6]")).sort("ts_utc")
    for r in x.iter_rows():
        if "demand_max" in r[1]: print(r[2][:10], r[1], r[3])
def event_raw():
    D = pl.scan_csv(OUT + "eia930_ba_demand_hourly.csv", comment_prefix="#", infer_schema_length=0).filter(c("entity").is_in(["eia930:PJM", "eia930:CISO", "eia930:ERCO"]) & (c("variable") == "demand_mw")).filter(c("ts_utc").str.contains("^(2020-(12|08|11)|2021-(02|12|11)|2022-(12|11)|2023-(08|09)|2019-(02|08)|2018-08|2020-02|202[56]-)")).select("entity", "ts_utc", "value").collect(engine="streaming")
    z = {"eia930:PJM": ZoneInfo("America/New_York"), "eia930:CISO": PT, "eia930:ERCO": CT}; m = {}
    for e, t, v in D.iter_rows():
        if v not in (None, ""): k = (e, str(T(t).astimezone(z[e]).date())); m.setdefault(k, []).append(float(v))
    q = lambda e, d: (len(m.get((e, d), [])), max(m.get((e, d), [0])))
    for d in ("2022-12-23", "2022-12-24", "2021-12-24", "2021-12-25", "2020-12-25", "2020-12-26", "2021-12-17", "2020-12-18", "2021-12-10", "2020-12-11", "2022-12-16"): print("PJM", d, q("eia930:PJM", d))
    for d in ("2020-08-14", "2020-08-18", "2019-08-16", "2019-08-20", "2018-08-17", "2018-08-21"): print("CISO", d, q("eia930:CISO", d))
    for d in ("2021-02-14", "2020-02-14", "2023-08-10", "2023-09-06"): print("ERCO", d, q("eia930:ERCO", d))
def price_raw():
    H = pl.scan_csv(OUT + "ercot_all_hub_prices_history.csv", comment_prefix="#", infer_schema_length=0).filter((c("entity") == "ercot:HB_HUBAVG") & (c("variable") == "spp_rtm") & c("year").is_in(["2019", "2020", "2021", "2023"])).select("ts_utc", "value").collect(engine="streaming")
    R = [(T(t).astimezone(CT), float(v)) for t, v in H.iter_rows()]
    f = lambda a, b: sorted((v, str(t)) for t, v in R if a <= str(t.date()) <= b)[-3:]
    print("Uri window", f("2021-02-07", "2021-02-24")); print("2019", f("2019-02-07", "2019-02-24")); print("2020", f("2020-02-07", "2020-02-24"))
    print("June to September 2023", f("2023-06-01", "2023-09-30")); print("whole 2023", f("2023-01-01", "2023-12-31"))
    u = [v for t, v in R if "2021-02-14" <= str(t.date()) <= "2021-02-20"]; print("intervals at 8,900 or more in Uri", sum(v >= 8900 for v in u), "of", len(u))

def country():
    q = pl.scan_csv(OUT + "eia930_region_pair_hourly.csv", comment_prefix="#", infer_schema_length=0).filter(((c("x_first") == "TEN") | (c("x_second") == "TEN") | (c("entity") == "eia930:CAL-MEX")) & (c("ts_utc").str.contains("^(2026-1|2018-0[78]|2022-12-24T01|2019|2025|2026-01-01|2020-01-01)"))).select("entity", "ts_utc", "value", "x_first_report", "x_second_report").collect(engine="streaming")
    f = lambda v: None if v in (None, "") else float(v)
    def month(y, m, e=None):
        a = datetime(y, m, 1, tzinfo=CT); b = datetime(y + (m == 12), m % 12 + 1, 1, tzinfo=CT); tot = 0
        for p in ("CAR", "MIDA", "MIDW", "SE"):
            o = [(T(t), f(x), f(z)) for n, t, _, x, z in q.iter_rows() if n == f"eia930:{p}-TEN" and a <= T(t) < b]
            own = sum(z for _, _, z in o if z is not None); th = sum(x for _, x, _ in o if x is not None); both = sum(z - x for _, x, z in o if x is not None and z is not None)
            tot += own; print(y, m, p, "Tennessee's own (into Tennessee)", own, "the other's", th, "gap", both, "hours", sum(z is not None for *_, z in o), sum(x is not None for _, x, _ in o), "of", int((b.astimezone(timezone.utc) - a.astimezone(timezone.utc)).total_seconds() / 3600))
        print("   in all", tot)
    month(2026, 11); month(2026, 10); month(2018, 7)
    for n, y in (("MIDA-TEN", 2019), ("MIDW-TEN", 2019), ("MIDW-TEN", 2025), ("CAL-MEX", 2025)):
        z = PT if n == "CAL-MEX" else CT
        o = [(f(x), f(w)) for e, t, _, x, w in q.iter_rows() if e == "eia930:" + n and T(t).astimezone(z).year == y]
        o2 = [(f(x), f(w)) for e, t, _, x, w in q.iter_rows() if e == "eia930:" + n and t.startswith(str(y))]
        for l, k in (("local year", o), ("UTC year", o2)): print(n, y, l, "first", sum(x for x, _ in k if x is not None), sum(x is not None for x, _ in k), "second", sum(w for _, w in k if w is not None), sum(w is not None for _, w in k))
    for r in q.filter(c("ts_utc").str.starts_with("2022-12-24T01")).iter_rows(): print(r)
    R = pl.scan_csv(OUT + "eia930_region_hourly.csv", comment_prefix="#", infer_schema_length=0).filter(((c("entity") == "eia930:TEN") & c("ts_utc").str.contains("^2022-12-(19|2|30)|^2021-12-25T01|^2020-12-26T01")) | ((c("entity") == "eia930:TEX") & c("ts_utc").str.contains("^2021-02-|^20(19|20)-02-15T01"))).select("entity", "variable", "ts_utc", "value").with_columns(c("value").cast(pl.Float64)).collect(engine="streaming")
    print(R["variable"].unique().to_list())
    for e, h, base in (("eia930:TEN", "2022-12-24T01", ("2021-12-25T01", "2020-12-26T01")), ("eia930:TEX", "2021-02-15T01", ("2019-02-15T01", "2020-02-15T01"))):
        x = R.filter((c("entity") == e) & (c("variable") == "demand_mw")).sort("value"); print(e, "highest in the days held", x.filter(c("ts_utc") < ("2022-12-30T08" if "TEN" in e else "2021-02-25T08")).filter(c("ts_utc") >= ("2022" if "TEN" in e else "2021-02-07T05")).tail(2).rows())
        print("  hour", R.filter((c("entity") == e) & c("ts_utc").str.starts_with(h)).select("variable", "value").rows()); 
        for b in base: print("  base", b, R.filter((c("entity") == e) & c("ts_utc").str.starts_with(b)).select("variable", "value").rows())
    G = pl.scan_csv(OUT + "eia930_region_fuel_hourly.csv", comment_prefix="#", infer_schema_length=0).filter(((c("entity") == "eia930:TEN") & c("ts_utc").str.contains("^2022-12-24T01|^2021-12-25T01|^2020-12-26T01")) | ((c("entity") == "eia930:TEX") & c("ts_utc").str.contains("^20(19|20|21)-02-15T01"))).select("entity", "ts_utc", "variable", "value").collect(engine="streaming").sort("entity", "ts_utc", "variable")
    for r in G.iter_rows(): print(r)

def industry():
    s = rows("eia_sector_energy_consumption_monthly", c("ts_utc").is_in(["2026-09-01T00:00:00Z", "2025-09-01T00:00:00Z", "2026-07-01T00:00:00Z", "2025-07-01T00:00:00Z"]), c("entity").str.contains("ICBUS"))
    for r in s.sort("ts_utc", "entity").iter_rows(): print(r)
    print("newest month", rows("eia_sector_energy_consumption_monthly")["ts_utc"].max())
    m = rows("eia_mecs_manufacturing", c("entity").str.contains("_(325|324|322|331)$"), cols=("entity", "variable", "ts_utc", "value", "unit"))
    for r in m.filter(c("entity").str.contains("us|south|total")).sort("entity", "variable").iter_rows(): 
        if any(k in r[1] for k in ("total", "other", "elec_")): print(r[0], r[1], r[3], r[4])
    z = rows("eia_seds_industrial_annual", c("ts_utc").str.starts_with("2024"), c("entity").str.contains("TEICB:(TX|LA)|TXICB:(TX|LA)|TEICB:US"))
    print(z.rows()); print("newest year", rows("eia_seds_industrial_annual")["ts_utc"].max())

def authority():
    for t in ("eia860m_operating_generators", "eia860m_planned_generators"):
        x = pl.scan_csv(OUT + t + ".csv", comment_prefix="#", infer_schema_length=0).filter(c("balancing_authority") == "TVA").collect(); print(t, len(x), [k for k in x.columns if "ret" in k or "plan" in k or "year" in k or "summer" in k or "status" in k or "nameplate" in k])
        x = x.with_columns(c("capacity_mw").cast(pl.Float64))
        print("all", x["capacity_mw"].sum(), x["entity_id"].n_unique()); print(x.group_by("technology_group").agg(c("capacity_mw").sum(), pl.len()).sort("capacity_mw", descending=True).rows()); print(x.group_by("status").agg(c("capacity_mw").sum(), pl.len()).rows())
        if "operating" in t:
            print(x.group_by("plant_id", "name").agg(c("capacity_mw").sum()).sort("capacity_mw", descending=True).head(4).rows())
            k = [w for w in x.columns if "retirement" in w][0]; print(x.filter(c(k).is_not_null() & (c(k) != "")).with_columns(c(k).str.slice(0, 4).alias("y")).group_by("y", "technology_group").agg(c("capacity_mw").sum(), pl.len()).sort("y").rows())
            print(x.filter(c(k).str.starts_with("2034")).select("name", "generator_id", "capacity_mw", "energy_source_code" if "energy_source_code" in x.columns else "technology").rows())
        else:
            k = [w for w in x.columns if "plan" in w and "year" in w or w == "status_date"]; print(k, x.with_columns(c(k[0]).str.slice(0, 4).alias("y")).group_by("y", "technology_group").agg(c("capacity_mw").sum(), pl.len()).sort("y").rows())
    b = pl.scan_csv(OUT + "ba_trade_partners.csv", comment_prefix="#", infer_schema_length=0); print(b.collect_schema().names())
    L = pl.scan_csv(OUT + "large_load_public.csv", comment_prefix="#", infer_schema_length=0).collect(); print(L.columns, len(L))
    h = L.filter(pl.concat_str([c(k).fill_null("") for k in L.columns], separator="|").str.contains("(?i)tennessee|memphis|TVA|huntsville|xai|MLGW")); print("rows that name Tennessee, Memphis, TVA", len(h)); print([(r["event_id"], r["entity_group"], r["mw"], (r["document_title"] or "")[:80]) for r in h.iter_rows(named=True)][:15])
    d = pl.scan_csv(OUT + "eia930_ba_demand_hourly.csv", comment_prefix="#", infer_schema_length=0).filter(c("entity").is_in(["eia930:TVA", "eia930:ERCO"]) & (c("variable") == "demand_mw")).select("entity", "ts_utc", c("value").cast(pl.Float64)).collect(engine="streaming")
    for e in ("eia930:TVA", "eia930:ERCO"):
        x = d.filter(c("entity") == e).with_columns(c("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").dt.convert_time_zone("America/Chicago").dt.year().alias("y")); y = {r[0]: (r[1], r[2]) for r in x.group_by("y").agg(c("value").sum(), pl.len()).iter_rows()}
        print(e, x.sort("value").tail(2).rows(), "2019", y[2019], "2025", y[2025], "growth of the mean hour", 100 * (y[2025][0] / y[2025][1] / (y[2019][0] / y[2019][1]) - 1), "of the sums", 100 * (y[2025][0] / y[2019][0] - 1))

def hub(years):
    H = pl.scan_csv(OUT + "ercot_all_hub_prices_history.csv", comment_prefix="#", infer_schema_length=0).filter((c("entity") == "ercot:HB_HUBAVG") & (c("variable") == "spp_rtm") & c("year").is_in(years)).select("ts_utc", "value").collect(engine="streaming")
    h = {}
    for t, v in H.iter_rows(): h.setdefault(T(t).replace(minute=0), []).append(float(v))
    for _, _, t, v in rows("iso_rtm_hub_prices", c("entity") == "ercot:HB_HUBAVG", c("variable") == "spp_rtm").iter_rows():
        if T(t).year >= 2026 and str(T(t).year) in years: h.setdefault(T(t).replace(minute=0), []).append(v)
    return {k: sum(v) / len(v) for k, v in h.items()}
def e():
    """Set E: the capture price (no need of the fleet's size: it cancels), Uri against its baseline days, the battery's months."""
    S = pl.scan_csv(OUT + "eia930_region_fuel_hourly.csv", comment_prefix="#", infer_schema_length=0).filter((c("entity") == "eia930:TEX") & (c("variable") == "net_generation_solar_mw") & c("ts_utc").str.contains("^2026-(09|1)|^20(19|20|21)-02")).select("ts_utc", c("value").cast(pl.Float64)).collect(engine="streaming")
    s = {T(t): v for t, v in S.iter_rows()}; h = hub(["2019", "2020", "2021", "2026"])
    for m in (9, 10, 11):
        k = [t for t in h if t in s and t.astimezone(CT).year == 2026 and t.astimezone(CT).month == m]
        a = [v for t, v in h.items() if t.astimezone(CT).year == 2026 and t.astimezone(CT).month == m]
        if k: cp = sum(h[t] * s[t] for t in k) / sum(s[t] for t in k); print("2026-%02d" % m, "hours", len(k), "capture", round(cp, 2), "flat", round(sum(a) / len(a), 2), "rate", round(100 * cp / (sum(a) / len(a)), 2))
    r = {}
    for t, v in h.items():
        l = t.astimezone(CT)
        if t in s and l.month == 2 and 7 <= l.day <= 24 and l.year < 2022: r[l.year] = r.get(l.year, 0) + v * s[t]
    g = {y: sum(s[t] for t in s if t.astimezone(CT).year == y and t.astimezone(CT).month == 2 and 7 <= t.astimezone(CT).day <= 24) for y in r}
    print("whole fleet's money, 7 to 24 February", {y: round(v) for y, v in r.items()}, "MWh", g)
    D = json.load(open(SITE + "merchant_snapshot.json", encoding="utf8"))["isos"]["ercot"]; M = D["months"]
    ds = 1110 * 1000 * .6 * .08 / (1 - 1.08 ** -20); n = u = 0; near = []
    for m, z in sorted(M.items()):
        b = z.get("battery_4h"); y, q = int(m[:4]), int(m[5:]); days = (datetime(y + (q == 12), q % 12 + 1, 1) - datetime(y, q, 1)).days
        if not b or b["hours"] / days < .9 - 1e-9: continue
        n += 1; x = (b["revenue_per_mw"] - 22000 / 12) / (ds / 12); u += x < 1
        if .93 < x < 1.07: near.append((m, round(x, 3)))
        if m >= "2026-10": print(m, "days", b["hours"], "of", days, "cover", round(x, 3), "solar hours", z["solar"]["hours"], "of", z["him"])
    print("debt service a year for 100 MW", round(ds * 100), "months held", n, "short", u, "covered", n - u, "close calls", near)
    st = D["stress"]["uri_2021"]; w = [d for d in st["days"] if d["window"]]; b = [d for d in st["days"] if not d["window"]]
    print("Uri days", len(w), w[0]["day"], w[-1]["day"], "baseline days", len(b), b[0]["day"], b[-1]["day"], "solar USD", 100 * sum(d["solar"] for d in w), 100 * sum(d["solar"] for d in b) / len(b))
def e_battery():
    """A one-cycle-a-day battery (4 hours, 86 percent round trip, whole hours, from empty) on four months: the snapshot's revenue again."""
    h = hub(["2021", "2026"]); M = json.load(open(SITE + "merchant_snapshot.json", encoding="utf8"))["isos"]["ercot"]["months"]
    for y, m in ((2026, 10), (2026, 11), (2021, 2)):
        dy = {}
        for t, v in h.items():
            l = t.astimezone(CT)
            if (l.year, l.month) == (y, m): dy.setdefault(l.day, []).append((t, v))
        tot = 0; nd = 0
        for d, x in dy.items():
            if len(x) < 23: continue
            p = [v for _, v in sorted(x)]; nd += 1
            # state: hours charged so far, hours sold so far (at most four each, sold never above charged)
            best = {(0, 0): 0.0}
            for q in p:
                nx = dict(best)
                for (a, b), v in best.items():
                    if a < 4: nx[(a + 1, b)] = max(nx.get((a + 1, b), -1e18), v - q)
                    if b < a: nx[(a, b + 1)] = max(nx.get((a, b + 1), -1e18), v + .86 * q)
                best = nx
            tot += max(best.values())
        b = M["%d-%02d" % (y, m)]["battery_4h"]; print(y, m, "days", nd, "USD per MW", round(tot, 1), "| snapshot", b)

def ties():
    """The hour of the network questions: each authority's own filed ties added up, and EIA's own total beside it where held."""
    H = "2026-11-19T04:00:00Z"  # the edition of 21 November; the live hour (24 December 04:00) is newer than the table
    q = pl.scan_csv(OUT + "eia930_all_interchange.csv", comment_prefix="#", infer_schema_length=0).filter(c("ts_utc") == H).select("entity", "ba", "x_to_ba", c("value").cast(pl.Float64), "variable").collect(engine="streaming")
    print(len(q), q.head(2).rows()); own = {}
    for n, ba, to, v, _ in q.iter_rows():
        a, b = n.split(":")[1].split("-", 1); own.setdefault(a, {})[b] = v
    net = {a: sum(z.values()) for a, z in own.items()}; agg = {"US48", "CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX", "CAN", "MEX"}
    print("by its own reports", sorted(((v, a) for a, v in net.items() if a not in agg), reverse=True)[:6])
    alp = {}
    for a, z in own.items():
        if a in agg: continue
        for b, v in z.items():
            if b in agg: continue
            if a < b or a not in own.get(b, {}): alp[a] = alp.get(a, 0) + v; alp[b] = alp.get(b, 0) - v
    print("each tie from the first in the alphabet", sorted(((v, a) for a, v in alp.items()), reverse=True)[:5])
    print("ERCO", own.get("ERCO"), "SRP own", own.get("SRP"))
    print("others' reports of SRP", {a: z["SRP"] for a, z in own.items() if "SRP" in z})

def perfect(p, kwh=13.5, kw=5.0, rte=.9, call=True, start=.5):
    """The best a battery could do with every price known: a value for each charge held, step by step (own code). Full power, sell or wait."""
    e = math.sqrt(rte); g = kw / 4; hrs = [sum(p[i:i + 4]) / 4 for i in range(0, len(p) - 3, 4)]
    top = max(range(len(hrs)), key=lambda i: hrs[i]); bonus = max(0, hrs[top]) if call else 0
    V = {round(kwh * start, 9): 5.0}
    for i, x in enumerate(p):
        N = {}
        for s, m in V.items():
            put = min(g * e, kwh - s); take = min(g / e, s); b = bonus if i // 4 == top else 0
            for s2, m2 in ((s, m), (s + put, m - put / e * x / 1000), (s - take, m + take * e * (x + b) / 1000)):
                s2 = round(s2, 9)
                if m2 >= 0 and m2 > N.get(s2, -1): N[s2] = m2
        V = N
    return max(V.values()) - 5
def game():
    L = json.load(open(SITE + "battery_levels.json", encoding="utf8"))["levels"]
    H = pl.scan_csv(OUT + "ercot_all_hub_prices_history.csv", comment_prefix="#", infer_schema_length=0).filter((c("entity") == "ercot:HB_HUBAVG") & (c("variable") == "spp_rtm")).select("ts_utc", "value").collect(engine="streaming")
    d = {}
    for t, v in H.iter_rows(): d.setdefault(str(T(t).astimezone(CT).date()), {})[t] = float(v)
    rt = {}
    for _, _, t, v in rows("iso_rtm_hub_prices", c("entity") == "ercot:HB_HUBAVG", c("variable") == "spp_rtm").iter_rows(): rt.setdefault(str(T(t).astimezone(CT).date()), {})[t] = v
    for l in L:
        if "SP15" in l["title"]: continue
        x = d.get(l["date"]) or rt.get(l["date"], {}); same = sum(abs(x.get(t, 1e9) - v) < 1e-6 for t, v in zip(l["ts_utc"], l["price"])); p = l["price"]
        print(l["slug"], l["date"], "intervals the same as the table", same, "of", len(p), "| perfect", round(perfect(p), 4), "| same with an empty start", round(perfect(p, start=0), 4), "| start charge sold at the best moments", round(perfect(p) - perfect(p, start=0), 4))
    full = {k: list(v.values()) for k, v in {**rt, **d}.items() if len(v) in (92, 96, 100)}
    print("days whole", len(full), min(full), max(full))
    print("lowest mean", sorted((sum(v) / len(v), k) for k, v in full.items())[:3]); print("narrowest, March to May 2026", sorted((max(v) - min(v), k) for k, v in full.items() if "2026-03" <= k < "2026-06")[:3], "days", sum("2026-03" <= k < "2026-06" for k in full))
    print("narrowest of all 2026", sorted((round(max(v) - min(v), 2), k) for k, v in full.items() if k >= "2026")[:3])
    t = sorted(rt["2026-12-24"].items()); print("24 December", len(t), "low", min(v for _, v in t), "high", max(v for _, v in t), "zeros", [(T(a).astimezone(CT).strftime("%H:%M"), v) for a, v in t if abs(v) < 1], "perfect", round(perfect([v for _, v in t]), 4)); print([v for _, v in t])
    G = pl.scan_csv(OUT + "eia930_region_fuel_hourly.csv", comment_prefix="#", infer_schema_length=0).filter((c("entity") == "eia930:TEX") & (c("ts_utc") >= "2024-06") & c("variable").str.starts_with("net_generation_")).select("variable", "ts_utc", c("value").cast(pl.Float64)).collect(engine="streaming")
    a = {}
    for v, t, x in G.iter_rows():
        k = str(T(t).astimezone(CT).date()); z = a.setdefault(k, [0, 0, 0]); z[0] += (x or 0) if "solar" in v else 0; z[1] += (x or 0); z[2] += "solar" in v
    r = sorted(((round(100 * z[0] / z[1], 2), k) for k, z in a.items() if z[2] >= 23), reverse=True); print("solar's share by day, highest", r[:6], "days", len(r), "29 August 2026 is number", 1 + [k for _, k in r].index("2026-08-29"), [q for q in r if q[1] == "2026-08-29"], "highest since 26 August", [q for q in r if q[1] >= "2026-08-26"][:3])
def game_ca():
    H = pl.scan_csv(OUT + "iso_hub_prices_history.csv", comment_prefix="#", infer_schema_length=0).filter((c("entity") == "caiso:TH_SP15_GEN-APND") & (c("variable") == "lmp_rtm_15m_mean")).select("ts_utc", "value").collect(engine="streaming")
    d = {}
    for t, v in list(H.iter_rows()) + [(t, v) for _, _, t, v in rows("iso_rtm_hub_prices", c("entity") == "caiso:TH_SP15_GEN-APND", c("variable") == "lmp_rtm_15m_mean").iter_rows()]:
        l = T(t).astimezone(PT); d.setdefault(str(l.date()), {})[l.replace(tzinfo=None), t] = float(v)
    f = {k: v for k, v in d.items() if len(v) in (92, 96, 100)}; m = lambda v, a, b: (lambda z: sum(z) / len(z))([x for (l, _), x in v.items() if a <= l.hour < b])
    print("days whole", len(f), min(f), max(f)); print("midday", sorted((round(m(v, 10, 15), 2), k) for k, v in f.items())[:4]); print("ramp", sorted(((round(m(v, 18, 21) - m(v, 12, 15), 2), k) for k, v in f.items()), reverse=True)[:4])
    for l in json.load(open(SITE + "battery_levels.json", encoding="utf8"))["levels"]:
        if "SP15" in l["title"]: x = {t: v for (_, t), v in d[l["date"]].items()}; print(l["slug"], sum(abs(x.get(t, 1e9) - v) < 1e-3 for t, v in zip(l["ts_utc"], l["price"])), "of", len(l["price"]), "perfect", round(perfect(l["price"]), 4))

def ev():
    """The EV game at its own defaults, with the prices in its file and with the newest the warehouse holds."""
    F = json.load(open(SITE + "ev_prices.json", encoding="utf8"))
    P = rows("eia_retail_electricity_prices", c("entity").str.contains("^eia:retail_price:[A-Z]{2}:RES$"), c("ts_utc") >= "2026-06").sort("ts_utc")
    G = rows("eia_regional_retail_fuel_prices", c("entity").str.contains("EPMR_PTE"), c("ts_utc") >= "2026-10").sort("ts_utc")
    pw = {(e.split(":")[2], t[:7]): v for e, _, t, v in P.iter_rows()}; gs = {(e, t[:10]): v for e, _, t, v in G.iter_rows()}
    mp, mg = max(t for _, t in pw), max(t for _, t in gs); print("newest held: power", mp, "gasoline", mg, "| the game's", F["us"]["power"], F["us"]["gas"])
    def v(kwh, gal):
        fuel, el = 15000 / 27 * gal, 15000 * .31 * kwh / 1000; sv = fuel - el
        return fuel, el, sv, (5000 / sv if sv > 0 else None), sv * (1 - 1.05 ** -8) / .05 - 5000
    f = 0; bad = 0
    for x in [{"code": "US", "power": F["us"]["power"], "gas": F["us"]["gas"]}] + F["states"]:
        o = v(x["power"]["value"], x["gas"]["value"]); n = v(pw[x["code"], mp], gs[x["gas"]["entity"], mg]); f += (o[4] > 0) != (n[4] > 0)
        bad += abs(pw[x["code"], x["power"]["ts"][:7]] - x["power"]["value"]) > .05 or gs[x["gas"]["entity"], x["gas"]["ts"]] != x["gas"]["value"]
        if x["code"] in ("US", "CA", "TX", "HI", "WA", "MA", "FL", "NY") or (o[4] > 0) != (n[4] > 0): print(x["code"], "file", x["power"]["value"], x["gas"]["value"], [None if q is None else round(q, 1) for q in o], "| newest", pw[x["code"], mp], gs[x["gas"]["entity"], mg], [None if q is None else round(q, 1) for q in n], "TURNS" if (o[4] > 0) != (n[4] > 0) else "")
    print("answers that turn", f, "file prices that differ from the table at their own date", bad)

if __name__ == "__main__": globals()[sys.argv[1]]()
