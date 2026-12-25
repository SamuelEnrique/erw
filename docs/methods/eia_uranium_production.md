# Uranium mined and milled in the U.S. (EIA's Domestic Uranium Production Report)

Energy Research Warehouse (ERW), method note written in session 960 (chain 054) for tables first written on 23 October 2026.

Tables: `eia_uranium_production_quarterly`, `eia_uranium_facilities`

## Publisher and address

U.S. Energy Information Administration (EIA), Domestic Uranium Production Report (Quarterly), Forms EIA-851Q and EIA-851A (`https://www.eia.gov/uranium/production/quarterly/`), its workbooks `xls/qupd_tbl1.xlsx` and `qupd_tbl2.xlsx` (until August 2026 also `qupd_tbl3.xlsx` and `qupd_tbl4.xlsx`). Connector: `warehouse/connectors/eia_uranium_production.py` (sessions 958 and 30103). EIA's robots file allows `/uranium/production/`.

## Vintage and revision

The release of August 2026 (data to the second quarter of 2026; Tables 1 and 2 last modified 13 August, Tables 3 and 4 on 19 August), retrieved 23 October 2026; the next release was due in October. Ceiling five requests: the page and up to four workbooks.

The release of November 2026 (data to the third quarter of 2026) has two tables. Table 1 is as before. Table 2 is now the list of facilities, mills and in-situ plants together, with what Tables 3 and 4 gave: owner, place, capacity and status; Tables 3 and 4 are gone, and so are the counts Table 2 used to hold. Since session 30103 the connector reads Table 2 in the form it has, and asks for Tables 3 and 4 only beside the older one. EIA's page says: "We are reviewing the report's data for inconsistencies and will repost it when the review is complete"; while it says so, the tables' headers do.

What the newest edition no longer gives stays as it is held, with the `retrieved_at` and `vintage` it was read with, and the header says how much: the quarters before Table 1's five, the counts (2000 to the second quarter of 2026), and a facility's status at the end of a period the list no longer shows. A quarter still given is today's edition whole.

## Shape and variables

`eia_uranium_production_quarterly` (series, 171 rows in October 2026, 197 with the November edition): `entity` `eia_u3o8:<facility>` (8 facilities, then 10) and `eia_u3o8:total`, `variable` production, `unit` lb (pounds of U3O8), `freq` P3M, Q2 2025 to Q2 2026 (Table 1); and `entity` `eia_uranium_facilities:<mills_conventional|mills_other|isr_plants|byproduct_plants|total>`, `variable` facilities_producing, `unit` count, at the end of each year from 2000 (`ts_utc` that year's 1 January, `freq` P1Y) and of the latest quarter (`freq` P3M) (Table 2). `geo` US-<state> for a facility in one state, US for the totals; `x_facility`, `x_location` as EIA writes them.

`eia_uranium_facilities` (entities, 24): 4 mills and heap leach facilities (Table 3, now Table 2) and 20 in-situ recovery plants (Table 4, now Table 2). `entity_id` `eia_uranium_facility:<name>`; `entity_type` `plant`; `geo` US-<state>; `capacity_mw` empty; `status` empty, EIA's operating status of each period in `x_status_2025`, `x_status_first_quarter_2026` and the later quarters (operating, standby, developing, permitted and licensed, partially permitted and licensed, restoration, reclamation, undeveloped, under construction, inactive); `operator` the owner; `x_kind` mill or isr; `x_capacity` and `x_capacity_unit` as EIA gives them (short tons of ore a day for a mill, pounds of U3O8 a year for a plant); `x_location`.

## Reading the workbooks

- Headings must be as read; a quarter label not of the form "Q2 2026" stops the run, as a key given twice does.
- EIA's marks have no row: 8 "-" (no production) and 1 "." (withheld or not available) in the August edition. The November edition writes 0 where there was no production, and a 0 is a row.
- A status "-" (a quarter to come) is written empty. The November edition begins units and statuses with a capital letter; they are kept in lower case, as before. Nothing is filled.
- Table 1 wrote "Crowe Butte Operation" until August 2026 and "Crow Butte Operation" since: one facility, whose id in the series stays `eia_u3o8:crowe_butte_operation`. In `eia_uranium_facilities` it has always been `eia_uranium_facility:crow_butte_operation`.

## License

Public: a work of the U.S. government (record 1 of `license_reads.csv`).

## Cross-checks (sessions 958 and 960)

- The total row equals the facilities summed in all five quarters (Q2 2026: 1,087,504 pounds).
- The six facilities producing in Q2 2026 are Table 2's six (one conventional mill, five in-situ plants), and each has the status "operating". Burke Hollow and Hobson have it too, and that edition's Table 1 does not list them. (Until session 30103 this line said that both produce through Hobson's plant, "as EIA's note says". EIA's note, in both editions, says that Hobson processed concentrate from La Palangana; it does not name Burke Hollow.)
- Session 960, against the code: `KINDS` gives Table 2's five kinds; the counts computed from the rows.
- Session 30103, the November edition beside the August one: the 29 production figures both give are equal, and the total row equals the facilities summed in all five quarters (third quarter of 2026: 243,673 pounds, as EIA's page says). The new list has the same 24 facilities, with the same places, types and units. EIA changed one capacity (Jab and Antelope, 0 to 4,000,000 pounds a year), the status of Goliad, Moore Ranch and Reno Creek in every period (permitted and licensed, now partially), and the spelling of some owners and names.
- For the third quarter of 2026 EIA gives Burke Hollow and Hobson the same figure, 17,352 pounds, and its total and its count of eight producing facilities hold both. EIA does not say whether these are the same pounds; the figures are kept as EIA gives them.

## What they do not hold

- Production before Q2 2025 (EIA's annual report and earlier quarterly releases), drilling, employment and expenditures.
- The facilities' coordinates.
