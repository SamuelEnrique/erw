"""Chain 920, Part BB, route 2: the headline figures of q1021 to q1040 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBB.json).

Written from questions_bb.md and the tables' shapes (runs/c920/shapes_bb1.txt to shapes_bb3.txt and runs/c920/probe_bb1.txt, read
after the questions were committed) before route 1's code was written. Each question's span is the one it names, or the newest the
table holds when that is earlier, named below. Rounding is left to the sentences.
Refused as asked, by name:
- q1035: eia_crude_first_purchase_prices holds four states (North Dakota, Texas, Louisiana, New Mexico) and the Mars blend, not
  every state, and no price for the country. The four are compared, January to September (the simple mean of the months).
Answered in part, by name:
- q1022: the stations of EIA's regions (noaa_region_station_hourly_2026), named from the ERW's list noaa_region_stations; a reading
  more than 15 degrees above both neighbouring hours is a spike and is not counted.
- q1023, q1024: EIA-930's hourly net generation of each grid, summed over the UTC hours held in both years; a grid holding fewer
  than nine in ten of the span's hours in both years is left out.
- q1025: the simple mean of the day-ahead hourly clearing prices of each reserve product.
- q1026: EIA-860's ownership sheet lists only generators not wholly owned by their operator; capacity is the nameplate of
  eia860m_operating_generators times the share owned.
- q1027: the NRC list's licence dates as it gives them, which come from the NRC's dataset of 2022 (the table's header); round Y52's
  readers found the fault: the four whose listed date has passed were renewed since (nrc_license_actions), which the answer now says.
- q1028: eGRID's newest year is 2023.
- q1029: the boilers of EIA-860 burning coal first (bituminous, subbituminous, lignite, refined, waste coal, anthracite, synthetic
  gas from coal) that list mercury control equipment or an existing mercury strategy.
- q1030: EPA's file was last modified in September 2024, so 2025 is not held; the projects by the year each started.
- q1034: the power burn is monthly and ends in July 2026, so June and July.
- q1036: hard coal and brown coal apart (tonnes cannot be added across them), January to July, the countries holding every month.
- q1037, q1038: the EU27 total ends in June 2026, so January to June; gross inland deliveries observed.

Usage: python count_csv_bb.py [--only q1021,q1022,...]   Writes count_check_bb.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_bb_cache.json).
"""
import calendar, collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bb_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
YRS = ("2025", "2026")
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL",
        "PL", "PT", "RO", "SE", "SI", "SK")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def pct(a, b):
    return 100 * (a / b - 1)


def days(ym):
    return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]


def ytd(monthly, last_mm, years=None):
    """monthly: {ym: value}; the sum over months 01..last_mm of each year that holds all of them."""
    out = {}
    for y in sorted({k[:4] for k in monthly}):
        ks = [f"{y}-{m:02d}" for m in range(1, int(last_mm) + 1)]
        if all(k in monthly for k in ks) and (years is None or y in years):
            out[y] = sum(monthly[k] for k in ks)
    return out


def ytd_rate(monthly, last_mm):
    """monthly rates {ym: per day}; the day-weighted mean over months 01..last_mm of each year that holds all of them."""
    out = {}
    for y in sorted({k[:4] for k in monthly}):
        ks = [f"{y}-{m:02d}" for m in range(1, int(last_mm) + 1)]
        if all(k in monthly for k in ks):
            out[y] = sum(monthly[k] * days(k) for k in ks) / sum(days(k) for k in ks)
    return out


def ranks(d, y, high=True):
    """the rank of year y in d, 1 the highest (or the lowest), and the year holding rank 1."""
    order = sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))
    return order.index(y) + 1, order[0]


def series_years(q, d, key):
    for y in sorted(d):
        put(q, f"{key}_{y}", d[y])
    put(q, "first_year", min(d)); put(q, "years", len(d))


COAL = ("BIT", "SUB", "LIG", "RC", "WC", "ANT", "SGC")


def ym_sum(m, last_mm, first=None):
    """{year: sum over months 01..last_mm} for each year holding all of them."""
    return ytd(m, last_mm)


