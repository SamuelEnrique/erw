# US LNG export capacity by year

Table: `us_lng_capacity_annual`. One country, the United States. Unit: billion cubic feet a day (`bcf/d`).

## Source

U.S. Energy Information Administration, *U.S. Liquefaction Capacity*, the quarterly file of 1 October 2026, as the warehouse holds it in `eia_lng_liquefaction_projects`. EIA names FERC, the Department of Energy, the companies and the trade press as its own sources. Public domain.

## What is measured

**Baseload capacity**: what a plant makes in a year under normal operation, by its engineering design. It is the lowest of the three capacities EIA lists. Peak capacity is higher, and so is the volume the government allows to be exported. Plants can run above baseload.

A train counts from its **in-service date**, which EIA defines as the day its first commissioning cargo shipped. For trains still being built EIA gives a planned year or half year. That is a plan and is never counted as capacity.

| Variable | Meaning |
|---|---|
| `baseload_shipping` | At the end of the year: trains in commercial operation today, and trains EIA lists as commissioning, which have shipped cargoes |
| `baseload_in_operation` | At the end of the year: only trains that are in commercial operation today |
| `baseload_shipping_added`, `baseload_in_operation_added` | What each gained in the year |
| `baseload_operating_at_file_date`, `baseload_commissioning_at_file_date`, `baseload_under_construction_at_file_date` | The same trains by stage on 1 October 2026 |
| `approved_not_begun_at_file_date` | Projects fully approved, without a final investment decision, on 1 October 2026 |

The yearly rows carry the date 1 January, and their value is for the end of that year. There is no row for 2026, which is not over. A zero in an `_added` row is a count: no train on the list shipped its first cargo in that year.

## The two yearly lines

They are the same to 2023: 11.42. Then they part. Plaquemines (December 2024 and September 2025) and Corpus Christi Stage 3 (February 2025) have shipped cargoes, but on 1 October 2026 EIA still listed them as commissioning. So `baseload_in_operation` stays at 11.42 through 2025, while `baseload_shipping` reaches 12.74 at the end of 2024 and 15.38 at the end of 2025.

- `baseload_in_operation` is not a history of commercial operation. It dates today's commercial trains from their first cargo. The second half of Calcasieu Pass counts from September 2022, though its commercial operation began in October 2023.
- `baseload_shipping` is an upper figure for the ends of 2024 and 2025. EIA gives a group of trains one date, that of the first cargo, and the whole group counts from then, though its trains start one after another.

## Under construction, and approved

On 1 October 2026: 11.42 in commercial operation, 4.64 commissioning, 14.96 under construction, 10.91 approved and not begun.

The last figure is the projects' whole design capacity. EIA's sheet of approved projects gives the design capacity of one train, the number of trains and the total; each project's trains times their size give its total, to rounding. A second export application for Lake Charles is listed on its own line without a capacity, and is not a second project. Two of the approved projects need care: the developer of Lake Charles (2.17) suspended it in December 2025, as EIA notes, and Alaska LNG (2.55) also needs a long pipeline.

## Checks

- **EIA, 2023:** EIA gives 11.4 billion cubic feet a day of baseload capacity for North America in 2023, when only the United States exported ([Today in Energy](https://www.eia.gov/todayinenergy/detail.php?id=62984)). Ours is 11.42. The table is not written if this fails.
- **EIA, September 2026:** Plaquemines and Corpus Christi Stage 3 together add 4.0 of nominal capacity ([Today in Energy](https://www.eia.gov/todayinenergy/detail.php?id=68064)). The three groups here sum to 3.96.
- **Department of Energy, 30 September 2026:** its [LNG Snapshot](https://www.energy.gov/sites/default/files/2026-09/LNG%20Snapshot%20September%2030%202026.pdf) gives 20.71 operating and 17.71 under construction. It measures something else: the volume each project may export to countries without a free trade agreement, and it counts the trains EIA calls commissioning as operating. The same column of EIA's file, over the same trains, gives 20.72 and 17.71. In baseload terms those are 16.06 and 14.96. Peak capacity of the same trains is 21.06 and 17.65.

## What it does not hold

- The small plants, and the old Kenai plant in Alaska, which are not in EIA's file.
- Trains that closed: the file lists none.
- How much was exported. That is in `eia_lng_exports_monthly`.
