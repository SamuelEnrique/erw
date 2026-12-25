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
const times = (x: number) => { const k = Math.round(x), near = Math.abs(x - k) / k; return k >= 2 && k <= 10 && near < 0.06 ? `${x < k - 0.02 * k ? "nearly " : x > k + 0.02 * k ? "more than " : ""}${TIMES[k]}` : `${n1(x)} times`; };

/** The opening: what rose most and what fell most in a week, of the daily prices that stand for a commodity. */
export const lead = (() => {
  const NAME: Record<string, [string, string]> = { "eia-wti-cushing-spot": ["US crude oil", "WTI, Cushing"], "eia-brent-spot": ["World crude oil", "Brent"], "eia-henry-hub-spot": ["Natural gas", "Henry Hub, Louisiana"], "eia-eer-epmru-pf4-y35ny-dpg-spot": ["Gasoline", "New York Harbor"], "eia-eer-epd2dxl0-pf4-y35ny-dpg-spot": ["Diesel", "New York Harbor"], "eia-eer-epjk-pf4-rgc-dpg-spot": ["Jet fuel", "Gulf Coast"], "eia-eer-epd2f-pf4-y35ny-dpg-spot": ["Heating oil", "New York Harbor"], "eia-eer-epllpa-pf4-y44mb-dpg-spot": ["Propane", "Mont Belvieu, Texas"] };
  const years = data.years as unknown as Record<string, [string, number][]>, rows = data.watch.map((x) => ({ r: by[x], name: NAME[x][0], at: NAME[x][1], year: years[x] })), pct = (q: (typeof rows)[number]) => q.r.w![0]!;
  const ranked = [...rows].sort((a, b) => pct(b) - pct(a)), oil = rows.find((q) => q.r.id === "eia-brent-spot")!, gas = rows.find((q) => q.r.id === "eia-henry-hub-spot")!;
  const high = (q: (typeof rows)[number]) => q.year.reduce((a, p) => (p[1] > a[1] ? p : a));
  const from = dayOf(oil.r.t) - 91, line = (q: (typeof rows)[number], fill: string) => ({ name: q.name === "World crude oil" ? "Crude oil" : q.name, fill, u: q.r.u, pts: q.year.filter(([t]) => dayOf(t) >= from).map(([t, v]) => [dayOf(t), v] as [number, number]) });
  const o = pct(oil), g = pct(gas), up = (v: number) => (v >= 0 ? "rose" : "fell"), size = (v: number) => `${n0(Math.abs(v))}%`;
  const head = o * g < 0 ? `Oil ${up(o)} ${size(o)} in a week while natural gas ${up(g)} ${size(g)}` : `Oil ${up(o)} ${size(o)} in a week and natural gas ${size(g)}`;
  return { ranked, pct, far: Math.max(...ranked.map((q) => Math.abs(pct(q)))), oil, gas, oilHigh: high(oil), gasHigh: high(gas), head, lines: [line(oil, "#8C1515"), line(gas, "#2E2D29")], band: [dayOf(oil.r.w![2]), dayOf(oil.r.t)] as [number, number] };
})();

