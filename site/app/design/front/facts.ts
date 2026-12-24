// Chain 1001 (session 43000): every figure and finding of the front page, worked out from its data files. No number of the page is typed:
// home.json, board.json and tables.json (site/data/design985) and front.json (site/data/design1001) hold them, and this file does the arithmetic.
import yard from "@/data/design1001/yardstick.json";
import home from "@/data/design985/home.json";
import board from "@/data/design985/board.json";
import tables from "@/data/design985/tables.json";
import extra from "@/data/design1001/front.json";
import ground from "@/data/design1001/regions.json";

export const HOURS = home.flows.hours.length;
const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const WEEK = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
export const n0 = (v: number) => Math.round(v).toLocaleString("en-US");
export const n1 = (v: number) => (Math.round(v * 10) / 10).toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
export const day = (iso: string) => `${Number(iso.slice(8, 10))}\u00a0${MON[Number(iso.slice(5, 7)) - 1]}`;
export const dayYear = (iso: string) => `${day(iso)} ${iso.slice(0, 4)}`;
/** Seven days as one phrase: "13 to 19 December", "27 December to 2 January". */
export const span = (a: string, b: string) => (a.slice(5, 7) === b.slice(5, 7) ? `${Number(a.slice(8, 10))} to ${day(b)}` : `${day(a)} to ${day(b)}`);
export const month = (ym: string) => `${MON[Number(ym.slice(5, 7)) - 1]} ${ym.slice(0, 4)}`;
export const weekday = (iso: string) => WEEK[new Date(`${iso.slice(0, 10)}T12:00:00Z`).getUTCDay()];
/** Whole days from one date to another. */
export const daysFrom = (a: string, b: string) => Math.round((Date.parse(b.slice(0, 10)) - Date.parse(a.slice(0, 10))) / 864e5);
const mean = (a: number[]) => a.reduce((x, y) => x + y, 0) / a.length;

// ---- the map and its week
export type Link = { a: string; b: string; mw: (number | null)[]; abroad: boolean; from: number[]; to: number[] };
export type Region = { id: string; name: string; x: number; y: number; demand: (number | null)[]; net: number[]; href: string; ground: string };
const LINKS = (home.flows.links as Link[]).filter((l) => l.mw.some((v) => v));   // a pair that carried nothing all week is no exchange
const demand = extra.demand as Record<string, (number | null)[]>;
export const regions: Region[] = home.regions.map((r) => ({ ...r, demand: demand[r.id], href: `/grid?region=${r.id}`, ground: (ground.regions as Record<string, string>)[r.id],
  net: home.flows.hours.map((_, h) => LINKS.reduce((s, l) => s + (l.a === r.id ? l.mw[h] ?? 0 : l.b === r.id ? -(l.mw[h] ?? 0) : 0), 0)) }));
const NAME: Record<string, string> = { ...Object.fromEntries(home.regions.map((r) => [r.id, r.name])), CAN: "Canada", MEX: "Mexico" };
export const nameOf = (id: string) => NAME[id];
const THE = new Set(["Northwest", "Southwest", "Midwest", "Southeast", "Carolinas", "Mid-Atlantic"]);
export const the = (n: string) => (THE.has(n) ? `the ${n}` : n === "Central" ? "the central Plains" : n);

export const map = home.map, links = LINKS, hours = home.flows.hours, usDemand = home.flows.us_demand;
export const week = { from: hours[0], to: hours[HOURS - 1] };

export type Exchange = { id: string; from: string; to: string; gw: number; turned: number };
/** The week's exchanges, largest first, by the average power that crossed in the direction it mostly went. */
export const exchanges: Exchange[] = LINKS.map((l) => {
  const v = l.mw.filter((x): x is number => x !== null), m = mean(v), out = m >= 0;
  return { id: `${l.a}-${l.b}`, from: nameOf(out ? l.a : l.b), to: nameOf(out ? l.b : l.a), gw: Math.abs(m) / 1000, turned: v.filter((x) => (out ? x < 0 : x > 0)).length };
}).sort((p, q) => q.gw - p.gw);

