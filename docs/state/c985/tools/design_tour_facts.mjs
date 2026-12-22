// Energy Research Warehouse (ERW), chain 985 (session 33052): one figure a stop of the tour, read from the design folder's own files, so that a stop and its
// page say one thing; a stop with none keeps its line. Run after design_final_data.mjs and design_ground_data.py.
// From site: node ../docs/state/c985/tools/design_tour_facts.mjs [folder of final.json and ground.json]
import fs from "node:fs"; import path from "node:path";
const dir = process.argv[2] ?? "data/design985", read = (f) => JSON.parse(fs.readFileSync(f, "utf8")), h = (n) => read(`data/design985/${n}.json`), T = (v) => Math.round(v).toLocaleString("en-US"), mean = (a) => a.reduce((s, v) => s + v, 0) / a.length;
const f = path.join(dir, "final.json"), all = read(f), ed = read("data/problem_editions/2026-11-21.json"), first = (slug) => ed.sets.find((s) => s.slug === slug).questions[0].answer;
const sun = h("earn").generator.ercot_solar.months.at(-1), g = h("grid"), hub = h("learn").hub, sc = h("next").score, more = h("more"), gr = read(path.join(dir, "ground.json")), ai = more.ai.find((x) => x[0] === "microsoft_2026_1"), dc = h("datacenter").grids.ercot, dem = h("ask").subjects.find((s) => s.table === "eia930_ba_demand_hourly"), tx = h("where").states.tx.years["2025"];
if (sun[0] !== "2026-10" || dc.to !== "2026-11" || hub.last !== "2026-12-18") throw new Error("a month in the words below has moved");
const facts = {
  "/cost-of-power/battery": [`${T(more.store.us.at(-1))} MW`, `of grid batteries are running in the country. At the end of 2020 it was ${T(more.store.us[more.store.years.indexOf("2020")])} MW.`],
  "/cost-of-power/seller": [`$${(sun[1] / sun[2]).toFixed(2)}`, `a MWh is what a Texas solar farm's power sold for in October 2026. The average hour cost $${sun[3].toFixed(2)}.`],
  "/cost-of-power": [`$${dc.mean.toFixed(2)}`, "a MWh is what a load in North Texas that never sleeps paid over the year to November 2026."],
  "/grid?grid=ercot": [`${T(Math.max(...g.day.demand))} MW`, "was the most Texas used in any hour of 19 December 2026."],
  "/research": [T(dem.rows), "rows of hourly demand, since 2018, are ready for your question."],
  "/board": [`$${mean(hub.da).toFixed(2)}`, "a MWh was the mean day-ahead price in Texas over the thirty days to 18 December 2026."],
  "/grid": [`${T(Math.max(...g.week.demand))} MW`, "was the most the lower 48 used in any hour of the week to 19 December 2026."],
  "/events/elliott-2022": [`${first("storm-across-the-country").find((x) => x.u === "times").v.toFixed(1)} times`, "the usual was Tennessee's demand in the worst hour of Winter Storm Elliott, December 2022."],
  "/demand": [`${sc.NW.two[1].toFixed(1)}%`, "is how far off the operators' own forecast of demand was in the Northwest, on average, over two years."],
  "/supply": [`${T(first("who-trades-with-whom").find((x) => x.v).v)} MWh`, "is what Tennessee imported in October 2026, once what it sent away is taken off."],
  "/map?tab=resources": [`${Math.max(...gr.wind.filter((x) => x !== null)).toFixed(1)} m/s`, "is the average wind in the windiest cell of the lower 48, 100 meters up. Hold on to your hat."],
  "/industry": [`${T(more.ind.fuel.natural_gas.at(-1))} TBtu`, "of natural gas went to American industry in 2025, more than any other fuel."],
  "/ai-energy": [`${(ai[2] / 1e6).toFixed(1)} million MWh`, "is what Microsoft says it used in a year, offices included."],
  "/states": [`${tx[1].toFixed(0)}%`, `of the power made in Texas in 2025 came from gas, and ${tx[4].toFixed(0)}% from wind.`],
};
all.tour = all.tour.map(({ href, title, seconds, line }) => ({ href, title, seconds, line, ...(facts[href] ? { fig: facts[href][0], says: facts[href][1] } : {}) }));
fs.writeFileSync(f, JSON.stringify(all)); console.log("figures", all.tour.filter((t) => t.fig).length, "of", all.tour.length);
for (const t of all.tour) console.log(" ", t.title, "|", t.fig ?? "-", "|", t.says ?? t.line.slice(0, 60));
