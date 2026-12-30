// Chain 1001 (session 43700): every figure and finding of the price board, worked out from board_all.json (docs/state/c1001/tools/board_all.py, from the live board's own file).
// No number of the page is typed. Every price in the file has a place on the page: if one has none, the page stops here and says which.
import data from "@/data/design1001/board_all.json";
import { DAY, dayOf, old, say, unitOf, when, type Row } from "./words";

const R = data.rows as unknown as Row[], by: Record<string, Row> = Object.fromEntries(R.map((r) => [r.id, r])), placed = new Set<string>();
export const built = data.built as string, sources = data.sources as string[], count = R.length, grids = Object.keys(data.grids).sort(), heldRows = Object.values(data.grids as Record<string, number>).reduce((a, b) => a + b, 0);
const put = <T extends Row | undefined>(r: T): T => { if (r) placed.add(r.id); return r; };
const of = (g: string, ok: (r: Row) => boolean = () => true) => R.filter((r) => r.g === g && ok(r)).map((r) => put(r));
const id = (x: string) => put(by[x]);
export const place = (r: Row) => r.a.replace(/,? ?(monthly|weekly|quarterly)$/, "").replace(/ \(PADD \d[A-C]?\)/, "").replace(/, retail$/, "");
export const day = (r: { t: string; f: string }, short = false) => when(r.t, r.f, built, short);
/** The day most of a table's prices are of: the table says it once, and only a row of another day says its own. */
export const usual = (rows: Row[]) => { const n: Record<string, number> = {}; for (const r of rows) n[r.t] = (n[r.t] ?? 0) + 1; return Object.entries(n).sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? 1 : -1))[0][0]; };
export const isOld = (r: Row) => old(r, built);
const n0 = (v: number) => Math.round(v).toLocaleString("en-US"), n1 = (v: number) => v.toFixed(1);
const TIMES = ["", "", "twice", "three times", "four times", "five times", "six times", "seven times", "eight times", "nine times", "ten times"];
/** "nearly three times", "more than four times", "2.4 times": how many of one price make another. */
const times = (x: number) => { const k = Math.round(x), near = Math.abs(x - k) / k; return k >= 2 && k <= 10 && near < 0.03 ? `${x < k - 0.01 * k ? "nearly " : x > k + 0.01 * k ? "more than " : ""}${TIMES[k]}` : `${n1(x)} times`; };

