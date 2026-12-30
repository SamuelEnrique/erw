// Chain 1001 (session 43500): every figure and finding of the grid page, worked out from its data files. No number of the page is typed:
// grid.json (docs/state/c1001/tools/grid_data.py) holds each region's hours, years, records and trade; the map, the week's flows and the words' small tools are the front page's.
import data from "@/data/design1001/grid.json";
import both from "@/data/design1001/both.json";
import yard from "@/data/design1001/yardstick.json";
import { day, dayYear, hours, links, map, n0, n1, nameOf, regions, the, usDemand, week } from "../front/facts";
import { SOURCES, sum, unpack, type Over, type Packed, type Region, type Src } from "./shape";

const mean = (a: number[]) => a.reduce((x, y) => x + y, 0) / (a.length || 1);
const held = (a: (number | null)[]) => a.filter((v): v is number => v !== null);
const big = (s: string) => s[0].toUpperCase() + s.slice(1);
/** Texas ends in an s and is one; the Carolinas and the Plains are several. */
export const plural = (id: string) => /Carolinas|Plains/.test(the(nameOf(id)));
const whose = (id: string) => `${the(nameOf(id))}\u2019${plural(id) ? "" : "s"}`;
/** The six sources a share is counted on: storage gives back what it took, and some operators put their batteries under other. */
export const NAMED: Src[] = ["nuclear", "wind", "hydro", "coal", "natural_gas", "solar"], CLEAN: Src[] = ["nuclear", "wind", "hydro", "solar"];
type Raw = { name: string; tz: string; blank: string[]; week: Packed; years: Record<string, { months: number; gwh: Partial<Record<Src, number>> }>; same: { months: string[]; then: Partial<Record<Src, number>>; now: Partial<Record<Src, number>>; year: string; base: string }; use: Record<string, number>; over?: Over; day: { month: string; then: Record<string, number[]>; now: Record<string, number[]> }; heavy: [number | null, number | null]; charged: Record<string, number>; peaks: Record<string, [number, string, string]>; held_to: string; growth: { since: number; through: string; pct: number | null; gw: number | null }; bas: [string, string][] };
const RAW = data.regions as unknown as Record<string, Raw>;
if (data.days.from !== week.from || data.days.to !== week.to) throw new Error(`grid.json holds ${data.days.from} to ${data.days.to}, the map's week ${week.from} to ${week.to}: run grid_data.py`);
const share = (g: Partial<Record<Src, number>>, of: Src[]) => (100 * of.reduce((a, s) => a + (g[s] ?? 0), 0)) / NAMED.reduce((a, s) => a + (g[s] ?? 0), 0);

