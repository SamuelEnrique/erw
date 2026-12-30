// Energy Research Warehouse (ERW), chain 985 (session 33004): the real figures the four Grid design directions draw.
//
//   node docs/state/c985/tools/design_grid_data.mjs
//
// Writes site/data/design985/grid.json from the live set, with the anon key. Nothing is typed in or filled; an hour not held is null.
//   week    the Lower 48's net generation by source and its demand, the newest seven whole Eastern standard days (EIA-930)
//   grids   demand of the seven grid operators' areas as EIA-930 reports it, the same hours
//   day     ERCOT: demand and net generation by source (EIA-930) and the real-time price at the hub average (ERCOT, the plain
//           mean of the hour's quarter-hours), the newest Central standard day that all three hold whole
// Prices are asked for ERCOT alone: no price of a grid whose license is not settled is read.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url)), SITE = path.resolve(here, "..", "..", "..", "..", "site");
const { env } = await import(pathToFileURL(path.join(SITE, "scripts", "browser.mjs")).href);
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
const H = 3600e3, iso = (t) => new Date(t).toISOString().slice(0, 13) + ":00:00Z", since = iso(Date.now() - 10 * 24 * H);
const GRIDS = [["ERCO", "ERCOT"], ["CISO", "CAISO"], ["SWPP", "SPP"], ["MISO", "MISO"], ["PJM", "PJM"], ["NYIS", "NYISO"], ["ISNE", "ISO-NE"]];
const get = (table, entity, extra = "") => rows(`select=variable,ts_utc,value&table_name=eq.${table}&entity=eq.${encodeURIComponent(entity)}&ts_utc=gte.${since}${extra}&order=ts_utc,variable`);
const [gUS, gTX, dUS, price, ...dG] = await Promise.all([
  get("eia930_all_generation", "eia930:US48"), get("eia930_all_generation", "eia930:ERCO"), get("eia930_all_demand", "eia930:US48", "&variable=eq.demand_mw"),
  get("iso_rtm_hub_prices", "ercot:HB_HUBAVG"), ...GRIDS.map(([e]) => get("eia930_all_demand", `eia930:${e}`, "&variable=eq.demand_mw")),
]);
const short = (v) => v.replace(/^net_generation_|_mw$/g, "");
const bySource = (list, hours) => { const at = new Map(hours.map((h, i) => [h, i])), o = {}; for (const r of list) { const i = at.get(iso(r.ts_utc)); if (i !== undefined) (o[short(r.variable)] ??= Array(hours.length).fill(null))[i] = r.value; } return o; };
const line = (list, hours) => { const m = new Map(list.map((r) => [iso(r.ts_utc), r.value])); return hours.map((h) => m.get(h) ?? null); };
const span = (start, n) => Array.from({ length: n }, (_, i) => iso(start + i * H));
/** the start of the newest whole day of a clock `off` hours behind UTC, for which `whole(hours)` holds */
const newestDay = (off, days, whole) => {
  for (let s = Math.floor(Date.now() / (24 * H)) * 24 * H + off * H - days * 24 * H, k = 0; k < 9; k += 1, s -= 24 * H) if (whole(span(s, days * 24))) return s;
  throw new Error("no whole span held");
};
const wUS = newestDay(5, 7, (hs) => { const s = bySource(gUS, hs); return s.natural_gas?.at(-1) != null && s.natural_gas?.[0] != null && line(dUS, hs).at(-1) != null; });
const wh = span(wUS, 168);
const ph = {}; for (const r of price) (ph[`${r.variable}|${iso(r.ts_utc)}`] ??= []).push(r.value);
const vars = [...new Set(price.map((r) => r.variable))]; console.log("price variables:", vars.join(", "));
const PV = vars.find((v) => /rtm|lmp|price/i.test(v));
const hourly = (hs) => hs.map((h) => { const q = ph[`${PV}|${h}`]; return q && q.length === 4 ? Math.round(q.reduce((a, v) => a + v, 0) / 4 * 100) / 100 : null; });
const tx = newestDay(6, 1, (hs) => { const s = bySource(gTX, hs); return line(dG[0], hs).every((v) => v != null) && (s.natural_gas ?? [null]).every((v) => v != null) && (s.wind ?? [null]).every((v) => v != null) && hourly(hs).every((v) => v != null); });
const th = span(tx, 24);
const out = {
  about: "The figures of chain 985's Grid directions. Written by docs/state/c985/tools/design_grid_data.mjs; no figure is typed.", built: new Date().toISOString().slice(0, 19) + "Z",
  sources: { generation: "eia930_all_generation", demand: "eia930_all_demand", publisher: "U.S. Energy Information Administration, Form EIA-930", price: "iso_rtm_hub_prices", price_publisher: "ERCOT, real-time settlement point prices", price_variable: PV },
  week: { from: wh[0], hours: wh, by: bySource(gUS, wh), demand: line(dUS, wh) },
  grids: GRIDS.map(([id, name], i) => ({ id, name, mw: line(dG[i], wh) })),
  day: { from: th[0], hours: th, by: bySource(gTX, th), demand: line(dG[0], th), price: hourly(th) },
};
const f = path.join(SITE, "data", "design985", "grid.json"); fs.writeFileSync(f, JSON.stringify(out) + "\n");
const show = (a) => a.map((v) => (v === null ? "null" : Math.round(v))).join(" ");
console.log(f, fs.statSync(f).size, "week", wh[0], wh.at(-1), "ERCOT day", th[0]);
for (const [k, v] of Object.entries(out.week.by)) console.log("US", k, "nulls", v.filter((x) => x === null).length, "min", Math.min(...v.filter((x) => x !== null)), "max", Math.max(...v.filter((x) => x !== null)));
for (const g of out.grids) console.log(g.name, "nulls", g.mw.filter((x) => x === null).length, "min", Math.min(...g.mw.filter((x) => x !== null)), "max", Math.max(...g.mw.filter((x) => x !== null)));
for (const [k, v] of Object.entries(out.day.by)) console.log("TX", k, show(v));
console.log("TX demand", show(out.day.demand)); console.log("TX price", out.day.price.join(" "));
const i = 160; console.log("sum of sources less demand at one hour:", Object.values(out.week.by).reduce((a, v) => a + (v[i] ?? 0), 0), out.week.demand[i], out.week.by.mw?.[i]);
