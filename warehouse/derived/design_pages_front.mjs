// Energy Research Warehouse (ERW), chain 1001 (session 43000): what the front page needs beside home.json, board.json and tables.json.
// Session 49201 (chain 1011): a copy of docs/state/c1001/tools/front_data.mjs (kept there as it was) for the data machine's daily step,
// started by warehouse/derived/design_pages.py, which gives it the week's two files as it has just built them and the place to write to:
//
//   node warehouse/derived/design_pages_front.mjs --home <home.json> --week <week.json> --out <front.json> [--predict <folder of site/data/predict>] [--main <folder read before site/data>]
//
// Reads files only (no network); a fault throws, so the exit is not 0 and nothing is written. Writes the file named with --out. Nothing is typed in or filled:
//   demand  each EIA region's demand, hour by hour, for the week the map plays, from the ERW forecast's own page files
//           (site/data/predict/region-<code>.json, the column "actual": eia930_ba_demand_hourly summed to the region). An hour not
//           held is null.
//   index   one figure from each tool's own data file, with its date, for the newspaper index. Every entry names its file.
// The week is home.json's seven dates as Eastern days (the file given with --week, built first).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url)), DATA = path.resolve(here, "..", "..", "site", "data");
const arg = (k) => { const n = process.argv.indexOf(k); if (n < 0 || !process.argv[n + 1]) throw new Error(`${k} <file> is needed`); return process.argv[n + 1]; };
const HOMEF = arg("--home"), WEEKF = arg("--week"), OUTF = arg("--out");
// with --main, a tool's file is main's own newest copy (git show origin/main:site/data/<file>) where that folder holds it
const m0 = process.argv.indexOf("--main"), MAIN = m0 > 0 ? process.argv[m0 + 1] : null;
const read = (f) => JSON.parse(fs.readFileSync(MAIN && fs.existsSync(path.join(MAIN, f)) ? path.join(MAIN, f) : path.join(DATA, f), "utf-8"));
const i = process.argv.indexOf("--predict"), PRED = i > 0 ? process.argv[i + 1] : path.join(DATA, "predict");
const home = JSON.parse(fs.readFileSync(HOMEF, "utf-8")), wk = JSON.parse(fs.readFileSync(WEEKF, "utf-8")), hours = wk.hours;

// ---- each region's demand
const demand = {}, built = {};
for (const r of home.regions) {
  const f = JSON.parse(fs.readFileSync(path.join(PRED, `region-${r.id.toLowerCase()}.json`), "utf-8")), s = f.series.demand;
  if (s.held) throw new Error(`${r.id}: demand is held (${s.held}), so it is not shown`);
  const t = s.history_columns.indexOf("ts_utc"), a = s.history_columns.indexOf("actual"), by = new Map(s.history.map((h) => [h[t], h[a]]));
  demand[r.id] = hours.map((h) => { const v = by.get(h); return v === undefined || v === null ? null : Math.round(v); });
  built[r.id] = f.built;
}

// ---- the index's figures
const n0 = (v) => Math.round(v).toLocaleString("en-US"), n1 = (v) => (Math.round(v * 10) / 10).toLocaleString("en-US", { minimumFractionDigits: 1 });
const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const month = (ym) => `${MON[Number(ym.slice(5, 7)) - 1]} ${ym.slice(0, 4)}`, day = (d) => `${Number(d.slice(8, 10))} ${MON[Number(d.slice(5, 7)) - 1]} ${d.slice(0, 4)}`;
const last = (o) => Object.keys(o).sort().at(-1), mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
const index = {};
const put = (href, figure, what, when, file) => { index[href] = { figure, what, when, file }; };

