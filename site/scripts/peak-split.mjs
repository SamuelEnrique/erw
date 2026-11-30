// Energy Research Warehouse (ERW) site: the hub page's on-peak split (lib/peakblock.ts) over times given on standard input,
// one "<grid> <UTC time>" a line; prints 1 (on-peak) or 0 a line. tests/test_c795_prices_peak.py sets it against the price
// board's own is_peak (warehouse/derived/price_board.py). Nothing is read or written.
//   node --import ./scripts/tsx-register.mjs scripts/peak-split.mjs < times.txt
import fs from "node:fs";

const { splitPeak } = await import("../lib/peakblock.ts");
const byGrid = new Map();
fs.readFileSync(0, "utf-8").split(/\r?\n/).filter(Boolean).forEach((line, i) => {
  const [grid, t] = line.split(" ");
  if (!byGrid.has(grid)) byGrid.set(grid, []);
  byGrid.get(grid).push({ entity: "", variable: "", ts_utc: t, value: i, unit: "" });   // value: the line's number, nothing else
});
const out = [];
for (const [grid, rows] of byGrid) {
  const s = splitPeak(rows, grid);
  for (const r of s.on) out[r.value] = 1;
  for (const r of s.off) out[r.value] = 0;
}
process.stdout.write(out.join("\n") + "\n");
