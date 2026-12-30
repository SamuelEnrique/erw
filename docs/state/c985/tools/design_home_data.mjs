// Energy Research Warehouse (ERW), chain 985 (session 33001): the real figures the three home page directions draw.
//
//   node docs/state/c985/tools/design_home_data.mjs
//
// Writes site/data/design985/home.json. Three parts, each with its source and its span; nothing is typed in or filled:
//   flows   the power that crossed from one EIA region to another, hour by hour, one week: the sum of the balancing
//           authority pairs of site/data/grid_network.json (EIA-930), grouped by the region code EIA gives each authority
//           (site/data/eia930_ba_names.json). A pair with no reported hour is null in that hour and is not counted as zero.
//   day     the Lower 48's net generation by source, the newest whole Eastern day (table eia930_all_generation, live set)
//   years   the hourly real-time price at each open grid's main place (ERCOT, CAISO, SPP) for the last twelve whole
//           months (site/data/datacenter/<grid>_*.json, the Datacenters page's own files), in the grid's standard time
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const SITE = path.resolve(here, "..", "..", "..", "..", "site");
const require = createRequire(path.join(SITE, "package.json"));
const { env } = await import(pathToFileURL(path.join(SITE, "scripts", "browser.mjs")).href);
const { geoAlbers, geoPath } = await import(pathToFileURL(require.resolve("d3-geo")).href);
const topojson = await import(pathToFileURL(require.resolve("topojson-client")).href);
const read = (f) => JSON.parse(fs.readFileSync(path.join(SITE, "data", f), "utf-8"));

// ---- flows
const net = read("grid_network.json"), names = read("eia930_ba_names.json").authorities;
const regionOf = (id) => { const a = names[id]; if (!a) throw new Error(`no EIA region for ${id}`); return a.region_code; };
const H = net.hours.length, pairs = new Map();
for (const l of net.links) {
  const a = regionOf(l.a), b = regionOf(l.b);
  if (a === b) continue;
  const [x, y, s] = a < b ? [a, b, 1] : [b, a, -1];
  const k = `${x}-${y}`;
  if (!pairs.has(k)) pairs.set(k, { a: x, b: y, mw: Array(H).fill(null), members: 0 });
  const p = pairs.get(k);
  p.members += 1;
  l.mw.forEach((v, i) => { if (v !== null && v !== undefined) p.mw[i] = (p.mw[i] ?? 0) + s * v; });
}
const links = [...pairs.values()].map((p) => ({ ...p, mw: p.mw.map((v) => (v === null ? null : Math.round(v))) }));

// ---- the map: the Lower 48's outline and state lines, in the box of us-atlas's own Albers drawing (975 by 610)
const us = JSON.parse(fs.readFileSync(require.resolve("us-atlas/states-10m.json"), "utf-8"));
const proj = geoAlbers().scale(1300).translate([487.5, 305]);
const lower = { ...us.objects.states, geometries: us.objects.states.geometries.filter((g) => !["02", "15", "60", "66", "69", "72", "78"].includes(g.id)) };
const tidy = (d) => {   // whole units, points closer than 2.2 units dropped: an outline at 1,000 px, not a survey
  if (!d) return "";
  return d.split(/(?=M)/).map((sub) => {
    const closed = sub.endsWith("Z"), pts = sub.replace(/[MZ]/g, "").split("L").map((q) => q.split(",").map(Number));
    const out = [pts[0]];
    for (let i = 1; i < pts.length; i += 1) { const [px, py] = out.at(-1); if (Math.hypot(pts[i][0] - px, pts[i][1] - py) >= 2.2 || i === pts.length - 1) out.push(pts[i]); }
    if (out.length < 3 && closed) return "";
    return "M" + out.map((q) => q.map((v) => Math.round(v)).join(",")).join("L") + (closed ? "Z" : "");
  }).join("");
};
const line = geoPath(proj);
const outline = tidy(line(topojson.mesh(us, lower, (a, b) => a === b)));
const states = tidy(line(topojson.mesh(us, lower, (a, b) => a !== b)));
// where each region's name stands: a place inside it, chosen by eye; the regions' own borders are not state lines
const AT = { CAL: [-119.9, 36.9], NW: [-114.6, 44.6], SW: [-110.9, 33.9], TEX: [-98.9, 31.3], CENT: [-98.6, 39.6], MIDW: [-90.6, 42.6], TEN: [-87.2, 35.7],
  SE: [-86.2, 32.5], FLA: [-81.6, 28.1], CAR: [-79.9, 34.9], MIDA: [-79.2, 40.2], NY: [-75.4, 42.9], NE: [-71.6, 43.9] };
