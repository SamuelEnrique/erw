"""Part D, third run (chain 805): the reading list's 27 new drafts, what each reproduce.py reads and the extracts.

The list: C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv (read only,
146 rows since 00:48 UTC on 7 December 2026). The new drafts are its rows whose slug is not in
runs/c805/partd/d9_result.csv; the list's order column was renumbered, so a draft is known by its slug.

Each script names its tables, in the order of its command line, in its docstring ("python {this file} <a.csv>").
Where that line holds "..." (the sub-region scripts, one file a year) the tables are those of the "# Tables:" line
of the draft's own .csv. d13_survey.py printed and I read every script's shape before any run (d13_survey.out).

A table over 100 MB is not handed to a script whole: d13_extract.py copies the rows that pass the UNION of the
first row filters of the scripts that read it (each script applies its own filter again, so a wider extract
changes nothing), with every column.

Nothing here writes; d13_extract.py and d13_run.py write only under runs/c805/partd/.
"""
import csv
import re

ROOT = "C:/Users/Shared/Documents/erw-w2"
TABLES = "C:/Users/Shared/Documents/erw/warehouse/output"
PARTD = ROOT + "/runs/c805/partd"
WORK = PARTD + "/d13_work"
EXTRACTS = WORK + "/_extracts"
LIST = "C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv"
D9_RESULT = PARTD + "/d9_result.csv"
BIG_BYTES = 100_000_000
YEAR_UNDER_WAY = 2026

# The list's own rule for a held grid, copied from warehouse/analysis/findings/deep/review.py (HELD_WORDS, lines 65
# to 68 of the copy in erw-w2d): "A held grid by its name, its EIA-930 code or the region EIA names for it".
HELD_WORDS = re.compile(r"ISO New England|ISO-NE|\bISNE\b|NYISO|\bNYIS\b|New York Independent|\bMISO\b|Midcontinent|\bSPP\b|"
                        r"\bSWPP\b|Southwest Power Pool|New England|New York", re.I)

BA_ENTITIES = ["eia930:FPL", "eia930:SC", "eia930:GCPD", "eia930:SRP"]      # ba-mean-mw and ba-peak-mw (four drafts)
BA_REGIONS = ["FLA", "CAR"]                                                   # the two event drafts (x_region)
PAIR_ENTITIES = ["eia930:CAR-SE", "eia930:MIDW-SE", "eia930:CAN-MIDW"]       # the four region-pair drafts
SUBBA_ENTITIES = ["eia930_subba:PJM:DOM", "eia930_subba:ERCO:FWES", "eia930_subba:PJM:BC", "eia930_subba:PJM:CE"]  # five drafts
SUBBA_YEARS = list(range(2019, 2026))


def ba_mask(ch):
    return ((ch["variable"] == "demand_mw") & (ch["entity"].isin(BA_ENTITIES) | ch["x_region"].isin(BA_REGIONS))).values


def pair_mask(ch):
    return ch["entity"].isin(PAIR_ENTITIES).values


def subba_mask(ch):
    return ((ch["variable"] == "demand_mw") & ch["entity"].isin(SUBBA_ENTITIES)).values


# table: (label, mask over a chunk of text columns, the filter in words)
EXTRACT = {
    "eia930_ba_demand_hourly": ("d13_four_authorities_two_regions", ba_mask,
                                f"variable demand_mw and (entity in {BA_ENTITIES} or x_region in {BA_REGIONS})"),
    "eia930_region_pair_hourly": ("d13_three_pairs", pair_mask, f"entity in {PAIR_ENTITIES}"),
}
for _y in SUBBA_YEARS:
    EXTRACT[f"eia930_subba_demand_hourly_{_y}"] = ("d13_four_subregions", subba_mask, f"variable demand_mw and entity in {SUBBA_ENTITIES}")

# No control run on the whole disk table: 7,878,046 rows of text held at once (d13_peek.out).
NO_CONTROL_TABLES = {"eia930_ba_demand_hourly"}


def no_hash_lines(path):
    return [ln for ln in open(path, encoding="utf-8").read().splitlines() if not ln.startswith("#")]


def reading_list():
    return list(csv.DictReader(no_hash_lines(LIST)))


def new_drafts():
    old = {r["slug"] for r in csv.DictReader(no_hash_lines(D9_RESULT))}
    return [r for r in reading_list() if r["slug"] not in old]


def usage_tables(src, csv_head):
    """The tables of the script's command line, in order. With '...' in the usage line: the '# Tables:' line of the
    draft's .csv, checked to begin and end with the two tables the usage line names."""
    m = re.search(r"python \{this file\} (.*)", src)
    named = re.findall(r"<([a-z0-9_]+)\.csv>", m.group(1)) if m else []
    if m and "..." in m.group(1):
        line = next((h for h in csv_head if h.startswith("# Tables:")), "")
        tabs = [t.strip() for t in line[len("# Tables:"):].split(",") if t.strip()]
        ok = bool(tabs) and len(named) == 2 and tabs[0] == named[0] and tabs[-1] == named[-1]
        return tabs, ("from the .csv's Tables line" if ok else "MISMATCH between the usage line and the .csv's Tables line")
    return named, "from the usage line"


def table_path(table):
    return f"{TABLES}/{table}.csv"


def extract_path(table):
    return f"{EXTRACTS}/{table}__{EXTRACT[table][0]}.csv"