# ---------------- BB1. Water, heat and the grid
def q1021():
    e = {}; s = {}; alld = {}
    for r in rows("usbr_mead_powell_daily"):
        if r["entity"] == "usbr_hydrodata:921" and r["variable"] == "pool_elevation" and r["value"] and r["ts_utc"] >= "1938":
            alld[r["ts_utc"][:10]] = float(r["value"])
        if r["entity"] == "usbr_hydrodata:921" and r["ts_utc"][5:10] == "10-22" and r["value"]:
            if r["variable"] == "pool_elevation":
                e[r["ts_utc"][:4]] = float(r["value"])
            elif r["variable"] == "storage":
                s[r["ts_utc"][:4]] = float(r["value"])
    series_years("q1021", e, "ft")
    put("q1021", "rank_low_2026", ranks(e, "2026", high=False)[0]); put("q1021", "lowest_year", ranks(e, "2026", high=False)[1])
    put("q1021", "highest_year", ranks(e, "2026")[1]); put("q1021", "change_ft", e["2026"] - e["2025"])
    lo = [y for y in e if e[y] < e["2026"]]; put("q1021", "years_lower", ",".join(sorted(lo)))
    put("q1021", "storage_af_2026", s["2026"]); put("q1021", "storage_af_2025", s["2025"]); put("q1021", "storage_change_pct", pct(s["2026"], s["2025"]))
    put("q1021", "ft_below_2000", e["2000"] - e["2026"])
    # every day from 1938 (the lake was filling in 1935 to 1937): the lowest, and the lowest before 2026
    lo_d = min(alld, key=lambda k: (alld[k], k)); put("q1021", "alldays_min_ft", alld[lo_d]); put("q1021", "alldays_min_date", lo_d)
    pre = {k: v for k, v in alld.items() if k < "2026"}; pd_ = min(pre, key=lambda k: (pre[k], k))
    put("q1021", "pre2026_min_ft", pre[pd_]); put("q1021", "pre2026_min_date", pd_)
    below = sorted(k for k in alld if k >= "2026" and alld[k] < pre[pd_])
    put("q1021", "days_2026_below_pre2026_min", len(below)); put("q1021", "first_day_below_pre2026_min", below[0]); put("q1021", "ft_below_pre2026_min", pre[pd_] - alld[lo_d])
    # for the charts (Y45): the last day held of each month from January 2000, and each year's lowest day from 2000
    me = {}
    for k in sorted(alld):
        if k >= "2000":
            me[k[:7]] = (k, alld[k])
    for m_, (k, v) in me.items():
        put("q1021", f"monthend_ft_{m_}", v); put("q1021", f"monthend_day_{m_}", k)
    for y in range(2000, 2027):
        z = {k: v for k, v in alld.items() if k[:4] == str(y)}; k = min(z, key=lambda k: (z[k], k))
        put("q1021", f"yearmin_ft_{y}", z[k]); put("q1021", f"yearmin_date_{y}", k)


def q1022():
    # names from the ERW's own list of the stations (noaa_region_stations); a reading more than 15 degrees above both the hour
    # before and the hour after is a spike and not counted (route 2's first run found 165.2 F at Waukegan, 28 July 2026)
    nm = {}
    for r in rows("noaa_region_stations"):
        nm[r["node"]] = (r["x_station_name"], r["x_region"])
    h = collections.defaultdict(dict)
    for r in rows("noaa_region_station_hourly_2026"):
        if r["variable"] == "temperature_f" and r["value"] and r["ts_utc"][:10] <= "2026-11-07":
            h[r["entity"].split(":")[1]][r["ts_utc"]] = float(r["value"])
    best = {}; spikes = 0
    for k, d in h.items():
        ts = sorted(d)
        for i, t in enumerate(ts):
            v = d[t]
            if 0 < i < len(ts) - 1 and v - d[ts[i - 1]] > 15 and v - d[ts[i + 1]] > 15:
                spikes += 1; continue
            if k not in best or v > best[k][0]:
                best[k] = (v, t)
    o = sorted(best, key=lambda k: (-best[k][0], best[k][1], k))
    put("q1022", "stations", len(best)); put("q1022", "spikes_left_out", spikes)
    for i, k in enumerate(o[:5]):
        put("q1022", f"top{i + 1}_station", k); put("q1022", f"top{i + 1}_f", best[k][0]); put("q1022", f"top{i + 1}_ts", best[k][1])
        put("q1022", f"top{i + 1}_name", nm.get(k, ("not named", ""))[0]); put("q1022", f"top{i + 1}_region", nm.get(k, ("", ""))[1])
    put("q1022", "stations_100f_or_more", sum(1 for k in best if best[k][0] >= 100))


