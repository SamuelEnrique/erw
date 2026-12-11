**To release: open https://stanford.redivis.com/datasets/b9wm-3hb080mtm signed in as an editor of Data Pages, switch to the draft (`next`), paste [`docs/redivis/release-full/README.md`](../redivis/release-full/README.md) (2,703 characters) into the dataset's description, read the draft's changes against v1.0, press Release, and check that the version it names is v1.1 (section A). Left for you: the two license rulings below (section D), the authors of `CITATION.cff`, and 59 tables whose license is not settled.**

# The first full release of the public record, staged (chain 885, desktop window 4, 11 December 2026)

Nothing was released. Nothing a visitor sees changed: documents only on main, each push with a before and after snapshot of the 29 live pages (0 differences). No model was called (USD 0).

## A. What is in the draft

- **The dataset:** Stanford's Data Pages, `datapages.erw:b9wm`, DOI [10.57761/4f55-6d55](https://doi.org/10.57761/4f55-6d55). Today's released version, v1.0, holds one table (the EIA-930 starter). Its description on Redivis is empty.
- **The draft now holds 546 tables, 35.49 GB:**
  - **542 tables of the warehouse:** every table whose license verdict in `docs/licenses.md` is public, 171,770,566 rows.
  - The v1.0 starter table, unchanged.
  - Three metadata tables: `erw_coverage`, `erw_sources`, `erw_headers`.
- **Each table's description on Redivis** says what a row is, its units, its span, its rows (and that they were checked), the days it was read from its source, its source, its license and verdict, how to cite it, and links to its method note and its dictionary. Its columns carry the codebook's labels.
- **Taken out of the draft today:**
  - `deal_counterparties`: license needed since 5 December.
  - Seven tables that are not tables of the warehouse: no line in coverage and no license verdict. They were written to disk in October and never registered: `eurostat_electricity_balance_annual`, `eurostat_gas_exports_monthly`, `eurostat_gasoline_exports_monthly`, `nsc_kyrgyzstan_electricity_annual`, `siat_uzbekistan_electricity_annual`, `statcan_electricity_disposition_annual` (since moved to `warehouse/output/retired/`) and `statsaz_azerbaijan_electricity_annual`. Their files stay on this machine.
