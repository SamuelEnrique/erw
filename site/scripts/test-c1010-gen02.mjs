// Energy Research Warehouse (ERW) site, chain 1010, the GENERATORS group of Part 2: twelve sentences on "What a generator
// earns" (/cost-of-power/seller), each with its own check here. The page is drawn without a build, and every ERW figure
// of a sentence is worked out again from the page's own model, files and arithmetic, by hand formulas where one fits.
// GEN-05 (Lazard's costs read again) is not done, so the figures are the page's as it stands: a change of its cost
// defaults moves them, and the checks follow, since none holds a typed figure of ours.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-gen02.mjs      (tests/test_c1010_gen02.py runs it)
// It prints one line of JSON, {"GEN-02": "ok" or the failure, ...}, and exits 1 when any item fails.
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { register } from "node:module";
import { fileURLToPath } from "node:url";
import { renderToStaticMarkup } from "react-dom/server";

register("./font-stub-loader.mjs", import.meta.url);
globalThis.__erwCookies = {};
const here = path.dirname(fileURLToPath(import.meta.url));
const { default: Seller } = await import("../app/cost-of-power/seller/page.tsx");
const { modelOf, CAPTURE } = await import("../app/cost-of-power/seller/model.ts");
const F = await import("../lib/seller/finance.ts");
const BF = await import("../lib/battery/finance.ts");
const B = await import("../lib/batterystack.ts");
const MR = await import("../lib/merchant.ts");
const CAP = await import("../lib/capture.ts");
let S = null, FC = null;
try { S = await import("../lib/seller/said.ts"); } catch (e) { S = null; }
try { FC = await import("../lib/seller/fleetcheck.ts"); } catch (e) { FC = null; }

