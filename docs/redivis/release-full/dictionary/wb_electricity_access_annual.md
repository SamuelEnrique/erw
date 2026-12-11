# `wb_electricity_access_annual`

One economy's share of population with access to electricity in one year, the World Bank's World Development Indicators (EG.ELC.ACCS.ZS).

| | |
|---|---|
| Shape | series (wb family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 2000-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 5,350 in the staged file; 5,350 in coverage.csv; 5,350 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T23:43:34Z to 2026-10-23T23:43:34Z (each row's retrieved_at); header: Retrieved: 20261023T234520Z (UTC) by warehouse/connectors/wb_wdi_electricity.py |
| Revisions | A snapshot, replaced whole by each run; vintage is the response's Last-Modified time as the connector records it. |
| Staged from | this machine's warehouse/output |
| Units | pct |
| Publishers | World Bank |
| Source | World Bank, World Development Indicators (Indicators API v2): EG.ELC.ACCS.ZS, https://api.worldbank.org/v2/ |
| License | public (the World Bank: CC BY 4.0; see license_verdicts.csv). Cite the World Bank, World Development Indicators, and its SDG 7.1.1 electrification dataset. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/wb_electricity_access_annual.md |

## Cite

World Bank. World Development Indicators (Indicators API v2): EG.ELC.ACCS.ZS. Via the Energy Research Warehouse (ERW), table `wb_electricity_access_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: wb:<ISO3 code>. Type: text. for example wb:ABW, wb:AFG, wb:AGO; 215 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2000-01-01T00:00:00Z, 2001-01-01T00:00:00Z, 2002-01-01T00:00:00Z, 2003-01-01T00:00:00Z, 2004-01-01T00:00:00Z, 2005-01-01T00:00:00Z, 2006-01-01T00:00:00Z, 2007-01-01T00:00:00Z, 2008-01-01T00:00:00Z, 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.8, highest 100.0; 868 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The World Bank's ISO2 country code (a country, not an ISO 3166-2 subdivision). Type: text. for example AD, AE, AF; 215 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The economy's name, not a pricing node. Type: text. for example Afghanistan, Albania, Algeria; 215 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: worldbank:wdi_electricity_access (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.worldbank.org/v2/country/all/indicator/EG.ELC.ACCS.ZS?format=json&date=2000:2025&per_page=20000 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T23:43:34Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. values: 2026-10-23T23:42:33Z (read 2026-11-20). |
| `x_indicator` | The World Bank's indicator id (EG.ELC.ACCS.ZS) | none | Type: text. values: EG.ELC.ACCS.ZS (read 2026-11-20). An empty cell: never empty. |
| `x_region` | The World Bank's region group of the economy | none | Type: text. values: East Asia & Pacific, Europe & Central Asia, Latin America & Caribbean, Middle East, North Africa, Afghanistan & Pakistan, North America, South Asia, Sub-Saharan Africa (read 2026-11-20). An empty cell: never empty. The source's name: region. |
| `x_income` | The World Bank's income group of the economy | none | Type: text. values: High income, Low income, Lower middle income, Upper middle income (read 2026-11-20). An empty cell: never empty. The source's name: incomeLevel. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `access_to_electricity` | Access to electricity, percent of population (EG.ELC.ACCS.ZS) | pct | 5,350 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/wb_electricity_access_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
