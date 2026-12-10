// Energy Research Warehouse (ERW) site, chain 840 (part D): the large-load page's marginal row, the library alone.
//
//   node --import ./scripts/alias-register.mjs scripts/test-load-carbon-marginal.mjs
//
// Prints one line per assertion; exits 1 if any fails.
import * as L from "../lib/loadcarbonmarginal.ts";

let failed = 0;
const ok = (cond, words) => { console.log(`${cond ? "ok  " : "FAIL"} ${words}`); if (!cond) failed += 1; };

const file = { built: "b", table: "epa_avert_marginal_co2_hourly", retrieved: "r", publisher: "EPA", grids: { ercot: { entity: "avert:texas", standard_utc: -6, months: { "2026-01": 500, "2026-02": 600, "2026-03": 700 } } } };
const flat = [{ m: "2026-01", energy: 744, held: 744 }, { m: "2026-02", energy: 672, held: 672 }, { m: "2026-03", energy: 744, held: 744 }];
const l12 = ["2026-01", "2026-02", "2026-03"];

const all = L.l12Marginal("ercot", flat, l12, new Set(l12), file);
ok(all.ok && Math.abs(all.kgPerMwh - (744 * 500 + 672 * 600 + 744 * 700) / 2160) < 1e-9, "the energy-weighted mean of the months");
ok(all.ok && Math.abs(all.tonnesPerMw - (all.kgPerMwh * 2160) / 1000) < 1e-9, "the tonnes a year on the year's whole energy");
const some = L.l12Marginal("ercot", flat, l12, new Set(["2026-01", "2026-03"]), file);
ok(some.ok && some.months === 2 && Math.abs(some.kgPerMwh - 600) < 1e-9, "only the months the average figure counted");
ok(some.ok && Math.abs(some.tonnesPerMw - (600 * 2160) / 1000) < 1e-9, "the rate applied to the whole year's energy, as the average figure is");
const other = L.l12Marginal("spp", flat, l12, new Set(l12), file);
ok(!other.ok && /Texas \(ERCOT\) and California \(CAISO\) only/.test(other.why), "another grid: no rate, and why");
const none = L.l12Marginal("ercot", flat, l12, new Set(), file);
ok(!none.ok, "no month counted: no rate");
ok(/not computed for a load that does not draw the same power/.test(L.marginalWords(all, "flex", 100)), "a load that does not run flat: not computed");
ok(L.marginalWords(all, "flat", 100).includes("t a year for 100 MW"), "the flat load's words carry the tonnes for the size");
ok(L.FILE.grids.ercot && L.FILE.grids.caiso && !L.FILE.grids.spp, "the file holds ERCOT and CAISO, no other grid");

if (failed) { console.log(`${failed} failed`); process.exit(1); }
console.log("all pass");