/** Power: the hubs of the three grids whose prices may be shown, and everything the board holds of each. */
const GRID = /^(ERCOT|CAISO|SPP) /;
type Hub = { key: string; name: string; da?: Row; rt?: Row; gap?: Row; bda?: Row; brt?: Row; spark?: Row };
const hub = (key: string): Hub => { const da = id(`${key}-da`), rt = id(`${key}-rt`); return { key, name: (da ?? rt)!.l.replace(GRID, "").replace(/ load zone$/, ""), da, rt, gap: id(`${key}-da-minus-rt`), bda: id(`${key}-da-battery`), brt: id(`${key}-rt-battery`), spark: id(`${key}-spark`) }; };
export const power = (() => {
  const hubs = [
    { grid: "ERCOT", where: "Texas", hubs: ["ercot-hb-hubavg", "ercot-hb-north", "ercot-hb-houston", "ercot-hb-south", "ercot-hb-west", "ercot-hb-busavg"].map(hub) },
    { grid: "CAISO", where: "California", hubs: ["caiso-th-np15-gen-apnd", "caiso-th-zp26-gen-apnd", "caiso-th-sp15-gen-apnd"].map(hub) },
    { grid: "SPP", where: "The Plains", hubs: ["spp-sppnorth-hub", "spp-sppsouth-hub"].map(hub) },
  ];
  const zones = [...new Set(R.filter((r) => /^ercot-lz-\w+-(da|rt)$/.test(r.id)).map((r) => r.id.replace(/-(da|rt)$/, "")))].map(hub);
  const near = [["ercot-hb-hubavg", "Texas", "ERCOT hub average"], ["caiso-th-sp15-gen-apnd", "Southern California", "CAISO SP15"], ["spp-sppnorth-hub", "The northern Plains", "SPP North hub"]] as const;
  const LINES: [string, string][] = [["-da-peak", "Day-ahead, on-peak hours"], ["-da-offpeak", "Day-ahead, off-peak hours"], ["-da-peak-less-off", "On-peak less off-peak"], ["-rt-peak", "Real time, on-peak hours"], ["-rt-offpeak", "Real time, off-peak hours"], ["-rt-peak-less-off", "On-peak less off-peak"], ["-heat", "Implied heat rate"], ["-dark", "Coal plant margin, by the month"]];
  const close = LINES.map(([k, name]) => ({ name, cells: near.map(([h]) => id(h + k)) }));
  const apart = [...new Set(R.filter((r) => r.g === "hubspread").map((r) => r.id.replace(/-(da|rt)$/, "")))].map((k) => { const da = id(`${k}-da`), rt = id(`${k}-rt`); return { name: (da ?? rt)!.l, da, rt }; });
  const SYS: [string, (r: Row) => boolean][] = [["ERCOT", (r) => r.id.startsWith("ercot")], ["CAISO", (r) => r.a === "CAISO system"], ["CAISO, wider West", (r) => r.a === "CAISO expanded system"], ["SPP", (r) => r.a === "SPP system"], ["SPP West", (r) => r.a === "SPP West"]];
  const kinds = [...new Set(of("as").map((r) => r.l.replace(GRID, "")))], order = ["Regulation up", "Regulation down", "Responsive reserve", "Spinning reserve", "Non-spinning reserve", "Supplemental reserve"], rank = (k: string) => (order.indexOf(k) + 1 || 99);
  const reserves = { systems: SYS.map(([name, ok]) => ({ name, t: R.find((r) => r.g === "as" && ok(r))! })), rows: kinds.sort((a, b) => rank(a) - rank(b) || (a < b ? -1 : 1)).map((k) => ({ name: k, cells: SYS.map(([, ok]) => R.find((r) => r.g === "as" && ok(r) && r.l.replace(GRID, "") === k)) })) };
  const more = [...R.filter((r) => /^ercot-(nodes|system-rtrdpa)/.test(r.id)), ...R.filter((r) => r.g === "costs")].map((r) => put(r));
  // the finding: the dearest and the cheapest of the five places on the newest day all five hold
  const FIVE: [string, string][] = [["ercot-hb-hubavg-da", "Texas"], ["caiso-th-np15-gen-apnd-da", "Northern California"], ["caiso-th-sp15-gen-apnd-da", "Southern California"], ["spp-sppnorth-hub-da", "the northern Plains"], ["spp-sppsouth-hub-da", "the southern Plains"]];
  const t = FIVE.map(([k]) => by[k].t).sort()[0], on = FIVE.map(([k, name]) => { const s = by[k].sp!, i = s[1].indexOf(dayOf(t) - dayOf(s[0])); return { name, v: s[2][i] }; }).filter((x) => x.v !== undefined).sort((a, b) => b.v - a.v);
  return { hubs, zones, near, close, apart, reserves, more, t, dear: on[0], cheap: on[on.length - 1], ratio: times(on[0].v / on[on.length - 1].v) };
})();

