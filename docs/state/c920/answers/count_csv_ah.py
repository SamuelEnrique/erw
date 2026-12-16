"""Chain 920, Part AH, route 2: the headline figures of q621 to q640 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAH.json).

Written from questions_ah.md and the tables' shapes and parts (runs/c920/shapes_ah1.txt, shapes_ah2.txt, shapes_ah_big.txt,
parts_ah_a.out to parts_ah_j.out, read after the questions were committed) before route 1's code (runs/c920/body_ah.py) was written,
as rounds Y19 to Y31 asked: each figure is defined on its own; every series is matched to the header's own name for it; no total row
is summed with its parts; a superlative is taken over the whole table; part of a year is set only against the same part of other
years; the first year held is named as such; a stock is not set beside a flow. Every part column of a table was listed whole before
a figure was defined, and the parts each figure leaves out are named beside it. Since round Y29: the months each year holds were
listed before a span of years was compared. Since round Y30: where a share falls while its parts grow, both are counted. Since round
Y31: a ranking across places is also counted under the measure a professional would use (q629: the share of each grid's signed
megawatts that carry a year).
Usage: python count_csv_ah.py   Writes count_check_ah.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, datetime, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
EU27 = "AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def main():
    # q621: each plant's longest run of consecutive days in 2026 (to the newest day held) on which its outage equals its capacity
    # (within 0.5 MW). Palisades is named with its history in the table (held to May 2022, absent 2023 and 2024, back from
    # 9 September 2025); the longest run of any other plant is counted beside it.
    cap = {}; out = collections.defaultdict(dict); nm = {}; held = collections.defaultdict(set); last = ""
    for r in rows("eia_nuclear_outages_facility_daily"):
        y = r["ts_utc"][:4]
        if r["variable"] == "outage":
            held[r["entity"]].add(y)
        if y != "2026":
            continue
        d = r["ts_utc"][:10]; last = max(last, d); nm[r["entity"]] = r["node"]
        if r["variable"] == "capacity":
            cap[(r["entity"], d)] = float(r["value"])
        elif r["variable"] == "outage":
            out[r["entity"]][d] = float(r["value"])
    runs = {}
    for e, dd in out.items():
        best = cur = 0; prev = None; start = None; span = None
        for d in sorted(dd):
            if cap.get((e, d)) is not None and dd[d] >= cap[(e, d)] - 0.5:
                dt = datetime.date.fromisoformat(d)
                if prev is not None and (dt - prev).days == 1:
                    cur += 1
                else:
                    cur = 1; start = d
                if cur > best:
                    best = cur; span = (start, d)
                prev = dt
            else:
                prev = None; cur = 0
        runs[e] = (best, span)
    top = max(runs, key=lambda e: runs[e][0])
    put("q621", "newest_day", last); put("q621", "plants_2026", len(out))
    put("q621", "longest_plant", nm[top]); put("q621", "longest_days", runs[top][0])
    put("q621", "longest_from", runs[top][1][0]); put("q621", "longest_to", runs[top][1][1])
    put("q621", "longest_plant_capacity_mw", cap[(top, last)])
    put("q621", "longest_plant_years_held", " ".join(sorted(held[top])))
    second = max((e for e in runs if e != top), key=lambda e: runs[e][0])
    put("q621", "second_plant", nm[second]); put("q621", "second_days", runs[second][0])
    put("q621", "second_from", runs[second][1][0]); put("q621", "second_to", runs[second][1][1])
    put("q621", "second_capacity_mw", cap[(second, runs[second][1][1])])

    # q622: US refinery net production of distillate fuel oil (MDIRPUS2) against finished motor gasoline (MGFRPUS2), kbbl a day.
    # Winter: December 2025 to February 2026, the newest winter held; summer: June to August 2025. The highest month of the ratio
    # and of distillate over every month held (2005-01 to 2026-07).
    rp = collections.defaultdict(dict)
    for r in rows("eia_refinery_production_monthly"):
        if r["variable"] == "net_production_per_day" and r["entity"] in ("eia_refinery_production:MDIRPUS2", "eia_refinery_production:MGFRPUS2"):
            rp[r["ts_utc"][:7]][r["entity"][-8:]] = float(r["value"])
    def ratio(ms):
        return sum(rp[m]["MDIRPUS2"] for m in ms) / sum(rp[m]["MGFRPUS2"] for m in ms)
    put("q622", "winter_ratio", ratio(["2025-12", "2026-01", "2026-02"]))
    put("q622", "summer_ratio", ratio(["2025-06", "2025-07", "2025-08"]))
    put("q622", "winter_distillate_kbd", sum(rp[m]["MDIRPUS2"] for m in ["2025-12", "2026-01", "2026-02"]) / 3)
    put("q622", "summer_distillate_kbd", sum(rp[m]["MDIRPUS2"] for m in ["2025-06", "2025-07", "2025-08"]) / 3)
    both = [m for m in rp if len(rp[m]) == 2]
    mr = max(both, key=lambda m: rp[m]["MDIRPUS2"] / rp[m]["MGFRPUS2"])
    put("q622", "max_ratio_month", mr); put("q622", "max_ratio", rp[mr]["MDIRPUS2"] / rp[mr]["MGFRPUS2"])
    md = max((m for m in rp if "MDIRPUS2" in rp[m]), key=lambda m: rp[m]["MDIRPUS2"])
    put("q622", "max_distillate_month", md); put("q622", "max_distillate_kbd", rp[md]["MDIRPUS2"])
    put("q622", "first_month", min(rp)); put("q622", "last_month", max(rp))

    # q623 (refused as asked: the plant table of EIA-860 holds no year a plant began operating). What is held: the plants of 2025
    # and the state with the most.
    pc = collections.Counter(r["x_state"] for r in rows("eia860_plants_annual"))
    put("q623", "plants_2025", sum(pc.values())); put("q623", "most_plants_state", pc.most_common(1)[0][0])
    put("q623", "most_plants_n", pc.most_common(1)[0][1])

    # q624: SEDS total energy consumed by the industrial sector (TEICB), TBtu, 2024 (the newest year), by state; the nation's row
    # is not a state. Natural gas consumed by industry is not in the table (only its expenditures, NGICV): the share of each top
    # state's industrial energy spending that goes to natural gas (NGICV over TEICV), 2024, is given instead.
    sd = {}
    for r in rows("eia_seds_industrial_annual"):
        if r["ts_utc"][:4] in ("2014", "2024") and r["x_series"] in ("TEICB", "NGICV", "TEICV"):
            sd[(r["x_series"], r["geo"], r["ts_utc"][:4])] = float(r["value"])
    st = {g: v for (s, g, y), v in sd.items() if s == "TEICB" and y == "2024" and g != "US"}
    tx = max(st, key=st.get)
    put("q624", "top_state", tx); put("q624", "top_tbtu_2024", st[tx]); put("q624", "us_tbtu_2024", sd[("TEICB", "US", "2024")])
    put("q624", "top_share_of_us_pct", 100 * st[tx] / sd[("TEICB", "US", "2024")])
    put("q624", "top_tbtu_2014", sd[("TEICB", tx, "2014")])
    sec = sorted(st, key=st.get)[-2]
    put("q624", "second_state", sec); put("q624", "second_tbtu_2024", st[sec])
    put("q624", "top_gas_spend_share_pct_2024", 100 * sd[("NGICV", tx, "2024")] / sd[("TEICV", tx, "2024")])
    put("q624", "us_gas_spend_share_pct_2024", 100 * sd[("NGICV", "US", "2024")] / sd[("TEICV", "US", "2024")])

    # q625: AEO2026 purchased electricity of every industry, TBtu, 2025 and 2050, summed over the 23 rows that do not overlap
    # (bulk chemicals' heat and power row, not its hydrogen part; refining's total row, not its refinery-only part; mining with and
    # without oil shale). AEO2026 names no Reference case: the Counterfactual Baseline case (cb2026) is counted, and the lowest
    # and highest 2050 sums over the 11 cases beside it.
    keep_ = {
        "Aluminum Industry : Energy Use : Purchased Electricity", "Bulk Chemical : Energy Use : Heat and Power : Purchased Electricity",
        "Cement Industry : Energy Use : Purchased Electricity", "Food Industry : Energy Use : Purchased Electricity",
        "Glass Industry : Energy Use : Purchased Electricity", "Iron and Steel : Energy Use : Purchased Electricity",
        "Metal-based Durables : Computers : Use : Purchased Electricity",
        "Metal-based Durables : Electrical Equipment : Use : Purchased Electricity",
        "Metal-based Durables : Fabricated Metal Products : Use : Purchased Electricity",
        "Metal-based Durables : Machinery : Use : Purchased Electricity",
        "Metal-based Durables : Transportation Equipment : Use : Purchased Electricity",
        "Nonmanufacturing : Energy Use : Agriculture : Purchased Electricity",
        "Nonmanufacturing : Energy Use : Construction : Purchased Electricity",
        "Nonmanufacturing : Energy Use : Mining : Purchased Electricity excluding Oil Shale",
        "Nonmanufacturing : Energy Use : Mining : Purchased Electricity for Oil Shale",
        "Other Manufacturing : Light Chemicals : Use : Purchased Electricity",
        "Other Manufacturing : Miscellaneous Finished Goods : Use : Purchased Electricity",
        "Other Manufacturing : Other Non-Metallic Minerals : Use : Purchased Electricity",
        "Other Manufacturing : Other Primary Metals : Use : Purchased Electricity",
        "Other Manufacturing : Plastics : Use : Purchased Electricity",
        "Other Manufacturing : Wood Products : Use : Purchased Electricity", "Paper Industry : Energy Use : Purchased Electricity",
        "Refining Industry : Total Energy Use : Purchased Electricity"}
    ae = collections.defaultdict(float); rowsn = collections.Counter(); by = collections.defaultdict(float)
    for r in rows("eia_aeo_industrial"):
        if r["node"] in keep_ and r["ts_utc"][:4] in ("2025", "2050"):
            ae[(r["x_scenario"], r["ts_utc"][:4])] += float(r["value"]); rowsn[(r["x_scenario"], r["ts_utc"][:4])] += 1
            if r["x_scenario"] == "cb2026":
                by[(r["node"], r["ts_utc"][:4])] += float(r["value"])
    put("q625", "rows_summed", rowsn[("cb2026", "2025")])
    put("q625", "cb_2025_tbtu", ae[("cb2026", "2025")]); put("q625", "cb_2050_tbtu", ae[("cb2026", "2050")])
    put("q625", "cb_pct_2050_on_2025", 100 * (ae[("cb2026", "2050")] / ae[("cb2026", "2025")] - 1))
    c50 = {s: v for (s, y), v in ae.items() if y == "2050"}
    put("q625", "low_case", min(c50, key=c50.get)); put("q625", "low_2050_tbtu", min(c50.values()))
    put("q625", "high_case", max(c50, key=c50.get)); put("q625", "high_2050_tbtu", max(c50.values()))
    gr = {n: by[(n, "2050")] - by[(n, "2025")] for n in keep_}
    g1 = max(gr, key=gr.get)
    put("q625", "most_growth_row", g1); put("q625", "most_growth_tbtu", gr[g1])

    # q626: BPA's net interchange (positive an export), the mean MW over each month's hours. November 2026 is not held (the table
    # ends 23 October 2026): the newest whole month, September, against each September held, with October 2026's part beside it.
    bp = collections.defaultdict(list); bh = collections.defaultdict(list); lastb = ""
    for r in rows("bpa_ba_hourly"):
        lastb = max(lastb, r["ts_utc"][:10])
        if r["variable"] == "net_interchange":
            bp[r["ts_utc"][:7]].append(float(r["value"]))
        elif r["variable"] == "hydro_generation":
            bh[r["ts_utc"][:7]].append(float(r["value"]))
    mean = lambda v: sum(v) / len(v)
    put("q626", "newest_day", lastb)
    for y in ("2020", "2021", "2022", "2023", "2024", "2025", "2026"):
        put("q626", f"sep_{y}_mw", mean(bp[f"{y}-09"]))
    put("q626", "sep_pct_2026_on_2025", 100 * (mean(bp["2026-09"]) / mean(bp["2025-09"]) - 1))
    put("q626", "sep_hydro_2026_mw", mean(bh["2026-09"])); put("q626", "sep_hydro_2025_mw", mean(bh["2025-09"]))
    put("q626", "sep_lowest_year", min(("2020", "2021", "2022", "2023", "2024", "2025", "2026"), key=lambda y: mean(bp[f"{y}-09"])))
    put("q626", "oct_2026_hours", len(bp["2026-10"])); put("q626", "oct_2026_mw", mean(bp["2026-10"]))

    # q627: CAISO solar curtailment by local hour (curtailed_solar_mwh_hHH), summed over each year's months; 2026 holds January to
    # November. The hour with the most, its share of the year's solar curtailment; 2026 against the same eleven months of 2025.
    ch = collections.defaultdict(float); tot = collections.defaultdict(float); mo = collections.defaultdict(set)
    for r in rows("caiso_curtailment_profile"):
        v = r["variable"]; y = r["ts_utc"][:4]
        if v.startswith("curtailed_solar_mwh_h"):
            ch[(y, v[-3:])] += float(r["value"])
        elif v == "curtailed_solar_mwh":
            tot[y] += float(r["value"]); mo[y].add(r["ts_utc"][5:7])
            if y == "2025" and r["ts_utc"][5:7] != "12":
                tot["2025_jan_nov"] += float(r["value"])
    for y in ("2019", "2026"):
        hs = {h: v for (yy, h), v in ch.items() if yy == y}
        top_ = max(hs, key=hs.get)
        put("q627", f"top_hour_{y}", top_); put("q627", f"top_hour_share_pct_{y}", 100 * hs[top_] / sum(hs.values()))
    put("q627", "months_2026", len(mo["2026"]))
    put("q627", "solar_mwh_2026", tot["2026"]); put("q627", "solar_mwh_2025_jan_nov", tot["2025_jan_nov"])
    put("q627", "solar_mwh_2025", tot["2025"])
    put("q627", "pct_2026_on_2025_jan_nov", 100 * (tot["2026"] / tot["2025_jan_nov"] - 1))
    put("q627", "h14_h15_share_pct_2026", 100 * (ch[("2026", "h14")] + ch[("2026", "h15")]) / sum(v for (yy, h), v in ch.items() if yy == "2026"))

    # q628 (refused as asked: the table holds petroleum products at refineries, bulk terminals and gas plants, not crude oil).
    # What is held: distillate fuel oil (EPD0) by state, the newest month (July 2026), and December 2025.
    ps = collections.defaultdict(dict)
    for r in rows("eia_petroleum_stocks_state_monthly"):
        if r["x_product"] == "EPD0" and r["ts_utc"][:7] in ("2025-12", "2026-07"):
            ps[r["ts_utc"][:7]][r["x_area"]] = float(r["value"])
    for m in ("2025-12", "2026-07"):
        sts = {a: v for a, v in ps[m].items() if a.startswith("S") and len(a) == 3}
        t_ = max(sts, key=sts.get)
        put("q628", f"top_state_{m}", t_); put("q628", f"top_kbbl_{m}", sts[t_]); put("q628", f"us_kbbl_{m}", ps[m]["NUS"])
        put("q628", f"top_share_pct_{m}", 100 * sts[t_] / ps[m]["NUS"])

    # q629: interconnection agreements signed in 2025, by grid (mw_signed_in_year); the seven ISOs and the two regions, not the US
    # row. Beside it, each grid's share of all its signed megawatts that carry a year (PJM's and NYISO's carry few).
    ia = {}
    for r in rows("interconnection_agreements_by_grid"):
        ia[(r["entity"].split(":", 1)[1], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    grids = sorted({g for (g, v, y) in ia if ":" not in g and g != "us"})
    s25 = {g: ia.get((g, "mw_signed_in_year", "2025"), 0.0) for g in grids}
    g_ = max(s25, key=s25.get)
    put("q629", "top_grid", g_); put("q629", "top_mw_2025", s25[g_]); put("q629", "top_projects_2025", ia[(g_, "projects_signed_in_year", "2025")])
    put("q629", "us_mw_2025", ia[("us", "mw_signed_in_year", "2025")]); put("q629", "top_share_us_pct", 100 * s25[g_] / ia[("us", "mw_signed_in_year", "2025")])
    put("q629", "top_mw_2024", ia[(g_, "mw_signed_in_year", "2024")])
    put("q629", "caiso_mw_2025", s25["caiso"]); put("q629", "miso_mw_2025", s25["miso"])
    for g in ("ercot", "pjm", "nyiso"):
        dated = sum(v for (gg, vv, y), v in ia.items() if gg == g and vv == "mw_signed_in_year")
        put("q629", f"{g}_dated_share_pct", 100 * dated / ia[(g, "mw_signed", "2025")])
    put("q629", "pjm_last_year_dated", max(y for (gg, vv, y) in ia if gg == "pjm" and vv == "mw_signed_in_year"))

    # q630 (refused as asked: the table holds natural gas pipelines' capacity at state borders, not power plants). What is held:
    # the pipeline capacity entering each state from another state or abroad, 2025, bcf a day; the state with the most.
    sc = collections.Counter()
    for r in rows("eia_state_to_state_capacity"):
        if r["ts_utc"][:4] == "2025" and r["x_state_to"] != r["x_state_from"]:
            sc[r["x_state_to"]] += float(r["value"])
    put("q630", "top_state_in", sc.most_common(1)[0][0]); put("q630", "top_bcfd_in", sc.most_common(1)[0][1])

    # q631: Great Britain's domestic electricity a domestic meter, 2024 (the newest year), by region: the nine English regions,
    # Wales and Scotland (its row with the unallocated consumption, as DESNZ gives it from 2015). Great Britain 2024 against 2005
    # (from 2015 its row includes the unallocated consumption, as DESNZ gives it).
    gb = {}
    for r in rows("desnz_gb_regional_consumption_annual"):
        if r["entity"].endswith(("consumption_domestic", "meters_domestic")):
            a, it = r["entity"].split(":")[1:3]
            gb[(a, it, r["ts_utc"][:4])] = float(r["value"])
    regs = ["east_midlands", "east_of_england", "london", "north_east", "north_west", "south_east", "south_west", "west_midlands",
            "yorkshire_humber", "wales", "scotland_inc_unallocated"]
    per = {a: 1000 * gb[(a, "consumption_domestic", "2024")] / gb[(a, "meters_domestic", "2024")] for a in regs}
    hi = max(per, key=per.get); lo = min(per, key=per.get)
    put("q631", "highest_region", hi); put("q631", "highest_kwh", per[hi]); put("q631", "lowest_region", lo); put("q631", "lowest_kwh", per[lo])
    put("q631", "scotland_kwh", per["scotland_inc_unallocated"]); put("q631", "london_kwh", per["london"])
    g24 = 1000 * gb[("great_britain_inc_unallocated", "consumption_domestic", "2024")] / gb[("great_britain_inc_unallocated", "meters_domestic", "2024")]
    g05 = 1000 * gb[("great_britain", "consumption_domestic", "2005")] / gb[("great_britain", "meters_domestic", "2005")]
    put("q631", "gb_kwh_2024", g24); put("q631", "gb_kwh_2005", g05); put("q631", "gb_pct_2024_on_2005", 100 * (g24 / g05 - 1))
    put("q631", "gb_meters_2024", gb[("great_britain_inc_unallocated", "meters_domestic", "2024")])

    # q632: the UK's installed capacity (not de-rated) connected to distribution networks, as a share of all, 2025 and 2011 (the
    # first year held); distribution's solar; the transmission total.
    cn = {}
    for r in rows("desnz_uk_capacity_by_connection_annual"):
        cn[(r["entity"], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2011", "2025"):
        put("q632", f"dist_mw_{y}", cn[("desnz_conn:uk:distribution:total", y)]); put("q632", f"all_mw_{y}", cn[("desnz_conn:uk:all:total", y)])
        put("q632", f"trans_mw_{y}", cn[("desnz_conn:uk:transmission:total", y)])
        put("q632", f"dist_share_pct_{y}", 100 * cn[("desnz_conn:uk:distribution:total", y)] / cn[("desnz_conn:uk:all:total", y)])
    put("q632", "dist_solar_mw_2025", cn[("desnz_conn:uk:distribution:solar", "2025")])
    put("q632", "dist_solar_share_pct_2025", 100 * cn[("desnz_conn:uk:distribution:solar", "2025")] / cn[("desnz_conn:uk:distribution:total", "2025")])

    # q633 (the share of all UK electricity is not in the table, which holds renewables only): renewable generation (DESNZ's total
    # row), the newest quarter (April to June 2026) against April to June 2025; the highest quarter held.
    rq = {}
    for r in rows("desnz_uk_renewables_quarterly"):
        if r["entity"] == "desnz_et61:total" and r["variable"] == "generated":
            rq[r["ts_utc"][:7]] = float(r["value"])
    put("q633", "newest_quarter", max(rq)); put("q633", "q2_2026_mwh", rq["2026-04"]); put("q633", "q2_2025_mwh", rq["2025-04"])
    put("q633", "pct_q2_2026_on_2025", 100 * (rq["2026-04"] / rq["2025-04"] - 1))
    mq = max(rq, key=rq.get); put("q633", "max_quarter", mq); put("q633", "max_quarter_mwh", rq[mq])

    # q634 (refused as asked: the table holds each consumption band's share of non-household consumption, not prices). What is held:
    # Germany's share used by the largest band (150,000 MWh a year and over), 2025 against 2021.
    nb = {}
    for r in rows("eurostat_nonhousehold_bands_annual"):
        nb[(r["entity"], r["ts_utc"][:4])] = float(r["value"])
    put("q634", "de_ge150000_2025", nb[("eurostat_nonhh_bands:DE:MWH_GE150000", "2025")])
    put("q634", "de_ge150000_2021", nb[("eurostat_nonhh_bands:DE:MWH_GE150000", "2021")])

    # q635 (the table holds fossil fuels' share of gross available energy, all energy, not electricity): the 27 members, 2024 (the
    # newest year); the highest and the lowest; the EU.
    fs = {}
    for r in rows("eurostat_fossil_share_annual"):
        if r["ts_utc"][:4] == "2024":
            fs[r["x_geo_code"]] = float(r["value"])
    eu = {k: fs[k] for k in EU27}
    put("q635", "members_held", len(eu))
    h_ = max(eu, key=eu.get); l_ = min(eu, key=eu.get)
    put("q635", "highest", h_); put("q635", "highest_pct", eu[h_]); put("q635", "lowest", l_); put("q635", "lowest_pct", eu[l_])
    put("q635", "eu27_pct", fs["EU27_2020"]); put("q635", "pl_pct", fs["PL"])

    # q636 (refused as asked: the table holds Austria, Switzerland and Czechia, not Poland). What is held: Czechia's coal (lignite
    # and hard coal) as a share of its public net production (every production type, pumped storage's consumption left out), 2025
    # against 2023, the first whole year held.
    cz = collections.defaultdict(float)
    for r in rows("energy_charts_central_europe"):
        if r["geo"] == "CZ" and r["variable"] == "public_net_power" and r["ts_utc"][:4] in ("2023", "2025"):
            t = r["entity"].split(":")[2]
            if t != "hydro_pumped_storage_consumption":
                cz[(r["ts_utc"][:4], "all")] += float(r["value"])
                if t in ("fossil_brown_coal_lignite", "fossil_hard_coal"):
                    cz[(r["ts_utc"][:4], "coal")] += float(r["value"])
                if t == "nuclear":
                    cz[(r["ts_utc"][:4], "nuclear")] += float(r["value"])
    for y in ("2023", "2025"):
        put("q636", f"cz_coal_share_pct_{y}", 100 * cz[(y, "coal")] / cz[(y, "all")])
        put("q636", f"cz_coal_twh_{y}", cz[(y, "coal")] / 1e6); put("q636", f"cz_all_twh_{y}", cz[(y, "all")] / 1e6)
    put("q636", "cz_nuclear_share_pct_2025", 100 * cz[("2025", "nuclear")] / cz[("2025", "all")])

    # q637 (refused as asked: the census table holds dwellings by their yearly electricity use, not by how they are heated). What is
    # held: Spain's dwellings, the empty ones, and the median yearly use.
    es = {r["variable"]: float(r["value"]) for r in rows("ine_es_dwellings_electricity_2021") if r["entity"] == "ine_viv:es"}
    put("q637", "dwellings", es["dwellings_total"]); put("q637", "empty", es["dwellings_empty"])
    put("q637", "empty_pct", 100 * es["dwellings_empty"] / es["dwellings_total"]); put("q637", "median_mwh", es["median_annual_consumption"])

    # q638: Liechtenstein's own production as a share of its consumption, each year; 2025 (the newest), 2005, 1985 (the first
    # year held); the highest year.
    li = {}
    for r in rows("asli_liechtenstein_electricity_annual"):
        li[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    sh = {y: 100 * li[("generation", y)] / li[("consumption", y)] for (v, y) in li if v == "generation"}
    for y in ("1985", "2005", "2015", "2025"):
        put("q638", f"own_share_pct_{y}", sh[y])
    put("q638", "production_mwh_2025", li[("generation", "2025")]); put("q638", "consumption_mwh_2025", li[("consumption", "2025")])
    put("q638", "imports_share_pct_2025", 100 * li[("imports", "2025")] / li[("consumption", "2025")])
    put("q638", "highest_year", max(sh, key=sh.get)); put("q638", "highest_pct", max(sh.values()))
    put("q638", "production_mwh_2015", li[("generation", "2015")])

    # q639 (refused as asked: Curacao's table holds Aqualectra's production only, no split by source). What is held: production
    # 2024 against 2022, the first year held.
    cw = {r["ts_utc"][:4]: float(r["value"]) for r in rows("cbs_curacao_electricity_annual")}
    put("q639", "production_mwh_2024", cw["2024"]); put("q639", "production_mwh_2022", cw["2022"])
    put("q639", "pct_2024_on_2022", 100 * (cw["2024"] / cw["2022"] - 1))

    # q640: the Afobaka dam's generation (Staatsolie's figure, table 7.9) against EBS's net generation (table 7.8), 2023 (the newest
    # year), 2019 (the first) and the highest year. Two tables of the same publication: the dam's figure may not be net.
    sr = {}
    for r in rows("abs_suriname_electricity_annual"):
        sr[(r["entity"], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    shr = {y: 100 * sr[("abs_sr:staatsolie:afobaka_hydro", "generation", y)] / sr[("abs_sr:ebs", "net_generation", y)]
           for y in ("2019", "2020", "2021", "2022", "2023")}
    put("q640", "afobaka_mwh_2023", sr[("abs_sr:staatsolie:afobaka_hydro", "generation", "2023")])
    put("q640", "ebs_net_mwh_2023", sr[("abs_sr:ebs", "net_generation", "2023")])
    put("q640", "afobaka_share_pct_2023", shr["2023"]); put("q640", "afobaka_share_pct_2019", shr["2019"])
    put("q640", "highest_year", max(shr, key=shr.get)); put("q640", "highest_pct", max(shr.values()))
    put("q640", "thermal_mwh_2023", sr[("abs_sr:staatsolie:tout_lui_faut_thermal", "generation", "2023")])

    p = os.path.join(HERE, "answersAH.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            if isinstance(v, str):
                ok_ = e_ == v
            else:
                ok_ = e_ is not None and not isinstance(e_, str) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_ah.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
