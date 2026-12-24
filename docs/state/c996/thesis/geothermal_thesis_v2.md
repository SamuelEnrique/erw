# Next-generation geothermal in the United States: USD 2.1 billion of private money, 36 megawatts running, and the wells have begun to report
Geography United States | written 24 December 2026 | 144 sources cited | every figure is from a cited page or an ERW table; a figure marked † is worked out here from cited figures and shown in the appendix
The Energy Research Warehouse (ERW) takes no side on any company or security named here and gives no investment advice.

## Page 1. The niche on one page: 33 companies, USD 2,130.2 million† of private money on open pages, and one company holds 47.5%† of it

**The niche, by one rule.** A company is in this thesis when its product or project makes geothermal power from a resource that conventional practice could not find or could not use (an engineered reservoir, a closed loop, a hidden system found by a new method), or when it sells a tool, a service or a plant that such a project buys. It is *core* when it also shows work in the United States and private money on a page read for this thesis, and *edge* when one of those tests fails. That gives 33 companies, 14 core and 19 at the edge.

**The argument in five sentences.** The money has come: USD 2,130.2 million† of private rounds and offerings can be read on the companies' own pages and filings, and USD 3,218.7 million† was raised or committed in the twelve months to 24 December 2026. It is concentrated: Fervo Energy holds 47.5%† of the private money, 80.6%† of the twelve months' money and 87.5%† of the 1,204 MW† under contract to named buyers. The rock has begun to report: Fervo has published flow tests of 37 and 30 days at its two sites and the federal test site one of 26.8 days, one plant has run 6,200 hours without a fall in temperature, and no page gives a reservoir's decline over the life of a contract [S320, S323, S317]. The public market has already priced the leader three ways in seven months: USD 27.00 at the offering, USD 7.79 at the lowest close of the period a data vendor's page shows, and USD 17.64 on 23 December 2026 [S202, S106]. So the open questions are no longer whether money can be raised but what a kilowatt costs, whether a reservoir lasts, and whether anyone but the leader gets to build: each has a date, on page 17.

| What | Value | Unit | From |
|---|---|---|---|
| companies in the thesis, and of them core | 33, 14† | count | `charts/geothermal_2026_map_segments.csv` |
| private rounds and offerings with a sum in USD on an open page, all years | 2,130.2† | USD million | `charts/geothermal_2026_rounds_class.csv` |
| of it Fervo Energy | 1,012.6† | USD million | `charts/geothermal_2026_rounds_class.csv` |
| raised or committed in the twelve months, the niche | 3,218.7† | USD million | `charts/geothermal_2026_capital_category.csv` |
| under contract to named buyers, the niche | 1,204† | MW | `charts/geothermal_2026_contracts_buyers.csv` |
| in operation at Fervo Energy on 30 September 2026 | 36 | MW | [S202] |
| geothermal units started in the United States, 2001 to 2025 | 1,453.2† | MW nameplate | [T1] |
| expected cost of Fervo's first three blocks | 7,000 | USD per kW | [S14] |
| value of Fervo's shares at the close of 23 December 2026 | 5,204.2† | USD million | [S202, S106] |

Data: `charts/geothermal_2026_niche_scoreboard.csv`

**What the numbers mean.** Private money is the *first tier*: venture equity rounds and Form D offerings with a sum in US dollars on the round's own page or filing, each dollar once (page 8); what the press reported stands apart, in the annex. The megawatts under contract include Zanskar's 100 MW of hydrothermal power found by a new method; without it the sum is 1,104 MW†.

**For someone deciding.** Three facts and no view: where the money is (one developer), what has been measured (weeks of flow, not years), and what the market paid (a range of more than three to one inside 2026).

Sources: [S14, S106, S201, S202, S317, S320, S323, T1].

## Page 2. By kind of reader: three readers, 17 pages, 34 data files

