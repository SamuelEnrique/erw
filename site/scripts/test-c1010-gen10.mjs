// Energy Research Warehouse (ERW) site, chain 1010, item GEN-10: the sensitivity charts of "What a generator earns" and
// "What a battery earns" hold one row that is not a step of an assumption: "Revenue, lowest to highest of the last
// three whole years", the scenario priced on the lowest and on the highest of the last three whole calendar years the
// page holds. At the ERCOT solar default it is the longest bar. Each year's revenue is added up here again from the
// page's months, and each side's NPV from the library's own flows. The battery's months are the warehouse's table,
// where it is on the machine (ERW_TABLES_DIR); the public download holds 36 months, less than three whole years, and
// says so. No build, no request, nothing written.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-gen10.mjs      (tests/test_c1010_gen10.py runs it)
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { register } from "node:module";
import { fileURLToPath } from "node:url";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

register("./font-stub-loader.mjs", import.meta.url);
globalThis.__erwCookies = {};
const here = path.dirname(fileURLToPath(import.meta.url));
const { default: Seller } = await import("../app/cost-of-power/seller/page.tsx");
const { modelOf } = await import("../app/cost-of-power/seller/model.ts");
const F = await import("../lib/seller/finance.ts");
const LABEL = "Revenue, lowest to highest of the last three whole years";
const two = (v) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const words = (s) => s.replace(/<[^>]+>/g, " ").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
const barsOf = (html) => [...html.matchAll(/<button type="button" data-bar="([^"]+)" data-size="([^"]+)" data-down="([^"]*)" data-up="([^"]*)"/g)].map((m) => ({ key: m[1], size: Number(m[2]), down: Number(m[3]), up: Number(m[4]) }));

// ---- 1. the library, at the ERCOT solar default
const M = await modelOf({});
const f = M.facts;
assert.equal(M.iso, "ercot");
assert.equal(M.x.asset, "solar");
// the years, added up again from the page's months per MW: a whole year holds twelve held months
const byYear = new Map();
for (const r of M.ms1) if (r.held) { const y = r.m.slice(0, 4); const t = byYear.get(y) ?? { n: 0, usd: 0 }; t.n += 1; t.usd += r.revenue; byYear.set(y, t); }
const whole = [...byYear].filter(([, t]) => t.n === 12).map(([y]) => y).sort();
const newest = Number(whole.at(-1));
const three = [newest - 2, newest - 1, newest].map(String);
assert.ok(three.every((y) => whole.includes(y)), `three whole years in a row are held: ${three}`);
const mine = three.map((y) => ({ y, kw: byYear.get(y).usd / 1000 }));
assert.deepEqual(f.years.map((r) => r.y), three);
f.years.forEach((r, i) => assert.ok(Math.abs(r.kw - mine[i].kw) < 1e-9, `${r.y}: ${r.kw} against ${mine[i].kw}`));
const low = [...mine].sort((a, b) => a.kw - b.kw)[0], high = [...mine].sort((a, b) => b.kw - a.kw)[0];

const d = F.defaultsOf(f.costs);
const c = { kind: f.contract, energyKw: f.twelve.energyKw, shape: f.shape ?? "generated", flat: f.flat ?? null };
const before = F.sensitivity(d, f.twelve.revenueKw, c);
const bars = F.sensitivity(d, f.twelve.revenueKw, c, f.years);
assert.ok(!before.some((b) => b.key === "revenue"), "without the years there is no revenue row");
assert.equal(bars.length, before.length + 1, "one row is added");
assert.deepEqual(bars.filter((b) => b.key !== "revenue"), before, "every other row is as it was, in its order");
const rev = bars[0];
assert.equal(rev.key, "revenue", `the revenue row is the longest bar: ${bars.map((b) => `${b.key} ${b.size.toFixed(1)}`).join(", ")}`);
assert.equal(rev.label, LABEL);
assert.ok(bars.slice(1).every((b) => b.size < rev.size));
assert.equal(rev.down.year, low.y);
assert.equal(rev.up.year, high.y);
const npvOn = (kw) => F.npv(d.hurdle, F.flows(d, kw, c));
assert.ok(Math.abs(rev.down.npv - npvOn(low.kw)) < 1e-9 && Math.abs(rev.up.npv - npvOn(high.kw)) < 1e-9, "each side is the scenario's NPV on that year's revenue");
assert.ok(Math.abs(rev.base - npvOn(f.twelve.revenueKw)) < 1e-9, "the line is the scenario's own NPV");
assert.ok(Math.abs(rev.size - Math.max(Math.abs(rev.down.npv - rev.base), Math.abs(rev.up.npv - rev.base))) < 1e-9);
// fewer than three years, or a year with no number: no row
assert.equal(F.lowHigh(f.years.slice(0, 2)), null);
assert.equal(F.lowHigh(null), null);
assert.equal(F.lowHigh([...f.years.slice(0, 2), { y: "x", kw: NaN }]), null);
assert.deepEqual(F.sensitivity(d, f.twelve.revenueKw, c, f.years.slice(0, 2)), before);