def wind_solar(q, var):
    h = collections.defaultdict(dict)
    for r in rows("eia930_ba_wind_solar_hourly"):
        if r["variable"] == var and r["value"]:
            t = r["ts_utc"]
            if t[:4] in YRS and t[5:10] <= "11-30":
                h[r["entity"]][t] = float(r["value"])
    tot = {}
    for e in sorted(h):
        both = {t[5:] for t in h[e] if t[:4] == "2025"} & {t[5:] for t in h[e] if t[:4] == "2026"}
        if len(both) < 0.9 * 8016:
            continue
        tot[e] = {y: sum(h[e][f"{y}-{k}"] for k in both) for y in YRS}
        put(q, f"{e.split(':')[1]}_mwh_2025", tot[e]["2025"]); put(q, f"{e.split(':')[1]}_mwh_2026", tot[e]["2026"]); put(q, f"{e.split(':')[1]}_hours", len(both))
    ch = {e: tot[e]["2026"] - tot[e]["2025"] for e in tot}
    t_ = max(ch, key=lambda e: (ch[e], e)); l_ = min(ch, key=lambda e: (ch[e], e))
    put(q, "grids", len(tot)); put(q, "top_add", t_.split(":")[1]); put(q, "top_add_mwh", ch[t_]); put(q, "top_add_pct", pct(tot[t_]["2026"], tot[t_]["2025"]) if tot[t_]["2025"] > 0 else None)
    put(q, "top_fall", l_.split(":")[1]); put(q, "top_fall_mwh", ch[l_])
    put(q, "all_mwh_2025", sum(v["2025"] for v in tot.values())); put(q, "all_mwh_2026", sum(v["2026"] for v in tot.values()))
    put(q, "all_change_pct", pct(R2[q]["all_mwh_2026"], R2[q]["all_mwh_2025"]))
    o = sorted(ch, key=lambda e: (-ch[e], e))
    put(q, "second_add", o[1].split(":")[1]); put(q, "second_add_mwh", ch[o[1]])


def q1023():
    wind_solar("q1023", "net_generation_wind_mw")


def q1024():
    wind_solar("q1024", "net_generation_solar_mw")


def q1025():
    s = collections.Counter(); n = collections.Counter()
    for r in rows("ercot_as_prices"):
        if r["variable"] == "mcpc_dam" and r["value"] and r["ts_utc"][5:7] <= "10":
            k = (r["entity"].split(":")[1], r["ts_utc"][:4]); s[k] += float(r["value"]); n[k] += 1
    prods = sorted({p for p, _ in s})
    for p in prods:
        m = {y: s[(p, y)] / n[(p, y)] for pp, y in s if pp == p}
        for y in sorted(m):
            put("q1025", f"{p}_usd_{y}", m[y]); put("q1025", f"{p}_hours_{y}", n[(p, y)])
        put("q1025", f"{p}_rank_2026", ranks(m, "2026")[0]); put("q1025", f"{p}_max_year", ranks(m, "2026")[1]); put("q1025", f"{p}_change_pct", pct(m["2026"], m["2025"]))
    put("q1025", "products", ",".join(prods))


# ---------------- BB2. Plants, owners and what they give off
def q1026():
    cap = {}
    for r in rows("eia860m_operating_generators"):
        cap[(r["plant_id"], r["generator_id"])] = float(r["nameplate_mw"] or r["capacity_mw"] or 0)
    own = collections.Counter(); gens = collections.Counter(); miss = 0; n = 0
    for r in rows("eia860_generator_owners"):
        if r["x_eia_status"] != "OP":
            continue
        n += 1; k = (r["x_plant_code"], r["x_generator_id"])
        if k not in cap:
            miss += 1; continue
        own[r["name"]] += cap[k] * float(r["x_percent_owned"] or 0); gens[r["name"]] += 1
    o = sorted(own, key=lambda k: (-own[k], k))
    put("q1026", "rows_operating", n); put("q1026", "rows_unmatched", miss); put("q1026", "owners", len(own)); put("q1026", "owned_mw_all", sum(own.values()))
    for i, k in enumerate(o[:5]):
        put("q1026", f"top{i + 1}", k); put("q1026", f"top{i + 1}_mw", own[k]); put("q1026", f"top{i + 1}_generators", gens[k])