| If you write | Start with | Then | The files that load without this page |
|---|---|---|---|
| A first cheque (pre-seed to Series A) | Page 10, the first check: 14 companies, what each sells and to whom, and the supplier's market in wells and dollars | Page 16's supplier's chain; page 9 (who else is on the cap table); the cards on page 12 | `geothermal_2026_firstcheck_table.csv`, `geothermal_2026_wells_market.csv`, `geothermal_2026_rounds_investor.csv` |
| Growth or infrastructure capital | Page 6 (the one exit, Fervo's value at each round) and page 7 (its capital stack) | Page 14 (contract terms and price floors), page 15 (one kilowatt worked through), page 13 (what old plants sell for) | `geothermal_2026_fervo_value.csv`, `geothermal_2026_fervo_stack.csv`, `geothermal_2026_unit_model.csv`, `geothermal_2026_contracts_floor.csv` |
| A market map | Page 3 (one scope rule, a count and a sum in every box, the companies left out) | Page 8 (seven classes of round, by year and company), page 12 (one row a company) | `geothermal_2026_companies_key.csv`, `geothermal_2026_rounds_class.csv`, `geothermal_2026_segments_year.csv`, `geothermal_2026_sources_list.csv` |

Every data file opens with comment lines that begin with `#`, then one header row. Every source id in every file resolves in `geothermal_2026_sources_list.csv`. `sums.py`, beside this file, rebuilds each file and prints each figure marked †.

Data: `charts/geothermal_2026_sources_list.csv`

**For someone deciding.** Read the page for your kind first, then page 17, which lists what no page gives.

Sources: the data files named above.

## Page 3. The map: 33 companies in seven segments, and 67.9%† of the private money sits with those that build and run the wells

**The scope rule, again, and how it bites.** In: power from a resource that conventional practice could not find or use, or what such a project buys. Core: that, with US work and private money on a page read. Three consequences. Zanskar is core because its method is new, though its resource is hydrothermal; its megawatts are marked wherever they enter a sum. Heat for buildings and lithium from brine are at the edge: they share investors, rigs and the word, not the product. A company with awards and no private money on a page read is at the edge until a round appears.

| Segment of the chain | Companies | Core | Edge | First tier, all years, USD million† | Of it 2026† |
|---|---|---|---|---|---|
| Find the resource | 3 | Zanskar, Ignis Energy | TLS Geothermics | 158.6 | 115.0 |
| Drill, complete and measure | 7 | GA Drilling, Hephae Energy Technology, Eden GeoPower | TerraFerno, TerraWave Energy, Ozark Integrated Circuits, Teverra | 103.9 | 33.5 |
| Build and run the wells | 10 | Fervo Energy, Mazama Energy, Quaise Energy, XGS Energy, Eavor Technologies, Rodatherm Energy, GreenFire Energy | 400C Energy, AlterG Resources, Criterion Energy Partners | 1,445.8 | 314.3 |
| Convert and store | 3 | Critical Energy, Sage Geosystems | Quidnet Energy | 129.0 | 97.0 |
| Reuse old wells | 4 | none | Gradient Geothermal, Geothermix, ICE Thermal Harvesting, CeraPhi Energy | 0.0 | 0 |
| Minerals beside power | 2 | none | Controlled Thermal Resources, EnergySource Minerals | 100.0 | 0 |
| Heat for buildings | 4 | none | Bedrock Energy, Dandelion Energy, Darcy Solutions, Dig Energy | 192.9 | 24.0 |
| All | 33 | 14 companies | 19 companies | 2,130.2 | 583.8 |

Data: `charts/geothermal_2026_map_segments.csv`, `charts/geothermal_2026_segments_year.csv`, `charts/geothermal_2026_companies_key.csv`

**The same money by year.**

| Segment, USD million† | to 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | undated | all |
|---|---|---|---|---|---|---|---|---|---|
| Find the resource | 0 | 0 | 0 | 0 | 30.0 | 13.6 | 115.0 | 0 | 158.6 |
| Drill, complete and measure | 0 | 0 | 8.0 | 12.0 | 6.3 | 0 | 33.5 | 44.1 | 103.9 |
| Build and run the wells | 0 | 40.0 | 0 | 0 | 409.3 | 500.0 | 314.3 | 182.3 | 1,445.8 |
| Convert and store | 10.0 | 12.0 | 0 | 0 | 10.0 | 0 | 97.0 | 0 | 129.0 |
| Reuse old wells | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| Minerals beside power | 0 | 0 | 0 | 100.0 | 0 | 0 | 0 | 0 | 100.0 |
| Heat for buildings | 32.7 | 31.0 | 69.7 | 8.5 | 0 | 12.0 | 24.0 | 15.0 | 192.9 |
| All | 42.7 | 83.0 | 77.7 | 120.5 | 455.6 | 525.6 | 583.8 | 241.4 | 2,130.2 |

A sum of 0.0 means no round with a sum in US dollars on an open page, not no money: the four companies that reuse old wells show awards and one project facility, and no venture sum. The toolmakers' 4.9%† of the whole is 9.3%† once Fervo's money is set aside; page 8 says how much of that small share is the way rounds are classed and how much is the companies' size.

**Who buys.** Power: Google (from Fervo and Quaise); Shell, Southern California Edison, NV Energy, Clean Power Alliance, Desert Community Energy and Calchoice (from Fervo); Amazon through NV Energy (from Zanskar). Meta's agreements with XGS Energy and Sage Geosystems are not power contracts (page 14). Tools and services: the developers, of whom one has blocks under construction (page 10).

**Looked at and left out, 19 names.** Their pages could not be read or do not answer: EarthBridge Energy, Mantle Energy, Endurance Energy, Brightcore Energy, Strada Global. On the Department of Energy's list of 21 projects with no private money on a page read: Oriah Geothermal, GeoAlaska, DAVINCI EP (a hydrothermal reservoir). No round or investor on a page read: Exceed Geo Energy, Geothermal Strategy Partners. No work in the United States on its site: Celsius Energy, Canopus Drilling Solutions, Borobotics. No longer in geothermal drilling, or no longer found: HyperSciences, Particle Drilling, Foro Energy. An investor, not a startup: Baseload Capital. Earlier names of companies that are in: Petrolern (now Teverra) and Transitional Energy (folded into Gradient Geothermal).

Data: `charts/geothermal_2026_companies_leftout.csv`

**For someone deciding.** The map is a floor: a company is missing when its pages could not be read or showed no US work. A box with few names and little money is small on the pages, which is evidence about the pages first and the market second.

Sources: [S27, S217] and the cards on page 12.

## Page 4. Contracts run ahead of plant: 1,204 MW† under contract against 1,453.2 MW† started in the 25 years to 2025

From 2001 to 2025 the United States started 106 geothermal units with 1,453.2 MW† of nameplate; the largest year was 2009, with 209.8 MW [T1]. In 2026 to November one unit of 43.0 MW started [T4]. Against that, the companies of this thesis hold 1,204 MW† of contracts with named buyers, 82.9%† of a quarter century's additions, and one contract, Fervo's 396 MW for Google, is 1.89 times† the best year on record [S14, T1].

The queue shows why the gap matters. Of the requests for a grid connection that entered from 2001 to 2020 in the West and CAISO, 6.7%† of the megawatts are operating and 86.3%† were withdrawn [T2].

| Entered | Requests | MW requested | MW operating | MW withdrawn | MW still open |
|---|---|---|---|---|---|
| 2001 to 2005 | 12 | 1,072.0 | 25.0 | 1,047.0 | 0 |
| 2006 to 2010 | 49 | 2,433.0 | 61.3 | 2,333.2 | 38.5 |
| 2011 to 2015 | 29 | 1,141.3 | 53.8 | 1,029.6 | 58.0 |
| 2016 to 2020 | 25 | 892.0 | 230.5 | 369.2 | 292.3 |
| 2021 to 2024 | 34 | 2,657.6 | 0 | 1,628.3 | 1,029.3 |
| 2025 | 26 | 3,451.2 | 0 | 20.0 | 3,431.2 |

Data: `charts/geothermal_2026_queue_entered.csv`, `charts/geothermal_2026_additions_annual.csv`

In 2025 alone 26 requests for 3,451.2 MW entered, 1.27 times† the operating fleet of 2,713.9 MW† [T2, T4]. Two states, California and Nevada, hold 93.3%† of that fleet [T4].

Wires are a term of the contract, not a detail. Fervo holds about 300 MW of interconnection and transmission rights for its next project at Cape Station, short of the 396 MW contracted to Google [S202]; and it is renegotiating the delivery of some earlier Phase II contracts toward the early 2030s [S202].

**For someone deciding.** Most geothermal megawatts that asked for a connection were never built. The contracts of 2026 have stronger buyers, dates and damages (page 14): a reason they may differ, not a proof. The first dated test is 1 January 2027, when two more blocks at Cape Station are due.

Sources: [S14, S202, T1, T2, T4].

## Page 5. The wells have begun to report: five published flow tests, the longest 37 days, and 6,200 hours of plant operation

No page read for this thesis gives the output of an engineered reservoir over years. Pages do give tests, set out here with who reports each.

| Site | Who reports it | When | Days | Flow | Temperature | Result | Source |
|---|---|---|---|---|---|---|---|
| Utah FORGE, the federal test site in Utah | the project's staff at the University of Utah | July 2023 |  | 7 gallons a minute produced, 3% to 5% of the injection |  | before stimulation with proppant | [S317] |
| Utah FORGE | the University of Utah | April 2024 | 9 hours | up to 344 gallons a minute produced for up to 630 injected | about 139 C (282 F) | fluid efficiency 62% in the staff's paper | [S316, S317] |
| Utah FORGE | the project's staff; raw data filed with the Department of Energy | 8 August to 4 September 2024 | 26.8 | about 378 gallons a minute (26.5 kg/s) at the end | 385 F (196 C) | production efficiency 90% | [S317, S318] |
| Utah FORGE | the Department of Energy | from August 2026 |  | not given | not given | an extended circulation test begun; no result on the page | [S319] |
| Fervo Energy, Project Red, Nevada | the company's founders, in a preprint not peer reviewed | April and May 2023 | 37 | up to 63 litres a second | up to 336 F | peak of 3.5 MW electric equivalent | [S320] |
| Fervo Energy, Project Red, in operation | the company, in a paper of September 2024 | October 2023 to September 2024 |  | not given | 341.7 F at the start, 346.8 F in September 2024 | no thermal decline over the first 6,200 hours, by the company | [S323] |
| Fervo Energy, Cape Station, well Frisco 2-P | the company, in a paper of September 2024 | July and August 2024 | 30 | 120 kg/s at the start, about 93 kg/s after the first day | rising through the test | peak over 12 MW, sustained 8 to 10 MW, estimated from the flow; no artificial lift | [S323] |

Data: `charts/geothermal_2026_wells_tests.csv`, `charts/geothermal_2026_wells_ladder.csv`

**What they show.** At the federal test site in Utah, produced flow rose from 7 gallons a minute in July 2023 to about 378 gallons a minute (26.5 kg/s) at 385°F at the end of a 26.8-day test in 2024, at a production efficiency of 90% [S317]. That is a public result by a party with nothing to sell, at under a third of the next flow. At Cape Station, at Milford in the same state [S201], Fervo's well Frisco 2-P began at 120 kg/s and levelled at about 93 kg/s over 30 days, with a peak of over 12 MW and a sustained 8 to 10 MW estimated from the flow [S323]. The national laboratory then raised its modelled flow a well to 90 kg/s in its moderate case and 120 kg/s in its advanced case, on that test [S327]. At Project Red in Nevada the plant came online at 341.7°F and was producing at 346.8°F eleven months later, with no thermal decline over 6,200 hours [S323].

**What they do not show.** Each company figure is its own, in papers by its founders that are not peer reviewed [S320, S323]. Thirty days is not fifteen years. A further long test began at the federal site in August 2026 and its page gives no result [S319]. Drilling has moved faster than flow has been proven: 71 and 58 days for Fervo's first two horizontal wells, 35 for the first at Cape, under 20 for later ones [S323], and 21 days to nearly 19,500 feet of measured depth in a 460°F resource in 2026 [S38]. Mazama's reservoir at 629°F and Rodatherm's loop near Milford have made no power yet [S216, S230].

**For someone deciding.** The evidence for an engineered reservoir is now weeks of flow at commercial rates at one company's site and a month at a third of that rate at a public one. The fact that would change the picture is a year of output from Cape Station's first block, which began commercial operation on 30 September 2026 [S14]; the ERW's monthly table of plant output ends in December 2025, before it started.

Sources: [S14, S38, S201, S216, S230, S316, S317, S318, S319, S320, S323, S327].

## Page 6. The one exit: Fervo's shares were worth USD 286.2 million† at the start of 2024, USD 7,939.7 million† at the offering and USD 5,204.2 million† on 23 December 2026

Fervo Energy completed its initial public offering on 14 May 2026: 80,500,000 Class A shares at USD 27.00, gross USD 2,173.5 million†, net USD 2,031.2 million, under a prospectus dated 12 May 2026 [S202, S201]. A reverse split of 0.7194 for 1 was effected the same day in connection with the offering, and all preferred stock converted [S202, S201]. Centaurus Capital had given notice on 28 April 2026 that it would exercise its warrant in full and did so on 13 May 2026; no warrants remain [S202].

| When | Shares, thousand | Price a share, USD | Value of all shares, USD million† | Basis | Source |
|---|---|---|---|---|---|
| 1 January 2024 | 113,109 | 2.53 | 286.2 | shares before the split; the Series C-1 price, the last before the Series D | [S201] |
| 31 December 2024 | 235,928 | 5.2812 | 1,246.0 | shares before the split; the Series D-3 price of December 2024 | [S201] |
| 31 December 2025 | 293,141 | 8.1716 | 2,395.4 | shares before the split; the Series E-1 price of December 2025 | [S201] |
| before the offering, at USD 27.00 | 213,562 | 27.0 | 5,766.2 | shares after the split, without the offering's 80,500,000 | [S201, S202] |
| after the offering, at USD 27.00 | 294,062 | 27.0 | 7,939.7 | shares after the split, both classes, with the underwriters' option | [S201, S202] |
| lowest close of the period the data vendor's page shows (14 October to 23 December 2026) (2026-11-05) | 295,021 | 7.79 | 2,298.2 | shares outstanding on 5 November 2026 | [S202, S106] |
| close on the day the lock-up ended (2026-11-09) | 295,021 | 11.38 | 3,357.3 | shares outstanding on 5 November 2026 | [S202, S106] |
| close (2026-12-23) | 295,021 | 17.64 | 5,204.2 | shares outstanding on 5 November 2026 | [S202, S106] |

Data: `charts/geothermal_2026_fervo_value.csv`, `charts/geothermal_2026_fervo_shareprice.csv`

**How to read the table.** Each row multiplies all shares outstanding by one price: the latest preferred series' before the offering, the market's after. These are sums made here, not valuations anyone stated, and they leave out options over 45,047,677 shares at about USD 1.75 before the split [S201]. On them the company's value rose 4.35 times† in 2024, 1.92 times† in 2025 and 2.41 times† from the end of 2025 to the offering price before new money.

**What each series holds now.** Set on the listed share's basis, the Series E-1 of December 2025 cost USD 11.36† a share: 1.55 times† at USD 17.64, 0.69 times† at the low of USD 7.79 and 1.00 times† at USD 11.38, the close on 9 November 2026, the day the lock-up ended for holders of about 99.0% of the stock and options [S202, S106]. The Series D-3 of December 2024 cost USD 7.34†, the Series C-1 USD 3.52†, the Series B USD 1.60† and the Series A USD 1.07†: 2.40, 5.01, 11.03 and 16.49 times† at USD 17.64.

**Value against what is built.** Shares at USD 17.64, less cash of USD 1,916.5 million, plus debt of USD 317.5 million and project preferred interests of USD 219.5 million, give USD 3,824.7 million†, or USD 3.63 million† a contracted megawatt (shares of 5 November, balance sheet of 30 September 2026) [S202]. Revenue in the quarter to 30 September 2026 was USD 116 thousand, which the report relates to ancillary fees for rights to geothermal production [S202].

**Two statements about litigation, dated.** A short seller published a report on 6 October 2026 [S23]. A plaintiffs' law firm's page describes a class action, Nikolov v. Fervo, filed in November 2026 in the Southern District of Texas [S17]. The quarterly report for 30 September 2026 says the company is party to no material legal proceedings [S202].

The five holders the prospectus's table gives are Devon Energy (17.4% before the offering), Capricorn Investment Group (16.6%), DCVC (8.8%), Breakthrough Energy Ventures (6.8%) and Centaurus Capital (6.2%) [S201]. Whether Google, its largest customer, also holds shares is reported elsewhere; not on a page open to us (annex, R14).

**For someone deciding.** The exit is one company's price path; it is not evidence that a toolmaker or a second developer can list. Every series was above cost on 23 December 2026 and the last one was below cost six weeks earlier.

Sources: [S17, S23, S106, S201, S202].

## Page 7. The capital of twelve months: USD 3,218.7 million†, 80.6%† of it Fervo's, and the private rounds (USD 583.8 million†) now exceed project debt (USD 461.4 million†)

| Category | Who and what | USD million | Date | Source |
|---|---|---|---|---|
| listed shares | Fervo Energy, initial public offering | 2,173.5 | 2026-05-14 | [S202] |
| project debt | Fervo Energy, credit facility for Cape Station Phase I | 421.4 | 2026-03-06 | [S201, S202] |
| project debt | Zanskar, development capital facility | 40.0 | 2026-04-16 | [S237] |
| private rounds and offerings | Quaise Energy, Form D offering (equity) | 179.3 | 2026-06-30 | [S336, S337] |
| private rounds and offerings | Mazama Energy, new capital with a Series B | 135.0 | 2026-09-17 | [S216] |
| private rounds and offerings | Zanskar, Series C | 115.0 | 2026-01 | [S237] |
| private rounds and offerings | Sage Geosystems, Series B | 97.0 | 2026-01-21 | [S210] |
| private rounds and offerings | Bedrock Energy, financing (heat for buildings) | 24.0 | 2026-11-16 | [S267] |
| private rounds and offerings | TerraWave Energy, a raise by its newsroom's headlines | 22.0 | 2026-12 | [S339] |
| private rounds and offerings | Hephae Energy Technology, Form D offering less converted SAFEs | 11.5 | 2026-06-30 | [S263] |
| federal commitment, not closed | Department of Energy to Fervo Energy, a loan of up to this sum | 4,800.0 | 2026-12-16 | [S1, S2] |

Data: `charts/geothermal_2026_capital_category.csv`

Listed shares were 67.5%† of the niche's twelve months, private rounds and offerings 18.1%† and project debt 14.3%†. The largest sum on the page is not in the total: the Department of Energy's conditional commitment to lend Fervo up to USD 4,800 million, which is 1.49 times† everything the niche raised. Fervo's own filing gives it as up to USD 4.8 billion, of which USD 4.3 billion for eligible project costs and up to USD 500 million for capitalised interest [S1]; the agency's page gives USD 4.3 billion [S2]. The two figures are the same commitment with and without interest. It is conditional on technical, legal, environmental and financial conditions [S2].

**Fervo's capital in one table.**

| Layer | Item | USD million | Source |
|---|---|---|---|
| corporate equity | Series A and A-1 preferred stock, carrying value | 13.1 | [S201] |
| corporate equity | Series B preferred stock, carrying value | 28.3 | [S201] |
| corporate equity | Series C preferred stock, carrying value | 140.8 | [S201] |
| corporate equity | Series D preferred stock, carrying value | 379.2 | [S201] |
| corporate equity | Series E-1 preferred stock, carrying value | 461.4 | [S201] |
| corporate equity | Series E-2, on Centaurus Capital's exercise of its warrant, cash paid | 18.8 | [S202] |
| corporate equity | initial public offering, gross | 2,173.5 | [S202] |
| corporate debt | Mercuria credit facility, commitment | 100.0 | [S202] |
| project equity | Catalyst, preferred units of Cape Phase I | 100.0 | [S201, S202] |
| project equity | Centaurus, junior preferred units of Cape Phase I | 75.0 | [S201, S202] |
| project debt | XRC facility | 145.6 | [S202] |
| project debt | Project Granite facility, commitments | 421.4 | [S202] |
| public money | Department of Energy grant, reimbursement-type | 23.1 | [S202] |
| public money | two Department of Energy selections, about this sum in all | 20.0 | [S202] |
| federal loan, not closed | conditional commitment: USD 4,300 million for eligible project costs and up to USD 500 million for capitalised interest | 4,800.0 | [S1, S2] |

Data: `charts/geothermal_2026_fervo_stack.csv`

**Three figures for the same preferred stock, reconciled.** USD 830.3 million† is the gross proceeds of the Series D (USD 368.3 million) and Series E (USD 462.0 million) [S201]. USD 1,022.9 million is the carrying value of all preferred stock at the end of 2025 [S201]. USD 1,012.6 million† is this thesis's first-tier figure: Series A to C at carrying value (USD 182.3 million†) plus the two gross figures; with Fervo's Form D offerings of 2021 and 2022 in their place it would be USD 994.8 million†. The Series D's carrying value of USD 379.2 million† is above its gross proceeds because two of its parts came from a converted note and a converted SAFE. The prospectus's own round figure, about USD 1.2 billion of corporate-level capital at the end of 2025, is not itemised in the passage read [S201].

**What sits ahead of the shareholder at the first project.** Cape Station Phase I carries USD 175.0 million of project preferred equity, on which about USD 139.0 million and USD 122.0 million of distributions are owed, and after them a royalty of USD 5.00 per MWh to Centaurus; its units take 60% of distributions until USD 75.0 million is returned, then 53.6% until a 12.5% return, then 20.0% [S202]. The Project Granite facility of about USD 421.4 million has nine lenders, a margin of 3.0% over SOFR and a maturity of 31 March 2031 [S201, S202]. Capital spending was USD 656.0 million in nine months and is expected at USD 450 to 500 million in the fourth quarter [S202, S14].

**For someone deciding.** The niche's capital is one company's balance sheet plus seven private raises. Whether the federal loan closes, and on what terms, decides how much of the next gigawatt needs equity at all; the date set for Fervo to elect the expansion's part is 30 September 2027 [S148].

Sources: [S1, S2, S14, S148, S201, S202, S216, S237, S263, S267, S336, S337, S339].

## Page 8. Private rounds: 75 rows in seven classes, USD 2,130.2 million† in the first tier, USD 583.8 million† of it in 2026

**The classes, one line each.**

| Class | What it is | Rows | With a sum in USD | USD million† |
|---|---|---|---|---|
| venture equity | money for a stake in a private company, in a round, a raise or one named investor's cheque, with or without a sum, whoever the investor is | 37 | 27 | 1,834.8 |
| Form D offering | a sale of securities notified to the SEC on Form D: a sum sold and a date of first sale, no series and no investor | 12 | 12 | 506.7 |
| strategic investment | a stake or a commitment by one named company or state fund whose page gives no sum in USD; never in a total | 6 | 0 | 0 |
| grant or award | public money that buys no shares: a grant, an award, a selection for negotiation, or funding an agency announces | 12 | 10 | 39.3 |
| project finance | money raised at the level of a project: project preferred equity or a project credit facility | 4 | 4 | 786.4 |
| listed equity | shares sold to the public, or a merger agreed with a listed shell | 2 | 1 | 2,173.5 |
| debt | a note or convertible note of the company itself | 2 | 2 | 255.0 |
| All |  | 75 | 56 |  |

Data: `charts/geothermal_2026_rounds_class.csv`

**One rule for a corporate investor's cheque.** Where a page gives a sum in US dollars for a named company's stake in a private company, the row is venture equity and is counted, whoever the investor is: Nabors in Sage (2021), GA Drilling (2022) and Quaise (2026), Stellantis in Controlled Thermal Resources (2023), Hunt Energy Network in Quidnet (2024). Where the page gives no sum in US dollars, the row is a strategic investment and is in no total. So no total moves if a reader reclasses a row.

**The first tier** is venture equity plus Form D offerings with a sum in US dollars, each dollar once: 35 rows, 26 of venture equity (USD 1,799.8 million†) and 9 Form D offerings (USD 330.5 million†). Four rows with a sum, USD 204.9 million† together, are kept out because they may repeat money already counted: Fervo's two Form D offerings of 2021 and 2022 (its Series B and C are counted from the prospectus), Bedrock's Form D of 2022, and Nabors's USD 35 million in Quaise, which its own page calls part of the Series B. For Quaise the total takes the Form D offering alone: USD 179.3 million sold by 2 September 2026, first sale 30 June 2026, no series and no investor named on the filing [S336, S337]. No page read says the offering is the Series B; the round's name and lead are reported elsewhere; not on a page open to us (annex, R1 and R2). Hephae's offering of 2026 is counted less the USD 6.3 million of SAFEs it converted [S263].

| Year | First tier, USD million† | Rows counted | Of it Fervo† | Without Fervo† | Venture equity† | Form D† | Venture rounds with no sum in USD |
|---|---|---|---|---|---|---|---|
| 2017 | 1.0 | 1 | 0.0 | 1.0 | 0.0 | 1.0 | 0 |
| 2018 | 3.6 | 1 | 0.0 | 3.6 | 0.0 | 3.6 | 0 |
| 2019 | 16.1 | 1 | 0.0 | 16.1 | 0.0 | 16.1 | 0 |
| 2020 | 22.0 | 2 | 0.0 | 22.0 | 10.0 | 12.0 | 0 |
| 2021 | 83.0 | 3 | 0.0 | 83.0 | 52.0 | 31.0 | 1 |
| 2022 | 77.7 | 2 | 0.0 | 77.7 | 8.0 | 69.7 | 4 |
| 2023 | 120.5 | 3 | 0.0 | 120.5 | 120.5 | 0.0 | 1 |
| 2024 | 455.6 | 6 | 368.3 | 87.3 | 449.3 | 6.3 | 0 |
| 2025 | 525.6 | 4 | 462.0 | 63.6 | 525.6 | 0.0 | 1 |
| 2026 | 583.8 | 7 | 0.0 | 583.8 | 393.0 | 190.8 | 1 |
| undated | 241.4 | 5 | 182.3 | 59.1 | 241.4 | 0.0 | 0 |
| All | 2,130.2 | 35 | 1,012.6 | 1,117.6 | 1,799.8 | 330.5 | 10 |

Each row is rounded on its own, so a column can sum 0.1 away from the 'All' row.

Data: `charts/geothermal_2026_rounds_year.csv`

**Undated money.** USD 241.4 million† has no date on its page: Fervo's Series A to C (the prospectus's table gives no date of sale), GA Drilling's round of USD 44.1 million (USD 24.7 million of fresh money and USD 19.4 million of converted SAFEs) [S338] and Darcy Solutions' Series B of about USD 15 million [S276]. Ten venture rounds have no sum in US dollars at all, among them Eavor's round of 2023, whose page writes $182 million and names no currency [S227], and XGS Energy's Series B of 2026 [S212]. A headline of 27 March 2025 on an investor's page, "XGS Energy Secures $13M", does not say what kind of money it is and is in no total [S214].

