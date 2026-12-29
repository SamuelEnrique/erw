// Energy Research Warehouse (ERW) site, chain 1010, item BAT-03: the battery tab's line on the highest and the lowest
// whole year held, drawn to HTML by its own component, no build and no network. The price years are made up for the
// drawing (round figures no table holds) so the test reads the words, not a day's data.
//   node --import ./scripts/tsx-register.mjs scripts/test-c1010-bat03.mjs
import assert from "node:assert/strict";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const { YearsLine, uriYear } = await import("../app/cost-of-power/battery/Years.tsx");

const year = (entity, y, value) => ({ id: `year_${y}`, kind: "year", from: `${y}-01`, to: `${y}-12`, months: 12, whole: true, value, unit: "USD/kW-year", entity, variable: `battery_dayahead_4h_year_${y}`, ts: `${y}-01-01T00:00:00Z` });
const text = (ws) => renderToStaticMarkup(h(YearsLine, { ws, size: "100 MW" })).replace(/<[^>]+>/g, "").replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/\s+/g, " ");

// 1. ERCOT, 2021 the highest year: Uri is named beside it, and no NPV is drawn
const ercot = text([year("ercot:HB_HUBAVG", 2021, 3000), year("ercot:HB_HUBAVG", 2024, 50), year("ercot:HB_HUBAVG", 2025, 40)]);
assert.ok(ercot.includes("USD 3,000.00 per kW in 2021, the year of Winter Storm Uri, in its highest whole year held and USD 40.00 per kW in 2025 in its lowest."), ercot);
assert.ok(!/NPV/.test(ercot), ercot);
assert.ok(!/million|billion/.test(ercot), ercot);
assert.ok(ercot.includes('The "Price years" choice in the box prices the page on any of them.'), ercot);

// 2. another grid, or ERCOT without 2021 at either end: no storm is named
const caiso = text([year("caiso:TH_NP15_GEN-APND", 2021, 90), year("caiso:TH_NP15_GEN-APND", 2024, 50)]);
assert.ok(!caiso.includes("Uri"), caiso);
const later = text([year("ercot:HB_HUBAVG", 2021, 45), year("ercot:HB_HUBAVG", 2023, 90), year("ercot:HB_HUBAVG", 2025, 40)]);
assert.ok(!later.includes("Uri"), later);
assert.equal(uriYear({ id: "year_2021", entity: "ercot:HB_NORTH" }), true);
assert.equal(uriYear({ id: "year_2022", entity: "ercot:HB_NORTH" }), false);
assert.equal(uriYear({ id: "year_2021", entity: "caiso:TH_NP15_GEN-APND" }), false);

// 3. one whole year only: no line
assert.equal(renderToStaticMarkup(h(YearsLine, { ws: [year("ercot:HB_HUBAVG", 2021, 3000)], size: "100 MW" })), "");

// 4. no em dash
assert.ok(!ercot.includes(String.fromCharCode(0x2014)));
console.log("test-c1010-bat03: ok");
