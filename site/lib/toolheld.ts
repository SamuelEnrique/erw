// Energy Research Warehouse (ERW) site. Session 12410 (window 1's reviewer walk of 4 December 2026, Samuel's ruling: no
// battery tool is named to a reviewer): the battery tool's own tables (battery_stack_monthly, battery_stack_stress_daily,
// battery_stack_review_monthly), which /data, /about, /start and /terms leave out for every reader (the pages are static).
// Battery data from a publisher (EIA storage capacity, CAISO's battery series, fuel rows) is not the tool's and stays.
// Its own module, with no import, so that a page of words only (/terms) can use it without reaching lib/about.ts's
// reads (tests/test_session408.py counts a page that reaches the live set as one showing figures). Chain 800 moved it here.

/** The one rule: lib/about.ts open() and /data's Tables and Sources lists (lib/datasources.ts) read it. Session 13516
 * (laptop audit LB34): the seller tool's own table, merchant_revenue_monthly, and its registry id erw:merchant_revenue. */
export const TOOL_HELD_TABLE = /^battery_stack|^merchant_revenue(_monthly)?$/;

/** The same rule on a source registry id: the ERW's own derivation of a tool-held table ("erw:battery_stack"). */
export function toolHeldSource(source: string | undefined): boolean {
  return !!source && source.startsWith("erw:") && TOOL_HELD_TABLE.test(source.slice(4));
}

/** Chain 805, session 13512 (laptop audit LB7 and LB10, the ruling of 4 December 2026: batteries are out of the
 * reviewer's view): the registry rows /terms does not list. The words are lib/datasources.ts NOTE_WORDS, word for word
 * (tests/test_session13512_lbpages.py holds the two equal), here because /terms may import nothing that reaches the live
 * set; a natural gas storage report is gas, not a battery, and stays. The seller tool's own source is left out by id. */
export const HELD_SOURCE_WORDS = /batter|generator_earns|storage|shoulder|game/i;
const GAS = /natural[- ]gas|\bgas\b/i;
export function heldRegistryRow(s: { source?: string; report?: string }): boolean {
  const id = s.source ?? "";
  const report = s.report ?? "";
  if (id === "erw:merchant_revenue") return true;
  return (HELD_SOURCE_WORDS.test(id) || HELD_SOURCE_WORDS.test(report)) && !GAS.test(id) && !GAS.test(report);
}

/** Session 13520 (laptop audit LB51): the same rule on a catalogue table, so that /data's Tables list, a publisher's
 * tables count and lib/about.ts open() follow the Sources list: no tool-held table, and no table whose name or source id
 * carries a battery, storage or shoulder word (heldRegistryRow's words; "erw:storage_buildout", "caiso_battery_storage").
 * A natural gas storage table stays (its source "eia:natural-gas/stor/..."), and a list of outlets in source_report
 * ("Energy-Storage.news") is not an id: only a part with a colon is read as one. */
export function tableListed(r: { table_name: string; source_report?: string | null }): boolean {
  if (TOOL_HELD_TABLE.test(r.table_name)) return false;
  const ids = (r.source_report ?? "").split(";").map((x) => x.trim()).filter((x) => x.includes(":"));
  if (ids.some((id) => GAS.test(id))) return true;
  if (HELD_SOURCE_WORDS.test(r.table_name)) return false;
  return !ids.some((id) => heldRegistryRow({ source: id, report: id }));
}

/** Session 13516 (laptop audit LB35): the one rule for the registry rows a page lists, so that /terms ("The N data
 * sources this site lists") and /data ("Sources, by publisher") count the same rows: no news outlet (counted apart on
 * /terms), no tool-held source, no battery, storage, shoulder or seller row (heldRegistryRow), and not the ERW's own
 * model usage (anthropic:, a bill, not a data source; first-visit /data FD32). */
export function registryListed(s: { source?: string; report?: string }): boolean {
  if ((s.report ?? "").startsWith("news stories")) return false;
  if ((s.source ?? "").startsWith("anthropic:")) return false;
  return !toolHeldSource(s.source) && !heldRegistryRow(s);
}