By company (table on page 12; `charts/geothermal_2026_rounds_company.csv`), 18 have a counted row and 15 none.

**How much of the toolmakers' small share is real.** Drill, complete and measure holds USD 103.9 million†, 4.9%† of the first tier. Part is classing: Hephae's rounds appear only as Form D filings, TerraFerno's round has no sum on a page open to us, and Ozark and Teverra show public money only. Part is real: the largest sum in the segment is USD 44.1 million, under a tenth of Fervo's Series E.

**For someone deciding.** Quote the first tier with its definition, or quote a row. A year's figure is a floor: 2023 leaves out Eavor's round, 2026 leaves out XGS Energy's. The annex gives what the press reported for the same rounds and what each year becomes if those reports are taken.

Sources: [S201, S212, S214, S227, S263, S276, S336, S337, S338] and `charts/geothermal_2026_rounds_class.csv`.

## Page 9. The investors: 101 names, 12 of them in two or more companies, and a drilling contractor in four

**One rule.** An investor counts for a company when a round's page names it, or when its own portfolio page lists the company; for a public funder the second door is the agency's own list or the company's filing.

| Investor or funder | Companies | By a round's page | By its own list | Which | Sources |
|---|---|---|---|---|---|
| US Department of Energy | 16 | 6 | 10 | Ozark Integrated Circuits; 400C Energy; Gradient Geothermal; Geothermix; ICE Thermal Harvesting; Darcy Solutions; Fervo Energy; Quaise Energy; Mazama Energy; GreenFire Energy; TLS Geothermics; AlterG Resources; Zanskar; XGS Energy; Ignis Energy; Teverra | [S202, S216, S217, S253, S254, S262, S277, S281, S296] |
| Nabors Industries | 4 | 4 | 0 | Ignis Energy; GA Drilling; Quaise Energy; Sage Geosystems | [S207, S220, S244, S297, S332] |
| Underground Ventures | 4 | 0 | 4 | GA Drilling; Hephae Energy Technology; Critical Energy; TerraFerno | [S241] |
| Grantham Foundation | 3 | 3 | 0 | Zanskar; Eden GeoPower; Rodatherm Energy | [S231, S236, S247] |
| ARPA-E | 2 | 2 | 0 | Eden GeoPower; Quidnet Energy | [S246, S248, S249, S303] |
| Breakthrough Energy Ventures | 2 | 2 | 0 | Fervo Energy; Quidnet Energy | [S201, S205, S302] |
| Centaurus Capital | 2 | 2 | 0 | Fervo Energy; Mazama Energy | [S201, S216] |
| Evok Innovations | 2 | 2 | 0 | Rodatherm Energy; Quidnet Energy | [S231, S302] |
| Helmerich & Payne | 2 | 2 | 0 | Eden GeoPower; GreenFire Energy | [S233, S247, S329] |
| Safar Partners | 2 | 2 | 0 | Zanskar; Quaise Energy | [S218, S236] |
| TechEnergy Ventures | 2 | 2 | 0 | Eden GeoPower; Rodatherm Energy | [S231, S247] |
| Aligned Climate Capital | 2 | 1 | 1 | Darcy Solutions; XGS Energy | [S211, S276] |

Data: `charts/geothermal_2026_investors_multi.csv`, `charts/geothermal_2026_rounds_investor.csv`

**The public funder is the most frequent backer.** The Department of Energy is on the record of 16 of the 33 companies, six through a selection or award on a round's page and ten through its list of 21 September 2026, a filing or a company's page [S27, S217, S202].

**The most frequent private name is a drilling contractor.** Nabors Industries, "a global provider of drilling and drilling-related services for land-based and offshore oil and natural gas wells", says it has invested in venture opportunities in geothermal among other fields [S332]. A round's page names it at Sage Geosystems (USD 10 million of the USD 12 million of 2021) [S207], GA Drilling (USD 8 million, 2022) [S244], Ignis Energy (Series A) [S297] and Quaise Energy (USD 35 million, 2026) [S220]. Helmerich & Payne, which "provides drilling solutions and technologies for oil and gas exploration and production companies", bought USD 18.2 million of geothermal investments in five companies in its 2022 year, liquidated one for USD 27.1 million in its 2025 year and held USD 9.1 million at 30 September 2026 [S329, S330, S331]. Twelve of the 33 companies have an oil and gas name on a round's page.

**Financial investors repeat less.** Underground Ventures lists four of the 33 on its portfolio page [S241]. The Grantham Foundation is named in three rounds; a Grantham family trust in Quidnet's is a separate vehicle and is not joined to it [S302].

**For someone deciding.** The list is a floor: a round on a host that could not be read adds no name. It shows the kind of money, not its weight: public selections, then oilfield service companies, then a short list of climate and energy funds.

Sources: [S27, S202, S207, S217, S220, S241, S244, S297, S302, S329, S330, S331, S332].

## Page 10. The first check: 14 companies at or before a Series A, USD 155.5 million† of private money among six of them, and a market of 64 to 80 wells†

| Company | What it sells | To whom | Last round on an open page | Private money, USD million† | Public awards, USD million† | Sources |
|---|---|---|---|---|---|---|
| Ignis Energy | proven geothermal sites, picked by its prospecting software | developers and power buyers; none named | USD 13.6 million, 2025-06-10 | 13.6 | 0.0 | [S294, S295] |
| TLS Geothermics | exploration projects placed by three in-house tools | none named | no sum in USD, 2022 | 0.0 | 0.0 | [S217, S306] |
| GA Drilling | NexTitan, a downhole drive tool for hard rock | drillers of hard, hot rock; partner of 400C Energy in Utah | USD 44.1 million, undated on its page | 52.1 | 0.0 | [S243] |
| Hephae Energy Technology | measurement-while-drilling tools for wells above 210 C | not on a page open to us | USD 17.8 million, 2026-06-30 | 17.8 | 0.0 | [S241] |
| Eden GeoPower | electrical stimulation of a reservoir, in place of hydraulic fracturing | operators of reservoirs; a pilot in Oman | USD 12 million, 2023-10 | 12.0 | 8.7 | [S247] |
| TerraFerno | completion tools for 300 C and 500 C wells: flow control, well integrity, monitoring | well owners; none named | none on a page open to us | 0.0 | 0.0 | [S309, S310] |
| TerraWave Energy | a laser drilling system with no mechanical bit | none named | USD 22 million, 2026-12 | 22.0 | 0.0 | [S311] |
| Ozark Integrated Circuits | electronics that work from -180 to 800 C | makers of downhole instruments; none named | none on a page open to us | 0.0 | 1.1 | [S254, S256] |
| Teverra | subsurface software, downhole tools and consulting | the Department of Defense, among others | none on a page open to us | 0.0 | 0.0 | [S253] |
| Critical Energy | factory-built power units of 2.5 MW and 5 MW in shipping containers | geothermal and waste-heat projects; none named | none on a page open to us | 0.0 | 0.0 | [S292] |
| 400C Energy | a fracturing system rated to 600 C, flow control tools, a proppant; also its own projects | other power providers, by its own account | none on a page open to us | 0.0 | 7.8 | [S261, S262] |
| Rodatherm Energy | power from a closed loop that circulates a refrigerant | Fulcrum Point Holdings, by a memorandum | USD 38 million, 2025-09-17 | 38.0 | 0.0 | [S228, S230] |
| GreenFire Energy | closed-loop retrofits of wells that do not produce | owners of geothermal and oil and gas wells | no sum in USD, 2022-03-01 | 0.0 | 0.0 | [S217, S232] |
| AlterG Resources | utility-scale enhanced geothermal projects | none named | none on a page open to us | 0.0 | 0.0 | [S217, S308] |

Data: `charts/geothermal_2026_firstcheck_table.csv` (seven more rows, for the edge companies in heat and in old wells, are in the file)

**What the table says.** Eight of the 14 show no private sum on an open page, and only four name a customer or partner. Eden GeoPower's own total of October 2023 was 43.2%† grants [S247]. TerraFerno's seed and Hephae's Series A are reported elsewhere; not on a page open to us (annex, R16 and R4).

**The supplier's market, in wells and dollars.** One developer has blocks under construction.

| Line | Low† | High† | Unit |
|---|---|---|---|
| wells for Google's 396 MW, eight blocks | 64 | 80 | wells |
| wells for Fervo's 1,054 MW under contract, at that design | 169 | 211 | wells |
| well spending for the 396 MW at under USD 5 million a well | 320 | 400 | USD million, at most |
| well spending for the 1,054 MW on the same figure | 843 | 1,054 | USD million, at most |
| drilling at 40% of the 396 MW's cost | 871 | 1,109 | USD million |
| the same a well | 10.9 | 17.3 | USD million a well |
| Fervo's contracted wells as a multiple of 2022's geothermal wells | 6.7 | 8.4 | times |
| and as a share of one oil and gas year | 0.7 | 0.88 | per cent |

Data: `charts/geothermal_2026_wells_market.csv`

Fervo plans 8 to 10 wells a block and eight blocks for Google [S201, S14]; the whole country drilled 25 geothermal wells in 2022, and the oil and gas industry an average of 24,000 a year in the 1990s [S324]. The dollars depend on which public figure is taken, and the two do not meet: the Department's "under USD 5 million" a well gives at most USD 320 to 400 million† for the 396 MW; its "40% or more" of project cost, at Fervo's USD 5,500 to 7,000 per kW, gives USD 10.9 to 17.3 million† a well [S324, S14]. Either the deeper wells of the new design cost well above USD 5 million, or drilling is well under 40% of Fervo's cost. No page gives the split of a well's cost by line, so no page gives a toolmaker's share.

**Who the developer buys from today.** Fervo names Liberty Energy, Helmerich & Payne and Vallourec for oilfield services and Turboden and Baker Hughes for turbines, holds binding contracts for 500 MW of turbines, and says its drilling services and rigs come mainly from established domestic oilfield services providers [S201]. No company of this thesis is named as its supplier.

**For someone deciding.** A first cheque here buys a product whose buyers, in the United States, are today one company with blocks under construction and the rest at pilots or earlier (page 12). The table's empty cells are the diligence list: a named paying customer, a price a well, and the share of a well's cost the product replaces.

Sources: [S14, S201, S247, S324] and the cards on page 12.

## Page 11. Where the companies come from: 9 of 33 in Texas, 6 of them in Houston, and oil and gas is the commonest earlier trade

| Where it came from | Companies | Which |
|---|---|---|
| oil and gas | 4 | Ignis Energy, Teverra, AlterG Resources, Rodatherm Energy |
| university | 3 | Eden GeoPower, Quaise Energy, Darcy Solutions |
| other | 2 | GA Drilling, Gradient Geothermal |
| oil and gas; national laboratory | 1 | Fervo Energy |
| venture firm | 1 | Mazama Energy |
| aerospace | 1 | Critical Energy |
| corporate laboratory | 1 | Dandelion Energy |
| not given | 20 | the other 20 |

Data: `charts/geothermal_2026_origins_place.csv`

Nine companies give a Texas address and six of those Houston; three are in California, two each in Utah and Colorado, four have their head office outside the United States, and five give no place on a page read. A founding year is on the pages for 20: four before 2015, seven in 2017 and 2018, six from 2020 to 2022 and three in 2024.

For 13 companies a page says what the founders did before or what the company came out of. Five came from oil and gas: Fervo's chief executive was a drilling engineer at BHP Billiton [S201], Rodatherm's founder built a Canadian shale oil company [S229], Teverra's held posts at Shell and Weatherford among others [S251], and Ignis's two senior officers came from Geolog and Baker Hughes [S341]. Three came out of universities (Quaise and Eden GeoPower from MIT, Darcy Solutions from the University of Minnesota) [S218, S245, S277], and one each from a venture firm (Mazama) [S215], a corporate laboratory (Dandelion) [S270] and aerospace (Critical Energy) [S291]. For the other 20 no page read says.

**For someone deciding.** The trade the founders know is drilling, and it is the investors' trade too (page 9). A founder's earlier work is absent for more than half the companies: a question to ask, not a fact to assume.

Sources: [S201, S215, S218, S229, S245, S251, S270, S277, S291, S341].

## Page 12. The companies: one table of 33 rows, 20 full cards and 13 of three lines

