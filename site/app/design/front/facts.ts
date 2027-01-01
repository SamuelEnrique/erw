// Chain 1001 (session 43000): every figure and finding of the front page, worked out from its data files. No number of the page is typed:
// home.json (site/data/design985) and board.json, count.json and front.json (site/data/design1001) hold them, and this file does the arithmetic.
import yard from "@/data/design1001/yardstick.json";
import home from "@/data/design985/home.json";
import wk from "@/data/design1001/week.json";
import board from "@/data/design1001/board.json";
import tables from "@/data/design1001/count.json";
import extra from "@/data/design1001/front.json";
import { licenseHeldGrids } from "@/lib/license";
import ground from "@/data/design1001/regions.json";

export const HOURS = wk.hours.length;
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
const LINKS = (wk.links as Link[]).filter((l) => l.mw.some((v) => v));   // a pair that carried nothing all week is no exchange
if (extra.week.from !== wk.hours[0] || extra.week.to !== wk.hours[HOURS - 1] || wk.days.to !== home.flows.hours[home.flows.hours.length - 1].slice(0, 10)) throw new Error(`front.json holds the week to ${extra.week.to}, week.json to ${wk.hours[HOURS - 1]}, home.json to ${home.flows.hours[home.flows.hours.length - 1]}: run week_eastern.mjs, then front_data.mjs`);
const demand = extra.demand as Record<string, (number | null)[]>;
export const regions: Region[] = home.regions.map((r) => ({ ...r, demand: demand[r.id], href: `/grid?region=${r.id}`, ground: (ground.regions as Record<string, string>)[r.id],
  net: wk.hours.map((_, h) => LINKS.reduce((s, l) => s + (l.a === r.id ? l.mw[h] ?? 0 : l.b === r.id ? -(l.mw[h] ?? 0) : 0), 0)) }));
const NAME: Record<string, string> = { ...Object.fromEntries(home.regions.map((r) => [r.id, r.name])), CAN: "Canada", MEX: "Mexico" };
export const nameOf = (id: string) => NAME[id];
const THE = new Set(["Northwest", "Southwest", "Midwest", "Southeast", "Carolinas", "Mid-Atlantic"]);
/** How far a region reaches, where its name would mislead: EIA counts Seattle, Nevada Power and Public Service Company of Colorado in one Northwest (site/data/eia930_ba_names.json). */
export const REACH: Record<string, string> = { NW: "where EIA also counts Colorado and most of Nevada" };
export const the = (n: string) => (THE.has(n) ? `the ${n}` : n === "Central" ? "the central Plains" : n);

export const map = home.map, links = LINKS, hours = wk.hours, usDemand = wk.us_demand;
/** The week's first and last day: Eastern days, as the earlier years are counted. */
export const week = wk.days;

export type Exchange = { id: string; from: string; to: string; gw: number; high: number };
/** The week's exchanges between US regions, largest first, by the average power that crossed in the direction it mostly went, with the highest hour in that direction. */
export const exchanges: Exchange[] = LINKS.filter((l) => !l.abroad).map((l) => {
  const v = l.mw.filter((x): x is number => x !== null), m = mean(v), out = m >= 0;
  return { id: `${l.a}-${l.b}`, from: nameOf(out ? l.a : l.b), to: nameOf(out ? l.b : l.a), gw: Math.abs(m) / 1000, high: Math.max(...v.map((x) => (out ? x : -x))) / 1000 };
}).sort((p, q) => q.gw - p.gw);