const NAME = Object.fromEntries(Object.values(names).filter((a) => a.us).map((a) => [a.region_code, a.region]));
const at = Object.fromEntries(Object.entries(AT).map(([k, p]) => [k, proj(p).map((v) => Math.round(v))]));
const regions = Object.entries(at).map(([id, [x, y]]) => ({ id, name: NAME[id], x, y }));
// Canada and Mexico stand at the border nearest the region they trade with
const EDGE = { "CAN-NW": [-119.4, 50.2], "CAN-CENT": [-102.9, 50.2], "CAN-MIDW": [-93.6, 50.0], "CAN-NY": [-77.2, 45.9], "CAN-NE": [-71.4, 47.6], "CAL-MEX": [-115.9, 31.3], "MEX-TEX": [-101.6, 27.4], "MEX-SW": [-109.6, 30.3] };
for (const l of links) {
  const k = `${l.a}-${l.b}`, e = EDGE[k];
  const abroad = [l.a, l.b].some((r) => r === "CAN" || r === "MEX");
  if (abroad && !e) throw new Error(`no border point for ${k}`);
  const p = e ? proj(e).map((v) => Math.round(v)) : null;
  l.abroad = abroad;
  l.from = l.a === "CAN" || l.a === "MEX" ? p : at[l.a];
  l.to = l.b === "CAN" || l.b === "MEX" ? p : at[l.b];
}

// ---- the live set, with the anon key: EIA-930 only, public domain
const base = env("SUPABASE_URL").replace(/\/rest\/v1\/?$/, ""), key = env("SUPABASE_ANON_KEY");
const rows = async (q) => {
  const out = [];
  for (let from = 0; ; from += 1000) {
    const r = await fetch(`${base}/rest/v1/series?${q}`, { headers: { apikey: key, Authorization: `Bearer ${key}`, Range: `${from}-${from + 999}` } });
    if (!r.ok) throw new Error(`HTTP ${r.status}: ${(await r.text()).slice(0, 300)}`);
    const page = await r.json(); out.push(...page);
    if (page.length < 1000) return out;
  }
};
const iso = (t) => new Date(t).toISOString().slice(0, 13) + ":00:00Z";
const demand = await rows(`select=ts_utc,value&table_name=eq.eia930_all_demand&entity=eq.eia930:US48&variable=eq.demand_mw&ts_utc=gte.${net.hours[0]}&order=ts_utc`);
const dem = new Map(demand.map((r) => [iso(r.ts_utc), r.value]));
const usDemand = net.hours.map((h) => dem.get(h) ?? null);

const newest = iso(demand.at(-1).ts_utc);
// the newest whole Eastern standard day: 05:00 UTC to 04:00 UTC of the next (December: no daylight time)
const end = new Date(newest); if (end.getUTCHours() < 4) end.setUTCDate(end.getUTCDate() - 1); end.setUTCHours(4);
const start = new Date(end.getTime() - 23 * 3600e3);
const gen = await rows(`select=variable,ts_utc,value&table_name=eq.eia930_all_generation&entity=eq.eia930:US48&ts_utc=gte.${iso(start)}&ts_utc=lte.${iso(end)}&order=ts_utc,variable`);
const dayHours = Array.from({ length: 24 }, (_, i) => iso(start.getTime() + i * 3600e3));
const byVar = {};
for (const r of gen) { const v = r.variable.replace(/^net_generation_|_mw$/g, ""); (byVar[v] ??= Array(24).fill(null))[dayHours.indexOf(iso(r.ts_utc))] = r.value; }
const daySpan = { date: iso(start).slice(0, 10), hours: dayHours, by: byVar, demand: dayHours.map((h) => dem.get(h) ?? null) };

