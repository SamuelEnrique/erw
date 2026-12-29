// Energy Research Warehouse (ERW) site, chain 1010, item BAT-07: "What a battery earns" holds an income called
// capacity, 0 by default (lib/battery/finance.ts), and for California says beside NPV what leaving resource adequacy out
// means for this battery. The arithmetic is done here again: a capacity income raises each year's income by itself,
// the power a full battery can hold for four hours is min(1, hours x the square root of the round trip / 4), and NPV
// with the income is the library's own flows. The page's sentence is drawn from California's months where the
// warehouse's table is on the machine (ERW_TABLES_DIR). No build, no request, nothing written.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-bat07.mjs      (tests/test_c1010_bat07.py runs it)
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const here = path.dirname(fileURLToPath(import.meta.url));
const B = await import("../lib/batterystack.ts");
const F = await import("../lib/battery/finance.ts");
const VW = await import("../lib/battery/view.ts");
const S = await import("../app/cost-of-power/battery/Scenarios.tsx");
const two = (v) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const words = (s) => s.replace(/<[^>]+>/g, " ").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
const near = (a, b, tol = 1e-9) => Math.abs(a - b) < tol;

// ---- 1. the income: 0 by default, and 112.51 raises each year's income by 112.51
const d = F.defaultsOf(B.COSTS[4]);
const REV = 65.96;   // any market revenue, USD per kW: the difference below does not depend on it
for (const a of [d, { ...d, cshare: 50, cprice: 5 }, { ...d, stress: 1 }, { ...d, method: 1, aug: 5 }]) {
  for (let t = 1; t <= a.life; t++) {
    const ctx = { peak: 300, hours: 4 };
    const before = F.incomeInYear(a, REV, t, ctx);
    assert.ok(near(F.incomeInYear(a, REV, t, { ...ctx, capacity: 0 }), before), "a capacity income of 0 moves nothing");
    assert.ok(near(F.incomeInYear(a, REV, t, { ...ctx, capacity: 112.51 }) - before, 112.51), `year ${t}: income rises by 112.51`);
  }
}
assert.equal(F.capacityYear({}), 0);
assert.equal(F.capacityYear(), 0);
assert.equal(F.capacityYear({ capacity: 112.51 }), 112.51);
// the flows, the result and the projection read the same income; with no capacity every figure is the one before
const ctx = { peak: 0, hours: 4 };
const base = F.resultOf(d, REV, ctx), withIt = F.resultOf(d, REV, { ...ctx, capacity: 112.51 });
assert.deepEqual(F.flows(d, REV, { ...ctx, capacity: 0 }), F.flows(d, REV, ctx));
// NPV moves by the income after tax, discounted over the life: worked out here without the library's flows
let pv = 0;
for (let t = 1; t <= d.life; t++) pv += (112.51 * (1 - d.tax / 100)) / (1 + d.hurdle / 100) ** t;
assert.ok(near(withIt.npv - base.npv, pv, 1e-6), `NPV with the income: ${withIt.npv - base.npv} against ${pv}`);
assert.ok(near(withIt.tail.pv - base.tail.pv, (() => { let s = 0; for (let t = F.debtYears(d) + 1; t <= d.life; t++) s += (112.51 * (1 - d.tax / 100)) / (1 + d.hurdle / 100) ** t; return s; })(), 1e-6), "the years after the debt hold it too");
const rows = F.projection(d, REV, { ...ctx, capacity: 112.51 }), rows0 = F.projection(d, REV, ctx);
assert.ok(rows.every((r, i) => near(r.income - rows0[i].income, 112.51)), "the year by year table reads the same income");

// ---- 2. the power a full battery can hold for four hours, and the list's arithmetic
assert.equal(F.RA_HOURS, 4);
assert.ok(near(F.heldMw(86, 4), Math.sqrt(0.86)) && F.heldMw(86, 4).toFixed(3) === "0.927");
assert.ok(near(F.heldMw(86, 2), Math.sqrt(0.86) / 2) && F.heldMw(86, 8) === 1 && F.heldMw(100, 4) === 1);
// the owner's list: 10.11 per kW-month on the 0.927 MW is 112.51 per kW a year, "about USD 113"
assert.equal(F.capacityAt(10.11, 86, 4).toFixed(2), "112.51");
assert.equal(Math.round(F.capacityAt(10.11, 86, 4)), 113);
assert.ok(near(F.capacityAt(1, 86, 4), 12 * Math.sqrt(0.86)));

