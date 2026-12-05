// Energy Research Warehouse (ERW) site. Session 12410 (window 1's reviewer walk of 4 December 2026, Samuel's ruling: no
// battery tool is named to a reviewer): the battery tool's own tables (battery_stack_monthly, battery_stack_stress_daily,
// battery_stack_review_monthly), which /data, /about, /start and /terms leave out for every reader (the pages are static).
// Battery data from a publisher (EIA storage capacity, CAISO's battery series, fuel rows) is not the tool's and stays.
// Its own module, with no import, so that a page of words only (/terms) can use it without reaching lib/about.ts's
// reads (tests/test_session408.py counts a page that reaches the live set as one showing figures). Chain 800 moved it here.

/** The one rule: lib/about.ts open() and /data's Tables and Sources lists (lib/datasources.ts) read it. */
export const TOOL_HELD_TABLE = /^battery_stack/;

/** The same rule on a source registry id: the ERW's own derivation of a tool-held table ("erw:battery_stack"). */
export function toolHeldSource(source: string | undefined): boolean {
  return !!source && source.startsWith("erw:") && TOOL_HELD_TABLE.test(source.slice(4));
}
