// Energy Research Warehouse (ERW), chain 990: the addresses behind the ones measured. Reads every measured page as a visitor,
// collects its links, and asks for those not measured: held grids' addresses, companies, problem sets, tour stops, method notes.
//   node docs/state/c990/tools/more.mjs <base>
import fs from "node:fs";
const base = process.argv[2];
const pages = fs.readFileSync("docs/state/c990/measure.csv", "utf-8").split("\n").slice(1).filter(Boolean).map((l) => l.split(",")[0]);
const from = new Map();
await Promise.all(pages.map(async (p) => {
  const t = await (await fetch(base + p)).text();
  for (const m of t.matchAll(/href="(\/[^"#]*)/g)) { const h = m[1].replace(/&amp;/g, "&"); if (!from.has(h)) from.set(h, new Set()); from.get(h).add(p); }
}));
const held = [...from].filter(([h]) => /(grid|region|iso)=(pjm|miso|nyiso|isone)\b|\/(pjm|miso|nyiso|isone)(:|%3A|\/|$)/i.test(h));
const pick = (re, n) => [...from.keys()].filter((h) => re.test(h)).slice(0, n);
const ask = [...new Set([...held.map(([h]) => h), ...pick(/^\/companies\/./, 40), ...pick(/^\/learn\/problems\/./, 60), ...pick(/^\/tour\/\d/, 20), ...pick(/^\/data\/methods\/./, 200), ...pick(/^\/prices\/./, 60)])];
const out = [];
for (let i = 0; i < ask.length; i += 8) out.push(...await Promise.all(ask.slice(i, i + 8).map(async (h) => {
  const t = Date.now(), r = await fetch(base + h), b = await r.text();
  return { h, s: r.status, ms: Date.now() - t, held: (b.match(/data-license-held/g) ?? []).length, bytes: b.length, on: [...from.get(h)] };
})));
const kinds = {};
for (const o of out) { const k = o.h.split(/[/?]/)[1] + (o.h.includes("methods") ? "/methods" : ""); (kinds[k] ??= []).push(o); }
for (const [k, v] of Object.entries(kinds)) console.log(`${k}: ${v.length} asked, ${v.filter((o) => o.s >= 400).length} failed, slowest ${Math.max(...v.map((o) => o.ms))} ms, longest ${Math.max(...v.map((o) => o.bytes))} bytes, most "license needed" ${Math.max(...v.map((o) => o.held))}`);
for (const o of out.filter((x) => x.held > 5)) console.log(`HELD ${o.held} ${o.h}`);
for (const o of out.filter((x) => x.s >= 400)) console.log(`FAIL ${o.s} ${o.h} on ${o.on.slice(0, 6).join(", ")}${o.on.length > 6 ? ` and ${o.on.length - 6} more` : ""}`);