/** Oil. */
export const oil = (() => {
  const daily = of("crude", (r) => r.tg?.kind === "daily"), products = of("products"), spreads = of("oilspreads"), kind = (w: string) => of("crude", (r) => r.a.startsWith(w));
  const cost = of("crude", (r) => r.a.startsWith("refiner acquisition")), places = [...new Set(cost.map((r) => r.l.replace(/, (composite|domestic|imported)$/, "")))].sort((a, b) => Number(b === "United States") - Number(a === "United States"));
  const refiners = places.map((p) => ({ name: p.replace(/ \(PADD \d\)/, ""), cells: ["domestic", "imported", "composite"].map((k) => cost.find((r) => r.l === `${p}, ${k}`)) }));
  const b = lead.oil.r, h = lead.oilHigh, below = 100 * (1 - b.v / h[1]);
  return { daily, products, spreads, wells: kind("first purchase"), landed: kind("landed"), fob: kind("F.O.B."), refiners, head: below >= 5 ? `Crude oil is ${n0(below)}% below its high of ${when(h[0], "M", built)}, and ${n0(Math.abs(b.y![0]!))}% ${b.y![0]! > 0 ? "above" : "below"} a year ago` : `Crude oil is near its high of the year, ${say(h[1], b.u)}` };
})();

/** Gas. */
export const gas = (() => {
  const store = of("gasflows", (r) => r.tg?.kind === "storage"), price = of("gasflows", (r) => r.tg?.kind === "lng_price"), sent = of("gasflows", (r) => r.tg?.kind === "lng_volume"), at = (r: Row) => r.a.split(",")[0];
  const ports = [...new Set([...sent, ...price].filter((r) => /^LNG export(s| price)$/.test(r.l)).map(at))].map((p) => ({ name: p, state: [...sent, ...price].find((r) => at(r) === p)!.a.split(", ")[1], sent: sent.find((r) => at(r) === p), price: price.find((r) => at(r) === p) })).sort((a, b) => (b.sent?.v ?? 0) - (a.sent?.v ?? 0));
  const flows = sent.filter((r) => !/^LNG exports$/.test(r.l)), us = store.find((r) => r.a.startsWith("Lower 48"))!, y = us.y![0]!, hh = of("gas"), g = lead.gas.r, dear = [...ports].filter((p) => p.price).sort((a, b) => b.price!.v - a.price!.v);
  return { hub: hh, store, ports, flows, spreads: of("gasspreads"), us, dear: dear[0], cheap: dear[dear.length - 1], ratio: times(dear[0].price!.v / dear[dear.length - 1].price!.v), head: `There is ${n0(Math.abs(y))}% ${y > 0 ? "more" : "less"} gas in storage than a year ago, and it costs ${n0(Math.abs(g.y![0]!))}% ${g.y![0]! > 0 ? "more" : "less"}` };
})();

/** At the pump: every place with a weekly price, gasoline and diesel side by side. */
export const pump = (() => {
  const all = of("retailfuel"), regular = all.filter((r) => r.l === "Gasoline, regular"), diesel = all.filter((r) => r.l.startsWith("Diesel")), kind = (r: Row) => r.tg?.area ?? "region";
  const names = [...new Set([...regular, ...diesel].map((r) => r.a))].map((a) => ({ name: place({ a } as Row), kind: kind((regular.find((r) => r.a === a) ?? diesel.find((r) => r.a === a))!), gas: regular.find((r) => r.a === a), diesel: diesel.find((r) => r.a === a) }));
  const us = names.find((n) => n.name === "United States")!, some = names.filter((n) => n !== us && n.gas).sort((a, b) => b.gas!.v - a.gas!.v), top = some[0], low = some[some.length - 1];
  const the = (s: string) => (/Coast|Atlantic|Mountain|Midwest/.test(s) ? `the ${s.replace("Rocky Mountain", "Rockies")}` : s);
  return { us, groups: [["Regions", "region"], ["States", "state"], ["Cities", "city"]].map(([title, k]) => ({ title, rows: some.filter((n) => n.kind === k) })), grades: all.filter((r) => r.l === "Gasoline, all grades"), top, low, far: top.gas!.v, head: `Gasoline costs ${say(top.gas!.v, "USD/gal")} in ${the(top.name)} and ${say(low.gas!.v, "USD/gal")} ${/Coast/.test(low.name) ? "on" : "in"} ${the(low.name)}` };
})();

