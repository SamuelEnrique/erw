// Session 44: problem sets v0 (education). Every answer is computed here, on the server, from warehouse tables (Supabase
// live set) and the bill rules, never typed: each number carries a check key that scripts/check-values.mjs recomputes.
// Derived answers use calc|<op>|<A>|<B>, where A and B are check keys with "~" for "|" (op: ratio, diff, pct).
import bills from "@/data/bill_rules.json";
import { billCA, billTX, defaultsCA, defaultsTX } from "@/lib/bill";
import { series, type SeriesRow } from "@/lib/data";
import severance from "@/data/severance_rules.json";
import { BATTERY, FLEET, fullCycle } from "@/lib/battery";
import { compute, creditPct, type Rules } from "@/lib/severance";
import { MMBTU_PER_MCF, perMcf, perMcfWords } from "@/lib/leaseprices";   // chain 1010, TAX-13
import fs from "node:fs";
import path from "node:path";
import netJson from "@/data/grid_network.json";
import type { Snapshot as NetSnapshot } from "@/app/network/Network";
import { fetchHourly, netExports, pickSnapshot, tiesAt, topExporter } from "@/lib/network";
import { EVENTS, ISO_NAMES, inputsKey, inputsOf, months, stat, stress, summary, type Inputs, type Snapshot as MerchantSnapshot } from "@/lib/merchant";
import { dayKey, KNOW_YOUR_GRID, newestCommonFullDay } from "@/lib/gridday";
import { GUIDE, addGuide, inOrder } from "@/lib/problemkit";
import { uriAfterShedWords, uriOrderWords } from "@/lib/uristorm";   // chain 1010, TEA-04
import { august2020Words } from "@/lib/caisoaugust";
import { dayCount, latestCommonDays, latestDays, latestRun } from "@/lib/problemdays";   // chain 1010, TEA-01
import { readPageFile } from "@/lib/pagefile";   // chain 1010, TEA-24
// session 8901 (chain 507, part C): the four sets of the whole country, each in its own module, every figure a pf| key into
// a committed page file (lib/pagefile.ts); registered after the five below (SETS, problemSet, and the guide)
import * as TRADE from "@/lib/problemsets/who-trades-with-whom";
import * as STORM from "@/lib/problemsets/storm-across-the-country";
import * as GROUND from "@/lib/problemsets/under-the-ground-and-in-the-wind";
import * as WHERE from "@/lib/problemsets/where-energy-goes";
// session 8905 (chain 590, part C): the fifth set of the whole country, an authority's own facts
import * as AUTH from "@/lib/problemsets/your-own-balancing-authority";
// session 10404 (chain 720, part E): the ERW forecast's report card, a waiting set until 30 November 2026
import * as REPORT from "@/lib/problemsets/a-forecasts-report-card";
// session 10412 (chain 720, part E): a waiting set, a producer's filed figures beside the price of its fuel
import * as PRODUCER from "@/lib/problemsets/a-producer-beside-the-price-of-oil";

export type V = { v: number; k: string; u?: string };
export type Part = string | V;
export type Question = {
  id: string; q: string; tables: string[]; answer: Part[]; steps: Part[][]; why: string;
  // session 3650: the one-line computation that gives the answer, from the same keyed figures
  line: Part[];
  // session 369: the day the figures belong to, written beside the question with its check key (lib/gridday.ts)
  day?: { d: string; k: string; note: string };
};
export type ProblemSet = { slug: string; title: string; line: string; teacher: string; pages: { href: string; label: string }[]; questions: Question[];
  // session 3650: a worked example before the five, its answer open, by the method of the easiest (lib/problemkit.ts, GUIDE)
  example: Question | null };
type Built = { example: Question | null; questions: Question[] };

const DAY = 86_400_000;
const iso = (t: number) => new Date(t).toISOString().replace(/\.\d{3}Z$/, "Z");
const tildes = (k: string) => k.replaceAll("|", "~");
const calc = (op: "ratio" | "diff" | "pct", a: V, b: V, u?: string): V => {
  const v = op === "ratio" ? a.v / b.v : op === "diff" ? a.v - b.v : (a.v / b.v) * 100;
  return { v, k: `calc|${op}|${tildes(a.k)}|${tildes(b.k)}`, u };
};
const row = (t: string, r: SeriesRow, u?: string, event?: string): V =>
  ({ v: r.value, k: `series|${t}|${r.entity}|${r.variable}|${r.ts_utc}${event ? `|${event}` : ""}`, u: u ?? r.unit });
const pick = (rows: SeriesRow[], how: "max" | "min") => rows.reduce((a, b) => (how === "max" ? (b.value > a.value ? b : a) : (b.value < a.value ? b : a)));
const day = (ts: string) => ts.slice(0, 10);
// row D-A3 (4 December 2026): the hours of a hub's load-weighted price, by day of its month: rt_load_hours, the hours with
// a price and demand (rt_hours counts every price hour, behind the simple mean); in a table built before, rt_hours
const loadHours = (rows: SeriesRow[], e: string) => {
  const of = (v: string) => rows.filter((r) => r.entity === e && r.variable === v);
  const out = new Map(of("rt_hours").map((r) => [day(r.ts_utc), r]));
  for (const r of of("rt_load_hours")) out.set(day(r.ts_utc), r);
  return out;
};
// session 288: the months of a hub in cost_of_power_monthly whose every hour is held (rt_load_hours equals hours_in_month),
// oldest first, and the latest month of a monthly table that is one of them
const fullMonths = (rows: SeriesRow[], e: string) => {
  const hours = new Map([...loadHours(rows, e)].map(([k, r]) => [k, r.value]));
  return rows.filter((r) => r.entity === e && r.variable === "hours_in_month" && hours.get(day(r.ts_utc)) === r.value).map((r) => r.ts_utc).sort();
};
const latestFull = (rows: SeriesRow[], full: string[]) => {
  const whole = new Set(full.map(day));
  return [...new Set(rows.map((r) => r.ts_utc))].filter((t) => whole.has(day(t))).sort().at(-1)!;
};
// session 288 (ruling 4): each hub of cost_of_power_monthly by its grid and its own name
const HUBS: Record<string, string> = {
  "caiso:TH_NP15_GEN-APND": "CAISO NP15", "caiso:TH_SP15_GEN-APND": "CAISO SP15", "ercot:HB_HUBAVG": "ERCOT hub average",
  "isone:.H.INTERNAL_HUB": "ISO-NE internal hub", "miso:INDIANA.HUB": "MISO Indiana hub", "nyiso:N.Y.C.": "NYISO New York City",
  "spp:SPPNORTH_HUB": "SPP North hub",
  "ercot:LZ_HOUSTON": "ERCOT Houston load zone", "ercot:LZ_NORTH": "ERCOT North load zone",   // session 30031: in the table since session 7052
};
const hubName = (e: string) => HUBS[e] ?? e;
const NEAR_FULL = 0.95;  // set B question 2: the share of a month's hours every hub must hold

/** The UTC instant of a local midnight (America/Chicago is UTC-5 or UTC-6). */
function localMidnight(d: string, tz: string): number {
  const fmt = new Intl.DateTimeFormat("en-CA", { timeZone: tz, year: "numeric", month: "2-digit", day: "2-digit" });
  for (const h of [4, 5, 6, 7, 8]) {
    const t = Date.parse(`${d}T${String(h).padStart(2, "0")}:00:00Z`);
    if (fmt.format(new Date(t)) === d && fmt.format(new Date(t - 60_000)) !== d) return t;
  }
  throw new Error(`no local midnight for ${d}`);
}