/** The opening: what rose most and what fell most in a week, of the daily prices that stand for a commodity. */
export const lead = (() => {
  const NAME: Record<string, [string, string]> = { "eia-wti-cushing-spot": ["US crude oil", "WTI, Cushing"], "eia-brent-spot": ["World crude oil", "Brent"], "eia-henry-hub-spot": ["Natural gas", "Henry Hub, Louisiana"], "eia-eer-epmru-pf4-y35ny-dpg-spot": ["Gasoline", "New York Harbor"], "eia-eer-epd2dxl0-pf4-y35ny-dpg-spot": ["Diesel", "New York Harbor"], "eia-eer-epjk-pf4-rgc-dpg-spot": ["Jet fuel", "Gulf Coast"], "eia-eer-epd2f-pf4-y35ny-dpg-spot": ["Heating oil", "New York Harbor"], "eia-eer-epllpa-pf4-y44mb-dpg-spot": ["Propane", "Mont Belvieu, Texas"] };
  const years = data.years as unknown as Record<string, [string, number][]>, rows = data.watch.map((x) => ({ r: by[x], name: NAME[x][0], at: NAME[x][1], year: years[x] })), pct = (q: (typeof rows)[number]) => q.r.w![0]!;
  const ranked = [...rows].sort((a, b) => pct(b) - pct(a)), oil = rows.find((q) => q.r.id === "eia-brent-spot")!, gas = rows.find((q) => q.r.id === "eia-henry-hub-spot")!;
  const high = (q: (typeof rows)[number]) => q.year.reduce((a, p) => (p[1] > a[1] ? p : a));
  const line = (q: (typeof rows)[number], fill: string) => ({ name: q.name === "World crude oil" ? "Brent crude" : q.name, fill, u: q.r.u, pts: q.year.filter(([t]) => dayOf(t) >= from()).map(([t, v]) => [dayOf(t), v] as [number, number]) });
  // the last day before the week's start on which oil cost no more than at that start: a rise from a low is told as one
  const base = oil.r.w![2], was = oil.year.find((p) => p[0] === base)![1], lower = [...oil.year].reverse().find((p) => p[0] < base && p[1] <= was), low = !lower || dayOf(base) - dayOf(lower[0]) > 60;
  const from = () => dayOf(oil.r.t) - 36, cheaper = [...gas.year].reverse().find((p) => p[0] < gas.r.w![2] && p[1] < gas.r.v);
  const o = pct(oil), g = pct(gas), up = (v: number) => (v >= 0 ? "rose" : "fell"), size = (v: number) => `${n0(Math.abs(v))}%`;
  const head = o * g < 0 ? `Oil ${up(o)} ${size(o)} in a week${o > 0 && low ? `, from its lowest ${lower ? `since ${when(lower[0], "M", built)}` : "of the year"},` : ""} while natural gas ${up(g)} ${size(g)}` : `Oil ${up(o)} ${size(o)} in a week and natural gas ${size(g)}`;
  // the largest move of a week among every daily price of oil and gas, the list's own apart
  const most = R.filter((x) => ["crude", "products", "gas"].includes(x.g) && x.f === "D" && x.w?.[0] != null && !/ minus /.test(x.l) && x.t === oil.r.t).sort((a, b) => Math.abs(b.w![0]!) - Math.abs(a.w![0]!))[0];
  // each chart marks the price its week began from
  const pair = [line(oil, "#2E2D29"), line(gas, "#2E2D29")].map((l, i) => { const q = [oil, gas][i], t = q.r.w![2], v = q.year.find((p) => p[0] === t)![1]; return { line: l, pin: [0, dayOf(t), say(v, q.r.u)] as [number, number, string], low: i === 0 && low && lower && o > 0 ? `; its lowest since ${when(lower[0], "D", built)} is marked` : "" }; });
  // pass 7: the headline's "lowest since" is drawn. A strip under the two charts runs from a month before that day, marks it, and shades the weeks the charts above show.
  const far0 = low && lower && o > 0 ? oil.year.filter(([t]) => dayOf(t) >= dayOf(lower[0]) - 30) : [];
  const since = low && lower && far0.length ? { from: far0[0][0], line: { name: "Brent crude", fill: "#2E2D29", u: oil.r.u, pts: far0.map(([t, v]) => [dayOf(t), v] as [number, number]) }, pin: [0, dayOf(lower[0]), `${say(lower[1], oil.r.u)}, ${when(lower[0], "D", built, true)}`] as [number, number, string], band: [from(), dayOf(oil.r.t)] as [number, number] } : null;
  return { since, most: ranked.some((q) => q.r.id === most.id) ? null : most, low: low && lower ? lower : null, cheaper: cheaper && dayOf(gas.r.t) - dayOf(cheaper[0]) < 45 ? cheaper : null, ranked, pct, far: Math.max(...ranked.map((q) => Math.abs(pct(q)))), oil, gas, oilHigh: high(oil), gasWas: gas.year.find((p) => p[0] === gas.r.w![2])?.[1], was, head, pair, band: [dayOf(oil.r.w![2]), dayOf(oil.r.t)] as [number, number] };
})();