/** Who runs it: the one market operator where there is one, and how many others report beside it. */
const MAIN: Record<string, string> = { CAL: "CAISO", CENT: "SPP", MIDA: "PJM", MIDW: "MISO", NE: "ISO New England", NY: "NYISO", TEX: "ERCOT" };
const ONE: Record<string, string> = { SE: "Southern Company", TEN: "Tennessee Valley Authority" };
const WORDS = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"];
const who = (id: string, n: number, bas: string[]) => (id === "NW" && ["NEVP", "PSCO"].every((c) => bas.includes(c)) ? `${n} operators, to Nevada and Colorado` : whom(id, n));
const whom = (id: string, n: number) => (MAIN[id] ? `${MAIN[id]}${n > 1 ? ` and ${WORDS[n - 1] ?? n - 1} more` : ""}` : ONE[id] && n === 1 ? ONE[id] : `${WORDS[n] ?? n} operators`);
/** The page's lead is the region that sent away the largest part of what it made, among those whose every hour was reported. */
const LEAD = regions.map((r) => { const q = RAW[r.id].week as Record<string, string>, use = unpack(q.use), all = SOURCES.map((s) => (q[s.id] ? unpack(q[s.id]) : use.map(() => 0))); return { id: r.id, part: use.some((v) => v === null) || all.some((a) => a.some((v) => v === null)) ? -1 : sum(r.net) / sum(use.map((_, h) => sum(all.map((a) => a[h]!)))) }; }).reduce((a, b) => (b.part > a.part ? b : a)).id;
export const list: Region[] = regions.map((r) => {
  const q = RAW[r.id], w = Object.fromEntries(Object.entries(q.week).map(([k, v]) => [k, unpack(v as string)])) as Record<string, (number | null)[]>;
  const make = hours.map((_, h) => (w.natural_gas[h] === null ? null : sum(SOURCES.map((s) => w[s.id]?.[h] ?? 0))));
  const use = mean(held(w.use)) / 1000, made = mean(held(make)) / 1000, net = mean(r.net) / 1000;
  const src = NAMED.map((id) => ({ id, gw: mean(held(w[id] ?? [])) / 1000 || 0 })), first = [...src].sort((a, b) => b.gw - a.gw)[0];
  const ys = Object.keys(q.peaks).filter((y) => y >= "2019").sort(), newest = ys[ys.length - 1], top = Object.values(q.peaks).reduce((a, p) => (p[0] > a[0] ? p : a)), record = top[2].slice(0, 4) === newest;
  const then = share(q.same.then, CLEAN), now = share(q.same.now, CLEAN);
  const missing = make.filter((v) => v === null).length, name = big(the(r.name)), it = plural(r.id) ? ["they", "their"] : ["it", "its"], verb = plural(r.id) ? "use" : "uses";
  const called = SOURCES.find((s) => s.id === first.id)!.name, part = first.gw / made;
  // does the gap open only while the batteries charge? then the reports count the charging as use as well as taking it off what was made
  // session 43509: where batteries are filed under other, beside other plants, the two are one band. The other plants are taken as level, at the band's average over the week,
  // which is theirs if the batteries gave back all they took; the batteries are the rest of the band. Only where every hour is held.
  const band = w.other?.some((v) => v !== null && v < -1000) ? hours.map((_, h) => (w.other![h] === null && (w.storage?.[h] ?? null) === null ? null : (w.other![h] ?? 0) + (w.storage?.[h] ?? 0))) : null, level = band && band.every((v) => v !== null) ? mean(band as number[]) : null;
  const cell = (h: number) => (level !== null ? band![h]! - level : w.storage?.[h] ?? 0);
  const charge = hours.map((_, h) => (level !== null ? Math.max(0, -cell(h)) : -Math.min(0, w.other?.[h] ?? 0) - Math.min(0, w.storage?.[h] ?? 0))), miss =hours.map((_, h) => (make[h] === null || w.use[h] === null ? null : make[h]! - w.use[h]! - r.net[h])), of = (ok: (c: number) => boolean) => hours.flatMap((_, h) => (miss[h] !== null && ok(charge[h]) ? [[miss[h]!, charge[h]]] : []));
  const calm = of((c) => c < 200), hard = of((c) => c > 2000), twice = calm.length > 24 && hard.length > 24 && Math.abs(mean(calm.map((x) => x[0]))) < 700 && mean(hard.map((x) => x[0])) < -0.7 * mean(hard.map((x) => x[1])) ? { idle: calm.length, idleGap: mean(calm.map((x) => x[0])) / 1000, busy: hard.length, busyGap: mean(hard.map((x) => x[0])) / 1000, busyCharge: mean(hard.map((x) => x[1])) / 1000, charge: mean(charge) / 1000 } : null;
  // the hour its batteries gave most, and what part of the use of that hour it met; and how use has grown when what they took to charge is left out
  const plain = level ?? 0, gave =hours.map((_, h) => (w.use[h] === null ? 0 : cell(h) / w.use[h]!)), at = gave.indexOf(Math.max(...gave)), given = cell(at) / 1000, by = new Intl.DateTimeFormat("en-US", { timeZone: q.tz, weekday: "long", hour: "numeric" }).formatToParts(new Date(hours[at])), hour = (k: string) => by.find((x) => x.type === k)!.value;
  const Y = String(q.growth.since), lean = twice && q.use[Y] && q.use[newest] ? 100 * ((q.use[newest] - (q.charged[newest] ?? 0)) / (q.use[Y] - (q.charged[Y] ?? 0)) - 1) : null;
  // what is most unlike the rest about this region: the largest of these, each on a scale of its own
  const heads: [number, string][] = [
    [net > 0 ? (net / made) * 3.2 : 0, `${name} sent away ${n0((100 * net) / made)}% of the power ${it[0]} made`],
    [net < 0 ? (-net / use) * 3.2 : 0, `${name} took in ${n0((-100 * net) / use)}% of the power ${it[0]} used`],
    [(q.growth.pct ?? 0) / 50, `${name} ${verb} ${n0(q.growth.pct ?? 0)}% more power than in ${q.growth.since}`],
    [record ? 0.3 : 0, `${name} used more power on ${day(top[2])} than in any hour since 2018`],
    [part > 0.5 ? part - 0.32 : 0, `${called} makes ${n0(100 * part)}% of ${whose(r.id)} power`],
    [q.same.months.length >= 6 ? Math.abs(now - then) / 22 : 0, `${now > then ? "More" : "Less"} of ${whose(r.id)} power is made without burning fuel: ${n0(now)}%, from ${n0(then)}% in ${q.same.base}`],
    [twice ? 9 : 0, `Batteries met up to ${n0(100 * gave[at])}% of ${whose(r.id)} use`],
  ];
  const pick = (r.id === LEAD ? heads.slice(2) : heads).reduce((a, b) => (b[0] > a[0] ? b : a));   // the lead has already told what its region sent
  const slice = (g: Partial<Record<Src, number>>, s: Src) => (100 * (g[s] ?? 0)) / NAMED.reduce((a, k) => a + (g[k] ?? 0), 0), gain = [...(now > then ? CLEAN : NAMED.filter((s) => !CLEAN.includes(s)))].sort((a, b) => slice(q.same.now, b) - slice(q.same.then, b) - (slice(q.same.now, a) - slice(q.same.then, a)))[0], gained = SOURCES.find((s) => s.id === gain)!.name;
  const deck = [
    twice ? `That was at ${hour("hour")} ${hour("dayPeriod").toLowerCase()} on ${hour("weekday")}, when they gave about ${n1(given)} gigawatts. By day they charge, and the reports seem to count that as use as well: without it the week\u2019s use would be ${n1(use - twice.charge)} gigawatts, not ${n1(use)}${lean !== null && q.growth.pct ? `, and the growth since ${Y} about ${n0(lean)}%, not ${n0(q.growth.pct)}%` : ""}.` : "",
    heads.indexOf(pick) === 5 ? `${gained === "Sun" ? "The sun" : gained} accounts for the most of it: ${n0(slice(q.same.then, gain))}% of the power then, ${n0(slice(q.same.now, gain))}% now.` : "",
    r.id === LEAD || twice ? "" : `${big(it[0])} made ${n1(made)} gigawatts on average and used ${n1(use)}.`,
    heads.indexOf(pick) >= 4 ? "" : `${called} made the most of the week\u2019s power, ${n0(100 * part)}%.`,
    twice ? "" : heads.indexOf(pick) === 3 ? `That hour took ${n1(top[0] / 1000)} gigawatts.` : `The region\u2019s highest hour since July 2018 took ${n1(top[0] / 1000)} gigawatts, on ${dayYear(top[2])}.`,
    twice || heads.indexOf(pick) === 2 || !q.growth.pct || Math.abs(q.growth.pct) < 1 ? "" : `Use is ${n0(Math.abs(q.growth.pct))}% ${q.growth.pct > 0 ? "higher" : "lower"} than in ${q.growth.since}.`,
  ].filter(Boolean).join(" ");
  return { id: r.id, name: r.name, tz: q.tz, week: q.week, blank: q.blank, use, made, net, missing, twice, plain: plain / 1000, cells: level !== null ? { name: "Batteries", gave: hours.map((_, h) => Math.round(Math.max(0, cell(h)))), took: hours.map((_, h) => Math.round(Math.max(0, -cell(h)))) } : null,heavy: q.heavy[0] !== null && q.heavy[1] ? 100 * (q.heavy[0] / q.heavy[1] - 1) : null, head: pick[1], deck, years: q.years, day: q.day, peaks: ys.map((y) => [y, q.peaks[y][0] / 1000, q.peaks[y][2]] as [string, number, string]), top: [top[0] / 1000, top[2]] as [number, string], record, then, now, sameMonths: q.same.months.length, base: q.same.base, useBy: Object.entries(q.use).filter(([y]) => y >= "2019").map(([y, v]) => [y, v / 1000] as [string, number]), over: q.over ?? null, who: who(r.id, q.bas.length, q.bas.map((b) => b[0])), growth: q.growth.pct, bas: q.bas.map(([c, b]) => [c, b.replace(" - ", ", ")] as [string, string]),
    near: links.filter((l) => l.a === r.id || l.b === r.id).map((l) => { const s = l.a === r.id ? 1 : -1, v = held(l.mw).map((x) => (s * x) / 1000), k = data.pairs[`${l.a}-${l.b}` as keyof typeof data.pairs] as unknown as Record<string, [number, number, number]> | undefined; const id = l.a === r.id ? l.b : l.a; return { id, name: nameOf(id), gw: mean(v), year: k ? Object.fromEntries(Object.entries(k).map(([y, x]) => [y, (s * x[0]) / 1000])) : {} }; }).sort((a, b) => Math.abs(b.gw) - Math.abs(a.gw)) };
});
export const byId = Object.fromEntries(list.map((r) => [r.id, r]));
export const us = data.us as Packed, usHeavy = 100 * (mean(usDemand) / data.us_ago - 1);
/** The Lower 48, as one region: its own mix, its hours and its trade with Canada and Mexico. Its use is EIA's own total. */
export const whole = (() => {
  const w = Object.fromEntries(SOURCES.map((s) => [s.id, held(unpack(us[s.id] ?? ""))])) as Record<Src, number[]>, made = mean(hours.map((_, h) => sum(SOURCES.map((s) => w[s.id][h] ?? 0)))) / 1000, use = mean(usDemand) / 1000;
  // session 43509: the country's storage, region by region and hour by hour, so that one region's charging is not set off against another's giving. Regions whose files do not
  // list storage are counted together: EIA's national figure less the regions that do. `moved` is what California's batteries did, which EIA's national figure has under other.
  const gave = hours.map(() => 0), took = hours.map(() => 0), listed = hours.map(() => 0), moved = hours.map(() => 0);
  for (const r of list) { const st = RAW[r.id].week.storage ? unpack(RAW[r.id].week.storage!) : null; if (!st && !r.cells) continue; hours.forEach((_, h) => { const c = r.cells ? r.cells.gave[h] - r.cells.took[h] : st![h] ?? 0; gave[h] += Math.max(0, c); took[h] += Math.max(0, -c); listed[h] += st?.[h] ?? 0; if (r.cells) moved[h] += c - (st?.[h] ?? 0); }); }
  hours.forEach((_, h) => { const rest = (w.storage[h] ?? 0) - listed[h]; gave[h] += Math.max(0, rest); took[h] += Math.max(0, -rest); });
  const unlisted = list.filter((r) => !RAW[r.id].week.storage && !r.cells).map((r) => r.name), else8 = hours.map((_, h) => (w.other[h] ?? 0) - moved[h]);
  const gross = mean(hours.map((_, h) => sum(NAMED.map((s) => Math.max(0, w[s][h] ?? 0))) + gave[h] + Math.max(0, else8[h])));   // all that was made, before charging is taken off, as the region tables count a share
  const cells = { name: "Storage", gave: gave.map(Math.round), took: took.map(Math.round) }, rest = { storage: (100 * mean(gave)) / gross, other: (100 * mean(else8.map((v) => Math.max(0, v)))) / gross, gave: mean(gave) / 1000, took: mean(took) / 1000, netted: -mean(hours.map((_, h) => Math.min(0, (w.storage[h] ?? 0) + (w.other[h] ?? 0)))) / 1000, unlisted };
  const mix = NAMED.map((id) => ({ id, name: SOURCES.find((s) => s.id === id)!.name, fill: SOURCES.find((s) => s.id === id)!.fill, pct: (100 * mean(w[id])) / gross })), top = [...mix].sort((a, b) => b.pct - a.pct), P =data.pairs as unknown as Record<string, Record<string, [number, number, number]>>;
  const near = ["CAN", "MEX"].map((id) => { const l = links.filter((x) => x.a === id || x.b === id), k = Object.entries(P).filter(([x]) => x.split("-").includes(id)), ys = [...new Set(k.flatMap(([, v]) => Object.keys(v)))].filter((y) => y >= "2019").sort(); return { id, name: nameOf(id), gw: sum(l.map((x) => (x.b === id ? 1 : -1) * mean(held(x.mw)))) / 1000, year: Object.fromEntries(ys.map((y) => [y, sum(k.map(([x, v]) => (x.endsWith(id) ? 1 : -1) * (v[y]?.[0] ?? 0))) / 1000])) }; });
  const low = top.slice(1).map((s) => `${s.name.toLowerCase().replace(/^sun$/, "the sun")} ${n0(s.pct)}%`), change = Math.abs(usHeavy) < 0.5 ? "the same as" : `${n0(Math.abs(usHeavy))}% ${usHeavy < 0 ? "less than" : "more than"}`;
  const region: Region = { id: "US", name: "The Lower 48", tz: "America/New_York", week: us, blank: [], use, made, net: sum(near.map((x) => x.gw)), missing: 0, twice: null, heavy: usHeavy, cells, head: `${top[0].name} made ${n0(top[0].pct)}% of the country\u2019s power`, deck: `${low[0][0].toUpperCase()}${low[0].slice(1)}, ${low.slice(1, -1).join(", ")} and ${low[low.length - 1]}; storage and everything else, the other ${n0(100 - sum(mix.map((s) => Number(n0(s.pct)))))}%. The Lower 48 used ${n0(use)} gigawatts on average, ${change} in the same week of ${Number(week.to.slice(0, 4)) - 1}.`, years: {}, day: { month: "", then: {}, now: {} }, peaks: [], top: [0, ""], record: false, then: 0, now: 0, sameMonths: 0, base: "", growth: null, useBy: [], over: null, who: "", bas: [], near };
  // the bar under the headline: the six named sources and, so that it is whole, what storage gave and everything else as one last part
  const bar = [...mix, { id: "other" as Src, name: "Other", fill: SOURCES.find((s) => s.id === "other")!.fill, pct: rest.storage + rest.other }];
  return { region, mix: bar, change, rest };
})();
export { day, dayYear, hours, links, map, n0, n1, nameOf, regions, the, usDemand, week, big, whose };

