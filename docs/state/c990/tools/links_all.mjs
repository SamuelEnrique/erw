// Energy Research Warehouse (ERW), chain 990: every address a measured page draws, none sampled. links.mjs took at most six of a
// path, which hid most of the refused downloads.   node docs/state/c990/tools/links_all.mjs <base> [out.json]
import fs from "node:fs";
const [base, out] = process.argv.slice(2);
const pages = fs.readFileSync("docs/state/c990/measure.csv", "utf-8").split("\n").slice(1).filter(Boolean).map((l) => l.split(",")[0]);
const from = new Map();
await Promise.all(pages.map(async (p) => {
  const t = await (await fetch(base + p)).text();
  for (const m of t.matchAll(/(?:href|src)="(\/[^"#]*)/g)) { const h = m[1].replace(/&amp;/g, "&"); if (h.startsWith("/_next")) continue; if (!from.has(h)) from.set(h, new Set()); from.get(h).add(p); }
}));
// files and downloads all asked; pages with a query string, whose status their path decides, three of each shape
const seen = {}, bad = [];
const ask = [...from.keys()].filter((h) => { if (/^\/api\/|\.[a-z]{2,4}(\?|$)/.test(h)) return true; const k = h.split("?")[0].replace(/[^/]{12,}$/, "*") + ([...new URLSearchParams(h.split("?")[1] ?? "").keys()].join()); seen[k] = (seen[k] ?? 0) + 1; return seen[k] <= 3; });
console.log(`${from.size} addresses drawn, ${ask.length} asked`);
let i = 0;
await Promise.all(Array.from({ length: 10 }, async () => { while (i < ask.length) { const h = ask[i++]; try { const r = await fetch(base + h, { redirect: "manual" }); await r.body?.cancel(); if (r.status >= 400) bad.push([r.status, h, [...from.get(h)]]); } catch (e) { bad.push(["error", h, [...from.get(h)]]); } } }));
const kind = {}, page = {};
for (const [s, h, on] of bad) { const k = `${s} ${h.split("?")[0].replace(/[^/]*\.(json|csv|png)$/, "*.$1")}`; kind[k] = (kind[k] ?? 0) + 1; if (h.startsWith("/api/download")) for (const p of on) page[p] = (page[p] ?? 0) + 1; }
console.log(`${ask.length} addresses on ${pages.length} pages, ${bad.length} refused or missing`);
for (const [k, n] of Object.entries(kind).sort((a, b) => b[1] - a[1])) console.log(n, k);
console.log("refused downloads by page:", Object.entries(page).sort((a, b) => b[1] - a[1]).map(([p, n]) => `${p} ${n}`).join(", "));
if (out) fs.writeFileSync(out, JSON.stringify(bad));
