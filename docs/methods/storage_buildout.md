# Storage build-out: method

Tables: `storage_buildout_monthly`

Built in session 69 for the site's `/storage/buildout` ("How much storage has been built"), since session 239 the build-out tab of `/storage` (`/storage?tab=buildout`; the old address redirects). One table:

| Table | Tier | What |
|---|---|---|
| `storage_buildout_monthly` | derived | Operating battery storage by grid and month, in MW and MWh, split by duration; operating solar beside it; planned battery storage by year online |

Code: `warehouse/derived/storage_buildout.py`. No pull. It reads the three EIA-860M tables the ERW holds: `eia860m_operating_generators`, `eia860m_planned_generators` and `eia860m_retired_generators`. Battery storage method for the hour-by-hour tables: [`storage.md`](storage.md).

## What is counted

- **A battery** is a generator whose prime mover is `BA` (EIA's "Batteries"). Pumped hydro, flywheels and compressed air are not counted.
- **Solar** is EIA's solar technologies: photovoltaic and solar thermal (12 thermal units in the August 2026 inventory). MW is nameplate, as EIA states it.
- **Utility scale** is the form's own floor: EIA-860M covers plants of 1 MW and above. Rooftop solar and batteries behind a customer's meter are not in it.
- **Operating** is EIA's operating inventory, statuses `OP`, `SB` (standby), `OS` and `OA` (out of service).

## Grids

A generator's grid is its **balancing authority code in EIA-860M**:

| EIA code | Entity |
|---|---|
| `CISO` | `iso:caiso` |
| `ERCO` | `iso:ercot` |
| `ISNE` | `iso:isone` |
| `MISO` | `iso:miso` |
| `NYIS` | `iso:nyiso` |
| `PJM` | `iso:pjm` |
| `SWPP` | `iso:spp` |
| any other code, or none | `us:outside_isos` |

`us:total` is every unit in the tables, Puerto Rico's sheet included. So `us:total` equals the seven grids plus `us:outside_isos`, for every variable that is a sum, in every month (a test checks it).

Not assigned to one of the seven, in the August 2026 inventory:

| | Units | MW | Of them, with no code at all |
|---|---|---|---|
| Operating batteries | 252 | 15,567.5 | 21 units, 238.9 MW |
| Operating solar | 2,324 | 57,643.5 | 77 units, 325.3 MW |
| Planned batteries | 124 | 21,019.2 | 5 units, 86.7 MW |

Most of these are in the West and Southeast outside any ISO (Arizona, Nevada, Florida, the Carolinas, Hawaii). They are real and are in the US total; they are only without a grid row of their own.

## Months

The EIA-860M tables are snapshots: the ERW holds one inventory, the newest month. The history is rebuilt from that one inventory:

- A unit is operating in a month when its first operating month (EIA's operating year and month) is that month or earlier, and it had not retired by then.
- A unit of the retired table counts from its first operating month to the month before its retirement month.
- A value is the fleet at the month's end. `ts_utc` is the first of the month.
- Months run from January 2015 to the inventory month. Units operating before 2015 are in every month's total.

What this cannot see:

- **Units retired before the retired table's window.** That table holds retirements of the inventory year and the year before. Since session 11408 (the storage audit's finding 5, the other choice) a battery retired earlier is read from `eia860m_retired_generators_all`, every retired generator EIA lists, and counts in each month it operated; that table has no energy column, so its MWh is not reported (in `energy_not_reported`), never estimated. Since session 12006 the table is not built without that list: GitHub's daily run, which builds the table and not the list, restores the list from the ERW's archive first, and where it cannot the table stays as it is. The list is one inventory's (August 2026): a battery retired in 2026 after it leaves the window in January 2028, so the list is to be read again before then. A solar unit retired before the window is still in no month. Against the September 2026 inventory with the list of August 2026 (42 batteries more, 50 retired in all), the United States' year ends: 2015 250.2 MW becomes 362.9, 2016 461.4 becomes 587.0, 2017 579.0 becomes 693.2, 2018 799.4 becomes 910.9, 2019 1,004.0 becomes 1,115.4, 2020 1,589.0 becomes 1,695.0, 2021 5,020.8 becomes 5,116.3, 2022 9,329.8 becomes 9,368.7, 2023 16,568.3 becomes 16,601.3; 2024 on unchanged (the twelve months' net additions of early 2025 move).
- **Changes to a unit.** A unit's MW and MWh are its present ones in every month it operated. A battery whose energy was added to later shows its present energy from its first month.
- **Late reports.** A unit that started in the newest months and has not yet been reported to EIA appears in a later inventory, dated back to its first month. The newest months grow when the next inventory arrives.

## Duration

A unit's duration is its **Nameplate Energy Capacity (MWh) over its nameplate MW**, both EIA's.

| Bucket | Rule |
|---|---|
| `lt2h` | under 2 hours |
| `2to4h` | 2 to under 4 |
| `4to6h` | 4 to under 6 |
| `ge6h` | 6 hours and more |
| `energy_not_reported` | EIA gives no energy value for the unit |

- A unit of exactly 2, 4 or 6 hours is in the bucket that starts there.
- A unit with no energy value is in `energy_not_reported` and in no duration bucket. Its MWh is never estimated from its MW. In the August 2026 inventory every one of the 1,137 operating battery units and all 8 retired ones carry a value, so this bucket is zero in every month.
- Sums are exact: MW and MWh are added as whole ten-thousandths.
- **Three units held as EIA lists them (chain 1010, item AST-13).** EIA-860M's inventory of November 2026 gives 4.6 MWh to each of Daggett 2 (131 MW) and Daggett 3 (149 MW) in California and Waiawa Solar Power Hybrid (36 MW) in Hawaii: 0.04, 0.03 and 0.13 hours. Their owner, Clearway Energy Group, gives Waiawa 144 MWh of battery storage ([its release of 12 January 2023](https://www.clearwayenergygroup.com/press-releases/clearway-completes-oahus-second-utility-scale-solar-battery-farm/)) and Daggett's first two phases 280 MW of energy storage together, with no MWh for either unit ([its release of 18 October 2023](https://www.clearwayenergygroup.com/press-releases/clearway-announces-commercial-operations-at-the-daggett-clean-energy-complex/)). The table holds EIA's values, since a unit's MWh is never estimated: the three units count under 2 hours, the two Daggett units in California's bars and all three in the United States total. The fold under the charts names them, from a small file of the site that `warehouse/derived/storage_mwh_as_published.py` writes from `storage_capacity`, and the fault is in the register of known data faults.

## Variables

Every month, every entity:

| Variable | Unit | What |
|---|---|---|
| `battery_operating_mw` | MW | nameplate power of the operating batteries |
| `battery_operating_mwh` | MWh | their energy capacity, where EIA gives it |
| `battery_operating_units` | count | generators |
| `battery_operating_mw_<bucket>` | MW | the five buckets; they sum to `battery_operating_mw` |
| `battery_operating_mwh_<bucket>` | MWh | the four duration buckets; they sum to `battery_operating_mwh` |
| `solar_operating_mw` | MW | nameplate power of operating solar |
| `battery_operating_mwh_per_mw` | MWh/MW | average duration in hours: MWh over the MW of the units that report energy |
| `battery_mwh_per_solar_mw` | MWh/MW | battery MWh over solar MW: the batteries' energy in hours of the solar fleet's nameplate output, a ratio of energy only (session 10212: the batteries' MW is below the solar fleet's on every grid in the September 2026 inventory, so they could not carry that output at its rate) |
| `battery_operating_mw_net_added_12m`, `battery_operating_mwh_net_added_12m` | MW, MWh | the month's value less the value twelve months before: additions net of retirements. From January 2016, the thirteenth month |

The two ratios are rounded to four decimals and omitted, never written as zero, where their denominator is zero.

On the page (the build-out tab of `/storage`), MW and MWh are written without decimals, a half rounding up, and the two ratios with two (session 90). The table's values are unchanged; each number on the page carries the value as read.

At the inventory month only:

| Variable | Unit | What |
|---|---|---|
| `battery_planned_mw` | MW | every battery unit of the planned table |
| `battery_planned_units` | count | generators |
| `battery_planned_mw_under_construction` | MW | the part EIA reports as under construction |
| `battery_planned_mw_online_<year>` | MW | by the year of EIA's planned operation date |

A new inventory writes its planned rows at its own month and leaves the earlier months' planned rows in place, so the table keeps what was planned as of each inventory it was built from.

## Planned MWh is not held

EIA-860M's Planned sheet has no energy column (checked in the saved August 2026 workbook: Operating and Retired carry "Nameplate Energy Capacity (MWh)", Planned does not). So the table writes no planned MWh and the page says "not held". The annual Form EIA-860 (its energy storage schedule) reports energy capacity for proposed units; adding it needs a person to approve a new source and a pull of the annual files.

## Reading the numbers

- **Added in twelve months** is the newest month's value less the value twelve months before: additions net of retirements. It is a variable of the table, so the page computes nothing.
- **Planned dates** are developers' own estimates as reported to EIA. They slip, and some planned units are never built.
- **The solar ratio** compares energy with power: 1.0 means the grid's batteries hold one hour of its solar fleet's nameplate output. It says nothing about how the batteries are used or whether they sit beside the solar.
- **PJM is shown.** These are EIA's public generator data, not PJM's prices, so the table is public.
- **Texas, against ERCOT's market monitor (chain 1010, item BAT-20).** ERCOT's view says: "ERCOT's market monitor puts Texas above 17,000 MW and 31,500 MWh at the end of 2025, where EIA lists 13,909 MW and 21,579 MWh. ERCOT counts a battery once it can be dispatched, EIA once its owner reports it operating." The monitor's words are "The installed capacity of ESRs increased to more than 17,000 MW and 31,500 MWh by the end of 2025" ([Potomac Economics, *2025 State of the Market Report for the ERCOT Electricity Markets*, May 2026](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), page ii, read in the report on 29 December 2026 after its host's robots file); they are typed once in `site/lib/buildout.ts` (`MONITOR_FLEET`). EIA's two figures are the table's rows `battery_operating_mw` and `battery_operating_mwh` of `iso:ercot` for December 2025 (13,909.3 and 21,578.8 in the inventory of November 2026), drawn with their check keys: they move if a later inventory adds a unit that started in 2025. The two counts are of different things. ERCOT's is the energy storage resources registered with it and able to be dispatched; EIA's is the units of plants of 1 MW and above whose owners have reported them operating by that month, and a plant can be dispatched in ERCOT for months before EIA lists it as operating (the same lag the generator tab measures for Texas solar).
