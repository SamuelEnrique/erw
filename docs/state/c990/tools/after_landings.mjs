// Energy Research Warehouse (ERW), chain 990: which pages have nothing named left once a set of rows is on main.
//   node docs/state/c990/tools/after_landings.mjs   prints the lists as markdown; the rows written by window 1 are in LAND below
import { TOOLS, PAGES } from "../verdicts.mjs";
export const LAND = { 1: 21, 45: 21, 32: 22, 33: 22, 40: 22, 25: 23, 44: 23, 5: 24, 13: 25, 17: 25, 18: 25, 19: 25, 23: 25, 24: 26, 36: 26, 28: 27, 34: 27, 35: 27, 42: 27, 46: 27, 3: 28, 14: 28, 8: 29, 9: 29, 12: 29, 11: 30, 20: 30, 22: 30, 27: 31, 29: 31, 31: 31, 37: 32, 41: 32, 47: 33, 48: 33, 43: 34, 6: 35, 16: 36, 38: 43, 10: 38, 49: 39, 51: 39, 52: 39, 53: 39, 7: 40, 21: 41, 50: 41, 54: 42, 55: 57, 56: 59, 57: 58 };
const none = [], word = [], left = [];
for (const e of [...TOOLS, ...PAGES]) {
  if (e.v !== "M") continue;
  const all = (e.m.match(/C990-\d+/g) || []).map((x) => +x.slice(5)), rest = all.filter((n) => !(n in LAND));
  if (!all.length) left.push(`${e.n} (no row: its line says why)`);
  else if (!rest.length) none.push(e.n);
  else if (rest.every((n) => n === 26)) word.push(e.n);
  else left.push(`${e.n} (${rest.map((n) => "C990-" + n).join(", ")})`);
}
console.log(`- **Nothing named left (${none.length}):** ${none.join("; ")}.\n- **Only your word on downloads left, question 2 (${word.length}):** ${word.join("; ")}.\n- **More left (${left.length}):** ${left.join("; ")}.`);
