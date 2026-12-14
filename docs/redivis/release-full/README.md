# Energy Research Warehouse (ERW), v1.1: the first full release of the public record

The live, citable record of the US energy system: prices, flows, projects, deals and policy across power, natural gas, oil, nuclear, renewables, storage and transmission, with the global prices and events that move US markets. Every source is reshaped into three standard table shapes so that tables can be joined and compared: `series` (one row per observation: entity, variable, ts_utc, value), `entities` (one row per physical or corporate thing) and `events` (one row per deal, filing or announcement). Timestamps are UTC; power is MW and prices are USD per MWh unless a `unit` column says otherwise. The data standard: https://github.com/SamuelEnrique/erw/blob/main/docs/datastandard.md

**v1.1 holds 542 tables of the warehouse** (56 entities, 27 events, 459 series; 171,770,566 rows), every table whose license allows it to be published, with the three metadata tables (`erw_coverage`, `erw_sources`, `erw_headers`) and the starter table of v1.0 (`eia930_iso_hourly_demand_2019_2025`, unchanged). Each table's description on Redivis says what a row is, its units, span, rows, the days it was read from its source, its source, its license and how to cite it; its variables carry the codebook's labels. The full data dictionary of each table is in this folder (`dictionary/<table>.md`, `variables.csv`).

## Not in it

176 tables of the warehouse are not in v1.1 (`held.csv`, each with its reason): 117 licensed for internal use only, and 59 whose license is not settled (a publisher whose terms ask for a permission or a license the ERW has not recorded, or a publisher whose terms have not been read). The license record: https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md

## How it was checked

- Every table's rows in the draft equal its staged file's rows (Redivis's own count, read from the draft's listing).
- Every file sent to the draft passed the ERW validator (`warehouse/validate/erw_validate.py`) first; a table not sent again is byte for byte the file already in the draft (the sha256 of its data, warehouse/metadata/redivis_uploads_stanford.csv).
- Against the warehouse's record (`warehouse/metadata/coverage.csv` on main): 495 tables hold coverage's row count; 47 hold rows that coverage does not record yet, from the data machine's later runs (43 hold more rows, 4 fewer; each is named in `tables.csv`, column `check`).

## How to cite

Cite the publisher, then the ERW table and the version: each table's line is in `tables.csv` (column `citation`) and in its dictionary. The dataset: Energy Research Warehouse (ERW). v1.1. Redivis (Data Pages, stanford.redivis.com). https://doi.org/10.57761/4f55-6d55. The repository's `CITATION.cff` gives the same.

Drawn by `warehouse/redivis/release_full.py`; nothing in this folder is typed by hand.