// ---------------------------------------------------------------- set A: know your grid (ERCOT, with SPP and CAISO)
async function setA(): Promise<Built> {
  const D = "eia930_all_demand", G = "eia930_all_generation", S = "storage_daily_cycle", C = "carbon_intensity_daily";
  // chain 1010 (TEA-02): questions 1 and 2 and the worked example ask of ERCOT and SPP (SP). Both run on Central time, so
  // a UTC day cuts both at the same local hour; California is two hours behind, and a UTC day ends in the middle of
  // its evening peak. Questions 3 and 4 still set ERCOT beside CAISO (CA).
  const E = "eia930:ERCO", CA = "eia930:CISO", SP = KNOW_YOUR_GRID.entities[1];
  const since = iso(Date.now() - 6 * DAY);
  const dem = await series(D, { variable: "demand_mw", entities: [E, SP], since });
  // session 369: questions 1 and 2 are asked of the newest UTC day both tables hold in full (every hour, both grids,
  // each variable asked), by lib/gridday.ts, which check-values.mjs runs too. Until then the day was the demand table's
  // alone; the generation table ends a day earlier, so from 19 October 2026 question 2 summed no rows and wrote 0.
  const [GV, GG] = KNOW_YOUR_GRID.tables[1].variables;
  const gen = [...await series(G, { variable: GV, entities: [E, SP], since }), ...await series(G, { variable: GG, entities: [E, SP], since })];
  const d0 = newestCommonFullDay([{ table: D, variables: ["demand_mw"], rows: dem }, { table: G, variables: [GV, GG], rows: gen }], KNOW_YOUR_GRID.entities);
  if (!d0) throw new Error(`no UTC day since ${since} is held in full in both ${D} and ${G} for ERCOT and SPP`);
  const dayNote: Question["day"] = { d: d0, k: dayKey("know-your-grid", d0), note: `the newest UTC day both ${D} and ${G} hold in full (24 hours, both grids)` };
  const s0 = `${d0}T00:00:00Z`, s1 = iso(Date.parse(s0) + DAY);
  const peak = (e: string): V => ({ v: Math.max(...dem.filter((r) => r.entity === e && day(r.ts_utc) === d0).map((r) => r.value)), k: `series_max|${D}|demand_mw|${s0}|${s1}|${e}`, u: "MW" });
  const pE = peak(E), pC = peak(SP);
  const q1: Question = {
    id: "a1", tables: [D], day: dayNote,
    q: `On ${d0} (UTC), the latest day both grids' demand and generation are held in full, what was the highest hour of demand in ERCOT and in SPP? ERCOT's peak was how many times SPP's?`,
    answer: [`${d0}: ERCOT `, pE, `, SPP `, pC, `; ERCOT's peak was `, calc("ratio", pE, pC, "times"), ` SPP's.`],
    line: [pE, " / ", pC, " = ", calc("ratio", pE, pC, "times")],
    steps: [[`Take the 24 hourly demand values of ${d0} (UTC) for each grid (entity eia930:ERCO and ${SP}, variable demand_mw). Both operators run on Central time, so the UTC day cuts both grids at the same local hour.`],
      ["The highest ERCOT hour is ", pE, "; the highest SPP hour is ", pC, "."], ["Divide: ", pE, " / ", pC, " = ", calc("ratio", pE, pC, "times"), "."]],
    why: "Peak demand, not average demand, sets how much generation and wire a grid has to build.",
  };
  // session 46: compared parsed; Supabase's "+00:00" sorts before "Z", so a row at s1 itself passed the text test
  const sum = (e: string, v: string): V => ({ v: gen.filter((r) => r.entity === e && r.variable === v && Date.parse(r.ts_utc) >= Date.parse(s0) && Date.parse(r.ts_utc) < Date.parse(s1)).reduce((a, r) => a + r.value, 0), k: `series_sum|${G}|${v}|${s0}|${s1}|${e}`, u: "MWh" });
  const gE = sum(E, "net_generation_natural_gas_mw"), tE = sum(E, "net_generation_mw"), gC = sum(SP, "net_generation_natural_gas_mw"), tC = sum(SP, "net_generation_mw");
  const q2: Question = {
    id: "a2", tables: [G], day: dayNote,
    q: `On the same day, ${d0} (UTC), what share of ERCOT's and of SPP's net generation came from natural gas?`,
    answer: [`${d0}: ERCOT `, calc("pct", gE, tE, "%"), ", SPP ", calc("pct", gC, tC, "%"), "."],
    line: ["ERCOT ", gE, " / ", tE, " x 100 = ", calc("pct", gE, tE, "%"), "; SPP ", gC, " / ", tC, " x 100 = ", calc("pct", gC, tC, "%")],
    steps: [[`Add the 24 hourly values of net_generation_natural_gas_mw and of net_generation_mw for ${d0} (UTC).`],
      ["ERCOT: ", gE, " from gas of ", tE, " in all: ", calc("pct", gE, tE, "%"), "."], ["SPP: ", gC, " from gas of ", tC, " in all: ", calc("pct", gC, tC, "%"), "."]],
    // chain 1010, TEA-07: the price half was untrue (the last plant needed in an hour sets the price, whatever makes most of the power)
    why: "The fuel that makes most of the power sets much of a grid's emissions. The price is another matter: the last plant needed in each hour sets it.",
  };
  // session 4051: 45 days, not 10: "the latest day both are held" must survive a gap in either grid. The live set lacked
  // 5 to 8 November 2026 of EIA-930, and at midnight on 14 November the 10-day window lost 4 November, the last day both
  // grids held, so the find gave undefined and every build of the page printed an error
  // chain 1010 (TEA-01): 75 days, so that thirty days both grids hold are found when a table has a gap
  const LOOK = 75 * DAY;
  const st = await series(S, { entities: [E, "caiso:ISO"], variable: "mwh_discharged", since: iso(Date.now() - LOOK) });
  // chain 1010 (TEA-01): question 3 adds the thirty latest days both grids hold and names the first and the last
  // (lib/problemdays.ts). Until then it compared one day with one day, "the latest day both are held", and one day of
  // batteries is an odd day as often as not. Each sum is over one unbroken range, as the check adds it again.
  const daysOf = (e: string) => st.filter((r) => r.entity === e).map((r) => day(r.ts_utc));
  const d30 = latestCommonDays(daysOf(E), daysOf("caiso:ISO"));
  if (!d30.length) throw new Error(`no day since ${iso(Date.now() - LOOK)} holds mwh_discharged for both ERCOT and CAISO in ${S}`);
  const b0 = `${d30[0]}T00:00:00Z`, b1 = iso(Date.parse(`${d30.at(-1)}T00:00:00Z`) + DAY), n30 = dayCount(d30.length);
  const discharged = (e: string, from: string, to: string): V => ({ v: st.filter((r) => r.entity === e && Date.parse(r.ts_utc) >= Date.parse(from) && Date.parse(r.ts_utc) < Date.parse(to)).reduce((a, r) => a + r.value, 0), k: `series_sum|${S}|mwh_discharged|${from}|${to}|${e}`, u: "MWh" });
  const bE = discharged(E, b0, b1), bC = discharged("caiso:ISO", b0, b1);
  const q3: Question = {
    id: "a3", tables: [S],
    q: `Over the ${n30} latest days both are held (${d30[0]} to ${d30.at(-1)}), how many MWh did batteries discharge in ERCOT and in CAISO? CAISO's discharge was how many times ERCOT's?`,
    answer: [`${d30[0]} to ${d30.at(-1)}: ERCOT `, bE, ", CAISO ", bC, "; CAISO's was ", calc("ratio", bC, bE, "times"), " ERCOT's."],
    line: [bC, " / ", bE, " = ", calc("ratio", bC, bE, "times")],
    steps: [[`Add mwh_discharged over the ${n30} days from ${d30[0]} to ${d30.at(-1)} (each grid's local days): ERCOT (eia930:ERCO, EIA-930) `, bE, ", CAISO (caiso:ISO, CAISO's own data) ", bC, "."],
      ["Divide: ", bC, " / ", bE, " = ", calc("ratio", bC, bE, "times"), "."]],
    why: "Batteries move solar power from midday into the evening peak; how much they discharge shows how far that shift has gone. One day is an odd day as often as not, so the days are added.",
  };
  const ci = await series(C, { entities: [E, CA], variable: "intensity_generation", since: iso(Date.now() - LOOK) });
  const cd = [...new Set(ci.map((r) => day(r.ts_utc)))].sort().reverse().find((d) => ci.some((r) => r.entity === E && day(r.ts_utc) === d) && ci.some((r) => r.entity === CA && day(r.ts_utc) === d))!;
  const iE = row(C, ci.find((r) => r.entity === E && day(r.ts_utc) === cd)!, "kg CO2/MWh"), iC = row(C, ci.find((r) => r.entity === CA && day(r.ts_utc) === cd)!, "kg CO2/MWh");
  const q4: Question = {
    id: "a4", tables: [C],
    q: "On the latest day both are held, what was the carbon intensity of generation in ERCOT and in CAISO, and how much higher was ERCOT's?",
    answer: [`${cd}: ERCOT `, iE, ", CAISO ", iC, "; ERCOT's is higher by ", calc("diff", iE, iC, "kg CO2/MWh"), "."],
    line: [iE, " - ", iC, " = ", calc("diff", iE, iC, "kg CO2/MWh")],
    steps: [["Read intensity_generation for each grid: the day's CO2 from generation over its net generation."], ["Subtract: ", iE, " - ", iC, " = ", calc("diff", iE, iC, "kg CO2/MWh"), "."]],
    why: "The same kilowatt-hour carries very different emissions depending on where and when it is made.",
  };
  // Session 149: question 5 is asked of the newest day the batteries' table holds for ERCOT whose Central-time day of
  // hourly demand is held whole (every hour from one local midnight to the next), as question 1 asks for 24 hours.
  // Until then it took the batteries' newest day whatever the demand table held: on 7 October 2026 the batteries' day
  // was 5 October and ERCOT's demand ended on 4 October at 23:00 UTC, so the page added no rows, wrote the sum as 0
  // and the share as infinity. A sum over hours that are not held is not a number: with no such day the answer says so.
  const TZ = "America/Chicago";
  const eDays = [...new Set(st.filter((r) => r.entity === E).map((r) => day(r.ts_utc)))].sort().reverse();
  // chain 1010 (TEA-01): the hourly demand is read for the 45 newest battery days at most, as it was before LOOK grew
  const dem5 = eDays.length ? await series(D, { entity: E, variable: "demand_mw", since: iso(localMidnight(eDays[Math.min(eDays.length, 45) - 1], TZ)) }) : [];
  const localDay = (d: string) => {
    const a = localMidnight(d, TZ), b = localMidnight(day(iso(a + 30 * 3_600_000)), TZ);
    const rows = dem5.filter((r) => Date.parse(r.ts_utc) >= a && Date.parse(r.ts_utc) < b);
    return { a, b, rows, whole: new Set(rows.map((r) => Date.parse(r.ts_utc))).size === (b - a) / 3_600_000 };
  };
  // chain 1010 (TEA-01): not one day but the latest run of up to thirty days in a row, each held by the batteries'
  // table and whole in demand (lib/problemdays.ts latestRun): the discharge of the run over the demand of the run
  const r5 = latestRun(eDays.filter((d) => localDay(d).whole));
  // the answer's parts: the figures of the days when there are any, else the words that say none is held
  let asked = "on a day (Central time)", a5: Part[] = ["Not held yet: no day of the batteries' table has every hour of ERCOT's demand in the live set."];
  let s5: Part[][] = [["The batteries' table holds a day; the hourly demand of that day is not all held yet, so no sum is written."]];
  let l5: Part[] = ["No sum: the day's hours are not all held."];
  if (r5.length) {
    const first = r5[0], last = r5.at(-1)!, n5 = dayCount(r5.length);
    const m0 = localDay(first).a, m1 = localDay(last).b;
    const b5 = discharged(E, `${first}T00:00:00Z`, iso(Date.parse(`${last}T00:00:00Z`) + DAY));
    const dd: V = { v: dem5.filter((r) => Date.parse(r.ts_utc) >= m0 && Date.parse(r.ts_utc) < m1).reduce((a, r) => a + r.value, 0), k: `series_sum|${D}|demand_mw|${iso(m0)}|${iso(m1)}|${E}`, u: "MWh" };
    asked = r5.length === 1 ? `on ${first} (Central time)` : `over the ${n5} latest days in a row that are held whole (${first} to ${last}, Central time)`;
    a5 = [calc("pct", b5, dd, "%"), r5.length === 1 ? " of the day's demand." : " of those days' demand."];
    l5 = [b5, " / ", dd, " x 100 = ", calc("pct", b5, dd, "%")];
    s5 = [[r5.length === 1 ? "ERCOT's batteries discharged " : `Add ERCOT's daily mwh_discharged from ${first} to ${last}: `, b5, r5.length === 1 ? " on that local day." : "."],
      [`Add ERCOT's hourly demand_mw from ${iso(m0)} to ${iso(m1)} (${r5.length === 1 ? "the Central-time day" : "those Central-time days"} in UTC): `, dd, "."], ["Divide: ", b5, " / ", dd, " x 100 = ", calc("pct", b5, dd, "%"), "."]];
  }
  const q5: Question = {
    id: "a5", tables: [S, D],
    q: `What share of ERCOT's demand ${asked} did its batteries' discharge equal?`,
    answer: a5,
    line: l5,
    steps: s5,
    why: "Battery output is growing fast, but it is still a small share of all the energy a grid uses.",
  };
  // session 3650: the worked example, question 1's method on the day before (when both grids' demand holds its 24 hours)
  const prev = day(iso(Date.parse(s0) - DAY));
  const whole = (e: string, d: string) => new Set(dem.filter((r) => r.entity === e && day(r.ts_utc) === d).map((r) => r.ts_utc)).size === 24;
  const dx = whole(E, prev) && whole(SP, prev) ? prev : d0;
  const x0 = `${dx}T00:00:00Z`, x1 = iso(Date.parse(x0) + DAY);
  const peakOn = (e: string): V => ({ v: Math.max(...dem.filter((r) => r.entity === e && day(r.ts_utc) === dx).map((r) => r.value)), k: `series_max|${D}|demand_mw|${x0}|${x1}|${e}`, u: "MW" });
  const xE = peakOn(E), xC = peakOn(SP);
  const example: Question = {
    id: "ax", tables: [D],
    q: `On ${dx} (UTC), what was the highest hour of demand in ERCOT and in SPP, and ERCOT's peak was how many times SPP's?`,
    answer: [`${dx}: ERCOT `, xE, ", SPP ", xC, "; ERCOT's peak was ", calc("ratio", xE, xC, "times"), " SPP's."],
    line: [xE, " / ", xC, " = ", calc("ratio", xE, xC, "times")],
    steps: [[`Open ${D} and keep the rows of variable demand_mw for eia930:ERCO and ${SP} from ${x0} to ${x1}: 24 hours each.`],
      ["Take the largest of each grid's 24 values: ERCOT ", xE, ", SPP ", xC, "."], ["Divide the first by the second: ", xE, " / ", xC, " = ", calc("ratio", xE, xC, "times"), "."]],
    why: "Every problem below is the same three moves: find the rows, reduce them to one figure (a maximum, a sum, a reading), then compare two figures.",
  };
  return { example, questions: [q1, q2, q3, q4, q5] };
}