// ---- 2. the page drawn at its default: the first row of the chart is the revenue row, and the line above says the years
const html = renderToStaticMarkup(await Seller({ searchParams: Promise.resolve({}) }));
const fig = html.match(/<figure[^>]*data-sensitivity="a"[^>]*>.*?<\/figure>/s);
assert.ok(fig, "the chart is drawn");
const drawn = barsOf(fig[0]);
assert.equal(drawn[0].key, "revenue", `the first row drawn: ${drawn.map((b) => b.key).join(", ")}`);
assert.ok(drawn.slice(1).every((b) => b.size < drawn[0].size), "it is the longest bar");
assert.equal(drawn.length, bars.length);
const scale = 1000 * f.mw;
assert.ok(Math.abs(drawn[0].down - rev.down.npv * scale) < 1e-3 && Math.abs(drawn[0].up - rev.up.npv * scale) < 1e-3, "the bar's two ends are the library's, for the reader's size");
assert.ok(words(fig[0]).includes(`${LABEL} (lowest ${low.y}, highest ${high.y})`), "the row's label and its two years");
const read = html.match(/<p[^>]*data-how-to-read="1"[^>]*>(.*?)<\/p>/s);
assert.ok(read, "the line on how to read the chart");
const line = words(read[1]);
assert.ok(html.includes(`data-revenue-row="${low.y}|${high.y}"`));
assert.ok(line.includes(`The revenue row is not a step: it holds every assumption and prices the scenario on the lowest and on the highest of the last three whole years held, ${low.y} (USD ${two(low.kw)} per kW) and ${high.y} (USD ${two(high.kw)} per kW), where the line is priced on ${f.twelve.span} (USD ${two(f.twelve.revenueKw)} per kW).`), line);
assert.ok(line.startsWith("Each row moves one assumption of scenario A down and up by the step named"), "the line keeps what it said");
// wind and the peaker draw the row as well, from their own years
for (const q of ["asset=wind", "asset=peaker"]) {
  const Mq = await modelOf(Object.fromEntries(new URLSearchParams(q)));
  const hq = renderToStaticMarkup(await Seller({ searchParams: Promise.resolve(Object.fromEntries(new URLSearchParams(q))) }));
  const figq = hq.match(/<figure[^>]*data-sensitivity="a"[^>]*>.*?<\/figure>/s);
  assert.ok(figq && barsOf(figq[0]).some((b) => b.key === "revenue") && Mq.facts.years.length === 3, `${q}: the row is drawn`);
}

// ---- 3. the battery page
const B = await import("../lib/batterystack.ts");
const BF = await import("../lib/battery/finance.ts");
const VW = await import("../lib/battery/view.ts");
const S = await import("../app/cost-of-power/battery/Scenarios.tsx");
const steps = JSON.parse(fs.readFileSync(path.join(here, "..", "data", "battery_scenario_steps.json"), "utf-8"));
const stepMeta = { built: steps.built, rte_steps: steps.rte_steps, cycle_steps: steps.cycle_steps };
function battery(months, query = "") {
  const q = Object.fromEntries(new URLSearchParams(query));
  const asked = B.inputsOf({ ...q, dur: "4", strat: "foresight" }, false);
  const costs = B.COSTS[asked.dur], dd = BF.defaultsOf(costs);
  const A = BF.parseScenarios(q, dd, BF.ONLY_DEFAULT, asked.mw).a;
  const x = { ...asked, fom: A.fom, ds: BF.debtUsd(A, asked.mw) };
  const scenarioParams = Object.fromEntries(Object.entries(q).filter(([k]) => BF.isScenarioParam(k) || BF.isOldParam(k)));
  const out = renderToStaticMarkup(h(S.BatteryDecisions, { ms: months, mw: x.mw, costs, stepCase: null, stepMeta, initial: scenarioParams, view: VW.parseView(q), peak: null, hours: x.dur, years: [] }, h(S.BatterySensitivity, { x })));
  return { out, dd, x };
}
// the public download: 36 months, so no three whole years in a row, and the page says so
const lines = fs.readFileSync(path.join(here, "..", "public", "battery", "erw_2026_battery_dispatch.csv"), "utf-8").split(/\r?\n/).filter((l) => l && !l.startsWith("#"));
const head = lines[0].split(","), ix = (k) => head.indexOf(k);
const streams = ["energy", "regup", "regdn", "rrs", "ecrs", "nspin", "ancillary", "total"];
const by = new Map();
for (const l of lines.slice(1)) {
  const cc = l.split(","), m = cc[ix("local_month")];
  if (!by.has(m)) by.set(m, { days: new Set(), sums: Object.fromEntries(streams.map((s) => [s, 0])) });
  const t = by.get(m);
  t.days.add(cc[ix("local_day")]);
  for (const s of streams) t.sums[s] += Number(cc[ix(`revenue_${s}_usd`)]);
}
const rows = [];
for (const [m, t] of by) {
  const ts = `${m}-01T00:00:00Z`, inMonth = new Date(Date.UTC(Number(m.slice(0, 4)), Number(m.slice(5, 7)), 0)).getUTCDate();
  for (const s of streams) rows.push({ variable: `foresight_4h_revenue_${s}_usd_per_mw`, ts_utc: ts, value: t.sums[s] });
  rows.push({ variable: "foresight_4h_days_held", ts_utc: ts, value: t.days.size }, { variable: "foresight_4h_days_in_month", ts_utc: ts, value: inMonth }, { variable: "foresight_4h_days_left_out", ts_utc: ts, value: inMonth - t.days.size });
}
const ms36 = B.monthsOf(rows, "foresight", 4);
assert.equal(B.lastThreeYears(ms36), null, "the download holds less than three whole years");
const short = battery(ms36);
assert.ok(!barsOf(short.out).some((b) => b.key === "revenue") && barsOf(short.out).length > 0, "no revenue row from 36 months, and the other rows are drawn");
assert.ok(words(short.out).includes("No revenue row is drawn: three whole years in a row are not held here."));

