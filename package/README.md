# `erw`: the Energy Research Warehouse in Python

`erw` reads the tables of the Energy Research Warehouse (ERW): power prices from the US grid operators (ERCOT back to
2015), EIA's hourly demand and generation, fuel, retail and petroleum series, generators, interconnection queues,
deals and derived tables, every row traceable to the report it came from. The same six calls exist in Stata and R
(`packages/stata/`, `packages/r/`); all three follow one specification,
[`docs/methods/packages.md`](../docs/methods/packages.md). For AI assistants, read [`llms.txt`](llms.txt) first.

## The tables

`erw.tables()` lists every table of the warehouse, the held ones too, each with its license verdict; the list it reads
is `warehouse/metadata/coverage.csv` in a clone and the copy the package ships, `erw/data/tables.csv`, once installed.
The same list, written out for a reader, is the last section of [`llms.txt`](llms.txt), "Every table: the catalogue":
each public table with its one-line description, unit, period, granularity, license, method note and download address;
each held table by name with "license needed" and no figure; and the site's periodicals, Ask and tools' pages with the
question each answers. `python scripts/build_llms.py` writes it from the repository's record (never by hand), and
`warehouse/metadata/build_coverage.py` runs it after every build of coverage (session 3298).

## Install

```bash
pip install "git+https://github.com/SamuelEnrique/erw.git#subdirectory=package"
pip install "erw-energy[redivis] @ git+https://github.com/SamuelEnrique/erw.git#subdirectory=package"   # to read Redivis
```

pandas is the only dependency. The distribution is named `erw-energy` and imported as `erw`; it is not on PyPI yet.

## Where the tables come from

| Backend | What it holds | What it needs |
|---|---|---|
| `redivis` | the record: every public table, each released version kept, in the Stanford dataset `datapages.erw:b9wm` (DOI `10.57761/4f55-6d55`) | a Redivis account's token in `REDIVIS_API_TOKEN`, and the `redivis` extra |
| `live` | the latest rows: a public subset, the price and demand tables for their last 35 days, some small tables whole | the live set's address and anon key in `ERW_LIVE_URL` and `ERW_LIVE_KEY` (the ERW gives them on request) |
| `local` | the CSV files of a clone's `warehouse/output`, or of `ERW_DATA_DIR` | the files |

Each call takes `backend=`: `"auto"`, `"local"`, `"live"` or `"redivis"`. `auto` reads a table from local files when its
CSV is on disk, else from the live set when the live set holds the window asked for, else from Redivis's latest
released version. Without `backend=`, a call uses the session's backend: `ERW_BACKEND` (`local`, `live`, `redivis`,
`supabase` or `auto`) picks one on first use; else local files in a clone; else `auto`. `erw.SupabaseBackend` reads the
live set through the `supabase` client with the service key, or with `SUPABASE_ANON_KEY` and `ERW_SUPABASE_ROLE=anon`.

Until the ERW's first full release is clicked on Redivis, its latest released version (`v1.0`) holds one starter
table; the editors of the dataset read the draft with `erw.RedivisBackend(version="next")`, which is never citable.

## Example

The six calls, each once:

```python
import erw

erw.tables()                     # every table: shape, interval, first and last time, rows, license verdict, in the live set, title
erw.coverage("eia_fuel_spot_prices")   # one table's coverage row, with its verdict and what the live set keeps of it

df = erw.fetch("eia_fuel_spot_prices", entity="eia:henry_hub", start="2025-01-01", end="2026-01-01")
df.attrs["erw"]["version_line"]  # 'ERW eia_fuel_spot_prices: local files; ERW commit ...; fetched ...Z; 247 rows'

erw.cite("eia_fuel_spot_prices")
# 'U.S. Energy Information Administration (EIA). Natural Gas Spot and Futures Prices (NYMEX), daily; Spot Prices for
#  Crude Oil and Petroleum Products. Via the Energy Research Warehouse (ERW), table `eia_fuel_spot_prices`, ...'

erw.license("eia_fuel_spot_prices")["verdict"]   # 'public'
erw.standard("eia_fuel_spot_prices")["columns"]  # each column: its type (number, utc time, date, text) and whether it is required
erw.describe("eia_fuel_spot_prices")             # the codebook: what a row is, keys, time, revisions, source, citation
erw.variables("eia_fuel_spot_prices")            # one row a column: label, unit, type, values, what a missing cell means
```

