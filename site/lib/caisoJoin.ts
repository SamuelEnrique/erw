// Session 78: California from the join (Samuel's ruling on session 73). From this hour California's generation and its
// carbon intensity of generation rest on CAISO's own supply by fuel; before it, on EIA-930. The date is one constant in
// the warehouse (JOIN in warehouse/derived/caiso_join.py); this is the site's copy of it, and tests/test_session78.py
// fails if the two differ. No other file of the site names the date.
export const CAISO_JOIN = "2025-12-16T08:00:00Z";

/** Session 30078 (Samuel's yes of 22 December 2026): from this hour to the join California's CO2 rate is the ERW's own computation from CAISO's
 *  own gas (REBUILT_FROM in warehouse/derived/caiso_join.py; tests/test_session30078_california_rate.py fails if the two differ). */
export const CAISO_REBUILT_FROM = "2023-12-12T08:00:00Z";

const pacificDay = (t: number) => new Date(t).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "America/Los_Angeles" });

/** What every page that draws California's CO2 rate says of those days: "From 12 December 2023 to 15 December 2025 ...".
 *  Chain 1010 (ECO-07, 29 December 2026): and of the days before them. To 11 December 2023 the rate of generation is EIA's
 *  CO2 over EIA's own generation, which stood about 2,000 MW under CAISO's own supply; from 12 December it is over CAISO's
 *  own. So the series steps down at that day and the step is the change of footing (docs/methods/eia930_caiso_break.md,
 *  where the figures are; no percent is printed here: the reviewer's "about 12 percent" did not reproduce). */
export const caisoRebuiltWords = (): string =>
  `From ${pacificDay(Date.parse(CAISO_REBUILT_FROM))} to ${pacificDay(Date.parse(CAISO_JOIN) - 3_600_000)} California's CO2 rate is ERW's own computation, not a figure EIA printed: CAISO's own gas generation at EIA's CO2 per MWh of gas, because EIA's file for those days counted geothermal and biomass plants and battery charging as gas. The rate of generation before ${pacificDay(Date.parse(CAISO_REBUILT_FROM))} is not mended: it reads too high, so the fall at that date is not real`;

/** Chain 1010 (ECO-02): the first and the last Pacific day of that span as a reader sees them, for the energy mix's
 *  words on California's natural gas (lib/caisogas.ts). */
export const caisoRebuiltDay = (): string => pacificDay(Date.parse(CAISO_REBUILT_FROM));
export const caisoLastEiaDay = (): string => pacificDay(Date.parse(CAISO_JOIN) - 3_600_000);

/** The join as a reader sees it: the Pacific day it starts, "16 December 2025". */
export function caisoJoinDay(): string {
  return new Date(CAISO_JOIN).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "America/Los_Angeles" });
}
