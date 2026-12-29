// Energy Research Warehouse (ERW) site, chain 1010, item GEN-04: with the gas peaker at ERCOT's West hub and West load
// zone, "What a generator earns" says a gas plant in West Texas buys at Waha, not at Henry Hub, and shows what its own
// rule gives for 2025 with gas a stated gap lower. The two figures are worked out again here from the page's files
// and compared with what the page draws. The page is drawn to HTML with the site's own code. No build, no request,
// nothing written.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-gen04.mjs      (tests/test_c1010_gen04.py runs it)
import assert from "node:assert/strict";
import fs from "node:fs";
import { register } from "node:module";
import { renderToStaticMarkup } from "react-dom/server";

register("./font-stub-loader.mjs", import.meta.url);
const { WAHA, WAHA_PLACES, gasLower } = await import("../lib/seller/waha.ts");
const { modelOf, HUBS, snapshot } = await import("../app/cost-of-power/seller/model.ts");
const { peakerOver, HEAT_RATE, VOM } = await import("../lib/merchant.ts");
const HB = await import("../lib/sellerhubs.ts");
const { default: Seller } = await import("../app/cost-of-power/seller/page.tsx");

globalThis.__erwCookies = {};
const draw = async (query) => renderToStaticMarkup(await Seller({ searchParams: Promise.resolve(Object.fromEntries(new URLSearchParams(query))) }));
const text = (html) => html.replace(/<[^>]+>/g, "").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ");
const comma = (v) => Math.round(v).toLocaleString("en-US");
const file = (rel) => JSON.parse(fs.readFileSync(new URL(`../data/seller/hubs/${rel}`, import.meta.url), "utf8"));
const snap = snapshot();
const placeOf = (hub) => HB.hubIso(snap.isos.ercot, file(HUBS.grids.ercot.file), file(HUBS.grids.ercot.hubs[hub].file));

assert.deepEqual(WAHA_PLACES.ercot, ["HB_WEST", "LZ_WEST"]);
assert.equal(WAHA.year, "2025");
assert.equal(WAHA.average, null, "no Waha average is typed without its publisher's page");

// the list's figures, at the default heat rate and variable O&M: 178 and 64 at the hub, 250 and 114 at the zone,
// with gas USD 2.389 lower; Henry Hub's 2025 mean is 3.54
const LIST = { HB_WEST: [178, 64], LZ_WEST: [250, 114] };
for (const hub of WAHA_PLACES.ercot) {
  const s = placeOf(hub);
  // 1. worked out again here, by the page's rule, hour by hour
  let asIs = 0, lower = 0, sum = 0, n = 0;
  for (let k = 1; k <= 12; k++) {
    const m = s.months[`2025-${String(k).padStart(2, "0")}`];
    assert.ok(m, `${hub}: 2025-${k} is held`);
    for (let i = m.i0; i < m.i1; i++) {
      const p = s.price[i], g = s.hh[i];
      if (p === null || g === null || p === undefined || g === undefined) continue;
      sum += g; n++;
      const c = g * HEAT_RATE + VOM, c2 = (g - WAHA.gap) * HEAT_RATE + VOM;
      if (p > c) asIs += p - c;
      if (p > c2) lower += p - c2;
    }
  }
  const got = gasLower(s, HEAT_RATE, VOM);
  assert.ok(got && !got.sourced);
  assert.ok(Math.abs(got.asIs - asIs / 1000) < 1e-6 && Math.abs(got.lower - lower / 1000) < 1e-6, `${hub}: the function is the rule`);
  assert.ok(Math.abs(got.henry - sum / n) < 1e-9);
  assert.equal(got.henry.toFixed(2), "3.54", "Henry Hub's 2025 mean");
  assert.deepEqual([Math.round(got.lower), Math.round(got.asIs)], LIST[hub], `${hub}: the list's figures`);
  // 2. the page's own 2025 for the place is the figure the sentence calls "not <y>"
  const M = await modelOf({ asset: "peaker", hub });
  const y = M.ys.find((v) => v.y === "2025");
  assert.ok(y && y.complete && Math.abs(y.revenue / 1000 - got.asIs) < 0.005, `${hub}: the page's own 2025 (${y && (y.revenue / 1000).toFixed(2)}) is the sentence's (${got.asIs.toFixed(2)})`);
  // 3. the page drawn
  const html = await draw(`asset=peaker&hub=${hub}`);
  const m = html.match(/<p[^>]*data-waha="([^"]+)"[^>]*>(.*?)<\/p>/s);
  assert.ok(m && m[1] === hub, `${hub}: the page holds the sentence`);
  const said = text(m[2]);
  assert.ok(said.includes("Waha"), said);
  assert.ok(said.startsWith("A gas plant in West Texas buys at Waha, not at Henry Hub."), said);
  assert.ok(said.includes(`Henry Hub, which averaged USD ${got.henry.toFixed(2)} per MMBtu in 2025`), said);
  assert.ok(said.includes(`With gas USD ${got.gap.toFixed(2)} cheaper in every hour, this rule gives USD ${comma(got.lower)} per kW for 2025, not ${comma(got.asIs)}.`), said);
  assert.ok(!/1\.15/.test(said), "no Waha average is printed without its publisher");
  assert.equal(html.match(/data-waha-lower="([^"]+)"/)[1], got.lower.toFixed(2));
  assert.equal(html.match(/data-waha-as-is="([^"]+)"/)[1], got.asIs.toFixed(2));
  // 4. the reader's own heat rate moves both figures
  const html9 = await draw(`asset=peaker&hub=${hub}&hr=9`);
  const g9 = gasLower(s, 9, VOM);
  assert.equal(html9.match(/data-waha-lower="([^"]+)"/)[1], g9.lower.toFixed(2));
  assert.ok(g9.lower > got.lower && g9.asIs > got.asIs);
}

// 5. nowhere else: the hub average, another hub, solar at the West hub, another grid
for (const q of ["asset=peaker", "asset=peaker&hub=HB_NORTH", "asset=solar&hub=HB_WEST", "iso=caiso&asset=peaker", "iso=spp&asset=peaker"]) {
  assert.ok(!(await draw(q)).includes("data-waha"), `no sentence for ${q}`);
}

// 6. with a publisher's average the sentence is the list's, the gap Henry Hub's mean less the average (a made-up
//    publisher, in the function only: the page holds none)
{
  const s = placeOf("HB_WEST");
  const g = gasLower(s, HEAT_RATE, VOM, { year: "2025", gap: 0, average: 1.5, source: "a made-up publisher", url: "https://example.org/" });
  assert.ok(g && g.sourced && Math.abs(g.gap - (g.henry - 1.5)) < 1e-12);
  assert.equal(gasLower(s, HEAT_RATE, VOM, { year: "2025", gap: 9, average: null, source: null, url: null }), null, "a gap that takes gas below zero draws nothing");
  assert.equal(gasLower(s, HEAT_RATE, VOM, { year: "2017", gap: 1, average: null, source: null, url: null }), null, "a year not held draws nothing");
}
// the function leaves the page's own rule alone
assert.equal(typeof peakerOver, "function");

console.log(`ok: West hub ${LIST.HB_WEST.join(" and ")}, West zone ${LIST.LZ_WEST.join(" and ")} USD per kW for 2025, gas USD ${WAHA.gap} lower`);
