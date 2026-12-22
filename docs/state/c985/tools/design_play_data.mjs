// Energy Research Warehouse (ERW), chain 985 (session 33015): the days and prices of the two game directions, from the games' own files and rules.
//   cd site && node --import ./scripts/tsx-register.mjs ../docs/state/c985/tools/design_play_data.mjs
// Reads site/data/battery_levels.json (seven real days of prices) and site/data/ev_prices.json (EIA's retail prices) and writes
// site/data/design985/play.json. The perfect play is lib/battery.ts's own optimum under Easy's rules; the best plan of eight three-hour
// choices is found by trying all 6,561 with the same file's simulate. Nothing is typed.
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath, pathToFileURL } from "node:url";
const site = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..", "..", "..", "site"), read = (f) => JSON.parse(fs.readFileSync(path.join(site, "data", f), "utf8"));
const { optimum, rulesOf, simulate, DEFAULT_SETTINGS } = await import(pathToFileURL(path.join(site, "lib", "battery.ts")).href), rules = rulesOf(DEFAULT_SETTINGS, "easy");
const days = read("battery_levels.json").levels.filter((l) => l.price.length === 96).map((l) => {
  const p = l.price, best = optimum(p, rules); let top = null;
  for (let k = 0; k < 3 ** 8; k += 1) { const plan = Array.from({ length: 8 }, (_, i) => (Math.floor(k / 3 ** i) % 3) - 1), s = simulate(p, plan.flatMap((a) => Array(12).fill(a)), rules); if (s.end === null && (!top || s.score > top.score + 1e-9 || (Math.abs(s.score - top.score) <= 1e-9 && plan.filter(Boolean).length < top.plan.filter(Boolean).length))) top = { plan, score: s.score }; }
  console.log(l.slug, l.date, "perfect", best.score.toFixed(2), "best of eight", top.score.toFixed(2), top.plan.join(" "));
  return { slug: l.slug, date: l.date, title: l.title.replace(/^CAISO SP15: /, "").replace(/^./, (c) => c.toUpperCase()), grid: l.grid ?? "ERCOT", price: p, perfect: { actions: best.actions, score: best.score }, eight: top };
});
const ev = read("ev_prices.json"), s = (x) => [x.code ?? "US", x.name ?? "the US as a whole", x.power?.value ?? null, x.gas?.value ?? null, x.gas?.where ?? null];
const doc = { _about: "Written by docs/state/c985/tools/design_play_data.mjs for the design directions of chain 985.", days, ev: { us: s(ev.us), states: ev.states.map(s), power_month: ev.us.power.ts, gas_week: ev.us.gas.ts } };
fs.writeFileSync(path.join(site, "data", "design985", "play.json"), JSON.stringify(doc) + "\n"); console.log(doc.ev.us, doc.ev.states.length, "states", JSON.stringify(doc).length, "bytes");