/** What each state pays: one price at a time over the fifty states and Washington. */
const ST: Record<string, [string, number, number]> = { AL: ["Alabama", 6, 6], AK: ["Alaska", 0, 0], AZ: ["Arizona", 1, 5], AR: ["Arkansas", 4, 5], CA: ["California", 0, 4], CO: ["Colorado", 2, 4], CT: ["Connecticut", 9, 3], DE: ["Delaware", 9, 4], DC: ["District of Columbia", 8, 5], FL: ["Florida", 8, 7], GA: ["Georgia", 7, 6], HI: ["Hawaii", 0, 7], ID: ["Idaho", 1, 2], IL: ["Illinois", 5, 2], IN: ["Indiana", 5, 3], IA: ["Iowa", 4, 3], KS: ["Kansas", 3, 5], KY: ["Kentucky", 5, 4], LA: ["Louisiana", 4, 6], ME: ["Maine", 10, 0], MD: ["Maryland", 8, 4], MA: ["Massachusetts", 10, 2], MI: ["Michigan", 7, 2], MN: ["Minnesota", 4, 2], MS: ["Mississippi", 5, 6], MO: ["Missouri", 4, 4], MT: ["Montana", 2, 2], NE: ["Nebraska", 3, 4], NV: ["Nevada", 1, 3], NH: ["New Hampshire", 10, 1], NJ: ["New Jersey", 8, 3], NM: ["New Mexico", 2, 5], NY: ["New York", 8, 2], NC: ["North Carolina", 6, 5], ND: ["North Dakota", 3, 2], OH: ["Ohio", 6, 3], OK: ["Oklahoma", 3, 6], OR: ["Oregon", 0, 3], PA: ["Pennsylvania", 7, 3], RI: ["Rhode Island", 9, 2], SC: ["South Carolina", 7, 5], SD: ["South Dakota", 3, 3], TN: ["Tennessee", 5, 5], TX: ["Texas", 3, 7], UT: ["Utah", 1, 4], VT: ["Vermont", 9, 1], VA: ["Virginia", 7, 4], WA: ["Washington", 0, 2], WV: ["West Virginia", 6, 4], WI: ["Wisconsin", 6, 2], WY: ["Wyoming", 2, 3] };
const CODE: Record<string, string> = { ...Object.fromEntries(Object.entries(ST).map(([k, v]) => [v[0], k])), ...Object.fromEntries(Object.keys(ST).map((k) => [k, k])) }, WIDER: Record<string, string> = { PACC: "Pacific Coast", PACN: "Alaska and Hawaii", "Pacific Contiguous": "Pacific Coast", "Pacific Noncontiguous": "Alaska and Hawaii" };
export type Tile = { id: string; st: string; v: number; t?: string }; export type Measure = { key: string; group: string; name: string; long: string; u: string; t: string; us: Tile | null; tiles: Tile[]; wider: Tile[] };
export const states = (() => {
  const make = (key: string, group: string, name: string, long: string, g: string, ok: (r: Row) => boolean): Measure => {
    const rows = of(g, ok), st = rows.filter((r) => r.tg!.area === "state"), t = usual(st), tile = (r: Row, name: string): Tile => ({ id: r.id, st: name, v: r.v, ...(r.t === t ? {} : { t: `${day(r, true)}${isOld(r) ? "*" : ""}` }) }), who = (r: Row) => place(r).split(",")[0];
    for (const r of st) if (!CODE[who(r)]) throw new Error(`${r.id}: no such state as ${who(r)}`);
    const nat = rows.find((r) => r.tg!.area === "us");
    return { key, group, name, long, u: unitOf(rows[0]), t: when(t, rows[0].f, built), us: nat ? tile(nat, "United States") : null, tiles: st.map((r) => tile(r, CODE[who(r)])).sort((a, b) => b.v - a.v), wider: rows.filter((r) => !["us", "state"].includes(r.tg!.area)).map((r) => tile(r, WIDER[who(r)] ?? who(r))).sort((a, b) => b.v - a.v) };
  };
  const el = (k: string) => (r: Row) => r.tg!.sector === k, gs = el, pf = (k: string) => (r: Row) => r.tg!.fuel === k, ht = (p: string, q: string) => (r: Row) => r.tg!.product === p && r.tg!.process === q;
  const list = [
    make("power-homes", "Electricity", "Homes", "electricity at home", "retailpower", el("RES")), make("power-shops", "Electricity", "Shops and offices", "electricity in shops and offices", "retailpower", el("COM")), make("power-factories", "Electricity", "Factories", "electricity in factories", "retailpower", el("IND")), make("power-all", "Electricity", "All customers", "electricity, all customers", "retailpower", el("ALL")),
    make("gas-homes", "Natural gas", "Homes", "natural gas at home", "gasprices", gs("residential")), make("gas-shops", "Natural gas", "Shops and offices", "natural gas in shops and offices", "gasprices", gs("commercial")), make("gas-factories", "Natural gas", "Factories", "natural gas in factories", "gasprices", gs("industrial")), make("gas-gate", "Natural gas", "At the city gate", "natural gas as it reaches the city\u2019s own pipes", "gasprices", gs("citygate")), make("gas-power", "Natural gas", "Power plants", "natural gas for power plants", "gasprices", gs("electric_power")),
    make("plant-gas", "Fuel at power plants", "Gas", "gas delivered to power plants", "plantfuel", pf("gas")), make("plant-coal", "Fuel at power plants", "Coal, by its heat", "coal delivered to power plants, by its heat", "plantfuel", pf("coal")), make("plant-coal-ton", "Fuel at power plants", "Coal, by the ton", "coal delivered to power plants, by the ton", "plantfuel", pf("coal_ton")),
    make("propane-homes", "Heating", "Propane, homes", "propane delivered to homes", "heating", ht("propane", "residential")), make("propane-wholesale", "Heating", "Propane, wholesale", "propane at wholesale", "heating", ht("propane", "wholesale")), make("oil-homes", "Heating", "Heating oil, homes", "heating oil delivered to homes", "heating", ht("heating_oil", "residential")), make("oil-wholesale", "Heating", "Heating oil, wholesale", "heating oil at wholesale", "heating", ht("heating_oil", "wholesale")),
  ];
  const q = list[0].tiles, hi = q[0], lo = q[q.length - 1];
  return { list, names: ST, head: `Homes in ${ST[hi.st][0]} pay ${times(hi.v / lo.v)} what homes in ${ST[lo.st][0]} pay for a kilowatt-hour` };
})();

/** Abroad, metals, money and carbon. */
export const world = (() => {
  const w = of("world"), us = w.find((r) => r.id === "wb-pink-natural-gas-us")!, eu = w.find((r) => r.id === "wb-pink-natural-gas-europe")!;
  return { rows: w, metals: of("metals"), rates: of("rates"), carbon: of("carbon"), head: `Europe paid ${times(eu.v / us.v)} the American price for natural gas in ${day(eu)}`, us, eu };
})();

const left = R.filter((r) => !placed.has(r.id));
if (left.length) throw new Error(`${left.length} prices of board_all.json have no place on the page: ${left.slice(0, 8).map((r) => r.id).join(", ")}`);
export const oldest = R.filter(isOld).length;
export { by, DAY, n0 };