- **`describe(table)` and `variables(table)`** (chain 630) read the codebook: one file a table in
  `warehouse/metadata/variables/<table>.yaml`, with the column names many tables share defined once in
  `_shared.yaml`. `describe` gives the table's row in one sentence, its keys, what its timestamp marks, how a revision
  is kept, its license and tier, its source, its citation and method note, each column (label, unit, type, the values
  it takes or the lowest and highest held with the date they were read, what an empty cell means, the publisher's own
  name for it) and, for a series table, each value of `variable` with its unit, rows and span. `variables` is the
  columns as a DataFrame. In a clone the files are read directly; an installed package reads its shipped copy
  (`erw/data/codebook.json`, the public tables, written by `package/tools/build_codebook.py`).

- **`fetch(table, entity=, variable=, start=, end=, backend=)`**: `entity` is an entity (`ercot:HB_NORTH`) or a node as
  the grid operator writes it (`HB_NORTH`); `variable` a series variable, an entity type or an event type; `start`
  and `end` a window of interval starts in UTC, `[start, end)`. The partitioned tables also take `market=`, `ba=` and
  `year=` (`erw.fetch("eia930_all_demand", ba="ciso")`). `ts_utc` is a timezone-aware UTC time marking the START of
  each interval; `value` is a float.
- **A table that is not public** (`erw.license(t)["verdict"]` is `internal` or `unsettled`) is refused on the live set
  and on Redivis with the license's words (`erw.ERWLicenseHeld`); read from your own local files, it is returned with an
  `erw.ERWLicenseWarning` in the same words. `erw.tables()` lists every table, held ones too, with its verdict.
- **The citation** names the publishers and reports, then the ERW table and where the rows came from: the Redivis
  version, the live set with its fetch time, or the ERW commit of local files. Cite a released Redivis version, in the
  release's words: "\<the publishers\>. \<the reports\>. Via the Energy Research Warehouse (ERW), table `<table>`,
  Redivis dataset `datapages.erw`, version <tag> (released <YYYY-MM-DD>)."
- **`erw.requests()`** counts the requests the package has made to Redivis and the live set.

## Your own file, checked on your machine

