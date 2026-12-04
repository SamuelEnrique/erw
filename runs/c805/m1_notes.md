# Chain 805, session 12410: window 3's hostile read, rows M1 and M2

The method notes about the held grids (PJM: a paid license; NYISO, ISO-NE and MISO: written permission). Each is left
out of both of /data's lists of method notes, by tool and every note (site/lib/datasources.ts NOTE_HELD_GRID and
noteListed, used by site/app/data/page.tsx). Shutting their addresses to a reviewer is NEVER's part (site/lib/reviewer.ts),
which window 1 extends on its own branch with the same notes. 625 notes in docs/methods; 24 matched by NOTE_HELD_GRID,
checked by listing every slug against it: no other note is caught (no slug holds the four names except as a word part
between underscores).

## Left out by slug (M1): the slug names a held grid as a word part, 21 notes

- isone_as_prices: ISO-NE reserve prices
- isone_dam_cleared_energy: ISO-NE day-ahead cleared energy
- isone_dam_zone_prices: ISO-NE day-ahead zone prices
- isone_ddg_undelivered_monthly: ISO-NE undelivered distributed generation, monthly
- isone_interconnection_queue: ISO-NE's own interconnection queue
- isone_rtm_zone_prices: ISO-NE real-time zone prices (5 minute)
- isone_rtm_zone_prices_hourly: ISO-NE real-time zone prices, hourly
- isone_zone_load_hourly: ISO-NE zone load, hourly
- isone_zone_prices_history: ISO-NE zone prices from 2019
- miso_as_prices: MISO reserve prices
- miso_interconnection_queue: MISO's own interconnection queue
- miso_pause: why MISO pulls are paused (no figures of note, but about a held grid and its terms; left out with the rest)
- nyiso_as_prices: NYISO reserve prices
- nyiso_dam_cleared_energy: NYISO day-ahead cleared energy
- nyiso_dam_zone_prices: NYISO day-ahead zone prices
- nyiso_interconnection_queue: NYISO's own interconnection queue
- nyiso_load_queue: NYISO's large load queue
- nyiso_rtm_zone_prices: NYISO real-time zone prices
- nyiso_zone_load_hourly: NYISO zone load, hourly
- pjm_rpm_capacity_prices: PJM capacity auction prices (prints "2026/27, 329.17")
- reserve_quantities_nyiso_spp: NYISO and SPP reserve quantities for the battery model in review

## Left out by name (M2): notes that print held grids' prices, 3 notes

- datacenter_pays_algorithm: "NYISO, the New York City zone, day-ahead, July 2026: USD 77.45 per MWh" (line 550). /cost-of-power links it (ALGORITHM); once NEVER holds it, GateRestore removes that link for a reviewer
- events: NYISO, ISO-NE and MISO prices of the event windows (lines 129 and 138)
- generator_earns_algorithm: named by the coordinator with the two above; it was already left out by NOTE_NOT_LISTED (generator_earns)

## Still listed: notes about several grids that also print held grids' ISO-sourced figures (for a ruling)

Left listed: each is a public tool's note or a table's note covering public grids too; the slug rule does not reach them,
and the coordinator's fix named only the four grids' notes and M2's three.

- iso_zone_prices_history: NYISO's eleven zones with CAISO ZP26 and SPP South; prints NYISO's highest prices (line 54)
- iso_dam_hub_prices: CAISO, ERCOT, MISO and SPP hubs; prints MISO's MINN.HUB 719.54 (line 55)
- iso_trader_daily: every grid's hubs; prints counts of hours for ISO-NE, MISO and NYISO (line 77)
- capacity_and_ancillary: iso_all_capacity_prices; PJM's 2025/2026 RTO price and MISO zone prices (lines 28, 35)
- cost_of_power: on the reviewer's list (test-reviewer.mjs LISTED); NYISO and ISO-NE day-ahead figures (lines 317, 318)
- grid_network: on the reviewer's list (LISTED); a column for ISO-NE, MISO, NYISO and PJM (lines 135 to 138)
- event_study: the held grids' rows of the event estimates (lines 71, 131); not checked whether these are ISO-sourced or EIA-930

Notes whose held-grid figures are EIA-930 demand (public domain: the balancing authority's name only) were not counted
as held: demand_weather, demand_growth, eia930_* and the NOAA weather notes.
