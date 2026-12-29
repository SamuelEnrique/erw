// Energy Research Warehouse (ERW) site, chain 1010, item GEN-01: under the income table of "What a generator earns",
// ERCOT solar, the page says its energy per MW is too high and sets EIA's plant reports beside its own figure for the
// same twelve months. Both figures are worked out again here from the two files and compared with what the page
// draws. The page is drawn to HTML with the site's own code. No build, no request, nothing written.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-gen01.mjs      (tests/test_c1010_gen01.py runs it)
import assert from "node:assert/strict";
import fs from "node:fs";
import { register } from "node:module";
import { renderToStaticMarkup } from "react-dom/server";

register("./font-stub-loader.mjs", import.meta.url);
const read = (rel) => JSON.parse(fs.readFileSync(new URL(rel, import.meta.url), "utf8"));
const FILE = read("../data/seller_fleet_check.json");
const { fleetCheck, howMuchWords, aboutTen, beforeListing, FLEET_CHECK_FLOOR } = await import("../lib/seller/fleetcheck.ts");
const { modelOf } = await import("../app/cost-of-power/seller/model.ts");
const { default: Seller } = await import("../app/cost-of-power/seller/page.tsx");

globalThis.__erwCookies = {};
const draw = async (query) => renderToStaticMarkup(await Seller({ searchParams: Promise.resolve(Object.fromEntries(new URLSearchParams(query))) }));
const text = (html) => html.replace(/<[^>]+>/g, "").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ");
const comma = (v) => Math.round(v).toLocaleString("en-US");

// 1. the words of a gap
assert.equal(howMuchWords(0.195), "about a fifth");
assert.equal(howMuchWords(0.225), "about a quarter");
assert.equal(howMuchWords(0.09), "about 9 percent");
assert.equal(aboutTen(2123.5), 2120);

// 2. the file: ERCOT solar, the list's year. 2025 is within 3 percent of 2,114 MWh per MW
const windows = FILE.cases.ercot.solar.windows;
const y2025 = windows.find((w) => w.from === "2025-01" && w.to === "2025-12");
assert.ok(y2025, "the file holds 2025");
const eia2025 = y2025.mwh / y2025.mw;
assert.ok(Math.abs(eia2025 / 2114 - 1) <= 0.03, `2025 is ${eia2025.toFixed(1)} MWh per MW, not within 3 percent of 2,114`);

// 3. the page at its defaults is ERCOT solar: the sentence, each figure worked out again from the two files
const html = await draw("");
const m = html.match(/<p[^>]*data-fleet-gap="ercot\|solar"[^>]*>(.*?)<\/p>/s);
assert.ok(m, "the page at its defaults holds the sentence for ERCOT solar");
const said = text(m[1]);
const [from, to] = html.match(/data-fleet-months="([^"]+)"/)[1].split("|");
const w = windows.find((v) => v.from === from && v.to === to);
assert.ok(w, `the file holds the months the page names (${from} to ${to})`);
const eia = w.mwh / w.mw;
const snap = read("../data/merchant_snapshot.json");
// the page's own months, through the model the page uses (no figure typed here)
const M = await modelOf({});
const per = new Map(M.ms1.filter((r) => r.held).map((r) => [r.m, r.energy]));
let page = 0;
for (let k = 0, y = Number(from.slice(0, 4)), mo = Number(from.slice(5, 7)); k < 12; k++) {
  const id = `${y}-${String(mo).padStart(2, "0")}`;
  assert.ok(per.has(id), `the page holds ${id}`);
  page += per.get(id);
  mo += 1; if (mo > 12) { mo = 1; y += 1; }
}
assert.ok(snap.isos.ercot, "the snapshot holds ERCOT");
const over = page / eia - 1;
assert.ok(over >= FLEET_CHECK_FLOOR, "the page stands above EIA");
assert.ok(said.startsWith(`Energy per MW is ${howMuchWords(over)} too high here. The fleet's output counts plants that EIA does not yet list as operating, and the megawatts do not.`), said);
assert.ok(said.includes(`EIA's plant reports give about ${comma(aboutTen(eia))} MWh per MW for `), said);
assert.ok(said.includes(comma(page)), `the page's own figure, ${comma(page)}: ${said}`);
assert.equal(html.match(/data-fleet-eia="([^"]+)"/)[1], eia.toFixed(1));
assert.equal(html.match(/data-fleet-page="([^"]+)"/)[1], page.toFixed(1));
assert.ok(m[1].includes("/data/methods/generator_earns_algorithm#fleet-check"), "the sentence links to how it was measured");
// when the months are the table's own last twelve, the list's words stand as written and the figure is the table's
const own = M.s.twelve && M.s.twelve.from === from && M.s.twelve.to === to;
if (own) {
  assert.ok(said.includes(`for these months, not ${comma(M.s.twelve.energy)}.`), said);
  assert.equal(comma(M.s.twelve.energy), comma(page), "the sentence's figure is the table's");
} else {
  assert.ok(said.includes("the newest twelve months they hold"), said);
}

// 4. the page keeps what it had: the income table and the note under it
assert.ok(html.includes("The last twelve months beside the long-run averages") && html.includes('data-income-note="1"'), "the table and its note stand");

// 5. no sentence where the file holds no case: wind in ERCOT, solar in California and SPP, the peaker
for (const q of ["asset=wind", "iso=caiso&asset=solar", "iso=spp&asset=solar", "asset=peaker", "asset=battery"]) {
  assert.ok(!(await draw(q)).includes("data-fleet-gap"), `no sentence for ${q}`);
}

// 6. the sentence goes by itself when the page's figure is mended: within 5 percent of EIA's, nothing is drawn
const months = M.ms1.map((r) => ({ m: r.m, held: r.held, energy: r.energy / (1 + over) }));  // M.ms1 is the model per MW
assert.equal(fleetCheck("ercot", "solar", months, 1, null), null, "a mended shape draws nothing");
assert.ok(fleetCheck("ercot", "solar", M.ms1, 1, null), "the shape as it is draws the sentence");
assert.equal(fleetCheck("ercot", "wind", M.ms1, 1, null), null);

// 7. what the cause rests on: the newest whole year's output made before the plant is listed as operating
const b = beforeListing("ercot", "solar");
const yr = FILE.cases.ercot.solar.years.at(-1);
assert.ok(b && b.year === yr.year && Math.abs(b.share - yr.before_listing_mwh / yr.fleet_mwh) < 1e-12 && b.share > 0.05, "output before listing is more than a twentieth of the fleet's");

console.log(`ok: ${from} to ${to}, EIA ${eia.toFixed(1)} against the page's ${page.toFixed(1)} MWh per MW (${howMuchWords(over)}); 2025 EIA ${eia2025.toFixed(1)}; ${own ? "the page's own twelve months" : "not the page's own twelve months"}`);
