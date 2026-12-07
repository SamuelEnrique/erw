"""Part D, second run (chain 805): the reading list's drafts, what each reproduce.py reads and the extracts.

The list: C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv (read only).
Each script names its tables, in the order of its command line, in its docstring ("python {this file} <a.csv> ...");
d9_survey.py printed and I read every script's shape before any run (d9_survey.out, d9_survey_shapes.out).

A table over 100 MB is not handed to a script whole: d9_extract.py copies the rows that pass the UNION of the first
row filters of the scripts that read it (each script applies its own filter again, so a wider extract changes
nothing), with every column. One exception, said here: boem_ogor_lease_production_monthly, whose two scripts keep
every row or half the rows; its extract holds all rows and only the four columns the two scripts name in usecols.

Nothing here writes; d9_extract.py and d9_run.py write only under runs/c805/partd/.
"""
import csv
import re

ROOT = "C:/Users/Shared/Documents/erw-w2"
TABLES = "C:/Users/Shared/Documents/erw/warehouse/output"
PARTD = ROOT + "/runs/c805/partd"
WORK = PARTD + "/d9_work"
EXTRACTS = WORK + "/_extracts"
LIST = "C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv"
BIG_BYTES = 100_000_000
YEAR_UNDER_WAY = 2026


def gen(states, fuels):
    return [f"eia:generation:{s}:{f}" for s in states for f in ["ALL"] + list(fuels)]


# The first row filter of each script that reads the table, as read in the script (order number in the comment).
STGEN_ENTITIES = sorted(set(
    gen(["NV"], ["SUN"])            # 11
    + gen(["US"], ["WND"])          # 42
    + gen(["US"], ["COW"])          # 44
    + gen(["US"], ["NG"])           # 51
    + gen(["SD"], ["WND"])          # 52
    + gen(["ID"], ["HYC"])          # 100
    + gen(["AZ", "NM"], ["COW"])    # 38
    + gen(["NC", "SC"], ["NG"])     # 46
    + gen(["GA", "AL"], ["NUC"])    # 112
    + gen(["TN"], ["NUC"])          # 113
    + ["eia:generation:IA:ALL"]     # 53 (its second table)
    + gen(["MA"], ["DPV"])          # 94
    + gen(["US"], ["DPV"])          # 96
))

# name: (table, label, filter {column: [values]}, columns kept or None for all)
EXTRACT = {
    "stgen": ("eia_state_generation_monthly", "d9_union", {"variable": ["net_generation"], "entity": STGEN_ENTITIES}, None),
    # 57, 61, 66, 67, 73, 102, 103: one utility each, some variables; the extract keeps every variable of the six utilities
    "u861m": ("eia861m_utility_sales_monthly", "d9_six_utilities",
              {"entity": ["eia861m:12341:IA", "eia861m:15248:OR", "eia861m:16572:AZ", "eia861m:14063:OK", "eia861m:13756:IN", "eia861m:15500:WA"]}, None),
    # 31: the entity's third part (split on ':') is NG, then geo is US-FL
    "f923_ng_fl": ("eia923_plant_fuel_annual", "d9_NG_FL", {"entity#part2": ["NG"], "geo": ["US-FL"]}, None),
    # 106: the entity's third part is one of the coal codes
    "f923_coal": ("eia923_plant_fuel_annual", "d9_coal", {"entity#part2": ["BIT", "SUB", "LIG", "RC", "WC", "ANT", "SC"]}, None),
    # 36
    "retail_tx": ("eia_retail_sales_monthly", "d9_TX_COM", {"entity": ["eia:retail_sales:TX:COM"], "variable": ["retail_sales"]}, None),
    # 22 keeps variable gas_production, 80 keeps every row: all rows, the four columns the two scripts name
    "boem": ("boem_ogor_lease_production_monthly", "d9_cols4", {}, ["entity", "variable", "ts_utc", "value"]),
    # 115
    "coalrec": ("eia_coal_receipts_annual", "d9_quantity_sulfur", {"variable": ["quantity", "sulfur_content"]}, None),
    # 119
    "zone_s": ("ercot_zone_prices_history", "d9_LZ_SOUTH", {"market": ["ercot_rtm", "ercot_dam"], "node": ["LZ_SOUTH"]}, None),
}

BY_TABLE = {"eia_state_generation_monthly": "stgen", "eia861m_utility_sales_monthly": "u861m", "eia_retail_sales_monthly": "retail_tx",
            "boem_ogor_lease_production_monthly": "boem", "eia_coal_receipts_annual": "coalrec", "ercot_zone_prices_history": "zone_s"}
BY_ORDER = {31: {"eia923_plant_fuel_annual": "f923_ng_fl"}, 106: {"eia923_plant_fuel_annual": "f923_coal"}}

# Extract-run drafts with no control run on the whole disk table: 2.5 million rows of text held at once.
NO_CONTROL_TABLES = {"ercot_zone_prices_history"}


def reading_list():
    lines = [ln for ln in open(LIST, encoding="utf-8").read().splitlines() if not ln.startswith("#")]
    return list(csv.DictReader(lines))


def usage_tables(src):
    m = re.search(r"python \{this file\} (.*)", src)
    return re.findall(r"<([a-z0-9_]+)\.csv>", m.group(1)) if m else []


def table_path(table):
    return f"{TABLES}/{table}.csv"


def extract_path(name):
    table, label, flt, cols = EXTRACT[name]
    return f"{EXTRACTS}/{table}__{label}.csv"


def extract_for(order, table):
    """The extract's name for this draft and table, or None when the script gets the disk file itself."""
    if order in BY_ORDER and table in BY_ORDER[order]:
        return BY_ORDER[order][table]
    return BY_TABLE.get(table)