| Company (e = edge) | Stage | Founded | Last round or offering on an open page (sum, date, lead) | First tier, USD million† | MW contracted or furthest project |
|---|---|---|---|---|---|
| Zanskar | Series C | 2018 | USD 115 million, 2026-01, Spring Lane Capital | 145.0 | 100 MW for Amazon through NV Energy (hydrothermal); one plant running |
| Ignis Energy | Series A | 2021 | USD 13.6 million, 2025-06-10, alfa8 | 13.6 | second of five gradient wells drilling, Nevada |
| TLS Geothermics (e) | investment of 2022, in euros | 2012 | no sum in USD, 2022 | 0.0 | six exploration projects in Nevada |
| GA Drilling | round, series not named | 2008 | USD 44.1 million, undated on its page | 52.1 | field tests in Norway, 2026; partner in a Utah well re-entry |
| Hephae Energy Technology | Form D offerings; series not on a page open to us | 2020 | USD 17.8 million, 2026-06-30 | 17.8 | tools rated above 210 C |
| Eden GeoPower | seed | 2017 | USD 12 million, 2023-10, TechEnergy Ventures and Helmerich & Payne | 12.0 | pilot test in Oman, 2023 |
| TerraFerno (e) | no round on a page open to us | 2024 | none on a page open to us | 0.0 | working toward a first trial, 2025 |
| TerraWave Energy (e) | raise, kind not stated | 2024 | USD 22 million, 2026-12 | 22.0 | one-metre laser bore through basalt, September 2026 |
| Ozark Integrated Circuits (e) | public awards only | 2011 | none on a page open to us | 0.0 | federal selection for a flow instrument |
| Teverra (e) | grants and contracts only | not given | none on a page open to us | 0.0 | Defense project at Fort Wainwright, Alaska |
| Fervo Energy | listed | 2017 | USD 462 million, 2025-12, B Capital | 1,012.6 | 1,054 MW contracted; 36 MW operating |
| 400C Energy (e) | federal selection only | not given | none on a page open to us | 0.0 | federal selection: well re-entry at Salt Cove, Utah |
| AlterG Resources (e) | federal selection only | not given | none on a page open to us | 0.0 | federal field test, Nevada |
| Criterion Energy Partners (e) | strategic investment, 2022 | not given | none on a page open to us | 0.0 | a first-of-a-kind project in Texas, as of 2022 |
| Mazama Energy | Series B | not given | USD 135 million, 2026-09-17, Centaurus Capital, founded by John Arnold, and Doerr Capital | 135.0 | second well at Newberry, Oregon; power demonstration due 2027 |
| Quaise Energy | Series B | 2018 | USD 179.3 million, 2026-06-30 | 200.3 | 50 MW contracted to Google; rig drilling in Oregon |
| XGS Energy | Series B | not given | no sum in USD, 2026-02 | 20.0 | 150 MW agreement with Meta, New Mexico (not a power contract) |
| Eavor Technologies | equity round of 2023 | 2017 | no sum in USD, 2023-10-25, OMV AG | 40.0 | plant delivering at Geretsried, Germany; Air Force contract in Texas |
| Rodatherm Energy | Series A | not given | USD 38 million, 2025-09-17, Evok Innovations | 38.0 | pilot loop running near Milford, Utah; a 10 MW memorandum |
| GreenFire Energy | Series A | 2014 | no sum in USD, 2022-03-01, Baker Hughes | 0.0 | federal selection: a well at Sierra Army Depot, California |
| Critical Energy | no round with a sum on a page open to us | 2024 | none on a page open to us | 0.0 | demonstration unit, over 50 kW in testing |
| Sage Geosystems | Series B | 2020 | USD 97 million, 2026-01-21, Ormat and Carbon Direct Capital | 109.0 | 3 MW storage facility in Texas; partnership with Meta for up to 150 MW |
| Quidnet Energy (e) | Series B, then a strategic investment | not given | USD 10 million, 2024-05-22, Hunt Energy Network | 20.0 | 35 MWh discharged for CPS Energy, June 2025 |
| Gradient Geothermal (e) | federal selection only | not given | none on a page open to us | 0.0 | pilot with Chord Energy, North Dakota |
| Geothermix (e) | federal selection only | not given | none on a page open to us | 0.0 | federal funding proposed for one unit at a gas well |
| ICE Thermal Harvesting (e) | initial round, 2021 | 2021 | no sum in USD, 2021-03-15, Geneses Capital Management | 0.0 | pilot with CNX Resources, 2023 |
| CeraPhi Energy (e) | private investment, in pounds | 2020 | no sum in USD, 2022 | 0.0 | gas-well conversion in the United Kingdom, 2023 |
| Controlled Thermal Resources (e) | strategic investment; merger with a listed shell agreed | not given | USD 100 million, 2023-08-17 | 100.0 | 50 MW first stage targeted for early 2029 |
| EnergySource Minerals (e) | strategic investment, 2022 | not given | none on a page open to us | 0.0 | lithium project in Imperial County, California |
| Bedrock Energy (e) | Series A, then a financing | 2022 | USD 24 million, 2026-11-16, Clean Energy Ventures and Clearvision Ventures | 44.5 | borehole fields in five states |
| Dandelion Energy (e) | Form D offerings; series not on a page open to us | 2017 | USD 69.7 million, 2022-07-20 | 133.4 | home systems across the United States |
| Darcy Solutions (e) | Series B | 2018 | USD 15 million, undated on its page, Aligned Climate Capital and Büetigen | 15.0 | more than 80 projects built or contracted |
| Dig Energy (e) | no round with a sum on a page open to us | not given | none on a page open to us | 0.0 | first commercial project, Boston, September 2026 |

Data: `charts/geothermal_2026_companies_table.csv`, `charts/geothermal_2026_startups_card.csv`

**The 20 full cards.** Each field is as its page gives it, shortened, with the date of the status line; the problem each company states and its work in the United States are in the file. Across the 20 cards the fields absent from the pages read are: headcount on 18; a total raised on 16; the founders' earlier work on 6; founders on 6; year founded on 6; place on 3; a status line on 2; the founders' names on 1.

**Zanskar** (Salt Lake City, Utah; founded 2018)  
*Product:* Uses artificial intelligence, modern drilling and computational geoscience to find hidden or overlooked geothermal fields, then builds, owns and operates plants on them. *Status, 2026-04-16:* The Lightning Dock plant in New Mexico was supplying utility customers, two discovery sites in Nevada had been announced, and a development capital facility had closed. *Founders:* Carl Hoiland and Joel Edwards, co-founders. *Money:* USD 145.0 million† in the first tier. [S235, S236, S237, S239]

**Ignis Energy** (Houston, Texas; founded 2021)  
*Product:* A proprietary AI and machine-learning prospecting engine picks leases and drill targets; exploration is paid for in stages before any plant is built. *Status, 2026-09-16:* Temperature-gradient drilling under way at Weepah Hills, Nevada: five wells planned, the first complete and the second drilling. No plant is in service. *Founders:* not named; before: its chief executive, Richard Calleri, also leads Geolog; its chief operating officer, Marcus Oesterberg, joined Baker Hughes in 1995 (neither is called a founder). *Money:* USD 13.6 million† in the first tier. [S294, S295, S297, S341]

**GA Drilling** (Bratislava, Slovakia; an office in Houston; founded 2008)  
*Product:* NexTitan, an autonomous downhole drive tool that applies weight on the bit under closed-loop control. *Status, 2026-11-11:* Field-tested in Norway in 2026 (32,000 lbf of downhole thrust; 66 ft of 22,000 psi phyllite drilled); partner on 400C Energy's well re-entry in Beaver County, Utah. *Founders:* Igor Kočiš (founder), Dušan Kočiš (co-founder, CEO and COO), Tomáš Krištofič (co-founder, CTO); before: Igor Kočiš is called a serial entrepreneur in energy and IT. *Money:* USD 52.1 million† in the first tier. *People:* over 50 engineers and researchers, by its investor's release of March 2022; no later count found. [S240, S242, S243, S244, S338]

**Hephae Energy Technology** (Spring, Texas; founded 2020)  
*Product:* Measurement-while-drilling (MWD) tools that work at temperatures above 210 °C, with a roadmap toward 300 °C. *Founders:* Steve Krase (CEO), John Clegg (CTO). *Money:* USD 17.8 million† in the first tier. [S241, S263, S264]

**Eden GeoPower** (Somerville, Massachusetts; founded 2017)  
*Product:* Electrical Reservoir Stimulation (ERS): high-voltage electricity, with reservoir monitoring, raises the permeability of rock while steering the direction of the fracture network. *Status, 2023-10:* Pilot stage: after a pilot test in Oman that the company says validated its technology, it was gearing up for more pilots. *Founders:* Paris Smalls, co-founder and CEO (the pages read name no other founder); before: started the company in 2017 while a doctoral student at MIT. *Money:* USD 12.0 million† in the first tier; public awards and selections USD 8.7 million†. *Total it states:* USD 21.3 million by October 2023, USD 9.2 million of it grants. [S245, S246, S247]

**TerraFerno** (Calgary, Alberta, Canada; founded 2024)  
*Product:* Completion and production tools for geothermal wells, designed for 300°C and 500°C: autonomous flow control devices, well integrity tools and downhole monitoring. *Status, 2025-05-02:* Before its first trial: Canada's record of a federal contribution for 2025 says it was working toward the qualification for its first trial. *Founders:* Iain Hollan, founder and chief executive. *Money:* no round with a sum in USD. [S241, S309, S310]

**TerraWave Energy** (not given; its terms name an Israeli company; founded 2024)  
*Product:* A high-power laser drilling system with no mechanical bit to wear out, for hard rock. *Status, 2026-12-24:* In September 2026 it drilled a one-meter vertical bore through basalt with a laser alone; a field demonstration is in progress. *Founders:* Hagay Carmi (CEO), Michael Pechatnikov (CTO and chairman) and Vadim Zlotnik (VP R&D), co-founders. *Money:* USD 22.0 million† in the first tier. [S311, S312, S339]

**Fervo Energy** (Houston, Texas; founded 2017)  
*Product:* Builds, owns and operates enhanced geothermal plants, using horizontal drilling, multistage hydraulic fracturing and subsurface monitoring to design the flow paths in hot rock. *Status, 2026-09-30:* Listed on Nasdaq since 14 May 2026; 36 MW online and 466 MW under construction at Cape Station. *Founders:* Tim Latimer (chief executive) and Jack Norbeck (chief technical officer); before: Latimer was a drilling engineer at BHP Billiton; Norbeck worked at Lawrence Berkeley National Laboratory, the U.S. Geological Survey and Idaho National Laboratory. *Money:* USD 1,012.6 million† in the first tier. *People:* 199 full-time and part-time employees as of 31 December 2025. *Total it states:* about USD 1.2 billion of corporate-level capital and USD 320.0 million of project-level debt and equity at 31 December 2025. [S201, S202, S203, S204, S205]

**400C Energy** (Denver, Colorado; year founded not given)  
*Product:* Tools for superhot rock: calidus, a fracturing system rated to 600°C; isoflo, flow control; scoutAI, exploration software; hades, a proppant. *Status, 2026-09-22:* Selected by the Department of Energy for up to USD 7.8 million to re-enter and deepen an existing geothermal well at Salt Cove, Beaver County, Utah. *Money:* no round with a sum in USD; public awards and selections USD 7.8 million†. [S260, S261, S262]

**Mazama Energy** (not settled by the pages read; year founded not given)  
*Product:* Builds engineered reservoirs in superhot rock: 629°F (331°C) achieved at Newberry, Oregon, in 2025, with a target of 750°F (400°C). *Status, 2026-09-17:* Its second well, Project Athena, reached 10,350 feet in 15 days and is drilling on; Project Ceres is to demonstrate power in 2027. *Founders:* no founder named; Khosla Ventures says it incubated the company; chief executive Sriram Vasantharajan. *Money:* USD 135.0 million† in the first tier. [S215, S216]

**Quaise Energy** (Houston, Texas; founded 2018)  
*Product:* A drilling platform that pairs rotary drilling with millimeter-wave energy from a gyrotron to ablate rock; it also develops its own power projects. *Status, 2026-08-27:* A Nabors rig was drilling at Project Obsidian in Oregon; the first phase targets 50 MW. *Founders:* Carlos Araque, chief executive and a co-founder; before: spun out of the MIT Plasma Science and Fusion Center. *Money:* USD 200.3 million† in the first tier. *Total it states:* over USD 95 million by 12 March 2024. [S218, S219, S220, S336, S337]

**XGS Energy** (Palo Alto, California; year founded not given)  
*Product:* Closed-loop geothermal systems with a patented Thermal Reach Enhancement technology that improves heat transfer. *Status, 2026-02:* Scaling its New Mexico project with Meta; partnerships signed with Baker Hughes for drilling and Vallourec for pipe. *Money:* USD 20.0 million† in the first tier. [S211, S212, S214]

**Eavor Technologies** (Calgary, Alberta, Canada; founded 2017)  
*Product:* Eavor-Loop, a closed loop: a working fluid kept apart from the environment circulates through an underground radiator of wells and collects heat by conduction. *Status, 2025-12-04:* Its first commercial plant, at Geretsried in Germany, began delivering power to the German grid in December 2025. *Founders:* John Redfern, co-founder and chief executive on 3 June 2025; a later post on the company's site is titled on his stepping down as chief executive. *Money:* USD 40.0 million† in the first tier. [S221, S222, S223, S225, S227]

**Rodatherm Energy** (Calgary, Alberta, and Salt Lake City, Utah; year founded not given)  
*Product:* A fully cased, pressurized closed loop for hot sedimentary basins that circulates a working fluid in place of water and sends it straight through a turbine. *Status, 2026:* Pilot near Milford, Utah: the loop is running in wells as deep as 9,000 feet; no electricity yet, power generation slated for the first quarter of 2027. *Founders:* Curtis Cook, founder, president and chief executive; before: three decades building oil and gas companies; founded Vesta Energy, a Canadian shale oil company. *Money:* USD 38.0 million† in the first tier. [S228, S229, S230, S231]

**GreenFire Energy** (Oklahoma City, Oklahoma; founded 2014)  
*Product:* GreenLoop: closed-loop systems that retrofit non-producing geothermal wells and oil and gas wells to produce heat for power and direct use. *Status, 2026-09-21:* Siting and drilling a vertical well targeting 204°C at the Sierra Army Depot, California, on the Department of Energy's list; no plant of its own reported. *Money:* no round with a sum in USD. [S217, S232]

**Critical Energy** (not given on a page open to us; founded 2024)  
*Product:* Apex, factory-built Organic Rankine Cycle power units in shipping containers, of 2.5 MW and 5 MW net; a first demo system has generated over 50 kW in testing. *Founders:* Spencer Jackson, founder and CEO; before: seven years at SpaceX on the Falcon Heavy, Starship and Raptor engine programmes. *Money:* no round with a sum in USD. [S291, S292]

