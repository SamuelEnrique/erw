"""Chain 920, Part H, route 2: recount the headline figures of q101 to q120 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersH.json).

Written separately from build_h.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_h.py   Writes count_check_h.txt beside it; exit 1 if any figure differs.
"""
import csv, datetime as dt, json, os, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
UTC = dt.timezone.utc
NY = ZoneInfo("America/New_York")
R2 = {}
STATES = set("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def mean(v):
    return sum(v) / len(v)


def local(ts, tz):
    return dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).astimezone(tz)


def main():
    # q101: wind's share, Christmas 2025 against 4 and 18 December (Eastern days)
    w = {"x": 0.0, "t": 0.0}; a = {"x": 0.0, "t": 0.0}
    days = {"2025-12-25": "x", "2025-12-04": "t", "2025-12-18": "t"}
    for r in rows("eia930_region_fuel_hourly"):
        ts = r["ts_utc"]
        if not ("2025-12-04" <= ts[:10] <= "2025-12-26") or r["value"] == "":
            continue
        k = days.get(local(ts, NY).strftime("%Y-%m-%d"))
        if k:
            v = float(r["value"]); a[k] += v
            if r["variable"] == "net_generation_wind_mw":
                w[k] += v
    put("q101", "wind_xmas_pct", w["x"] / a["x"] * 100); put("q101", "wind_thu_pct", w["t"] / a["t"] * 100); put("q101", "wind_xmas_mwh", w["x"])

    # q102: working gas, lower 48
    g = {r["ts_utc"]: float(r["value"]) for r in rows("eia_gas_storage_weekly") if r["entity"] == "eia:NW2_EPG0_SWO_R48_BCF"}
    last = max(g); lt = dt.datetime.strptime(last[:10], "%Y-%m-%d")
    five = []
    for y in range(2021, 2026):
        want = lt.replace(year=y)
        near = min(g, key=lambda t: abs(dt.datetime.strptime(t[:10], "%Y-%m-%d") - want))
        five.append(g[near])
    put("q102", "now_bcf", g[last]); put("q102", "five_avg_bcf", mean(five)); put("q102", "vs_five_pct", (g[last] / mean(five) - 1) * 100); put("q102", "vs_last_pct", (g[last] / five[-1] - 1) * 100)

    # q103: nuclear outages
    o, c = {}, {}
    for r in rows("eia_nuclear_outages_daily"):
        if r["entity"] == "eia_nuclear_outages:US" and r["variable"] in ("outage", "capacity"):
            (o if r["variable"] == "outage" else c)[r["ts_utc"][:10]] = float(r["value"])
    for tag, a0, b0 in (("hol25", "2025-12-20", "2026-01-05"), ("sum25", "2025-07-01", "2025-08-31"), ("sum26", "2026-07-01", "2026-08-31"), ("spr26", "2026-03-01", "2026-04-30")):
        oo = [v for d, v in o.items() if a0 <= d <= b0]; cc = [v for d, v in c.items() if a0 <= d <= b0]
        put("q103", f"out_{tag}_pct", mean(oo) / mean(cc) * 100)

    # q104: public charging ports
    p = {}
    for r in rows("afdc_ev_charging_state_annual"):
        st = r["entity"].split(":")[1].upper()
        if r["variable"] == "ev_ports" and st in STATES and r["ts_utc"][:4] in ("2024", "2025"):
            p[(st, r["ts_utc"][:4])] = p.get((st, r["ts_utc"][:4]), 0) + float(r["value"])
    t25 = sum(v for (s, y), v in p.items() if y == "2025"); t24 = sum(v for (s, y), v in p.items() if y == "2024")
    put("q104", "ports25", t25); put("q104", "added", t25 - t24); put("q104", "CA_25", p[("CA", "2025")])
    for st in ("CA", "NY", "FL"):
        put("q104", f"{st}_added", p[(st, "2025")] - p[(st, "2024")])

    # q105: battery electric cars per thousand people
    ev, yr = {}, max(r["ts_utc"] for r in rows("afdc_vehicle_registrations_annual") if r["variable"] == "registrations_ev")
    for r in rows("afdc_vehicle_registrations_annual"):
        st = r["entity"].split(":")[1]
        if r["variable"] == "registrations_ev" and r["ts_utc"] == yr and st in STATES:
            ev[st] = ev.get(st, 0) + float(r["value"])
    pop = {}
    for r in rows("census_county_population"):
        st = r["geo"][3:]
        if r["variable"] == "population_estimate" and r["x_product"] == "vintage 2025" and r["ts_utc"] == "2025-07-01T00:00:00Z" and st in STATES:
            pop[st] = pop.get(st, 0) + float(r["value"])
    put("q105", "us_per1000", sum(ev.values()) / sum(pop.values()) * 1000)
    for st in ("CA", "WA", "ND", "MS"):
        put("q105", f"{st}_per1000", ev[st] / pop[st] * 1000)

    # q106: regular gasoline
    E = {"eia:EMM_EPMR_PTE_R50_DPG": "west", "eia:EMM_EPMR_PTE_R30_DPG": "gulf", "eia:EMM_EPMR_PTE_NUS_DPG": "us", "eia:EMM_EPMR_PTE_SCA_DPG": "ca", "eia:EMM_EPMR_PTE_STX_DPG": "tx"}
    gp = {k: [] for k in E.values()}; gp25 = {k: [] for k in E.values()}
    for r in rows("eia_regional_retail_fuel_prices"):
        k = E.get(r["entity"])
        if k and r["ts_utc"] >= "2026-01-01":
            gp[k].append(float(r["value"]))
        elif k and "2025-01-01" <= r["ts_utc"] < "2025-12-08":
            gp25[k].append(float(r["value"]))
    for k in E.values():
        put("q106", k, mean(gp[k]))
    put("q106", "west_minus_gulf", mean(gp["west"]) - mean(gp["gulf"])); put("q106", "west_minus_gulf25", mean(gp25["west"]) - mean(gp25["gulf"]))

    # q107: jet fuel
    jm = {}
    for r in rows("eia_product_supplied_monthly"):
        if r["entity"] == "eia_product_supplied:MKJUPUS2" and "2022" <= r["ts_utc"][:4] <= "2025":
            jm.setdefault(int(r["ts_utc"][5:7]), []).append(float(r["value"]))
    dec = jm[12]; oth = [v for m, vs in jm.items() if m != 12 for v in vs]
    put("q107", "dec_kbd", mean(dec)); put("q107", "other_kbd", mean(oth)); put("q107", "dec_vs_other_pct", (mean(dec) / mean(oth) - 1) * 100)
    put("q107", "m06_kbd", mean(jm[6])); put("q107", "m02_kbd", mean(jm[2]))

    # q108: energy burden, 0 to 30% of area median income, states
    eb = {}
    for r in rows("doe_lead_energy_burden"):
        if r["x_level"] == "state" and r["variable"] == "energy_burden:ami_0_30" and r["geo"][3:] in STATES:
            eb[r["geo"][3:]] = float(r["value"])
    put("q108", "low_max_pct", max(eb.values())); put("q108", "low_max_state", max(eb, key=eb.get))
    put("q108", "low_min_pct", min(eb.values())); put("q108", "low_min_state", min(eb, key=eb.get)); put("q108", "low_mean_of_states", mean(list(eb.values())))

    # q110: SAIDI with major events, weighted by customers
    rel = {}
    yrs = set()
    for r in rows("eia861_utility_reliability"):
        yrs.add(r["ts_utc"])
    y = max(yrs)
    for r in rows("eia861_utility_reliability"):
        if r["ts_utc"] == y and r["variable"] in ("ieee_saidi_with_med", "ieee_customers") and r["value"] != "":
            rel.setdefault((r["entity"], r["x_state"]), {})[r["variable"]] = float(r["value"])
    cm, cu = {}, {}
    for (e, st), d in rel.items():
        if st in STATES and "ieee_saidi_with_med" in d and d.get("ieee_customers", 0) > 0:
            cm[st] = cm.get(st, 0) + d["ieee_saidi_with_med"] * d["ieee_customers"]; cu[st] = cu.get(st, 0) + d["ieee_customers"]
    put("q110", "us_hours", sum(cm.values()) / sum(cu.values()) / 60)
    for st in ("WV", "VA", "DC", "AZ"):
        put("q110", f"{st}_hours", cm[st] / cu[st] / 60)

    # q110, every year: with and without major event days, the states and DC, and Ohio
    for var, tag in (("ieee_saidi_with_med", "w"), ("ieee_saidi_without_med", "wo")):
        d = {}
        for r in rows("eia861_utility_reliability"):
            if r["variable"] in (var, "ieee_customers") and r["value"] != "" and r["x_state"] in STATES:
                d.setdefault((r["entity"], r["x_state"], r["ts_utc"]), {}).setdefault(r["variable"], float(r["value"]))
        acc = {}
        for (e, st, ts), v in d.items():
            if var in v and v.get("ieee_customers", 0) > 0:
                for g in ("us", "OH") if st == "OH" else ("us",):
                    x = acc.setdefault((g, ts[2:4]), [0.0, 0.0]); x[0] += v[var] * v["ieee_customers"]; x[1] += v["ieee_customers"]
        for (g, y2), (cm_, cu_) in acc.items():
            put("q110", f"{g}{y2}_{tag}_hours", cm_ / cu_ / 60)
        if tag == "wo":
            yl = max(ts for (e, st, ts) in d)
            sacc = {}
            for (e, st, ts), v in d.items():
                if ts == yl and var in v and v.get("ieee_customers", 0) > 0:
                    x = sacc.setdefault(st, [0.0, 0.0]); x[0] += v[var] * v["ieee_customers"]; x[1] += v["ieee_customers"]
            for st, (cm_, cu_) in sacc.items():
                put("q110", f"{st}_wo_hours", cm_ / cu_ / 60)

    # q111: OE-417 reports
    n = {}
    for r in rows("doe_oe417_events"):
        n[r["x_year"]] = n.get(r["x_year"], 0) + 1
    for yy in ("2023", "2024", "2025"):
        put("q111", f"n{yy[2:]}", float(n[yy]))

    # q112: residential net metering customers
    nm = {}
    for r in rows("eia_net_metering_state_annual"):
        parts = r["entity"].split(":")
        if r["variable"] == "customers" and parts[1] in STATES and parts[3] == "RES" and r["value"] != "":
            nm[(parts[1], parts[2], r["ts_utc"][:4])] = float(r["value"])
    yn = max(k[2] for k in nm if k[1] == "all_technologies")
    us_now = sum(v for (s, t, y_), v in nm.items() if t == "all_technologies" and y_ == yn); us19 = sum(v for (s, t, y_), v in nm.items() if t == "all_technologies" and y_ == "2019")
    pv19 = sum(v for (s, t, y_), v in nm.items() if t == "photovoltaic" and y_ == "2019")
    put("q112", "us_now", us_now); put("q112", "us_19", us19); put("q112", "CA_now", nm[("CA", "all_technologies", yn)]); put("q112", "pv_share19_pct", pv19 / us19 * 100)

    # q113: smart meters
    m = {}
    ya = max(r["ts_utc"] for r in rows("eia861_advanced_meters"))
    for r in rows("eia861_advanced_meters"):
        if r["ts_utc"] in (ya, "2015-01-01T00:00:00Z", "2020-01-01T00:00:00Z") and r["value"] != "":
            if r["variable"] == "number_ami_advanced_metering_infrastructure_residential":
                m[("ami", r["ts_utc"][2:4])] = m.get(("ami", r["ts_utc"][2:4]), 0) + float(r["value"])
            elif r["variable"] == "total_numbers_of_meters_residential":
                m[("tot", r["ts_utc"][2:4])] = m.get(("tot", r["ts_utc"][2:4]), 0) + float(r["value"])
    for yy in ("15", "20", ya[2:4]):
        put("q113", f"ami{yy}_pct", m[("ami", yy)] / m[("tot", yy)] * 100)

    # q114: USEER employment
    U = "useer2026:US:"
    job = {}
    yu = max(r["ts_utc"] for r in rows("doe_useer_employment"))
    for r in rows("doe_useer_employment"):
        if r["ts_utc"] == yu and r["entity"].startswith(U):
            job[r["entity"][len(U):]] = float(r["value"])
    coal = job["epg:coal:total"] + job["fuels:coal:total"]
    gas = job["epg:nat_gas:total"] + job["epg:advanced_natural_gas:total"] + job["fuels:onshore_natural_gas:total"] + job["fuels:offshore_natural_gas:total"]
    oil = job["epg:oil_and_other_petroleum:total"] + job["fuels:onshore_petroleum:total"] + job["fuels:offshore_petroleum:total"]
    sw = job["epg:solar:total"] + job["epg:land_based_wind:total"] + job["epg:offshore_wind:total"]
    put("q114", "solar_constr_pct", job["epg:solar:construction"] / job["epg:solar:total"] * 100)
    sj, cj = {}, {}
    for r in rows("doe_useer_employment"):
        if r["ts_utc"] == yu and r["entity"].startswith("useer2026:US-"):
            st, rest = r["entity"].split(":")[1][3:], ":".join(r["entity"].split(":")[2:])
            if st in STATES and rest == "epg:solar:total":
                sj[st] = sj.get(st, 0) + float(r["value"])
            elif st in STATES and rest in ("epg:coal_electricity:total", "fuels:coal_fuels:total"):
                cj[st] = cj.get(st, 0) + float(r["value"])
    for st in sj:
        if cj.get(st, 0) > 0:
            put("q114", f"{st}_solar_per_coal", sj[st] / cj[st])
    put("q114", "fossil_jobs", coal + gas + oil); put("q114", "sunwind_jobs", sw); put("q114", "solar_jobs", job["epg:solar:total"]); put("q114", "coal_jobs", coal); put("q114", "ee_jobs", job["ee:total:total"])

    # q115: construction put in place, not seasonally adjusted, January to the last month
    cs = {}
    for r in rows("census_c30_construction_monthly"):
        if r["entity"] in ("census_c30:private:electric", "census_c30:public:power") and r["variable"] == "value_put_in_place":
            cs[(r["entity"], r["ts_utc"][:7])] = float(r["value"])
    lm = max(k[1] for k in cs)
    for ent, k in (("census_c30:private:electric", "pe"), ("census_c30:public:power", "pu")):
        s26 = sum(v for (e, ym), v in cs.items() if e == ent and ym[:4] == "2026" and ym[5:] <= lm[5:])
        s25 = sum(v for (e, ym), v in cs.items() if e == ent and ym[:4] == "2025" and ym[5:] <= lm[5:])
        put("q115", f"{k}26", s26); put("q115", f"{k}25", s25); put("q115", f"{k}_pct", (s26 / s25 - 1) * 100)

    # q116: electricity generated
    ge = {}
    for r in rows("eia_world_electricity_annual"):
        if r["entity"] in ("eia_intl:USA:2", "eia_intl:CHN:2", "eia_intl:IND:2") and r["variable"] == "generation" and r["value"] != "":
            ge[(r["entity"][9:12], r["ts_utc"][:4])] = float(r["value"])
    yw = max(y_ for (c_, y_) in ge if c_ == "USA")
    put("q116", "cn_over_us", ge[("CHN", yw)] / ge[("USA", yw)]); put("q116", "cn_over_us00", ge[("CHN", "2000")] / ge[("USA", "2000")]); put("q116", "us_over_in", ge[("USA", yw)] / ge[("IND", yw)])

    # q117: oil and other liquids, 2026
    ol = {}
    for r in rows("eia_world_oil_monthly"):
        if r["entity"] in ("eia_intl:USA:53", "eia_intl:SAU:53", "eia_intl:RUS:53", "eia_intl:WORL:53") and r["variable"] == "production" and r["ts_utc"] >= "2026-01-01":
            ol.setdefault(r["entity"].split(":")[1], []).append(float(r["value"]))
    put("q117", "us", mean(ol["USA"])); put("q117", "us_share", mean(ol["USA"]) / mean(ol["WORL"]) * 100)
    put("q117", "sa_share", mean(ol["SAU"]) / mean(ol["WORL"]) * 100); put("q117", "ru_share", mean(ol["RUS"]) / mean(ol["WORL"]) * 100)
    cr = {}
    for r in rows("eia_world_oil_monthly"):
        if r["entity"] in ("eia_intl:USA:57", "eia_intl:SAU:57", "eia_intl:WORL:57") and r["variable"] == "production" and r["ts_utc"] >= "2026-01-01":
            cr.setdefault(r["entity"].split(":")[1], []).append(float(r["value"]))
    ann = {}
    for r in rows("eia_world_oil_monthly"):
        if r["entity"] in ("eia_intl:USA:53", "eia_intl:SAU:53", "eia_intl:RUS:53") and r["variable"] == "production" and "2005" <= r["ts_utc"][:4] <= "2025":
            ann.setdefault((r["entity"].split(":")[1], r["ts_utc"][:4]), []).append(float(r["value"]))
    for (c_, y_), v in ann.items():
        put("q117", {"USA": "us", "SAU": "sa", "RUS": "ru"}[c_] + y_, mean(v))
    put("q117", "us_crude_share", mean(cr["USA"]) / mean(cr["WORL"]) * 100); put("q117", "us_over_sa_crude", mean(cr["USA"]) / mean(cr["SAU"])); put("q117", "sa_crude", mean(cr["SAU"]))

    # q118: STEO residential price, the latest release, monthly rows
    sp = [r for r in rows("eia_steo_forecasts") if r["entity"] == "eia_steo:ESRCU_US" and r["freq"] == "P1M"]
    v = max(r["vintage"] for r in sp)
    for yy in ("2025", "2026", "2027"):
        put("q118", f"p{yy[2:]}", mean([float(r["value"]) for r in sp if r["vintage"] == v and r["ts_utc"][:4] == yy]) * 100)

    # q119: carbon intensity of generation by Eastern hour, 2026
    hh = {}
    for r in rows("carbon_intensity_hourly"):
        if r["entity"] == "eia930:US48" and r["variable"] == "intensity_generation" and r["ts_utc"] >= "2026-01-01T05:00:00Z" and r["value"] != "":
            hh.setdefault(local(r["ts_utc"], NY).hour, []).append(float(r["value"]))
    for h in (3, 6, 12):
        put("q119", f"h{h:02d}", mean(hh[h]))
    lo = min(hh, key=lambda k: mean(hh[k])); hi = max(hh, key=lambda k: mean(hh[k]))
    put("q119", f"h{lo:02d}", mean(hh[lo])); put("q119", f"h{hi:02d}", mean(hh[hi]))
    R2["q119_cleanest_hour"] = lo; R2["q119_dirtiest_hour"] = hi

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersH.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for k in ("q119_cleanest_hour", "q119_dirtiest_hour"):
        v = R2.pop(k); e = r1["q119"]["order"][0 if "clean" in k else -1]
        n_ += 1; ok = v == e; bad += not ok
        out.append(f"q119 {k[5:]}: route 2 {v!r}  route 1 {e!r}  {'equal' if ok else 'DIFFERS'}")
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e = r1[q]["figures"].get(k)
            n_ += 1
            if isinstance(v, str):
                ok = e == v
            else:
                ok = e is not None and not isinstance(e, str) and abs(float(e) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e!r}  {'equal' if ok else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_h.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