// ---------------------------------------------------------------- set B: prices and your bill
async function setB(): Promise<Built> {
  const M = "cost_of_power_monthly", P = "cost_of_power_hourly_profile";
  const all = await series(M, {});
  // row D-A3: the variable the steps name, rt_load_hours once the table holds it
  const LH = all.some((r) => r.variable === "rt_load_hours") ? "rt_load_hours" : "rt_hours";
  const by = (e: string, v: string) => all.filter((r) => r.entity === e && r.variable === v);
  const E = "ercot:HB_HUBAVG";
  const hours = new Map([...loadHours(all, E)].map(([k, r]) => [k, r.value]));
  const full = by(E, "hours_in_month").filter((r) => hours.get(day(r.ts_utc)) === r.value).map((r) => r.ts_utc).sort();
  const m = full.at(-1)!;
  const lw = row(M, by(E, "rt_load_weighted").find((r) => r.ts_utc === m)!, "USD/MWh"), sm = row(M, by(E, "rt_simple_mean").find((r) => r.ts_utc === m)!, "USD/MWh");
  const q1: Question = {
    id: "b1", tables: [M],
    q: "For ERCOT's hub average in its latest complete month, what were the load-weighted and the simple average real-time prices, and what is the shape premium?",
    answer: [`${m.slice(0, 7)}: load-weighted `, lw, ", simple ", sm, ", shape premium ", calc("diff", lw, sm, "USD/MWh"), "."],
    line: [lw, " - ", sm, " = ", calc("diff", lw, sm, "USD/MWh")],
    steps: [["Load-weighted: each hour's price times ERCOT's demand that hour, over the month's demand: ", lw, "."], ["Simple: the plain mean of the same hours: ", sm, "."], ["Shape premium = load-weighted - simple = ", calc("diff", lw, sm, "USD/MWh"), "."]],
    why: "A grid's load uses power most when it is dear, so its average cost per MWh is above the simple average price.",
  };
  // Session 288 (Samuel's rulings 4 and 5a of 14 October 2026): every hub the table holds, named and counted (two are
  // CAISO's, NP15 and SP15), in the latest month every one of them holds (near) in full. No month is whole at all seven
  // (ISO-NE's internal hub misses hours in most months: 720 of 744 in August 2026, 576 of 720 in September), so the
  // month is the latest in which each hub holds at least 95 percent of its hours, and the worked solution names any hub
  // that is short, with its hours. Until then the question counted six hubs, listed seven with two named
  // "CAISO", took a month that had only begun, and gave each hub a step of its own.
  // chain 1010 (TEA-08): California's hubs are left out of the ranking. EIA's demand for California counts the power
  // batteries draw to charge, most of it in the middle of the day when prices are lowest, so a price weighted by that
  // demand reads low: in November 2026 SP15's premium is -0.84 on EIA's demand and about +1.10 with the charging taken
  // out of the weights (8.7 percent of the demand of the hours CAISO's own battery output is held for).
  const pub = [...new Set(all.map((r) => r.entity))].sort();
  const california = pub.filter((e) => e.startsWith("caiso:")), ents = pub.filter((e) => !e.startsWith("caiso:"));
  const held = (e: string, t: string) => ({ h: loadHours(all, e).get(day(t)), n: by(e, "hours_in_month").find((r) => r.ts_utc === t) });
  const near = (e: string, t: string) => { const { h, n } = held(e, t); return !!h && !!n && h.value >= NEAR_FULL * n.value; };
  const common = [...new Set(by(ents[0], "hours_in_month").map((r) => r.ts_utc))].sort().filter((t) => ents.every((e) => near(e, t))).at(-1)!;
  const short = ents.filter((e) => { const { h, n } = held(e, common); return h!.value < n!.value; });
  const prem = ents.map((e) => by(e, "rt_shape_premium").find((r) => r.ts_utc === common)!);
  const top = pick(prem, "max"), low = pick(prem, "min");
  const q2: Question = {
    id: "b2", tables: [M],
    // session 7534 (chain 304): the rows a license holds (ISO-NE's, MISO's and NYISO's) never reach the page, so the count
    // is of the public rows' hubs; until then it read "The table holds 4 hubs" of a table that holds seven
    q: `The table's public rows hold ${ents.length} hubs outside California: ${ents.map(hubName).join(", ")}. In the latest month all ${ents.length} hold at least 95 percent of their hours, which had the largest shape premium, and which the smallest?`,
    answer: [`${common.slice(0, 7)}: largest ${hubName(top.entity)}, `, row(M, top, "USD/MWh"), `; smallest ${hubName(low.entity)}, `, row(M, low, "USD/MWh"), "."],
    line: [`max over the ${ents.length} hubs = `, row(M, top, "USD/MWh"), ` (${hubName(top.entity)}); min = `, row(M, low, "USD/MWh"), ` (${hubName(low.entity)})`],
    steps: [...(california.length ? [[`Leave out California's ${california.length === 1 ? "hub" : "hubs"} (${california.map(hubName).join(" and ")}). EIA's demand for California counts the power batteries draw to charge, most of it in the middle of the day when prices are lowest, so a price weighted by that demand reads low and its premium cannot be set beside the others.`] as Part[]] : []),
      [`Find the latest month in which every hub's ${LH} is at least 95 percent of its hours_in_month: ${common.slice(0, 7)}. `,
      ...(short.length ? short.flatMap((e, i) => [`${i ? "; " : ""}${hubName(e)} holds `, row(M, held(e, common).h!, ""), " of ", row(M, held(e, common).n!, "hours")] as Part[]) : ["Every hub holds every hour"]),
      short.length ? `; the other ${ents.length - short.length} hold every hour.` : "."],
      ["Read rt_shape_premium of each hub for that month: ", ...prem.flatMap((r, i) => [`${i ? "; " : ""}${hubName(r.entity)} `, row(M, r, "USD/MWh")] as Part[]), "."], ["Rank them."]],
    why: "Where the premium is large, shifting use out of peak hours saves the most.",
  };
  const w = async (s: "CA" | "TX") => {
    const ent = bills.bills[s].wholesale_entity;
    const hs = new Map([...loadHours(all, ent)].map(([k, r]) => [k, r.value]));
    const fm = by(ent, "hours_in_month").filter((r) => hs.get(day(r.ts_utc)) === r.value).map((r) => r.ts_utc).sort();
    const mm = fm.at(-1) ?? by(ent, "rt_load_weighted").map((r) => r.ts_utc).sort().at(-1)!;
    const price = by(ent, "rt_load_weighted").find((r) => r.ts_utc === mm)!;
    const b = s === "CA" ? billCA(bills, defaultsCA(bills)) : billTX(bills, defaultsTX(bills));
    const tot: V = { v: b.total, k: `bill|${s}|total`, u: "USD" };
    const wh: V = { v: (b.kwh * price.value) / 1000, k: `bill|${s}|wholesale|${price.ts_utc}`, u: "USD" };
    const sh: V = { v: (wh.v / b.total) * 100, k: `bill|${s}|share|${price.ts_utc}`, u: "%" };
    return { price: row(M, price, "USD/MWh"), tot, wh, sh, kwh: b.kwh, month: mm.slice(0, 7), partial: !fm.length, hub: hubName(ent) };
  };
  const [ca, tx] = [await w("CA"), await w("TX")];
  // session 10229 (the problems audit, finding 1): the question names the price its key uses, the kWh it is applied to
  // and the bill it is set against. Until then it asked "how many dollars are wholesale energy" and left the student to
  // guess the hub, the weighting and the month: at the month's simple mean PG&E's answer is 26.55 USD, not 26.91.
  const billQ = (id: string, s: "CA" | "TX", x: Awaited<ReturnType<typeof w>>, who: string): Question => ({
    id, tables: [M],
    q: `On the default ${who} bill of /learn/bill (${x.kwh} kWh; taxes and local fees are not on it), how many dollars are wholesale energy, and what share of the bill is that? Value the kWh on the meter, with no losses added, at the load-weighted real-time price of the ${x.hub} in ${x.partial ? "the latest month held" : "the latest complete month"}, ${x.month}.`,
    answer: [x.wh, " of ", x.tot, ": ", x.sh, "."],
    line: [`${x.kwh} kWh x `, x.price, " / 1,000 = ", x.wh, "; ", x.wh, " / ", x.tot, " x 100 = ", x.sh],
    steps: [[`The bill: `, x.tot, ` (the tariff lines on /learn/bill).`], [`Wholesale: ${x.kwh} kWh x `, x.price, ` / 1,000 (${x.month}${x.partial ? ", a partial month" : ""}) = `, x.wh, "."], ["Share: ", x.wh, " / ", x.tot, " x 100 = ", x.sh, "."]],
    // session 10229 (the problems audit, finding 2): until then "Most of a home's bill pays for wires, programs and fixed
    // charges, not the power itself", which the default Oncor bill contradicts: its retailer's energy charge, the power
    // as the home buys it, is more than half the bill. What is small is the wholesale energy inside it.
    why: "The wholesale energy is the smaller part of a home's bill. The rest pays for the wires, programs and fixed charges, and for what the power costs the utility or the retailer above the wholesale price (its contracts and hedges, the grid's reserves, the energy lost on the wires, its margin): in Texas the retailer's energy charge alone is more than half the default bill. How much differs by state.",
  });
  const q3 = billQ("b3", "CA", ca, "PG&E (California)");
  const q4 = billQ("b4", "TX", tx, "Oncor (Texas)");
  // session 288 (ruling 5a): the latest complete month, as question 1 takes; until then the latest month, often partial
  const prof = await series(P, { entity: E });
  const pm = latestFull(prof, full);
  const cells = prof.filter((r) => r.ts_utc === pm && r.variable.startsWith("rt_mean_h"));
  const lo = pick(cells, "min"), hi = pick(cells, "max");
  const q5: Question = {
    id: "b5", tables: [P, M],
    q: "In the latest complete month of ERCOT's hour-of-day profile, which hour was cheapest and which dearest on average, and how far apart were they?",
    answer: [`${pm.slice(0, 7)}: cheapest ${lo.variable.slice(-2)}:00, `, row(P, lo, "USD/MWh"), `; dearest ${hi.variable.slice(-2)}:00, `, row(P, hi, "USD/MWh"), "; spread ", calc("diff", row(P, hi, "USD/MWh"), row(P, lo, "USD/MWh"), "USD/MWh"), "."],
    line: [row(P, hi, "USD/MWh"), " - ", row(P, lo, "USD/MWh"), " = ", calc("diff", row(P, hi, "USD/MWh"), row(P, lo, "USD/MWh"), "USD/MWh")],
    steps: [[`The latest month every hour of which is held (cost_of_power_monthly: ${LH} equals hours_in_month): ${pm.slice(0, 7)}. Read the 24 values rt_mean_h00 to rt_mean_h23 for that month (Central time).`], ["The lowest is ", row(P, lo, "USD/MWh"), `, at ${lo.variable.slice(-2)}:00; the highest `, row(P, hi, "USD/MWh"), `, at ${hi.variable.slice(-2)}:00.`], ["Spread = ", row(P, hi, "USD/MWh"), " - ", row(P, lo, "USD/MWh"), " = ", calc("diff", row(P, hi, "USD/MWh"), row(P, lo, "USD/MWh"), "USD/MWh"), "."]],
    why: "The daily price swing is what a battery, or a flexible load, earns by moving use.",
  };
  // session 3650: the worked example, question 1's method on the complete month before (the same month when only one is whole)
  const mx = full.at(-2) ?? m;
  const xl = by(E, "rt_load_weighted").find((r) => r.ts_utc === mx), xs = by(E, "rt_simple_mean").find((r) => r.ts_utc === mx);
  const example: Question | null = xl && xs ? (() => {
    const L = row(M, xl, "USD/MWh"), S = row(M, xs, "USD/MWh");
    return {
      id: "bx", tables: [M],
      q: `For ERCOT's hub average in ${mx.slice(0, 7)}, what were the load-weighted and the simple average real-time prices, and what is the shape premium?`,
      answer: [`${mx.slice(0, 7)}: load-weighted `, L, ", simple ", S, ", shape premium ", calc("diff", L, S, "USD/MWh"), "."],
      line: [L, " - ", S, " = ", calc("diff", L, S, "USD/MWh")],
      steps: [[`Open ${M} and keep the rows of entity ${E} for ${mx.slice(0, 7)}; check that ${LH} equals hours_in_month (every hour held).`],
        ["Read rt_load_weighted, ", L, ", and rt_simple_mean, ", S, "."], ["Subtract: ", L, " - ", S, " = ", calc("diff", L, S, "USD/MWh"), "."]],
      why: "The premium is what the grid's own load paid above the plain average price, because it used most power in the dear hours.",
    };
  })() : null;
  return { example, questions: [q1, q2, q3, q4, q5] };
}