def q1027():
    ex = {}; nm = {}; sub = 0; n = 0
    for r in rows("nrc_power_reactors"):
        if r["status"] != "operating":
            continue
        n += 1; nm[r["entity_id"]] = r["name"]
        if r["x_license_expires"]:
            ex[r["entity_id"]] = r["x_license_expires"]
        sub += bool(r["x_subsequent_renewal"])
    o = sorted(ex, key=lambda k: (ex[k], k))
    put("q1027", "reactors", n); put("q1027", "with_expiry", len(ex)); put("q1027", "subsequent_renewals", sub)
    for i, k in enumerate(o[:5]):
        put("q1027", f"soonest{i + 1}", nm[k]); put("q1027", f"soonest{i + 1}_date", ex[k])
    put("q1027", "expiring_before_2035", sum(1 for k in ex if ex[k] < "2035-01-01")); put("q1027", "expired_by_2026_10", sum(1 for k in ex if ex[k] < "2026-10-23"))
    put("q1027", "latest_expiry", max(ex.values()))
    # round Y52's fault: the list's licence dates come from the NRC's dataset of 2022 (the table's header); the renewals issued since,
    # from nrc_license_actions, for the four whose listed date has passed
    REN = {"Diablo Canyon 1": "Diablo Canyon 1 & 2", "Diablo Canyon 2": "Diablo Canyon 1 & 2", "Perry 1": "Perry Nuclear Power Plant, Unit 1", "Clinton": "Clinton Power Station, Unit 1"}
    iss = {}; n23 = 0
    for r in rows("nrc_license_actions"):
        if r["event_type"] == "license_renewal" and r["status"] == "issued":
            iss[r["x_plant"]] = (r["event_date"], r["x_extended_operation"])
            n23 += r["event_date"] >= "2023-01-01"
    put("q1027", "renewals_issued_since_2023", n23)
    for i in range(1, 5):
        k = R2["q1027"][f"soonest{i}"]; d_, e_ = iss[REN[k]]
        put("q1027", f"soonest{i}_renewal_issued", d_); put("q1027", f"soonest{i}_renewed_to", e_)


def q1028():
    p = []
    for r in rows("egrid_power_plants"):
        if r["co2_tons"]:
            p.append((float(r["co2_tons"]), r["name"], r["state"], r["primary_fuel"], float(r["net_generation_mwh"] or 0), r["data_year"]))
    p.sort(key=lambda x: (-x[0], x[1]))
    put("q1028", "data_year", p[0][5]); put("q1028", "plants", len(p)); tot = sum(x[0] for x in p); put("q1028", "all_co2_tons", tot)
    for i, x in enumerate(p[:5]):
        put("q1028", f"top{i + 1}", x[1]); put("q1028", f"top{i + 1}_state", x[2]); put("q1028", f"top{i + 1}_fuel", x[3]); put("q1028", f"top{i + 1}_co2_tons", x[0])
        put("q1028", f"top{i + 1}_mwh", x[4]); put("q1028", f"top{i + 1}_share_pct", 100 * x[0] / tot)
    put("q1028", "top10_share_pct", 100 * sum(x[0] for x in p[:10]) / tot)


def q1029():
    b = collections.Counter(); pl = collections.defaultdict(set)
    for r in rows("eia860_boilers"):
        if r["x_boiler_status"].upper() == "OP" and r["x_primary_fuel_1"] in COAL:
            hg = bool(r["x_mercury_control_ids"]) or bool(r["x_mercury_control_existing_strategy_1"])
            b[hg] += 1; pl[hg].add(r["x_plant_code"])
    put("q1029", "coal_boilers_operating", b[True] + b[False]); put("q1029", "coal_boilers_with_mercury", b[True]); put("q1029", "coal_boilers_without_mercury", b[False])
    put("q1029", "share_with_pct", 100 * b[True] / (b[True] + b[False])); put("q1029", "plants_with", len(pl[True]))
    e = collections.Counter()
    for r in rows("eia860_emission_controls"):
        if r["x_status"] == "OP" and r["x_mercury_control_id"]:
            e[r["x_equipment_type"]] += 1
    put("q1029", "mercury_equipment_operating", sum(e.values()))
    for k, v in sorted(e.items()):
        put("q1029", f"equipment_{k}", v)


