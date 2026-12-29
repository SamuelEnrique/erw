// Energy Research Warehouse (ERW) site, chain 1010, item GEN-06: beside the node choice of "What a generator earns"
// the page says the node's basis is its average over the whole day, and for a solar plant that it sells at midday,
// when nodes in the West sit lower. The page is drawn to HTML with the site's own code, and the claim about the West
// is checked on the hubs' own hours. No build, no request, nothing written.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-gen06.mjs      (tests/test_c1010_gen06.py runs it)
import assert from "node:assert/strict";
import fs from "node:fs";
import { register } from "node:module";
import { renderToStaticMarkup } from "react-dom/server";

register("./font-stub-loader.mjs", import.meta.url);
const { HUBS, snapshot } = await import("../app/cost-of-power/seller/model.ts");
const HB = await import("../lib/sellerhubs.ts");
const { default: Seller } = await import("../app/cost-of-power/seller/page.tsx");

globalThis.__erwCookies = {};
const draw = async (query) => renderToStaticMarkup(await Seller({ searchParams: Promise.resolve(Object.fromEntries(new URLSearchParams(query))) }));
const text = (html) => html.replace(/<[^>]+>/g, "").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ");
const DAY = "This is the node's average over the whole day.";
const SOLAR = "A solar plant sells at midday, when nodes in the West sit lower.";
const HAD = "the percentile is of ERCOT's";   // the note the choice already had

// 1. solar at the hub average: both sentences beside the node choice, after what the note had
{
  const t = text(await draw(""));
  assert.ok(t.includes(HAD), "the choice's note stands");
  assert.ok(t.includes(`${DAY} ${SOLAR}`), "solar: both sentences");
  assert.ok(t.indexOf(HAD) < t.indexOf(DAY), "after the note the choice had");
  assert.ok(t.includes("It moves scenarios A and B only."), "nothing the note said is dropped");
}
// 2. wind and the gas peaker: the day's average is said, the solar sentence is not
for (const q of ["asset=wind", "asset=peaker"]) {
  const t = text(await draw(q));
  assert.ok(t.includes(DAY) && !t.includes(SOLAR), `${q}: the first sentence alone`);
}
// 3. where no node is offered, neither sentence
for (const q of ["asset=battery", "asset=solar&hub=HB_WEST", "iso=caiso&asset=solar"]) {
  const t = text(await draw(q));
  assert.ok(!t.includes(DAY) && !t.includes(SOLAR), `${q}: no node choice, no sentence`);
}

// 4. the claim, on the hubs' own hours: over the twelve months to October 2026 the West hub and the West load zone
//    stand lower against the hub average from 10:00 to 16:00 Central than over every hour
const file = (rel) => JSON.parse(fs.readFileSync(new URL(`../data/seller/hubs/${rel}`, import.meta.url), "utf8"));
const base = snapshot().isos.ercot, t0 = Date.parse(base.start);
const hourOf = (i) => Number(new Date(t0 + i * 3600e3).toLocaleString("en-US", { hour: "numeric", hour12: false, timeZone: "America/Chicago" })) % 24;
const out = {};
for (const hub of ["HB_WEST", "LZ_WEST"]) {
  const s = HB.hubIso(base, file(HUBS.grids.ercot.file), file(HUBS.grids.ercot.hubs[hub].file));
  let all = 0, na = 0, mid = 0, nm = 0;
  for (const [m, r] of Object.entries(s.months)) {
    if (m < "2025-11" || m > "2026-10") continue;
    for (let i = r.i0; i < r.i1; i++) {
      const a = s.price[i], b = base.price[i];
      if (a === null || b === null || a === undefined || b === undefined) continue;
      all += a - b; na++;
      const h = hourOf(i);
      if (h >= 10 && h < 16) { mid += a - b; nm++; }
    }
  }
  assert.ok(na > 8000 && nm > 2000, `${hub}: the twelve months are held`);
  out[hub] = [all / na, mid / nm];
  assert.ok(mid / nm < all / na - 1, `${hub}: lower at midday (${(mid / nm).toFixed(2)}) than over the day (${(all / na).toFixed(2)})`);
}
console.log(`ok: basis to the hub average, every hour and 10:00 to 16:00 Central: HB_WEST ${out.HB_WEST.map((v) => v.toFixed(2)).join(" and ")}; LZ_WEST ${out.LZ_WEST.map((v) => v.toFixed(2)).join(" and ")}`);
