"""Part D, fourth run (chain 805): the three drafts that entered the reading list at 01:01 UTC on 7 December 2026.

The list: C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv (read only, 147
rows now). The three are named by slug (the list's order column was renumbered again). A draft is a "held area"
draft when its slug is one of the two ba-co2-intensity drafts or its row of the list has held_area in the notes
column: its figures are compared and none is written in any d16_ file.

Nothing here writes; d16_extract.py and d16_run.py write only under runs/c805/partd/.
"""
import csv

ROOT = "C:/Users/Shared/Documents/erw-w2"
TABLES = "C:/Users/Shared/Documents/erw/warehouse/output"
PARTD = ROOT + "/runs/c805/partd"
WORK = PARTD + "/d16_work"
EXTRACTS = WORK + "/_extracts"
LIST = "C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv"
BIG_BYTES = 100_000_000
YEAR_UNDER_WAY = 2026

SLUGS = ["hosting-pay-pay518-ny", "ba-co2-intensity-ba-isne", "ba-co2-intensity-ba-miso"]
HELD_SLUGS = {"ba-co2-intensity-ba-isne", "ba-co2-intensity-ba-miso"}
NOT_PRINTED = "not printed (held area)"


AUTHORITIES = ["eia930:ISNE", "eia930:MISO"]


def emissions_mask(ch):
    return ((ch["variable"] == "co2_emissions_generated") & ch["entity"].isin(AUTHORITIES)).values


def supply_mask(ch):
    return ((ch["variable"] == "net_generation_mw") & ch["entity"].isin(AUTHORITIES)).values


# table: (label, mask over a chunk of text columns, the filter in words): the union of the two scripts' first filters
EXTRACT = {
    "eia930_all_emissions": ("d16_two_authorities_co2", emissions_mask, f"variable co2_emissions_generated and entity in {AUTHORITIES}"),
    "eia930_ba_supply_hourly": ("d16_two_authorities_generation", supply_mask, f"variable net_generation_mw and entity in {AUTHORITIES}"),
}


def extract_path(table):
    return f"{EXTRACTS}/{table}__{EXTRACT[table][0]}.csv"


def no_hash_lines(path):
    return [ln for ln in open(path, encoding="utf-8").read().splitlines() if not ln.startswith("#")]


def reading_list():
    return list(csv.DictReader(no_hash_lines(LIST)))


def the_three():
    by = {r["slug"]: r for r in reading_list()}
    return [by[s] for s in SLUGS if s in by]


def held(row):
    return row["slug"] in HELD_SLUGS or "held_area" in (row.get("notes") or "")


def table_path(table):
    return f"{TABLES}/{table}.csv"