// ---- 3. the page: California's sentence, from the table's months where it is on the machine
const steps = JSON.parse(fs.readFileSync(path.join(here, "..", "data", "battery_scenario_steps.json"), "utf-8"));
const stepMeta = { built: steps.built, rte_steps: steps.rte_steps, cycle_steps: steps.cycle_steps };
function draw(grid, months, query = "") {
  const q = Object.fromEntries(new URLSearchParams(query));
  const asked = B.inputsOf({ ...q, grid, dur: "4", strat: "foresight" }, false);
  assert.equal(asked.grid, grid);
  const costs = B.COSTS[asked.dur], dd = F.defaultsOf(costs);
  const A = F.parseScenarios(q, dd, F.ONLY_DEFAULT, asked.mw).a;
  const x = { ...asked, fom: A.fom, ds: F.debtUsd(A, asked.mw) };
  const scenarioParams = Object.fromEntries(Object.entries(q).filter(([k]) => F.isScenarioParam(k) || F.isOldParam(k)));
  const out = renderToStaticMarkup(h(S.BatteryDecisions, { ms: months, mw: x.mw, costs, stepCase: null, stepMeta, initial: scenarioParams, view: VW.parseView(q), peak: null, hours: x.dur, years: [] },
    h(S.BatteryHeadline, { ms: months, x, gridName: B.gridOf(grid).name, gridFrom: B.gridOf(grid).from }), h(S.Scenarios, { x })));
  return { out, dd, x };
}
const dir = process.env.ERW_TABLES_DIR ?? process.env.ERW_OUTPUT_DIR ?? path.join(here, "..", "..", "warehouse", "output");
const file = path.join(dir, "battery_stack_monthly.csv");
let page = "the table is not on this machine";
if (fs.existsSync(file)) {
  const lines = fs.readFileSync(file, "utf-8").split(/\r?\n/);
  const of = (entity) => lines.filter((l) => l.startsWith(`${entity},foresight_4h_`)).map((l) => { const c = l.split(","); return { variable: c[1], ts_utc: c[2], value: Number(c[3]) }; });
  const ca = B.monthsOf(of(B.gridOf("caiso").entity), "foresight", 4);
  const l12 = B.lastTwelve(ca);
  assert.ok(l12, "California holds twelve months in a row");
  const kw = B.sumOf(l12, "total") / 1000;
  const { out, dd, x } = draw("caiso", ca);
  const m = out.match(/<p[^>]*data-npv-sentence="a"[^>]*>(.*?)<\/p>/s);
  assert.ok(m, "the NPV sentence is drawn");
  const said = words(m[1]);
  const c4 = { peak: 0, hours: 4 };
  const npv0 = F.resultOf(dd, kw, c4).npv, one = F.capacityAt(1, dd.rte, 4);
  const moved = (F.resultOf(dd, kw, { ...c4, capacity: one }).npv - npv0) * 1000 * x.mw;
  assert.ok(out.includes('data-capacity-left-out="sentence"'), "the sentence on resource adequacy is drawn for California");
  const bench = B.CAPACITY_BENCHMARK.caiso;
  if (bench) {
    const cap = F.capacityAt(bench.usdPerKwMonth, dd.rte, 4);
    assert.ok(said.includes(`Leaves out resource adequacy, about USD ${Math.round(cap)} per kW a year for this battery at`) && said.includes("With it this battery's NPV would be USD") && out.includes(bench.url), said);
  } else {
    assert.ok(said.includes(`Leaves out resource adequacy, and this page holds no price of it. Full, this battery can hold 0.927 MW of each MW of its power for four hours. Each USD 1 per kW-month paid on that is USD ${two(one)} per kW a year and moves this battery's NPV by USD ${B.usdShort(Math.round(moved))}.`), said);
    assert.ok(!/10\.11|112\.51|USD 113 per kW/.test(out), "no benchmark is printed without its source");
  }
  assert.ok(!/NPV would be (positive|negative)|turns (positive|negative)|above zero|below zero/.test(said), "no sign is stated");
  assert.ok(said.startsWith("Scenario A, 100 MW, 4-hour: at a hurdle rate of"), "the sentence keeps what it said");
  // the headline, when the reader shows NPV: the same words
  const head = draw("caiso", ca, "hf=npv").out;
  assert.ok(head.includes("NPV at the hurdle rate") && head.includes('data-capacity-left-out="headline"'), "the NPV headline carries the words when it is shown");
  // Texas has no capacity market: nothing is added there
  const tx = draw("ercot", B.monthsOf(of(B.gridOf("ercot").entity), "foresight", 4)).out;
  assert.ok(!tx.includes("data-capacity-left-out") && tx.includes('data-npv-sentence="a"'), "nothing is added for ERCOT");
  page = `California's sentence: USD ${two(one)} per kW a year for each USD 1 per kW-month, NPV moved by USD ${B.usdShort(Math.round(moved))}`;
}
console.log(`ok: capacity 112.51 raises each year's income by 112.51; a full 4-hour battery holds ${F.heldMw(86, 4).toFixed(3)} MW for four hours; ${page}`);