{ const b = read("board.json"), rows = Object.values(b.rows).filter((r) => r.status === "ok"); put("/board", n0(rows.length), "prices, rates and spreads, each with its date", day(rows.map((r) => r.last.t.slice(0, 10)).sort().at(-1)), "site/data/board.json"); }
{ const y = home.years.ercot, m = Math.max(...y.price.filter((v) => v !== null)), k = y.price.indexOf(m); const d = new Date(Date.parse(`${y.from}-01T00:00:00Z`) + k * 3600e3).toISOString();
  put("/prices", `$${n0(m)}`, "a MWh, the year's dearest hour in north Texas", day(d.slice(0, 10)), "site/data/design985/home.json (site/data/datacenter/ercot_2026.json)"); }
{ const s = read("supply.json").rows.find((r) => r.id === "eia-wcestus1"); put("/supply", `${n0(s.last.v)} million`, "barrels of crude oil in commercial tanks", day(s.last.t), "site/data/supply.json"); const c = s.year.pct; index["/supply"].than = Math.abs(c) < 0.05 ? "no more" : `${Math.abs(c).toFixed(1)}% ${c < 0 ? "lower" : "higher"}`; }
{ const y = home.years.ercot; put("/cost-of-power", `$${mean(y.price.filter((v) => v !== null)).toFixed(2)}`, "a MWh for a load that never switches off, north Texas", `${month(y.from)} to ${month(y.to)}`, "site/data/datacenter/ercot_2025.json, ercot_2026.json"); }
{ const c = read("seller/capture.json").grids.ercot.hubs[0].rt, ms = Object.keys(c.solar).sort().filter((m) => c.solar[m][0] === c.solar[m][1]), m = ms.at(-1), v = c.solar[m]; put("/cost-of-power/seller", `$${(v[4] / v[3]).toFixed(2)}`, "a MWh, what Texas solar's output was worth at the hub's real-time price", month(m), "site/data/seller/capture.json"); }
{ const r = read("severance_rules.json").states.TX.products.oil.base[0]; put("/severance", `${(r.rate * 100).toFixed(1)}%`, "of the value of a barrel, Texas's base tax on oil", `since ${day(r.effective)}`, "site/data/severance_rules.json"); }

