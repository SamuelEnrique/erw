// Energy Research Warehouse (ERW) site, session 30074 (chain 970, row AF7): the reuse line under each finding, in the words Samuel approved on
// 22 December 2026 (docs/reviews/rulings-2026-12-22.md): "You may quote this and reprint the chart. Credit: Energy Research Warehouse, from"
// and the publisher's name. A daily finding names its publisher itself. A finding card names its sources in its source line, so the
// publishers are read there; a card that names none, or that rests on a grid held for a license, gets no line: no reuse is granted on it.
import { licenseHeldGrid } from "./license";

export const REUSE = "You may quote this and reprint the chart. Credit: Energy Research Warehouse, from";

/** Each publisher's name, by the words a card's source line calls it. */
const NAMED: [RegExp, string][] = [
  [/\bERCOT\b/, "Electric Reliability Council of Texas (ERCOT)"],
  [/\bCAISO\b/, "California Independent System Operator (CAISO)"],
  [/\bSPP\b/, "Southwest Power Pool (SPP)"],
  [/\bPUCT\b/, "Public Utility Commission of Texas (PUCT)"],
  [/\bEIA\b/, "U.S. Energy Information Administration (EIA)"],
  [/\bBerkeley Lab\b/, "Lawrence Berkeley National Laboratory"],
  [/\bCDC\/NCHS\b/, "National Center for Health Statistics (CDC)"],
];

const listed = (names: string[]) => (names.length < 2 ? names.join("") : `${names.slice(0, -1).join(", ")} and ${names[names.length - 1]}`);

/** The publishers a card's source line names. A table's name is in small letters (eia_fuel_spot_prices), so it is never read as one. */
export const publishersOf = (sourceLine: string): string[] => NAMED.filter(([re]) => re.test(sourceLine)).map(([, name]) => name);

export const reuseLine = (publishers: string[]): string | null => (publishers.length ? `${REUSE} ${listed(publishers)}.` : null);

/** The line of a finding card, or null: no publisher named, or a grid of the card held for a license. */
export function cardReuse(sourceLine: string, now: Date = new Date()): string | null {
  const names = publishersOf(sourceLine);
  const held = ["ERCOT", "CAISO", "SPP"].some((g) => names.some((n) => n.includes(`(${g})`)) && licenseHeldGrid(g, now));
  return held ? null : reuseLine(names);
}