export const lead = (() => {
  const from = byId[LEAD], over = from.over, near = [...from.near].sort((a, b) => b.gw - a.gw)[0], to = { ...near, net: byId[near.id]?.net ?? 0, use: byId[near.id]?.use ?? 0, made: byId[near.id]?.made ?? 0, twice: byId[near.id]?.twice ?? null }, back = [...from.near].sort((a, b) => a.gw - b.gw)[0];
  const takers = list.filter((r) => r.net < -0.05), givers = list.filter((r) => r.net > 0.05), most = [...list].sort((a, b) => b.made - a.made)[0];
  // the same seven days of every year, all as the taking region's own operators reported them (yardstick.json, from eia930_daily_interchange); only where that file is of this region and this week
  const own = yard.region === to.id && yard.this_week.to === week.to ? [...Object.entries(yard.same_week), [week.to.slice(0, 4), yard.this_week]].map(([y, q]) => [y, (q as { by: Record<string, number> }).by[LEAD]] as [string, number]) : [];
  const year = Object.entries(to.year).map(([y, v]) => [y, Math.abs(v)] as [string, number]).sort(), usual = own.length > 1 ? own[own.length - 2][1] : null, k = [LEAD, to.id].sort().join("-"), ago = ((data.ago as unknown as Record<string, [number, number]>)[k] ?? []).map((v) => Math.abs(v) / 1000);
  // the plant over its rating: what the week's nuclear share would be if no hour were above it
  const mix = NAMED.map((s) => mean(held(unpack(from.week[s] ?? "")))), nuc = held(unpack(from.week.nuclear ?? "")), capped = over ? mean(nuc.map((v) => Math.min(v, over.mw))) : 0, all6 = sum(mix), shareNow = (100 * mix[0]) / all6, shareCap = (100 * capped) / (all6 - mix[0] + capped);
  const first = [...list].sort((a, b) => a.net - b.net)[0].id === to.id;   // the region that takes in more than any other, net
    const second = (byId[to.id]?.near ?? []).map((x) => ({ name: x.name, id: x.id, gw: -x.gw })).filter((x) => x.id !== from.id && x.gw > 0.3).sort((a, b) => b.gw - a.gw)[0];   // who sends it the next most
  return { second, first, from, over, usual, ago, own, sides: ((both.to === week.to && (both.pairs as unknown as Record<string, [number, number]>)[k]) || []).map(Math.abs), year, shareNow, shareCap, to, back: back.gw < -0.3 ? back : null, takers, givers, most, all: sum(list.map((r) => r.made)) };
})();

