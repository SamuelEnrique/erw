# What the ERW's own tables say about this niche (chain 998, read 24 December 2026)

For the writer. Every figure here is read again through `warehouse/thesis/tab.py` before it is used, and goes in the figures file. A table of plants is summed with
`"column": "capacity_mw"`, `"where"` and `"by"`. No figure of the grids PJM, MISO, NYISO, ISO-NE or SPP.

| What it shows | Table | How |
|---|---|---|
| Large load ERCOT has approved to energize, 17 reports from May 2025 to November 2026 (6,874 to 9,456 MW), and the most those loads drew: apart 5,115 MW in the latest, together 3,675 MW in the last that states it | `ercot_large_load_status` | entity `ercot:large_load`; variables `approved_to_energize_mw`, `observed_nonsimultaneous_peak_mw`, `observed_simultaneous_peak_mw`, by day |
| Fuel cells at US power plants of one megawatt or more, by the year they began, and those planned | `eia860m_operating_generators`, `eia860m_planned_generators` | `where` `prime_mover` `FC`; 373.8 MW running in 187 units; planned: Cheyenne WY 702, Hilliard OH 79.2, South Charleston WV 25, all by Bloom Energy for February 2027, EIA status V (more than half built) |
| Gas plants planned at a datacenter campus, by name | `eia860m_planned_generators` | `name`: Project Matador (Fermi America) 11,427 MW of combined cycle and 252.3 MW of simple turbines; MOC-1 High Performance Compute Center (Valara Holdings, South Carolina) 456.5 MW in 35 gas units, 24 of them of 2 MW, regulatory approvals not begun; Homer City 4,396 MW, approvals not begun (its buyer is for a page to say). Of Matador's gas units 300 MW are under construction, 120 MW have their approvals and 11,259 MW have not begun them |
| Reactors planned for a campus | `eia860m_planned_generators` | Project Matador Nuclear, four units of 1,117 MW, "regulatory approvals not initiated"; Kemmerer Unit 1, 500 MW |
| The waits utilities and commissions state on the record for a large load, each with its document and page | `large_load_public` | `row_kind` `wait`, `wait_counted` `yes`: 74 statements. Do not average them: they start and end in different places. Quote them one by one, with the document |
| What utilities say is asked of them | `utility_large_load_queue_totals` | 35 rows, in the publisher's words. Never summed: they count different things |
| What ERCOT counts as asked for, by date | `large_load_public` | parties ERCOT, `row_kind` `mw`; each figure has its document |
| The wait of a power plant (not of a load) from request to agreement and from agreement to operation, US medians | `interconnection_phases_annual` | entity `queue:us:all`; `queue:ercot:all` and `queue:caiso:all` may be shown too |
| State laws on large loads, 27 rows | `state_large_load_laws` | each row's own address |

EIA's list holds plants of one megawatt or more that report to it. A turbine rented for a site, or a plant that has not filed, is not in it: a name's absence is not proof that nothing stands there.

Data files made from these tables by `docs/state/c998/charts.py`: `docs/state/c998/charts/aipower_2026_texas_approved.csv`, `aipower_2026_grid_wait.csv`, `aipower_2026_fuel_cells.csv`.
Two things they show that no company page says: ERCOT's approved figure stood still at 9,456 MW in every report from August to November 2026 while the draw rose to 5,115 MW; and EIA lists
the 702 MW Cheyenne plant for February 2027, more than half built, while the store has the date its owner, AEP, gives. Set the two dates side by side and say whose each is.

A fresh reader's word on the two ERCOT series (24 December 2026): both are for Texas and for all large loads, not datacenters alone. The highest hour together was last stated on 19 June 2026
(3,675 MW): never pair it with November's approvals and never call it today's draw. For November use the peaks apart (5,115 MW), which ERCOT itself calls operational.