// the warehouse's table, where it is on the machine: the row is drawn from the years' own sums
const dir = process.env.ERW_TABLES_DIR ?? process.env.ERW_OUTPUT_DIR ?? path.join(here, "..", "..", "warehouse", "output");
const file = path.join(dir, "battery_stack_monthly.csv");
let table = "the table is not on this machine";
if (fs.existsSync(file)) {
  const real = fs.readFileSync(file, "utf-8").split(/\r?\n/).filter((l) => l.startsWith("ercot:HB_HUBAVG,foresight_4h_")).map((l) => { const cc = l.split(","); return { variable: cc[1], ts_utc: cc[2], value: Number(cc[3]) }; });
  const ms = B.monthsOf(real, "foresight", 4);
  const ys = B.lastThreeYears(ms);
  assert.ok(ys, "the table holds three whole years in a row");
  // each year's total, added up again from the table's rows
  const sums = ys.map((y) => ({ y, kw: real.filter((r) => r.variable === "foresight_4h_revenue_total_usd_per_mw" && r.ts_utc.slice(0, 4) === y).reduce((a, r) => a + r.value, 0) / 1000 }));
  const lo = [...sums].sort((a, b) => a.kw - b.kw)[0], hi = [...sums].sort((a, b) => b.kw - a.kw)[0];
  const { out, dd, x } = battery(ms);
  const bb = barsOf(out);
  const r = bb.find((b) => b.key === "revenue");
  assert.ok(r, `the battery's chart draws the revenue row: ${bb.map((b) => b.key).join(", ")}`);
  const ctx = { peak: 0, hours: 4 };
  const on = (kw) => BF.npv(dd.hurdle, BF.flows(dd, kw, ctx)) * 1000 * x.mw;
  assert.ok(Math.abs(r.down - on(lo.kw)) < 1e-3 && Math.abs(r.up - on(hi.kw)) < 1e-3, `the bar's ends are NPV on ${lo.y} and ${hi.y}: ${r.down} against ${on(lo.kw)}, ${r.up} against ${on(hi.kw)}`);
  assert.ok(words(out).includes(`${LABEL} (lowest ${lo.y}, highest ${hi.y})`));
  assert.ok(words(out).includes(`on the highest of the last three whole years held, ${lo.y} (USD ${two(lo.kw)} per kW) and ${hi.y} (USD ${two(hi.kw)} per kW), where the line is priced on`), words(out).slice(0, 900));
  // by percent, and by rate of return: the row stands in each view
  const pct = battery(ms, "sm=pct").out;
  assert.ok(pct.includes('data-mode="pct"') && barsOf(pct).some((b) => b.key === "revenue"), "the row is drawn in the percent view");
  // by rate of return: the row is drawn when the scenario has a rate, and never without the line it starts from
  const irr = battery(ms, "sx=irr").out;
  assert.ok(irr.includes('data-sensitivity-none="irr"') || barsOf(irr).length > 0, "the rate of return view is drawn or says why not");
  table = `the battery's row from the table, lowest ${lo.y} ${two(lo.kw)}, highest ${hi.y} ${two(hi.kw)}, ${bb[0].key === "revenue" ? "the longest bar" : `after ${bb[0].key}`}`;
}
console.log(`ok: revenue is the longest bar at the ERCOT solar default, lowest ${low.y} ${two(low.kw)}, highest ${high.y} ${two(high.kw)}, the line ${two(f.twelve.revenueKw)}; ${table}`);