{ const u = wk.us_demand, m = Math.max(...u), k = u.indexOf(m); put("/grid", `${n1(m / 1000)} GW`, "the most the Lower 48 used in any hour of the week", day(new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York" }).format(new Date(hours[k]))), "site/data/design1001/week.json (eia930_all_demand)"); }
{ const c = read("conditions/index.json"), s = c.operators.filter((o) => o.strips.demand === "shown"); put("/conditions", n0(c.events.length), "tight spells to replay, from COVID-19 to this January's cold", day(["ercot", "caiso", "spp"].map((g) => { const f = read(`conditions/${g}.json`), i = f.daily_columns.indexOf("demand_peak"); return f.daily.filter((r) => r[i] !== null).at(-1)[0]; }).sort()[0]), "site/data/conditions/index.json"); if (s.length < 3) throw new Error("conditions: fewer than three operators"); }
{ const c = read("conditions/congestion.json").constraints.spp, y = c.years.at(-1); put("/congestion", n0(c.constraints_by_year[y]), `limits that bound in the Plains' day-ahead market in ${y}`, day(new Date(Date.parse(c.last) - 6 * 36e5).toISOString().slice(0, 10)), "site/data/conditions/congestion.json"); }
{ const d = read("demand_growth.json"), a = d.areas.ERCO.years, y = String(d.last_year); put("/demand", `+${n1(100 * (a[y].avg_demand_mw / a["2019"].avg_demand_mw - 1))}%`, "growth in Texas's average demand since 2019", y, "site/data/demand_growth.json"); }
{ const f = JSON.parse(fs.readFileSync(path.join(PRED, "scores.json"), "utf-8")), c = f.rows_columns ?? f.columns; const at = (k) => c.indexOf(k);
  const r = f.rows.find((x) => x[at("place")] === "region-tex" && x[at("series")] === "demand" && x[at("method")] === "erw" && x[at("cut")] === "last_2_years");
  if (r) put("/forecast", `${r[at("mape")].toFixed(1)}%`, "how far our day-ahead forecast of Texas demand misses, on average", `two years to ${day(f.span.demand.last_day)}`, "site/data/predict/scores.json"); else console.log("forecast: no row; columns", c);
  const o = f.rows.find((x) => x[at("place")] === "region-tex" && x[at("series")] === "demand" && x[at("method")] === "operator" && x[at("cut")] === "last_2_years");
  if (r && o && o[at("hours")] === r[at("hours")]) index["/forecast"].operator = `${o[at("mape")].toFixed(1)}%`; }   // the same hours, or not at all
{ const f = JSON.parse(fs.readFileSync(path.join(PRED, "scores.json"), "utf-8")), at = (k) => f.rows_columns.indexOf(k);   // the forecast's best and worst of EIA's regions, over the same two years
  const all = f.rows.filter((x) => x[at("place")].startsWith("region-") && x[at("series")] === "demand" && x[at("method")] === "erw" && x[at("cut")] === "last_2_years" && !x[at("held")]).sort((p, q) => p[at("mape")] - q[at("mape")]);
  if (all.length !== 13) throw new Error(`forecast: ${all.length} regions, not 13`);
  index["/forecast"].range = [all[0], all[12]].map((x) => ({ id: x[at("place")].slice(7).toUpperCase(), by: `${x[at("mape")].toFixed(1)}%` })); console.log("forecast range", JSON.stringify(index["/forecast"].range)); }
{ const c = read("curtailment/shares.json").grids.caiso, m = Array.isArray(c.months) ? c.months.at(-1) : last(c.months); console.log("curtailment month", JSON.stringify(m).slice(0, 200), JSON.stringify(c.months[m] ?? null).slice(0, 300)); }
{ const s = read("design985/infra.json").waste.share.caiso; const ms = Object.keys(s).sort().slice(-12); const cut = ms.reduce((a, m) => a + s[m][1], 0);
  put("/curtailment", `${n1(cut / 1e6)} million MWh`, "of California's sun and wind switched off in the last twelve months held", `${month(ms[0])} to ${month(ms.at(-1))}`, "site/data/design985/infra.json (iso_curtailment_monthly)"); }
{ const m = read("industry.json").monthly, k = m.by_source.end_use_total?.length ? m.by_source.end_use_total.at(-1) : null;   // what industry itself used; the losses of making its electricity are apart
  console.log("industry", JSON.stringify(k)); if (typeof k === "number") put("/industry", `${n0(k)} trillion Btu`, "of energy used by American industry in a month", month(m.months.at(-1)), "site/data/industry.json"); }

{ const m = read("map_v2.json"); put("/map", n0(m.counts.operating), "generators and batteries running, each at its own place", month(m.vintage), "site/data/map_v2.json"); }
{ const s = read("storage/places.json"); put("/storage", `${n1(s.us.operating_mw / 1000)} GW`, "of batteries running", month(s.vintage), "site/data/storage/places.json");
  const n = Object.values(s.states).filter((x) => x.operating_mw > 0).length; put("/storage/places", n0(n), "states and districts with a battery running", month(s.vintage), "site/data/storage/places.json"); }
{ const c = read("companies/index.json"); put("/companies", n0(c.n_listed), "companies, each with the rows that name it", day(c.built.slice(0, 10)), "site/data/companies/index.json"); }
{ const s = read("states/index.json"), us = s.states.find((x) => x.state === "US"); if (us.largest_source_last12 !== "natural_gas") throw new Error("the index says gas made the most: the largest source is now " + us.largest_source_last12); put("/states", `${n1(us.largest_source_share_pct)}%`, `of the country's power came from ${us.largest_source_last12.replace("_", " ")} in twelve months`, `to ${month(s.generation_months[1])}`, "site/data/states/index.json"); }
{ const q = read("queue_places.json"), mw = q.owners.reduce((a, o) => a + (o.by_status.active?.mw ?? 0), 0); put("/queues/places", `${n0(mw / 1000)} GW`, "waiting to connect, outside the seven big grids", q.vintage.match(/through \d{4}/)[0], "site/data/queue_places.json"); }

{ const line = fs.readFileSync(path.join(DATA, "..", "lib", "reviewer.ts"), "utf-8").split(/\r?\n/).find((l) => l.startsWith("export const NEVER = /")), z = line.lastIndexOf("/"), never = new RegExp(line.slice(line.indexOf("/") + 1, z), line.slice(z + 1).replace(/\W/g, ""));
  // the studies a visitor is shown (site/lib/researchhide.ts, cardShown), less the form that measures an event of the reader's choosing
  const old = fs.readFileSync(path.join(DATA, "..", "lib", "findings.ts"), "utf-8").match(/SUPERSEDED: Record<string, string> = \{([^}]*)\}/)[1], gone = [...old.matchAll(/(\w+):/g)].map((m) => m[1]), dir = MAIN && fs.existsSync(path.join(MAIN, "findings")) ? path.join(MAIN, "findings") : path.join(DATA, "findings");   // the current cards, as /research shows them
  const c = fs.readdirSync(dir).filter((f) => f.endsWith(".json") && f !== "catalogue.json").map((f) => read(`findings/${f}`)).filter((e) => !gone.includes(e.id) && ![e.id, e.title, (e.tables ?? []).map((q) => (typeof q === "string" ? q : q.name ?? q.table ?? "")).join(" ")].some((w) => never.test(w ?? ""))); console.log("studies shown", c.map((e) => e.id).join(", ")); put("/research", n0(c.length), "studies, each with its data", "to date", "site/data/findings"); }
{ const a = read("design985/ask.json").asked[0]; put("/ask", `${n1(a.total / 1e6)} million MWh`, "the answer to: how much solar did California switch off in 2024?", `asked ${day(a.asked)}`, "site/data/design985/ask.json"); if (!/solar.*curtail.*\b2024\b/i.test(a.question)) throw new Error("ask.json: the first question changed, so its unit must be read again"); index["/ask"].question = a.question; }
{ const m = read("policy/monitor.json"); put("/policy", n0(m.records), "records followed, federal and state", day(m.built), "site/data/policy/monitor.json"); }
{ const a = read("ai_energy.json").rows; const ds = a.map((r) => r.event_date).sort(); put("/ai-energy", n0(a.length), "published figures of what AI uses, side by side", `newest ${day(ds.at(-1))}`, "site/data/ai_energy.json"); }
{ const l = read("battery_levels.json").levels, u = l.find((x) => x.slug === "uri"); put("/play/battery", n0(l.length), "famous days to play, Winter Storm Uri among them", `from ${day(u.date)}`, "site/data/battery_levels.json"); }
{ const g = read("ev_prices.json").us.gas; put("/play/ev", `$${g.value.toFixed(2)}`, "a gallon, the country's average, against your own outlet", day(g.ts), "site/data/ev_prices.json"); }
{ const b = read("bill_rules.json"), seen = [...b.note.matchAll(/read as text on (\d{4}-\d\d-\d\d)/g)].map((m) => m[1]).sort().at(-1); if (!seen) throw new Error("bill_rules.json: no reading day"); put("/learn/bill", n0(Object.keys(b.bills).length), "sample bills, worked out from published tariffs", `rates read by ${day(seen)}`, "site/data/bill_rules.json"); }

{ const f = read("data_faults.json"), one = f.rows.find((r) => r.id === "caiso_renewable_report_clock_change" && r.resolution === "fixed" && r.first === r.last);   // one settled fault, in the file's own title, for the foot of the page
  index["/data/faults"] = { one: one ? { title: one.title, when: day(one.first), hours: Array.from({ length: 72 }, (_, h) => new Date(Date.parse(one.first) + (h - 24) * 36e5)).filter((q) => q.toLocaleDateString("en-CA", { timeZone: "America/Los_Angeles" }) === one.first).length } : null, figure: n0(f.faults), what: "faults in published data", when: day(f.built.slice(0, 10)), file: "site/data/data_faults.json", fixed: f.by_resolution.fixed, held: f.by_resolution.held_for_approval, open: f.by_resolution.open }; }

const out = { about: "The front page: each region's demand in the week the map plays, and one figure from each tool's own file. Written by warehouse/derived/design_pages_front.mjs (warehouse/derived/design_pages.py); no figure is typed.",
  built: new Date().toISOString().slice(0, 19) + "Z", demand_source: { table: "eia930_ba_demand_hourly", file: "site/data/predict/region-<code>.json, the column actual", built }, week: { from: hours[0], to: hours.at(-1) }, demand, index };
// two of the index's small pictures: the battery fleet of today by the year each unit started (MW, added up), and one study's result
{ let sum = 0; out.batteries = Object.entries(read("storage/places.json").us.by_year_of_start).map(([y, v]) => { sum += v.mw; return [Number(y), Math.round(sum)]; }); }
// the research entry's picture: one study's own result, the hour in which each Texas day's highest price fell, its first full year and its last
{ const s = read("findings/peak_hour_moved.json"), n = s.numbers, newer = read("findings/peak_hour_grids.json").numbers; for (const k of ["ercot_first_year", "ercot_last_year", "ercot_first_modal_hour", "ercot_last_modal_hour", "ercot_first_modal_pct", "ercot_last_modal_pct"]) if (n[k] !== newer[k]) throw new Error(`${k}: the study that holds every hour's share says ${n[k]}, the one that took its place ${newer[k]}`);
  const of = (y) => s.chart.series.find((q) => q.name === `ERCOT ${y}`).values;
  out.peak_hour = { from: n.ercot_first_year, to: n.ercot_last_year, then: of(n.ercot_first_year), now: of(n.ercot_last_year), median_then: n.ercot_first_median_hour, median_now: n.ercot_last_median_hour, file: "site/data/findings/peak_hour_moved.json" };
  if (![out.peak_hour.median_then, out.peak_hour.median_now].every(Number.isFinite) || out.peak_hour.then.length !== 24 || out.peak_hour.now.length !== 24) throw new Error("peak hour"); }
// the year's cold spell, dated by the warehouse's own event record (docs/methods/events.md), and which of the three strips' grids that record covers
{ const e = read("conditions/index.json").events.find((q) => q.id === "cold_2026"), src = fs.readFileSync(path.join(DATA, "..", "..", "warehouse", "derived", "event_window.py"), "utf-8"), a = src.indexOf("COLD_2026 = dict("), bas = src.slice(a, a + 700).match(/bas=\{[^}]*for k in \(([^)]*)\)/);
  if (!e || a < 0 || !bas) throw new Error("the cold spell's record");
  out.cold = { from: e.start, to: e.end, on: [["erco", "ercot"], ["swpp", "spp"], ["ciso", "caiso"]].filter(([k]) => bas[1].includes(`"${k}"`)).map(([, k]) => k) }; console.log("cold", JSON.stringify(out.cold)); }
// the hours below zero at each hub in the same twelve months of the two years before, from the files home.json's year is cut from; a year with an hour missing is left out
{ const at = (y, m) => (Date.UTC(y, m - 1, 1) - Date.UTC(y, 0, 1)) / 36e5; out.before = {};
  for (const [g, h] of Object.entries(home.years)) { const [fy, fm] = h.from.split("-").map(Number), [ty, tm] = h.to.split("-").map(Number); out.before[g] = [];
    const count = (k) => { const part = (y, f, t) => { const file = path.join(DATA, "datacenter", `${g}_${y}.json`), r = fs.existsSync(file) && JSON.parse(fs.readFileSync(file, "utf-8")).regions[h.place]?.rt; return Array.from({ length: t - f }, (_, i) => (r ? r.v[f + i - r.s] ?? null : null)); }; const p = [...part(fy - k, at(fy - k, fm), at(fy - k + 1, 1) + (Date.UTC(fy - k + 1, 0, 1) - Date.UTC(fy - k, 0, 1)) / 36e5), ...part(ty - k, 0, at(ty - k, tm + 1))]; return { from: `${fy - k}-${String(fm).padStart(2, "0")}`, to: `${ty - k}-${String(tm).padStart(2, "0")}`, below: p.filter((v) => v !== null && v < 0).length, held: p.filter((v) => v !== null).length, of: p.length }; };
    const now = count(0), want = h.price.filter((v) => v !== null && v < 0).length; if (now.below !== want) throw new Error(`${g}: ${now.below} hours below zero by this count, ${want} in home.json`);
    for (const k of [1, 2]) { const c = count(k); if (c.held !== c.of) break; out.before[g].push(c); } }
  console.log("hours below zero before", JSON.stringify(out.before)); }
fs.mkdirSync(path.dirname(OUTF), { recursive: true });
fs.writeFileSync(OUTF, JSON.stringify(out) + "\n");

// ---- what it holds, and two checks: the regions against EIA's own Lower 48 line, and California's bought share
for (const [k, v] of Object.entries(demand)) console.log(k, "held", v.filter((x) => x !== null).length, "of", hours.length, "mean", n0(mean(v.filter((x) => x !== null))));
const whole = hours.map((_, h) => (Object.values(demand).every((v) => v[h] !== null) ? Object.values(demand).reduce((a, v) => a + v[h], 0) : null));
const both = whole.map((v, h) => (v === null ? null : v / wk.us_demand[h])).filter((v) => v !== null);
console.log(`the thirteen regions over EIA's Lower 48, in ${both.length} hours: ${Math.min(...both).toFixed(4)} to ${Math.max(...both).toFixed(4)}`);
for (const r of home.regions) {
  const net = hours.map((_, h) => wk.links.reduce((a, l) => a + (l.a === r.id ? l.mw[h] ?? 0 : l.b === r.id ? -(l.mw[h] ?? 0) : 0), 0));
  const d = demand[r.id], ok = hours.map((_, h) => h).filter((h) => d[h] !== null);
  console.log(r.id, "net sent, mean", n0(mean(net)), "least", n0(Math.min(...net)), "most", n0(Math.max(...net)), "share of demand", ((100 * ok.reduce((a, h) => a + net[h], 0)) / ok.reduce((a, h) => a + d[h], 0)).toFixed(1) + "%");
}
for (const [k, v] of Object.entries(index)) console.log(k.padEnd(22), v.figure.padEnd(18), v.what, "|", v.when);
