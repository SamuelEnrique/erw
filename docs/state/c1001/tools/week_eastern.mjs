// Energy Research Warehouse (ERW), chain 1001 (session 43000): the lead's week on one clock. home.json's week is seven UTC days; the earlier years it is set beside are EIA's Eastern days.
// This takes the same seven calendar days as Eastern days: home.json's hours, and the few that follow them from main's newer network file, read by the same rule
// (docs/state/c985/tools/design_home_data.mjs: a tie once, from the authority whose code sorts first, added up to EIA's regions). Reads only; writes site/data/design1001/week.json.
//   git show origin/main:site/data/grid_network.json > <file>, then node docs/state/c1001/tools/week_eastern.mjs <file>
// Run it before front_data.mjs, whose regions' demand follows these hours.
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath, pathToFileURL } from "node:url";
const SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..", "..", "..", "site"), read = (f) => JSON.parse(fs.readFileSync(f, "utf-8"));
const { env } = await import(pathToFileURL(path.join(SITE, "scripts", "browser.mjs")).href);
const flows = read(path.join(SITE, "data/design985/home.json")).flows, net = read(process.argv[2]), names = read(path.join(SITE, "data/eia930_ba_names.json")).authorities;
const iso = (t) => new Date(t).toISOString().slice(0, 13) + ":00:00Z";
const NY = new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York", year: "numeric", month: "2-digit", day: "2-digit" }), eastern = (t) => NY.format(new Date(t));
const first = flows.hours[0].slice(0, 10), last = flows.hours.at(-1).slice(0, 10), hours = [];
for (let t = Date.parse(flows.hours[0]) - 864e5; t < Date.parse(flows.hours.at(-1)) + 2 * 864e5; t += 36e5) { const d = eastern(t); if (d >= first && d <= last) hours.push(iso(t)); }
const newer = new Map(); for (const l of net.links) { const a = names[l.a].region_code, b = names[l.b].region_code; if (a === b) continue; const [x, y, s] = a < b ? [a, b, 1] : [b, a, -1], k = `${x}-${y}`; if (!newer.has(k)) newer.set(k, new Map()); const m = newer.get(k); l.mw.forEach((v, i) => { if (v !== null && v !== undefined) m.set(net.hours[i], (m.get(net.hours[i]) ?? 0) + s * v); }); }
let same = 0, moved = 0;
const links = flows.links.map((l) => { const m = newer.get(`${l.a}-${l.b}`) ?? new Map(), old = new Map(flows.hours.map((h, i) => [h, l.mw[i]])); for (const [h, v] of m) if (old.get(h) !== undefined && old.get(h) !== null) { if (Math.abs(old.get(h) - v) > 1) moved += 1; else same += 1; } return { ...l, mw: hours.map((h) => { const v = old.has(h) ? old.get(h) : m.get(h); return v === undefined || v === null ? null : Math.round(v); }) }; });
const lone = [...newer.keys()].filter((k) => !flows.links.some((l) => `${l.a}-${l.b}` === k)); if (lone.length) throw new Error(`pairs only in the newer file: ${lone}`);
const added = hours.filter((h) => !flows.hours.includes(h)), out = added.filter((h) => !net.hours.includes(h)); if (out.length) throw new Error(`the newer file does not hold ${out}`);
const base = env("SUPABASE_URL").replace(/\/rest\/v1\/?$/, ""), key = env("SUPABASE_ANON_KEY");
const r = await fetch(`${base}/rest/v1/series?select=ts_utc,value&table_name=eq.eia930_all_demand&entity=eq.eia930:US48&variable=eq.demand_mw&ts_utc=gte.${hours[0]}&ts_utc=lte.${hours.at(-1)}&order=ts_utc`, { headers: { apikey: key, Authorization: `Bearer ${key}` } });
if (!r.ok) throw new Error(`HTTP ${r.status}`); const dem = new Map((await r.json()).map((x) => [iso(x.ts_utc), x.value]));
const us = hours.map((h) => dem.get(h) ?? null); if (us.some((v) => v === null)) throw new Error(`the Lower 48's demand is not held for ${hours.filter((_, i) => us[i] === null)}`);
const off = flows.hours.filter((h, i) => dem.has(h) && dem.get(h) !== flows.us_demand[i]).length;
fs.writeFileSync(path.join(SITE, "data/design1001/week.json"), JSON.stringify({ _about: "Written by docs/state/c1001/tools/week_eastern.mjs from home.json and main's grid_network.json; the Lower 48's demand from the live set, eia930_all_demand", days: { from: first, to: last }, network_built: net.built ?? null, hours, us_demand: us, links }) + "\n");
console.log(hours.length, "hours", hours[0], hours.at(-1), "added", added.length, "| shared readings the same", same, "moved", moved, "| demand revised in", off, "hours |", links.filter((l) => l.mw.some((v) => v === null)).map((l) => `${l.a}-${l.b} ${l.mw.filter((v) => v === null).length} missing`).join(", "));
