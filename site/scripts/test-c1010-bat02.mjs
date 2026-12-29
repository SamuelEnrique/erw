// Energy Research Warehouse (ERW) site, chain 1010, the battery tab's sentences (/cost-of-power/battery), one check an
// item: BAT-02, BAT-08, BAT-11, BAT-13, BAT-16, BAT-17. (BAT-15 is read from the page's source by the Python test;
// BAT-05 and BAT-09 are not printed: their figures were not reproduced.) The scenario block and the headline are drawn
// in node from made-up months (the arithmetic of a sentence does not depend on which months they are), and every figure
// a sentence prints is worked out here again from the library or from the page's file. No build, no request.
// Prints one JSON line, { "BAT-02": "ok" | why not, ... }, and exits 1 if any fails.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-bat02.mjs      (tests/test_c1010_bat02.py runs it)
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
const words = (s) => s.replace(/<!--.*?-->/g, "").replace(/<[^>]+>/g, " ").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ").replace(/ ([.,;:)])/g, "$1").trim();
const inSight = (html, at) => { const before = html.slice(0, at); const open = (before.match(/<details(?![^>]* open)[^>]*>/g) ?? []).length; return open <= (before.match(/<\/details>/g) ?? []).length; };
const EM = String.fromCharCode(0x2014);

// made-up months: 30 of them, every day held, USD per MW of power and month
const rows = [];
for (let i = 0; i < 30; i++) {
  const d = new Date(Date.UTC(2024, 4 + i, 1)), ts = d.toISOString().slice(0, 19) + "Z";
  const days = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 0)).getUTCDate();
  const energy = 3600 + 410 * ((i * 7) % 5), anc = 1900 + 230 * ((i * 3) % 4);
  for (const [k, v] of [["revenue_energy_usd_per_mw", energy], ["revenue_ancillary_usd_per_mw", anc], ["revenue_total_usd_per_mw", energy + anc], ["days_held", days], ["days_in_month", days], ["days_left_out", 0]])
    rows.push({ variable: `foresight_4h_${k}`, ts_utc: ts, value: v });
}
const months = B.monthsOf(rows, "foresight", 4);
const l12 = B.lastTwelve(months);
assert.ok(l12, "the made-up months hold twelve in a row");
const KW = B.sumOf(l12, "total") / 1000;
const steps = JSON.parse(fs.readFileSync(path.join(here, "..", "data", "battery_scenario_steps.json"), "utf-8"));
const stepMeta = { built: steps.built, rte_steps: steps.rte_steps, cycle_steps: steps.cycle_steps };
function draw(grid, query = "") {
  const q = Object.fromEntries(new URLSearchParams(query));
  const asked = B.inputsOf({ ...q, grid, dur: "4", strat: "foresight" }, false);
  const costs = B.COSTS[asked.dur], dd = F.defaultsOf(costs);
  const A = F.parseScenarios(q, dd, F.ONLY_DEFAULT, asked.mw).a;
  const x = { ...asked, fom: A.fom, ds: F.debtUsd(A, asked.mw) };
  const scenarioParams = Object.fromEntries(Object.entries(q).filter(([k]) => F.isScenarioParam(k) || F.isOldParam(k)));
  const out = renderToStaticMarkup(h(S.BatteryDecisions, { ms: months, mw: x.mw, costs, stepCase: null, stepMeta, initial: scenarioParams, view: VW.parseView(q), peak: null, hours: x.dur, years: [] },
    h(S.BatteryHeadline, { ms: months, x, gridName: B.gridOf(grid).name, gridFrom: B.gridOf(grid).from }), h(S.Scenarios, { x })));
  return { out, dd, A, x };
}
const usd = (v) => `USD ${B.usdShort(Math.round(v))}`;
const CTX = { peak: 0, hours: 4 };

const out = {};
const item = async (id, fn) => { try { await fn(); out[id] = "ok"; } catch (e) { out[id] = String(e.message ?? e).slice(0, 900); } };

