// Session 11417 (chain 770, part E): the shared charts of gate 3 drawn with the site's own code, before (8965d8b93's
// copies, placed for this run at site/components/_s11417_*.tsx) and after (main), at the width a page is first drawn
// (useWidth's 760). No build, no request. Run from site/:
//   node --import ./scripts/tsx-register.mjs ../runs/c770/s11417/draw_charts.mjs
// 1. The policy monitor's "Records by the scorer's sector" (CategoryChart, twelve names, every record of monitor.json):
//    which names are written under the bars, before and after.
// 2. CategoryChart with twelve years (as /cost-of-power's "Cost by year"): the years written.
// 3. GroupedBars with the read's example group (30.82, 37.54 ...): every figure written once, before and after, and
//    the figures' places.
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const site = process.cwd();
const req = createRequire(path.join(site, "package.json"));
const React = req("react");
const { renderToStaticMarkup } = req("react-dom/server");
const imp = (rel) => import(pathToFileURL(path.join(site, rel)).href);
const h = React.createElement;

const NEW = await imp("components/svgchart.tsx");
const OLD = await imp("components/_s11417_svgchart_old.tsx");
const GBN = await imp("components/tool/GroupedBars.tsx");
const GBO = await imp("components/tool/_s11417_GroupedBars_old.tsx");
const pm = await imp("lib/policymonitor.ts");

const texts = (html) => [...html.matchAll(/<text([^>]*)>([^<]*)<\/text>/g)].map((m) => ({ attrs: m[1], t: m[2] }));
const decode = (s) => s.replace(/&amp;/g, "&").replace(/&#x27;/g, "'").replace(/&quot;/g, '"');

// 1. the sectors
const mon = JSON.parse(fs.readFileSync(path.join(site, "data", "policy", "monitor.json"), "utf-8"));
const ss = pm.sigBySector(mon.rows);
const names = ss.sectors.map(pm.sectorWords);
const sectorChart = (C) => renderToStaticMarkup(h(C.CategoryChart, {
  id: "policy-sig-sector", x: names, unit: "records", height: 280, label: "sectors",
  series: ss.series.map((s, i) => ({ name: s.name, color: `series-${i + 1}`, values: s.values, kind: "bar", stack: "sig", digits: 0 })),
}));
for (const [k, C] of [["before", OLD], ["after", NEW]]) {
  const html = sectorChart(C);
  const written = texts(html).map((x) => decode(x.t)).filter((t) => names.includes(t));
  console.log(`sectors ${k}: ${written.length} of ${names.length} names written: ${written.join(" | ")}`);
}
console.log("sector names:", names.join(" | "));

// 2. twelve years
const years = Array.from({ length: 12 }, (_, i) => String(2015 + i));
for (const [k, C] of [["before", OLD], ["after", NEW]]) {
  const html = renderToStaticMarkup(h(C.CategoryChart, { id: "year-cost", x: years, unit: "USD/MWh", height: 300, label: "years",
    series: [{ name: "Cost", color: "series-1", values: years.map((_, i) => 40 + i), kind: "bar" }] }));
  const written = texts(html).map((x) => x.t).filter((t) => years.includes(t));
  console.log(`years ${k}: ${written.length} of 12 written`);
}

// 3. the grouped bars of the read's example (three bars of near heights)
const groups = [["2018", [30.82, 37.54, 36.35]], ["2019", [21.82, 30.80, 46.56]], ["2020", [62.93, 70.05, 68.11]]]
  .map(([label, values]) => ({ label, values }));
const series = [{ name: "Cheapest load zone", tone: "muted" }, { name: "Main", tone: "accent" }, { name: "Dearest load zone", tone: "ink" }];
for (const [k, G] of [["before", GBO], ["after", GBN]]) {
  const html = renderToStaticMarkup(h(G.GroupedBars, { id: "dc", unit: "USD per MWh", label: "bars", series, groups, fmt: (v) => v.toFixed(2) }));
  const figs = texts(html).filter((x) => /^\d+\.\d\d$/.test(x.t)).map((x) => ({ t: x.t, x: Number(/x="([\d.]+)"/.exec(x.attrs)?.[1]), y: Number(/y="([\d.-]+)"/.exec(x.attrs)?.[1]) }));
  const all = groups.flatMap((g) => g.values.map((v) => v.toFixed(2)));
  const missing = all.filter((v) => !figs.some((f) => f.t === v));
  let clash = 0;
  for (let i = 0; i < figs.length; i += 1) for (let j = i + 1; j < figs.length; j += 1) {
    const a = figs[i], b = figs[j];
    if (Math.abs(a.x - b.x) < (a.t.length + b.t.length) * 6.6 / 2 && Math.abs(a.y - b.y) < 13) clash += 1;
  }
  console.log(`bars ${k}: ${figs.length} figures written, missing ${missing.length}, pairs standing on each other ${clash}; ${figs.map((f) => `${f.t}@${Math.round(f.x)},${Math.round(f.y)}`).join(" ")}`);
}