export const hourWord = (h: number) => (h === 0 ? "midnight" : h === 12 ? "noon" : `${h % 12}\u00a0${h < 12 ? "am" : "pm"}`);
/** The lead's finding: the region that leaned hardest on the others, by the share of its own demand that came in over its borders. */
export const lead = (() => {
  const lean = regions.filter((r) => r.demand.every((v) => v !== null)).map((r) => {
    const used = r.demand.reduce<number>((a, v) => a + (v ?? 0), 0), net = r.net.reduce((a, v) => a + v, 0);
    return { id: r.id, name: r.name, share: -net / used, hoursIn: r.net.filter((v) => v < 0).length, gw: -net / HOURS / 1000 };
  });
  const taker = [...lean].sort((p, q) => q.share - p.share)[0];
  // its largest source: the neighbor that sent it the most on average, the part of the whole that was, and what that neighbor sent away of its own use
  const from = LINKS.filter((l) => l.a === taker.id || l.b === taker.id).map((l) => ({ id: l.a === taker.id ? l.b : l.a, gw: ((l.a === taker.id ? -1 : 1) * mean(l.mw.filter((v): v is number => v !== null))) / 1000 })).sort((p, q) => q.gw - p.gw)[0];
  const source = { name: nameOf(from.id), part: from.gw / taker.gw };
  // the yardstick: the same seven days of earlier years, where the file holds this region and this week's last day
  type Then = { from: string; to: string; share: number; gw: number; by: Record<string, number> };
  const old = yard.region === taker.id ? Object.entries(yard.same_week as unknown as Record<string, Then>).filter(([, w]) => w.to.slice(5) === week.to.slice(5, 10)).sort(([a], [b]) => Number(b) - Number(a)) : [];
  const now = Object.fromEntries(LINKS.filter((l) => l.a === taker.id || l.b === taker.id).map((l) => [l.a === taker.id ? l.b : l.a, ((l.a === taker.id ? -1 : 1) * mean(l.mw.filter((v): v is number => v !== null))) / 1000]));
  // the seven days counted as the earlier years are, from the region's own reports, where the file holds them; else as the map counts
  const like = yard.region === taker.id && yard.this_week && yard.this_week.to === week.to.slice(0, 10) ? { share: yard.this_week.share, by: yard.this_week.by as Record<string, number> } : { share: taker.share * 100, by: now as Record<string, number> };
  const past = old.length >= 3 ? (() => {
    const was = old.map(([year, w]) => ({ year, share: w.share, gw: w.gw, by: w.by })).reverse(), sum = (o: Record<string, number>) => Object.values(o).reduce((s, v) => s + v, 0), all = [...was, { year: week.to.slice(0, 4), share: like.share, gw: sum(like.by), by: like.by }];
    const side = Object.keys(now).map((id) => { const v = was.map((w) => w.by[id] ?? 0), every = all.map((w) => w.by[id] ?? 0), s = all.map((w) => w.share), ma = mean(every), mb = mean(s);
      return { id, name: nameOf(id), gw: like.by[id] ?? 0, lo: Math.min(...v), hi: Math.max(...v), rank: v.filter((q) => q < (like.by[id] ?? 0)).length / v.length, most: Math.max(...every), sway: Math.max(...every) - Math.min(...every), follows: every.reduce((a, q, i) => a + (q - ma) * (s[i] - mb), 0) / Math.sqrt(every.reduce((a, q) => a + (q - ma) ** 2, 0) * s.reduce((a, q) => a + (q - mb) ** 2, 0) || 1) }; }).sort((p, q) => q.sway - p.sway);
    // the neighbor whose sending varied most, if the share rose and fell with it; and the largest of the others
    const less = was.filter((w) => w.share < like.share).length, more = was.length - less, ORD = ["", "second ", "third ", "fourth ", "fifth ", "sixth "];   // where this week's share stands among all of them
    const y1 = Number(week.to.slice(0, 4)), span = Array.from({ length: y1 - Number(was[0].year) + 1 }, (_, i) => String(Number(was[0].year) + i)), gone = span.filter((y) => !all.some((w) => w.year === y));   // a year the warehouse does not hold for these seven days keeps its place among the bars, empty
    const ago = was[was.length - 1].year === String(y1 - 1) ? "a year ago" : `in ${was[was.length - 1].year}`;
    return { all, span, gone, ago, share: like.share, map: like.by === now ? null : { share: taker.share * 100, gw: sum(now), by: now as Record<string, number> }, place: less <= more ? `${ORD[less] ?? `${less + 1}th `}lowest` : `${ORD[more] ?? `${more + 1}th `}highest`, before: was[was.length - 1], since: was[0].year, swing: side[0].follows > 0.9 && side[0].gw > 0 ? side[0] : null, other: side.slice(1).sort((p, q) => q.most - p.most)[0], rest: side.slice(1).sort((p, q) => q.most - p.most).slice(1).map((s) => ({ name: s.name, at: Math.max(...all.map((w) => Math.abs(w.by[s.id] ?? 0))) })) };
  })() : null;
  return { taker, source, past };
})();