const ZONE: Record<string, [string, string]> = { CAL: ["America/Los_Angeles", "Pacific"], NW: ["America/Los_Angeles", "Pacific"], SW: ["America/Phoenix", "Arizona time"], TEX: ["America/Chicago", "Central"], CENT: ["America/Chicago", "Central"], MIDW: ["America/Chicago", "Central"] };
export const hourWord = (h: number) => (h === 0 ? "midnight" : h === 12 ? "noon" : `${h % 12}\u00a0${h < 12 ? "am" : "pm"}`);
/** The lead's finding: the region that leaned hardest on the others, by the share of its own demand that came in over its borders. */
export const lead = (() => {
  const lean = regions.filter((r) => r.demand.every((v) => v !== null)).map((r) => {
    const used = r.demand.reduce<number>((a, v) => a + (v ?? 0), 0), net = r.net.reduce((a, v) => a + v, 0);
    return { id: r.id, name: r.name, share: -net / used, hoursIn: r.net.filter((v) => v < 0).length, gw: -net / HOURS / 1000, least: -Math.max(...r.net) / 1000, most: -Math.min(...r.net) / 1000 };
  });
  const taker = [...lean].sort((p, q) => q.share - p.share)[0];
  // its largest source: the neighbor that sent it the most on average, the part of the whole that was, and what that neighbor sent away of its own use
  const from = LINKS.filter((l) => l.a === taker.id || l.b === taker.id).map((l) => ({ id: l.a === taker.id ? l.b : l.a, gw: ((l.a === taker.id ? -1 : 1) * mean(l.mw.filter((v): v is number => v !== null))) / 1000 })).sort((p, q) => q.gw - p.gw)[0];
  const source = { name: nameOf(from.id), part: from.gw / taker.gw, sent: -(lean.find((r) => r.id === from.id)?.share ?? 0) };
  // the hour of its own day it leaned hardest and least, by the week's average
  const zone = ZONE[taker.id] ?? ["America/New_York", "Eastern"], fmt = new Intl.DateTimeFormat("en-US", { timeZone: zone[0], hour: "numeric", hourCycle: "h23" });
  const local = home.flows.hours.map((t) => Number(fmt.format(new Date(t)))), net = regions.find((r) => r.id === taker.id)!.net;
  const by = Array.from({ length: 24 }, (_, h) => mean(net.filter((_, i) => local[i] === h).map((v) => -v)));
  // the yardstick: the same seven days of earlier years, where the file holds this region and this week's last day
  type Then = { from: string; to: string; share: number; gw: number; by: Record<string, number> };
  const old = yard.region === taker.id ? Object.entries(yard.same_week as unknown as Record<string, Then>).filter(([, w]) => w.to.slice(5) === week.to.slice(5, 10)).sort(([a], [b]) => Number(b) - Number(a)) : [];
  const now = LINKS.filter((l) => l.a === taker.id || l.b === taker.id).map((l) => ({ id: l.a === taker.id ? l.b : l.a, gw: ((l.a === taker.id ? -1 : 1) * mean(l.mw.filter((v): v is number => v !== null))) / 1000 }));
  const past = old.length && Number(old[0][0]) === Number(week.to.slice(0, 4)) - 1 ? (() => {
    const last = old[0][1], moved = now.map((x) => ({ ...x, was: last.by[x.id] ?? 0 })).sort((p, q) => Math.abs(q.gw - q.was) - Math.abs(p.gw - p.was))[0], top = old.map(([, w]) => w.by[from.id] ?? 0);
    return { year: old[0][0], share: last.share, gw: last.gw, since: old[old.length - 1][0], moved: { name: nameOf(moved.id), gw: moved.gw, was: moved.was, whole: Math.abs(moved.gw - moved.was) > Math.abs(taker.gw - last.gw) / 2 && (moved.gw - moved.was) * (taker.gw - last.gw) > 0, id: moved.id }, main: { id: from.id, name: nameOf(from.id), gw: from.gw, lo: Math.min(...top), hi: Math.max(...top) } };
  })() : null;
  return { taker, source, past, clock: zone[1], noons: local.flatMap((h, i) => (h === 12 ? [i] : [])), hard: by.indexOf(Math.max(...by)), soft: by.indexOf(Math.min(...by)) };
})();

// ---- the board
const BRIEF: Record<string, string> = { "Power, Southern California": "Power, S. California", "low-carbon fuel standard, weekly": "low-carbon standard, weekly", "3-2-1 crack spread, Gulf Coast": "3-2-1 crack, Gulf Coast", "ERCOT hub average, day-ahead": "ERCOT average, day-ahead" };
export const board14 = board.rows.map((r) => ({ id: r.id, name: BRIEF[r.name] ?? r.name, late: r.freq === "D" && Date.parse(board.built) - Date.parse(r.last.t) > 14 * 864e5, where: BRIEF[r.where] ?? r.where, unit: r.unit, last: r.last, week: r.moves.w ?? null, days: r.days, v: r.v as number[], source: r.source })).sort((a, b) => Number(a.late) - Number(b.late) || b.last.t.localeCompare(a.last.t));   // the newest first; a late price does not lead
export type Row = (typeof board14)[number];
/** The board's largest move over a week, in percent, among the daily figures that are neither power nor late. */
export const mover = board14.filter((r) => r.unit !== "USD/MWh" && !r.late && r.week).sort((a, b) => Math.abs(b.week!.pct) - Math.abs(a.week!.pct))[0];
export const boardBuilt = board.built;
/** The oldest prices on the board, for the page to own up to: a daily row whose last value is more than two weeks older than the board. */
export const stale = board.rows.filter((r) => r.freq === "D" && Date.parse(board.built) - Date.parse(r.last.t) > 14 * 864e5).map((r) => ({ name: r.name === "Power, Texas" ? "Texas power" : r.name.toLowerCase(), t: r.last.t }));