def q1030():
    st = {}; mw = {}
    for r in rows("epa_lmop_landfill_projects"):
        pid = r["entity_id"].split(":")[2] if r["entity_id"].count(":") >= 2 else ""
        d = r["project_start_date"]
        if pid and d and pid not in st:
            st[pid] = d[:4]; mw[pid] = float(r["capacity_mw"] or 0)
    c = collections.Counter(st.values()); m = collections.Counter()
    for k, y in st.items():
        m[y] += mw[k]
    yy = sorted(y for y in c if y.isdigit())
    put("q1030", "projects_dated", len(st)); put("q1030", "newest_year", yy[-1]); put("q1030", "first_year", yy[0])
    for y in yy:
        if y >= "2000":
            put("q1030", f"started_{y}", c[y]); put("q1030", f"mw_{y}", m[y])
    put("q1030", "most_year", max(yy, key=lambda y: (c[y], y))); put("q1030", "most_count", max(c[y] for y in yy))
    put("q1030", "held_2025", c.get("2025", 0))


def q1031():
    cap = collections.Counter(); n = collections.Counter(); kb = collections.Counter()
    for r in rows("eia_biofuel_plants"):
        # EIA prints "(s)" for a capacity under half a unit; the million gallons a year are used, and a plant without a number is counted, not summed
        k = (r["x_year"], r["x_fuel"]); n[k] += 1
        try:
            cap[k] += float(r["x_capacity_mmgal_per_year"])
        except ValueError:
            kb[k] += 1
    for (y, f_), v in sorted(cap.items()):
        put("q1031", f"{f_}_mmgal_{y}", v); put("q1031", f"{f_}_plants_{y}", n[(y, f_)]); put("q1031", f"{f_}_plants_unnumbered_{y}", kb[(y, f_)])
    t6 = sum(v for (y, f_), v in cap.items() if y == "2026")
    put("q1031", "renewable_share_2026_pct", 100 * cap[("2026", "renewable_diesel_and_other")] / t6)
    put("q1031", "renewable_change_pct", pct(cap[("2026", "renewable_diesel_and_other")], cap[("2025", "renewable_diesel_and_other")]))
    put("q1031", "renewable_per_plant_2026", cap[("2026", "renewable_diesel_and_other")] / n[("2026", "renewable_diesel_and_other")])
    put("q1031", "ethanol_per_plant_2026", cap[("2026", "ethanol")] / n[("2026", "ethanol")])


def q1032():
    rem = collections.Counter(); ins = collections.Counter(); standing = 0; n = 0
    for r in rows("boem_offshore_platforms"):
        n += 1
        if r["x_removal_date"]:
            rem[r["x_removal_date"][:4]] += 1
        else:
            standing += 1
        if r["x_install_date"]:
            ins[r["x_install_date"][:4]] += 1
    put("q1032", "structures", n); put("q1032", "standing", standing)
    yy = sorted(rem)
    for y in yy:
        if y >= "2000":
            put("q1032", f"removed_{y}", rem[y])
    R = {y: rem[y] for y in yy if y <= "2025"}
    put("q1032", "first_removal_year", yy[0]); put("q1032", "rank_2025", ranks(R, "2025")[0]); put("q1032", "max_year", ranks(R, "2025")[1]); put("q1032", "max_removed", max(R.values()))
    put("q1032", "removed_2026_to_vintage", rem.get("2026", 0)); put("q1032", "installed_2025", ins.get("2025", 0))
    put("q1032", "removed_2016_2025", sum(rem[str(y)] for y in range(2016, 2026)))