**Sage Geosystems** (Houston, Texas; founded 2020)  
*Product:* Engineers fractures in hot dry rock that hold water under pressure: two wells generate power; one well (EarthStore) stores energy for 8 hours or more. *Status, 2026-12-24:* First commercial storage facility, 3 MW at San Miguel Electric Cooperative in Texas, listed for 2026; first power plant, with Ormat in Nevada, due 2027. *Money:* USD 109.0 million† in the first tier. [S207, S208, S209, S210]

**Quidnet Energy** (Houston, Texas; year founded not given)  
*Product:* Geomechanical energy storage: surplus electricity pumps water down a well, where it is held under pressure, then released through a turbine. *Status, 2026-12-24:* Its home page says Hunt Consolidated, a partner, has acquired its storage technology (the note carries no date). *Money:* USD 20.0 million† in the first tier; public awards and selections USD 10.0 million†. [S298, S299, S300, S302]

**Controlled Thermal Resources** (Imperial, California; year founded not given)  
*Product:* One project on Salton Sea brine: up to 650 MW of geothermal power and, at full scale, an estimated 100,000 metric tons a year of lithium carbonate. *Status, 2026-11-17:* Not yet built: a 50 MW first stage is targeted for the first quarter of 2029. *Money:* USD 100.0 million† in the first tier. *Total it states:* more than USD 285 million of private capital, as of March 2026. [S282, S283, S285]

**Bedrock Energy** (Austin, Texas; founded 2022)  
*Product:* A drilling platform with machine learning and downhole sensing, sold with the design and delivery of the borehole field. *Status, 2026-11-16:* Raised USD 24 million in November 2026; projects deployed in five states, with more states to be served in 2027. *Founders:* Joselyn Lai (CEO), Silviu Livescu (CTO) and Joel Wish (now an advisor), co-founders. *Money:* USD 44.5 million† in the first tier. [S266, S267, S268]

**The 13 at the edge, three lines each.**

**TLS Geothermics.** Three in-house exploration tools: DIG4GEO (where to prospect), JIPASS3D (3D geophysical models) and 3GCUBE (flow and temperature at depth).  
Why at the edge: French parent; money in euros; no private money in USD on a page read. Status, 2026-09-21: On the Department of Energy's list: a confirmation well in Nevada targeting more than 204 °C.  
Money: no round with a sum in USD. [S217, S304, S306]

**Ozark Integrated Circuits.** XNode, single board computers that the company says work from -180 to 800 degrees C.  
Why at the edge: public awards only; no private money on a page read. Status, 2024-09-03: Chosen for USD 1.1 million of federal small-business research funding for a high-temperature flow rate instrument.  
Money: no round with a sum in USD; public awards and selections USD 1.1 million†. [S254, S256]

**Teverra.** Subsurface software, downhole tools and consulting, among them ResStor and ConvertDeck.  
Why at the edge: grants and contracts only; no private money on a page read. Status, 2026-12-24: Holds a 5-year geothermal development project from the Department of Defense.  
Money: no round with a sum in USD. [S253]

**AlterG Resources.** Develops utility-scale enhanced geothermal projects for firm power; its site gives no depth, temperature or megawatt figure.  
Why at the edge: a federal selection only; no investor named on a page read. Status, 2026-09-21: One of five field tests on the Department of Energy's list: a deep horizontal well pair.  
Money: no round with a sum in USD. [S217, S308]

**Criterion Energy Partners.** Planned, as of March 2022, distributed projects giving industrial customers heat and power, using oil and gas drilling methods with its own designs.  
Why at the edge: one page read, its investor's release of 2022; its own site does not answer. No status line on the pages read.  
Money: no round with a sum in USD. [S313]

**Gradient Geothermal.** Modular units that turn the heat of fluids from oil and gas wells into electricity and cooling, with no new drilling.  
Why at the edge: heat from oil and gas wells; a federal selection only. Status, 2026-12-24: A pilot with Chord Energy in North Dakota, after a first installation at a Nevada oil field in May 2022.  
Money: no round with a sum in USD; public awards and selections USD 2.5 million†. [S280, S281]

**Geothermix.** Thermoelectric generators that make electricity from the heat of fluids produced at oil and gas facilities.  
Why at the edge: heat from oil and gas wells; a federal selection only; no site of its own found. Status, 2026-04-10: The Department of Energy proposed funding for one unit at a gas well; no page read says it has run.  
Money: no round with a sum in USD; public awards and selections USD 2.5 million†. [S281, S288]

**ICE Thermal Harvesting.** A modular, mobile unit that turns heat from producing oil and gas wells into electricity.  
Why at the edge: heat from oil and gas wells; no item on its news page after October 2023. Status, 2023-10-11: The latest item on its news page is of October 2023; a pilot with CNX Resources began in January 2023.  
Money: no round with a sum in USD; public awards and selections USD 1.7 million†. [S281, S289, S290]

**CeraPhi Energy.** A deep closed-loop, single-bore system that brings heat to the surface, mostly in repurposed oil and gas wells.  
Why at the edge: British; heat, not power; US work is unnamed consulting. Status, 2026-12-24: Converted a gas well at commercial scale in 2023; says it began 2026 by delivering a system to an NHS hospital.  
Money: no round with a sum in USD. [S287]

**EnergySource Minerals.** Lithium, with manganese and zinc, taken from the brine of a geothermal plant at the Salton Sea, California.  
Why at the edge: lithium from the brine of an existing plant; no venture round on a page read. No status line on the pages read.  
Money: no round with a sum in USD. [S314, S315]

**Dandelion Energy.** A slender drill that puts a home's ground loops in through one or two narrow holes in under a day, sold with heat pumps.  
Why at the edge: ground-source heat, not power. No status line on the pages read.  
Money: USD 133.4 million† in the first tier. [S269, S270, S271, S272, S273, S274, S275]

**Darcy Solutions.** Groundwater systems with a proprietary heat exchanger in dipole wells, also sold as a service for a fixed monthly fee.  
Why at the edge: ground-source heat, not power. Status, 2026-12-24: More than 80 projects built or contracted; a Series B closed (its release shows no date).  
Money: USD 15.0 million† in the first tier; public awards and selections USD 5.0 million†. [S276, S277]

**Dig Energy.** A water-jet drilling system that replaces large rigs with a smaller and cheaper one.  
Why at the edge: ground-source heat, not power. Status, 2026-09-10: First commercial installation of geothermal heating and cooling completed.  
Money: no round with a sum in USD. [S257, S258]

**For someone deciding.** A card is what the company's own pages and filings say, on the date given; an absent headcount or total is unpublished, not zero.

Sources: on each card.

## Page 13. Incumbents and exits: four operators hold 70.4%† of 2,713.9 MW†, and an old field changes hands at USD 3,238† per kW

The operating fleet is 164 units of 30 operators [T4]. Its four largest operator names are Geysers Power (29.9%†, part of Calpine, which Constellation bought on 7 January 2026 [S57, S60]), Ormat Nevada (19.0%†), CalEnergy Operating (13.0%†) and Coso Operating (8.4%†). Ormat raised USD 1,000 million of convertible notes in March 2026 and USD 600.0 million† of shares in December 2026 [S47, S3], agreed to buy Coso [S7], and signed a joint development agreement with Oriah Geothermal for up to 1 GW of next-generation power [S4].

| Kind | What | When | Price or terms | Where it stands | Source |
|---|---|---|---|---|---|
| a listing | Fervo Energy's initial public offering on Nasdaq | completed 14 May 2026 | 80,500,000 shares at USD 27.00; holders of about 99.0% of the stock and options locked up until 9 November 2026 | the share closed at USD 11.38 on 9 November 2026 and at USD 17.64 on 23 December 2026 | [S202, S106] |
| a listing by merger, agreed | Controlled Thermal Resources with Plum Acquisition Corp. IV, a listed shell | agreed 9 March 2026 | no sum raised given | not closed; the shell's deadline is 16 January 2027 | [S283, S138] |
| a sale of technology | Quidnet Energy's storage technology, acquired by Hunt Consolidated | undated note on its home page | no price given | done, by the company's own page | [S300] |
| a sale of old plants | the Coso complex, 105 MW of average output, from affiliates of Atlantica Sustainable Infrastructure to Ormat Technologies | agreed 30 November 2026 | base price USD 340 million: USD 265 million at closing and three yearly payments of USD 25 million; USD 200,000 for each MW of enhanced capacity built on the leases by the end of 2035 | not closed; expected toward the end of the first quarter of 2027 | [S7] |
| a sale of an old plant | the Blue Mountain plant, 20 MW, from Cyrq Energy to Ormat Technologies | closed 18 June 2025 | total consideration USD 88.7 million | closed | [S51] |
| a purchase of an operator | Calpine, which runs The Geysers, by Constellation | completed 7 January 2026 | price not read for this thesis | closed | [S57] |
| an investor's sale of a stake | Helmerich & Payne liquidated one of its geothermal equity investments | its year to 30 September 2025 | USD 27.1 million; the company is not named | done | [S330] |

Data: `charts/geothermal_2026_exits_kind.csv`, `charts/geothermal_2026_fleet_operators.csv`

**Coso, the whole consideration.** The base price is USD 340 million: USD 265 million at closing and three yearly payments of USD 25 million [S7]. It buys four contracted plants (105 MW of average net output; revenue of USD 60.7 million and EBITDA of USD 14 million in 2025), two battery projects expected to add EBITDA of about USD 5.8 million, and leases with potential for up to 470 MW of enhanced geothermal [S7]. The base price is 24.3 times† the plants' EBITDA and 17.2 times† with the batteries'. On top, the seller is owed USD 200,000 for each megawatt of enhanced capacity built on the leases by the end of 2035: at most USD 94 million†, which would make USD 434 million†. A seller of an old field has written an option on enhanced geothermal into the price, and a buyer has accepted it.

**What the table lacks.** No toolmaker of the niche has been bought on a page read, and the one merger agreed, with a listed shell, must close or be extended by 16 January 2027 [S138].

**For someone deciding.** The buyers that exist are an incumbent, oilfield service companies and the public market. The price of an old megawatt (about USD 3,200 to 4,400 per kW) sits below the cost of a new one (USD 7,000 reported), which bounds what a new plant is worth once it is merely old.

Sources: [S3, S4, S7, S47, S51, S57, S60, S138, S300, S330, T4].

## Page 14. Buyers and terms: Google is 446 MW† of the 1,204 MW†, and the two contract books imply floors of USD 90.3† and USD 83.3† per MWh

| Seller | Buyer | MW | What it is | Source | In the sum |
|---|---|---|---|---|---|
| Fervo Energy | Google | 396 | power contract, take-or-pay, signed 26 August 2026; four tranches of 99 MW from 2028 | [S14, S202] | yes |
| Fervo Energy | Shell, Southern California Edison, NV Energy for Google, Clean Power Alliance, Desert Community Energy and Calchoice | 658 | power contracts signed before the Google contract; Shell's is 31 MW | [S14, S201, S202] | yes |
| Zanskar | NV Energy, for Amazon's data centers | 100 | power that Amazon and NV Energy say they are adding; a hydrothermal resource found by a new method | [S238, S42] | yes |
| Quaise Energy | Google | 50 | power contract, from as early as 2030 | [S144, S220] | yes |
| XGS Energy | Meta | 150 | agreement to develop, two phases, fully operational by 2030 | [S213, S212] | no |
| Sage Geosystems | Meta | 150 | partnership for up to 150 MW | [S136, S209] | no |
| Fervo Energy | Google | 604 | at least 604 MW more that Fervo agreed to offer | [S202] | no |
| Rodatherm Energy | Fulcrum Point Holdings | 10 | memorandum of understanding, 10 MW at first | [S230] | no |
| Quidnet Energy | CPS Energy | not given | commercial agreement for a storage project; megawatts not given | [S301] | no |
| Eavor Technologies | US Air Force | not given | contract of October 2023 to supply Joint Base San Antonio; megawatts not given | [S224] | no |
| Ormat Technologies (incumbent) | NV Energy, for Google | 150 | portfolio agreement for up to 150 MW | [S50] | no |

Data: `charts/geothermal_2026_contracts_buyers.csv`

**Google, joined in one place.** Google is the buyer of 396 MW from Fervo and 50 MW from Quaise, 37.0%† of the contracted megawatts, before its part of Fervo's earlier 658 MW through NV Energy [S14, S144, S201]. Fervo has agreed to offer it at least 604 MW more, which would make 1,050 MW†, and a framework agreement of 19 March 2026 contemplates up to 3 GW through 2033 and is not a contract [S202, S201]. The agency that offered the federal loan says hyperscalers will cover the full cost of the contracted power [S2].

**The terms a filing gives.** Fifteen years. The Google contract is take-or-pay with fixed terms, in four tranches of 99 MW from 2028 [S14, S202]. The earlier contracts carried deadlines of 1 October 2026, 1 January 2027 and 1 June 2028, liquidated damages for missing them and the buyer's right to end the contract after six months; many pay a fixed price with asymmetric terms, capping or repricing output above the expected energy and charging damages below a set share of it [S201]. No contract price is published.

**Floors, worked out.**

| Contract or benchmark | USD per MWh | Basis | Source |
|---|---|---|---|
| Fervo and Google, 396 MW, floor at full output | 90.3† | USD 4.7 billion over 396 MW, every hour of 15 years, if the whole sum added is this contract's | [S14] |
| Fervo's earlier contracts, 658 MW, floor at full output | 83.3† | USD 7.2 billion over 658 MW, every hour of 15 years | [S14, S201] |
| Google, at a capacity factor of 83% | 108.8† | the floor divided by the capacity factor of the prospectus's illustrative project | [S14, S201] |
| Earlier contracts, at a capacity factor of 83% | 100.3† | the same | [S14, S201] |
| Fervo's prospectus, illustrative project | 115.0 | an assumption of the prospectus, not a contract | [S201] |
| Public geothermal contracts with a stated price, November 2019 to June 2025: seven of eight | 67.5 to 75 | the national laboratory's list | [S327] |
| The eighth: 100 MW from The Geysers, 10 years | 99 | the same list | [S327] |
| Geothermal contracts as the Department of Energy described them in March 2024 | 70 to 100 | the liftoff report | [S324] |
| Coso, revenue of 2025 over its average output | 66.0† | old contracts its buyer calls well below the market's | [S7] |