await item("BAT-02", async () => {
  const SAID = await import("../lib/battery/said.ts");
  const c = SAID.LENDER_COVER;
  assert.equal(c.times, 2);
  assert.equal(c.url, "https://atb.nlr.gov/electricity/2025/financial_cases_&_methods");
  const { out: html } = draw("ercot");
  const at = html.indexOf('data-said="lender-cover"');
  assert.ok(at > 0, "drawn by the coverage");
  assert.ok(inSight(html, at), "outside a closed fold");
  const head = html.slice(html.indexOf("Debt coverage, last twelve months"), html.indexOf("Debt coverage, last twelve months") + 3000);
  assert.ok(head.includes('data-said="lender-cover"'), "in the note under the coverage figure");
  assert.ok(words(head).includes("This is coverage on prices known in advance. Banks ask about 2.0 times of expected cash flow from a battery with no contract."), words(head).slice(0, 900));
  assert.ok(head.includes(`href="${c.url.replace("&", "&amp;")}"`), "the publisher's figure carries its link");
  // no debt, no coverage to speak of
  const none = draw("ercot", "as=0").out;
  assert.ok(none.includes("data-no-debt") && !none.includes('data-said="lender-cover"'), "nothing is said where there is no debt");
});

await item("BAT-08", async () => {
  const SAID = await import("../lib/battery/said.ts");
  assert.equal(SAID.FEDERAL_CREDIT, 30);
  const { out: html, dd, x } = draw("ercot");
  assert.equal(dd.itc, 0);
  const m = html.match(/<p[^>]*data-npv-sentence="a"[^>]*>(.*?)<\/p>/s);
  assert.ok(m, "the NPV sentence is drawn");
  assert.ok(inSight(html, html.indexOf('data-npv-sentence="a"')));
  const said = words(m[1]);
  const scale = 1000 * x.mw;
  const now = F.resultOf(dd, KW, CTX).npv * scale, with30 = F.resultOf({ ...dd, itc: 30 }, KW, CTX).npv * scale;
  const want = `NPV is ${usd(now)}, with no investment tax credit. At the 30 percent federal credit, for a project that qualifies, it would be ${usd(with30)}.`;
  assert.ok(said.includes(want), `${said} | wanted: ${want}`);
  assert.ok(m[1].includes('data-no-credit="1"'));
  // the credit is cash at year 0: with no tax it moves NPV by 30 percent of the capital cost exactly
  if ((dd.tax ?? 0) === 0) assert.ok(Math.abs((with30 - now) / scale - 0.3 * dd.capex) < 1e-6, "30 percent of the capital cost");
  // with a credit set, the sentence is what it was, and its figure is the one promised above
  const set = draw("ercot", "ai=30");
  assert.equal(set.A.itc, 30);
  const m2 = set.out.match(/<p[^>]*data-npv-sentence="a"[^>]*>(.*?)<\/p>/s);
  assert.ok(m2 && !m2[1].includes("data-no-credit") && !words(m2[1]).includes("with no investment tax credit"), "not said when a credit is set");
  assert.ok(words(m2[1]).includes(`NPV is ${usd(with30)}.`), words(m2[1]));
});

await item("BAT-16", async () => {
  const { out: html, dd } = draw("ercot");
  const at = html.indexOf("NPV at the hurdle rate<div");
  assert.ok(at > 0, "the NPV row is drawn");
  const cell = html.slice(at, html.indexOf("</th>", at));
  assert.ok(words(cell).includes("Revenue is held flat in money for the life, less the fade, and so is fixed O&M."), words(cell));
  assert.ok(inSight(html, at));
  // and it is so: each year's market revenue is the year before's less the degradation, nothing else; fixed O&M is one number
  for (let t = 2; t <= dd.life; t++) assert.ok(Math.abs(F.revenueInYear(dd, 80, t) / F.revenueInYear(dd, 80, t - 1) - (1 - dd.deg / 100)) < 1e-12, `year ${t}`);
  const flat = { ...dd, deg: 0, tax: 0, share: 0 };
  const fl = F.flows(flat, 80, {});
  for (let t = 2; t <= flat.life; t++) assert.ok(Math.abs(fl[t] - fl[1]) < 1e-9, "with no fade and no debt every year is the same money: no inflation on revenue or on fixed O&M");
  assert.ok(Math.abs(fl[1] - (80 - flat.fom)) < 1e-9);
});