// ---- the board
const BRIEF: Record<string, string> = { "Power, Southern California": "Power, S. California", "low-carbon fuel standard, weekly": "Low-carbon standard, weekly", "3-2-1 crack spread, Gulf Coast": "3-2-1 crack, Gulf Coast", "ERCOT hub average, day-ahead": "ERCOT average, day-ahead" };
/** A power price moves by the day, so its week is the average of its last seven days against the seven before; null unless all fourteen are held. */
const byWeek = (days: string[], v: number[]) => { const end = Date.parse(days[days.length - 1]), of = (a: number, b: number) => v.filter((_, i) => { const k = Math.round((end - Date.parse(days[i])) / 864e5); return k >= a && k < b; }), now = of(0, 7), was = of(7, 14); if (now.length < 7 || was.length < 7 || mean(was) <= 0) return null; const ch = mean(now) - mean(was); return { t: days[days.length - 8], v: mean(was), ch, pct: (100 * ch) / mean(was) }; };
export const board14 = board.rows.map((r) => ({ id: r.id, name: BRIEF[r.name] ?? r.name, daily: r.freq === "D", late: r.freq === "D" && Date.parse(board.built) - Date.parse(r.last.t) > 14 * 864e5, where: BRIEF[r.where] ?? r.where, unit: r.unit, last: r.last, week: r.unit === "USD/MWh" ? byWeek(r.days, r.v as number[]) : r.moves.w ?? null, days: r.days, v: r.v as number[], source: r.source })).sort((a, b) => Number(a.late) - Number(b.late));   // the file's own order, power, gas, oil, fuels, money; a late price does not lead
export type Row = (typeof board14)[number];
/** The board's largest move over a week, in percent, among the daily figures that are neither power nor late. */
const moves = board14.filter((r) => r.daily && r.unit !== "USD/MWh" && r.unit.startsWith("USD/") && r.week).sort((a, b) => Number(a.late) - Number(b.late) || Math.abs(b.week!.pct) - Math.abs(a.week!.pct));
/** The day the week's move is counted from, when that day was itself a jump the other way of a twentieth or more: the fall is then partly the jump undone, and the page says so. */
const jumpAt = moves[0] ? moves[0].days.findIndex((_, i) => i > 0 && Date.parse(moves[0].last.t) - Date.parse(moves[0].days[i]) <= 7 * 864e5) : -1;
export const spike = jumpAt > 0 && Math.abs(moves[0].v[jumpAt] - moves[0].week!.v) < 1e-6 && (moves[0].v[jumpAt] - moves[0].v[jumpAt - 1]) * moves[0].week!.ch < 0 && Math.abs(moves[0].v[jumpAt] / moves[0].v[jumpAt - 1] - 1) >= 0.05 ? { on: moves[0].days[jumpAt - 1], from: moves[0].v[jumpAt - 1], to: moves[0].v[jumpAt] } : null;
export const mover = moves[0];   // if every one is late, the largest of the late ones: the sentence gives its date
/** The oil and fuel prices that stand at the bottom (or the top) of the three months their lines draw, on the mover's own day: the board's plainest fact, when three or more do. */
const CALL: Record<string, string> = { "Oil, world": "Brent", "Oil, US": "US oil" };
const edge = (pick: (...v: number[]) => number, what: string) => ({ what, on: moves.filter((r) => /bbl|gal/.test(r.unit) && r.last.t === mover.last.t && r.last.v === pick(...r.v) && Math.round((Date.parse(r.last.t) - Date.parse(r.days[0])) / 864e5 / 30.4) === 3).sort((a, b) => Number(b.id === mover.id) - Number(a.id === mover.id) || Number(b.unit === "USD/bbl") - Number(a.unit === "USD/bbl") || a.name.localeCompare(b.name)).map((r) => CALL[r.name] ?? r.name.toLowerCase()) });
export const edges = [edge(Math.min, "lows"), edge(Math.max, "highs")].find((e) => e.on.length >= 3) ?? null;
export const boardBuilt = board.built, filesBuilt = extra.built;
/** The oldest prices on the board, for the page to own up to: a daily row whose last value is more than two weeks older than the board. */
export const stale = board.rows.filter((r) => r.freq === "D" && Date.parse(board.built) - Date.parse(r.last.t) > 14 * 864e5).map((r) => ({ name: r.name.startsWith("Power, ") ? `${r.name.slice(7).replace("The ", "")} power` : r.name.replace(/^(?!California)./, (c) => c.toLowerCase()), t: r.last.t }));

