// Chain 1010, group E and the severance sentences of Part 2 (lane "sit", session 49101): the severance calculator, its
// lease tool and its list of choices drawn to HTML without a build, for the chain's tests (tests/test_c1010_tax*.py).
// The calculator keeps its inputs in React state and reads none from the address, so a case is set by giving its state
// hooks their first values in the order the component declares them, as scripts/test-severance-read.mjs does. Prices
// are given, not read: no server, no network, no click.
//   node --import ./scripts/tsx-register.mjs scripts/c1010-severance-draw.mjs <spec.json>
// The spec: { calc: { name: { state, product, volume, price, variant, ... } }, lease: { name: csv text },
//   compute: { name: Input }, analyze: { name: csv text }, decisions: true }.
// Prints one JSON object: calc and lease as { html, words }, the tips of each by id, compute as the library's result,
// analyze as the lease analysis (lines, wells, lease), decisions as the list and its drawn words.
import fs from "node:fs";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const React = require("react");
const realUseState = React.useState;
let first = null, at = 0;
React.useState = (init) => { const i = at++; return realUseState(first && i in first ? first[i] : init); };
const { renderToStaticMarkup } = await import("react-dom/server");
const h = React.createElement;

const ent = (s) => s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">");
const words = (s) => ent(s.replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();
// the words a reader sees with every hover shut: the tips (role="tooltip") and the closed folds (details without open) taken out
const shut = (html) => words(html.replace(/<span role="tooltip"[\s\S]*?<\/span><\/span>/g, " ").replace(/<details(?![^>]*\sopen)[^>]*>[\s\S]*?<\/details>/g, " "));
const tips = (html) => Object.fromEntries([...html.matchAll(/<span role="tooltip" id="tip-([^"]+)"[^>]*>([\s\S]*?)<\/span><\/span>/g)].map((m) => [m[1], words(m[2])]));

const spec = JSON.parse(fs.readFileSync(process.argv[2], "utf-8"));
const rules = JSON.parse(fs.readFileSync(new URL("../data/severance_rules.json", import.meta.url), "utf-8"));
const S = await import("../lib/severance.ts");
const L = await import("../lib/lease.ts");
const out = { calc: {}, lease: {}, compute: {}, analyze: {}, errors: {} };

const point = (value, n, month, name, unit) => ({ value, n, label: `${name}, the mean of ${n} daily EIA spot prices in ${month}, $${value.toFixed(2)} ${unit}` });
const prices = spec.prices ?? { oil: 102.07, gas: 3.09166, label: { oil: "WTI Cushing, the mean of 22 daily EIA spot prices in 2026-10, $102.07 per barrel", gas: "Henry Hub, the mean of 22 daily EIA spot prices in 2026-10, $2.99 per MMBtu" } };
const book = { oil: {}, gas: {} };
for (const [kind, months] of Object.entries(spec.book ?? {})) for (const [m, v] of Object.entries(months)) book[kind][m] = point(v, 20, m, kind === "oil" ? "WTI Cushing" : "Henry Hub", kind === "oil" ? "per barrel" : "per Mcf");

if (spec.calc) {
  const { Calculator } = await import("../app/severance/Calculator.tsx");
  const ORDER = ["state", "product", "volume", "price", "variant", "district", "royaltyPct", "trucking", "transport", "option", "param", "tier", "period", "credit"];
  for (const [name, o] of Object.entries(spec.calc)) {
    try {
      first = {}; at = 0;
      for (const [k, v] of Object.entries(o)) { if (!ORDER.includes(k)) throw new Error(`no input ${k}`); first[ORDER.indexOf(k)] = v; }
      const html = renderToStaticMarkup(h(Calculator, { rules, prices, means: spec.means, hub: spec.hub }));
      out.calc[name] = { html, words: words(html), shut: shut(html), tips: tips(html) };
    } catch (e) { out.errors[`calc ${name}`] = String(e?.message ?? e); }
    first = null;
  }
}
if (spec.lease) {
  const { LeaseTool } = await import("../app/severance/lease/LeaseTool.tsx");
  for (const [name, text] of Object.entries(spec.lease)) {
    try {
      first = null; at = 0;
      const html = renderToStaticMarkup(h(LeaseTool, { rules, prices: book, initial: text === "" ? undefined : { text, source: "a case" } }));
      out.lease[name] = { html, words: words(html), shut: shut(html), tips: tips(html) };
    } catch (e) { out.errors[`lease ${name}`] = String(e?.message ?? e); }
  }
}
for (const [name, x] of Object.entries(spec.compute ?? {})) {
  try { out.compute[name] = S.compute(rules, x); } catch (e) { out.errors[`compute ${name}`] = String(e?.message ?? e); }
}
for (const [name, text] of Object.entries(spec.analyze ?? {})) {
  try {
    const parsed = L.parseLease(text === "SAMPLE" ? L.SAMPLE_CSV : text, rules);
    const file = L.ticksFromFile(rules, parsed.rows);
    const a = L.analyzeLease(rules, { compute: S.compute, creditPct: S.creditPct }, parsed.rows, { prices: book, ticks: spec.ticks === "file" ? file.ticks : {} });
    out.analyze[name] = { errors: parsed.errors, lines: a.lines, wells: a.wells, lease: a.lease, issues: a.issues, feeGaps: a.feeGaps, feeLines: a.feeLines, csv: L.toCsv(a, rules.version) };
  } catch (e) { out.errors[`analyze ${name}`] = String(e?.message ?? e); }
}
if (spec.decisions) {
  const D = await import("../app/severance/Decisions.tsx");
  first = null; at = 0;
  const html = renderToStaticMarkup(h(D.SeveranceDecisions, {}));
  out.decisions = { list: D.SEVERANCE_DECISIONS, words: words(html), shut: shut(html), tips: tips(html) };
}
if (spec.help) out.help = { columns: L.COLUMN_HELP, sample: L.SAMPLE_CSV };
// Part 2 of the list: the sentences the page's server part draws around the calculator (app/severance/words.tsx), and
// the library's two word functions on given hub prices
if (spec.page) {
  const W = await import("../app/severance/words.tsx");
  const one = (C) => { const html = renderToStaticMarkup(h(C, {})); return { html, words: words(html), shut: shut(html) }; };
  out.page = { title: W.RULES_TITLE, marketing: one(W.MarketingCosts), notHere: one(W.NotHere) };
}
if (spec.wellValues) out.wellValues = Object.fromEntries(Object.entries(spec.wellValues).map(([name, hub]) => [name, S.wellValueWords(rules.states.TX.well_values, hub)]));
process.stdout.write(JSON.stringify(out));