Data: `charts/geothermal_2026_contracts_floor.csv`

The Google contract added USD 4.7 billion† of contracted revenue (USD 11.9 billion less USD 7.2 billion) [S14]. Over 396 MW in every hour of 15 years that is USD 90.3† per MWh; the earlier book gives USD 83.3†. A plant does not run every hour: at the 83% capacity factor of the prospectus's own illustration the floors are USD 108.8† and USD 100.3† [S201]. Fervo's figure counts expected output at contracted prices with escalators [S201], so these are averages over the term, not opening prices. They sit above seven of the eight public geothermal contracts the national laboratory lists (USD 67.50 to 75) and beside the eighth (USD 99) [S327].

**For someone deciding.** The buyers are few and strong, and one is more than a third of the book. The price is inferred, not published: the newest contract was signed above the earlier ones, not below. Nevada's commission still has to rule on the agreements behind Zanskar's 100 MW [S42].

Sources: [S2, S14, S42, S144, S201, S202, S327].

## Page 15. One kilowatt, worked through: at USD 7,000 it yields 9.0%† before credits and at USD 5,500, 11.5%†, against project debt at 6.9%†

This page is a worked illustration under stated assumptions, each cited; it is not a forecast and, except where a row says so, not the company's own figures.

| Line† | At USD 7,000 per kW | At USD 5,500 per kW | Unit | Assumption and its source |
|---|---|---|---|---|
| cost | 7,000.0 | 5,500.0 | USD per kW | reported for the first three blocks; targeted for the eight blocks for Google [S14] |
| revenue at the floor price | 791.0 | 791.0 | USD per kW a year | USD 4.7 billion of contracted revenue added, over 396 MW and 15 years, if all of it is the Google contract's [S14] |
| operating cost | 160.0 | 160.0 | USD per kW a year | the prospectus's illustrative project [S201]; the modelled baseline has 189.9 to 203.2 [T3] |
| left before credits, debt and tax | 631.0 | 631.0 | USD per kW a year | revenue less operating cost |
| the same as a yield on cost | 9.0 | 11.5 | per cent a year | left before credits / cost |
| production credit | 218.0 | 218.0 | USD per kW a year, for ten years | USD 30 per MWh at a capacity factor of 83%, both from the prospectus's illustration [S201]; ten years by section 45Y [S333] |
| yield on cost with the production credit | 12.1 | 15.4 | per cent a year, in the ten credit years | (left + credit) / cost |
| or the investment credit, once | 2,100.0 | 1,650.0 | USD per kW | 30% of the investment at the alternative rate of section 48E [S335], if the whole cost qualifies and the credit is sold at face; Fervo took and sold investment credits at Cape Station [S202] |
| yield on cost net of the investment credit | 12.9 | 16.4 | per cent a year | left / (cost less the credit) |
| federal loan, eligible project costs | 4,300.0 | 4,300.0 | USD per kW | USD 4,300 million for 1 GW [S1]; conditional, not closed; its rate is not published |
| the same as a share of cost | 61.4 | 78.2 | per cent | 4,300 / cost |
| cost of Fervo's one project loan, for comparison | 6.9445 | 6.9445 | per cent a year | SOFR margin of 3.0% on the Project Granite term loans, with SOFR swapped at 3.9445% from 1 January 2027 [S202] |
| redrilling and well replacement | not published | not published |  | not published; Fervo expects a useful life of at least 30 years [S201] |

Data: `charts/geothermal_2026_unit_model.csv`

**Reading it.** Revenue of USD 791† per kW a year comes from the contract book and does not depend on how many hours the plant runs. What is left, USD 631†, is 9.0%† of USD 7,000 and 11.5%† of USD 5,500. The prospectus's own illustration, at USD 115 per MWh and an 83% capacity factor, leaves USD 676† per kW a year, inside the USD 650,000 to 700,000 per MW it states [S201]. A tax credit moves the yield by three to five points: Fervo took investment credits at Cape Station and agreed to sell them to Liberty Mutual [S202], and its filing says projects that begin construction by the end of 2033 get the full credit [S201]. Its one project loan costs about 6.9%† once SOFR is swapped; the gap to the yield before credits is 2.1 points† at USD 7,000 and 4.5 points† at USD 5,500. The federal loan's eligible costs, USD 4,300† per kW, are 61.4%† of the first figure and 78.2%† of the second; its rate is not published.

**What a kilowatt costs elsewhere** (`charts/geothermal_2026_cost_kw.csv`): the Department of Energy put enhanced geothermal at USD 27,800 per kW in 2021 and USD 14,700 in 2023 [S324]; the national laboratory's baseline for 2026 has USD 10,962 and USD 13,544 for its two enhanced plants [T3]. Fervo's USD 7,000 is 52.4%† below the Department's estimate for 2023. One caution on the unit: the EIA lists the geothermal unit started in 2026 at 43.0 MW of nameplate, and Fervo counts a block as 33 MW [T4, S14]; USD 7,000 on 33 MW is USD 5,372† per nameplate kilowatt.

**What the model leaves out because no page gives it.** The cost and timing of redrilling as wells cool; the price in any contract; the federal loan's rate; measured output (the first block's first full quarter is the one now ending).

**For someone deciding.** At the reported cost the business earns two points over its project debt before credits; at the target cost, four and a half. The equity's margin is the tax credit and the cost target, and both have dates: 2033 and 2028.

Sources: [S1, S14, S201, S202, S324, S333, S335, T3, T4].

## Page 16. The beliefs, in two chains: seven for a backer of a developer, five for a backer of a supplier

**The developer's chain.**

| Id | The belief | What would settle it |
|---|---|---|
| D1 | An engineered reservoir holds its heat and its water for a contract's life | Fervo's reports on its first three blocks through 2027; the result of the federal test site's long circulation test |
| D2 | The cost of a kilowatt falls from about USD 7,000 to USD 5,500 by 2028 | the cost Fervo reports for the eight blocks that serve Google, due in 2028 |
| D3 | Buyers pay a premium for firm power, for 15 years | a published contract price; Nevada's decisions in early 2027 |
| D4 | Wires arrive when the plant does | first power to Google in the middle of 2028 |
| D5 | Hotter rock gives more power a well | Mazama's power demonstration in 2027 |
| D6 | Federal support outlasts the build | the closing of the loan to Fervo; 30 September 2027 |
| D7 | There is an exit after Fervo's | 16 January 2027, the deadline of the shell that would list Controlled Thermal Resources |

- **D1, for:** 30 and 37 days of flow at commercial rates; 6,200 hours at Project Red without thermal decline [S323, S320]. **Against:** the company's own papers; no year of output; the public site's flow is under a third of Cape's [S317].
- **D2, for:** drilling days fell from 71 to under 20 [S323]; USD 7,000 is under half the Department's 2023 estimate [S324]. **Against:** USD 5,500 is a target, and the first three blocks are still expected at USD 7,000 [S14].
- **D3, for:** floors of USD 83.3† to 90.3† per MWh, above most public contracts [S327]. **Against:** no price is published; one buyer is 37.0%† of the book.
- **D4, for:** contracts carry dates and damages [S201]. **Against:** about 300 MW of rights for 396 MW; 86.3%† of older queue megawatts withdrawn [S202, T2].
- **D5, for:** a reservoir created at 629°F [S216]. **Against:** no power demonstrated; Quaise's well is still drilling [S220].
- **D6, for:** a conditional commitment of up to USD 4.8 billion and credits in law through 2033 [S1, S201]. **Against:** conditional; not closed [S2].
- **D7, for:** one listing at USD 2,173.5 million† gross. **Against:** the second, a shell merger, has waited since March 2026 [S138].

**The supplier's chain.**

| Id | The belief | What would settle it |
|---|---|---|
| V1 | Enough wells get drilled to make a market | wells spudded for the eight blocks through 2027; Fervo's capital spending each quarter |
| V2 | The developer buys its tools from a supplier and does not build them | a supplier of the niche naming a paying developer; Fervo's next filing on its suppliers |
| V3 | A market of very few customers is still a business | a second developer with blocks under construction: Mazama or Quaise in 2027, XGS or Sage after |
| V4 | A drilling contractor on the cap table is a way out, not a ceiling | the first purchase of a tool company of the niche, and who buys it |
| V5 | The supplier's margin survives the developer's cost target | the well cost inside whatever Fervo reports for the eight blocks in 2028 |

- **V1, for:** 64 to 80 wells† for one contract; 169 to 211† for one company's book. **Against:** 25 wells in the whole country in 2022 [S324].
- **V2, for:** Fervo says its drilling services and rigs come from oilfield services providers, bought under project-specific contracts [S201, S202]. **Against:** the suppliers it names are all large oilfield companies, and the well design is its own [S201, S38].
- **V3, for:** Quaise, Mazama, Zanskar and Sage raised USD 526.3 million† between them in 2026 (page 7). **Against:** one company has blocks under construction.
- **V4, a drilling contractor on the cap table, both ways. For:** Nabors and Helmerich & Payne own the rigs a new tool must run on, have paid for stakes in six companies of this thesis between them, and one has sold a stake for USD 27.1 million [S330, S332]. **Against:** a holder that is also the customer and the likeliest acquirer narrows the field of bidders, and Helmerich & Payne's holdings fell from USD 23.7 million in 2022 to USD 9.1 million in 2026 [S331, S329].
- **V5, for:** Fervo says it cut drilling times by about 75% from 2022 to 2025 [S201]: speed is what a developer pays for. **Against:** the developer's target is a cost a kilowatt 21%† lower by 2028, and suppliers are where a developer finds it [S14].

Data: `charts/geothermal_2026_beliefs_table.csv`

**For someone deciding.** The developer's chain breaks on the rock or the cost; the supplier's can break while the developer's holds, if the developer builds its own tools or buys from the oilfield majors.

Sources: [S1, S2, S14, S38, S138, S201, S202, S216, S220, S317, S320, S323, S324, S327, S329, S330, S331, S332, T2].

## Page 17. What is not known, and the dates that will tell