# ---------------- BB3. Fuels at home
def q1033():
    m = {}; a = {}
    for r in rows("eia_gas_storage_type_monthly"):
        if r["ts_utc"][5:7] == "07" and r["value"]:
            if r["variable"] == "salt_working_gas":
                m[r["ts_utc"][:4]] = float(r["value"])
            elif r["variable"] == "all_working_gas":
                a[r["ts_utc"][:4]] = float(r["value"])
    series_years("q1033", m, "mmcf")
    put("q1033", "rank_2026", ranks(m, "2026")[0]); put("q1033", "max_year", ranks(m, "2026")[1]); put("q1033", "change_pct", pct(m["2026"], m["2025"]))
    for y in sorted(m):
        if y in a:
            put("q1033", f"share_pct_{y}", 100 * m[y] / a[y])


def q1034():
    m = {}
    for r in rows("gas_balance_weekly"):
        if r["variable"] == "power_burn" and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    s = {}
    for y in sorted({k[:4] for k in m}):
        if f"{y}-06" in m and f"{y}-07" in m:
            s[y] = m[f"{y}-06"] + m[f"{y}-07"]
    series_years("q1034", s, "mmcf_jun_jul")
    put("q1034", "last_month", max(m)); put("q1034", "rank_2026", ranks(s, "2026")[0]); put("q1034", "max_year", ranks(s, "2026")[1]); put("q1034", "change_pct", pct(s["2026"], s["2025"]))
    put("q1034", "bcf_d_2026", s["2026"] / 61 / 1e3); put("q1034", "jul_2026_mmcf", m["2026-07"])
    J = {y: m[f"{y}-07"] for y in s}; put("q1034", "jul_rank_2026", ranks(J, "2026")[0]); put("q1034", "jul_max_year", ranks(J, "2026")[1])
    # every month held: July 2026's rank, and the month before it with the most
    put("q1034", "months_held", len(m)); put("q1034", "first_month", min(m)); put("q1034", "jul_2026_rank_all_months", ranks(m, "2026-07")[0])
    o = sorted((k for k in m if k != "2026-07"), key=lambda k: (-m[k], k)); put("q1034", "next_month", o[0]); put("q1034", "next_month_mmcf", m[o[0]])
    put("q1034", "jul_2026_vs_next_pct", pct(m["2026-07"], m[o[0]])); put("q1034", "jul_2026_bcf_d", m["2026-07"] / 31 / 1e3); put("q1034", "jul_2025_mmcf", m["2025-07"])
    put("q1034", "jul_2026_vs_2025_pct", pct(m["2026-07"], m["2025-07"])); put("q1034", "jul_2001_mmcf", m["2001-07"]); put("q1034", "jul_2026_vs_2001_pct", pct(m["2026-07"], m["2001-07"]))


def q1035():
    put("q1035", "refused", "eia_crude_first_purchase_prices holds four states and one blend, not every state, and no price for the country")
    nm = {"eia:F002038__3": "North Dakota", "eia:F003048__3": "Texas", "eia:F003022__3": "Louisiana", "eia:F003035__3": "New Mexico", "eia:F003075793": "Mars Blend"}
    m = collections.defaultdict(dict)
    for r in rows("eia_crude_first_purchase_prices"):
        if r["value"]:
            m[r["entity"]][r["ts_utc"][:7]] = float(r["value"])
    for e in sorted(m):
        put("q1035", f"{nm[e]}_last_month", max(m[e]))
        z = {y: v / 9 for y, v in ytd(m[e], 9).items()}
        if "2026" in z:
            put("q1035", f"{nm[e]}_usd_2026", z["2026"]); put("q1035", f"{nm[e]}_usd_2025", z["2025"]); put("q1035", f"{nm[e]}_change_pct", pct(z["2026"], z["2025"]))
    st = ["North Dakota", "Texas", "Louisiana", "New Mexico"]
    lo = min(st, key=lambda k: (R2["q1035"][f"{k}_usd_2026"], k)); hi = max(st, key=lambda k: (R2["q1035"][f"{k}_usd_2026"], k))
    put("q1035", "cheapest_state_2026", lo); put("q1035", "dearest_state_2026", hi); put("q1035", "gap_usd_2026", R2["q1035"][f"{hi}_usd_2026"] - R2["q1035"][f"{lo}_usd_2026"])
    put("q1035", "cheapest_below_mars_usd_2026", R2["q1035"]["Mars Blend_usd_2026"] - R2["q1035"][f"{lo}_usd_2026"])


