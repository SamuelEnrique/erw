"""Part D, item D4 (chain 805): what each of the forty's reproduce.py reads, as read from the script itself.

One entry a draft: the tables in the order the script takes them on its command line. Each table is either read
"direct" (the disk file itself is handed to the script) or through an "extract": the rows of the disk file that pass
the script's own first row filter, copied with every column, so that a table of hundreds of MB does not have to be
held whole in memory as text (the scripts read with dtype=str). The filter of each extract is the one written in the
reproduce.py (read by hand, 7 December 2026); the script that runs on the extract is a byte-for-byte copy.

No path here is written to except by d4_extract.py and d4_run.py, under runs/c805/partd/.
"""
ROOT = "C:/Users/Shared/Documents/erw-w2"
TABLES = "C:/Users/Shared/Documents/erw/warehouse/output"
PARTD = ROOT + "/runs/c805/partd"
WORK = PARTD + "/d4_work"
EXTRACTS = WORK + "/_extracts"
SHEET = ROOT + "/docs/reviews/findings-shortlist-2026-11-19.md"


def X(table, label, **flt):
    """An extract: table, a short label for the file name, and column: [values] (all must hold)."""
    return (table, label, flt)


def D(table):
    """The disk file itself."""
    return (table, None, None)


ZONE_W = X("ercot_zone_prices_history", "rtm_LZ_WEST", market=["ercot_rtm"], node=["LZ_WEST"])
STGEN = "eia_state_generation_monthly"


def gen(label, states, fuel):
    return X(STGEN, label, variable=["net_generation"],
             entity=[f"eia:generation:{s}:{f}" for s in states for f in ("ALL", fuel)])


SPEC = {
    1: [X(f"eia930_subba_demand_hourly_{y}", "PJM_DOM", entity=["eia930_subba:PJM:DOM"], variable=["demand_mw"]) for y in range(2019, 2026)],
    2: [X("eia861m_utility_sales_monthly", "19876_VA_com", entity=["eia861m:19876:VA"], variable=["commercial_sales"])],
    3: [D("grid_stress_yearly")],
    4: [ZONE_W],
    5: [X("ercot_all_hub_prices_history", "rtm_HB_SOUTH", market=["ercot_rtm"], node=["HB_SOUTH"])],
    6: [X("ercot_all_hub_prices_history", "rtm_HB_NORTH", market=["ercot_rtm"], node=["HB_NORTH"])],
    7: [X("eia861m_utility_sales_monthly", "14127_NE_com", entity=["eia861m:14127:NE"], variable=["commercial_sales"])],
    8: [X("eia930_region_pair_hourly", "CAN_NY", entity=["eia930:CAN-NY"])],
    9: [X("eia930_region_hourly", "NE_ti", entity=["eia930:NE"], variable=["total_interchange_mw"])],
    10: [D("storage_buildout_monthly"), D("eia930_daily_demand")],
    11: [X("eia930_ba_demand_hourly", "ERCO_demand", entity=["eia930:ERCO"], variable=["demand_mw"])],
    12: [D("census_c30_construction_monthly")],
    13: [D("eia_seds_state_energy")],
    # the script keeps the rows whose entity's third part (split on ':') is NG
    14: [X("eia923_plant_fuel_annual", "fuel_NG", **{"entity#part2": ["NG"]})],
    15: [D("gas_balance_weekly")],
    16: [D("eia_fuel_spot_prices")],
    17: [D("eia_product_spot_prices"), D("eia_fuel_spot_prices")],
    18: [D("utility_large_load_tariffs")],
    19: [X("eia930_all_emissions", "ERCO_co2gen", entity=["eia930:ERCO"], variable=["co2_emissions_generated"]),
         X("eia930_ba_supply_hourly", "ERCO_netgen", entity=["eia930:ERCO"], variable=["net_generation_mw"])],
    20: [ZONE_W],
    21: [X("eia930_ba_demand_hourly", "region_TEX_demand", variable=["demand_mw"], x_region=["TEX"])],
    22: [X("eia930_ba_demand_hourly", "region_CAR_demand", variable=["demand_mw"], x_region=["CAR"])],
    23: [D("eia_uranium_marketing_annual")],
    24: [D("eia_uranium_marketing_annual")],
    25: [D("eia_world_coal_annual")],
    26: [D("eia_co2_state_annual"), X(STGEN, "US_ALL", entity=["eia:generation:US:ALL"], variable=["net_generation"])],
    27: [D("eia_uranium_marketing_annual")],
    28: [gen("GA_AL_COW", ["GA", "AL"], "COW")],
    29: [gen("FL_NG", ["FL"], "NG")],
    30: [gen("AZ_NM_SUN", ["AZ", "NM"], "SUN")],
    31: [X("eia_retail_sales_monthly", "US_COM", entity=["eia:retail_sales:US:COM"], variable=["retail_sales"])],
    32: [D("eurostat_electricity_monthly")],
    33: [D("region_weather_hourly")],
    34: [D("eurostat_electricity_monthly")],
    35: [D("eurostat_electricity_monthly")],
    36: [D("eurostat_electricity_monthly")],
    37: [X("eia_world_oil_monthly", "USA_WORL_53", entity=["eia_intl:USA:53", "eia_intl:WORL:53"], variable=["production"])],
    38: [D("eia_world_oil_gas_annual")],
    39: [D("nrc_reactor_status")],
    40: [D("eia_world_coal_annual")],
}

# Drafts that rest on a grid held or paused for a license (ISO-NE, MISO, NYISO, SPP): no figure of them is printed.
# The audit's finding 2 names these two: EIA's rows for New York (draft 8) and for New England (draft 9).
HELD = {8: "NYISO (EIA-930 rows for New York)", 9: "ISO-NE (EIA-930 rows for New England)"}


def extract_path(table, label):
    return f"{EXTRACTS}/{table}__{label}.csv"


def table_path(table):
    return f"{TABLES}/{table}.csv"


def arg_path(entry):
    table, label, flt = entry
    return table_path(table) if label is None else extract_path(table, label)
