# T1 audit: every Capital row of the five stored Thesis reports against the company's status

Chain 805, session 12410, 4 December 2026. Read from runs/c805/thesis/<run_id>.json (the stored reports; no database
written). "Report's Incumbents" is the same report's Incumbents tab: a ticker, or a kind that says public or listed.
"SEC" is the SEC's list of tickers held on the data machine (warehouse/raw/sec_edgar/company_tickers_exchange_20261203.json,
exchange-listed rows only: NYSE, Nasdaq, CBOE, TXSE), matched on the name without corporate suffixes. "Venture" says
whether the row's kind is a venture round (pre-seed, seed, a Series, venture). The new rule (warehouse/thesis/build.py
listed_rounds) drops a venture round for a listed company.

## Finding

One row of the 39 involves a venture round for a listed company: R3's "Series C, 150 USD million, SolarEdge, 2025"
(source S43, verifiedmarketreports.com). SolarEdge is listed by both tests (SEDG in R3's own Incumbents; SEDG on Nasdaq in
the SEC list). The new rule drops it. No other row is a venture round for a listed company; the one other venture row
(R2's Nira Energy Seed) is for a private company and stays.

Rows for listed companies that are not venture rounds (power purchase agreements, federal loans, a company's own
manufacturing investment, financing facilities) stay: a listed company can sign, borrow and invest.

Seen on the way, not a Capital row: R3's Incumbents tab gives Tigo Energy as "private"; the SEC list has it on Nasdaq
(TYGO). R3 is off the showcase.

## R1, 20261204T100301Z-02cf36, Datacenter grid access and time to power

| Company | Kind | Amount | Date | Report's Incumbents | SEC | Venture | New rule |
|---|---|---|---|---|---|---|---|
| Department of Energy | GRIP Program | 10.5 billion USD | 2022-2026 | no | no | no | kept |
| Department of Energy | Grid Innovation Program tranche | not confirmed | not disclosed | no | no | no | kept |
| Department of Energy | AI interconnection initiative | 30 million USD | not confirmed | no | no | no | kept |
| Department of Energy | Transmission Acceleration Grants Program | 10 million USD | not disclosed | no | no | no | kept |
| State of Texas | Federal loan for grid infrastructure | 3.26 billion USD | not confirmed | no | no | no | kept |
| Amazon | Power purchase agreement (Susquehanna) | not disclosed | not confirmed | public (AMZN) | not matched by name | no | kept |
| Meta | Power purchase agreement (Constellation) | not disclosed | not confirmed | public (META) | not matched by name | no | kept |
| Meta | Gas turbine construction funding | 3.2 billion USD | 2025 | public (META) | not matched by name | no | kept |
| Google | Power purchase agreement (TotalEnergies, PJM) | not disclosed | not disclosed | public (GOOGL) | not matched by name | no | kept |
| Google | Power purchase agreement (TotalEnergies, Malaysia) | not disclosed | not confirmed | public (GOOGL) | not matched by name | no | kept |
| Meta | Nuclear partnership agreements | estimate: 4 billion USD | not confirmed | public (META) | not matched by name | no | kept |

## R2, 20261204T100520Z-0b17c1, Interconnection software

| Company | Kind | Amount | Date | Report's Incumbents | SEC | Venture | New rule |
|---|---|---|---|---|---|---|---|
| GridUnity | Federal grant with cost share | 49.5 million USD federal; 49.5 million USD recipient | not confirmed | private | no | no | kept |
| Interconnection software developers (unspecified) | Federal grant | 10 million USD | not confirmed | no | no | no | kept |
| Distribution utilities | Federal grant | 2.1 million USD | not confirmed | no | no | no | kept |
| AI for Interconnection program participants | Federal grant | not confirmed | not disclosed | no | no | no | kept |
| Nira Energy | Seed | not disclosed | not confirmed | private | no | yes | kept |
| Nira Energy | Multiple rounds (total raised) | 66 million USD | not disclosed | private | no | no | kept |
| Pearl Street Technologies | Acquisition | not disclosed | not disclosed | private | no | no | kept |

## R3, 20261204T103130Z-e22561, Performance monitoring software for utility-scale solar plants

| Company | Kind | Amount | Date | Report's Incumbents | SEC | Venture | New rule |
|---|---|---|---|---|---|---|---|
| SolarEdge | Series C | 150 USD million | 2025 | public (SEDG) | SEDG on Nasdaq | yes | **dropped** |
| SolarZ | equity | 1.2 USD million | not confirmed | no | no | no | kept |

## R4, 20261204T122522Z-fdd20e, Life extension and uprate services for existing US nuclear plants

| Company | Kind | Amount | Date | Report's Incumbents | SEC | Venture | New rule |
|---|---|---|---|---|---|---|---|
| DOE Office of Energy Dominance Financing | Program launch | up to 80% of project cost (80 not confirmed) | not confirmed | no | no | no | kept |
| DOE Office of Energy Dominance Financing | Loan closed | not confirmed | not confirmed | no | no | no | kept |
| DOE Office of Energy Dominance Financing | Conditional loan commitment | 4.2 billion USD | not confirmed | no | no | no | kept |
| DOE Office of Energy Dominance Financing | Conditional loan commitment | 5 billion USD | not confirmed | no | no | no | kept |
| DOE | Conditional loan commitments | 17.5 billion USD | not confirmed | no | no | no | kept |
| Congress | Credit program | 6 billion USD | not disclosed | no | no | no | kept |
| DOE | Award | not confirmed | not confirmed | no | no | no | kept |
| Constellation Energy and Google | Power purchase agreement | not disclosed | not confirmed | both public (CEG; Google not in R4's Incumbents) | not matched as a pair | no | kept |
| Meta and Constellation Energy | Power purchase agreement | not disclosed | not confirmed | Constellation public (CEG) | not matched as a pair | no | kept |
| Amazon and Constellation Energy | Power purchase agreement | not disclosed | not confirmed | Constellation public (CEG) | not matched as a pair | no | kept |
| Meta and Vistra | Power purchase agreement | not disclosed | not confirmed | no | not matched as a pair | no | kept |

## R5, 20261204T122831Z-9ff98f, Gas turbine supply and services for new US power plants

| Company | Kind | Amount | Date | Report's Incumbents | SEC | Venture | New rule |
|---|---|---|---|---|---|---|---|
| Southern Company | federal loan | 26.5 billion USD | not disclosed | no | SO on NYSE | no | kept |
| Alliant Energy | federal loan | 5.1 billion USD | not disclosed | no | LNT on Nasdaq | no | kept |
| DOE Loan Programs Office portfolio | federal loans | 108 billion USD | not confirmed | no | no | no | kept |
| In-ERCOT Generation Loan Program (Texas) | state loan | not confirmed | not disclosed | no | no | no | kept |
| GE Vernova | private manufacturing investment | 160 million USD | not confirmed | public (GEV) | GEV on NYSE | no | kept |
| Siemens Energy | private manufacturing investment | 1 billion USD | not disclosed | public (ENR) | no (listed in Frankfurt) | no | kept |
| Fermi Inc. | equipment financing facility | 165 million USD | not confirmed | no | FRMI on Nasdaq | no | kept |
| Fermi Inc. | turbine warehouse financing | 500 million USD | not confirmed | no | FRMI on Nasdaq | no | kept |

Dates and amounts marked "not confirmed" or "not disclosed" are the report's own marks (a figure no fetched source holds,
or none given).