// ---------------------------------------------------------------- set C: when the grid broke
async function setC(): Promise<Built> {
  const T = "event_window_daily";
  const ev = async (event: string, entity: string, variable: string) => series(T, { event, entity, variable });
  const r = (x: SeriesRow, event: string, u: string) => row(T, x, u, event);
  const uri = await ev("uri_2021", "ercot:HB_HUBAVG", "rt_max");
  const u21 = pick(uri.filter((x) => x.ts_utc.startsWith("2021")), "max"), ubase = pick(uri.filter((x) => !x.ts_utc.startsWith("2021")), "max");
  const U = r(u21, "uri_2021", "USD/MWh"), UB = r(ubase, "uri_2021", "USD/MWh");
  const q1: Question = {
    id: "c1", tables: [T],
    q: "Winter Storm Uri (ERCOT, February 2021): the highest 15-minute real-time price during the storm window was how many times the highest on the same days of 2019 and 2020?",
    answer: [`${day(u21.ts_utc)}: `, U, ", against ", UB, ` (${day(ubase.ts_utc)}): `, calc("ratio", U, UB, "times"), "."],
    line: [U, " / ", UB, " = ", calc("ratio", U, UB, "times")],
    steps: [["Read rt_max (event uri_2021, ercot:HB_HUBAVG) for every day; the highest in 2021 is ", U, "."], ["The highest on the 2019 and 2020 days is ", UB, "."], ["Divide: ", calc("ratio", U, UB, "times"), "."]],
    // chain 1010, TEA-04: why the price stood at the cap, from the hub's own hours (lib/uristorm.ts)
    why: `Scarcity pricing lets the price rise to the cap when supply fails, which is the market's signal and the customer's risk. ${uriOrderWords()}`,
  };
  const cai = await ev("caiso_heat_2020", "eia930:CISO", "demand_max_pct_vs_baseline");
  const chi = pick(cai, "max"), c14 = cai.find((x) => day(x.ts_utc) === "2020-08-14")!;
  const CH = r(chi, "caiso_heat_2020", "%"), C14 = r(c14, "caiso_heat_2020", "%");
  // chain 1010 (TEA-03): the two days' highest hours in MW, printed in the steps beside the percentages
  const cmw = await ev("caiso_heat_2020", "eia930:CISO", "demand_max_mw");
  const mwOn = (ts: string) => cmw.find((x) => x.ts_utc === ts);
  const MH = mwOn(chi.ts_utc), M14 = mwOn(c14.ts_utc);
  const peaks: Part[][] = MH && M14 ? [[`The highest hour of ${day(c14.ts_utc)} was `, r(M14, "caiso_heat_2020", "MW"), ` and of ${day(chi.ts_utc)} `, r(MH, "caiso_heat_2020", "MW"), " (demand_max_mw)."]] : [];
  const q2: Question = {
    id: "c2", tables: [T],
    q: "CAISO, August 2020: on which day was the peak hour furthest above the same weekdays of earlier years, and by how many percentage points did it exceed 2020-08-14, the first day of rotating outages?",
    answer: [`${day(chi.ts_utc)}, `, CH, "; ", calc("diff", CH, C14, "percentage points"), " above 2020-08-14 (", C14, ")."],
    line: [CH, " - ", C14, " = ", calc("diff", CH, C14, "percentage points")],
    steps: [["Read demand_max_pct_vs_baseline (event caiso_heat_2020) for each day and find the highest: ", CH, "."], ["2020-08-14: ", C14, "."], ["Subtract: ", calc("diff", CH, C14, "percentage points"), "."], ...peaks],
    // chain 1010, TEA-03: "The outages came before demand peaked: supply fell short, not demand alone." said less than
    // the hours do: the first outage day had the higher demand less wind and solar (lib/caisoaugust.ts)
    why: august2020Words(),
  };
  const pj = await ev("elliott_2022", "eia930:PJM", "demand_max_mw");
  const ptop = pick(pj.filter((x) => x.ts_utc >= "2022-12-19"), "max");
  const ppct = (await ev("elliott_2022", "eia930:PJM", "demand_max_pct_vs_baseline")).find((x) => x.ts_utc === ptop.ts_utc)!;
  // chain 1010 (TEA-14): the baseline days of the peak day are named. An event's baseline is the same weekday 364 and 728
  // days earlier (warehouse/derived/event_window.py; baseline_offsets_days in the event's page file), which for a peak two
  // days before Christmas falls on Christmas Eve and Christmas Day. The days are worked out from the peak day, not typed
  const backDay = (d: string, n: number) => new Date(Date.parse(`${d}T00:00:00Z`) - n * 86_400_000).toISOString().slice(0, 10);
  const MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  const dateWords = (d: string) => `${Number(d.slice(8, 10))} ${MONTH[Number(d.slice(5, 7)) - 1]} ${d.slice(0, 4)}`;
  const pBase = [364, 728].map((n) => backDay(day(ptop.ts_utc), n));
  const pShut = pBase.every((d) => d.slice(5) === "12-24" || d.slice(5) === "12-25");
  const q3: Question = {
    id: "c3", tables: [T],
    q: "Winter Storm Elliott (December 2022): what was PJM's highest hour of demand served in the window, on which day, and how far above the same weekdays of 2021 and 2020 was that day's peak?",
    answer: [`${day(ptop.ts_utc)}: `, r(ptop, "elliott_2022", "MW"), ", ", r(ppct, "elliott_2022", "%"), " above the baseline."],
    line: ["max of demand_max_mw from 2022-12-19 = ", r(ptop, "elliott_2022", "MW"), `, on ${day(ptop.ts_utc)}; that day's demand_max_pct_vs_baseline = `, r(ppct, "elliott_2022", "%")],
    steps: [["Read demand_max_mw (event elliott_2022, eia930:PJM) from 2022-12-19 on and find the highest: ", r(ptop, "elliott_2022", "MW"), "."], ["Read demand_max_pct_vs_baseline for that day: ", r(ppct, "elliott_2022", "%"), "."],
      [`The baseline of ${day(ptop.ts_utc)} is the same weekday 364 and 728 days earlier: ${pBase[0]} and ${pBase[1]}.`]],
    why: `Winter peaks can rival summer ones when a cold snap meets electric heating and failing plants. The two baseline days are ${dateWords(pBase[0])} and ${dateWords(pBase[1])}${pShut ? ", when offices and factories were shut" : ""}.`,
  };
  const e23 = await ev("ercot_heat_2023", "ercot:HB_HUBAVG", "rt_max");
  const etop = pick(e23.filter((x) => x.ts_utc >= "2023-08-01"), "max");
  const edem = pick((await ev("ercot_heat_2023", "eia930:ERCO", "demand_max_mw")).filter((x) => x.ts_utc >= "2023-08-01"), "max");
  const q4: Question = {
    id: "c4", tables: [T],
    q: "ERCOT, summer 2023: on which day was the highest 15-minute real-time price, and on which day the highest hour of demand? Were they the same day?",
    answer: [`Highest price ${day(etop.ts_utc)}, `, r(etop, "ercot_heat_2023", "USD/MWh"), `; highest demand ${day(edem.ts_utc)}, `, r(edem, "ercot_heat_2023", "MW"), day(etop.ts_utc) === day(edem.ts_utc) ? ": the same day." : ": different days."],
    line: ["max of rt_max = ", r(etop, "ercot_heat_2023", "USD/MWh"), ` on ${day(etop.ts_utc)}; max of demand_max_mw = `, r(edem, "ercot_heat_2023", "MW"), ` on ${day(edem.ts_utc)}`],
    steps: [["Read rt_max (event ercot_heat_2023) and find the highest: ", r(etop, "ercot_heat_2023", "USD/MWh"), "."], ["Read demand_max_mw and find the highest: ", r(edem, "ercot_heat_2023", "MW"), "."], ["Compare the dates."]],
    why: "Prices spike when supply is short, which is not always when demand is highest: wind and the solar ramp at sunset matter too.",
  };
  const U2: V = r(etop, "ercot_heat_2023", "USD/MWh");
  // chain 1010 (TEA-13): ERCOT's system-wide offer cap, a publisher's number typed from its sources (the links stand in
  // docs/methods/problem_sets.md, row C5): 9,000 USD per MWh in February 2021, 5,000 from 1 January 2022. The sentence
  // is said only while each event's highest price is at or above the cap of its day
  const CAP_2021 = 9000, CAP_2022 = 5000;
  const atCaps = U.v >= CAP_2021 && U2.v >= CAP_2022;
  const q5: Question = {
    id: "c5", tables: [T],
    q: "Compare two ERCOT events: Winter Storm Uri's highest 15-minute real-time price was how many times the summer 2023 heat's?",
    answer: [U, " (Uri) / ", U2, " (2023) = ", calc("ratio", U, U2, "times"), "."],
    line: [U, " / ", U2, " = ", calc("ratio", U, U2, "times")],
    steps: [["Uri's highest rt_max: ", U, "."], ["The 2023 heat's highest rt_max: ", U2, "."], ["Divide: ", calc("ratio", U, U2, "times"), "."],
      ["ERCOT's offer cap was 9,000 USD per MWh in February 2021 (EIA, Today in Energy, 7 May 2021) and has been 5,000 USD per MWh since 1 January 2022 (ERCOT's Independent Market Monitor, 2021 State of the Market Report, page 18). A settlement point price can pass the cap by a little."]],
    why: atCaps ? "Each reached the cap of its day: 9,000 dollars in 2021, and 5,000 since 1 January 2022. So the ratio compares two caps. Uri held prices there for days and cut power to millions."
      : "Both hit the price cap's neighborhood, but Uri held prices there for days and cut power to millions.",
  };
  // session 3650: the worked example, question 1's method on Uri's demand instead of its price (the window's highest day
  // in 2021 against the highest of the same days of 2019 and 2020), so it gives none of the five answers away
  const ud = await ev("uri_2021", "eia930:ERCO", "demand_max_mw");
  const ud21 = ud.filter((x) => x.ts_utc.startsWith("2021")), udb = ud.filter((x) => !x.ts_utc.startsWith("2021"));
  const example: Question | null = ud21.length && udb.length ? (() => {
    const hi21 = pick(ud21, "max"), hib = pick(udb, "max");
    const X = r(hi21, "uri_2021", "MW"), XB = r(hib, "uri_2021", "MW");
    return {
      id: "cx", tables: [T],
      q: "Winter Storm Uri (ERCOT, February 2021): the highest hour of demand in the storm window was how many times the highest on the same days of 2019 and 2020?",
      answer: [`${day(hi21.ts_utc)}: `, X, ", against ", XB, ` (${day(hib.ts_utc)}): `, calc("ratio", X, XB, "times"), "."],
      line: [X, " / ", XB, " = ", calc("ratio", X, XB, "times")],
      steps: [[`Open ${T} and keep the rows of event uri_2021, entity eia930:ERCO, variable demand_max_mw: each day's highest hour, in the storm window and on the same days of 2019 and 2020 (the baseline).`],
        ["The highest of the 2021 days: ", X, `, on ${day(hi21.ts_utc)}. The highest of the baseline days: `, XB, `, on ${day(hib.ts_utc)}.`],
        ["Divide: ", X, " / ", XB, " = ", calc("ratio", X, XB, "times"), "."]],
      why: "An event is a window of days set against normal days: the window's extreme and the baseline's are the two figures the problems below compare.",
    };
  })() : null;
  return { example, questions: [q1, q2, q3, q4, q5] };
}

