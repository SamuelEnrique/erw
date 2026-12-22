// Energy Research Warehouse (ERW), chain 985 (session 33013): the Map directions' plants, from the page's own file.
//   node docs/state/c985/tools/design_map_data.mjs
// Reads site/data/map_v2.json (EIA-860M, every generating unit) and writes site/data/design985/map.json: units at one spot, of one technology, status and
// year are one mark with their MW added; the spot is on the us-atlas albers plane, 975 by 610. A unit the projection cannot place is counted, not drawn.
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url"; import { createRequire } from "node:module";
const site = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..", "..", "..", "site"), req = createRequire(path.join(site, "package.json"));
const { geoAlbersUsa } = await import(new URL("file:///" + req.resolve("d3-geo").replace(/\\/g, "/"))), project = geoAlbersUsa().scale(1300).translate([487.5, 305]);
const m = JSON.parse(fs.readFileSync(path.join(site, "data", "map_v2.json"), "utf8")), GROUP = { solar: 0, wind: 1, battery: 2, storage: 2, natural_gas: 3, coal: 4, nuclear: 5, hydro: 6 }, NAMES = ["Solar", "Wind", "Batteries and pumped storage", "Gas", "Coal", "Nuclear", "Hydro", "Everything else"];
const marks = new Map(), out = { units: 0, mw: 0 }, tally = [{ units: 0, mw: 0 }, { units: 0, mw: 0 }, { units: 0, mw: 0 }], state = {};
m.n.forEach((_, i) => {
  const s = m.s[i], st = m.st[i], mw = m.mw[i], y = m.y[i], g = GROUP[m.techs[m.t[i]].slug] ?? 7; tally[st].units += 1; tally[st].mw += mw;
  if (st) { const k = `${m.states[s]}|${y}`; state[k] = (state[k] ?? 0) + mw; }
  const p = project([m.lo[i], m.la[i]]); if (!p) { out.units += 1; out.mw += mw; return; }
  const k = `${Math.round(p[0] * 2) / 2}|${Math.round(p[1] * 2) / 2}|${g}|${st ? 1 : 0}|${y}`; marks.set(k, (marks.get(k) ?? 0) + mw);
});
const list = [...marks].map(([k, mw]) => [...k.split("|").map(Number), Math.round(mw * 10) / 10]).sort((a, b) => a[4] - b[4]);
const doc = { _about: "Written by docs/state/c985/tools/design_map_data.mjs for the design directions of chain 985.", vintage: m.vintage, techs: NAMES, tally: tally.map((t) => ({ units: t.units, mw: Math.round(t.mw * 10) / 10 })), notDrawn: { units: out.units, mw: Math.round(out.mw * 10) / 10 }, marks: list, coming: Object.entries(state).map(([k, v]) => [...k.split("|"), Math.round(v * 10) / 10]) };
fs.writeFileSync(path.join(site, "data", "design985", "map.json"), JSON.stringify(doc) + "\n");
console.log(doc.tally, doc.notDrawn, list.length, "marks", list[0], list.at(-1), "bytes", JSON.stringify(doc).length);
const by = {}; for (const r of list) if (!r[3]) by[r[4]] = (by[r[4]] ?? 0) + r[5]; let a = 0; const t = doc.tally[0].mw; for (const y of Object.keys(by)) { a += by[y]; if (["1950", "1970", "1980", "2000", "2010", "2020", "2026"].includes(y)) console.log(y, Math.round(a), (100 * a / t).toFixed(1)); }