`erw.check_file(path)` takes a csv of your own (prices, or a battery's hourly dispatch), says whether it fits the ERW
data standard ([`docs/datastandard.md`](../docs/datastandard.md), the `series` shape) and, where it does not, what to
change, one line a change. `erw.read_file(path)` then reads it typed as `erw.fetch` types a table, so the two join.

**The file never leaves your machine.** The check opens no connection: `erw/ownfile.py` imports the standard library
and pandas only, and `package/tests/test_ownfile.py` fails if a socket is opened while a file is checked or read.
Nothing is written either: no cache, no log, no copy. (Chain 830, session 15401.)

```bash
python -m erw.ownfile my_dispatch.csv --kind dispatch    # exit 0: fits; 1: does not, with what to change; 2: unreadable
```

The checks are the validator's (`warehouse/validate/erw_validate.py`), under the same names, with a sentence each that
says what to do: the four required columns first (`entity, variable, ts_utc, value`), `unit` and `source` on every
row, times as UTC interval starts written `2026-09-01T05:00:00Z`, units from the standard's closed vocabulary, one
row for each entity, variable and time, the file named `source_market_product.csv`. A file with a `timestamp` column
is told to rename it; local times are told how to become UTC with daylight saving handled; a wide file is given its
`melt` line. `kind="prices"` and `kind="dispatch"` add what a join with an ERW price table needs (a price in USD per
something; dispatch in MW or MWh), each such check named `kind_...`.

**A file saved from a spreadsheet** is the usual first try, and the check says what it found in words: a file
separated by semicolons or tabs is told the one line that rewrites it with commas (with `decimal=','` when its numbers
are written `10,5`); a row with more fields than the header, which a decimal comma or a thousands separator in a
comma-separated file makes, is refused with its line number, because a reader would otherwise move every column one
place; "Unicode Text" (UTF-16), a workbook under a `.csv` name and a byte order mark are each named with what to save
instead. `UNIT` or `Timestamp` for a column is a rename, and the sentence says which.

### A worked example: a made-up dispatch file, checked, then priced

The dispatch file below is **made up**. Its numbers are invented by the rule in the code, so that the example has
something to check: it is not a measurement of any battery, it is in no ERW table, and the revenue it gives is not a
result about anything. Use your own file in its place.

```python
import pandas as pd
import erw

# MADE UP: 1 MW out for four hours, 1 MW in for four hours, every day. Invented here; not data.
hours = pd.date_range("2025-07-07T00:00:00Z", periods=48, freq="h")
made_up = pd.DataFrame({
    "entity": "madeup:battery_1",
    "variable": "net_dispatch",
    "ts_utc": hours.strftime("%Y-%m-%dT%H:%M:%SZ"),
    "value": [1.0 if h.hour < 4 else -1.0 if 9 <= h.hour < 13 else 0.0 for h in hours],
    "unit": "MW",
    "freq": "PT1H",
    "source": "madeup:worked_example",
})
with open("madeup_battery_dispatch.csv", "w", encoding="utf-8", newline="") as f:
    f.write("# MADE UP for the erw package's worked example: invented numbers, not data, not a result.\n")
    f.write("# net_dispatch: positive is discharging to the grid, negative is charging.\n")
    made_up.to_csv(f, index=False)

report = erw.check_file("madeup_battery_dispatch.csv", kind="dispatch")   # read here; nothing sent
print(report)                                          # "... fits the ERW Data Standard v0 ...", or each thing to change
own = erw.read_file("madeup_battery_dispatch.csv")     # UTC times and float values, as erw.fetch gives them
```

Then a public ERW price table, read as any table is, and the join on your machine:

```python
prices = erw.fetch("ercot_all_hub_prices_history", market="ercot_dam", year=2025, variable="spp_dam",
                   entity="ercot:HB_NORTH", start="2025-07-07", end="2025-07-09")

both = own.merge(prices[["ts_utc", "value"]], on="ts_utc", suffixes=("_mw", "_usd_per_mwh"))
revenue = (both["value_mw"] * both["value_usd_per_mwh"]).sum()    # MW held for an hour is MWh; times USD/MWh is USD
print(f"{len(both)} of {len(own)} hours priced. Revenue of the MADE-UP schedule: USD {revenue:,.2f}")
```

`erw.fetch` names the table and the window to the backend it reads; your file is in no request. The prices are
ERCOT's day-ahead settlement point prices at its North hub, cited by `erw.cite("ercot_all_hub_prices_history")`. Today
that table is read from a clone's files or, by the dataset's editors, from the Redivis draft: the live set does not
hold it and it is in no released Redivis version yet. With a clone's files the whole example runs with no connection
at all (`ERW_BACKEND=local`).

What the example leaves to you: the sign of dispatch (the standard sets none; the made-up file says its own in a `#`
line), the price your battery is paid (a hub's day-ahead price is one choice; a node's real-time price is another),
and losses, fees and taxes, which a sum of MW times price does not hold.

## Your own files beside public tables, in a private workspace

`erw.private` (chain 915, 14 December 2026) keeps a reader's own bills, meter intervals and contract terms in one
folder on the reader's machine, typed into the standard's shapes with `source`, `retrieved_at` and the license
`private` on every row, and runs a comparison there beside copies of public ERW tables. The answer stays in the
folder with the CSV, Python and Stata files that reproduce it.

```bash
python -m erw.private init                                         # ~/erw-private; refused inside a repository or a synced folder
python -m erw.private add bills.csv --label home --kind bills --state TX
python -m erw.private pull eia_retail_electricity_prices           # the one step with a connection: a table's name, nothing else
python -m erw.private bills --label home                           # sealed: no connection, no write outside the folder
python -m erw.private load --label site1                           # a flat load at the hub beside your contract; sealed
python -m erw.private meter --label home                           # your meter's intervals at the hub's 15-minute price; sealed
python -m erw.private large --label site1                          # a large load's intervals on its contract, CO2 at two rates, waits; sealed
python -m erw.private revenue --label bess1 --node ADL_RN          # a battery's statements beside its point's prices, services, CO2; sealed
```

Three steps are kept apart: `add` reads your file and opens no connection; `pull` copies a public table and never
opens your rows; a run reads both inside a seal that stops a connection, a second program or a write outside the
workspace before it happens. `package/tests/test_private_seal.py` fails on any of the three. The seal is an audit
hook, not a sandbox, and says so: the wall the code cannot touch is to switch the network off and run, and the answer
is the same. How to use it: [`docs/private_data.md`](../docs/private_data.md). Every rule:
[`docs/methods/private_data.md`](../docs/methods/private_data.md).

## Older calls, kept

`erw.info()`, `erw.list_tables()`, `erw.filter(iso=, market=, variable=, node=, start=, end=, license=, sector=)`,
`erw.sources(table)`, `erw.tier(table)`, `erw.version()` and `erw.migrations()` work as before. An old table name
(`ercot_dam_hub_prices`, now the `ercot_dam` partition of `iso_dam_hub_prices`) still reads, with a
DeprecationWarning, through `warehouse/metadata/table_migrations.csv`.

## The license record

Inside a clone the package reads the repository's own license record (`docs/licenses.md`,
`warehouse/metadata/license_status.csv`); an installed package reads the copy it carries, `erw/data/tables.csv`,
written by `python package/tools/build_tables.py` before a build. `internal` tables (PJM's data among them, licensed
for internal use only) are never shown publicly. From 21 October 2026 a table flagged public whose publisher asks for
permission is **held: license needed** unless a permission is recorded (50 tables in
`warehouse/metadata/license_status.csv`). The reader's guide, [`docs/guide.md`](../docs/guide.md), says what held
means and how to download a table from the site.