// ---------------------------------------------------------------- set D: storage and taxes (session 46)
// The battery answers use lib/battery.ts (the game's assumed battery); the tax answers use lib/severance.ts on
// data/severance_rules.json with the month's mean of the warehouse's EIA daily spot prices, as /severance does.
const RULES = severance as unknown as Rules;
const SPOT = "eia_fuel_spot_prices";

/** The mean of an EIA daily spot series over a calendar month, with its check key. */
async function spotMean(entity: string, month: string, u: string): Promise<V> {
  const rows = (await series(SPOT, { entity, variable: "spot_price", since: `${month}-01T00:00:00Z` })).filter((r) => r.ts_utc.startsWith(month));
  return { v: rows.reduce((a, r) => a + r.value, 0) / rows.length, k: `spotmean|${entity}|${month}`, u };
}

/** A month's tax (lib/severance.ts) at the base rate, or with one option (its period the month), with its check key. */
function sev(state: string, product: string, volume: number, month: string, price: V, option = "base"): V {
  const x = { state, product, volume, price: price.v, ...(state === "LA" && product === "oil" ? { variant: "la_oil_pre2025" } : {}) };
  const o = RULES.states[state].products[product].options.find((q) => q.id === option);
  const r = compute(RULES, o ? { ...x, [o.group === "credit" ? "credit" : "option"]: { id: option, period: month } } : x);
  return { v: o ? r.withTotal : r.baseTotal, k: `sev|${state}|${product}|${volume}|${month}|${option}`, u: "USD" };
}

