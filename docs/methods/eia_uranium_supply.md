# Uranium made in the US, and the enrichment US reactors buy, by country

Table: `eia_uranium_supply_annual`. One row per measure and year, for the United States.

## Source

US Energy Information Administration (EIA), three publications, read from the files EIA links or serves. All are US government works, free to use with credit.

| What | EIA's publication | File | Years taken |
|---|---|---|---|
| Uranium concentrate production | Domestic Uranium Production Report (Annual), Table 3 | `https://www.eia.gov/uranium/production/annual/xls/uprodshiptbl3.xlsx` | 2011 to 2025 |
| Uranium concentrate production | Monthly Energy Review, Table 8.2 | `https://www.eia.gov/totalenergy/data/browser/csv.php?tbl=T08.02` | 1949 to 2010 |
| Enrichment services by country | Uranium Marketing Annual Report, Table 16, 2025 edition | `https://www.eia.gov/uranium/marketing/xls/umartable16figure15.xlsx` | 2021 to 2025 |
| Enrichment services by country | the same table, 2024 edition | `https://www.eia.gov/uranium/marketing/xls/umartable16figure15.xls` | 2020 |

Read on 22 December 2026 (UTC).

## What is measured

| Variable | Unit | What it is |
|---|---|---|
| `us_production` | `lb` | Pounds of uranium concentrate (U3O8) produced at US mills and in-situ plants in the year |
| `enrichment_from_<country>` | `SWU` | Enrichment services bought in the year by owners and operators of US civilian nuclear power reactors, by the country where the enriching was done: Russia, France, Germany, the Netherlands, the United Kingdom and the United States |
| `enrichment_foreign_total` | `SWU` | The same, all countries but the United States, as EIA totals it |
| `enrichment_total` | `SWU` | The same, all countries, as EIA totals it |

- A separative work unit (SWU) measures the effort of enriching uranium. It is not a weight of uranium.
- Concentrate and enrichment are two steps of the fuel chain, and their figures cannot be added or set against each other.
- The country is where the uranium was enriched. It says nothing of where the uranium was mined, or of which company sold the service.
- EIA gives production in thousand pounds from 2011 and in million pounds to two decimals before that, and enrichment in thousand SWU. The table multiplies them out and rounds nothing.
- EIA marks its production figures for 2002 and 2003 as estimates, rounded to avoid disclosing one company's data.

Where two editions of Table 16 give the same year, the newer one stands. In the four years both hold (2021 to 2024) every figure is the same.

## Figures EIA withholds

EIA prints W where a figure would disclose one company's data. Such a figure has no row here, and we do not write it as zero.

| Measure | Years withheld |
|---|---|
| US production of concentrate | 2020 |
| Enrichment from China | 2020 to 2025 |
| Enrichment from France | 2020 to 2022 |
| Enrichment from Germany | 2025 |
| Enrichment from a European country not named | 2020 to 2025 |
| Enrichment from a country not named | 2020 to 2025 |

Russia's figure is given in every year. The foreign total holds the withheld countries, so the countries named here add up to less than it: by 1.4 million SWU in 2025 and 2.5 million in 2020. That difference belongs to the withheld countries together, and cannot be given to any one of them.

## Check

- EIA's text for 2025 says US plants made about 2.1 million pounds, after 657,000 in 2024. The table holds 2,108,521 and 657,000.
- EIA's text for 2025 gives shares of the 13 million SWU bought: 23% from the United States, 26% from Russia, 18% from France, 14% from the United Kingdom and 8% from the Netherlands. The table gives 23.1%, 25.8%, 17.6%, 14.4% and 8.3%. EIA calls the last four shares of foreign-origin SWU, but they are shares of all SWU bought: of the foreign total alone, Russia's is 33.6%.
- In all 15 years that both production tables hold (2011 to 2025) they agree to the last digit of the coarser one.
- Foreign and US enrichment add up to EIA's total within 1,000 SWU in every year, and the three equal the rounded totals of EIA's summary table, held in `eia_uranium_marketing_annual`, in every year from 2020.
- The reading stops if a title, a unit, a year or a mark is not as expected, or if these sums or the two production tables disagree.

Russia's share of all enrichment bought, from the table: 22.8% in 2020, 27.8% in 2021, 24.0% in 2022, 27.2% in 2023, 20.1% in 2024 and 25.8% in 2025.

## What it leaves out

- Enrichment by country before 2020. EIA's earlier editions hold it, in an archive folder that EIA asks automated readers not to open. The totals by US and foreign origin go back to 2003 in `eia_uranium_marketing_annual`.
- The origin country of the uranium itself, which is another table of the same report.
- Prices, which are in `eia_uranium_marketing_annual`.
- Single plants. Production by plant and quarter is in `eia_uranium_production_quarterly`.