**No page read for this thesis gives:** an engineered reservoir's output over years; the price in any power contract; the split of a well's cost by line; the federal loan's rate; a valuation for any private round; headcount for most companies; Fervo's measured output (the ERW's monthly plant table ends in December 2025).

**Only the press or a closed host tells:** the name, lead and investors of Quaise's Series B; the investors of Hephae's, GA Drilling's, TerraFerno's and TerraWave's rounds; the leads of Fervo's rounds before the Series E; whether Google holds Fervo shares; two of XGS Energy's rounds. What a named paper reported of each is in the annex, `geothermal_thesis_v2_annex_reported.md`, with its one data file.

**Could not be read.** The sites of Fervo, Quaise, Mazama, XGS Energy, Zanskar, GreenFire, Hephae, Dandelion and Controlled Thermal Resources refuse automated readers, as do the three large newswires; for these companies the thesis rests on filings and on partners', investors' and agencies' pages.

| Date | Question | Source |
|---|---|---|
| 2027-01-01 | Do GeoBlocks 2 and 3 of Cape Station reach commercial operation by the date in their contract? | [S14, S201] |
| 2027-01-16 | Does Plum Acquisition Corp. IV merge with Controlled Thermal Resources or extend its deadline? | [S138] |
| 2027-03-31 | Does Rodatherm's pilot near Milford make power in the first quarter of 2027? | [S230] |
| 2027-03-31 | What does Nevada's commission decide on the agreements behind Zanskar's 100 MW and Ormat's up to 150 MW? | [S42, S51] |
| 2027-03-31 | Does Ormat's purchase of Coso close, and at what final price? | [S7] |
| 2027-09-30 | Does Fervo elect the expansion's part of the federal loan by the date set, and does the loan close? | [S148] |
| 2027-12-31 | Does Mazama's Project Ceres demonstrate power in 2027, and does Sage's plant with Ormat in Nevada finish? | [S216, S209] |
| 2028-06-30 | Does first power reach Google from Cape Station in the middle of 2028, with transmission for all 396 MW, and at what cost a kilowatt? | [S14, S202] |
| 2029-03-31 | Does Controlled Thermal Resources' 50 MW Stage 1 reach commercial operation in the first quarter of 2029? | [S282] |
| 2030-12-31 | Do Quaise's 50 MW, Zanskar's 100 MW and XGS Energy's 150 MW stand by 2030? | [S144, S238, S213] |

Data: `charts/geothermal_2026_open_dates.csv`

**For someone deciding.** Three dates fall inside the next quarter: 1 January 2027 (two more blocks), 16 January 2027 (the shell's deadline), and 31 March 2027 (Rodatherm's first power, Nevada's rulings, Coso's closing).

Sources: [S7, S14, S42, S138, S148, S201, S202, S230].

## References

- **T1** ERW table geothermal_additions_annual, Geothermal generating units started in the United States by year, 2001 to 2025, derived from EIA-860M, 2026-11-25. https://www.eia.gov/electricity/data/eia860m/xls/october_generator2026.xlsx
- **T2** ERW table lbnl_interconnection_queue, Requests for a grid connection through the end of 2025, Berkeley Lab and GridTracker, Queued Up: 2026 Edition (CC BY 4.0), 2026-10-02. https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx
- **T3** ERW table nlr_atb_electricity_costs, Projected costs by technology and year, 2023 to 2060, dollars of 2023, National Laboratory of the Rockies, 2025 Electricity Annual Technology Baseline v1.0.0, 2026-10-21. https://atb.nrel.gov/electricity/
- **T4** ERW table eia860m_operating_generators, Operating generators of the United States as of November 2026, EIA-860M, 2026-12-23. https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx
- **S1** Fervo Energy, Exhibit 99.1 of Fervo Energy's Form 8-K, 16 December 2026, 2026-12-16. https://www.sec.gov/Archives/edgar/data/1853868/000162828026079475/exhibit991pressrelease1216.htm
- **S2** US Department of Energy, Energy Department Announces $4.3 Billion Loan to Fervo Energy for the World's Largest Enhanced Geothermal Project, 2026-12-16. https://www.energy.gov/articles/energy-department-announces-43-billion-loan-fervo-energy-worlds-largest-enhanced
- **S3** Ormat Technologies, Form 8-K of Ormat Technologies, 8 December 2026, 2026-12-08. https://www.sec.gov/Archives/edgar/data/1296445/000121390026128164/ea0315026-8k_ormat.htm
- **S4** Ormat Technologies: Signs Strategic Joint Development Agreement with Oriah Geothermal, 2026-12-07. https://investor.ormat.com/news-events/news/news-details/2026/Ormat-Technologies-Signs-Strategic-Joint-Development-Agreement-with-Oriah-Geothermal-to-Advance-Up-to-1-GW-of-Next-Generation-Geothermal-Power/default.aspx
- **S7** Ormat Technologies, Exhibit 99.1 of Ormat Technologies' Form 8-K, 2 December 2026: the Coso purchase, 2026-12-02. https://www.sec.gov/Archives/edgar/data/1296445/000143774926038675/ex_1053597.htm
- **S14** Fervo Energy: Reports Third Quarter 2026 Results, 2026-11-09. https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm
- **S17** Robbins Geller Rudman & Dowd, Fervo Energy Company Class Action Lawsuit - FRVO (a plaintiffs' firm's page), 2026-11. https://www.rgrdlaw.com/cases-fervo-energy-company-class-action-lawsuit-frvo.html
- **S23** Morpheus Research, Fervo Energy: Big Tech's Clean Energy Bet Is Unraveling (a short seller's report), 2026-10-06. https://www.morpheus-research.com/fervo/
- **S27** US Department of Energy, 21 Projects Selected to Advance EGS Field Tests and Exploration Drilling, 2026-09-21. https://www.energy.gov/hgeo/geothermal/articles/21-projects-selected-advance-egs-field-tests-and-exploration-drilling
- **S38** Fervo Energy, Exhibit 99.1 of Fervo Energy's Form 8-K, 12 August 2026: second quarter 2026 results, 2026-08-12. https://www.sec.gov/Archives/edgar/data/1853868/000162828026055942/exhibit991earningsrelease8.htm
- **S42** NV Energy, Sierra Pacific Power Company, doing business as NV Energy, prospectus supplement, 2026. https://www.sec.gov/Archives/edgar/data/90144/000110465926133116/tm2630582-1_424b5.htm
- **S47** Ormat Technologies, Form 8-K of Ormat Technologies, 20 March 2026, 2026-03-20. https://www.sec.gov/Archives/edgar/data/1296445/000121390026032467/ea0282703-8k_ormat.htm
- **S50** Ormat Technologies, Exhibit 99.1 of Ormat Technologies' Form 8-K, 17 February 2026, 2026-02-17. https://www.sec.gov/Archives/edgar/data/1296445/000143774926004369/ex_921781.htm
- **S51** Ormat Technologies: Form 10-Q for the quarter ended 30 September 2026, 2026-11. https://www.sec.gov/Archives/edgar/data/1296445/000129644526000017/ora-20260930.htm
- **S57** Constellation: Completes Calpine Transaction, 2026-01-07. https://www.constellationenergy.com/news/2026/01/constellation-completes-calpine-transaction-powering-americas-clean-energy-future.html
- **S60** Calpine: its page on geothermal operations. https://www.calpine.com/operations/geothermal/
- **S106** Stock Analysis, a data vendor, Fervo Energy Company (FRVO) stock price history, daily closes; data from S&P Global Market Intelligence; the page shows 14 October to 23 December 2026, 2026-12-23. https://stockanalysis.com/stocks/frvo/history/
- **S136** Meta, New Geothermal Energy Project to Support Our Data Centers, 2024-08-26. https://about.fb.com/news/2024/08/new-geothermal-energy-project-to-support-our-data-centers/
- **S138** Plum Acquisition Corp. IV, Form 10-Q for the quarter ended 30 September 2026, 2026-11. https://www.sec.gov/Archives/edgar/data/2030482/000121390026120626/ea0311037-10q_plumacq4.htm
- **S144** Utility Dive, Google signs 50-MW superhot geothermal PPA with Quaise Energy, 2026-11-19. https://www.utilitydive.com/news/google-signs-50-mw-superhot-geothermal-ppa-with-quaise-energy/875217/
- **S148** Fervo Energy, Form 8-K of 16 December 2026, Item 7.01: key terms of the conditional commitment, 2026-12-16. https://www.sec.gov/Archives/edgar/data/1853868/000162828026079475/frvo-20261216.htm
- **S201** Fervo Energy: SEC filing, prospectus. https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm
- **S202** Fervo Energy: SEC filing, quarterly report. https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm
- **S203** Fervo Energy: SEC Form D. https://www.sec.gov/Archives/edgar/data/1853868/000185386821000001/xslFormDX08/primary_doc.xml
- **S204** Fervo Energy: SEC Form D. https://www.sec.gov/Archives/edgar/data/1853868/000185386822000001/xslFormDX08/primary_doc.xml
- **S205** B Capital: investor. https://b.capital/insights/six-principles-for-energy-tech-investing/
- **S207** Sage Geosystems and Nabors Industries: joint release on the page of the investor Nabors. https://www.nabors.com/sage-geosystems-and-nabors-industries-team-accelerate-commercialization-geothermal-energy/
- **S208** Sage Geosystems. https://www.sagegeosystems.com/technology
- **S209** Sage Geosystems. https://www.sagegeosystems.com/projects
- **S210** Ormat Technologies: investor. https://investor.ormat.com/news-events/news/news-details/2026/Ormat-Technologies-Announces-Co-Lead-of-Series-B-Investment-in-Sage-Geosystems-to-Advance-Next-Generation-Geothermal-Technology/default.aspx
- **S211** Aligned Climate Capital: investor. https://alignedclimatecapital.com/portfolio/xgs-energy/
- **S212** ClearSky: investor. https://www.clear-sky.com/about/spring-2026-newsletter/
- **S213** Office of the Governor of New Mexico. https://www.governor.state.nm.us/2025/06/12/governor-announces-xgs-energy-meta-geothermal-partnership-nation-leading-150-mw-geothermal-project-on-its-way-to-new-mexico/
- **S214** Valo Ventures: investor. https://valoventures.org/portfolio/xgs-energy/
- **S215** Khosla Ventures: investor. https://www.khoslaventures.com/posts/mazama-energy-unveils-the-worlds-hottest-enhanced-geothermal-system-a-629-degf-331-degc-breakthrough-at-newberry-oregon-ideal-for-powering-ai
- **S216** Mazama Energy: company release on the Ritzau newswire. https://via.ritzau.dk/pressemeddelelse/15168685/mazama-energy?publisherId=90446
- **S217** US Department of Energy. https://www.energy.gov/hgeo/geothermal/pilots-and-demonstrations-next-generation-field-tests-and-drilling-new-resources
- **S218** Quaise Energy: company release on the page of its investor Standard Industries. https://standardindustries.com/articles/investments/quaise-energy-raises-21-million-to-accelerate-terawatt-scale-deep-geothermal-energy
- **S219** JERA: investor. https://www.jera.co.jp/en/news/information/20260714_2472
- **S220** Nabors Industries: investor, SEC filing. https://www.sec.gov/Archives/edgar/data/0001163739/000110465926101937/tm2622350d4_ex99-1.htm
- **S221** Eavor Technologies. https://eavor.com/press-releases/canada-growth-fund-announces-additional-investment-in-eavor-technologies-a-calgary-based-advanced-geothermal-technology-company/
- **S222** Eavor Technologies. https://eavor.com/blog/technical-update-from-geretsried-what-we-built-what-we-learned-and-what-comes-next/
- **S223** Eavor Technologies. https://eavor.com/press-releases/eavor-technologies-achieves-first-electricity-production-at-geretsried-site/
- **S224** Eavor Technologies. https://eavor.com/press-releases/u-s-defense-department-awards-eavor-contract-to-power-military-base-through-advanced-geothermal-system/
- **S225** Eavor Technologies. https://eavor.com/press-releases/global-energy-majors-lead-pivot-to-eavors-geothermal-solution-with-usd40-million-investment/
- **S227** Eavor Technologies: its own release of 25 October 2023. https://www.eavor.com/press-releases/capital-raise-of-182-million-confirms-eavor-as-the-leader-in-scalable-geothermal/
- **S228** Rodatherm Energy. https://rodatherm.com/rodatherm-secures-usd-38-million-oversubscribed-series-a-funding-to-pioneer-next-generation-geothermal-energy/
- **S229** Rodatherm Energy. https://rodatherm.com/about/
- **S230** Rodatherm Energy. https://rodatherm.com/rodatherm-achieves-major-geothermal-breakthrough-with-fully-operational-underground-waterless-geothermal-system/
- **S231** Rodatherm Energy. https://rodatherm.com/media/
- **S232** Baker Hughes: investor. https://www.bakerhughes.com/company/news/baker-hughes-announces-investment-geothermal-technology-company-greenfire-energy
- **S233** Vallourec: investor. https://www.vallourec.com/app/uploads/2022/05/20220518-Vallourec-Press-Release-Q1-2022-results.pdf
- **S235** Obvious Ventures: investor. https://obvious.com/ideas/why-we-invested-in-zanskar/
- **S236** Union Square Ventures: investor. https://www.usv.com/writing/2022/08/zanskar/
- **S237** Zanskar: company release on the page of its investor Just Climate. https://www.justclimate.com/news/news/zanskar-closes-40m-in-novel-development-capital-financing-structured-to-scale-to-100m/
- **S238** Amazon: customer. https://www.aboutamazon.com/news/sustainability/amazon-renewable-energy-updates
- **S239** Foley Hoag: law firm that advised the lead investor. https://foleyhoag.com/news-and-insights/news/2026/january/foley-hoag-advises-spring-lane-capital-as-lead-investor-in-a-$115-million-series-c-financing-of-zans/
- **S240** GA Drilling. https://www.gadrilling.com/about-us
- **S241** Underground Ventures: an investor in GA Drilling. https://ugv.co/portfolio
- **S242** GA Drilling. https://www.gadrilling.com/case-studies/proving-nextitan-technology-in-houston-field-tests
- **S243** GA Drilling. https://www.gadrilling.com/news/ga-drilling-partners-400c-energy-doe-project-salt-cove
- **S244** Nabors Industries: joint release with GA Drilling. https://investor.nabors.com/2022-03-30-Nabors-Invests-in-Ultra-Deep-Geothermal-Drilling-Technology-Innovator,-GA-Drilling
- **S245** Eden GeoPower. https://www.edengeopower.com/about
- **S246** Eden GeoPower. https://www.edengeopower.com/news-insights/eden-annnouces-3-8m-apra-e-opem-2021-award-to-develop-next-generation-geothermal-stimulation-technology
- **S247** Eden GeoPower. https://www.edengeopower.com/news-insights/eden-raises-12-million-seed-round-to-scale-next-generation-geologic-reservoir-permeability-enhancement-technology
- **S248** Eden GeoPower. https://www.edengeopower.com/news-insights/edens-electrical-reservoir-stimulationtm-technology-selected-for-3-5m-arpa-e-miner-award
- **S249** Eden GeoPower. https://www.edengeopower.com/news-insights/eden-announces-1-4-million-in-arpa-e-awards-to-develop-stimulated-geologic-hydrogen-technologies
- **S251** Teverra. https://www.teverra.com/team
- **S253** Teverra. https://www.teverra.com/
- **S254** US Department of Energy, Geothermal Technologies Office. https://content.govdelivery.com/accounts/USEERE/bulletins/3b2cea9
- **S256** Ozark Integrated Circuits. https://www.ozarkic.com/news/
- **S257** Dig Energy. https://dig.energy/
- **S258** Avila VC: an investor in Dig Energy. https://www.avila.vc/news-insights/dig-energy
- **S260** 400C Energy. https://www.400cenergy.com/egs
- **S261** 400C Energy. https://www.400cenergy.com/tech
- **S262** 400C Energy. https://www.400cenergy.com/media
- **S263** US Securities and Exchange Commission: Form D of Hephae Energy Technology Corp. https://www.sec.gov/Archives/edgar/data/2039556/000203955626000003/xslFormDX01/primary_doc.xml
- **S264** US Securities and Exchange Commission: Form D of Hephae Energy Technology Corp. https://www.sec.gov/Archives/edgar/data/2039556/000203955624000001/xslFormDX01/primary_doc.xml
- **S266** Bedrock Energy. https://bedrockenergy.com/
- **S267** Bedrock Energy. https://bedrockenergy.com/press-releases/
- **S268** US Securities and Exchange Commission: Form D of Bedrock Energy, Inc.. https://www.sec.gov/Archives/edgar/data/1941463/000194146322000001/xslFormDX01/primary_doc.xml
- **S269** US Securities and Exchange Commission: Form D of Dandelion Energy, Inc.. https://www.sec.gov/Archives/edgar/data/1707441/000170744122000001/xslFormDX01/primary_doc.xml
- **S270** X, the moonshot factory: Alphabet), where Dandelion began. https://x.company/projects/dandelion/
- **S271** US Securities and Exchange Commission: Form D of Dandelion Energy, Inc.. https://www.sec.gov/Archives/edgar/data/1707441/000170744117000002/xslFormDX01/primary_doc.xml
- **S272** US Securities and Exchange Commission: Form D of Dandelion Energy, Inc.. https://www.sec.gov/Archives/edgar/data/1707441/000170744118000002/xslFormDX01/primary_doc.xml
- **S273** US Securities and Exchange Commission: Form D of Dandelion Energy, Inc.. https://www.sec.gov/Archives/edgar/data/1707441/000170744119000001/xslFormDX01/primary_doc.xml
- **S274** US Securities and Exchange Commission: Form D of Dandelion Energy, Inc.. https://www.sec.gov/Archives/edgar/data/1707441/000170744120000001/xslFormDX01/primary_doc.xml
- **S275** US Securities and Exchange Commission: Form D of Dandelion Energy, Inc.. https://www.sec.gov/Archives/edgar/data/1707441/000123191921000021/xslFormDX01/primary_doc.xml
- **S276** Darcy Solutions. https://darcysolutions.com/darcy-geothermal-secures-15-million-series-b/
- **S277** University of Minnesota, Technology Commercialization: the university the company came out of. https://research.umn.edu/units/techcomm/news/umn-startup-darcy-solutions-decarbonizes-buildings-geothermal-innovation
- **S280** Gradient Geothermal. https://www.gradientgeothermal.com/
- **S281** US Department of Energy, Office of Geothermal. https://www.energy.gov/node/4816509
- **S282** US Securities and Exchange Commission: Form 425 of Plum Acquisition Corp. IV, carrying CTR's release. https://www.sec.gov/Archives/edgar/data/2030482/000121390026121345/ea0312653-425_plum4.htm
- **S283** US Securities and Exchange Commission: exhibit 99.1 of Plum Acquisition Corp. IV, CTR's release. https://www.sec.gov/Archives/edgar/data/2030482/000121390026024933/ea028050001ex99-1.htm
- **S285** Stellantis: the investor. https://www.stellantis.com/en/news/press-releases/2023/august/stellantis-invests-in-ctr-to-strengthen-low-emission-us-lithium-production
- **S287** CeraPhi Energy. https://ceraphi.com/
- **S288** US Department of Energy, Office of NEPA Policy and Compliance. https://www.energy.gov/node/4858750
- **S289** ICE Thermal Harvesting. https://ice-th.com/news/
- **S290** ICE Thermal Harvesting. https://www.ice-th.com/
- **S291** Critical Energy: its own site. https://criticalenergy.com/who-we-are/
- **S292** Critical Energy: its own site. https://criticalenergy.com/what-were-building/
- **S294** Ignis Energy: its own site. https://www.ignisenergy.com/
- **S295** Ignis Energy: its own site. https://ignisenergy.com/news/drilling-at-its-weepah-hills/
- **S296** Ignis Energy: its own news list. https://ignisenergy.com/news/
- **S297** Ignis Energy: its own release of 10 June 2025. https://ignisenergy.com/news/ignis-energy-announces-final-close-of-13-6m-series-a-roundto-advance-global-geothermal-exploration-portfolio/
- **S298** Quidnet Energy: its own release of 22 May 2024. https://quidnetenergy.com/hunt-energy-network/
- **S299** Quidnet Energy: its own site. https://quidnetenergy.com/the-challenge/
- **S300** Quidnet Energy: its own site. https://www.quidnetenergy.com/
- **S301** Quidnet Energy: its own release of 25 June 2025. https://quidnetenergy.com/35-mwh-discharge/
- **S302** Quidnet Energy: its own release of 23 June 2020. https://quidnetenergy.com/quidnet-energy-gears-up-for-commercial-deployment-of-long-duration-energy-storage
- **S303** Quidnet Energy: its own release of 29 November 2022. https://quidnetenergy.com/quidnet-energy-to-receive-10m-in-federal-funding-to-commercialize-clean-energy-technology/
- **S304** TLS Geothermics: its own site. https://www.tls-geothermics.com/current-investors/
- **S306** TLS Geothermics: its own site. https://www.tls-geothermics.com/
- **S308** AlterG Resources: its own site. https://www.altergresources.com/
- **S309** Government of Canada, open grants and contributions record: National Research Council Canada. https://search.open.canada.ca/grants/record/nrc-cnrc%2C172-2025-2026-Q1-1030394%2Ccurrent
- **S310** TerraFerno Geothermal Solutions. https://www.terraferno.com/
- **S311** TerraWave Energy. https://www.terrawave.energy/
- **S312** TerraWave Energy. https://www.terrawave.energy/about
- **S313** Patterson-UTI Energy: the investor's own release. https://s202.q4cdn.com/927518908/files/doc_news/2022/03/1/Patterson-UTI-Announces-Strategic-Investment-in-Geothermal-Technology-Company-Criterion-Energy-Partners-2022.pdf
- **S314** EnergySource Minerals. https://www.esminerals.com/contact
- **S315** EnergySource Minerals: its news page, the headline of its own release. https://www.esminerals.com/news
- **S316** University of Utah, Utah FORGE Successfully Completes Stimulation and Circulation Tests, 2024-05-23. https://www.che.utah.edu/utah-forge-successfully-completes-stimulation-and-circulation-tests/
- **S317** Stanford Geothermal Workshop, Paper by the staff of Utah FORGE on its circulation tests of 2023 and 2024 (Xing and others, 2025), 2025. https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2025/Xing2.pdf
- **S318** US Department of Energy, OSTI, Utah FORGE: data of the extended circulation test of August and September 2024, 2024-10-11. https://www.osti.gov/biblio/2475065
- **S319** US Department of Energy, FORGE, 2026-09-02. https://www.energy.gov/hgeo/geothermal/forge
- **S320** EarthArXiv, Norbeck and Latimer, preprint on the commercial-scale demonstration in Nevada, not peer reviewed, 2023-07-18. https://eartharxiv.org/repository/view/5704/
- **S323** EarthArXiv, Norbeck, Gradl and Latimer, preprint on field results in Nevada and Utah, not peer reviewed, 2024-09-10. https://eartharxiv.org/repository/object/7665/download/14559/
- **S324** US Department of Energy, Pathways to Commercial Liftoff: Next-Generation Geothermal Power, 2024-03. https://apps.openei.org/GeoCLUSTER/assets/pdfs/DOE%20Report%202024_Pathways%20to%20Commercial%20liftoff.pdf
- **S327** National Laboratory of the Rockies, 2025 Electricity Annual Technology Baseline: geothermal, 2025. https://atb.nlr.gov/electricity/2025/geothermal
- **S329** Helmerich & Payne, Annual report (Form 10-K) for the year to 30 September 2026, 2026-11. https://www.sec.gov/Archives/edgar/data/46765/000004676526000064/hp-20260930.htm
- **S330** Helmerich & Payne, Annual report (Form 10-K) for the year to 30 September 2025, 2025-11. https://www.sec.gov/Archives/edgar/data/46765/000004676525000071/hp-20250930.htm
- **S331** Helmerich & Payne, Annual report (Form 10-K) for the year to 30 September 2022, 2022-11. https://www.sec.gov/Archives/edgar/data/46765/000004676522000070/hp-20220930.htm
- **S332** Nabors Industries, Annual report (Form 10-K) for 2025, 2026-02. https://www.sec.gov/Archives/edgar/data/1163739/000110465926014997/nbr-20251231x10k.htm
- **S333** US Code, Title 26, section 45Y, clean electricity production credit (2023 edition), 2023. https://www.govinfo.gov/content/pkg/USCODE-2023-title26/html/USCODE-2023-title26-subtitleA-chap1-subchapA-partIV-subpartD-sec45Y.htm
- **S335** US Code, Title 26, section 48E, clean electricity investment credit (2023 edition), 2023. https://www.govinfo.gov/content/pkg/USCODE-2023-title26/html/USCODE-2023-title26-subtitleA-chap1-subchapA-partIV-subpartE-sec48E.htm
- **S336** US Securities and Exchange Commission, Form D of Quaise Energy, Inc. (formerly Quaise, Inc.), amendment signed 2 September 2026, 2026-09-02. https://www.sec.gov/Archives/edgar/data/1813993/000181399326000004/xslFormDX01/primary_doc.xml
- **S337** US Securities and Exchange Commission, Form D of Quaise Energy, Inc. (formerly Quaise, Inc.), notice signed 14 July 2026, 2026-07-14. https://www.sec.gov/Archives/edgar/data/1813993/000181399326000003/xslFormDX01/primary_doc.xml
- **S338** GA Drilling: secures $44.1 million to deploy NexTitan. https://www.gadrilling.com/case-studies/ga-drilling-secures-44-1-million-to-deploy-nextitan
- **S339** TerraWave Energy: its newsroom (a list of press coverage, 2026-12. https://www.terrawave.energy/newsroom
- **S341** Ignis Energy: about. https://ignisenergy.com/about/

## Appendix. The sums

Every figure marked † above, with its arithmetic. `sums.py` prints each from the data files.

- **Companies:** 33 = 14 core + 19 edge; segments 3 + 7 + 10 + 3 + 4 + 2 + 4.
- **First tier:** 35 rows, USD 2,130.2 million = venture equity 1,799.8 (26 rows) + Form D offerings 330.5 (9 rows; the two parts are rounded apart). Fervo 1,012.6 = 13.1 + 28.3 + 140.8 (Series A to C at carrying value, 182.3) + 368.3 + 462.0 (830.3); 1,012.6 / 2,130.2 = 47.5%; without Fervo 1,117.6. Kept out: 26.3 + 138.2 + 5.3 + 35.0 = 204.9. Hephae 2026: 17.8 - 6.3 = 11.5. Series D carrying value: 232.8 + 12.0 + 133.9 + 0.6 = 379.2.
- **By year:** 2017 1.0; 2018 3.6; 2019 16.1; 2020 22.0; 2021 83.0; 2022 77.7; 2023 120.5; 2024 455.6; 2025 525.6; 2026 583.8; undated 241.4 = 182.3 + 44.1 + 15.0; sum 2,130.2.
- **By segment:** find 158.6; drill, complete and measure 103.9 (103.9 / 2,130.2 = 4.9%; / 1,117.6 = 9.3%); build and run the wells 1,445.8 (67.9%); convert and store 129.0; reuse 0.0; minerals 100.0; heat 192.9.
- **By company:** Fervo 1,012.6; Quaise 179.3 + 21.0 = 200.3; Zanskar 30.0 + 115.0 = 145.0; Mazama 135.0; Dandelion 1.0 + 3.6 + 16.1 + 12.0 + 31.0 + 69.7 = 133.4; Sage 12.0 + 97.0 = 109.0; Controlled Thermal Resources 100.0; GA Drilling 8.0 + 44.1 = 52.1; Bedrock 8.5 + 12.0 + 24.0 = 44.5; Eavor 40.0; Rodatherm 38.0; TerraWave 22.0; XGS 20.0; Quidnet 10.0 + 10.0 = 20.0; Hephae 6.3 + 11.5 = 17.8; Darcy 15.0; Ignis 13.6; Eden 12.0. Public awards and selections: Eden 3.8 + 3.5 + 1.4 = 8.7; Quidnet 10.0; 400C 7.8; Darcy 5.0; Gradient 2.5; Geothermix 2.5; ICE 1.7; Ozark 1.1.
- **Fervo with its Form D offerings in place of Series A to C:** 830.3 + 26.3 + 138.2 = 994.8.
- **First check:** private money 13.6 + 52.1 + 17.8 + 12.0 + 22.0 + 38.0 = 155.5; awards 8.7 + 1.1 + 7.8 = 17.6; Eden GeoPower 9.2 / 21.3 = 43.2%.
- **Four developers in 2026:** 179.3 + 135.0 + 115.0 + 97.0 = 526.3.
- **Twelve months:** 2,173.5 + 421.4 + 40.0 + 179.3 + 135.0 + 115.0 + 97.0 + 24.0 + 22.0 + 11.5 = 3,218.7; listed 2,173.5 (67.5%); project debt 421.4 + 40.0 = 461.4 (14.3%); private 583.8 (18.1%); Fervo 2,173.5 + 421.4 = 2,594.9 (80.6%); 4,800 / 3,218.7 = 1.49. Offering: 80,500,000 x 27.00 = 2,173.5. Ormat: 7,117,438 x 84.30 = 600.0.
- **Megawatts:** 396 + 658 + 100 + 50 = 1,204; Fervo 1,054 (87.5%); less Zanskar's 100 = 1,104; 1,204 / 1,453.2 = 82.9%; 396 / 209.8 = 1.89; Google 396 + 50 = 446 (37.0%); 446 + 604 = 1,050. Additions 2001 to 2025: 1,453.2 MW in 106 units.
- **Fleet and queue:** 2,713.9 MW; four largest 812.0 + 515.4 + 354.1 + 229.3 = 1,910.8 (70.4%; 29.9%, 19.0%, 13.0%, 8.4%); California and Nevada 2,531.4 (93.3%). Requests of 2001 to 2020: 5,538.3 MW, operating 370.6 (6.7%), withdrawn 4,779.0 (86.3%); 3,451.2 / 2,713.9 = 1.27.
- **Fervo's value:** (100,768 + 12,341) thousand x 2.53 = 286.2; (223,458 + 12,470) x 5.2812 = 1,246.0; (279,995 + 13,146) x 8.1716 = 2,395.4; (294,062,333 - 80,500,000) x 27.00 = 5,766.2; 294,062,333 x 27.00 = 7,939.7; 295,020,851 x 7.79 = 2,298.2; x 11.38 = 3,357.3; x 17.64 = 5,204.2. Steps: 1,246.0 / 286.2 = 4.35; 2,395.4 / 1,246.0 = 1.92; 5,766.2 / 2,395.4 = 2.41.
- **Series on the listed share's basis:** price / 0.7194: 8.17 gives 11.36; 5.28 gives 7.34; 2.53 gives 3.52; 1.15 gives 1.60; 0.77 gives 1.07. 17.64 / 11.36 = 1.55; 7.79 / 11.36 = 0.69; 11.38 / 11.36 = 1.00; 17.64 / 7.34 = 2.40; / 3.52 = 5.01; / 1.60 = 11.03; / 1.07 = 16.49.
- **Value against what is built:** 5,204.2 - 1,916.5 + 317.5 + 219.5 (106.4 + 113.0) = 3,824.7; / 1,054 = 3.63.
- **Floors:** 11.9 - 7.2 = 4.7 billion; 4.7 billion / (396 x 8,760 x 15) = 90.3; 7.2 billion / (658 x 8,760 x 15) = 83.3; / 0.83 = 108.8 and 100.3. Coso: 60.7 million / (105 x 8,760) = 66.0.
- **One kilowatt:** 4.7 billion / (396,000 x 15) = 791; 791 - 160 = 631; 631 / 7,000 = 9.0%; 631 / 5,500 = 11.5%; credit 30 x 8,760 x 0.83 / 1,000 = 218; (631 + 218) / 7,000 = 12.1%, / 5,500 = 15.4%; 30% of cost = 2,100 and 1,650; 631 / 4,900 = 12.9%, 631 / 3,850 = 16.4%; 4,300 million / 1,000,000 kW = 4,300, which is 61.4% and 78.2%; 3.0 + 3.9445 = 6.9445, about 6.9%; 9.0 - 6.9 = 2.1; 11.5 - 6.9 = 4.5 (11.47 - 6.94); 115 x 8,760 x 0.83 / 1,000 - 160 = 676; 1 - 7,000 / 14,700 = 52.4%; 7,000 x 33 / 43 = 5,372; 1 - 5,500 / 7,000 = 21%.
- **Supplier's market:** 8 x 8 = 64 and 8 x 10 = 80 wells; 1,054 / 50 x 8 = 169 and x 10 = 211; x 5 = 320 to 400; 396,000 x 5,500 x 40% = 871 million, x 7,000 = 1,109 million; 871 / 80 = 10.9, 1,109 / 64 = 17.3; 169 / 25 = 6.7, 211 / 25 = 8.4; 169 / 24,000 = 0.70%, 211 / 24,000 = 0.88%.
- **Coso and old plants:** 265 + 3 x 25 = 340; 340 / 14 = 24.3; 340 / (14 + 5.8) = 17.2; 340 million / 105,000 kW = 3,238; 470 x 0.2 = 94; 340 + 94 = 434; 88.7 million / 20,000 kW = 4,435.