async function setD(): Promise<Built> {
  const S = "storage_daily_cycle", P = "cost_of_power_hourly_profile", E = "eia930:ERCO";
  // session 7534 (chain 304): 45 days, not 12, so "the seven latest days held" are seven when the table has a gap. The
  // live set lacked 4 to 8 November 2026 of ERCOT's daily cycle, and on 16 November the 12-day window held six days
  // (9 to 14 November): the question said seven and summed six. With fewer than seven held, it says how many.
  // chain 1010 (TEA-01): thirty days in 75, not seven in 45 (lib/problemdays.ts); with fewer held, it says how many.
  // last7 keeps its name: it is the days the question adds.
  const cyc = await series(S, { entity: E, since: iso(Date.now() - 75 * DAY) });
  const days = [...new Set(cyc.filter((r) => r.variable === "mwh_discharged").map((r) => day(r.ts_utc)))].sort();
  const last7 = latestDays(days);
  const howMany = dayCount(last7.length);
  const s0 = `${last7[0]}T00:00:00Z`, s1 = iso(Date.parse(`${last7.at(-1)}T00:00:00Z`) + DAY);
  // times compared parsed: Supabase writes "+00:00", which sorts before "Z" as text and would drop the first day
  const t0 = Date.parse(s0), t1 = Date.parse(s1);
  const tot = (v: string): V => ({ v: cyc.filter((r) => r.variable === v && Date.parse(r.ts_utc) >= t0 && Date.parse(r.ts_utc) < t1).reduce((a, r) => a + r.value, 0), k: `series_sum|${S}|${v}|${s0}|${s1}|${E}`, u: "MWh" });
  const out = tot("mwh_discharged"), inn = tot("mwh_charged");
  const rt: V = { v: BATTERY.roundTrip * 100, k: "battery|round_trip_pct", u: "%" };
  const q1: Question = {
    id: "d1", tables: [S],
    q: `Over the ${howMany} latest days held (${last7[0]} to ${last7.at(-1)}), how much energy did ERCOT's batteries discharge and charge, and what share of the energy in came back out? How does that compare with the game's battery?`,
    answer: ["Discharged ", out, ", charged ", inn, ": ", calc("pct", out, inn, "%"), " came back out, against ", rt, " assumed for the game's battery."],
    line: [out, " / ", inn, " x 100 = ", calc("pct", out, inn, "%")],
    steps: [[`Add ERCOT's (eia930:ERCO) daily mwh_discharged and mwh_charged over ${last7[0]} to ${last7.at(-1)} (local days).`],
      ["Energy out over energy in: ", out, " / ", inn, " x 100 = ", calc("pct", out, inn, "%"), "."],
      ["The game's battery is an assumption: ", rt, " round trip (lib/battery.ts)."]],
    why: "Every battery loses some energy in the round trip; a single day's ratio can even pass 100 percent when a charge and its discharge fall on different days, so thirty days are fairer.",
  };
  const dayRows = (d: string) => cyc.filter((r) => day(r.ts_utc) === d);
  const dL = [...days].reverse().find((d) => ["peak_charge_hour", "peak_discharge_hour"].every((v) => dayRows(d).some((r) => r.variable === v)))!;
  const hc = row(S, dayRows(dL).find((r) => r.variable === "peak_charge_hour")!, ""), hd = row(S, dayRows(dL).find((r) => r.variable === "peak_discharge_hour")!, "");
  const q2: Question = {
    id: "d2", tables: [S],
    q: `On ${dL}, at which hour (Central time) did ERCOT's batteries charge hardest, at which did they discharge hardest, and how many hours apart were they?`,
    answer: ["Charging peaked in hour ", hc, ", discharging in hour ", hd, ": ", calc("diff", hd, hc, "hours"), " apart."],
    line: [hd, " - ", hc, " = ", calc("diff", hd, hc, "hours")],
    steps: [["Read peak_charge_hour and peak_discharge_hour for that day (the hour starting, 0 to 23, local time)."], ["Subtract: ", hd, " - ", hc, " = ", calc("diff", hd, hc, "hours"), "."]],
    why: "Batteries fill when solar floods the grid at midday and empty into the evening peak, when the sun has set and demand is still high.",
  };
  // session 288 (ruling 5a): the profile's latest complete month (cost_of_power_monthly says which months are whole)
  const prof = await series(P, { entity: "ercot:HB_HUBAVG" });
  const pm = latestFull(prof, fullMonths(await series("cost_of_power_monthly", { entity: "ercot:HB_HUBAVG" }), "ercot:HB_HUBAVG"));
  const cells = prof.filter((r) => r.ts_utc === pm && r.variable.startsWith("rt_mean_h"));
  const lo = pick(cells, "min"), hi = pick(cells, "max");
  const LO = row(P, lo, "USD/MWh"), HI = row(P, hi, "USD/MWh");
  const fc = fullCycle(lo.value, hi.value);
  const key = `${P}|${lo.entity}|${pm}|${lo.variable}|${hi.variable}`;
  const cash: V = { v: fc.usd, k: `battery|cycle|${key}`, u: "USD" }, fleet: V = { v: fc.usd * FLEET, k: `battery|cycle_fleet|${key}`, u: "USD" };
  const bought: V = { v: fc.bought, k: "battery|bought_kwh", u: "kWh" }, delivered: V = { v: fc.delivered, k: "battery|delivered_kwh", u: "kWh" };
  const q3: Question = {
    id: "d3", tables: [P, "cost_of_power_monthly"],
    q: `The home battery game's battery charges once from empty at ERCOT's cheapest average hour of ${pm.slice(0, 7)} (the latest complete month) and empties at its dearest. What does that one cycle earn, and what would the game's fictional fleet of homes earn?`,
    answer: ["One cycle earns ", cash, "; the fleet ", fleet, "."],
    line: ["(", delivered, " x ", HI, " - ", bought, " x ", LO, ") / 1,000 = ", cash, "; times the fleet's homes = ", fleet],
    steps: [[`The cheapest hour of the month's profile is ${lo.variable.slice(-2)}:00, `, LO, `; the dearest ${hi.variable.slice(-2)}:00, `, HI, "."],
      ["To store 13.5 kWh at 90 percent round trip (the square root of 0.9 each way) it buys ", bought, " and delivers ", delivered, "."],
      ["Cash: (", delivered, " x ", HI, " - ", bought, " x ", LO, ") / 1,000 = ", cash, "."], ["Times the fleet's homes: ", fleet, "."]],
    // chain 1010 (TEA-11): not a battery's "whole business": a grid battery also sells reserves
    why: "The price spread between hours is what a battery earns by moving energy, and a home battery's share of it is small: what matters is scale. A grid battery also sells reserves.",
  };
  // session 4051: 400 days, not 75: the Texas gas question below needs a held month that has a certified price, and at
  // midnight on 14 November 2026 the 75-day window lost 31 August, the last such month, so the month was undefined
  const held = [...new Set((await series(SPOT, { entity: "eia:wti_cushing", variable: "spot_price", since: iso(Date.now() - 400 * DAY) })).map((r) => r.ts_utc.slice(0, 7)))].sort();
  const mo = held.at(-2)!;  // the latest complete month: a later month has begun
  const wti = await spotMean("eia:wti_cushing", mo, "USD/bbl");
  const tx = sev("TX", "oil", 1000, mo, wti), la = sev("LA", "oil", 1000, mo, wti), nm = sev("NM", "oil", 1000, mo, wti);
  // session 7534 (chain 304): New Mexico's rates as the rules file holds them, with the period they are stated for. Until
  // then the step typed "severance 3.75, emergency school 3.15 and conservation 0.24 percent" and said nothing of the
  // period: the file's rates are the Taxation and Revenue Department's of 1 April to 31 August 2026, and the question's
  // month can be later (October 2026 on 16 November).
  const nmBase = (RULES.states.NM.products.oil.base as unknown as { name: string; rate: unknown; effective?: string }[]).filter((b) => typeof b.rate === "number");
  const nmEff = nmBase[0]?.effective ?? "its period", nmEnd = / to (\d{4}-\d{2})-\d{2}/.exec(nmEff)?.[1];
  const nmWords = `${nmBase.map((b) => `${b.name.replace(/^Oil and Gas /, "").replace(/ Tax$/, "").toLowerCase()} ${Math.round((b.rate as number) * 10000) / 100}`).join(", ")} percent of value, the rates the rules file states for ${nmEff}${nmEnd && mo > nmEnd ? ` (the newest it holds; ${mo} is later)` : ""}`;
  const q4: Question = {
    id: "d4", tables: [SPOT],
    q: `A well produces 1,000 barrels of oil in ${mo}, valued at that month's WTI Cushing mean. What state production tax does it owe in Texas, in Louisiana (a well completed before July 2025, no transport deducted) and in New Mexico (no royalty, trucking or district ad valorem)?`,
    answer: ["At ", wti, ": Texas ", tx, ", Louisiana ", la, ", New Mexico ", nm, "; Louisiana's is ", calc("ratio", la, tx, "times"), " Texas's."],
    line: ["1,000 bbl x ", wti, " x each state's rate: Texas ", tx, ", Louisiana ", la, ", New Mexico ", nm, "; ", la, " / ", tx, " = ", calc("ratio", la, tx, "times")],
    steps: [[`The mean of ${mo}'s daily WTI Cushing spot prices: `, wti, "."],
      ["Texas: 4.6 percent of value, or 4.6 cents a barrel if more: ", tx, "."], ["Louisiana: 12.5 percent of value: ", la, "."],
      [`New Mexico: ${nmWords}: `, nm, "."], ["Louisiana over Texas: ", calc("ratio", la, tx, "times"), "."]],
    why: "The same barrel pays very different taxes across a state line. Each rate cites its statute or agency page on /severance.",
  };
  const lp = RULES.states.TX.products.gas.options.find((o) => o.id === "tx_lp_gas")!;
  const certMonths = lp.certified!.prices.map((p) => p.period);
  const gm = [...held].reverse().find((m) => m <= mo && certMonths.includes(m))!;
  const hh = await spotMean("eia:henry_hub", gm, "USD/MMBtu");
  const gmDays = new Date(Date.UTC(Number(gm.slice(0, 4)), Number(gm.slice(5, 7)), 0)).getUTCDate();
  const cp = creditPct(lp, { period: gm });
  const cert: V = { v: cp.price!, k: `sevcert|tx_lp_gas|${gm}`, u: "USD/Mcf (2005 dollars)" }, pct: V = { v: cp.pct, k: `sevcredit|tx_lp_gas|${gm}`, u: "%" };
  // chain 1010 (TAX-13): gas is taxed by the Mcf and Henry Hub is quoted per MMBtu. The month's mean, rounded to the cent
  // as /severance rounds it (lib/leaseprices.ts monthMeans), becomes a price per Mcf at EIA's heat content (perMcf, the
  // one constant of the calculator and the Lease tab). Until then the per-MMBtu mean was applied per Mcf.
  const hhCent = Math.round(hh.v * 100) / 100;
  const hhMcf: V = { ...hh, v: perMcf(Math.round(hh.v * 100) / 100) };
  const g0 = sev("TX", "gas", 2400, gm, hhMcf), g1 = sev("TX", "gas", 2400, gm, hhMcf, "tx_lp_gas");
  const q5: Question = {
    id: "d5", tables: [SPOT],
    // session 7534 (chain 304): the month's own days; until then "80 Mcf a day over 30 days" whatever the month (August 2026, 31 days)
    q: `A Texas gas well produced 2,400 Mcf in ${gm} (${Math.round((2400 / gmDays) * 10) / 10} Mcf a day over its ${gmDays} days), valued at that month's Henry Hub mean, turned from a price per MMBtu into a price per Mcf. What is its tax, and what does it owe with the low-producing well credit?`,
    answer: ["Tax ", g0, "; the Comptroller certified ", cert, " for the month, a ", pct, " credit, so it owes ", g1, "."],
    line: [`2,400 Mcf x $${hhMcf.v} per Mcf (`, hh, ` to the cent, x ${MMBTU_PER_MCF} MMBtu per Mcf) x Texas's gas rate = `, g0, "; less the ", pct, " credit = ", g1],
    steps: [[`The mean of ${gm}'s daily Henry Hub spot prices: `, hh, "."],
      [`Gas is taxed by the Mcf, and Henry Hub is quoted per MMBtu. The mean to the cent, $${hhCent.toFixed(2)} per MMBtu${perMcfWords(hhCent)}.`],
      ["7.5 percent of the value of 2,400 Mcf at that price: ", g0, "."],
      ["The well averages 90 Mcf a day or less, so it may claim the credit, set by the Comptroller's certified price for the month in 2005 dollars: ", cert, ", which gives ", pct, "."],
      ["With the credit: ", g1, "."]],
    why: "Low-producing wells get tax relief when prices are low, so they are not plugged for good; the test uses a certified price, not the well's own.",
  };
  // session 3650: the worked example, question 1's method on one day (the latest that holds both the discharge and the
  // charge), which shows why the question takes a week
  const dX = [...days].reverse().find((d) => ["mwh_discharged", "mwh_charged"].every((v) => dayRows(d).some((r) => r.variable === v)));
  const example: Question | null = dX ? (() => {
    const o = row(S, dayRows(dX).find((r) => r.variable === "mwh_discharged")!, "MWh"), i = row(S, dayRows(dX).find((r) => r.variable === "mwh_charged")!, "MWh");
    return {
      id: "dx", tables: [S],
      q: `On ${dX} alone, how much energy did ERCOT's batteries discharge and charge, and what share of the energy in came back out?`,
      answer: [`${dX}: discharged `, o, ", charged ", i, ": ", calc("pct", o, i, "%"), " came back out."],
      line: [o, " / ", i, " x 100 = ", calc("pct", o, i, "%")],
      steps: [[`Open ${S} and keep the rows of entity ${E} for ${dX} (a local day).`], ["Read mwh_discharged, ", o, ", and mwh_charged, ", i, "."],
        ["Energy out over energy in: ", o, " / ", i, " x 100 = ", calc("pct", o, i, "%"), ". One day's charge can be discharged the next, so a single day can read above or below the true round trip: the problem on a week below adds seven days."]],
      why: "A round trip is energy out over energy in, both in MWh: the first figure every storage question below needs.",
    };
  })() : null;
  return { example, questions: [q1, q2, q3, q4, q5] };
}

