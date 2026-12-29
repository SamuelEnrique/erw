// Energy Research Warehouse (ERW) site, chain 1010, item BAT-01: the battery tab's sentence on real batteries, added
// up by the page's own function from the page file (data/battery_real_fleet.json) and drawn to HTML by its own
// component, no build and no network.
//   node --import ./scripts/tsx-register.mjs scripts/test-c1010-bat01.mjs
import assert from "node:assert/strict";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const { realFleet, whenWords, FLEET_HOURS, REAL_FLEET } = await import("../lib/battery/realfleet.ts");
const { RealFleet } = await import("../app/cost-of-power/battery/RealFleet.tsx");

const text = (pair, more) => renderToStaticMarkup(h(RealFleet, { pair, more })).replace(/<[^>]+>/g, "").replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/\s+/g, " ");

// 1. the page's default battery (4 hours, perfect foresight): the owner's sentence, to the cent
const d = realFleet("foresight", 4);
assert.deepEqual(d.months, ["2026-02", "2026-03", "2026-04", "2026-05", "2026-06", "2026-07"]);
assert.equal(d.model.toFixed(2), "31.19");
assert.equal(d.fleet.toFixed(2), "7.17");
const said = text(d);
assert.ok(said.includes("Real batteries earned far less. From February to July 2026 this battery would have earned USD 31.19 per kW; Texas's whole fleet, which holds 1.83 hours on average, earned 7.17."), said);
assert.ok(said.includes("Contracts outside the market are in neither figure."), said);
assert.ok(said.includes("(ERW table ercot_storage_rt_monthly)"), said);
assert.equal(FLEET_HOURS.hours, 1.83);
const html = renderToStaticMarkup(h(RealFleet, { pair: d }));
assert.ok(html.includes(`href="${FLEET_HOURS.url}"`), "the fleet's hours carry their document");
assert.ok(html.includes('data-real-fleet="2026-02,2026-03,2026-04,2026-05,2026-06,2026-07"'), html);

// 2. the pair follows the battery shown: every strategy and duration has the same fleet figure and its own model figure
for (const strat of ["foresight", "dayahead"]) for (const dur of [2, 4, 8]) {
  const p = realFleet(strat, dur);
  assert.equal(p.fleet, d.fleet);
  assert.equal(p.model, d.months.reduce((a, m) => a + REAL_FLEET.model[`${strat}_${dur}h`][m], 0) / 1000);
  assert.ok(text(p).includes(`this battery would have earned USD ${p.model.toFixed(2)} per kW`));
}
assert.ok(realFleet("dayahead", 2).model < d.model);

// 3. a month the model does not hold whole, or a case the file does not hold: no sentence, never a part of one
const less = (file, drop) => ({ ...file, model: { ...file.model, foresight_4h: Object.fromEntries(Object.entries(file.model.foresight_4h).filter(([m]) => m !== drop)) } });
assert.equal(realFleet("foresight", 4, less(REAL_FLEET, "2026-05")), null);
assert.equal(realFleet("foresight", 6, REAL_FLEET), null);
assert.equal(realFleet("foresight", 4, { ...REAL_FLEET, months: [], fleet: {} }), null);

// 4. the claim follows the figures (made-up files, to test the words alone): "far less" at half or under, "less" under,
//    no claim when the fleet made as much or more
const made = (m, f) => realFleet("foresight", 4, { fleet_table: "t", model_table: "u", model_entity: "e", months: ["2026-02"], fleet: { "2026-02": f }, model: { foresight_4h: { "2026-02": m } } });
assert.equal(made(10000, 5000).less, "far less");
assert.ok(text(made(10000, 8000)).startsWith("Real batteries earned less. In February 2026 this battery would have earned USD 10.00 per kW;"), text(made(10000, 8000)));
assert.ok(text(made(10000, 12000)).startsWith("In February 2026 this battery would have earned USD 10.00 per kW;"), text(made(10000, 12000)));

// 5. the months in words
assert.equal(whenWords(["2026-02", "2026-03"]), "From February to March 2026");
assert.equal(whenWords(["2025-12", "2026-01", "2026-02"]), "From December 2025 to February 2026");
assert.equal(whenWords(["2026-02", "2026-04"]), "In February 2026, April 2026");

// 6. the page's link is drawn where it is handed in, and no em dash
assert.ok(text(d, "How the fleet is counted.").trim().endsWith("How the fleet is counted."));
assert.ok(!html.includes(String.fromCharCode(0x2014)));
console.log("test-c1010-bat01: ok");