# ---------------- BB4. Abroad
def eu_series(q, table, siec, flow, key):
    m = {}
    for r in rows(table):
        if r["x_geo_code"] == "EU27_2020" and r["x_siec"] == siec and r["variable"] == flow and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    last = max(m); mm = int(last[5:7]); s = ytd(m, mm)
    put(q, "last_month", last); series_years(q, s, key)
    put(q, "rank_2026", ranks(s, "2026")[0]); put(q, "max_year", ranks(s, "2026")[1]); put(q, "min_year", ranks(s, "2026", high=False)[1])
    put(q, "change_pct", pct(s["2026"], s["2025"]))
    return s


def q1036():
    m = collections.defaultdict(dict)
    for r in rows("eurostat_solid_fuels_monthly"):
        if r["variable"] == "flow:GID_CAL" and r["x_siec"] in ("C0100", "C0200") and r["value"] and r["x_geo_code"] in EU27 + ("EU27_2020",):
            m[(r["x_geo_code"], r["x_siec"])][r["ts_utc"][:7]] = float(r["value"])
    for siec, tag in (("C0100", "hard"), ("C0200", "brown")):
        z = {}
        for (g, s_), v in m.items():
            if s_ == siec and g != "EU27_2020":
                t = ytd(v, 7)
                if "2025" in t and "2026" in t:
                    z[g] = t
        ch = {g: z[g]["2026"] - z[g]["2025"] for g in z}
        t_ = max(ch, key=lambda g: (ch[g], g)); l_ = min(ch, key=lambda g: (ch[g], g))
        put("q1036", f"{tag}_countries", len(z)); put("q1036", f"{tag}_top_add", t_); put("q1036", f"{tag}_top_add_t", ch[t_]); put("q1036", f"{tag}_top_add_pct", pct(z[t_]["2026"], z[t_]["2025"]))
        put("q1036", f"{tag}_top_fall", l_); put("q1036", f"{tag}_top_fall_t", ch[l_]); put("q1036", f"{tag}_countries_up", sum(1 for g in ch if ch[g] > 0))
        for g in sorted(z):
            put("q1036", f"{tag}_{g}_t_2025", z[g]["2025"]); put("q1036", f"{tag}_{g}_t_2026", z[g]["2026"])
        e = ytd(m[("EU27_2020", siec)], 6)
        put("q1036", f"{tag}_eu27_jan_jun_t_2026", e["2026"]); put("q1036", f"{tag}_eu27_jan_jun_change_pct", pct(e["2026"], e["2025"]))


def q1037():
    eu_series("q1037", "eurostat_oil_monthly", "O4661XR5230B", "flow:GID_OBS", "jet_t")


def q1038():
    eu_series("q1038", "eurostat_oil_monthly", "O4671XR5220B", "flow:GID_OBS", "diesel_t")


def q1039():
    m = {}
    for r in rows("bcrp_peru_hydrocarbons_monthly"):
        if r["entity"] == "bcrp_pe:natural_gas" and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    s = ytd(m, 8)
    series_years("q1039", s, "mmcf")
    put("q1039", "rank_2026", ranks(s, "2026")[0]); put("q1039", "max_year", ranks(s, "2026")[1]); put("q1039", "change_pct", pct(s["2026"], s["2025"]))
    put("q1039", "bcf_d_2026", s["2026"] / 243 / 1e3)


def q1040():
    cap = collections.Counter(); n = collections.Counter(); dd = set()
    for r in rows("aneel_siga_plants"):
        if r["x_phase"] == "Operação":
            v = float(r["x_capacity_operating_mw"] or r["capacity_mw"] or 0); cap[r["x_fuel_origin"]] += v; n[r["x_fuel_origin"]] += 1; dd.add(r["x_dataset_date"][:10])
    tot = sum(cap.values()); put("q1040", "total_mw", tot); put("q1040", "dataset_dates", ",".join(sorted(dd)))
    for k in sorted(cap):
        put("q1040", f"{k}_mw", cap[k]); put("q1040", f"{k}_plants", n[k]); put("q1040", f"{k}_share_pct", 100 * cap[k] / tot)
    t_ = max(cap, key=lambda k: (cap[k], k)); put("q1040", "top_source", t_)


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1021, 1041)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBB.json")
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
    open(os.path.join(HERE, "count_check_bb.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