// ---------------------------------------------------------------- set E: networks and money (session 55)
const ET = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", month: "short", day: "numeric", hour: "2-digit", minute: "2-digit", hourCycle: "h23" });
const hourText = (h: string) => `${h.slice(0, 13).replace("T", " ")}:00 UTC (${ET.format(new Date(h))} Eastern)`;

async function setE(): Promise<Built> {
  // the network: the snapshot /network draws (lib/network.ts: the hourly one in Storage, else the committed one)
  const { snap: net } = pickSnapshot(await fetchHourly(), netJson as unknown as NetSnapshot);
  // Session 102: the newest hour in which ERCOT's ties are reported. EIA's newest hour can hold other balancing
  // authorities' flows and none of ERCOT's yet; the set then read the first tie of an empty list and the page failed
  // ("Cannot read properties of undefined (reading mw)", the route check of 4 October 2026). The question says which
  // hour it is, and says so when it is not the snapshot's last.
  const last = net.hours.at(-1)!;
  const H = [...net.hours].reverse().find((h) => tiesAt(net, "ERCO", h).length > 0);
  if (!H) throw new Error("the network snapshot holds no hour with a flow on ERCOT's ties");
  const hourWords = H === last ? "In the newest hour of the network snapshot" : "In the newest hour of the network snapshot in which ERCOT's ties are reported";
  const name = (id: string) => net.nodes.find((n) => n.id === id)?.name ?? id;
  const ties = tiesAt(net, "ERCO", H).sort((a, b) => Math.abs(b.mw) - Math.abs(a.mw) || a.other.localeCompare(b.other));
  const big = ties[0];
  const out = big.mw > 0;  // the direction, outside the answer: the answer's parts hold no typed number (test_session44)
  const nTies: V = { v: ties.length, k: `net|ties|ERCO|${H}`, u: "neighbors" }, maxFlow: V = { v: Math.abs(big.mw), k: `net|maxflow|ERCO|${H}`, u: "MW" };
  const q1: Question = {
    id: "e1", tables: ["eia930_all_interchange"],
    q: `${hourWords}, ${hourText(H)}, with how many neighboring balancing authorities did ERCOT exchange power, and what was the largest flow?`,
    answer: ["ERCOT exchanged power with ", nTies, "; the largest flow, ", maxFlow, ", ", out ? "out to " : "in from ", name(big.other), "."],
    line: ["count of ERCOT's ties with a flow = ", nTies, "; the largest flow in size = ", maxFlow],
    steps: [[`${H === last ? "On /network, pick ERCOT and set the slider to the last hour" : `On /network, pick ERCOT and set the slider to ${hourText(H)} (the snapshot's later hours hold no flow for ERCOT yet)`}; or read the snapshot's links that have ERCO at either end, in that hour.`],
      ["Count the neighbors with a reported flow: ", nTies, ": ", ties.map((t) => `${name(t.other)} (${t.other})`).join(", "), "."],
      ["The largest in size, whichever way it runs: ", maxFlow, ", ", out ? "ERCOT exporting" : "ERCOT importing", ". EIA's sign: positive when the reporting balancing authority exports."]],
    why: "ERCOT is almost an island: its grid is an interconnection of its own, joined to its neighbors only through a few direct-current ties (each neighbor here may be several of them), so it cannot lean on them much in an emergency.",
  };
  const top = topExporter(net, H)!;
  // chain 1010 (TEA-24): when the largest net exporter is Salt River Project, the reader is told what stands behind it.
  // The plant and its capacity are read from the area's page file (site/data/regions/authority/srp.json, the largest
  // plants EIA places in the balancing authority). Its owners are EIA's: Salt River Project holds 17.49 percent of each
  // of the three units (Form EIA-860, data year 2025, the owners' schedule), so most of the output belongs to others.
  // "About the output" is said only while the net export is within a quarter of the plant's capacity
  const paloVerde = (() => {
    try {
      const f = readPageFile("regions/authority/srp.json") as { owns?: { largest_plants?: { plant_id: string; name: string; mw: number; technology_group: string }[] } };
      return f.owns?.largest_plants?.find((p) => p.plant_id === "6008" && p.technology_group === "nuclear") ?? null;
    } catch { return null; }
  })();
  const srpWords = top.id !== "SRP" || !paloVerde ? ""
    : Math.abs(top.mw / paloVerde.mw - 1) <= 0.25
      ? ` Its exports are about the output of the ${paloVerde.name} nuclear plant, which stands in its area and belongs mostly to other utilities.`
      : ` The ${paloVerde.name} nuclear plant stands in its area and belongs mostly to other utilities.`;
  const ex = netExports(net, H);
  const second = [...ex].filter(([id]) => id !== top.id).sort((a, b) => b[1] - a[1])[0];
  const topV: V = { v: top.mw, k: `net|topexport|${H}`, u: "MW" };
  const q2: Question = {
    id: "e2", tables: ["eia930_all_interchange"],
    q: "In the same hour, which balancing authority exported the most power, net, to its neighbors?",
    answer: [`${name(top.id)} (${top.id}), a net export of `, topV, "."],
    line: ["the largest, over every balancing authority, of the sum of its tie flows = ", topV, ` (${top.id})`],
    steps: [["For each balancing authority, add the flows on all its ties in that hour, exports positive and imports negative."],
      ["The largest sum: ", `${name(top.id)} (${top.id}), `, topV, `; the next, ${name(second[0])} (${second[0]}), about ${Math.round(second[1]).toLocaleString("en-US")} MW.`],
      ["The sum covers the ties between balancing authorities in the snapshot; EIA's regions and its country totals are left out, since they repeat the same flows."]],
    why: "A net exporter has more generation than load in that hour, often cheap hydro, wind or solar, and its ties carry the surplus to where it is worth more." + srpWords,
  };
  // the money: the seller's tab (lib/merchant.ts on data/merchant_snapshot.json), at its defaults
  const M = JSON.parse(fs.readFileSync(path.join(process.cwd(), "data", "merchant_snapshot.json"), "utf8")) as MerchantSnapshot;
  const mr = (x: Inputs, what: string, u: string): V => ({ v: stat(M, x, what) as number, k: `mr|${inputsKey(x)}|${what}`, u });
  const sol = inputsOf({ iso: "ercot", asset: "solar" });
  const mo = months(M, sol).filter((r) => r.held).at(-1)!.m;
  const cap = mr(sol, `capture:${mo}`, "USD/MWh"), flat = mr(sol, `flat:${mo}`, "USD/MWh"), rate = mr(sol, `rate:${mo}`, "%");
  const q3: Question = {
    id: "e3", tables: ["merchant_revenue_monthly"],
    q: `A merchant solar plant at ERCOT's hub average (HB_HUBAVG) sells every MWh it makes at the real-time price. In ${mo}, the latest complete month held, what price did its output capture, and what is that as a share of the month's flat (time-average) price?`,
    answer: ["It captured ", cap, " against a flat price of ", flat, ": a capture rate of ", rate, "."],
    line: [cap, " / ", flat, " x 100 = ", rate],
    steps: [["Capture price: the month's revenue from its sales over the MWh it made (the Texas solar fleet's hourly shape, per MW of nameplate): ", cap, "."],
      ["Flat price: the mean of every hour's real-time price in the month: ", flat, "."], ["Capture rate: ", cap, " / ", flat, " x 100 = ", rate, "."]],
    why: "Solar makes its power when every other solar plant does, so midday prices sag and a solar MWh is worth less than the average MWh. The capture rate measures that discount.",
  };
  const bat = inputsOf({ iso: "ercot", asset: "battery" });
  const n = mr(bat, "n", "months"), under = mr(bat, "under1", "months");
  const sm = summary(months(M, bat));
  const covered = calc("diff", n, under);
  const q4: Question = {
    id: "e4", tables: ["merchant_revenue_monthly"],
    q: `A default merchant battery at ERCOT's hub average, ${bat.mw} MW / ${bat.mwh} MWh, financed with 60 percent debt at 8 percent over its 20-year life at Lazard's midpoint cost, owes ${Math.round(bat.ds).toLocaleString("en-US")} USD of debt service a year. In how many of the months held, ${sm.first} to ${sm.last}, could its cash flow cover that month's share, with perfect foresight of energy prices?`,
    // chain 1010 (TEA-11): "at best" is gone. Foresight of energy prices is not the most a battery can earn: selling
    // reserves, which this revenue leaves out, would add months (on battery_stack_monthly the same battery with reserves
    // covers 85 of 106 months, January 2018 to October 2026)
    answer: ["With perfect foresight of energy prices, in ", covered, " of ", n, "; it fell short in ", under, ". A real battery cannot see the day's prices in advance, which costs it months. It also sells reserves, which this revenue leaves out: that would add months."],
    line: [n, " - ", under, " = ", covered],
    steps: [["Each month: the battery's arbitrage revenue (one cycle a day with perfect foresight, optimistic and not an upper bound) less fixed O&M, over one twelfth of the annual debt service: the debt service coverage ratio."],
      ["Months held: ", n, "; months below 1.0x: ", under, "."], ["Months covered: ", n, " - ", under, " = ", covered, "."],
      ["The battery knows each day's energy prices in advance, as the seller's tab notes: the revenue is optimistic and not an upper bound (whole hours, one cycle a day, each day from empty). A real one captures a fraction of the energy spread, and adds what it is paid to hold reserves, which the battery page counts and this problem does not."]],
    why: "A lender looks at the bad months, not the average: a battery's revenue comes in bursts, a few price spikes a year, and the months between them must still pay the debt.",
  };
  const ev = "uri_2021";
  const st = stress(M, sol)!.find((e) => e.event === ev)!;
  // Session 288 (Samuel's ruling 6a of 14 October 2026): the storm's days against as many normal days. Until then the
  // storm's 18 days were set against one normal week (seven days), which made the ratio about 2.6 times too large.
  const tot = mr(sol, `stress_total:${ev}`, "USD"), week = mr(sol, `stress_week:${ev}`, "USD");
  const mrs = (what: string, v: number, u: string): V => ({ v, k: `mrs|${inputsKey(sol)}|${ev}|${what}`, u });
  const nDays = mrs("days", st.days, "days"), baseDay = mrs("base_mean", st.baseMean, "USD"), normal = mrs("base_window", st.baseMean * st.days, "USD");
  // chain 1010 (TEA-12): the normal days are named. They are not days "before the storm": they are the same dates of
  // the baseline years, which the snapshot holds beside the storm's own (the years are read from it, not typed)
  const baseYears = [...new Set((M.isos[sol.iso].stress?.[ev]?.days ?? []).filter((d) => !d.window).map((d) => d.day.slice(0, 4)))].sort();
  const sameDates = `the average of the same dates in ${baseYears.length > 2 ? `${baseYears.slice(0, -1).join(", ")} and ${baseYears.at(-1)}` : baseYears.join(" and ")}`;
  const q5: Question = {
    id: "e5", tables: ["merchant_revenue_monthly", "event_window_daily"],
    q: `During ${EVENTS[ev]} (the ${st.days} days from ${st.start} to ${st.end}), what did the same ${sol.mw} MW merchant solar plant at ${ISO_NAMES.ercot}'s hub average earn, against as many normal days: ${sameDates}?`,
    answer: ["Over the storm's ", nDays, " it earned ", tot, "; as many normal days earned ", normal, ": ", calc("ratio", tot, normal, "times"), " as much."],
    line: [tot, " / (", baseDay, " x ", nDays, ") = ", calc("ratio", tot, normal, "times")],
    steps: [["Each day's revenue: the plant's hourly output (the fleet's shape that day) times the hour's real-time price, added up."],
      ["Add the ", nDays, " of the event window: ", tot, "."],
      [`A normal day: ${sameDates}, the baseline days of the same event: `, baseDay, ". A normal week is seven of them, ", week, "."],
      ["As many normal days as the storm lasted: ", baseDay, " x ", nDays, " = ", normal, "."], ["The ratio: ", tot, " / ", normal, " = ", calc("ratio", tot, normal, "times"), "."]],
    why: "Scarcity pays whoever can deliver in it. Uri's prices sat at the cap for days, so even a plant whose output fell with the snow and the short days could earn more in the storm than on as many normal days. " + uriAfterShedWords(),   // chain 1010, TEA-04
  };
  // session 3650: the worked example, question 3's method on the held month before
  const mx = months(M, sol).filter((r) => r.held).at(-2)?.m;
  const example: Question | null = mx ? (() => {
    const c = mr(sol, `capture:${mx}`, "USD/MWh"), f = mr(sol, `flat:${mx}`, "USD/MWh"), rr = mr(sol, `rate:${mx}`, "%");
    return {
      id: "ex", tables: ["merchant_revenue_monthly"],
      q: `The same merchant solar plant at ERCOT's hub average, in ${mx}: what price did its output capture, and what is that as a share of the month's flat price?`,
      answer: [`${mx}: it captured `, c, " against a flat price of ", f, ": a capture rate of ", rr, "."],
      line: [c, " / ", f, " x 100 = ", rr],
      steps: [["On /cost-of-power/seller pick solar at ERCOT, or read merchant_revenue_monthly for the month: the capture price is the month's revenue over the MWh made, ", c, "."],
        ["The flat price is the plain mean of every hour's real-time price, ", f, "."], ["Divide and multiply by 100: ", c, " / ", f, " x 100 = ", rr, "."]],
      why: "A price earned is set against the plain average price: the same comparison, revenue against a benchmark, runs through every problem below.",
    };
  })() : null;
  return { example, questions: [q1, q2, q3, q4, q5] };
}

export const SETS: Omit<ProblemSet, "questions" | "example">[] = [
  { slug: "know-your-grid", title: "Know your grid: ERCOT and CAISO side by side", line: "Peak demand and generation mix beside SPP, the battery cycle and carbon intensity beside CAISO, from the latest data.",
    teacher: "About 45 minutes. Prerequisites: MW against MWh, reading a daily and an hourly table. Students should open /grid/ercot, /grid/spp, /grid/caiso, /mix, /storage and /emissions, and the tables linked under each question on /data.",
    pages: [{ href: "/grid?grid=ercot", label: "ERCOT" }, { href: "/grid?grid=caiso", label: "CAISO" }, { href: "/storage", label: "Storage" }, { href: "/grid?view=clean", label: "Emissions" }] },
  { slug: "prices-and-your-bill", title: "Prices and your bill", line: "Load-weighted against simple prices, the shape premium, the wholesale share of two real bills, and the cheapest and dearest hour.",
    teacher: "About 40 minutes. Prerequisites: a weighted average, USD per MWh against cents per kWh (divide by 10). Students should open /cost-of-power, /learn/bill and the method page for the cost of power.",
    pages: [{ href: "/cost-of-power", label: "Cost of power" }, { href: "/learn/bill", label: "What is on a bill" }, { href: "/data/methods/cost_of_power", label: "Method" }] },
  { slug: "when-the-grid-broke", title: "When the grid broke: four events", line: "Winter Storm Uri, CAISO's August 2020 heat, Winter Storm Elliott and ERCOT's 2023 heat, one question each and one comparing two.",
    teacher: "About 50 minutes. Prerequisites: percent change, a baseline (the same weekdays of earlier years). Students should open /events and the four event pages, and read each page's note on what contradicted the headline story.",
    pages: [{ href: "/events", label: "Events" }, { href: "/events/uri-2021", label: "Uri" }, { href: "/events/caiso-heat-2020", label: "CAISO 2020" }, { href: "/events/elliott-2022", label: "Elliott" }, { href: "/events/ercot-heat-2023", label: "ERCOT 2023" }] },
  // session 46: set D
  { slug: "storage-and-taxes", title: "Storage and taxes", line: "How much energy ERCOT's batteries give back, when they charge and discharge, what one home battery cycle earns, and the oil and gas production taxes of three states.",
    teacher: "About 45 minutes. Prerequisites: MWh against kWh, a percent of value, a round trip efficiency. Students should open /storage, /play/battery, /cost-of-power and /severance, and read the cited rule behind each tax.",
    pages: [{ href: "/storage", label: "Storage" }, { href: "/play/battery", label: "The battery game" }, { href: "/cost-of-power", label: "Cost of power" }, { href: "/severance", label: "Severance tax" }] },
  // session 55: set E
  { slug: "networks-and-money", title: "Networks and money", line: "ERCOT's ties and the biggest exporter in the network's newest hour, a solar plant's capture rate, a battery's debt cover, and what a plant earned in Winter Storm Uri.",
    teacher: "About 45 minutes. Prerequisites: MW against MWh, a weighted price, a ratio. Students should open /network (pick ERCOT, slide to the last hour), /cost-of-power/seller (solar, then battery, at ERCOT) and the Uri event page. The network's hour moves as the hourly refresh runs; the money questions move when the seller's snapshot is rebuilt.",
    pages: [{ href: "/grid?view=network", label: "The network" }, { href: "/cost-of-power/seller", label: "What a generator earns" }, { href: "/events/uri-2021", label: "Uri" }] },
  // session 8901 (chain 507, part C): the four sets of the whole country, after the five
  ...[TRADE, STORM, GROUND, WHERE, AUTH].map((m) => m.META),
  // session 12005 (decided by Samuel, 30 November 2026, docs/reviews/for-samuel-2026-11-30.md, item 7): the forecast's report
  // card listed with the others (it was a waiting set, session 10404)
  REPORT.META,
];
/** Session 8901: the sets kept in modules of their own (lib/problemsets/), by slug. */
const COUNTRY: Record<string, { build: () => Promise<Built> }> = Object.fromEntries([TRADE, STORM, GROUND, WHERE, AUTH, REPORT].map((m) => [m.META.slug, m]));
for (const m of [TRADE, STORM, GROUND, WHERE, AUTH, REPORT]) addGuide(m.META.slug, m.GUIDE_ENTRY);

/** Session 10404 (chain 720, part E): the waiting sets. A waiting set has its page at /learn/problems/<slug> and is
 *  built as the others are, but it is not in SETS: the index does not list it, it has no data.csv, and the dated
 *  edition (scripts/build-problem-edition.mjs, which freezes SETS) never holds it. It waits for the owner: approving
 *  one is moving its module from this list to the list of SETS above (and its decisions into Decisions.tsx). Its guide
 *  is kept here, not in GUIDE, so the instructors' note names no set the index does not. */
const WAITING_MODULES = [PRODUCER];
export const WAITING_SETS: Omit<ProblemSet, "questions" | "example">[] = WAITING_MODULES.map((m) => m.META);
export const WAITING_GUIDE: Record<string, (typeof PRODUCER)["GUIDE_ENTRY"]> = Object.fromEntries(WAITING_MODULES.map((m) => [m.META.slug, m.GUIDE_ENTRY]));
export const WAITING_DECISIONS = WAITING_MODULES.flatMap((m) => m.DECISIONS);

export async function problemSet(slug: string): Promise<ProblemSet | null> {
  const waiting = WAITING_MODULES.find((m) => m.META.slug === slug);
  if (waiting) {
    const built = await waiting.build();
    return { ...waiting.META, example: built.example, questions: inOrder(built.questions, waiting.GUIDE_ENTRY.order) };
  }
  const meta = SETS.find((s) => s.slug === slug);
  if (!meta) return null;
  const built = COUNTRY[slug] ? await COUNTRY[slug].build()
    : slug === "know-your-grid" ? await setA() : slug === "prices-and-your-bill" ? await setB() : slug === "storage-and-taxes" ? await setD()
    : slug === "networks-and-money" ? await setE() : await setC();
  // session 3650: the five asked from the easiest to the hardest (lib/problemkit.ts, GUIDE), after a worked example
  return { ...meta, example: built.example, questions: inOrder(built.questions, GUIDE[slug]?.order ?? []) };
}