// ---- the year of prices, sent to the page as tenths of a dollar in 16 bits
const PLACE: Record<string, string> = { ercot: "North Texas", caiso: "Southern California", spp: "The northern Plains" };
const pack = (p: (number | null)[]) => Buffer.from(Int16Array.from(p, (v) => (v === null ? -32768 : Math.max(-32767, Math.min(32767, Math.round(v * 10))))).buffer).toString("base64");
export const years = (Object.keys(PLACE) as (keyof typeof home.years)[]).map((k) => {
  const y = home.years[k], p = y.price as (number | null)[], held = p.filter((v): v is number => v !== null), top = Math.max(...held);
  return { id: k as string, place: PLACE[k], grid: y.grid, node: y.place, clock: y.clock, from: y.from, to: y.to, data: pack(p), mean: mean(held), below: held.filter((v) => v < 0).length, over: held.filter((v) => v >= 200).length, top, topAt: p.indexOf(top), low: Math.min(...held), lowAt: p.indexOf(Math.min(...held)), noon: held.length ? p.filter((v, k) => v !== null && v < 0 && k % 24 >= 8 && k % 24 < 17).length / held.filter((v) => v < 0).length : 0, missing: p.length - held.length };
});
export type Year = (typeof years)[number];
/** The three hubs, the one with the most hours below zero first: the feature's headline is about it. */
export const cheapFirst = [...years].sort((a, b) => b.below - a.below);

// ---- one day's generation, by source, in the order it is stacked: the steady ones first, so wind has a flat base and gas shows the sun's dent
const g = home.day.by as Record<string, (number | null)[]>;
const add = (...k: string[]) => home.day.hours.map((_, h) => k.reduce((a, x) => a + (g[x]?.[h] ?? 0), 0));
export const mix = (() => {
  const named = [
    { id: "nuclear", name: "Nuclear", mw: add("nuclear") }, { id: "wind", name: "Wind", mw: add("wind", "wind_with_battery") }, { id: "hydro", name: "Water", mw: add("hydro") },
    { id: "coal", name: "Coal", mw: add("coal") }, { id: "gas", name: "Natural gas", mw: add("natural_gas") }, { id: "solar", name: "Sun", mw: add("solar", "solar_with_battery") },
    { id: "storage", name: "Storage", mw: add("battery", "pumped_storage", "other_storage", "unknown_storage") },
  ];
  // what is left of EIA's own total: oil, geothermal and what the authorities call "other". Storage is below zero while it fills
  const total = add("mw"), rest = total.map((t, h) => t - named.reduce((a, s) => a + s.mw[h], 0));
  const all = [...named, { id: "other", name: "Everything else", mw: rest }], sum = total.reduce((a, v) => a + v, 0);
  return { date: home.day.date, hours: home.day.hours, demand: home.day.demand as (number | null)[], gwh: sum / 1000, sources: all.map((s) => { const t = s.mw.reduce((a, v) => a + v, 0); return { ...s, gwh: t / 1000, share: t / sum }; }) };
})();
export type Mix = typeof mix;

// ---- the index's four small pictures
const tx = home.years.ercot.price as (number | null)[];
export const pictures = {
  /** north Texas's average price in each hour of the day, over the year */
  hours: Array.from({ length: 24 }, (_, h) => mean(tx.filter((v, i): v is number => i % 24 === h && v !== null))),
  /** each region's demand in the week's highest hour, largest first */
  peak: (() => { const k = usDemand.indexOf(Math.max(...usDemand)); return regions.map((r) => ({ name: r.name, gw: (r.demand[k] ?? 0) / 1000 })).sort((a, b) => b.gw - a.gw); })(),
  batteries: (extra.batteries as [number, number][]).filter(([y]) => y >= 2015), studies: extra.studies as string[],
};
export const counts = { tables: tables.listed, rows: tables.rows };
export const index = extra.index as Record<string, { figure: string; what: string; when: string; file: string }>;
export const faults = extra.index["/data/faults"] as { figure: string; when: string; fixed: number; open: number };
