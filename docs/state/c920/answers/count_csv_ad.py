"""Chain 920, Part AD, route 2: the headline figures of q541 to q560 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAD.json).

Written from questions_ad.md and the tables' shapes (runs/c920/shapes_ad1.txt to shapes_ad4.txt and the looks that followed,
runs/c920/explore_ad*.py, read after the questions were committed) before route 1's code (runs/c920/body_ad.py) was written,
as rounds Y19 to Y27 asked: each figure is defined on its own; every series is matched to the header's own name for it; no total
row is summed with its parts; a superlative is taken over the whole table; part of a year is set only against the same part of
other years; the first year held is named as such, and its months looked at (round Y27); a stock is not set beside a flow.
Usage: python count_csv_ad.py   Writes count_check_ad.txt beside it; exit 1 if any figure differs or is missing from route 1.
"""
import collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
EU_ = None


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def main():
    # q541: the state that sends the most gas to other states: EIA's net interstate receipts (MIN, <state>-Z0S, the state against all
    # others), most negative = the largest net sender; 2024 (the newest year) and 2014. Gross deliveries count gas passing through.
    net = {}
    for r in rows("eia_gas_interstate_annual"):
        e = r["entity"].split(":")
        if e[1] == "MIN" and e[2].startswith("S") and e[2].endswith("-Z0S") and r["ts_utc"][:4] in ("2024", "2014"):
            net[(e[2][1:3], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2024", "2014"):
        st = {s: v for (s, y_), v in net.items() if y_ == y}
        top = min(st, key=st.get)
        put("q541", f"top_sender_{y}", top); put("q541", f"top_net_sent_mmcf_{y}", -st[top])
        put("q541", f"pa_net_sent_mmcf_{y}", -st["PA"]); put("q541", f"tx_net_sent_mmcf_{y}", -st["TX"])
    print("q541", R2["q541"])

    # q542: refused as asked (transport is not in the table: industrial and commercial only). Held: the industrial and commercial
    # sectors' total energy consumption (TEICBUS, TECCBUS, TBtu), 2025 against 2019
    ic = collections.Counter(); n = collections.Counter()
    for r in rows("eia_sector_energy_consumption_monthly"):
        k = r["entity"].split(":")[1]
        if k in ("TEICBUS", "TECCBUS") and r["ts_utc"][:4] in ("2025", "2019"):
            ic[(k, r["ts_utc"][:4])] += float(r["value"]); n[(k, r["ts_utc"][:4])] += 1
    assert all(v == 12 for v in n.values()) and len(n) == 4
    for k, nm in (("TEICBUS", "industrial"), ("TECCBUS", "commercial")):
        put("q542", f"{nm}_tbtu_2025", ic[(k, "2025")]); put("q542", f"{nm}_tbtu_2019", ic[(k, "2019")])
        put("q542", f"{nm}_change_pct", 100 * (ic[(k, "2025")] / ic[(k, "2019")] - 1))

    # q543: the cost of gas delivered to power plants, the US, USD/MMBtu, December 2025 against December 2024 (and coal beside it)
    c = {}
    for r in rows("eia_power_plant_fuel_costs"):
        if r["entity"] in ("eia:plant_fuel_cost:US:NG", "eia:plant_fuel_cost:US:COW") and r["variable"] == "cost_per_mmbtu":
            c[(r["entity"][-2:], r["ts_utc"][:7])] = float(r["value"])
    for f_ in ("NG", "OW"):
        for m in ("2025-12", "2024-12"):
            put("q543", f"{f_.lower()}_usd_mmbtu_{m}", c[(f_, m)])
    put("q543", "ng_change_pct", 100 * (c[("NG", "2025-12")] / c[("NG", "2024-12")] - 1))
    put("q543", "ng_newest_month", float(max(m for f_, m in c if f_ == "NG").replace("-", "")))

    # q544: coal set to close by 2030 on EPA's NEEDS list (2025 reference case), corrected after round Y28 (16 December, 10:20 UTC): coal steam
    # units planned to close from 2026 to 2030, on any of three sheets: dropped_capacity with EPA's reason "Retired/Planned Retirement by
    # 06/2028" and a retirement year 2026 to 2028; retired_by_2028 with a year 2026 to 2028; active with a year 2026 to 2030. Against the
    # coal steam MW still running into 2026: all active, and those two sheets' units with a year 2026 or later. The first answer counted
    # only the retired_by_2028 sheet (2024 and 2025 included, units already closed) and the active sheet, and missed the dropped sheet.
    DROP = "Dropped - Retired/Planned Retirement by 06/2028"
    drop_p = 0.0; r28_p = 0.0; act_ret = 0.0; act_all = 0.0; r28_all = 0.0; drop_25 = 0.0
    for r in rows("epa_needs_units"):
        if r["x_plant_type"] != "Coal Steam" or r["capacity_mw"] == "":
            continue
        mw = float(r["capacity_mw"]); y = int(float(r["x_retirement_year"])) if r["x_retirement_year"] else None
        if r["x_needs_sheet"] == "retired_by_2028":
            r28_all += mw
            if y is not None and 2026 <= y <= 2030:
                r28_p += mw
        elif r["x_needs_sheet"] == "active":
            act_all += mw
            if y is not None and 2026 <= y <= 2030:
                act_ret += mw
        elif r["x_needs_sheet"] == "dropped_capacity" and r["x_drop_reason"] == DROP and y is not None:
            if 2026 <= y <= 2030:
                drop_p += mw
            elif y == 2025:
                drop_25 += mw
    put("q544", "coal_mw_retired_by_2028_sheet", r28_all); put("q544", "coal_mw_active", act_all); put("q544", "coal_mw_active_retiring_by_2030", act_ret)
    put("q544", "coal_mw_retired_sheet_2026_2030", r28_p); put("q544", "coal_mw_dropped_planned_2026_2030", drop_p); put("q544", "coal_mw_dropped_planned_2025", drop_25)
    put("q544", "coal_mw_closing_by_2030", drop_p + r28_p + act_ret); put("q544", "coal_mw_running_into_2026", act_all + r28_p + drop_p)
    put("q544", "share_closing_pct", 100 * (drop_p + r28_p + act_ret) / (act_all + r28_p + drop_p))

    # q545: plants whose primary fuel category is oil (eGRID2023, data year 2023): count, nameplate MW, net generation; the state with
    # the most of each, against all plants
    cnt = collections.Counter(); mw_ = collections.Counter(); gen = collections.Counter(); allgen = 0.0; allmw = 0.0
    for r in rows("egrid_power_plants"):
        g = float(r["net_generation_mwh"] or 0); m = float(r["capacity_mw"] or 0); allgen += g; allmw += m
        if r["primary_fuel_category"] == "OIL":
            cnt[r["state"]] += 1; mw_[r["state"]] += m; gen[r["state"]] += g
    put("q545", "oil_plants", float(sum(cnt.values()))); put("q545", "oil_mw", sum(mw_.values())); put("q545", "oil_gen_mwh", sum(gen.values()))
    put("q545", "oil_share_of_mw_pct", 100 * sum(mw_.values()) / allmw); put("q545", "oil_share_of_gen_pct", 100 * sum(gen.values()) / allgen)
    for k, d in (("count", cnt), ("mw", mw_)):
        t = max(d, key=d.get); put("q545", f"top_state_by_{k}", t); put("q545", f"top_state_{k}", float(d[t]))
    print("q545", sorted(mw_.items(), key=lambda kv: -kv[1])[:5], cnt.most_common(5))

    # q546: refused as asked (Destatis holds July 2026 only, plants for general supply, no wind or solar). Held: coal's share of
    # those plants' net generation in July 2026 (lignite and hard coal, Insgesamt rows), against their total
    de = {r["entity"]: float(r["value"]) for r in rows("destatis_de_electricity_monthly") if r["variable"] == "net_generation"}
    put("q546", "lignite_mwh", de["destatis:de:braunkohlen_insgesamt"]); put("q546", "hard_coal_mwh", de["destatis:de:steinkohlen_insgesamt"])
    put("q546", "total_mwh", de["destatis:de"]); put("q546", "coal_share_pct", 100 * (de["destatis:de:braunkohlen_insgesamt"] + de["destatis:de:steinkohlen_insgesamt"]) / de["destatis:de"])

    # q547: Italy's solar against its load, June to August 2026 and 2021, MWh (MW times the interval's hours: 1 to 2025, 0.25 in 2026)
    it = collections.Counter(); itn = collections.Counter()
    for r in rows("energy_charts_italy_power"):
        y, mo = r["ts_utc"][:4], int(r["ts_utc"][5:7])
        if y in ("2026", "2021") and 6 <= mo <= 8 and r["variable"] in ("solar", "load"):
            h = 0.25 if r["freq"] == "PT15M" else 1.0
            it[(r["variable"], y)] += float(r["value"]) * h; itn[(r["variable"], y)] += 1
    for y in ("2026", "2021"):
        put("q547", f"solar_mwh_jja_{y}", it[("solar", y)]); put("q547", f"load_mwh_jja_{y}", it[("load", y)])
        put("q547", f"solar_share_pct_jja_{y}", 100 * it[("solar", y)] / it[("load", y)])
    print("q547 intervals", dict(itn))

    # q548: Canada's finished motor gasoline supplied (StatCan's products supplied, Canada), m3, 2025 against 2019, and 2024
    g = collections.Counter(); gn = collections.Counter()
    for r in rows("statcan_petroleum_products_monthly"):
        if r["entity"] == "statcan_pp:ca:finished_motor_gasoline" and r["variable"] == "products_supplied":
            g[r["ts_utc"][:4]] += float(r["value"]); gn[r["ts_utc"][:4]] += 1
    assert gn["2025"] == 12 and gn["2019"] == 12
    for y in ("2025", "2024", "2019"):
        put("q548", f"gasoline_m3_{y}", g[y])
    put("q548", "change_25_19_pct", 100 * (g["2025"] / g["2019"] - 1))

    # q549: Austria's hydro (statat_mele:at:hydro) share of its net production, 2025: winter (January, February, December) against
    # summer (June to August), and the months most and least
    ah = {}; at = {}
    for r in rows("statat_austria_electricity_monthly"):
        if r["variable"] == "net_production" and r["ts_utc"][:4] == "2025":
            if r["entity"] == "statat_mele:at:hydro": ah[int(r["ts_utc"][5:7])] = float(r["value"])
            elif r["entity"] == "statat_mele:at": at[int(r["ts_utc"][5:7])] = float(r["value"])
    for nm, ms in (("winter", (1, 2, 12)), ("summer", (6, 7, 8))):
        put("q549", f"hydro_share_pct_{nm}", 100 * sum(ah[m] for m in ms) / sum(at[m] for m in ms))
    put("q549", "hydro_share_pct_year", 100 * sum(ah.values()) / sum(at.values()))
    sh = {m: ah[m] / at[m] for m in ah}
    put("q549", "best_month", float(max(sh, key=sh.get))); put("q549", "worst_month", float(min(sh, key=sh.get)))
    put("q549", "hydro_gwh_summer_over_winter", sum(ah[m] for m in (6, 7, 8)) / sum(ah[m] for m in (1, 2, 12)))

    # q550: refused in part (data centres are not a sector of DOSM's file). Held: Malaysia's own consumption (consumption_local) and
    # its commercial (with industry) and domestic parts, 2025 against 2019 and 2022
    my = collections.Counter(); mn = collections.Counter()
    for r in rows("dosm_malaysia_electricity_monthly"):
        if r["variable"] in ("consumption_local", "consumption_local_commercial", "consumption_local_domestic"):
            my[(r["variable"], r["ts_utc"][:4])] += float(r["value"]); mn[(r["variable"], r["ts_utc"][:4])] += 1
    for v in ("consumption_local", "consumption_local_commercial", "consumption_local_domestic"):
        assert mn[(v, "2025")] == 12
        for y in ("2025", "2022", "2019"):
            put("q550", f"{v}_{y}", my[(v, y)])
        put("q550", f"{v}_change_25_19_pct", 100 * (my[(v, "2025")] / my[(v, "2019")] - 1))
        put("q550", f"{v}_change_25_22_pct", 100 * (my[(v, "2025")] / my[(v, "2022")] - 1))

    # q551: operable battery storage (EIA-860 2025, sheet Operable, technology Batteries): energy (MWh) over maximum discharge (MW)
    # for those that give both; by the year they began: 2025 and 2020
    e = collections.Counter(); p = collections.Counter(); nb = collections.Counter()
    for r in rows("eia860_storage_generators"):
        if r["x_sheet"] == "Operable" and r["x_technology"] == "Batteries" and r["x_nameplate_energy_capacity_mwh"] and r["x_maximum_discharge_rate_mw"]:
            y = r["x_operating_year"][:4]
            for k in ("all", y):
                e[k] += float(r["x_nameplate_energy_capacity_mwh"]); p[k] += float(r["x_maximum_discharge_rate_mw"]); nb[k] += 1
    for k in ("all", "2025", "2020"):
        put("q551", f"hours_{k}", e[k] / p[k]); put("q551", f"mwh_{k}", e[k]); put("q551", f"mw_{k}", p[k]); put("q551", f"n_{k}", float(nb[k]))

    # q552: operable wind generators (EIA-860 2025) that began in 2005 or before (more than twenty years old by 2026): generators,
    # MW, turbines, against all operable
    w = collections.Counter()
    for r in rows("eia860_wind_generators"):
        if r["x_sheet"] != "Operable":
            continue
        y = int(float(r["x_operating_year"])); old = y <= 2005
        for k in (("all",) + (("old",) if old else ())):
            w[(k, "gen")] += 1; w[(k, "mw")] += float(r["capacity_mw"] or 0); w[(k, "turbines")] += float(r["x_number_of_turbines"] or 0)
    for k in ("all", "old"):
        for m in ("gen", "mw", "turbines"):
            put("q552", f"{k}_{m}", float(w[(k, m)]))
    put("q552", "old_share_of_mw_pct", 100 * w[("old", "mw")] / w[("all", "mw")]); put("q552", "old_share_of_turbines_pct", 100 * w[("old", "turbines")] / w[("all", "turbines")])

    # q553: ERCOT's queue, active positions, MW by kind: batteries, solar, wind, gas (every gas technology), all
    k_ = collections.Counter(); nq = collections.Counter()
    for r in rows("ercot_interconnection_queue"):
        if r["status"] != "active":
            continue
        ft = r["fuel_technology"]
        kind = "battery" if "Battery" in ft else "solar" if ft.startswith("Solar") else "wind" if ft.startswith("Wind") else "gas" if ft.startswith("Gas") else "other"
        k_[kind] += float(r["capacity_mw"] or 0); k_["all"] += float(r["capacity_mw"] or 0); nq[kind] += 1
    for kind in ("battery", "solar", "wind", "gas", "other", "all"):
        put("q553", f"{kind}_mw", k_[kind])
    for kind in ("battery", "solar", "wind", "gas"):
        put("q553", f"{kind}_share_pct", 100 * k_[kind] / k_["all"]); put("q553", f"{kind}_positions", float(nq[kind]))

    # q554: refused as asked (Trans Mountain is not in the CER table held: only the nine lines that cross the US border). Held: Keystone's
    # exports at the border (domestic heavy and light), the average of the months' m3/d, 2025 against 2015
    ks = collections.defaultdict(dict)
    for r in rows("cer_pipeline_throughput"):
        if r["entity"].startswith("cer_pipe:keystone_pipeline:international_boundary") and r["variable"] == "throughput" and r["ts_utc"][:4] in ("2025", "2015"):
            ks[r["ts_utc"][:4]][(r["entity"], r["ts_utc"][:7])] = float(r["value"])
    for y in ("2025", "2015"):
        mo = collections.Counter()
        for (e_, m), v in ks[y].items():
            mo[m] += v
        assert len(mo) == 12, (y, len(mo))
        put("q554", f"keystone_m3d_{y}", sum(mo.values()) / 12); put("q554", f"keystone_bpd_{y}", sum(mo.values()) / 12 * 6.2898)
    put("q554", "keystone_change_pct", 100 * (R2["q554"]["keystone_m3d_2025"] / R2["q554"]["keystone_m3d_2015"] - 1))

    # q555: gas processed by state (EIA, gas_processed, MMcf, geo US-<state>, the state's own row: node "<State> Natural Gas Processed"),
    # the newest year with the most states, and ten years before
    gp = collections.defaultdict(dict)
    for r in rows("eia_gas_plant_processing_annual"):
        if r["variable"] == "gas_processed" and r["geo"].startswith("US-") and r["node"].endswith("Natural Gas Processed (Million Cubic Feet)") and "Offshore" not in r["node"] and "Onshore" not in r["node"]:
            gp[r["ts_utc"][:4]][r["geo"][3:]] = float(r["value"])
    newest = max(gp, key=lambda y: (len(gp[y]) >= 15, y))
    old = str(int(newest) - 10)
    for y in (newest, old):
        top = max(gp[y], key=gp[y].get); tot = sum(gp[y].values())
        put("q555", f"top_state_{y}", top); put("q555", f"top_mmcf_{y}", gp[y][top]); put("q555", f"states_sum_mmcf_{y}", tot)
        put("q555", f"tx_share_pct_{y}", 100 * gp[y]["TX"] / tot)
    put("q555", "newest_year", float(newest))
    print("q555", newest, sorted(gp[newest].items(), key=lambda kv: -kv[1])[:5], len(gp[newest]))

    # q556: the cheapest and dearest coal by EIA's average sales price, 2024 (the newest year), among the states' rows for all ranks
    # (entity <state>:TOT with geo US-<state>), USD a short ton; the US total beside them
    cp = {}; us = None
    for r in rows("eia_coal_price_rank_annual"):
        if r["ts_utc"][:4] == "2024" and r["entity"].endswith(":TOT"):
            if r["geo"].startswith("US-"):
                cp[r["geo"][3:]] = float(r["value"])
            elif r["entity"] == "eia_coal_price_rank:US:TOT":
                us = float(r["value"])
    lo = min(cp, key=cp.get); hi = max(cp, key=cp.get)
    put("q556", "cheapest_state", lo); put("q556", "cheapest_usd_ton", cp[lo]); put("q556", "dearest_state", hi); put("q556", "dearest_usd_ton", cp[hi])
    put("q556", "us_usd_ton", us); put("q556", "states", float(len(cp)))
    print("q556", sorted(cp.items(), key=lambda kv: kv[1])[:4], sorted(cp.items(), key=lambda kv: -kv[1])[:3])

    # q557: crude oil exports, weekly (WCREXUS2, kbbl/d): the average of the weeks ending in 2026 to date, and of the same weeks'
    # span of 2016 (weeks ending 1 January to the newest week's month and day)
    ex = {r["ts_utc"][:10]: float(r["value"]) for r in rows("eia_petroleum_trade_weekly") if r["entity"] == "eia:WCREXUS2"}
    newest = max(ex); md = newest[5:]
    for y in ("2026", "2016"):
        ws = [v for d, v in ex.items() if d[:4] == y and d[5:] <= md]
        put("q557", f"avg_kbd_{y}", sum(ws) / len(ws)); put("q557", f"weeks_{y}", float(len(ws)))
    put("q557", "newest_week", float(newest.replace("-", ""))); put("q557", "newest_kbd", ex[newest])
    put("q557", "ratio_26_16", R2["q557"]["avg_kbd_2026"] / R2["q557"]["avg_kbd_2016"])
    y25 = [v for d, v in ex.items() if d[:4] == "2025"]
    put("q557", "max_week_kbd", max(ex.values())); put("q557", "max_week", float(max(ex, key=ex.get).replace("-", "")))

    # q558: RINs generated (count), 2025 against 2020, by D code; D6 (renewable fuel, mostly ethanol) and D4 (biomass-based diesel)
    rn = collections.Counter(); rm = collections.Counter()
    for r in rows("epa_rfs_rins_monthly"):
        if r["variable"] == "rins_generated" and r["ts_utc"][:4] in ("2025", "2020"):
            rn[(r["entity"][-2:], r["ts_utc"][:4])] += float(r["value"]); rm[r["ts_utc"][:4]] += 1
    for y in ("2025", "2020"):
        tot = sum(v for (d, y_), v in rn.items() if y_ == y)
        put("q558", f"rins_{y}", tot)
        for d in ("d3", "d4", "d5", "d6", "d7"):
            put("q558", f"rins_{d}_{y}", rn[(d, y)]); put("q558", f"share_{d}_{y}", 100 * rn[(d, y)] / tot)
    put("q558", "change_pct", 100 * (R2["q558"]["rins_2025"] / R2["q558"]["rins_2020"] - 1))

    # q559: oil (bbl) produced on federal land onshore and in federal waters (ONRR land class Federal), 2025 against 2015
    on = collections.Counter()
    for r in rows("onrr_production_annual"):
        if r["x_product"].startswith("Oil") and r["x_land_class"] == "Federal" and r["ts_utc"][:4] in ("2025", "2015"):
            on[(r["x_land_category"].lower(), r["ts_utc"][:4])] += float(r["value"])
    for y in ("2025", "2015"):
        put("q559", f"onshore_bbl_{y}", on[("onshore", y)]); put("q559", f"offshore_bbl_{y}", on[("offshore", y)])
        put("q559", f"federal_bbl_{y}", on[("onshore", y)] + on[("offshore", y)])
    put("q559", "change_pct", 100 * (R2["q559"]["federal_bbl_2025"] / R2["q559"]["federal_bbl_2015"] - 1))
    put("q559", "onshore_change_pct", 100 * (on[("onshore", "2025")] / on[("onshore", "2015")] - 1))

    # q560: refused as asked (the RRC table holds one county, Martin). Held: Martin County's oil (oil_bbl of its oil leases plus the
    # condensate of its gas leases), January to July 2026 against January to July 2025
    mt = collections.Counter()
    for r in rows("rrc_lease_production_monthly"):
        if r["variable"] in ("oil_bbl", "condensate_bbl") and r["ts_utc"][:4] in ("2026", "2025") and int(r["ts_utc"][5:7]) <= 7:
            mt[r["ts_utc"][:4]] += float(r["value"])
    put("q560", "martin_bbl_jj_2026", mt["2026"]); put("q560", "martin_bbl_jj_2025", mt["2025"])
    put("q560", "martin_change_pct", 100 * (mt["2026"] / mt["2025"] - 1)); put("q560", "martin_bpd_jj_2026", mt["2026"] / 212)

    p = os.path.join(HERE, "answersAD.json")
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
    open(os.path.join(HERE, "count_check_ad.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
