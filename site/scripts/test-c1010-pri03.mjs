// Energy Research Warehouse (ERW) site, chain 1010, item PRI-03: on /curtailment/where-when a place's trend of hours
// priced below zero is drawn as one line for each stretch of years counted on one market, day-ahead or real time, and
// the ranking says each row's market. The view's own functions on its own file, and the page drawn to HTML with the
// site's own code. No build, no request, nothing written.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-pri03.mjs      (tests/test_c1010_pri03.py runs it)
import assert from "node:assert/strict";
import fs from "node:fs";
import { register } from "node:module";
import { prerender } from "react-dom/static.edge";

register("./font-stub-loader.mjs", import.meta.url);
const F = JSON.parse(fs.readFileSync(new URL("../data/curtailment/where_when.json", import.meta.url), "utf8"));
const { priceStretches, marketWords, priceTrendLines } = await import("../lib/wherewhen.ts");
const { default: Page } = await import("../app/curtailment/where-when/page.tsx");

// 1. the words of a market
assert.equal(marketWords("rt"), "real time");
assert.equal(marketWords("da"), "day-ahead");

// 2. the list's test, on every place of the file: no drawn line holds two markets, no year is dropped or drawn twice,
//    and a new line starts exactly where the market changes
let broken = 0;
for (const p of F.prices) {
  const drawn = p.years.filter((y) => p.by_year[y]?.share_negative_pct !== null && p.by_year[y]?.share_negative_pct !== undefined);
  const st = priceStretches(p);
  assert.deepEqual(st.flatMap((s) => s.points.map((x) => x.y)), drawn, `${p.id}: every drawn year once, in order`);
  for (const s of st) {
    assert.ok(s.points.length > 0, `${p.id}: no empty line`);
    for (const x of s.points) {
      assert.equal(p.by_year[x.y].basis, s.basis, `${p.id} ${x.y}: a line of ${s.basis} holds a year of ${p.by_year[x.y].basis}`);
      assert.equal(x.v, p.by_year[x.y].share_negative_pct);
    }
  }
  for (let i = 1; i < st.length; i++) assert.notEqual(st[i].basis, st[i - 1].basis, `${p.id}: two lines side by side are two markets`);
  const lines = priceTrendLines(`${p.grid_name} ${p.name}: hours below zero`, p, ["accent", "series-2"]);
  assert.equal(lines.length, st.length);
  lines.forEach((l, i) => assert.ok(l.label.endsWith(`, ${marketWords(st[i].basis)}`), l.label));
  if (st.length > 1) broken += 1;
}
assert.ok(broken >= 1, "the file holds at least one place whose market changes between its drawn years");

// 3. a made-up place, used only to test the break: day-ahead, day-ahead, a year not whole, real time, real time
const made = { years: ["2019", "2020", "2021", "2022", "2023"], by_year: {
  2019: { basis: "da", share_negative_pct: 1 }, 2020: { basis: "da", share_negative_pct: 2 }, 2021: { basis: "rt", share_negative_pct: null },
  2022: { basis: "rt", share_negative_pct: 4 }, 2023: { basis: "rt", share_negative_pct: 5 } } };
assert.deepEqual(priceStretches(made), [
  { basis: "da", points: [{ y: "2019", v: 1 }, { y: "2020", v: 2 }] },
  { basis: "rt", points: [{ y: "2022", v: 4 }, { y: "2023", v: 5 }] }]);

// 4. the page drawn for the SPP South hub, whose years to 2023 are day-ahead and from 2024 real time
const text = (h) => (h ?? "").replace(/<!--.*?-->/gs, "").replace(/<[^>]+>/g, " ").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
const draw = async (q) => { const { prelude } = await prerender(await Page({ searchParams: Promise.resolve(q) }), { onError: () => {} }); return new Response(prelude).text(); };
const spp = F.prices.find((p) => p.id === "spp:SPPSOUTH_HUB");
const sppSt = priceStretches(spp);
assert.deepEqual(sppSt.map((s) => s.basis), ["da", "rt"]);
const h = await draw({ a: "spp:SPPSOUTH_HUB" });
const note = text(h.match(/<p[^>]*data-trend-markets=[^>]*>(.*?)<\/p>/s)?.[1]);
const [da, rt] = sppSt;
assert.ok(note.includes(`${da.points[0].y} to ${da.points[da.points.length - 1].y} are counted on day-ahead prices`), note);
assert.ok(note.includes(`${rt.points[0].y} to ${rt.points[rt.points.length - 1].y} on real-time prices`), note);
assert.ok(note.includes("not one series"), note);
assert.ok(h.includes('data-trend-lines="da,rt"'), "the chart's frame names its two lines' markets");

// the ranking: a Market column, each row's market the file's own for the row's year
const rank = [...h.matchAll(/<table[^>]*>.*?<\/table>/gs)].map((t) => t[0]).find((t) => t.includes("data-rank="));
const head = [...rank.matchAll(/<th[^>]*>(.*?)<\/th>/gs)].slice(0, 6).map((m) => text(m[1]));
assert.deepEqual(head, ["Place", "Grid", "Year", "Market", "Hours below zero", "Share"]);
const rows = [...rank.matchAll(/<tr[^>]*>(.*?)<\/tr>/gs)].map((m) => [...m[1].matchAll(/<t[dh][^>]*>(.*?)<\/t[dh]>/gs)].map((c) => text(c[1]))).filter((r) => /^\d+\. /.test(r[0] ?? ""));
assert.equal(rows.length, F.ranked_negative.length);
F.ranked_negative.forEach((r, i) => {
  const basis = F.prices.find((p) => p.id === r.id).by_year[r.year].basis;
  assert.equal(rows[i][3], basis === "rt" ? "Real time" : "Day-ahead", `${r.id}: ${rows[i].join(" | ")}`);
  assert.equal(rows[i][2], r.year);
});

// 5. a place of one market draws one line and no note
const one = F.prices.find((p) => priceStretches(p).length === 1);
const h1 = await draw({ a: one.id });
assert.ok(!/data-trend-markets=/.test(h1), `${one.id}: one market, no note of a break`);
assert.ok(h1.includes(`data-trend-lines="${priceStretches(one)[0].basis}"`));

console.log(`ok: ${F.prices.length} places, ${broken} with a break; ${rows.length} ranked rows each with its market`);
