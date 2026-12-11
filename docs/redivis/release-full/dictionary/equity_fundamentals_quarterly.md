# `equity_fundamentals_quarterly`

One statement line of one company for one period as one filing reported it (a later filing that repeats the period is a row of its own).

| | |
|---|---|
| Shape | series ( family; tier source) |
| Keys | entity, variable, ts_utc, vintage |
| Time | ts_utc is the period's end; x_period_start its start for a duration; vintage the filing date. |
| Span | 2007-09-30T00:00:00Z to 2026-12-04T00:00:00Z (;P12M;P3M;P6M;P9M) |
| Rows | 157,264 in the staged file; 157,397 in coverage.csv; 157,264 in the Redivis draft |
| Checked | draft = file; file 157,264 rows against coverage 157,397 (coverage's run 2026-11-30T03:55:45Z, to 2026-11-27T00:00:00Z; the file's run 2026-12-11T04:46:54Z, to 2026-12-04T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-12-11T04:46:54Z to 2026-12-11T04:46:54Z (each row's retrieved_at); header: Retrieved: 20261211T044654Z (UTC) by warehouse/connectors/sec_edgar.py |
| Revisions | Every filing kept, one row per vintage: the key is (entity, variable, ts_utc, vintage). A snapshot rebuilt each run from the companies' XBRL facts. |
| Staged from | this machine's warehouse/output |
| Units | USD; count |
| Publishers | U.S. Securities and Exchange Commission (SEC), EDGAR |
| Source | U.S. Securities and Exchange Commission (SEC), EDGAR, EDGAR: the list of tickers, each company's submissions and XBRL company facts, https://www.sec.gov/search-filings/edgar-application-programming-interfaces |
| License | public (the SEC's privacy and security policy: information on sec.gov is public information and may be copied or further distributed without the SEC's permission; cite the SEC as the source). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/equities.md |

## Cite

U.S. Securities and Exchange Commission (SEC), EDGAR. Via the Energy Research Warehouse (ERW), table `equity_fundamentals_quarterly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. for example sec:0000003570, sec:0000004904, sec:0000007323; 243 distinct values (read 2026-11-27). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-27). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2007-09-30T00:00:00Z, latest 2026-09-30T00:00:00Z; 287 distinct values (read 2026-11-27). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -16998000000.0, highest 513773072000000.0; more than 5000 distinct values (read 2026-11-27). |
| `unit` | The unit of the row's value | none | Type: text. values: USD, count (read 2026-11-27). |
| `freq` | How long the interval of the row is | none | Type: text. values: P12M, P3M, P6M, P9M (read 2026-11-27). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: sec:edgar (read 2026-11-27). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.sec.gov/Archives/edgar/data/1001614/000100161411000033/0001001614-11-000033-index.htm, https://www.sec.gov/Archives/edgar/data/1001614/000100161411000040/0001001614-11-000040-index.htm, https://www.sec.gov/Archives/edgar/data/1001614/000100161412000009/0001001614-12-000009-index.htm; more than 5000 distinct values (read 2026-11-27). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-27T02:35:12Z (read 2026-11-27). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: utc time. earliest 2009-05-07T00:00:00Z, latest 2026-11-23T00:00:00Z; 1900 distinct values (read 2026-11-27). |
| `x_period_start` | The first day of the period of a duration line (revenue, net income, capex) | none (a date) | Unit: none (a date). Type: date. earliest 2006-10-01, latest 2026-07-01; 263 distinct values (read 2026-11-27). An empty cell: blank for an instant (debt, shares outstanding). |
| `x_months` | The months the duration covers as filed: 3, 6, 9 or 12 (a 10-Q's cash flow is often year to date) | month | Unit: month. Type: integer. values: 3, 6, 9, 12 (read 2026-11-27). An empty cell: blank for an instant. |
| `x_fy` | The fiscal year the filing gives the fact | year | Unit: year. Type: integer. values: 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027 (read 2026-11-27). An empty cell: blank when the filing gives none. |
| `x_fp` | The fiscal period the filing gives the fact (Q1, Q2, Q3, FY) | none | Type: text. values: FY, Q1, Q2, Q3, Q4 (read 2026-11-27). An empty cell: blank when the filing gives none. |
| `x_form` | The form of the filing (10-Q, 10-K or an amendment) | none | Type: text. values: 10-K, 10-K/A, 10-Q, 10-Q/A (read 2026-11-27). An empty cell: never blank. |
| `x_accession` | The filing's accession number on EDGAR | none | Type: text. for example 0000003570-11-000066, 0000003570-11-000087, 0000003570-12-000023; more than 5000 distinct values (read 2026-11-27). An empty cell: never blank. |
| `x_concept` | The us-gaap concept read for the line (the first of the line's list the filing holds) | none | Type: text. values: us-gaap:CommonStockSharesOutstanding, us-gaap:ElectricUtilityRevenue, us-gaap:LongTermDebt, us-gaap:LongTermDebtAndCapitalLeaseObligations, us-gaap:LongTermDebtNoncurrent, us-gaap:NetIncomeLoss, us-gaap:NetIncomeLossAvailableToCommonStockholdersBasic, us-gaap:PaymentsToAcquireOilAndGasProperty, us-gaap:PaymentsToAcquireOilAndGasPropertyAndEquipment, us-gaap:PaymentsToAcquireProductiveAssets, us-gaap:PaymentsToAcquirePropertyPlantAndEquipment, us-gaap:ProfitLoss, us-gaap:RegulatedAndUnregulatedOperatingRevenue, us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax, us-gaap:RevenueFromContractWithCustomerIncludingAssessedTax, us-gaap:Revenues, us-gaap:SalesRevenueGoodsNet, us-gaap:SalesRevenueNet (read 2026-11-27). An empty cell: never blank. |
| `x_ticker` | The company's ticker in equity_universe | none | Type: text. for example ACDC, AEE, AEP; 243 distinct values (read 2026-11-27). An empty cell: never blank. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capex_12m_usd` | not labelled in the codebook yet | USD | 6,861 |
| `capex_3m_usd` | not labelled in the codebook yet | USD | 5,621 |
| `capex_6m_usd` | not labelled in the codebook yet | USD | 4,836 |
| `capex_9m_usd` | not labelled in the codebook yet | USD | 4,945 |
| `long_term_debt_usd` | not labelled in the codebook yet | USD | 18,439 |
| `net_income_12m_usd` | not labelled in the codebook yet | USD | 7,979 |
| `net_income_3m_usd` | not labelled in the codebook yet | USD | 30,721 |
| `net_income_6m_usd` | not labelled in the codebook yet | USD | 5,815 |
| `net_income_9m_usd` | not labelled in the codebook yet | USD | 5,854 |
| `revenue_12m_usd` | not labelled in the codebook yet | USD | 7,378 |
| `revenue_3m_usd` | not labelled in the codebook yet | USD | 23,722 |
| `revenue_6m_usd` | not labelled in the codebook yet | USD | 5,335 |
| `revenue_9m_usd` | not labelled in the codebook yet | USD | 5,386 |
| `shares_outstanding` | not labelled in the codebook yet | count | 13,803 |
| `shares_outstanding_cover` | not labelled in the codebook yet | count | 10,569 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/equity_fundamentals_quarterly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