// ---- the year of prices, sent to the page as tenths of a dollar in 16 bits
const PLACE: Record<string, string> = { ercot: "North Texas", caiso: "Southern California", spp: "The northern Plains" };
const pack = (p: (number | null)[]) => Buffer.from(Int16Array.from(p, (v) => (v === null ? -32768 : Math.max(-32767, Math.min(32767, Math.round(v * 10))))).buffer).toString("base64");
const dayIn = (t: string, from: string) => Math.max(0, Math.round((Date.parse(t.slice(0, 10)) - Date.parse(`${from}-01`)) / 864e5));   // the day of the strip a date stands on
export const years = (Object.keys(PLACE) as (keyof typeof home.years)[]).map((k) => {
  const y = home.years[k], p = y.price as (number | null)[], held = p.filter((v): v is number => v !== null), top = Math.max(...held);
  return { id: k as string, place: PLACE[k], grid: y.grid, node: y.place, clock: y.clock, from: y.from, to: y.to, data: pack(p), mean: mean(held), held: held.length, below: held.filter((v) => v < 0).length, over: held.filter((v) => v >= 200).length, top, topAt: p.indexOf(top), low: Math.min(...held), lowAt: p.indexOf(Math.min(...held)), noon: held.length ? p.filter((v, k) => v !== null && v < 0 && k % 24 >= 8 && k % 24 < 17).length / held.filter((v) => v < 0).length : 0, missing: p.length - held.length, hot: p.slice(24 * dayIn(extra.cold.from, y.from), 24 * (dayIn(extra.cold.to, y.from) + 1)).filter((v) => v !== null && v >= 80).length };
});
export type Year = (typeof years)[number];
/** The three hubs, the one with the most hours below zero first: the feature's headline is about it. */
/** The grids whose prices we may not publish on the day, by the regions they serve. PJM's need a license (lib/board3.ts); the others stand in the license record. */
const shut = new Set(["pjm", ...licenseHeldGrids()]), without = ([["nyiso", "New York"], ["isone", "New England"], ["pjm", "the Mid\u2011Atlantic"], ["miso", "the Midwest"]] as const).filter(([g]) => shut.has(g)).map(([, n]) => n);
export const unseen = without.length === 0 ? null : { names: (without.length > 1 ? `${without.slice(0, -1).join(", ")} and ${without.at(-1)}` : without[0]).replace(/^t/, "T"), many: without.length > 1 };   // it opens a sentence
/** The year's cold spell, as the warehouse's own event record dates it, on the strips of the grids it names. */
const into = (t: string) => (Date.parse(t) - Date.parse(years[0].from)) / 864e5;
export const cold = { ...extra.cold, on: into(extra.cold.from) >= 0 && into(extra.cold.to) < 300 ? extra.cold.on : [] };
/** Hours below zero at the same place in the same twelve months of the years before, the nearest first, as far back as every hour is held. */
export const before = extra.before as Record<string, { from: string; to: string; below: number; held: number }[]>;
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
/** The strips run on standard time all year; the index's two Texas pictures go by the clock on the wall, an hour ahead while daylight time holds. */
const wall = (() => { const f = new Intl.DateTimeFormat("en-US", { timeZone: "America/Chicago", hour: "numeric", hourCycle: "h23" }), [y, m] = home.years.ercot.from.split("-").map(Number), t0 = Date.UTC(y, m - 1, 1, 6); return tx.map((_, i) => Number(f.format(new Date(t0 + i * 36e5)))); })();
export const pictures = {
  /** north Texas's average price in each hour of the day, over the year */
  hours: Array.from({ length: 24 }, (_, h) => mean(tx.filter((v, i): v is number => wall[i] === h && v !== null))),
  /** each region's demand in the week's highest hour, largest first */
  peak: (() => { const k = usDemand.indexOf(Math.max(...usDemand)); return regions.some((r) => r.demand[k] === null) ? [] : regions.map((r) => ({ name: r.name, gw: r.demand[k]! / 1000 })).sort((a, b) => b.gw - a.gw); })(),
  batteries: (extra.batteries as [number, number][]).filter(([y]) => y >= 2015), peakHour: extra.peak_hour as { from: number; to: number; then: number[]; now: number[]; median_then: number; median_now: number },
};
export const counts = { tables: tables.listed, rows: tables.rows }, countsDay = tables.day;
export const index = extra.index as Record<string, { figure: string; what: string; when: string; file: string; operator?: string; question?: string; than?: string; range?: { id: string; by: string }[] }>;
export const faults = extra.index["/data/faults"] as { figure: string; when: string; fixed: number; held: number; open: number; one: { title: string; when: string; hours: number } | null };
