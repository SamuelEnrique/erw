// Energy Research Warehouse (ERW) site, chain 1010, item GEN-12: the note under the income table of "What a generator
// earns" says of a solar or wind plant that its output is what the fleet sold after curtailment and that the model
// stops nothing more, where it said "nothing is curtailed". The page is drawn to HTML with the site's own code. No
// build, no request, nothing written.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-gen12.mjs      (tests/test_c1010_gen12.py runs it)
import assert from "node:assert/strict";
import { register } from "node:module";
import { renderToStaticMarkup } from "react-dom/server";

register("./font-stub-loader.mjs", import.meta.url);
const { default: Seller } = await import("../app/cost-of-power/seller/page.tsx");
globalThis.__erwCookies = {};
const NEW = "the output is what the fleet sold after curtailment, and the model stops nothing more, so it also sells at prices below zero";
const OLD = "nothing is curtailed";
const note = async (q) => {
  const html = renderToStaticMarkup(await Seller({ searchParams: Promise.resolve(Object.fromEntries(new URLSearchParams(q))) }));
  const m = html.match(/<p[^>]*data-income-note="1"[^>]*>(.*?)<\/p>/s);
  assert.ok(m, `the income note is drawn (${q})`);
  return m[1].replace(/<[^>]+>/g, "").replace(/&#x27;/g, "'").replace(/\s+/g, " ");
};
for (const q of ["", "asset=wind", "iso=caiso&asset=solar", "iso=spp&asset=wind"]) {
  const t = await note(q);
  assert.ok(t.includes(`not its own node's; ${NEW}, and no capacity or ancillary payment is counted.`), `${q}: ${t}`);
  assert.ok(!t.includes(OLD), `${q}: the old words are gone`);
  assert.ok(t.includes("not one site, and is paid the hub's price") && t.includes("What else the model cannot see"), `${q}: the rest stands`);
}
const peaker = await note("asset=peaker"), battery = await note("asset=battery");
assert.ok(peaker.includes("no start cost, no minimum run, no capacity or ancillary payment is counted") && !peaker.includes("after curtailment"));
assert.ok(battery.includes("The battery sells energy alone") && !battery.includes("after curtailment"));
console.log("ok: the income note of solar and wind");
