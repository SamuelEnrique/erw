// Energy Research Warehouse (ERW) site, chain 1010, item GEN-14: the gas peaker's 2024 at ERCOT's hub average, by
// the page's own model, for the cross-check row of the method note (USD per kW-year, the hours run, USD per MWh run).
// Prints the three figures; tests/test_c1010_gen14.py compares the note's words with them. No build, no request.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-gen14.mjs
import assert from "node:assert/strict";
import { register } from "node:module";

register("./font-stub-loader.mjs", import.meta.url);
const { modelOf } = await import("../app/cost-of-power/seller/model.ts");
const M = await modelOf({ asset: "peaker" });
assert.equal(M.iso, "ercot");
assert.ok(!M.atHub, "the hub average");
const y = M.ys.find((v) => v.y === "2024");
assert.ok(y && y.complete, "2024 is held whole");
const months = M.ms1.filter((r) => r.held && r.m.startsWith("2024"));
assert.equal(months.length, 12);
const kw = months.reduce((a, r) => a + r.revenue, 0) / 1000, mwh = months.reduce((a, r) => a + r.energy, 0);
assert.ok(Math.abs(kw - y.revenue / 1000) < 1e-9, "the year's bar is the months' sum");
console.log(`ok: ${kw.toFixed(2)} USD per kW-year over ${Math.round(mwh)} MWh per MW, ${((kw * 1000) / mwh).toFixed(2)} USD per MWh run`);