const two = (v) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const whole = (v) => Math.round(v).toLocaleString("en-US");
const usd = (v) => `USD ${B.usdShort(Math.round(v))}`;
const words = (s) => s.replace(/<!--.*?-->/g, "").replace(/<[^>]+>/g, " ").replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/\s+/g, " ").replace(/ ([.,;:)])/g, "$1").replace(/\( /g, "(").trim();
const q = (s) => Object.fromEntries(new URLSearchParams(s));
const pages = new Map();
async function draw(query = "") {
  if (!pages.has(query)) pages.set(query, { html: renderToStaticMarkup(await Seller({ searchParams: Promise.resolve(q(query)) })), M: await modelOf(q(query)) });
  return pages.get(query);
}
/** Whether the place `at` of the page stands outside every fold that is closed when the page opens. */
function inSight(html, at) {
  let closed = 0;
  const open = [];
  for (const m of html.slice(0, at).matchAll(/<details\b([^>]*)>|<\/details>/g)) {
    if (m[0] === "</details>") { if (open.pop() === false) closed -= 1; } else { const isOpen = /\sopen\b/.test(m[1]); open.push(isOpen); if (!isOpen) closed += 1; }
  }
  return closed === 0;
}
/** The words of the first element carrying the mark, and whether it is in sight. */
function marked(html, mark) {
  const at = html.indexOf(mark);
  if (at < 0) return null;
  const start = html.lastIndexOf("<", at);
  const tag = html.slice(start + 1).match(/^[a-z0-9]+/)[0];
  const end = html.indexOf(`</${tag}>`, at);
  return { text: words(html.slice(start, end)), sight: inSight(html, at), at, html: html.slice(start, end) };
}
const has = (text, part) => assert.ok(text.includes(part), `"${part}" is not in: ${text.slice(0, 900)}`);
/** The cell of the results table for a row, scenario A: the words of the row (label, note, both cells). */
function rowOf(html, label) {
  const at = html.indexOf(label);
  assert.ok(at >= 0, `the row "${label}" is drawn`);
  const end = html.indexOf("</tr>", at);
  return { text: words(html.slice(at, end)), sight: inSight(html, at) };
}
const crf = (r, n) => r / (1 - (1 + r) ** -n);

const out = {};
async function item(id, fn) {
  try { await fn(); out[id] = "ok"; } catch (e) { out[id] = String(e && e.message ? e.message : e).slice(0, 1500); }
}

const base = await draw("");
const f = base.M.facts, d = F.defaultsOf(f.costs);
const c = { kind: f.contract, energyKw: f.twelve.energyKw, shape: f.shape ?? "generated", flat: f.flat ?? null };
const scale = 1000 * f.mw;
const ds = d.capex * (d.share / 100) * crf(d.rate / 100, Math.min(d.term, d.life));   // the debt payments, by the formula itself
assert.equal(base.M.iso, "ercot");
assert.equal(base.M.x.asset, "solar");

await item("GEN-02", async () => {
  assert.ok(S && S.MONITOR_CAPTURE, "the market monitor's figures are held with their link");
  const pub = S.MONITOR_CAPTURE.ercot;
  assert.deepEqual([pub.year, pub.solar, pub.wind], [2025, 21, 19]);
  assert.match(pub.url, /^https:\/\/www\.potomaceconomics\.com\/.*2025-State-of-the-Market-Report-for-ERCOT\.pdf$/);
  // this page's figures, from the capture file itself: the main hub, real time, the year's own months
  const cg = CAPTURE.grids.ercot, hub = cg.hubs.find((h) => h.id === cg.main);
  const mine = (fuel) => CAP.years(hub.rt?.[fuel], CAPTURE.near).find((y) => y.y === "2025" && y.whole).f.price;
  const so = mine("solar"), wi = mine("wind");
  const say = `In 2025 ERCOT's market monitor put what plants were paid at their own nodes at USD 21 per MWh for solar and 19 for wind. This page's hub prices give ${two(so)} and ${two(wi)}.`;
  for (const query of ["", "asset=wind"]) {
    const p = marked((await draw(query)).html, 'data-monitor-capture="ercot"');
    assert.ok(p, `the sentence is drawn (${query || "solar"})`);
    has(p.text, say);
    assert.ok(p.sight, "outside a closed fold");
    assert.ok(p.html.includes(`href="${pub.url}"`), "the report is linked");
  }
  for (const query of ["iso=caiso&asset=solar", "asset=peaker", "asset=battery"]) assert.ok(!(await draw(query)).html.includes("data-monitor-capture"), `not drawn for ${query}`);
});

await item("GEN-03", async () => {
  assert.ok(S && S.PTC_SHOWN, "the credit's rate is held with its link");
  assert.deepEqual([S.PTC_SHOWN.usdMwh, S.PTC_SHOWN.counted], [33, 0.75]);
  const row = rowOf(base.html, "last twelve months: the contract plus the market on the rest");
  has(row.text, "No tax credit is counted.");
  assert.ok(row.sight);
  const credit = 33 * f.twelve.energyKw, cover = (f.twelve.revenueKw - d.fom + 0.75 * credit) / ds;
  const p = marked(base.html, 'data-said="credit"');
  assert.ok(p, "the line is drawn");
  has(p.text, `the federal credit would be USD ${two(credit)} per kW in year one, against USD ${two(f.twelve.revenueKw)} per kW of power sold; counted at 75 percent, coverage would be ${two(cover)} times.`);
  has(p.text, "USD 33 per MWh");
  assert.ok(p.sight && p.html.includes(`href="${S.PTC_SHOWN.url.replace(/&/g, "&amp;")}"`));
  assert.ok(cover > F.coverage(d, f.twelve.revenueKw, c));
  assert.ok(!(await draw("asset=peaker")).html.includes('data-said="credit"'), "no production credit line for a peaker");
});

await item("GEN-07", async () => {
  assert.ok(S && S.WHOLE_FOM, "NREL's figure is held with its link");
  assert.equal(S.WHOLE_FOM.solar.usdKw, 24.66);
  const cover = (f.twelve.revenueKw - 24.66) / ds;
  const p = marked(base.html, 'data-said="fom"');
  assert.ok(p, "the note is drawn at the fixed cost field");
  has(p.text, `It leaves out most property tax, insurance and land. NREL's whole operating cost for solar is USD 24.66 per kW a year; coverage would then be ${two(cover)} times.`);
  assert.ok(p.sight && p.html.includes(`href="${S.WHOLE_FOM.solar.url}"`));
  assert.ok(base.html.lastIndexOf("Fixed O&amp;M", p.at) > 0 && p.at - base.html.lastIndexOf("Fixed O&amp;M", p.at) < 3000, "it stands at the fixed O&M field");
  assert.ok(!(await draw("asset=wind")).html.includes('data-said="fom"'), "NREL's solar figure is not set beside wind");
});

await item("GEN-08", async () => {
  assert.ok(S && "solar" in S.MERCHANT_COVER, "the bank's figure has its slot");
  const p = marked(base.html, 'data-said="debt"');
  assert.ok(p, "the line is drawn under the table");
  has(p.text, "Sixty percent is Lazard's convention for comparing costs, not a loan on offer.");
  assert.ok(p.sight);
  assert.ok(p.at > base.html.indexOf("Breakeven PPA price"), "under the table");
  // the share the revenue carries at a coverage: (revenue less fixed O&M) over the coverage, over the payment on the whole cost
  const share = (t) => (100 * ((f.twelve.revenueKw - d.fom) / t)) / (d.capex * crf(d.rate / 100, d.life));
  assert.ok(Math.abs(S.debtShareAt(d, f.twelve.revenueKw, c, 1.75) - share(1.75)) < 1e-9);
  assert.ok(Math.abs(F.coverage({ ...d, share: share(1.75) }, f.twelve.revenueKw, c) - 1.75) < 1e-9, "at that share the page's own coverage is 1.75");
  if (S.MERCHANT_COVER.solar === null) assert.ok(!p.text.includes("one bank asked"), "no bank's figure is printed while none is held with its link");
  // with the figure and its link held, the list's sentence
  const was = S.MERCHANT_COVER.solar;
  S.MERCHANT_COVER.solar = { times: 1.75, year: 2026, source: "a test's document", url: "https://example.org/a" };
  try {
    const p2 = marked(renderToStaticMarkup(await Seller({ searchParams: Promise.resolve({}) })), 'data-said="debt"');
    has(p2.text, `At the 1.75 times one bank asked in 2026 of solar with no contract, this revenue would carry debt of ${Math.round(share(1.75))} percent of the cost`);
    assert.ok(p2.html.includes('href="https://example.org/a"'));
  } finally { S.MERCHANT_COVER.solar = was; }
});

await item("GEN-09", async () => {
  const row = rowOf(base.html, "Contract price at which coverage reaches 1.25 times");
  has(row.text, "Contract price at which coverage reaches 1.25 times in the first year");
  assert.ok(row.sight);
});

await item("GEN-11", async () => {
  const ms = base.M.ms1, spans = [];
  for (let i = 11; i < ms.length; i++) { const w = ms.slice(i - 11, i + 1); if (w.every((r) => r.held)) spans.push(w.reduce((a, r) => a + r.revenue, 0)); }
  const n = spans.filter((v) => v < spans.at(-1)).length + 1;
  const ord = (k) => (k === 1 ? "lowest" : `${k}${k % 100 >= 11 && k % 100 <= 13 ? "th" : ["th", "st", "nd", "rd"][k % 10] ?? "th"} lowest`);
  const avg = f.years.reduce((a, r) => a + r.kw, 0) / 3;
  const on = F.npv(d.hurdle, F.flows(d, avg, c)) * scale;
  const p = marked(base.html, 'data-npv-sentence="a"');
  has(p.text, `This repeats the last twelve months' revenue for the whole life, less the fade, with no growth in prices. Those months are the ${ord(n)} of the ${spans.length} twelve month spans held. On the ${f.years[0].y} to ${f.years[2].y} average the NPV would be ${usd(on)}.`);
  assert.ok(p.sight);
  assert.ok(spans.length > 12 && n >= 1 && n <= spans.length);
  assert.deepEqual(base.M.facts.rank, { n, of: spans.length });
  // priced on another window of years, the scenario does not repeat the last twelve months, and the sentence is not drawn
  const other = await draw("py=year_2023");
  if (other.M.win) assert.ok(!other.html.includes("This repeats the last twelve months"), "not said of another window");
});

await item("GEN-15", async () => {
  assert.ok(FC && FC.fleetCover, "the comparison is in the library");
  for (const [iso, asset] of [["spp", "solar"], ["caiso", "solar"], ["caiso", "wind"]]) {
    const { html, M } = await draw(`iso=${iso}&asset=${asset}`);
    const t = M.s.twelve;
    const w = FC.FLEET_CHECK.cases[iso]?.[asset]?.windows.find((v) => v.from === t.from && v.to === t.to);
    assert.ok(w, `${iso} ${asset}: the file holds the page's own twelve months`);
    const p = marked(html, `data-fleet-cover="${iso}|${asset}"`);
    assert.ok(p, `${iso} ${asset}: the sentence is drawn`);
    has(p.text, "Energy per MW is EIA's grid total over EIA's list of plants, and the two do not cover the same plants here.");
    has(p.text, `give about ${whole(Math.round(w.mwh / w.mw / 10) * 10)} MWh per MW for these months, where this page counts ${whole(t.energy)}.`);
    has(p.text, `The reports of the ${w.plants} plants that ran and reported in every one of these months give`);
    assert.ok(p.sight);
    assert.ok(!html.includes("data-fleet-gap"), "Texas's sentence is not said here");
  }
  const tx = await draw("");
  assert.ok(tx.html.includes('data-fleet-gap="ercot|solar"') && !tx.html.includes("data-fleet-cover"), "Texas keeps its own sentence");
  assert.ok(!(await draw("asset=wind")).html.includes("data-fleet-cover"));
});

await item("GEN-16", async () => {
  const D = B.COSTS[base.M.dur];
  const life = MR.DEFAULTS.battery_4h.life;
  const cost = (D.capex * MR.DEBT.share * crf(MR.DEBT.rate, life) + D.fom) * 1000 * base.M.bmw;
  const row = rowOf(base.html, "Revenue with and without the battery beside it");
  has(row.text, `The battery's own cost is in no figure of this table: ${usd(cost)} a year at this page's battery defaults`);
  assert.ok(row.sight);
  assert.ok(cost > 1e6);
});

await item("GEN-17", async () => {
  const { html, M } = await draw("iso=caiso&asset=peaker");
  const pf = M.facts, pd = F.defaultsOf(pf.costs), pc = { kind: pf.contract, energyKw: pf.twelve.energyKw, shape: "generated", flat: pf.flat ?? null };
  const npvAt = (cap) => F.npv(pd.hurdle, F.flows(pd, pf.twelve.revenueKw + cap, pc)) * 1000 * pf.mw;
  const p = marked(html, 'data-capacity-left-out="seller"');
  assert.ok(p, "the California peaker says what it leaves out");
  assert.ok(p.sight);
  if (B.CAPACITY_BENCHMARK.caiso === null) {
    has(p.text, "Leaves out resource adequacy, and this page holds no price of it.");
    has(p.text, `Each USD 1 per kW-month paid on its whole capacity is USD 12 per kW a year and moves this plant's NPV by ${usd(npvAt(12) - npvAt(0))}.`);
  }
  const was = B.CAPACITY_BENCHMARK.caiso;
  B.CAPACITY_BENCHMARK.caiso = { year: 2026, usdPerKwMonth: 10, who: "the state regulator", source: "a test's document", url: "https://example.org/ra" };
  try {
    const p2 = marked(renderToStaticMarkup(await Seller({ searchParams: Promise.resolve(q("iso=caiso&asset=peaker")) })), 'data-capacity-left-out="seller"');
    has(p2.text, `Leaves out resource adequacy, about USD 120 per kW a year for this plant at the state regulator's 2026 benchmark (10 per kW-month on its whole capacity; a test's document). With it this plant's NPV would be ${usd(npvAt(120))}.`);
    assert.ok(p2.html.includes('href="https://example.org/ra"'));
  } finally { B.CAPACITY_BENCHMARK.caiso = was; }
  for (const query of ["asset=peaker", "iso=caiso&asset=solar"]) assert.ok(!(await draw(query)).html.includes('data-capacity-left-out="seller"'), `not drawn for ${query}`);
});

await item("GEN-18", async () => {
  assert.ok(d.ppa > 20, "the default contract runs longer than 20 years");
  const at20 = F.breakevenPpa({ ...d, ppa: 20 }, f.twelve.revenueKw, c), own = F.breakevenPpa(d, f.twelve.revenueKw, c);
  const p = marked(base.html, 'data-said="ppa-term"');
  assert.ok(p, "the note is drawn at the contract length");
  has(p.text, `Few contracts run this long. At 20 years the price is USD ${two(at20)}`);
  has(p.text, `USD ${two(own)} at ${d.ppa} years`);
  assert.ok(p.sight);
  assert.ok(at20 > own, "a shorter contract needs a higher price here");
  assert.ok(base.html.lastIndexOf("PPA term", p.at) > 0 && p.at - base.html.lastIndexOf("PPA term", p.at) < 3000, "it stands at the PPA term field");
  // a contract of 20 years or fewer is not called long
  const short = await draw("ay=15");
  assert.ok(!short.html.includes('data-said="ppa-term"'));
});

await item("GEN-19", async () => {
  const say = "Property acquired after 19 January 2025 may be written off whole in the first year. This page does not.";
  has(F.SPECS.tax.hover, say);
  has(BF.SPECS.tax.hover, say);
  has(words(base.html), say);
  has(F.SPECS.tax.hover, "At 0 every figure is the one before tax.");
});

await item("GEN-20", async () => {
  const p = marked(base.html, 'data-zone-note="1"');
  assert.ok(p, "the sentence is drawn");
  has(p.text, "A large plant is paid at its own node, not at a load zone: a zone is what buyers pay.");
  assert.ok(p.sight);
  assert.ok(p.at > base.html.lastIndexOf("data-cap-row="), "under the capture table");
  // a grid whose table holds no load zone does not say it
  const ca = await draw("iso=caiso&asset=solar");
  assert.ok(!ca.M.capView.rows.some((r) => /^LZ_|^\.Z\./.test(r.id)) && !ca.html.includes("data-zone-note"), "California's table holds hubs alone");
});

// no em dash in what the page draws
out.plain = [...pages.values()].every((p) => !p.html.includes(String.fromCharCode(0x2014))) ? "ok" : "an em dash is drawn";
console.log(JSON.stringify(out));
process.exit(Object.values(out).every((v) => v === "ok") ? 0 : 1);
