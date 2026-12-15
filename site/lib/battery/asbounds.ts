// Chain 900, session 21011 (part C): a battery's ancillary income in ERCOT between two bounds, read from
// data/battery_as_bounds.json (warehouse/derived/battery_as_bounds.py). Pure, no React. Drawn in the internal view only,
// ERCOT only (app/cost-of-power/battery/AncillaryBounds.tsx, under the income table). Method: docs/methods/battery_stack.md,
// "Ancillary income between two bounds".
//
// Upper bound: the model's ancillary income (battery_stack_monthly), every MW it offers cleared at the hour's day-ahead
// price. Lower bound: what ERCOT's storage fleet was awarded day-ahead for the same services, per MW of every storage
// resource (ercot_storage_dam_awards_monthly), applied to the reader's MW. Both summed over the months both tables hold
// whole; nothing is scaled to a year.

export const AS_SERVICES = ["regup", "regdn", "rrs", "ecrs", "nspin"] as const;
export type AsService = (typeof AS_SERVICES)[number] | "ancillary";
export const AS_NAMES: Record<AsService, string> = {
  regup: "Regulation up", regdn: "Regulation down", rrs: "Responsive reserve", ecrs: "ERCOT contingency reserve", nspin: "Non-spinning reserve", ancillary: "All ancillary services",
};
type BySvc = Record<AsService, number | null>;
export type AsCase = {
  class: string; whole_months: string[]; class_months: string[]; class_mw_range: [number, number] | null;
  sums: { energy: number | null; upper: BySvc; fleet: BySvc }; class_sums: { upper: BySvc; fleet: BySvc; cls: BySvc };
};
export type AsFile = { built: string; tables: Record<string, { retrieved: string }>; cases: Record<string, AsCase> };

export type AsRow = { key: AsService; name: string; upper: number; lower: number; share: number | null };
export type AsView = {
  first: string; last: string; months: number; mw: number; rows: AsRow[]; energy: number;
  totalUpper: number; totalLower: number; cls: { name: string; first: string; last: string; months: number; mwLow: number; mwHigh: number; model: number; fleet: number; cls: number } | null;
  built: string; retrieved: { model: string; awards: string };
};

const CLASS_NAMES: Record<string, string> = {
  "ercot:esr_class_2_to_4h": "resources of 2 to 4 hours", "ercot:esr_class_4h_and_over": "resources of 4 hours and over",
};

/** The view for the reader's grid, strategy, hours and MW: dollars over the months both tables hold whole, or null
 * when the grid is not ERCOT, the case is not held, or a figure is missing. */
export function asBounds(file: AsFile, grid: string, strat: string, dur: number, mw: number): AsView | null {
  if (grid !== "ercot" || !(mw > 0)) return null;
  const c = file?.cases?.[`${strat}|${dur}`];
  if (!c || !c.whole_months.length || c.sums.energy === null) return null;
  const rows: AsRow[] = [];
  for (const k of [...AS_SERVICES, "ancillary"] as AsService[]) {
    const u = c.sums.upper[k], l = c.sums.fleet[k];
    if (u === null || l === null) return null;
    rows.push({ key: k, name: AS_NAMES[k], upper: u * mw, lower: l * mw, share: u > 0 ? (100 * l) / u : null });
  }
  const all = rows[rows.length - 1];
  const energy = c.sums.energy * mw;
  const cs = c.class_sums;
  const cls = c.class_months.length && c.class_mw_range && cs.upper.ancillary !== null && cs.fleet.ancillary !== null && cs.cls.ancillary !== null
    ? { name: CLASS_NAMES[c.class] ?? c.class, first: c.class_months[0], last: c.class_months[c.class_months.length - 1], months: c.class_months.length,
        mwLow: c.class_mw_range[0], mwHigh: c.class_mw_range[1], model: cs.upper.ancillary * mw, fleet: cs.fleet.ancillary * mw, cls: cs.cls.ancillary * mw }
    : null;
  return {
    first: c.whole_months[0], last: c.whole_months[c.whole_months.length - 1], months: c.whole_months.length, mw, rows, energy,
    totalUpper: energy + all.upper, totalLower: energy + all.lower, cls, built: file.built,
    retrieved: { model: file.tables?.battery_stack_monthly?.retrieved ?? "not stated", awards: file.tables?.ercot_storage_dam_awards_monthly?.retrieved ?? "not stated" },
  };
}
