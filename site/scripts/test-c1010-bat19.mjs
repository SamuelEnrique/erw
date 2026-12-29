// Energy Research Warehouse (ERW) site, chain 1010, items BAT-19 with BIL-06, and BIL-05: /battery/customer drawn to
// HTML without a build, one check an item.
//   BAT-19, BIL-06  under the first sentence, in sight: "This is the saving on the bill, not a return: what the battery
//                   costs is not counted." and, while the page shows its example (Seattle City Light's time-of-use
//                   rates), "It is taken to be on the city's optional time-of-use rate already."
//   BIL-05          the line under "How long your peak lasts", and beside a battery whose power is over a quarter of the
//                   peak: "A bigger battery meets a longer peak, so it takes less off for each kW." The 85 percent of
//                   chain 795 stays as it is.
// Prints one JSON line, { "BAT-19": "ok" | why not, "BIL-05": ... }, and exits 1 if either fails. No request, no file.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-bat19.mjs      (tests/test_c1010_bat19.py runs it)
import assert from "node:assert/strict";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const lib = await import("../lib/customerbattery.ts");
const { Calc } = await import("../app/battery/customer/Calc.tsx");
const words = (s) => s.replace(/<!--.*?-->/g, "").replace(/<[^>]+>/g, " ").replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/\s+/g, " ").replace(/ ([,.;:)])/g, "$1");
// nothing before the place is a fold left closed
const inSight = (html, at) => { const before = html.slice(0, at); const open = (before.match(/<details(?![^>]* open)[^>]*>/g) ?? []).length; return open <= (before.match(/<\/details>/g) ?? []).length; };
function typed(t) {
  const kept = lib.FIELDS.map((f) => f.start);
  lib.FIELDS.forEach((f) => { f.start = t[f.key] ?? ""; });
  try { return renderToStaticMarkup(h(Calc)); } finally { lib.FIELDS.forEach((f, i) => { f.start = kept[i]; }); }
}
const NOT = "This is the saving on the bill, not a return: what the battery costs is not counted.";
const CITY = "It is taken to be on the city's optional time-of-use rate already.";
const BIG = "A bigger battery meets a longer peak, so it takes less off for each kW.";
const own = { peakKw: "500", demandCharge: "18", peakRate: "0.22", offPeakRate: "0.09", batteryKw: "200", batteryKwh: "800", peakHours: "4", days: "22", roundTrip: "85" };

const out = {};
const item = (id, fn) => { try { fn(); out[id] = "ok"; } catch (e) { out[id] = String(e.message ?? e).slice(0, 900); } };

item("BAT-19", () => {
  // the page as it opens, on its example
  const html = renderToStaticMarkup(h(Calc, { opensWith: lib.EXAMPLE }));
  const at = html.indexOf('data-not-a-return="');
  assert.ok(at > 0, "the paragraph is drawn with the example");
  assert.ok(inSight(html, at), "outside a closed fold");
  assert.ok(at > html.indexOf('data-result="summary"'), "under the first sentence");
  assert.ok(at < html.indexOf("Saved a year"), "above the three figures");
  const said = words(html);
  assert.ok(said.includes(`${NOT} ${CITY}`), said.slice(said.indexOf("In this example"), said.indexOf("In this example") + 600));
  assert.ok(lib.EXAMPLE.tariff.includes("Seattle City Light's time-of-use rates"), "the example is the city's time-of-use tariff");
  // a reader's own numbers: the saving is still not a return, and no city is named
  const mine = words(typed(own));
  assert.ok(mine.includes(NOT), "said on a reader's own numbers");
  assert.ok(!mine.includes(CITY), "no city's rate is named once the example is gone");
  // nothing typed: no result, no sentence
  const waiting = words(typed({}));
  assert.ok(!waiting.includes(NOT), "no sentence without a result");
  assert.ok(!html.includes(String.fromCharCode(0x2014)));
});

item("BIL-05", () => {
  const f = lib.FIELDS.find((x) => x.key === "peakHours");
  assert.ok(f.hint.endsWith(BIG), `the line under the field: ${f.hint}`);
  assert.ok(f.hint.includes("How long your own demand stays near its highest, in the hours your demand charge counts. The battery must hold its discharge this long to lower the peak."), "the line keeps what it said");
  assert.equal(lib.BIGGER_SHARE, 0.25);
  // 200 kW on a 500 kW peak: over a quarter
  const big = typed(own);
  const at = big.indexOf('data-bigger-battery="');
  assert.ok(at > 0, "drawn beside a battery over a quarter of the peak");
  assert.ok(inSight(big, at));
  assert.ok(at > big.indexOf("From shaving the peak") && at < big.indexOf("From shifting energy"), "beside the peak's figure");
  const tile = words(big.slice(big.indexOf("From shaving the peak"), big.indexOf("From shifting energy")));
  assert.ok(tile.includes(BIG), tile);
  // the example: 100 kW on 400 kW is a quarter, not over it; a 5 kW battery on 62.5 kW is under
  assert.ok(!renderToStaticMarkup(h(Calc, { opensWith: lib.EXAMPLE })).includes("data-bigger-battery"), "not at a quarter exactly");
  assert.ok(!typed({ ...own, batteryKw: "5", batteryKwh: "13.5", peakKw: "62.5" }).includes("data-bigger-battery"), "not under a quarter");
  assert.ok(typed({ ...own, batteryKw: "126", batteryKwh: "504" }).includes("data-bigger-battery"), "126 kW on 500 kW is over");
  // the 85 percent is left, and the figures with it: the browser proof's case
  assert.equal(lib.SHAVE_SHARE, 0.85);
  assert.equal(lib.SHAVE_HOURS, 4);
  const s = lib.saving({ peakKw: 500, demandCharge: 18, peakRate: 0.22, offPeakRate: 0.09, batteryKw: 200, batteryKwh: 800, peakHours: 4, days: 22, roundTrip: 85 });
  assert.equal(s.shavedKw, 170);
  assert.ok(words(big).includes("lowers the bill by $5,068 a month, $60,822 a year"), "no figure moved");
});

console.log(JSON.stringify(out));
process.exit(Object.values(out).every((v) => v === "ok") ? 0 : 1);