- **Redivis will number it v1.1.** Its rule is that adding tables is a minor version, and no table of v1.0 is deleted or changed (https://docs.redivis.com/reference/datasets/versions, read 11 December). Every table's citation line names v1.1, and a released description cannot be edited. If the release dialog names another version, cancel. Set `VERSION` in `warehouse/redivis/release_full.py`, then run its `write` and `stage_full.py describe` again (about 40 minutes, under the data lock).

## B. How it was checked against the warehouse

- **Rows on Redivis:** for all 542 tables, the rows in the draft equal the staged file's rows. That is Redivis's own count, from the draft's listing after every upload had finished.
- **Validator:** every file sent today passed it first (199 of 199, exit 0). The 343 tables not sent are byte for byte the files already in the draft (sha256 of the data against the Stanford record).
- **Against `coverage.csv` on main:**
  - 495 tables hold coverage's row count.
  - **47 come from a later run on the data machine** that coverage does not record yet (43 hold more rows, 4 fewer: `caiso_tie_flows_5min`, `equity_fundamentals_quarterly`, `equity_universe`, `predict_demand_backtest`): its daily run of 10 to 11 December stopped at `dm_predict` (19:19 UTC) with its files uncommitted. Each is named in `tables.csv` (column `check`).
  - Five tables were older on this machine than GitHub's daily run of today. They were rebuilt from the archive as of the run coverage describes (`20261211T161326Z-github`), so their rows equal coverage's: `carbon_intensity_daily`, `_hourly` and `_monthly`, `eia930_all_emissions` and `grid_network_links`.
- **Read dates:** each table's first and last `retrieved_at`, and its header's Retrieved line, are in `tables.csv` and in its dictionary.

## C. The package (all drawn by script, nothing typed by hand)

- [`docs/redivis/release-full/`](../redivis/release-full/):
  - `README.md`: the dataset description to paste.
  - `tables.csv`: one row a table: description, units, span, three row counts and the check, read dates, source, license line and verdict, method, citation, and the text set on Redivis.
  - `variables.csv`: the data dictionary, 15,976 lines: every column with its label, unit and description, and every value of `variable` with its unit and rows.
  - `dictionary/<table>.md`: the same, one page a table (542 pages).
  - `held.csv`: the 176 tables not in the release, each with its reason.
- `CITATION.cff` at the repository's root: the dataset, its DOI and the Redivis address. It has no license field (section D).
- **A citation line per table:** `tables.csv`, column `citation`, and each table's dictionary. An example:
  > U.S. Energy Information Administration (EIA). Gasoline and Diesel Fuel Update (retail prices). Via the Energy Research Warehouse (ERW), table `eia_retail_fuel_prices`, Redivis dataset `datapages.erw`, version v1.1, https://doi.org/10.57761/4f55-6d55.
- The code is on `wip/c885-release`, not landed:
  - `warehouse/redivis/stage_full.py`: the uploads in batches, the proof, the removals, the metadata, the descriptions.
  - `warehouse/redivis/release_full.py`: the scan, the package and the check.

## D. Licenses: your ruling (no LICENSE file was added)

Today the repository has no license. Its code is under copyright with no grant: others may read and fork it on GitHub, and nothing more. The package's metadata says `LicenseRef-Not-Yet-Chosen` (session 1002). Each source's data is under its publisher's terms, as `docs/licenses.md` records them. The ERW's rule stands: a derived table takes the most restrictive license of its inputs.

The ruling covers only what the ERW makes itself:

- **The code.**
- **The ERW's own work in the data:** 75 of the 542 tables are derived (computed by the ERW from its own tables), and five are extracted by a model. Add the codebook, the method notes and the metadata tables.

A license on the ERW's part cannot change a source's terms: a reader follows both.

**D1. The code** (default if you do not rule: no license, as today):

| Choice | What it allows |
|---|---|
| MIT | Anyone may use, copy, change, publish, sell and sublicense the code, if they keep the copyright and license notice. No warranty. Short. PUDL's code uses it. |
| Apache 2.0 | The same, plus an express patent grant from each contributor. A changed file must say it was changed, and a NOTICE file is kept. |
| BSD 3-Clause | As MIT, and the ERW's name may not be used to endorse a product made from it. |
| GNU AGPL 3.0 | Anyone may use and change it, but whoever shares it, or runs a changed copy as a web service, must publish their source under the same license. Companies often avoid it. |
| No license (as now) | Reading and forking on GitHub only. Nobody may lawfully reuse the code elsewhere, the package included. |

**D2. The ERW's derived data and metadata** (default if you do not rule: no license of the ERW's own; each table carries its sources' terms and its ERW verdict, as in the draft):

| Choice | What it allows |
|---|---|
| CC BY 4.0 | Anyone may share and adapt it, commercially too, if they credit the ERW and say what they changed. PUDL's data uses it. |
| CC0 1.0 | The ERW waives every right: anyone may do anything. Citing it stays a scholarly norm, not a legal condition. |
| ODC-By 1.0 | Like CC BY, written for databases (it also covers database rights in the EU). |
| ODbL 1.0 | Credit, and share-alike: a public database built from it must use the same license. A commercial user must open its own database. |
| CC BY-NC 4.0 | As CC BY, for non-commercial use only. The ERW itself, as the licensor, may still sell. Others may not. |

**After you rule:**

- Add the LICENSE file or files.
- Set `license` in `CITATION.cff` (for example `MIT` or `CC-BY-4.0`) and in `package/pyproject.toml`.
- Put one line on the dataset's usage section on Redivis.

The release can go before the ruling. Its tables then carry their sources' terms only, and the derived tables' reuse is unstated.

## E. After the click

- Add the date to `CITATION.cff` (`date-released: YYYY-MM-DD`). Nothing else needs changing: the citation lines name the version and the DOI, and Redivis shows the release date.
- `package/README.md` (line 42) says the latest released version holds one starter table; it becomes out of date at the click, and a session changes it then.
- **The DOI:** the docs say Redivis issues a DOI for each released version and, once there are two versions, one for the dataset as a whole (https://docs.redivis.com/reference/datasets/create-and-edit-datasets/dois-and-provenance, read 11 December). Today the dataset's DOI is 10.57761/4f55-6d55, and v1.0's own DOI field is empty. After the click, read both on the dataset's page. If v1.1 gets its own DOI, the citation lines can name it.
- **Undo:** Redivis allows an unrelease within 7 days of the release, as long as no new draft has been made.
- **Keeping it current:** the daily run uploads to the old account's dataset, not to this one. Nothing scheduled writes this draft, and a later version is the same steps again (section F).

## F. What is left, and why

- **59 unsettled tables** stay out until their licenses are settled:
  - 50 whose publishers' terms ask for written permission. Most are NYISO's, ISO-NE's or MISO's (35, 30 and 28 tables). Eight are news publishers' (the deal and project tables), and seven are the Public Utility Commission of Texas's;
  - 9 whose publishers have not been read: the large-load rules and tariffs, and `usace_nid_dams`.
  - 117 internal tables never go.
- **The later runs:** 47 tables hold rows coverage does not record yet. If you would rather the release hold exactly coverage's rows, the data machine's daily run must commit first; then send those tables again:

  ```
  python warehouse/redivis/stage_full.py validate --list <the tables> --dir warehouse/output
  python warehouse/redivis/stage_full.py send --list <the tables> --dir warehouse/output
  python warehouse/redivis/stage_full.py prove
  ```

- **The dataset's description and usage text** are not set by any script. They are the dataset's own fields and show at once on the public page, so they are pasted by you at the click.
- **Commands to repeat this for a later version** (data machine, under the data lock, from a worktree of `wip/c885-release`):

  ```
  python warehouse/redivis/release_full.py scan --dir <the main checkout>/warehouse/output
  python warehouse/redivis/stage_full.py validate --list <tables changed> --dir <the main checkout>/warehouse/output
  python warehouse/redivis/stage_full.py send --list <tables changed> --dir <the main checkout>/warehouse/output
  python warehouse/redivis/stage_full.py prove
  python warehouse/redivis/stage_full.py metadata --dir <the main checkout>/warehouse/output
  python warehouse/redivis/stage_full.py listing
  python warehouse/redivis/release_full.py write
  python warehouse/redivis/stage_full.py describe
  python warehouse/redivis/release_full.py check
  ```
