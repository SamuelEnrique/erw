// Energy Research Warehouse (ERW), chain 990: does a page hand a visitor's browser the numbers of a held grid's chart line?
//   node docs/state/c990/tools/held_drawn.mjs <base>
// Reads each measured page's HTML as a visitor and looks in the data the page's scripts carry for a line named for PJM, MISO,
// NYISO or ISO-NE that comes with points. Prints the page, the name, how many points and no value. A hit is a place to look:
// EIA's own public figures for those grids are drawn on some pages by right.
import fs from "node:fs";
const base = process.argv[2];
// a second argument looks for another name: "ERCOT" is the control that shows the reader sees a drawn line
const NAMES = new RegExp(`"(?:label|name)":"([^"]*(?:${process.argv[3] ?? "PJM|MISO|NYISO|ISO-NE|New England|New York"})[^"]*)"`, "g");
const pages = fs.readFileSync("docs/state/c990/measure.csv", "utf-8").split("\n").slice(1).filter(Boolean).map((l) => l.split(",")[0]);
const out = await Promise.all(pages.map(async (p) => {
  const u = (await (await fetch(base + p)).text()).replace(/\\"/g, '"');
  const hits = new Map();
  for (const m of u.matchAll(NAMES)) {
    // the points may be numbers, pairs or objects: count the numbers between "points": [ and the line's end
    const at = u.slice(m.index, m.index + 600).search(/"(?:points|values|data)":\[/);
    if (at < 0) continue;
    const rest = u.slice(m.index + at, m.index + at + 40000), end = rest.slice(12).search(/"(?:label|name)":"/);
    const n = ((end < 0 ? rest : rest.slice(0, end + 12)).match(/-?\d+\.?\d*/g) ?? []).length;
    if (n > 10) hits.set(m[1], Math.max(hits.get(m[1]) ?? 0, n));
  }
  return [p, [...hits]];
}));
for (const [p, h] of out.sort()) if (h.length) console.log(p, h.map(([k, n]) => `${k}: ${n}`).join("; ").slice(0, 300));
console.log(`${out.filter(([, h]) => h.length).length} of ${out.length} pages`);