await item("BAT-17", async () => {
  const src = F.SPECS.cycles.source;
  // the field's note adds the full stop (Scenarios.tsx: "Default 1. <source>.")
  assert.ok(src.endsWith("The degradation below does not follow the cycles"), src);
  assert.ok(src.startsWith("The model's rule: at most one full cycle a day. The other steps are the reader's, not a source's"), "the source keeps what it said");
  const dd = F.defaultsOf(B.COSTS[4]);
  for (const t of [2, 10, dd.life]) assert.equal(F.revenueInYear({ ...dd, cycles: 2 }, 80, t), F.revenueInYear(dd, 80, t), "the yearly cut is the same at two cycles a day");
  // drawn under the cycles field, in the box on the left (BatteryFinancing), with one full stop
  const asked = B.inputsOf({ grid: "ercot", dur: "4", strat: "foresight" }, false);
  const costs = B.COSTS[asked.dur], A = F.parseScenarios({}, dd, F.ONLY_DEFAULT, asked.mw).a;
  const x = { ...asked, fom: A.fom, ds: F.debtUsd(A, asked.mw) };
  const html = renderToStaticMarkup(h(S.BatteryDecisions, { ms: months, mw: x.mw, costs, stepCase: null, stepMeta, initial: {}, view: VW.parseView({}), peak: null, hours: x.dur, years: [] },
    h(S.BatteryFinancing, { x, costs, gridName: "ERCOT", stepMeta })));
  const said = words(html);
  assert.ok(said.includes("The other steps are the reader's, not a source's. The degradation below does not follow the cycles."), "under the cycles field");
  assert.ok(!said.includes("does not follow the cycles.."), "one full stop");
});

await item("BAT-11", async () => {
  const T = await import("../lib/battery/telemetry.ts");
  const P = await import("../app/cost-of-power/battery/Said.tsx");
  const file = JSON.parse(fs.readFileSync(path.join(here, "..", "data", "battery_fleet_telemetry.json"), "utf-8"));
  const pct = Math.round(100 * file.discharge_mwh / file.charge_mwh);
  assert.equal(pct, 82, "the fleet's round trip from the file's own sums");
  assert.equal(T.fleetReturned().pct, pct);
  const html = renderToStaticMarkup(h(P.AlwaysAvailable, { grid: "ercot" }));
  const said = words(html);
  assert.ok(said.includes(`The battery is always available and returns ${F.MODEL.rte} percent of what it takes in. Texas's real batteries returned ${pct} percent`), said);
  assert.ok(said.includes("February to August 2026"), "the months the telemetry holds are named");
  assert.ok(!/out of service|6\.5 percent/.test(said), "the share of time out of service was not reproduced and is not printed");
  // another grid: the model's half only
  const ca = words(renderToStaticMarkup(h(P.AlwaysAvailable, { grid: "caiso" })));
  assert.ok(ca.includes(`The battery is always available and returns ${F.MODEL.rte} percent of what it takes in.`) && !ca.includes("Texas"), ca);
  // in the page: inside the note under the income table, which is in view
  const page = fs.readFileSync(path.join(here, "..", "app", "cost-of-power", "battery", "page.tsx"), "utf-8");
  const note = page.slice(page.indexOf('data-income-note="1"'), page.indexOf("</p>", page.indexOf('data-income-note="1"')));
  assert.ok(note.includes("<AlwaysAvailable grid={x.grid} />"), "drawn in the income note");
  assert.ok(!html.includes(EM));
});

await item("BAT-13", async () => {
  const T = await import("../lib/battery/telemetry.ts");
  const P = await import("../app/cost-of-power/battery/Said.tsx");
  const file = JSON.parse(fs.readFileSync(path.join(here, "..", "data", "battery_fleet_telemetry.json"), "utf-8"));
  const pct = Math.round(100 * (file.regulation.up + file.regulation.down) / 2);
  assert.equal(pct, 17, "the share of an award moved, from the file");
  assert.equal(T.regulationCalled().pct, pct);
  const html = renderToStaticMarkup(h(P.RegulationCalled, { grid: "ercot" }));
  const said = words(html);
  assert.ok(said.includes(`For regulation that is not so: ERCOT's batteries moved about ${pct} percent of an award in each hour.`), said);
  assert.ok(!/USD 7\d|about where it is/.test(said), "what the call is worth on this year's months was not reproduced and is not printed");
  assert.equal(renderToStaticMarkup(h(P.RegulationCalled, { grid: "caiso" })), "", "ERCOT's telemetry says nothing of another grid");
  const page = fs.readFileSync(path.join(here, "..", "app", "cost-of-power", "battery", "page.tsx"), "utf-8");
  const at = page.indexOf("are assumed never called.");
  assert.ok(at > 0 && page.slice(at, at + 400).includes("<RegulationCalled grid={x.grid}"), "right after the words it answers");
});

console.log(JSON.stringify(out));
process.exit(Object.values(out).every((v) => v === "ok") ? 0 : 1);
