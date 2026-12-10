// Chain 820, session 15001 (part A): the CO2 a modeled battery avoids or adds at its grid's average carbon intensity in
// each hour, read from data/battery_carbon.json (warehouse/derived/battery_carbon.py). Pure, no React. Drawn in the
// internal view only (app/cost-of-power/battery/Scenarios.tsx, the row "CO2 avoided"). Method: docs/methods/battery_carbon.md.
//
// The file holds, for each grid, strategy and duration, and for each step of round-trip efficiency and cycles a day the
// page offers, the last twelve months' sums per MW of rated power. A day on which the battery moves energy in an hour the
// intensity series does not hold is left out whole, and the cell says how many and which; nothing is scaled up.

export type CarbonCell = {
  t_avoided_per_mw: number | null;
  days_solved: number; days_carbon: number; days_out: number; days_out_list: string[];
  mwh_charged_per_mw: number; mwh_discharged_per_mw: number; t_charged_per_mw: number; t_discharged_per_mw: number;
  why: string;
};
export type CarbonCase = { months: string[]; days: number[]; intensity: { table: string; entity: string; variable: string }; summary: Record<string, CarbonCell> };
export type CarbonFile = { built: string; retrieved: Record<string, string>; cases: Record<string, CarbonCase> };
/** What the page hands the table: one case, without the monthly cells it does not draw. */
export type CarbonCaseView = { months: string[]; intensity: CarbonCase["intensity"]; summary: Record<string, CarbonCell>; built: string; retrieved: string };

export const CARBON_TABLE = "carbon_intensity_hourly";

/** The case of a grid, strategy and duration, trimmed for the page; null when the file holds none. */
export function carbonCase(file: CarbonFile, grid: string, strat: string, dur: number): CarbonCaseView | null {
  const c = file.cases[`${grid}|${strat}|${dur}`];
  if (!c) return null;
  return { months: c.months, intensity: c.intensity, summary: c.summary, built: file.built, retrieved: file.retrieved[CARBON_TABLE] ?? "not stated" };
}

export type CarbonAt = { ok: true; t: number; cell: CarbonCell } | { ok: false; why: string };
/** The tons for one scenario: its efficiency and cycles' cell, times the battery's MW. Not held when the case's months
 * are not the page's last twelve, when the step was not run, or when no day is left with intensity. */
export function carbonAt(c: CarbonCaseView | null, rte: number, cycles: number, mw: number, first: string | null, last: string | null): CarbonAt {
  if (!c) return { ok: false, why: "not built for this battery" };
  if (!first || !last || c.months[0] !== first || c.months[c.months.length - 1] !== last) {
    return { ok: false, why: `built for ${c.months[0]} to ${c.months[c.months.length - 1]}, not the page's twelve months` };
  }
  const cell = c.summary[`${rte}|${cycles}`];
  if (!cell) return { ok: false, why: "this step of efficiency and cycles was not run" };
  if (cell.t_avoided_per_mw === null) return { ok: false, why: cell.why || "no day held with intensity" };
  return { ok: true, t: cell.t_avoided_per_mw * mw, cell };
}

/** Whole metric tons with thousands separators, a minus when negative ("4,502", "-120"); `signed` adds a plus to a
 * positive difference ("+38"). */
export function tons(v: number, signed = false): string {
  const r = Math.round(v);
  return `${r < 0 ? "-" : signed && r > 0 ? "+" : ""}${Math.abs(r).toLocaleString("en-US")}`;
}
