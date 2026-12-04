# Landing requests and faults for window 1 (chain 800: the Grid, Datacenters, the start page)

Energy Research Warehouse (ERW). Started by desktop window 3 on 4 December 2026 (Samuel's word of 12:00 PST), which
read every page an SCV reviewer reaches as a hostile venture investor would
(`docs/reviews/scv-2026-12-04/hostile-read.md`). Window 3 builds nothing and lands nothing. Each row below is a fault
on a page window 1 owns, confirmed by a second agent that tried to refute it. Window 1 mends it on its own branch and
marks the row with the commit.

## Faults to mend from the hostile read

| # | Page | The exact words | What is wrong | The fix | State |
|---:|---|---|---|---|---|
| D-A3 | `cost_of_power_monthly` (read by `/cost-of-power` and Ask's starter 6) | November "691 of 721 hours" for every grid | `cost_of_power.py` line 139 inner-joins EIA demand, whose extract ends 30 Nov 00:00 UTC: every November is partial (SP15 664 h); `iso_rtm_hub_prices` holds the whole month (HB_HUBAVG 32.20 against 32.51) | `rt_simple_mean` from every price hour (demand only for the weighted figure), or refresh the demand extract before Sunday | to mend |
| D-A4 | `carbon_intensity_hourly` (Ask's starter 7, the Grid's clean view) | SPP 1 and 2 November: 0 hours | EIA's SWPP workbook has CO2 generated for all 48 hours; the connector drops a day missing CO2 consumed in some hours | Judge each CO2 measure's day on its own; rebuild 1 and 2 Nov | to mend |
| S1 | `/start` | "Tables 114", rows 20,487,683, publishers 191 | `/about` shows 107, 20,462,739, 207 | One shared `counts()` with window 2's `/about` | to mend |
| S3 | the catalogue (`/about`, `/start` counts) | `deal_counterparties` public | Its own CSV header: "License: as energy_deals (license needed since 2026-10-21)" | Hold it (a license matter: Samuel's yes first) | for Samuel |
| S4 | `/start` | "Publishers 191" | Counts "ERW" and three ERW catch-alls; whole registry, not the counted tables | Deduped outside publishers of the counted tables | to mend |
| S5 | `/start`, hover | "Public tables in the warehouse" | Live catalogue's 114, not the warehouse's 601 | "Tables on the site's live catalogue" | to mend |
| S11 | `/start`, Research door | "Open the newest finding." | Nothing on `/research` has that name | "Open This week's chart" (or the name after row 19 lands) | to mend |
| S12 | `/start`, Datacenters door | "sort by a column" | Sort acts only after Show | "choose Sort by and press Show" | to mend |
| S15 | `/start`, hover | "prices refresh every 15 minutes" | That table is not in the count; price tables last ran 15:22 | "the latest time a table on the site was loaded" | to mend |
| S16 | `/start`, About door | "Open Data and methods." | The link reads "Every table and source" | "Open Every table and source" | to mend |
| R1-menu | every reviewer page (the site menu) | "Batteries", "Storage", "Home battery game" | The static HTML a reviewer is sent carries them as "in review" items; `Nav.tsx` swaps in the reviewer's menu only once scripts run (view-source shows them) | Build the reviewer's menu on the server from the cookie (`proxy.ts`, `reviewer.ts`) | to mend |
