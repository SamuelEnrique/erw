# How long each half of connecting a power project takes

Table: `interconnection_phases_annual`. One row per grid, year and measure. Grids: the United States, ERCOT and CAISO. Unit of the durations: months of 30.4375 days.

## Source

Lawrence Berkeley National Laboratory and GridTracker, *Queued Up: 2026 Edition*, the public data file, through the end of 2025. License: CC BY 4.0, with credit to Lawrence Berkeley National Laboratory and GridTracker.

## The two phases

- `request_to_agreement_...`: from the interconnection request to the signed interconnection agreement, by the year the agreement was signed.
- `agreement_to_operation_...`: from the signed agreement to commercial operation, by the year operation began.

Each has the median, the 25th and 75th percentiles and the number of projects. Only projects that finished the phase, and give both dates, are counted. Those still waiting, or withdrawn before the end of the phase, are not. The two medians are of different projects and do not add up to the whole wait.

## Whose figures

**The US medians, percentiles and sample sizes are Berkeley Lab's own**, read from its yearly tables. For 2025 they are 44.79 and 30.75 months, the 45 and 31 of its report.

**They cannot be counted again from the file's request rows alone.** We tried:

| 2025 | Berkeley Lab | Request rows alone |
|---|---|---|
| Request to agreement | 44.79 months, 498 projects | 38.44 months, 417 projects |
| Agreement to operation | 30.75 months, 142 projects | 29.50 months, 92 projects |

The first differs by more than six months. The reason is one grid operator, SPP. Berkeley Lab has its agreement dates, but the request rows leave them blank: 87 agreements of 2025, 80 of them four and a half years or more after the request. Berkeley Lab says that not all data behind these figures are public. It does list the durations themselves, project by project and without names, for 2018 to 2025. With SPP's durations added, the request rows give 45.47 and 30.75 months. The rest of the first difference is six requests in the rows that Berkeley Lab left out.

Over its listed durations we find Berkeley Lab's median and percentiles in every year from 2018 to 2025, to 0.05 month, and its sample size to one project. The table is not written if this fails. The years before 2018 rest on Berkeley Lab's word.

**ERCOT, CAISO, the median outside ERCOT and the counts by region** are ours, counted over those listed durations, so they start in 2018.

## The sample changes, and it matters

Counts by group stand beside each US year: ERCOT, CAISO, the other five grid operators together, and the West and the Southeast outside them. From 2018 they are `..._projects_<group>` and sum to the sample (one short for agreement to operation in 2020). Before 2018 Berkeley Lab lists no projects by region for single years, so `..._dated_requests_<group>` counts the request rows. That is a guide only: SPP is missing from it, and it does not sum to the sample.

- **ERCOT is fast, and a large part of the sample.** It has 26 percent of the agreements of 2018 and 43 percent of those of 2025. Its median hardly moves: 18 months in 2018, 22 in 2025. Outside ERCOT the median rose from 29 to 55 months. The US figure lies between two groups: only 59 of the 498 agreements of 2025 took within five months of the median.
- **The jump of 2025.** From 35 to 45 months in one year is partly the sample: with two groups far apart, a few projects move the middle a long way. Outside ERCOT the rise that year was from 50 to 55.
- **Some grids fall out.** The file has no agreement dates for PJM after 2022, for New York after 2023, or for the Southeast after 2023. MISO has no operation date for 2025. The other five grid operators carry most of the sample through 2012.
- **Agreement to operation is a small sample**, 33 to 175 projects a year, and moves up and down. Its rise is clear only over ten years or more.

## Coverage

No year with fewer than 30 projects is written. The US runs from 2004 for the first phase. For the second it has 2007, then 2010 to 2025; 2008 and 2009 have 23 and 22 projects. CAISO has 2021 and 2023 to 2025 for the first phase and none for the second. ERCOT has every year from 2018 for the first and from 2021 for the second.

PJM, MISO, New York, ISO New England and SPP are inside the national figures and have no row of their own.

## Two notes on Berkeley Lab's report

Its text gives 21 months from agreement to operation "in 2008". Its data file gives 20.76 for 2007 and 13.07 for 2008. We follow the data file. Its printed table of sample sizes by region sums to 519 agreements for 2025, against the 498 its median rests on; the report does not say why.