/** What is made, less what is used and sent, for each region: the largest gaps, which the reports do not explain. */
export const gaps = list.map((r) => ({ id: r.id, name: r.name, gw: r.made - r.use - r.net })).filter((r) => Math.abs(r.gw) >= 1).sort((a, b) => Math.abs(b.gw) - Math.abs(a.gw));

/** The records: which regions set their highest hour in the newest year, and the years beside it. */
export const records = (() => {
  const year = list[0].peaks[list[0].peaks.length - 1][0], set = list.filter((r) => r.record), years = list[0].peaks.map((p) => p[0]);
  return { year, set, years, to: Object.values(RAW).map((r) => r.held_to).sort()[0], rows: [...list].map((r) => ({ id: r.id, name: r.name, top: r.top, now: r.record, dots: r.peaks.map(([y, v, d]) => ({ y, v, d, pct: (100 * v) / r.top[0] })), growth: r.growth })).sort((a, b) => Number(b.now) - Number(a.now) || b.top[0] - a.top[0]) };
})();
/** Without burning fuel: the share from nuclear, wind, water and sun, 2019 against the newest year, over the months both hold. */
export const clean = (() => {
  const rows = [...list].map((r) => ({ id: r.id, name: r.name, then: r.then, now: r.now, months: r.sameMonths, base: r.base })).sort((a, b) => b.now - a.now), full = rows.filter((r) => r.months >= 10), few = rows.filter((r) => r.months < 10);
  const up = [...full].sort((a, b) => b.now - b.then - (a.now - a.then))[0], down = [...full].sort((a, b) => a.now - a.then - (b.now - b.then))[0];
  return { full, few, up, down, year: records.year, short: rows.filter((r) => r.months < 11) };
})();