// ---- the year: the last twelve whole months the price file holds, hour by hour (the file runs from 1 January, one value an hour)
const DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], cum = DAYS.reduce((a, d) => [...a, a.at(-1) + d * 24], [0]);
const INDEX = read("datacenter/index.json");
const pad = (n) => String(n).padStart(2, "0");
const years = {};
for (const g of ["ercot", "caiso", "spp"]) {
  const place = INDEX.grids[g].main, y25 = read(`datacenter/${g}_2025.json`), y26 = read(`datacenter/${g}_2026.json`);
  const v25 = y25.regions[place].rt, v26 = y26.regions[place].rt;
  const whole = cum.filter((c) => c <= v26.s + v26.v.length).length - 1;   // whole months of 2026 held
  const price = [...v25.v.slice(cum[whole] - v25.s), ...v26.v.slice(cum[0] - v26.s, cum[whole])];
  if (price.length !== 8760) throw new Error(`${g}: the twelve months hold ${price.length} hours, not 8,760`);
  years[g] = { grid: INDEX.grids[g].name, place, clock: INDEX.grids[g].std_name, table: INDEX.tables?.[g] ?? null, from: `2025-${pad(whole + 1)}`, to: `2026-${pad(whole)}`, start_month: whole, price, built: y26.built };
}

const out = {
  about: "The figures of chain 985's three home page directions (docs/reviews/design-2026-12-21/). Written by docs/state/c985/tools/design_home_data.mjs; no figure is typed.",
  built: new Date().toISOString().slice(0, 19) + "Z",
  sources: {
    flows: { table: "eia930_all_interchange", publisher: "U.S. Energy Information Administration, Form EIA-930", file: "site/data/grid_network.json", built: net.built, rule: net.rule },
    day: { table: "eia930_all_generation", publisher: "U.S. Energy Information Administration, Form EIA-930" },
    demand: { table: "eia930_all_demand", publisher: "U.S. Energy Information Administration, Form EIA-930" },
    years: { publisher: "ERCOT, CAISO and SPP, real-time prices", file: "site/data/datacenter/<grid>_2025.json, <grid>_2026.json" },
  },
  map: { width: 975, height: 610, outline, states }, regions, flows: { hours: net.hours, us_demand: usDemand, links }, day: daySpan, years,
};
fs.mkdirSync(path.join(SITE, "data", "design985"), { recursive: true });
const f = path.join(SITE, "data", "design985", "home.json");
fs.writeFileSync(f, JSON.stringify(out) + "\n");

// ---- what it holds, for the reader of the run
const inner = links.filter((l) => !l.abroad);
const tot = net.hours.map((_, i) => inner.reduce((a, l) => a + Math.abs(l.mw[i] ?? 0), 0));
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
console.log(`${f}: ${fs.statSync(f).size} bytes; outline ${outline.length}, states ${states.length}`);
console.log(`flows ${net.hours[0]} to ${net.hours.at(-1)}: ${inner.length} US pairs, ${links.length - inner.length} abroad; mean ${Math.round(mean(tot))} MW, least ${Math.min(...tot)}, most ${Math.max(...tot)}; nulls ${links.map((l) => `${l.a}-${l.b}:${l.mw.filter((v) => v === null).length}`).filter((s) => !s.endsWith(":0")).join(" ") || "none"}`);
console.log(links.map((l) => `${l.a}-${l.b} ${Math.round(mean(l.mw.filter((v) => v !== null)))}`).join(", "));
console.log(`demand held for ${usDemand.filter((v) => v !== null).length} of ${H} hours`);
console.log(`day ${daySpan.date}: ${Object.entries(byVar).map(([k, v]) => `${k} ${v.map((x) => (x === null ? "null" : Math.round(x / 1000))).join(" ")}`).join("\n  ")}`);
for (const y of Object.values(years)) { const p = y.price.filter((v) => v !== null); console.log(`${y.grid} ${y.place} ${y.from} to ${y.to}: mean ${mean(p).toFixed(4)}, not held ${8760 - p.length}, most ${Math.max(...p)}, least ${Math.min(...p)}, below zero ${p.filter((v) => v < 0).length}`); }
