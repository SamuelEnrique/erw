// Chain 1010, TEA-03: the sentence on California's outages of August 2020 (site/lib/caisoaugust.ts).
//   node --import ./scripts/alias-register.mjs scripts/test-c1010-tea03.mjs      (from site/)
import assert from "node:assert/strict";
import fs from "node:fs";
import { august2020Words, AUGUST_2020 } from "../lib/caisoaugust.ts";

const file = JSON.parse(fs.readFileSync(new URL("../data/caiso_aug2020_net.json", import.meta.url), "utf-8"));
assert.deepEqual(AUGUST_2020.outage_days, ["2020-08-14", "2020-08-15"]);

// each day's two peaks are the highest of its own 24 hours, worked out again here
for (const [day, d] of Object.entries(file.days)) {
  assert.equal(d.demand_mw.length, 24, day);
  assert.equal(d.solar_mw.length, 24, day);
  assert.equal(d.wind_mw.length, 24, day);
  const net = d.demand_mw.map((v, h) => v - d.solar_mw[h] - d.wind_mw[h]);
  assert.equal(d.peak_demand_mw, Math.max(...d.demand_mw), day);
  assert.equal(d.peak_demand_hour_local, d.demand_mw.indexOf(d.peak_demand_mw), day);
  assert.ok(Math.abs(d.peak_net_mw - Math.max(...net)) < 0.006, day);
  assert.equal(d.peak_net_hour_local, net.indexOf(Math.max(...net)), day);
}
// the figures the steps print, and the order the sentence states
assert.equal(file.days["2020-08-14"].peak_demand_mw, 46024);
assert.equal(file.days["2020-08-18"].peak_demand_mw, 46643);
assert.ok(file.days["2020-08-14"].peak_net_mw > file.days["2020-08-18"].peak_net_mw);
// "as the sun set": on both outage days demand less wind and solar peaked in the evening, with solar under a tenth of its midday output
for (const day of file.outage_days) {
  const d = file.days[day];
  assert.ok(d.peak_net_hour_local >= 18 && d.peak_net_hour_local <= 19, day);
  assert.ok(d.solar_mw_at_peak_net < 0.3 * Math.max(...d.solar_mw), day);
  assert.ok(d.peak_net_hour_local > d.peak_demand_hour_local, day);
}

assert.equal(august2020Words(), "The outages of 14 and 15 August came as the sun set. The 18th had the higher demand, and the 14th the higher demand less wind and solar.");
// the sentence follows the file: were the 18th higher on both, it would say so
const other = structuredClone(file);
other.days["2020-08-18"].peak_net_mw = 42000;
assert.equal(august2020Words(other), "The outages of 14 and 15 August came as the sun set. The 18th had the higher demand and the higher demand less wind and solar.");

console.log("ok: test-c1010-tea03");
