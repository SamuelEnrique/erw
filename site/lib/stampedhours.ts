// Chain 1010 (LIB-17): the hours of two regions' page files that stand an hour off, as EIA stamps them.
//
// The region files (data/regions/, warehouse/derived/region_files.py) move no hour. In EIA's files California's demand
// stands an hour late from June 2022 and its generation from November 2023, both to 2 December 2025, and PJM's
// generation by fuel stands an hour early to 11 February 2025. The register of known faults holds both, with how each
// was measured (warehouse/faults/faults.yaml: eia930_ciso_hours_one_hour_late, eia930_pjm_fuel_hours_one_hour_early).
// The days below are the site's copies of the register's, and tests/test_c1010_lib17.py fails when they part. No
// other file of the site names them. When the region files are built with the hours set right, the words change.
export const STAMPED_HOURS = {
  CAL: { demandLateFrom: "2022-06-14", generationLateFrom: "2023-11-01", lateTo: "2025-12-02" },
  MIDA: { fuelEarlyTo: "2025-02-11" },
} as const;

const at = (d: string) => new Date(`${d}T12:00:00Z`);
const month = (d: string) => at(d).toLocaleDateString("en-GB", { month: "long", year: "numeric", timeZone: "UTC" });
const day = (d: string) => at(d).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });

/** What stands under a region's views of the Grid tool, by EIA's code of the region, or null for a region with no such hours. */
export function stampedHoursWords(code: string): string | null {
  const lead = "Hours are as EIA stamps them.";
  if (code === "CAL") {
    const c = STAMPED_HOURS.CAL;
    return `${lead} California's demand stands an hour late from ${month(c.demandLateFrom)} and its generation from ${month(c.generationLateFrom)}, both to ${day(c.lateTo)}.`;
  }
  if (code === "MIDA") return `${lead} PJM's generation by fuel stands an hour early to ${day(STAMPED_HOURS.MIDA.fuelEarlyTo)}.`;
  return null;
}