/** Why the two regions of the headline moved: the source that gained most in the one, and any nuclear plant closed since 2019 in the other. */
export const why = (() => {
  const part = (g: Partial<Record<Src, number>>, s: Src) => (g[s] ?? 0) / NAMED.reduce((a, k) => a + (g[k] ?? 0), 0), q = RAW[clean.up.id].same, gain = [...CLEAN].sort((a, b) => part(q.now, b) - part(q.then, b) - (part(q.now, a) - part(q.then, a)))[0];
  const shut = Object.entries((data.closed as Record<string, Record<string, { mw: number; years: string[] }>>)[clean.down.id] ?? {}).sort((a, b) => b[1].mw - a[1].mw)[0];
  return { gain, was: 100 * part(q.then, gain), is: 100 * part(q.now, gain), shut: shut ? { name: shut[0], ...shut[1] } : null };
})();

/** Every border, every year: the average flow, and Canada's in all. */
export const borders = (() => {
  const years = records.years, P = data.pairs as unknown as Record<string, Record<string, [number, number, number, number]>>;   // the last is 1 where the two sides' reports are more than a third apart: no figure is given for that year
  const rows = Object.entries(P).map(([k, v]) => { const [a, b] = k.split("-"), odd = years.map((y) => v[y]?.[3] === 1), y1 = years.map((y, i) => (v[y] && !odd[i] ? v[y][0] / 1000 : null)), last = y1[y1.length - 1] ?? 0, s = (last || sum(y1.map((x) => x ?? 0))) >= 0 ? 1 : -1;
    return { id: k, from: nameOf(s > 0 ? a : b), to: nameOf(s > 0 ? b : a), now: Math.abs(last), odd, v: y1.map((x) => (x === null ? null : s * x)), abroad: ["CAN", "MEX"].some((q) => q === a || q === b), turned: y1.some((x) => x !== null && s * x < -0.05) }; }).sort((p, q) => q.now - p.now);
  const canada = years.map((y) => sum(Object.entries(P).filter(([k]) => k.split("-").includes("CAN")).map(([k, v]) => ((k.startsWith("CAN") ? 1 : -1) * (v[y]?.[0] ?? 0)) / 1000)));
  const first = (r: (typeof rows)[number]) => r.v.findIndex((v) => v !== null), far = (r: (typeof rows)[number]) => Math.abs((r.v[r.v.length - 1] ?? 0) - (r.v[first(r)] ?? 0));
  const moved = rows.filter((r) => !r.abroad && r.v[r.v.length - 1] !== null).sort((a, b) => far(b) - far(a)).slice(0, 6).map((r) => ({ ...r, first: first(r) }));   // the six whose flow is furthest from that of the first year held
  const large = rows.filter((r) => Math.max(...r.v.map((v) => Math.abs(v ?? 0))) >= 0.45), small = rows.filter((r) => !large.includes(r));
  const doubt = Object.entries(P).filter(([, v]) => v[years[years.length - 1]]?.[3] === 1).map(([k]) => k);   // the borders whose two sides disagree this year
  // this week's figure by each side (both.json), where the two are more than a third, and 0.3 gigawatts, apart
  const two = Object.fromEntries(both.to !== week.to ? [] : Object.entries(both.pairs as unknown as Record<string, [number, number]>).filter(([, [a, b]]) => Math.abs(a - b) > Math.max(0.3, Math.max(Math.abs(a), Math.abs(b)) / 3)).map(([k, v]) => [k, [...v].map(Math.abs).sort((a, b) => a - b).map(n1).join(" or ")])), week2 = Object.keys(two);
  // a disputed border, counted the other way: what each of the two regions would then send, and what gap would be left
  const other = week2.map((k) => { const [a, b] = k.split("-"), v = (both.pairs as unknown as Record<string, [number, number]>)[k], used = byId[a].near.find((x) => x.id === b)!.gw, alt = Math.abs(v[0] - used) > Math.abs(v[1] - used) ? v[0] : v[1], by2 = nameOf(alt === v[0] ? b : a);
    return { by: by2, used: Math.abs(used), alt: Math.abs(alt), sides: [[a, 1], [b, -1]].map(([id, s]) => { const x = byId[id as string], d = (s as number) * (alt - used); return { name: x.name, net: x.net, net2: x.net + d, gap: x.made - x.use - x.net, gap2: x.made - x.use - x.net - d }; }) }; });
  return { years, large, small, doubt, two, week2, other, moved, canada, to: data.pairs_to };
})();