## Tests

```bash
python -m pytest package/tests -v                                   # against the clone's tables, no network
ERW_REMOTE_TESTS=1 python -m pytest package/tests -m remote -v      # Redivis and the live set, over the network
```

The first line expects the clone's `warehouse/output` to hold the tables `docs/coverage.md` describes (the data
machine's; `python scripts/sync.py` restores a table that is missing or behind): its row-count and partition tests
compare each file with that page, so on a clone whose files are older they fail by the difference, not by a fault of
the package (session 1035: 108 of 799 on the code machine, all of that kind; session 1505, 6 November 2026: 150 of
801, of that kind too: 87 row counts, 30 partitions, and the license verdicts and the source registry newer than the
copy's tables; `python scripts/sync.py` on that machine brings its files to the record). Session 3298 (6 November
2026, the personal laptop) could not read this machine's failures one by one: Claude Code stopped the run at about 74%
for low memory, and its output went with it, so none of those was scoped; the reading waits for a machine with the
memory to run the line to its end (archive/sessions/SESSION_3298_PACKAGE_REPORT.md). On a checkout without the local
tables, five tests that stopped on a table it lacks now skip with the tables named (49 passed, 84 skipped).

`package/tests/test_backends_three.py` reads five tables through the three backends and writes what it found to
`package/tests/three_backends.json`. The repository's own suite (`python -m unittest discover -s tests`) holds the
specification's checks without the network (`tests/test_session1001.py`).