const INK = "#2E2D29", BLUE = "#77725F", CLAY = BLUE;   // the subject, and what it is set against
const lineOf = (r: Row, name: string, fill: string, dash = false) => ({ name, fill, dash, u: unitOf(r), pts: r.sp![1].map((d, i) => [dayOf(r.sp![0]) + d, r.sp![2][i]] as [number, number]) });
/** A price's value on one of the last days its line holds. */
const onDay = (r: Row | undefined, t: string) => { if (!r?.sp) return undefined; const i = r.sp[1].indexOf(dayOf(t) - dayOf(r.sp[0])); return i < 0 ? undefined : r.sp[2][i]; };
export type Cell = { r: Row; v: number; t: string };
/** The four hours of a Texas summer that share out the cost of its wires: each month's, for the last summer the board holds. */
const peaksOf = (load: Row, price: Row) => { const y = load.t.slice(0, 4), t0 = dayOf(load.sp![0]), rows = load.sp![1].map((d, i) => ({ t: new Date((t0 + d) * DAY).toISOString().slice(0, 10), mw: load.sp![2][i] })).filter((x) => x.t.startsWith(y)).map((x) => ({ ...x, usd: onDay(price, x.t) })); return { y, load, price, rows, stale: y < built.slice(0, 4) }; };
const r2 = (v: number) => Math.round(v * 100) / 100;
const cell = (r: Row | undefined, t: string): Cell | undefined => { const v = t ? onDay(r, t) : undefined; return r && v !== undefined ? { r, v, t } : undefined; };
/** Power: the hubs of the three grids whose prices may be shown, and everything the board holds of each. */
const GRID = /^(ERCOT|CAISO|SPP) /;
// day: the last day every hub holds a day-ahead price. real: the last day this hub holds a real-time price, with the day-ahead price of that same day, so that each half of a row is of one day and subtracts.
const hub = (key: string, at?: string) => {
  // real is the last day the hub holds both prices, or the day its grid's hubs all do (at). Main's board of 28 December holds a real-time price and a difference for two hubs (California's
  // ZP26, the southern Plains) on days their day-ahead rows do not reach; a difference whose day-ahead price cannot be shown is not printed, and the fault is named in the review page.
  const da = id(`${key}-da`)!, rt = id(`${key}-rt`), day = da.on![0], back = (t: string, k: number) => new Date((dayOf(t) - k) * DAY).toISOString().slice(0, 10);
  const real = at ?? (rt ? ([0, 1, 2, 3, 4, 5, 6, 7].map((k) => back(rt.t, k)).find((t) => onDay(da, t) !== undefined && onDay(rt, t) !== undefined) ?? rt.t) : "");
  // pass 9: the first figure of a row is again of the day every hub holds (pass 8 gave each hub its newest, and its readers found the page's story in no row of the table)
  const t = day;
  const h = { key, name: da.l.replace(GRID, "").replace(/ load zone$/, "").replace(/ hub$/, "").replace(/ern California|(?<=Central) California/, ""), da, day, t, real, newer: da.t > day ? da : undefined, ahead: { v: da.on![1], w: da.on![2], y: da.on![3], battery: cell(id(`${key}-da-battery`), day), gas: cell(id(`${key}-spark`), day) }, then: { da: cell(da, real), rt: cell(rt, real), gap: cell(id(`${key}-da-minus-rt`), real), battery: cell(id(`${key}-rt-battery`), real) } };
  if (h.then.da && h.then.rt && h.then.gap && Math.abs(h.then.da.v - h.then.rt.v - h.then.gap.v) > 0.02) throw new Error(`${key}: day-ahead less real time does not subtract on ${real}`);
  // pass 10: a difference printed beside its two prices is those two as printed, subtracted, so a reader's own sum agrees to the cent ($27.88 less $23.42 is $4.46; the series, taken before rounding, gives $4.47)
  if (h.then.da && h.then.rt && h.then.gap) h.then.gap = { ...h.then.gap, v: r2(r2(h.then.da.v) - r2(h.then.rt.v)) };
  return h;
};
export const power = (() => {
  // pass 9: one day a grid. Where a grid's hubs stop on different days in real time, all of them show the last day every one of them holds, so that a table's half is of one day
  const same = (keys: string[]) => { const a = keys.map((k) => hub(k)), r = a.map((x) => x.real).filter(Boolean).sort()[0]; return r && a.some((x) => x.real && x.real !== r) ? keys.map((k) => hub(k, r)) : a; };
  const hubs = [
    { grid: "ERCOT", where: "Texas", hubs: same(["ercot-hb-hubavg", "ercot-hb-north", "ercot-hb-houston", "ercot-hb-south", "ercot-hb-west"]) },
    { grid: "CAISO", where: "California", hubs: same(["caiso-th-np15-gen-apnd", "caiso-th-zp26-gen-apnd", "caiso-th-sp15-gen-apnd"]) },
    { grid: "SPP", where: "The Plains", hubs: same(["spp-sppnorth-hub", "spp-sppsouth-hub"]) },
  ];
  const zones = same([...new Set(R.filter((r) => /^ercot-lz-\w+-(da|rt)$/.test(r.id)).map((r) => r.id.replace(/-(da|rt)$/, "")))]);
  const wide = hub("ercot-hb-busavg");
  const near = [["ercot-hb-hubavg", "Texas", "ERCOT hub average"], ["caiso-th-sp15-gen-apnd", "Southern California", "CAISO SP15"], ["spp-sppnorth-hub", "The northern Plains", "SPP North hub"]] as const;
  // pass 9: one day a table. The last day on which all three hubs hold an on-peak price, day-ahead and then real time (a holiday or a weekend day has none)
  const allOn = (k: string) => { const rows = near.map(([h]) => id(h + k)!), t0 = rows.map((r) => r.t).sort()[0]; return [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map((n) => new Date((dayOf(t0) - n) * DAY).toISOString().slice(0, 10)).find((t) => rows.every((r) => onDay(r, t) !== undefined)) ?? t0; };
  const dOn = allOn("-da-peak"), rOn = allOn("-rt-peak");
  const day = hubs[0].hubs[0].day, coal = near.map(([h]) => id(`${h}-dark`)!), some = (k: string, at: (i: number) => string) => near.map(([h], i) => cell(id(h + k), at(i)));
  const close: { title: string; plant?: boolean; days?: string[]; monthly?: boolean; rows: { name: string; cells: (Cell | undefined)[] }[] }[] = [
    // pass 8: each hub's last day with on-peak hours (a holiday has none: 25 December had no on-peak price), so the three columns may be of different days, each printed
    { title: `Day-ahead, ${when(dOn, "D", built)}`, rows: [["On-peak hours", "-da-peak"], ["Off-peak hours", "-da-offpeak"], ["On-peak less off-peak", "-da-peak-less-off"]].map(([name, k]) => ({ name, cells: some(k, () => dOn) })) },
    { plant: true, title: `Heat rate, indicative: the day-ahead price of ${when(day,"D", built)} over Henry Hub\u2019s gas of ${when(lead.gas.r.t, "D", built)}`, rows: [{ name: "Million Btu a megawatt-hour", cells: some("-heat", () => day) }] },
    { title: `Real time, ${when(rOn, "D", built)}`, rows: [["On-peak hours", "-rt-peak"], ["Off-peak hours", "-rt-offpeak"], ["On-peak less off-peak", "-rt-peak-less-off"]].map(([name, k]) => ({ name, cells: some(k, () => rOn) })) },
    { plant: true, title: "Coal plant margin", days: coal.map((r) => r.t), monthly: true, rows: [{ name: "A month\u2019s average", cells: coal.map((r) => ({ r, v: r.v, t: r.t }) as Cell | undefined) }] },
  ];
  // pass 10: differences as printed. On-peak less off-peak is the two rows above it, subtracted; a hub over another is the two hubs' prices of that day as printed, subtracted, wherever the page
  // holds both and the result is within a cent of the series (if it is not, the pair was read wrongly and the series' own figure stays)
  for (const g of close) if (!g.plant && g.rows.length === 3) g.rows[2].cells = g.rows[2].cells.map((c, i) => { const a = g.rows[0].cells[i], b = g.rows[1].cells[i]; return c && a && b ? { ...c, v: r2(r2(a.v) - r2(b.v)) } : c; });
  const keys = [...hubs.flatMap((g) => g.hubs), wide].map((x) => x.key), two = (k: string) => { for (const a of keys) for (const b of keys) if (k === `${a}-${b}`) return [a, b] as const; return null; };
  const printed = (c: Cell | undefined, k: string, s: string) => { const p = two(k); if (!c || !p) return c; const a = onDay(id(`${p[0]}-${s}`), c.t), b = onDay(id(`${p[1]}-${s}`), c.t); if (a === undefined || b === undefined) return c; const v = r2(r2(a) - r2(b)); return Math.abs(v - c.v) < 0.011 ? { ...c, v } : c; };
  const apart = [...new Set(R.filter((r) => r.g === "hubspread").map((r) => r.id.replace(/-(da|rt)$/, "")))].map((k) => { const da = id(`${k}-da`), rt = id(`${k}-rt`); return { name: (da ?? rt)!.l, da: printed(cell(da, day), k, "da"), rt: rt && printed(cell(rt, rt.t), k, "rt") }; });
  const SYS: [string, (r: Row) => boolean][] = [["With its interties", (r) => r.a === "CAISO expanded system"], ["Inside, on top", (r) => r.a === "CAISO system"], ["ERCOT", (r) => r.id.startsWith("ercot")], ["SPP", (r) => r.a === "SPP system"], ["SPP West", (r) => r.a === "SPP West"]];
  const kinds = [...new Set(of("as").map((r) => r.l.replace(GRID, "")))], order = ["Regulation up", "Regulation down", "Responsive reserve", "Spinning reserve", "Non-spinning reserve", "Supplemental reserve"], rank = (k: string) => (order.indexOf(k) + 1 || 99);
  const pack = (from: number, to: number) => { const s = SYS.slice(from, to); return { systems: s.map(([name, ok]) => ({ name, t: R.find((r) => r.g === "as" && ok(r))! })), rows: kinds.sort((a, b) => rank(a) - rank(b) || (a < b ? -1 : 1)).map((k) => ({ name: k, cells: s.map(([, ok]) => R.find((r) => r.g === "as" && ok(r) && r.l.replace(GRID, "") === k)) })).filter((x) => x.cells.some(Boolean)) }; }, reserves = [pack(0, 2), pack(2, 5)];
  const more = [...R.filter((r) => /^ercot-(nodes|system-rtrdpa)/.test(r.id)), ...R.filter((r) => r.g === "costs")].map((r) => put(r));
  // the finding: the dearest and the cheapest of the five places on the newest day all five hold
  const FIVE: [string, string][] = [["ercot-hb-hubavg-da", "Texas"], ["caiso-th-np15-gen-apnd-da", "Northern California"], ["caiso-th-sp15-gen-apnd-da", "Southern California"], ["spp-sppnorth-hub-da", "the northern Plains"], ["spp-sppsouth-hub-da", "the southern Plains"]];
  const on = FIVE.map(([k, name]) => ({ name, v: by[k].on![1], w: by[k].on![2], r: by[k] })).sort((a, b) => b.v - a.v);
  // pass 7: the headline ranks three grids, so the chart draws three: the dearest place, the cheapest, and the dearest place of each grid neither of them stands in, dashed
  const gridOf = (x: (typeof on)[number]) => x.r.id.split("-")[0], ends = [on[0], on[on.length - 1]], rest = on.filter((x) => !ends.some((e) => gridOf(e) === gridOf(x))), others = [...new Set(rest.map(gridOf))].map((g) => rest.find((x) => gridOf(x) === g)!);
  // pass 8: three lines on one chart could not be told apart, so each grid has a small chart of its own on one scale, the other two faint behind it
  // pass 10: the daily lines tangled in small frames, so each is drawn as the mean of the seven days to each day (the same figure as the table's "Past 7 days": checked against the file by runs/c1001/mean7.py)
  const mean7 = (pts: [number, number][]) => pts.map(([d], i) => { let s = 0, n = 0; for (let j = i; j >= 0 && pts[j][0] > d - 7; j -= 1) { s += pts[j][1]; n += 1; } return [d, s / n] as [number, number]; }).slice(6);
  const three = [on[0], ...others, on[on.length - 1]].filter((x, i, a) => a.indexOf(x) === i).sort((a, b) => b.v - a.v), mk = (x: (typeof on)[number], fill: string) => { const l = lineOf(x.r, x.name.replace(/^the /, "The "), fill); return { ...l, pts: mean7(l.pts.filter((p) => p[0] <= dayOf(day))) }; };
  const trio = three.map((x) => { const lines = [mk(x, INK), ...three.filter((y) => y !== x).map((y) => mk(y, "#B9B2A3"))]; return { name: x.name.replace(/^the /, "The ").replace(/^(n|s)/, (c) => c.toUpperCase()), v: lines[0].pts[lines[0].pts.length - 1][1], r: x.r, lines }; });
  return { newest: usual(hubs.flatMap((g) => g.hubs.map((x) => x.da))), zoneNewest: usual(zones.map((x) => x.da)), trio, wide, hubs, zones, near, close: close.filter((g) => !g.plant), plant: close.filter((g) => g.plant), others, apart, reserves, nodes: more.filter((r) => /nodes/.test(r.id)), adder: by["ercot-system-rtrdpa"], peaks: peaksOf(by["ercot-system-cp4-load-mw"], by["ercot-hb-hubavg-cp4-rt"]), lines: [[on[0], INK, false] as const, [on[on.length - 1], BLUE, false] as const, ...others.map((x) => [x, BLUE, true] as const)].map(([x, fill, dash]) => { const l = lineOf(x.r, x.name.replace(/^the /, "").replace(/^(North|South|West|East)ern /i, (w) => `${w[0].toUpperCase()}. `).replace("Central ", "C. "), fill, dash); return { ...l, pts: l.pts.filter((p) => p[0] <= dayOf(day)) }; }), t: day, dear: on[0], cheap: on[on.length - 1], ratio: times(on[0].v / on[on.length - 1].v) };
})();

/** Oil. */
export const oil = (() => {
  const daily = of("crude", (r) => r.tg?.kind === "daily"), products = of("products"), spreads = of("oilspreads"), kind = (w: string) => of("crude", (r) => r.a.startsWith(w));
  const cost = of("crude", (r) => r.a.startsWith("refiner acquisition")), places = [...new Set(cost.map((r) => r.l.replace(/, (composite|domestic|imported)$/, "")))].sort((a, b) => Number(b === "United States") - Number(a === "United States"));
  const refiners = places.map((p) => ({ name: p.replace(/ \(PADD \d\)/, ""), cells: ["domestic", "imported", "composite"].map((k) => cost.find((r) => r.l === `${p}, ${k}`)) }));
  // the country's figure comes a month before the regions': the table is of the regions' month, so that a row can be read against the next
  const month = usual(cost), paid = refiners.map((x) => ({ name: x.name, cells: x.cells.map((c) => cell(c, month) ?? (c && { r: c, v: c.v, t: c.t })) }));
  // a second peak of the past hundred days that came within a tenth of the year's is the one the fall is told from
  const b = lead.oil.r, first = lead.oilHigh, late = lead.oil.year.filter((p) => dayOf(p[0]) > dayOf(b.t) - 100 && dayOf(p[0]) - dayOf(first[0]) > 60).reduce((a, p) => (p[1] > a[1] ? p : a), ["", 0] as [string, number]), h = late[1] > 0.9 * first[1] ? late : first, below = 100 * (1 - b.v / h[1]);
  const yr = (x: string, name: string, fill: string) => ({ name, fill, u: "USD/bbl", pts: (data.years as unknown as Record<string, [string, number][]>)[x].map(([t, v]) => [dayOf(t), v] as [number, number]) });
  return { peak: h, first, below, pins: [...new Set([first, h])].map((p) => [0, dayOf(p[0]), `${say(p[1], b.u)}, ${when(p[0], "D", built, true)}`] as [number, number, string]), lines: [yr("eia-brent-spot", "Brent", INK), yr("eia-wti-cushing-spot", "WTI", BLUE)], daily, products, spreads, wells: kind("first purchase"), landed: kind("landed"), fob: kind("F.O.B."), refiners: paid, month, head: below >= 5 ? `Crude oil is ${n0(below)}% below its high of ${when(h[0], "M", built)}, and ${n0(Math.abs(b.y![0]!))}% ${b.y![0]! > 0 ? "above" : "below"} a year ago` : `Crude oil is near its high of the year, ${say(h[1], b.u)}` };
})();

/** Gas. */
export const gas = (() => {
  const store = of("gasflows", (r) => r.tg?.kind === "storage"), price = of("gasflows", (r) => r.tg?.kind === "lng_price"), sent = of("gasflows", (r) => r.tg?.kind === "lng_volume"), at = (r: Row) => r.a.split(",")[0];
  const ports = [...new Set([...sent, ...price].filter((r) => /^LNG export(s| price)$/.test(r.l)).map(at))].map((p) => ({ name: p, state: [...sent, ...price].find((r) => at(r) === p)!.a.split(", ")[1], sent: sent.find((r) => at(r) === p), price: price.find((r) => at(r) === p) })).sort((a, b) => (b.sent?.v ?? 0) - (a.sent?.v ?? 0));
  const flows = sent.filter((r) => !/^LNG exports$/.test(r.l)), us = store.find((r) => r.a.startsWith("Lower 48"))!, y = us.y![0]!, hh = of("gas"), g = lead.gas.r, dear = [...ports].filter((p) => p.price).sort((a, b) => b.price!.v - a.price!.v);
  const st = data.store as unknown as [string, number, number][];
  return { price: [[1, "This year", INK] as const, [2, "A year ago", BLUE] as const].map(([k, name, fill]) => ({ name, fill, u: "USD/MMBtu", pts: (data.autumn as [string, number, number | null][]).filter((x) => x[k] !== null).map((x) => [dayOf(x[0]), x[k]] as [number, number]) })), lines: [{ name: "This year", fill: INK, u: "Bcf", pts: st.map(([t, v]) => [dayOf(t), v] as [number, number]) }, { name: "5-yr mean", fill: BLUE, u: "Bcf", pts: st.map(([t, , m]) => [dayOf(t), m] as [number, number]) }], five: data.five as [number, number], hub: hh, store, ports, flows, spreads: of("gasspreads"), us, dear: dear[0], cheap: dear[dear.length - 1], ratio: times(dear[0].price!.v / dear[dear.length - 1].price!.v), head: `Gas costs ${n0(Math.abs(g.y![0]!))}% ${g.y![0]! > 0 ? "more" : "less"} than a year ago, with storage ${n0(Math.abs((data.five as number[])[1]))}% ${(data.five as number[])[1] > 0 ? "above" : "below"} its five-year average`, apart: y };
})();

/** At the pump: every place with a weekly price, gasoline and diesel side by side. */
export const pump = (() => {
  const all = of("retailfuel"), regular = all.filter((r) => r.l === "Gasoline, regular"), diesel = all.filter((r) => r.l.startsWith("Diesel")), kind = (r: Row) => r.tg?.area ?? "region";
  const names = [...new Set([...regular, ...diesel].map((r) => r.a))].map((a) => ({ name: place({ a } as Row), kind: kind((regular.find((r) => r.a === a) ?? diesel.find((r) => r.a === a))!), gas: regular.find((r) => r.a === a), diesel: diesel.find((r) => r.a === a) }));
  const us = names.find((n) => n.name === "United States")!, some = names.filter((n) => n !== us && n.gas).sort((a, b) => b.gas!.v - a.gas!.v), towns = some.filter((n) => n.kind === "city"), top = towns[0], low = towns[towns.length - 1];
  const the = (s: string) => (/Coast|Atlantic|Mountain|Midwest/.test(s) ? `the ${s.replace("Rocky Mountain", "Rockies")}` : s);
  return { us, groups: [["Regions", "region"], ["States", "state"], ["Cities", "city"]].map(([title, k]) => ({ title, rows: some.filter((n) => n.kind === k) })), grades: all.filter((r) => r.l === "Gasoline, all grades"), top, low, lines: [lineOf(top.gas!, top.name, INK), lineOf(us.gas!, "The country", CLAY, true), lineOf(low.gas!, low.name, BLUE)], head: `Gasoline costs ${say(top.gas!.v, "USD/gal")} in ${the(top.name)} and ${say(low.gas!.v, "USD/gal")} ${/Coast/.test(low.name) ? "on" : "in"} ${the(low.name)}` };
})();

/** What each state pays: one price at a time over the fifty states and Washington. */
const ST: Record<string, [string, number, number]> = { AL: ["Alabama", 6, 6], AK: ["Alaska", 0, 0], AZ: ["Arizona", 1, 5], AR: ["Arkansas", 4, 5], CA: ["California", 0, 4], CO: ["Colorado", 2, 4], CT: ["Connecticut", 9, 3], DE: ["Delaware", 9, 4], DC: ["District of Columbia", 8, 5], FL: ["Florida", 8, 7], GA: ["Georgia", 7, 6], HI: ["Hawaii", 0, 7], ID: ["Idaho", 1, 2], IL: ["Illinois", 5, 2], IN: ["Indiana", 5, 3], IA: ["Iowa", 4, 3], KS: ["Kansas", 3, 5], KY: ["Kentucky", 5, 4], LA: ["Louisiana", 4, 6], ME: ["Maine", 10, 0], MD: ["Maryland", 8, 4], MA: ["Massachusetts", 10, 2], MI: ["Michigan", 7, 2], MN: ["Minnesota", 4, 2], MS: ["Mississippi", 5, 6], MO: ["Missouri", 4, 4], MT: ["Montana", 2, 2], NE: ["Nebraska", 3, 4], NV: ["Nevada", 1, 3], NH: ["New Hampshire", 10, 1], NJ: ["New Jersey", 8, 3], NM: ["New Mexico", 2, 5], NY: ["New York", 8, 2], NC: ["North Carolina", 6, 5], ND: ["North Dakota", 3, 2], OH: ["Ohio", 6, 3], OK: ["Oklahoma", 3, 6], OR: ["Oregon", 0, 3], PA: ["Pennsylvania", 7, 3], RI: ["Rhode Island", 9, 2], SC: ["South Carolina", 7, 5], SD: ["South Dakota", 3, 3], TN: ["Tennessee", 5, 5], TX: ["Texas", 3, 7], UT: ["Utah", 1, 4], VT: ["Vermont", 9, 1], VA: ["Virginia", 7, 4], WA: ["Washington", 0, 2], WV: ["West Virginia", 6, 4], WI: ["Wisconsin", 6, 2], WY: ["Wyoming", 2, 3] };
const CODE: Record<string, string> = { ...Object.fromEntries(Object.entries(ST).map(([k, v]) => [v[0], k])), ...Object.fromEntries(Object.keys(ST).map((k) => [k, k])) }, WIDER: Record<string, string> = { PACC: "Pacific Coast", PACN: "Alaska and Hawaii", "Pacific Contiguous": "Pacific Coast", "Pacific Noncontiguous": "Alaska and Hawaii" };
export type Tile = { id: string; st: string; v: number; t?: string }; export type Measure = { key: string; group: string; name: string; long: string; u: string; t: string; old: boolean; us: Tile | null; tiles: Tile[]; wider: Tile[]; head: string };
export const states = (() => {
  // each price's own finding: who pays most, who least, and how many times over
  const FOR: Record<string, string> = { Electricity: `a kilowatt${String.fromCharCode(0x2011)}hour`, "Natural gas": "natural gas" }, SAY: Record<string, string> = { "gas-gate": "Gas at the city gate cost", "gas-power": "Gas for power plants cost", "plant-gas": "Gas delivered to power plants cost", "plant-coal": "Coal\u2019s heat cost power plants", "plant-coal-ton": "A ton of coal cost power plants", "propane-homes": "Propane at home cost", "propane-wholesale": "Propane at wholesale cost", "oil-homes": "Heating oil at home cost", "oil-wholesale": "Heating oil at wholesale cost" };
  const told = (key: string, group: string, name: string, q: Tile[], on: string) => { const [a, b] = [q[0], q[q.length - 1]], x = times(a.v / b.v), the = (s: string) => (s === "DC" ? "the District of Columbia" : ST[s][0]); return SAY[key] ? `${SAY[key]} ${x} as much in ${the(a.st)} as in ${the(b.st)}${on}` : `${name === "All customers" ? "Customers" : name} in ${the(a.st)} paid ${x} what ${name === "All customers" ? "those" : name.toLowerCase()} in ${the(b.st)} paid for ${FOR[group]}${on}`; };
  const make = (key: string, group: string, name: string, long: string, g: string, ok: (r: Row) => boolean): Measure => {
    const rows = of(g, ok), st = rows.filter((r) => r.tg!.area === "state"), t = usual(st), tile = (r: Row, name: string): Tile => ({ id: r.id, st: name, v: r.v, ...(r.t === t ? {} : { t: `${day(r, true)}${isOld(r) ? "*" : ""}` }) }), who = (r: Row) => place(r).split(",")[0];
    for (const r of st) if (!CODE[who(r)]) throw new Error(`${r.id}: no such state as ${who(r)}`);
    const nat = rows.find((r) => r.tg!.area === "us");
    const tiles = st.map((r) => tile(r, CODE[who(r)])).sort((a, b) => b.v - a.v);
    return { head: told(key, group, name, tiles.filter((q) => !q.t).length > 1 ? tiles.filter((q) => !q.t) : tiles, `${/^\d/.test(when(t, rows[0].f, built)) ? " on " : " in "}${when(t, rows[0].f, built)}`), key, group, name, long, u: unitOf(rows[0]), t: when(t, rows[0].f, built), old: old({ t, f: rows[0].f }, built), us: nat ? tile(nat, "United States") : null, tiles, wider: rows.filter((r) => !["us", "state"].includes(r.tg!.area)).map((r) => tile(r, WIDER[who(r)] ?? who(r))).sort((a, b) => b.v - a.v) };
  };
  const el = (k: string) => (r: Row) => r.tg!.sector === k, gs = el, pf = (k: string) => (r: Row) => r.tg!.fuel === k, ht = (p: string, q: string) => (r: Row) => r.tg!.product === p && r.tg!.process === q;
  const list = [
    make("power-homes", "Electricity", "Homes", "electricity at home", "retailpower", el("RES")), make("power-shops", "Electricity", "Shops and offices", "electricity in shops and offices", "retailpower", el("COM")), make("power-factories", "Electricity", "Factories", "electricity in factories", "retailpower", el("IND")), make("power-all", "Electricity", "All customers", "electricity, all customers", "retailpower", el("ALL")),
    make("gas-homes", "Natural gas", "Homes", "natural gas at home", "gasprices", gs("residential")), make("gas-shops", "Natural gas", "Shops and offices", "natural gas in shops and offices", "gasprices", gs("commercial")), make("gas-factories", "Natural gas", "Factories", "natural gas in factories", "gasprices", gs("industrial")), make("gas-gate", "Natural gas", "At the city gate", "natural gas as it reaches the city\u2019s own pipes", "gasprices", gs("citygate")), make("gas-power", "Natural gas", "Power plants", "natural gas for power plants", "gasprices", gs("electric_power")),
    make("plant-gas", "Fuel at power plants", "Gas", "gas delivered to power plants", "plantfuel", pf("gas")), make("plant-coal", "Fuel at power plants", "Coal, by its heat", "coal delivered to power plants, by its heat", "plantfuel", pf("coal")), make("plant-coal-ton", "Fuel at power plants", "Coal, by the ton", "coal delivered to power plants, by the ton", "plantfuel", pf("coal_ton")),
    make("propane-homes", "Heating", "Propane, homes", "propane delivered to homes", "heating", ht("propane", "residential")), make("propane-wholesale", "Heating", "Propane, wholesale", "propane at wholesale", "heating", ht("propane", "wholesale")), make("oil-homes", "Heating", "Heating oil, homes", "heating oil delivered to homes", "heating", ht("heating_oil", "residential")), make("oil-wholesale", "Heating", "Heating oil, wholesale", "heating oil at wholesale", "heating", ht("heating_oil", "wholesale")),
  ];
  return { list, names: ST };
})();

/** Abroad, metals, money and carbon. */
export const world = (() => {
  const w = of("world"), us = w.find((r) => r.id === "wb-pink-natural-gas-us")!, eu = w.find((r) => r.id === "wb-pink-natural-gas-europe")!;
  const jp = w.find((r) => r.id === "wb-pink-liquefied-natural-gas-japan")!;
  return { lines: [lineOf(eu, "Europe", INK), lineOf(jp, "Japan", CLAY, true), lineOf(us, "United States", BLUE)], rows: w, metals: of("metals"), rates: of("rates"), carbon: of("carbon"), head: `Europe paid ${times(eu.v / us.v)} the American price for natural gas in ${day(eu)}`, us, eu };
})();

const left = R.filter((r) => !placed.has(r.id));
if (left.length) throw new Error(`${left.length} prices of board_all.json have no place on the page: ${left.slice(0, 8).map((r) => r.id).join(", ")}`);
export const oldest = R.filter(isOld).length;
export { by, DAY, n0 };
