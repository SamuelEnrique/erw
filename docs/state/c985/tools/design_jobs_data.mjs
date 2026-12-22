// Chain 985 (session 33024): jobs of a 100 MW plant by technology and state for the Local impact directions, worked by the live tool's own run() at its own
// defaults (site/lib/forecast.ts): building work scaled to EIA's cost of the plant in that state, solar's running jobs to its panels. The JEDI rows come from
// the public live set. Rewrites the "jobs" of site/data/design985/money.json. From site/:
//   node --import ./scripts/tsx-register.mjs ../docs/state/c985/tools/design_jobs_data.mjs <env file>
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
const load = async (f) => { const m = await import(pathToFileURL(path.resolve(f)).href); return m.default && !m.run && !m.params ? m.default : m; };
const { run, defaults, TECH_KEYS } = await load("lib/forecast.ts"), { params } = await load("lib/forecastdata.ts");
const env = Object.fromEntries(fs.readFileSync(process.argv[2], "utf8").split(/\r?\n/).filter((l) => l.includes("=") && !l.startsWith("#")).map((l) => [l.slice(0, l.indexOf("=")).trim(), l.slice(l.indexOf("=") + 1).trim().replace(/^"|"$/g, "")]));
const base = new URL(env.SUPABASE_URL).origin, H = { apikey: env.SUPABASE_ANON_KEY, Authorization: `Bearer ${env.SUPABASE_ANON_KEY}` }, rows = [];
for (;;) {
  const r = await fetch(`${base}/rest/v1/series?select=entity,variable,ts_utc,value&table_name=eq.nlr_jedi_multipliers&order=entity.asc,variable.asc&limit=1000&offset=${rows.length}`, { headers: H });
  if (!r.ok) throw new Error(`live set ${r.status}`);
  const page = await r.json(); rows.push(...page.map((x) => ({ ...x, value: Number(x.value) })));
  if (page.length < 1000) break;
}
const P = params(), jobs = {}, by = {};
for (const r of rows) { const [, t, s] = r.entity.split(":"); (by[`${t}|${s}`] ??= []).push(r); }
for (const t of TECH_KEYS) for (const s of Object.keys(P.jediCosts.technologies[t]?.states ?? {})) {
  const mine = by[`${t}|${s}`]; if (!mine) continue;
  const x = { ...defaults(P, t, s), mw: 100 }, r = run(x, mine, P);
  const c = r.construction?.jobs, o = r.operations?.jobs;
  if (!c || !o || r.why) { console.log("none", t, s, r.why); continue; }
  (jobs[t] ??= {})[s] = [c.onsite, c.supply_chain, c.induced, o.onsite, o.supply_chain, o.induced].map((v) => Math.round(v * 1000) / 1000);
}
for (const t of TECH_KEYS) console.log(t, Object.keys(jobs[t] ?? {}).length, "Texas", jobs[t]?.tx);
const f = "data/design985/money.json", m = JSON.parse(fs.readFileSync(f, "utf8"));
m.jobs = jobs; fs.writeFileSync(f, JSON.stringify(m)); console.log("bytes", fs.statSync(f).size);
