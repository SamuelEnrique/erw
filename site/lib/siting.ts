// Energy Research Warehouse (ERW) site, session 700: "Where can a large load go", the All grids tab of /cost-of-power
// (chain 050 of 23 October 2026, docs/methods/siting.md).
//
// The tab answers, for every grid, hub and zone the warehouse holds a price for, and for every ERCOT node of
// node_basis_daily, the questions "Your load" answers for one region: what a load pays, when it connects, how clean the
// power is. It is the same page and the same model: a row's energy is lib/datacenter.ts's arithmetic over the same files
// (data/datacenter), never a second one. This file holds what is pure: the four load profiles, the eight columns with
// their tips, the row sets, the inputs in the address, and the figure a check key names (scripts/check-values.mjs
// recomputes every key of the tab here). No imports but types: Node runs it as it is (tests/test_session700.py).
import type * as Datacenter from "./datacenter";
import type { Index, Month, YearFile } from "./datacenter";

// ---------------------------------------------------------------------------------------------------------------------
// the profiles: a profile sets three inputs (load factor, curtailment rule, interruptible) and nothing else
// ---------------------------------------------------------------------------------------------------------------------

export type ProfileId = "datacenter" | "flexible" | "electrolyzer" | "industry";
/** none: runs every hour. peaks_strike: off in ERCOT's four summer peak intervals and in hours at or above the strike.
 * below_strike: runs only in hours below the strike. interruptible: runs every hour the grid does not interrupt. */
export type Curtail = "none" | "peaks_strike" | "below_strike" | "interruptible";
export type Profile = {
  id: ProfileId; label: string; lf: number; lfRange: [number, number]; curtail: Curtail; strike: number | null; interruptible: boolean;
  /** each default's source, for its grey hover tip */
  source: { lf: string; curtail: string; strike?: string; interruptible: string };
};
// chain 800, hostile read D7, Samuel's word of 4 December 2026: a reader sees what the figure is, an assumption, and
// not the queue file that set it (it named the chain prompt's file under queue/done)
const PROMPT = "an assumption the ERW's owner set on 22 October 2026, not a measured figure";
/** The page's scarcity level (lib/datacenter/answers.ts, SCARCITY_USD), the strike of a flexible load by default. */
export const SCARCITY_STRIKE = 1000;
export const PROFILES: Record<ProfileId, Profile> = {
  datacenter: {
    id: "datacenter", label: "Datacenter", lf: 0.9, lfRange: [0.9, 0.9], curtail: "none", strike: null, interruptible: false,
    source: { lf: `0.90, flat in every hour: ${PROMPT}`, curtail: `Never curtails: ${PROMPT}`, interruptible: `Firm service, not interruptible: ${PROMPT}` },
  },
  flexible: {
    id: "flexible", label: "Flexible compute", lf: 0.9, lfRange: [0.9, 0.9], curtail: "peaks_strike", strike: SCARCITY_STRIKE, interruptible: false,
    source: {
      lf: `0.90 while running, as the datacenter: ${PROMPT}`, curtail: `Off in ERCOT's four summer peak intervals and in hours at or above the strike: ${PROMPT}`,
      strike: "USD 1,000 per MWh: the scarcity level \"What a datacenter pays\" counts short hours at, for every grid",
      interruptible: `Not interruptible: it chooses its own hours (${PROMPT})`,
    },
  },
  electrolyzer: {
    id: "electrolyzer", label: "Electrolyzer", lf: 0.55, lfRange: [0.4, 0.7], curtail: "below_strike", strike: null, interruptible: false,
    source: {
      lf: `0.55, the middle of the owner's range of 0.40 to 0.70: ${PROMPT}`, curtail: `Runs only in hours below a strike: ${PROMPT}`,
      strike: "By default the strike is each row's own price at the load factor: the load runs in the cheapest 55 percent of the row's hours",
      interruptible: `Not interruptible: it chooses its own hours (${PROMPT})`,
    },
  },
  industry: {
    id: "industry", label: "Heavy industry", lf: 0.8, lfRange: [0.8, 0.8], curtail: "interruptible", strike: null, interruptible: true,
    source: { lf: `0.80: ${PROMPT}`, curtail: `Off only when the grid interrupts it: ${PROMPT}`, interruptible: `Interruptible service: ${PROMPT}` },
  },
};
export const PROFILE_ORDER: ProfileId[] = ["datacenter", "flexible", "electrolyzer", "industry"];
export const CURTAIL_WORDS: Record<Curtail, string> = {
  none: "never curtails",
  peaks_strike: "off in ERCOT's four summer peaks and at or above the strike",
  below_strike: "runs only below the strike",
  interruptible: "off only when the grid interrupts it",
};

// ---------------------------------------------------------------------------------------------------------------------
// the columns
// ---------------------------------------------------------------------------------------------------------------------

export type ColumnId = "energy" | "transmission" | "capacity" | "connect" | "headroom" | "carbon" | "utility" | "allin";
export type Column = { id: ColumnId; head: string; unit: string; tip: string; tables: string[] };
/** The eight columns, in the order the table draws them. `tip` is the head's hover: its source and method in a line. */
export const COLUMNS: Column[] = [
  { id: "energy", head: "Energy", unit: "USD per MWh", tables: ["iso_dam_hub_prices", "iso_rtm_hub_prices", "iso_hub_prices_history", "ercot_all_hub_prices_history", "ercot_zone_prices_history", "node_basis_daily"],
    tip: "The day-ahead price over the last twelve whole months, a flat load, from the page's own hourly files (as \"Your load\" computes it); an ERCOT node is its hub plus its mean daily basis (node_basis_daily)." },
  { id: "transmission", head: "Transmission and 4CP", unit: "USD per MWh", tables: ["ercot_4cp_intervals", "texas_transmission_matrix", "utility_large_load_tariffs"],
    tip: "ERCOT: the load's demand in the four summer peak intervals of the newest summer held (ercot_4cp_intervals) at the Commission's approved rate, over its energy: the profile's own, then firm (on in all four) and off (curtailing). Elsewhere the row's utility's filed large-load schedule where one is held (utility_large_load_tariffs), as its per-kW month figure with the filing on hover, not added to the all-in." },
  { id: "capacity", head: "Capacity", unit: "USD per MWh", tables: ["iso_all_capacity_prices", "pjm_rpm_capacity_prices"],
    tip: "The latest cleared capacity price for the zone, over the load's energy (iso_all_capacity_prices, pjm_rpm_capacity_prices). ERCOT has no capacity market and no capacity charge. CAISO and SPP have no capacity market either, but a load there pays for capacity bought by contract, at no public price: no figure, and no all-in figure." },
  // chain 800, hostile read D5, Samuel's word of 4 December 2026: the figure is generators' months in the queue, not a
  // datacenter's wait, so the head says so; the cell draws it in whole months (AllGridsView.tsx, ConnectTd)
  { id: "connect", head: "Generator queue, median months", unit: "months", tables: ["interconnection_durations", "lbnl_interconnection_queue", "large_load_rules", "large_load_waits", "ercot_large_load_status", "nyiso_load_queue", "large_load_connection_rules"],
    tip: "The median months from queue entry to operation for projects finished in the last three years (interconnection_durations, from Berkeley Lab's queue file), and the grid's large-load rule (large_load_rules)." },
  { id: "headroom", head: "Headroom", unit: "percent; MW", tables: ["eia930_demand_growth", "eia860m_planned_generators", "grid_peak_vs_capacity", "eia_state_capacity_annual", "ercot_cdr_reserve_margins"],
    tip: "Demand growth over the last twelve months (EIA-930), generation under construction due in the next twelve months (eia860m_planned_generators), capacity above the grid's peak (grid_peak_vs_capacity), and ERCOT's planning reserve margin for the coming summer (ercot_cdr_reserve_margins)." },
  { id: "carbon", head: "Carbon", unit: "kg CO2 per MWh", tables: ["egrid_power_plants", "carbon_intensity_hourly"],
    tip: "The generation-weighted CO2 rate of the row's eGRID subregion (egrid_power_plants); hourly where the profile runs in some hours and the grid's hourly intensity is held." },
  { id: "utility", head: "Utility", unit: "USD per MWh", tables: ["utility_service_territories", "eia861_utility_sales"],
    tip: "Where the row's name is a place, its county's utilities (utility_service_territories) and the largest seller to industry among them; else the state's largest; its industrial revenue per MWh and sales growth (eia861_utility_sales), with its kind beside it: bundled (no word), delivery only or energy only." },
  // chain 800, hostile read D10, Samuel's word of 4 December 2026: the figure is three parts of the bill, not all of it,
  // so the head names the three (it said "All-in")
  { id: "allin", head: "Energy + transmission + capacity", unit: "USD per MWh", tables: [],
    tip: "Energy, transmission and capacity added, drawn only where each of the three is held or is zero by market design. No delivery, distribution, ancillary, loss or retail charge is in it, so it is not the whole bill." },
];

// ---------------------------------------------------------------------------------------------------------------------
// the rows
// ---------------------------------------------------------------------------------------------------------------------

export const GRID_ORDER = ["ercot", "caiso", "nyiso", "isone", "spp", "miso", "pjm"] as const;
export const GRID_NAMES: Record<string, string> = { ercot: "ERCOT", caiso: "CAISO", nyiso: "NYISO", isone: "ISO-NE", spp: "SPP", miso: "MISO", pjm: "PJM" };
export type RowKind = "zone" | "hub" | "grid" | "node";
export type Row = {
  id: string; grid: string; region: string; label: string; kind: RowKind;
  /** a row whose prices the page's files do not hold: the words the existing tab shows for its grid, and why */
  blank?: { words: string; why: string };
};
/** A node of node_basis_daily, as data/siting/nodes.json holds it (warehouse/derived/siting_page.py). */
/** `dam_basis`: the node's day-ahead basis to HB_HUBAVG by Central month, [mean of the daily basis, days held] (session 701). */
export type NodeRow = { id: string; cls: string; types: string; dam_basis?: Record<string, [number, number]>;
  /** session 711: the 10th, 50th and 90th percentile of the daily day-ahead basis over pct_from to pct_to, and the days */
  pct?: [number, number, number, number];
  /** session 746: the day-ahead intraday swing (dam_spread_4h: the four dearest hours' mean less the four cheapest),
   * over pct_from to pct_to: its mean, its 10th and 90th percentile, and the days */
  swing?: [number, number, number, number];
  /** session 795: the other nodes whose day-ahead basis is the same on every day the table holds, and the same days */
  same?: string[];
  /** session 1048 (chain 072): the county and load zone ERCOT's CDR gives every unit at the node's station
   * (ercot_node_places), as the table writes them; absent where the table places no node */
  county?: string; zone?: string };
/** Session 1048: the projects of a county (ercot_transmission_projects): the phases by ERCOT's status, and the earliest
 * in-service date among the future and planned ones. */
export type CountyProjects = { future: number; planned: number; completed: number; cancelled: number;
  next: { date: string; title: string; kv: string; owner: string; id: string } | null };
export type NodeFile = { table: string; built: string; first: string; last: string; points: number; hubs: number; zones: number; pct_from?: string; pct_to?: string; nodes: NodeRow[];
  places?: { table: string; retrieved: string; placed: number; words: string; of: number; matched: number };
  projects?: { table: string; workbook: string; counties: Record<string, CountyProjects> };
  /** session 1069 (chain 073): ERCOT's generators due in a placed node's county in the twelve months after EIA-860M's
   * vintage (eia860m_planned_generators), MW and count by EIA's status, as the Headroom column counts them */
  planned?: { table: string; vintage: string; from: string; to: string;
    counties: Record<string, { construction_mw: number; construction_n: number; approved_mw: number; approved_n: number; other_mw: number; other_n: number }> } };

/** A region's kind as the index says it; a region of a grid whose index names no kind is a hub when its name says so. */
function kindOf(grid: string, id: string, kind: string | null | undefined): RowKind {
  if (kind === "zone" || kind === "hub") return kind;
  if (grid === "isone") return id.startsWith(".Z.") ? "zone" : "hub";
  if (grid === "nyiso") return "zone";
  return "hub";
}
const KIND_WORDS: Record<RowKind, string> = { zone: "load zone", hub: "hub", grid: "the grid", node: "node" };

/** The hub and zone rows: every region of the page's index; each region of a
 * grid the page names but does not price (MISO's hubs, paused), with the page's own words; then a grid with no region
 * held (PJM) as one row of its own, so that the columns a grid holds without a price (queues, carbon) have a row. In the
 * tab's default order, alphabetical by grid and then by name. */
export function hubRows(index: Pick<Index, "grids" | "blank">): Row[] {
  const out: Row[] = [];
  for (const grid of GRID_ORDER) {
    const g = index.grids[grid];
    if (g) {
      for (const r of g.regions) {
        const kind = kindOf(grid, r.id, r.kind);
        out.push({ id: `${grid}:${r.id}`, grid, region: r.id, kind, label: `${r.id}${r.name ? `, ${r.name}` : ""} (${KIND_WORDS[kind]})` });
      }
      continue;
    }
    const b = index.blank[grid];
    if (!b) continue;
    const why = grid === "miso"
      ? "MISO is paused while its terms are reviewed (docs/methods/miso_pause.md): its prices are held in the warehouse and not drawn here."
      : b.words === "license needed" ? `${b.name}'s hub and zone prices are held for a license and not shown: license needed.`   // the owner's yes of 30 November 2026, item 2
      : `No ${b.name} hub or zone price is held: ${b.words}.`;
    if (b.regions.length) for (const id of b.regions) {
      const kind = kindOf(grid, id, null);
      out.push({ id: `${grid}:${id}`, grid, region: id, kind, label: `${id} (${KIND_WORDS[kind]})`, blank: { words: b.words, why } });
    }
    else out.push({ id: `${grid}:grid`, grid, region: "", kind: "grid", label: `${b.name}, the grid (no hub or zone price held)`, blank: { words: b.words, why } });
  }
  return out.sort(byGridThenName);
}
/** The tab's default order: alphabetical by the grid's name, then by the row's name. */
export const byGridThenName = (a: Row, b: Row) => GRID_NAMES[a.grid].localeCompare(GRID_NAMES[b.grid]) || a.region.localeCompare(b.region);
/** The node rows: every settlement point of node_basis_daily that is neither a hub nor a load zone, in name order. */
export function nodeRows(file: Pick<NodeFile, "nodes">): Row[] {
  return [...file.nodes].sort((a, b) => a.id.localeCompare(b.id)).map((n) => ({ id: `ercot:${n.id}`, grid: "ercot", region: n.id, kind: "node" as const, label: `${n.id} (node, ${n.cls})` }));
}

// ---------------------------------------------------------------------------------------------------------------------
// the inputs, in the address
// ---------------------------------------------------------------------------------------------------------------------

export type RowSet = "hubs" | "nodes";
/** `strike` (session 702): USD per MWh, for a profile whose rule has one; null is the profile's default (for the
 * electrolyzer, each row's own price at the load factor). */
export type SitingInputs = { profile: ProfileId; mw: number; lf: number; rows: RowSet; strike: number | null;
  /** session 710: the screen, every part of it in the address. `sort` a column or "name" (grid, then name); `grids` the
   * grids shown (none: all); `kind` load zones or hubs; `band` an energy band, USD per MWh; `held` only rows whose every
   * cost part is held; `a`, `b` the two rows set side by side */
  sort: ColumnId | "name"; dir: "asc" | "desc"; grids: string[]; kind: "all" | "zone" | "hub"; band: [number, number] | null; held: boolean; a: string | null; b: string | null };
export const SITING_LIMITS = { mw: [1, 10000] as [number, number], lf: [0.05, 1] as [number, number], strike: [-500, 10000] as [number, number] };
/** Whether a profile's rule has a strike. */
export const hasStrike = (p: ProfileId) => PROFILES[p].curtail === "peaks_strike" || PROFILES[p].curtail === "below_strike";
export const SITING_DEFAULTS = { profile: "datacenter" as ProfileId, mw: 100, rows: "hubs" as RowSet };
const clampTo = (v: number, [lo, hi]: [number, number]) => Math.min(hi, Math.max(lo, v));
/** The tab's inputs from its address; a value it cannot read is the default, a number outside its bounds the nearest. */
export function sitingInputs(q: Record<string, string | undefined>): SitingInputs {
  const profile = (PROFILE_ORDER as string[]).includes(q.profile ?? "") ? (q.profile as ProfileId) : SITING_DEFAULTS.profile;
  const p = PROFILES[profile];
  const num = (s: string | undefined, d: number, lim: [number, number]) => { const v = s === undefined || s === "" ? NaN : Number(s); return Number.isFinite(v) ? clampTo(v, lim) : d; };
  const st = q.strike === undefined || q.strike === "" ? NaN : Number(q.strike);
  const strike = hasStrike(profile) && Number.isFinite(st) ? clampTo(st, SITING_LIMITS.strike) : p.strike;
  const sort = q.sort === "name" || COLUMNS.some((c) => c.id === q.sort) ? (q.sort as ColumnId | "name") : "name";
  const grids = (q.grid ?? "").split(",").filter((g) => (GRID_ORDER as readonly string[]).includes(g));
  const lo = Number(q.lo), hi = Number(q.hi);
  const band: [number, number] | null = q.lo !== undefined && q.hi !== undefined && q.lo !== "" && q.hi !== "" && Number.isFinite(lo) && Number.isFinite(hi) ? [Math.min(lo, hi), Math.max(lo, hi)] : null;
  const id = (s: string | undefined) => (s && /^[a-z]+:[^|]{1,60}$/.test(s) ? s : null);
  return { profile, mw: num(q.mw, SITING_DEFAULTS.mw, SITING_LIMITS.mw), lf: num(q.lf, p.lf, p.lfRange), rows: q.rows === "nodes" ? "nodes" : "hubs", strike,
    sort, dir: q.dir === "desc" ? "desc" : q.dir === "asc" ? "asc" : sort === "name" ? "asc" : "desc", grids, kind: q.kind === "zone" || q.kind === "hub" ? q.kind : "all", band, held: q.held === "1", a: id(q.a), b: id(q.b) };
}
/** The tab's address for its inputs, with a change; a value at its default is left out. */
export function sitingHref(x: SitingInputs, change: Partial<SitingInputs> = {}): string {
  const y = { ...x, ...change };
  if (change.profile && change.profile !== x.profile && change.lf === undefined) y.lf = PROFILES[change.profile].lf;
  if (change.profile && change.profile !== x.profile && change.strike === undefined) y.strike = PROFILES[change.profile].strike;
  const q = new URLSearchParams({ view: "allgrids" });
  if (y.profile !== SITING_DEFAULTS.profile) q.set("profile", y.profile);
  if (y.mw !== SITING_DEFAULTS.mw) q.set("mw", String(y.mw));
  if (y.lf !== PROFILES[y.profile].lf) q.set("lf", String(y.lf));
  if (y.rows !== SITING_DEFAULTS.rows) q.set("rows", y.rows);
  if (hasStrike(y.profile) && y.strike !== null && y.strike !== PROFILES[y.profile].strike) q.set("strike", String(y.strike));
  if (y.sort !== "name") q.set("sort", y.sort);
  if (y.dir !== (y.sort === "name" ? "asc" : "desc")) q.set("dir", y.dir);
  if (y.grids.length) q.set("grid", y.grids.join(","));
  if (y.kind !== "all") q.set("kind", y.kind);
  if (y.band) { q.set("lo", String(y.band[0])); q.set("hi", String(y.band[1])); }
  if (y.held) q.set("held", "1");
  if (y.a) q.set("a", y.a);
  if (y.b) q.set("b", y.b);
  return `/cost-of-power?${q.toString()}`;
}

// ---------------------------------------------------------------------------------------------------------------------
// energy (session 701): the day-ahead price over the last twelve whole months, a flat load, real time beside it
// ---------------------------------------------------------------------------------------------------------------------

/** The functions of lib/datacenter.ts the tab computes with, handed in by the caller (the page imports them through
 * "@/lib/datacenter", the scripts through "../lib/datacenter.ts"), so this file stays free of imports and the arithmetic
 * is that file's own: one function for both views. */
export type DC = Pick<typeof Datacenter, "monthsRuled" | "lastTwelve" | "span" | "years" | "expand" | "monthsOfYear" | "monthStarts">;
export const FLAT_RUN = { run: "flat" as const, n: 0, pct: 0, shift: 0 };
/** Twelve months of a flat load at one region and market: the price per MWh (lib/datacenter.ts span().flat over
 * lastTwelve()), the months, each month's price, the hours held, and the newest complete calendar year in the market. */
export type Twelve = { per: number; from: string; to: string; months: { m: string; per: number }[]; hours: number; year: { y: string; per: number } | null };
export function flatTwelve(dc: DC, files: YearFile[], region: string, buy: "da" | "rt"): Twelve | null {
  const ms: Month[] = dc.monthsRuled(files, region, buy, FLAT_RUN, "forecast").months;
  const l12 = dc.lastTwelve(ms);
  if (!l12) return null;
  const s = dc.span(l12);
  if (s.flat === null) return null;
  const ys = dc.years(ms).filter((y) => y.complete && y.flat !== null);
  const y = ys.at(-1);
  return { per: s.flat, from: l12[0].m, to: l12[11].m, months: l12.map((r) => ({ m: r.m, per: r.flat / r.held })), hours: s.held, year: y ? { y: y.y, per: y.flat as number } : null };
}
/** A node's basis to its hub over the hub's twelve months: the mean of its daily day-ahead basis, the days held and the
 * days in the months. Drawn only when the days held are at least NODE_NEAR of the days due. */
export const NODE_NEAR = 0.9;
export const NODE_HUB = "HB_HUBAVG";
export type NodeEnergy = { hub: Twelve; basis: number; days: number; due: number; per: number };
const daysIn = (m: string) => new Date(Date.UTC(Number(m.slice(0, 4)), Number(m.slice(5, 7)), 0)).getUTCDate();
export function nodeEnergy(hub: Twelve | null, node: Pick<NodeRow, "dam_basis">): NodeEnergy | { why: string } {
  if (!hub) return { why: `Twelve whole months of day-ahead prices are not held for ${NODE_HUB}.` };
  let sum = 0, days = 0, due = 0;
  for (const { m } of hub.months) {
    due += daysIn(m);
    const b = node.dam_basis?.[m];
    if (b) { sum += b[0] * b[1]; days += b[1]; }
  }
  if (days < NODE_NEAR * due) return { why: `node_basis_daily holds ${days} of the ${due} days from ${hub.from} to ${hub.to} for this node, fewer than ${Math.round(NODE_NEAR * 100)} percent: no twelve-month figure.` };
  const basis = sum / days;
  return { hub, basis, days, due, per: hub.per + basis };
}
/** What the energy cell holds for a row: the day-ahead and real-time figures, or the words and why when none. */
export type EnergyCell = { da: Twelve | null; rt: Twelve | null; node?: NodeEnergy; words?: string; why?: string };
const memo = new WeakMap<Files, Map<string, Twelve | null>>();
/** flatTwelve once a files object, grid, region and market: the node rows share their hub's. */
export function twelveOf(dc: DC, f: Files, grid: string, region: string, buy: "da" | "rt"): Twelve | null {
  let m = memo.get(f);
  if (!m) { m = new Map(); memo.set(f, m); }
  const k = `${grid}|${region}|${buy}`;
  if (!m.has(k)) m.set(k, flatTwelve(dc, f.years(grid), region, buy));
  return m.get(k) ?? null;
}
export function energyCell(dc: DC, f: Files, r: Row): EnergyCell {
  if (r.blank) return { da: null, rt: null, words: r.grid === "pjm" ? "license needed" : r.grid === "miso" ? "paused" : r.blank.words, why: r.blank.why };
  if (r.kind === "node") {
    const hub = twelveOf(dc, f, "ercot", NODE_HUB, "da");
    const n = f.nodes.nodes.find((x) => x.id === r.region);
    const e = nodeEnergy(hub, n ?? {});
    return "why" in e ? { da: null, rt: null, words: "not held", why: e.why } : { da: null, rt: null, node: e };
  }
  const da = twelveOf(dc, f, r.grid, r.region, "da"), rt = twelveOf(dc, f, r.grid, r.region, "rt");
  if (!da && !rt) return { da, rt, words: "not held", why: `Twelve whole months in a row are not held for ${r.region} in either market.` };
  return { da, rt };
}
/** Chain 800, hostile read D9, Samuel's word of 4 December 2026: the hub and zone rows that carry a price (day-ahead or
 * real time over twelve whole months), and the grids they are in, so the count line says how many of its rows are
 * priced. Keys allgrids|rows|priced and allgrids|rows|pricedgrids. */
export function pricedRows(dc: DC, f: Files): { rows: Row[]; grids: string[] } {
  const rows = hubRows(f.index).filter((r) => { const e = energyCell(dc, f, r); return !!(e.da || e.rt); });
  return { rows, grids: GRID_ORDER.filter((g) => rows.some((r) => r.grid === g)) };
}
/** Ruling B2 (Samuel, 6 December 2026, the view the Stanford committee's reviewers read): the hub table draws a grid whose
 * prices are held (its rows carry `blank`) as ONE row reading "license needed" beside its name, in place of one row a
 * hub or zone. The row draws no figure in any column; the words open why on hover. Id `<grid>:grid`, as PJM's was. */
export const HELD_ROW_WORDS = "license needed";
export function heldGridRows(rows: Row[]): Row[] {
  return GRID_ORDER.flatMap((grid): Row[] => {
    const held = rows.filter((r) => r.grid === grid && r.blank);
    if (!held.length) return [];
    const places = held.filter((r) => r.kind !== "grid").length;
    const why = `${held[0].blank!.why}${places > 1 ? ` One row for the grid's ${places} hubs and zones.` : ""}`;
    return [{ id: `${grid}:grid`, grid, region: "", kind: "grid", label: GRID_NAMES[grid], blank: { words: HELD_ROW_WORDS, why } }];
  }).sort(byGridThenName);
}
/** Ruling B2: the hub table's rows before any filter: every row whose prices are not held, then one row a held grid. */
export function tableRows(rows: Row[]): Row[] {
  return [...rows.filter((r) => !r.blank), ...heldGridRows(rows)];
}
/** Ruling B2: the rows the hub table shows. The rows whose prices are not held go through the screen (its filters and the
 * sort the reader chose); the held grids' rows follow them whatever the sort, in the grid's name order, and only where no
 * filter of figures or kinds is set (an energy band, every cost part held, load zones or hubs only): a held row has no
 * figure and is no hub or zone. The grid filter keeps a held grid's row when it names the grid. */
export function shownRows(dc: DC, f: Files, rows: Row[], x: SitingInputs): Row[] {
  const open = screen(dc, f, rows.filter((r) => !r.blank), x);
  if (x.band || x.held || x.kind !== "all") return open;
  return [...open, ...heldGridRows(rows.filter((r) => !x.grids.length || x.grids.includes(r.grid)))];
}

// ---------------------------------------------------------------------------------------------------------------------
// the profiles' energy (session 702): the time-weighted day-ahead price over the hours the load runs
// ---------------------------------------------------------------------------------------------------------------------

/** ERCOT's four coincident-peak intervals by summer (data/siting/ercot_4cp.json, from ercot_4cp_intervals). */
export type CpFile = { table: string; built: string; note: string; summers: { year: number; intervals: { ts: string; local: string; mw: number }[] }[] };
/** A profile's twelve months at one region, day-ahead, over the flat load's own twelve whole months: the price per MWh
 * over the hours the load runs, the hours it ran and was off, the strike it used, and the peak hours in the window. */
export type ProfileTwelve = { per: number; from: string; to: string; run: number; lost: number; held: number; strike: number | null; peaks: number; atOrBelow: boolean;
  /** session 707: each year's load by hour and the window's hours, for the carbon over the hours it runs */
  weights?: { year: number; w: number[]; win: boolean[] }[] };
/** The year file and hour (in the grid's standard time) that hold an instant: the steps of app/cost-of-power/model.ts's
 * four-peak block (session 354), so an interval falls in the same hour on both views. */
export function hourOf(ts: string, behind: number): { y: number; i: number } {
  const t = Date.parse(ts) - behind * 3_600_000, y = new Date(t).getUTCFullYear();
  return { y, i: Math.floor((t - Date.UTC(y, 0, 1)) / 3_600_000) };
}
/** ERCOT's four-peak intervals as hours of the year files, by year. */
export function peakHours(cp: CpFile | undefined, behind: number): Map<number, Set<number>> {
  const peaks = new Map<number, Set<number>>();
  for (const sm of cp?.summers ?? []) for (const iv of sm.intervals) {
    const { y, i } = hourOf(iv.ts, behind);
    if (!peaks.has(y)) peaks.set(y, new Set());
    peaks.get(y)!.add(i);
  }
  return peaks;
}
/** The load in one hour under a profile's rule: 1 runs, 0 off (session 702; shared by the energy and the four peaks). */
export function ruleWeight(curtail: Curtail, v: number | null, peak: boolean, strike: number | null, atOrBelow: boolean): number {
  if (v === null) return 0;
  if (curtail === "peaks_strike") return peak || (strike !== null && v >= strike) ? 0 : 1;
  if (curtail === "below_strike") return strike === null ? 1 : (atOrBelow ? v <= strike : v < strike) ? 1 : 0;
  return 1;
}
/** The k-th cheapest of a list of prices (1 = the cheapest). */
const kth = (v: number[], k: number) => [...v].sort((a, b) => a - b)[Math.min(v.length, Math.max(1, k)) - 1];
/** A profile's twelve months under its rule. The load in each hour is 1 (runs) or 0 (off):
 *   none, interruptible  every hour held (no table holds a grid's interruptions of a heavy load: it runs every hour);
 *   peaks_strike         off in an hour whose day-ahead price is at or above the strike, or that holds one of ERCOT's
 *                        four summer peak intervals (ERCOT rows; ercot_4cp_intervals);
 *   below_strike         runs in an hour whose price is below the strike; with no strike given, the strike is the row's
 *                        own k-th cheapest price of the window, k the load factor's share of its hours, and the load
 *                        runs at or below it (the cheapest share of the hours).
 * The load factor scales the energy and the cost alike, so the price per MWh is the load-weighted price of the hours it
 * runs. Each month is lib/datacenter.ts's monthsOfYear, over the flat load's own twelve whole months. */
const pmemo = new WeakMap<Files, Map<string, ProfileTwelve | null>>();
export function profileTwelve(dc: DC, f: Files, grid: string, region: string, x: Pick<SitingInputs, "profile" | "lf" | "strike">, cp?: CpFile): ProfileTwelve | null {
  let m = pmemo.get(f);
  if (!m) { m = new Map(); pmemo.set(f, m); }
  const k = `${grid}|${region}|${profileKey(x)}|${cp ? "cp" : ""}`;
  if (!m.has(k)) m.set(k, profileTwelveOnce(dc, f, grid, region, x, cp));
  return m.get(k) ?? null;
}
function profileTwelveOnce(dc: DC, f: Files, grid: string, region: string, x: Pick<SitingInputs, "profile" | "lf" | "strike">, cp?: CpFile): ProfileTwelve | null {
  const flat = twelveOf(dc, f, grid, region, "da");
  if (!flat) return null;
  const p = PROFILES[x.profile];
  const behind = f.index.grids[grid]?.std_hours_behind_utc ?? 0;
  const y0 = Number(flat.from.slice(0, 4)), y1 = Number(flat.to.slice(0, 4));
  const files = f.years(grid).filter((yf) => yf.year >= y0 && yf.year <= y1).sort((a, b) => a.year - b.year);
  const years = files.map((yf) => {
    const pr = dc.expand(yf, region, "da"), st = dc.monthStarts(yf.year);
    const win: boolean[] = pr.map(() => false);
    for (let m = 0; m < 12; m++) {
      const lab = `${yf.year}-${String(m + 1).padStart(2, "0")}`;
      if (lab < flat.from || lab > flat.to) continue;
      for (let i = st[m]; i < st[m + 1]; i++) win[i] = pr[i] !== null;
    }
    return { yf, pr, win };
  });
  const prices: number[] = [];
  for (const y of years) y.pr.forEach((v, i) => { if (y.win[i]) prices.push(v as number); });
  let strike = x.strike, atOrBelow = false;
  if (p.curtail === "below_strike" && strike === null) { strike = kth(prices, Math.round(x.lf * prices.length)); atOrBelow = true; }
  // the peak hours: ERCOT's four intervals of each summer held, as hours of the year files
  const peaks = p.curtail === "peaks_strike" && grid === "ercot" ? peakHours(cp, behind) : new Map<number, Set<number>>();
  let run = 0, lost = 0, held = 0, inPeaks = 0, cost = 0;
  const kept: { year: number; w: number[]; win: boolean[] }[] = [];
  for (const y of years) {
    const w = y.pr.map((v, i) => {
      const pk = peaks.get(y.yf.year)?.has(i) ?? false;
      if (v !== null && pk && y.win[i]) inPeaks++;
      return ruleWeight(p.curtail, v, pk, strike, atOrBelow);
    });
    kept.push({ year: y.yf.year, w, win: y.win });
    for (const r of dc.monthsOfYear(y.yf.year, y.pr, w)) {
      if (r.m < flat.from || r.m > flat.to) continue;
      held += r.held; lost += r.down; run += r.energy; cost += r.cost;
    }
  }
  return { per: run > 0 ? cost / run : NaN, from: flat.from, to: flat.to, run, lost, held, strike, peaks: inPeaks, atOrBelow, weights: kept };
}
/** The profile's figure for a row: a hub or zone's own; a node's is its hub's (HB_HUBAVG) plus its mean daily basis, the
 * same basis as the flat figure (node_basis_daily is daily: no hour of a node is held for twelve months). */
export type ProfileCell = { t: ProfileTwelve; per: number; basis?: number; daily: boolean } | { why: string };
export function profileCell(dc: DC, f: Files, r: Row, x: Pick<SitingInputs, "profile" | "lf" | "strike">, cp?: CpFile): ProfileCell {
  if (r.blank) return { why: r.blank.why };
  const never = "The load does not run in any hour of the window at this strike.";
  if (r.kind === "node") {
    const e = energyCell(dc, f, r);
    if (!e.node) return { why: e.why ?? "not held" };
    const t = profileTwelve(dc, f, "ercot", NODE_HUB, x, cp);
    if (!t) return { why: `Twelve whole months of day-ahead prices are not held for ${NODE_HUB}.` };
    if (!Number.isFinite(t.per)) return { why: never };
    return { t, per: t.per + e.node.basis, basis: e.node.basis, daily: true };
  }
  const t = profileTwelve(dc, f, r.grid, r.region, x, cp);
  if (!t) return { why: `Twelve whole months of day-ahead prices in a row are not held for ${r.region}.` };
  if (!Number.isFinite(t.per)) return { why: never };
  return { t, per: t.per, daily: false };
}
/** The inputs a profile's figure depends on, as they stand in its check key. */
export const profileKey = (x: Pick<SitingInputs, "profile" | "lf" | "strike">) => `profile=${x.profile}&lf=${x.lf}&strike=${x.strike ?? "row"}`;
export function profileOfKey(s: string): Pick<SitingInputs, "profile" | "lf" | "strike"> | null {
  const q = Object.fromEntries(new URLSearchParams(s));
  if (!(PROFILE_ORDER as string[]).includes(q.profile)) return null;
  const lf = Number(q.lf), strike = q.strike === "row" ? null : Number(q.strike);
  return Number.isFinite(lf) && (strike === null || Number.isFinite(strike)) ? { profile: q.profile as ProfileId, lf, strike } : null;
}

// ---------------------------------------------------------------------------------------------------------------------
// transmission and the four peaks (session 703): ERCOT's four-peak charge for the load; elsewhere not held
// ---------------------------------------------------------------------------------------------------------------------

/** The Commission's wholesale transmission rate (the postage stamp rate), USD per kW of four-peak demand a year. */
export type Rate = { year: string; value: number };
/** The newest approved rate of the matrix rows (matrix A where a year has two), as "Your load"'s four-peak block takes it
 * (app/cost-of-power/model.ts): texas_transmission_matrix, through data/datacenter/texas_delivery.json. */
export function newestRate(rows: { quantity: string; status: string; matrix: string; year: string; value: number }[]): Rate | null {
  const r = rows.filter((x) => x.quantity === "postage_stamp_rate" && x.status === "approved" && x.matrix !== "B").sort((a, b) => a.year.localeCompare(b.year)).at(-1);
  return r ? { year: r.year, value: r.value } : null;
}
/** A row's four-peak charge, USD per MWh of the load's energy: the rate times the load's demand in the four intervals of
 * the newest summer held, over the energy it uses in a year. A load's demand in an interval is its draw while running
 * times the share of the interval's hour it runs, and its energy is its draw times the hours it runs, so the draw cancels:
 * USD per MWh = rate x 1,000 x share / hours run a year.
 *   firm        the load's full share: it runs in all four intervals (share 1);
 *   curtailing  a load off for those intervals: the weights of the four intervals' hours under the rule "off at the four
 *               peaks" (ruleWeight), computed, not assumed;
 *   own         the profile's own weights in those hours (its rule and strike, the strike of the window's twelve months).
 * Hours run a year: the profile's hours over its twelve months (ProfileTwelve.run). A node is charged as its hub's hours
 * (HB_HUBAVG; node_basis_daily is daily). */
export type CpCharge = { year: number; rate: Rate; hours: number; share: number | null; firm: number; curtailing: number | null; own: number | null;
  intervals: { ts: string; local: string; w: number | null }[]; region: string;
  /** chain 1010, SIT-01: set when Texas's rule for a large new load decided the charge (own and firm are then the same, and no "off" figure is held) */
  rule?: { minMw: number; floor: number; factor: number; note: string; url: string } };
/** Chain 1010, SIT-01 (an OWNER item): data/siting/tx_wires_rule.json, typed by hand. Texas's rule on what a large new
 * load pays its wires company (PUCT Project 58000): the day adopted, the day in effect, the size it starts at and the
 * share of the contracted peak the load pays on at least, with the order's address. While any of them is null no rule
 * is applied and no note is printed (the chain that wrote this read no document stating them). `utility_set` names the
 * ERCOT load zones of a city-owned or cooperative utility, which sets its own delivery charges. */
export type TxWiresRule = { project: string; adopted: string | null; effective: string | null; min_mw: number | null; floor_share: number | null; url: string | null;
  not_read?: string; utility_set?: Record<string, string> };
export const UTILITY_SET_WORDS = "set by the city or cooperative utility";
/** Chain 1010, Part 2 (SIT-15): what a reader is told of each of those four zones, on its row of the All grids tab and
 * beside the headline of "Your load" when the load is in one. */
export const UTILITY_ZONE_WORDS = "A city or cooperative utility's zone. It is not open to retail choice: a load there pays the utility's own rate.";
/** The city-owned or cooperative utility whose load zone an ERCOT region is, or null. */
export const utilityZone = (f: Pick<Files, "txRule">, region: string): string | null => f.txRule?.utility_set?.[region] ?? null;
/** The rule as typed, when it is typed whole: the four figures and the order's address. */
export function txRuleOn(f: Pick<Files, "txRule">): { project: string; adopted: string; effective: string; minMw: number; floor: number; url: string } | null {
  const t = f.txRule;
  if (!t || !t.adopted || !t.effective || !t.url || t.min_mw === null || t.floor_share === null || !(t.min_mw > 0) || !(t.floor_share > 0 && t.floor_share <= 1)) return null;
  return { project: t.project, adopted: t.adopted, effective: t.effective, minMw: t.min_mw, floor: t.floor_share, url: t.url };
}
const MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const dayWords = (iso: string) => `${Number(iso.slice(8, 10))} ${MONTH_NAMES[Number(iso.slice(5, 7)) - 1]} ${iso.slice(0, 4)}`;
/** The rule's note, in the owner's words, or null while the rule is not typed. */
export function txRuleNote(f: Pick<Files, "txRule">): string | null {
  const t = txRuleOn(f);
  if (!t) return null;
  const pct = 100 * t.floor;
  return `Texas adopted this rule on ${dayWords(t.adopted)} (Project ${t.project}), effective ${dayWords(t.effective)}. A new load of ${t.minMw.toLocaleString("en-US")} MW or more pays its wires company on at least ${Number.isInteger(pct) ? pct : pct.toFixed(1)} percent of its contracted peak.`;
}
/** data/siting/tariffs.json (warehouse/derived/siting_page.py, from utility_large_load_tariffs; session 3764): each
 * utility's filed large-load schedules by EIA id, every figure as printed with its page, the filing and its status; held
 * lists the EIA ids of schedules held for a license (ruling 4 of 6 November 2026), whose figures are not in the file. */
export type TariffFigure = { variable: string; value: number; unit: string; page: string; printed: string };
export type TariffSchedule = { entity: string; utility: string; schedule: string; effective: string; status: string; grid: string; state: string; sheet: string;
  commission: string; docket: string; document: string; url: string; min_bill: string; term: string; notes: string; figures: TariffFigure[] };
export type TariffFile = { table: string; built: string; held: string[]; utilities: Record<string, TariffSchedule[]> };
/** data/siting/conn_rules.json (from large_load_connection_rules; session 3764): by grid, each step an operator's or a
 * commission's document states, with its duration as printed, newest document first. */
export type ConnRuleStep = { document: string; date: string; step: string; duration: string; unit: string; mw: string; page: string; section: string; printed: string; url: string };
export type ConnRulesFile = { table: string; built: string; grids: Record<string, ConnRuleStep[]> };
/** The per-kW delivery figure a schedule prints, in the order a transmission-voltage load would read it. */
const TARIFF_KW = ["demand_charge_transmission", "demand_charge", "grid_charge_transmission", "demand_charge_summer", "demand_charge_distribution"];
/** Session 3764: a non-ERCOT row's transmission cell from its utility's filed schedule, when one is held: the per-kW figure
 * as printed, the filing in the hover; "licensed source needed" for a schedule held for a license. Words only: a per-kW
 * month charge is not a USD per MWh, so the cell draws no figure into the all-in. */
export function tariffWords(f: Files, r: Row): { why: string; words: string } | null {
  const uc = utilityCell(f, r);
  if ("why" in uc || !uc.u || !f.tariffs) return null;
  const num = uc.u.number;
  if (f.tariffs.held.includes(num)) return { why: `${uc.u.utility}'s filed large-load schedule is held for a license: its only readable copy is on a host whose terms ask written permission, so its figures are not shown (${f.tariffs.table}).`, words: "licensed source needed" };
  const ts = (f.tariffs.utilities[num] ?? []).filter((x) => x.figures?.length);
  if (!ts.length) return null;
  // the adopted schedule first, newest first within a status (the file is newest first)
  const t = ts.find((x) => x.status === "adopted") ?? ts[0];
  const kw = TARIFF_KW.map((v) => t.figures.find((x) => x.variable === v)).find(Boolean);
  const figs = t.figures.map((x) => `${x.printed} (page ${x.page})`).join("; ");
  const status = t.status === "adopted" ? "" : ` (${t.status})`;
  const why = `${t.utility}, ${t.schedule}${status}, effective ${t.effective}: ${figs}. ${t.commission}${t.docket ? `, ${t.docket}` : ""}; ${t.document}, ${t.url}.${t.notes ? ` ${t.notes}` : ""} A per-kW month charge, not a USD per MWh: it is not added to the all-in (${f.tariffs.table}).`;
  return { why, words: kw ? `$${kw.value.toFixed(kw.value < 1 ? 3 : 2)}/kW-mo${status}` : `tariff filed${status}` };
}
/** Session 3764: the steps an operator's or a commission's documents state for connecting a large load in the row's grid,
 * those with a duration first, as one hover line; null when none is held (conn_rules.json). */
export function filedSteps(f: Files, r: Row): string | null {
  const g = f.connRules?.grids[r.grid];
  if (!g?.length) return null;
  const timed = g.filter((x) => x.duration).slice(0, 4);
  const lines = (timed.length ? timed : g.slice(0, 3)).map((x) => `${x.step}${x.duration ? `: ${x.duration} ${x.unit}` : ""} (${x.document}, ${x.page ? `page ${x.page}` : x.section})`);
  return `What the documents held state for ${GRID_NAMES[r.grid]} (${f.connRules?.table}): ${lines.join("; ")}.`;
}
export function cpCharge(dc: DC, f: Files, r: Row, x: Pick<SitingInputs, "profile" | "lf" | "strike"> & { mw?: number }): CpCharge | { why: string; words: string } {
  // the owner's yes of 30 November 2026, item 2: a grid whose prices alone are held keeps its tariffs, which are public filings
  if (r.blank && r.blank.words !== "license needed") return { why: r.blank.why, words: r.grid === "miso" ? "paused" : "not held" };
  // chain 1010, SIT-01: the load zone of a city-owned or cooperative utility. It sets its own delivery charges, and none
  // of its schedules is held, so the Commission's rate is not drawn as what a load there pays.
  const setBy = r.grid === "ercot" && r.kind !== "node" ? f.txRule?.utility_set?.[r.region] : undefined;
  if (setBy) return { why: `${r.region} is ${setBy}'s load zone. A city-owned or cooperative utility sets its own delivery charges for a large load, and none of its schedules is held (the Commission's rate, texas_transmission_matrix, is drawn for the other ERCOT rows).`, words: UTILITY_SET_WORDS };
  if (r.grid !== "ercot") return tariffWords(f, r) ?? { why: `The transmission and delivery charge a large load pays in ${GRID_NAMES[r.grid]} is set by its utility's large-load tariff, and no such tariff of the row's utility is held in the warehouse. Only ERCOT's four-peak charge is held (ercot_4cp_intervals, at the Commission's rate).`, words: "not held" };
  const rate = f.rate;
  if (!rate) return { why: "The Commission's approved postage stamp rate is not in the page's files (texas_transmission_matrix).", words: "not held" };
  const summer = [...(f.cp?.summers ?? [])].filter((s) => s.intervals.length === 4).at(-1);
  if (!summer) return { why: "ercot_4cp_intervals holds no whole summer.", words: "not held" };
  const region = r.kind === "node" ? NODE_HUB : r.region;
  if (r.kind === "node" && !energyCell(dc, f, r).node) return { why: energyCell(dc, f, r).why ?? "not held", words: "not held" };
  const t = profileTwelve(dc, f, "ercot", region, x, f.cp);
  if (!t || t.run <= 0) return { why: `Twelve whole months of day-ahead prices in a row are not held for ${region}, or the load never runs.`, words: "not held" };
  const behind = f.index.grids.ercot?.std_hours_behind_utc ?? 6;
  const p = PROFILES[x.profile];
  const files = new Map(f.years("ercot").map((yf) => [yf.year, yf]));
  const at = (ts: string, curtail: Curtail): number | null => {
    const { y, i } = hourOf(ts, behind), yf = files.get(y);
    if (!yf) return null;
    const v = dc.expand(yf, region, "da")[i];
    if (v === null || v === undefined) return null;
    return ruleWeight(curtail, v, true, curtail === p.curtail ? t.strike : null, t.atOrBelow);
  };
  const own = summer.intervals.map((iv) => at(iv.ts, p.curtail));
  const off = summer.intervals.map((iv) => at(iv.ts, "peaks_strike"));
  const mean = (ws: (number | null)[]) => (ws.every((w) => w !== null) ? (ws as number[]).reduce((a, w) => a + w, 0) / ws.length : null);
  const hours = (t.run * 8760) / t.held;  // hours run in a year of 8,760 hours held
  const per = (share: number | null) => (share === null ? null : (rate.value * 1000 * share) / hours);
  const share = mean(own);
  const intervals = summer.intervals.map((iv, k) => ({ ts: iv.ts, local: iv.local, w: own[k] }));
  // chain 1010, SIT-01: Texas's rule for a large new load, when it is typed (txRuleOn) and the load is of its size. The
  // load pays on its own draw or on the floor's share of its contracted peak, whichever is greater, in every month: the
  // rate over the hours it runs, times the greater of 1 and the floor over the load factor. Being off in the four
  // intervals saves nothing, so no "off" figure is held. The load factor here is the load's draw while it runs over
  // its size: the reader's load factor, or 1 for a profile that draws its whole size while it runs (yearOf's rule).
  const ruled = txRuleOn(f);
  if (ruled && x.mw !== undefined && x.mw >= ruled.minMw) {
    const draws = p.curtail === "below_strike" ? 1 : x.lf, factor = Math.max(1, ruled.floor / draws), v = (per(1) as number) * factor;
    return { year: summer.year, rate, hours, share, firm: v, curtailing: null, own: v, intervals, region,
      rule: { minMw: ruled.minMw, floor: ruled.floor, factor, note: txRuleNote(f) as string, url: ruled.url } };
  }
  return { year: summer.year, rate, hours, share, firm: per(1) as number, curtailing: per(mean(off)), own: per(share), intervals, region };
}
/** The grids with no capacity market and no capacity charge: their capacity part is zero by market design, with why
 * (session 703). Chain 1010, SIT-10: ERCOT alone. California and SPP stood here too and were counted as zero, which a
 * load there does not pay: its capacity is bought by contract (CONTRACT_CAPACITY below). */
export const NO_CAPACITY_MARKET: Record<string, string> = {
  ercot: "ERCOT is an energy-only market: it has no capacity market and no capacity charge.",
};
/** Chain 1010, SIT-10: the grids with no capacity market whose loads still pay for capacity, bought by contract. No
 * public price of those contracts is held, so the cell prints "bought by contract", has no value (it sorts as missing)
 * and the row has no all-in figure: the cost is real and is not zero. */
export const CONTRACT_WORDS = "bought by contract";
export const CONTRACT_CAPACITY: Record<string, string> = {
  caiso: "California has no capacity market, and capacity is still paid for: each supplier of load buys resource adequacy in bilateral contracts and passes the cost on. It is not zero. No public price of those contracts is held, so this cell has no figure and the row has no all-in figure.",
  spp: "SPP has no capacity market, and capacity is still paid for: each load-serving entity meets its planning reserve with its own plants or by contract and passes the cost on. It is not zero. No public price of it is held, so this cell has no figure and the row has no all-in figure.",
};
/** A published benchmark of the contracts' price, for the hover alone, typed by hand with its address once it has been
 * read: USD per kW-month, the year it is for, the publisher's name for it. Null: none is typed. (The owner's list of
 * chain 1010 gives "about USD 13.85 per MWh for a flat load at California's 2026 benchmark"; that chain read no
 * benchmark, so it typed none.) Never added to the all-in figure: a benchmark is not what a load's supplier paid. */
export type ContractBenchmark = { year: number; usd_per_kw_month: number; name: string; url: string };
export const CONTRACT_BENCHMARK: Record<string, ContractBenchmark | null> = { caiso: null, spp: null };
/** The hover of a "bought by contract" cell: why, and, where a benchmark is typed, what it comes to for a flat load by
 * the page's own rule (USD per kW-month x 12,000 is USD per MW a year; a flat load runs 8,760 hours). */
export function contractWords(grid: string, b: ContractBenchmark | null = CONTRACT_BENCHMARK[grid] ?? null): string {
  const why = CONTRACT_CAPACITY[grid] ?? "";
  if (!b) return why;
  const place = grid === "caiso" ? "California's" : `${GRID_NAMES[grid] ?? grid}'s`;
  return `${why} For scale: about USD ${((b.usd_per_kw_month * 12000) / 8760).toFixed(2)} per MWh for a flat load at ${place} ${b.year} benchmark (${b.name}, USD ${b.usd_per_kw_month} per kW-month, times 12,000 over 8,760 hours; ${b.url}). A benchmark, not a price any load paid, and not counted in the all-in figure.`;
}
/** A row's all-in figure: the profile's energy, its transmission and its capacity, each held or zero by design. */
export function allInCell(dc: DC, f: Files, r: Row, x: Pick<SitingInputs, "profile" | "lf" | "strike"> & { mw?: number }): { v: number; parts: Record<string, number> } | { missing: string; words: string } {
  const e = profileCell(dc, f, r, x, f.cp);
  const energy: Part = "why" in e ? { missing: e.why } : { v: e.per };
  const c = cpCharge(dc, f, r, x);
  const transmission: Part = "why" in c ? { missing: c.why } : c.own === null ? { missing: "the load's hours in the four intervals are not held" } : { v: c.own };
  const cc = capacityCell(f, r, x);
  const capacity: Part = "zero" in cc ? { v: 0, zero: cc.zero } : "held" in cc ? { missing: `the zone's capacity price is in ${cc.held.table}, internal`, words: "license needed" } : { missing: cc.why, words: cc.words };
  const a = allIn({ energy, transmission, capacity });
  if ("missing" in a) return a;
  return { v: a.v, parts: { energy: (energy as { v: number }).v, transmission: (transmission as { v: number }).v, capacity: 0 } };
}

// ---------------------------------------------------------------------------------------------------------------------
// capacity (session 704): the latest cleared capacity price for the row's zone, held internal; none where no market
// ---------------------------------------------------------------------------------------------------------------------

/** What data/siting/capacity.json holds of the capacity tables (warehouse/derived/siting_page.py): for each market, its
 * newest delivery period and auction and the zones it priced, and the license, with no price. The tables are internal
 * (iso_all_capacity_prices, pjm_rpm_capacity_prices: the publishers' terms bar republishing) and the repository is
 * public, so no price of them is written into the site's files; the figure is computed where the tables are held
 * (siting_page.py --internal) and drawn here as "license needed", session 408's rule. */
export type CapMarket = { market: string; table: string; license: string; unit: string; period_start: string; period_end: string; auction: string; zones: string[] };
export type CapFile = { built: string; tables: string[]; markets: Record<string, CapMarket> };
/** The capacity zone each row settles in, by grid: the zone's own entity where the newest auction priced it, else the
 * grid's system-wide price. MISO's hubs to their local resource zones; New York's zones to their localities; PJM's one
 * row to the RTO's price. */
export const CAPACITY_MARKET: Record<string, string> = { pjm: "pjm_bra", isone: "isone_fca", miso: "miso_pra", nyiso: "nyiso_icap_spot" };
const NY_LOCALITY: Record<string, string> = { "N.Y.C.": "NYC", LONGIL: "LI", "HUD VL": "G-J Locality", MILLWD: "G-J Locality", DUNWOD: "G-J Locality" };
const MISO_ZONE: Record<string, string> = { "MINN.HUB": "Z1", "ILLINOIS.HUB": "Z4", "INDIANA.HUB": "Z6", "MICHIGAN.HUB": "Z7", "ARKANSAS.HUB": "Z8", "LOUISIANA.HUB": "Z9", "TEXAS.HUB": "Z9", "MS.HUB": "Z10" };
const ISONE_ZONE: Record<string, string> = { ".Z.NEMASSBOST": "NEMA/Boston", ".Z.SEMASS": "SEMA/RI", ".Z.RHODEISLAND": "SEMA/RI", ".Z.MAINE": "NNE", ".Z.NEWHAMPSHIRE": "NNE", ".Z.VERMONT": "NNE" };
export function capacityZone(r: Pick<Row, "grid" | "region">, m: CapMarket | undefined): { entity: string; own: boolean } | null {
  if (!m) return null;
  const has = (z: string) => m.zones.includes(`${r.grid}:${z}`);
  const pick = (z: string | undefined, sys: string) => (z && has(z) ? { entity: `${r.grid}:${z}`, own: true } : has(sys) ? { entity: `${r.grid}:${sys}`, own: false } : null);
  if (r.grid === "nyiso") return pick(NY_LOCALITY[r.region] ?? "NYCA", "NYCA");
  if (r.grid === "miso") return pick(MISO_ZONE[r.region], "ERZ");
  if (r.grid === "isone") return pick(ISONE_ZONE[r.region], "System-wide");
  if (r.grid === "pjm") return pick("RTO", "RTO");
  return null;
}
/** The rule of conversion, for the tip and the offline computation: a capacity price in USD per MW-day is times 365, in
 * USD per kW-month times 12,000, to USD per MW a year; a load is charged on its demand at the grid's peak, taken as its
 * draw while running (the peak hours of PJM, ISO-NE, MISO and NYISO are not held, so a load is taken to run at them), and
 * that over the MWh it uses a year is USD per MW a year over its hours run a year. An interruptible load pays on its firm
 * demand only, which its utility's interruptible tariff sets; those tariffs are not held. */
export const CAPACITY_RULE = "A price in USD per MW-day is times 365, in USD per kW-month times 12,000, to USD per MW a year; the load is charged on its demand at the grid's peak, taken as its draw while running (no grid's peak hours are held here), so per MWh it is that over the hours it runs a year.";
export type CapacityCell = { zero: string } | { held: { table: string; market: CapMarket; entity: string; own: boolean } } | { why: string; words: string };
export function capacityCell(f: Files, r: Row, x: Pick<SitingInputs, "profile">): CapacityCell {
  if (NO_CAPACITY_MARKET[r.grid]) return { zero: NO_CAPACITY_MARKET[r.grid] };
  if (CONTRACT_CAPACITY[r.grid]) return { why: contractWords(r.grid), words: CONTRACT_WORDS };  // chain 1010, SIT-10: a cost, not a zero
  const m = f.cap?.markets[CAPACITY_MARKET[r.grid] ?? ""];
  const z = capacityZone(r, m);
  if (!m || !z) return { why: `No capacity price is held for ${r.region} (${GRID_NAMES[r.grid]}).`, words: "not held" };
  if (PROFILES[x.profile].interruptible) return { why: `An interruptible load pays capacity on its firm demand only, which its utility's interruptible tariff sets; no such tariff is held. The zone's price is held (${m.table}, ${m.auction}, internal).`, words: "not held" };
  return { held: { table: m.table, market: m, entity: z.entity, own: z.own } };
}

// ---------------------------------------------------------------------------------------------------------------------
// time to connect (session 705): how long a generator took to connect in the grid, and the large-load path
// ---------------------------------------------------------------------------------------------------------------------

/** data/siting/connect.json (warehouse/derived/siting_page.py, from lbnl_interconnection_queue): by grid, the median
 * months from queue entry to commercial operation of the requests that came online in the last three whole years the
 * file holds, with the quartiles and the count. A grid with fewer than `min_n` such requests has no median. */
export type ConnectGrid = { n: number; median: number | null; p25: number | null; p75: number | null };
export type ConnectFile = { table: string; built: string; vintage: string; from: number; to: number; min_n: number; grids: Record<string, ConnectGrid> };
/** The rules in motion for large loads by grid (data/datacenter/rules.json, "Your load"'s own file; large_load_rules). */
export type RuleRow = { date: string; regulator: string; docket: string; status_class: string; read: string | null; url: string; topic: string };
export type RulesFile = { as_of: string; grids: Record<string, { state: string; rows?: RuleRow[] }> };
/** ERCOT's large-load reports (data/large_load_status.json, ercot_large_load_status). */
export type LoadStatus = { table: string; reports: { day: string; document: string; url: string; approved: number | null; month_as_written?: string }[] };
/** The large-load waits measured by stage (data/datacenter/how_soon.json, from large_load_waits, internal). */
export type WaitsFile = { grids: Record<string, { state: string; stages?: { interval: string; measured?: { n: number; form: string } }[] }> };
export type ConnectCell = {
  gen: (ConnectGrid & { from: number; to: number; vintage: string }) | { why: string };
  rule: RuleRow | null; ruleWhy: string;
  /** session 3764: the steps the documents held state for the grid (conn_rules.json), one hover line, or null */
  filed: string | null;
  status: { approved: number; day: string; document: string; url: string } | null;
  wait: { held: string } | { why: string };
};
export function connectCell(f: Files, r: Row): ConnectCell {
  const c = f.connect, g = c?.grids[r.grid];
  const gen = !c ? { why: "The interconnection queue file is not in the tab's files." }
    : !g || g.median === null ? { why: `Fewer than ${c.min_n} requests in ${GRID_NAMES[r.grid]} came online from ${c.from} to ${c.to} with both dates in Berkeley Lab's file (${g?.n ?? 0}): no median.` }
      : { ...g, from: c.from, to: c.to, vintage: c.vintage };
  const rg = f.rules?.grids[r.grid];
  const decided = (rg?.rows ?? []).filter((x) => x.status_class === "decided").sort((a, b) => b.date.localeCompare(a.date));
  const rule = decided[0] ?? null;
  const ruleWhy = rg?.state === "paused" ? "MISO is paused while its terms are reviewed: no rule is read for it."
    : rule ? "" : `No decided large-load rule for ${GRID_NAMES[r.grid]} is among the rules held (large_load_rules, as of ${f.rules?.as_of ?? "not held"}): ${(rg?.rows ?? []).length} open or undated.`;
  const rep = r.grid === "ercot" ? [...(f.status?.reports ?? [])].filter((x) => x.approved !== null).sort((a, b) => a.day.localeCompare(b.day)).at(-1) : undefined;
  const status = rep ? { approved: rep.approved as number, day: rep.day, document: rep.document, url: rep.url } : null;
  const w = f.waits?.grids[r.grid];
  const wait = w?.state === "measured" ? { held: `Measured waits by stage are held for ${GRID_NAMES[r.grid]} (large_load_waits, internal: ${(w.stages ?? []).filter((s) => s.measured && s.measured.n > 0).length} stages measured); computed, and drawn as "license needed".` }
    : { why: `No large-load wait is measured for ${GRID_NAMES[r.grid]} (large_load_waits): ${w?.state ?? "not held"}.` };
  return { gen, rule, ruleWhy, status, wait, filed: filedSteps(f, r) };
}

// ---------------------------------------------------------------------------------------------------------------------
// headroom (session 706): demand growth, generation coming in the next twelve months, capacity against the peak
// ---------------------------------------------------------------------------------------------------------------------

/** "Your load"'s copy of eia930_demand_growth (data/demand_growth.json, lib/demandgrowth.ts's DemandFile), as the tab
 * reads it: each balancing authority's mean demand by month and year, the last whole year's peak. */
export type DemandYears = { ytd_through: string; last_year: number; areas: Record<string, { name: string; years: Record<string, Record<string, number>> }> };
/** data/siting/headroom.json (warehouse/derived/siting_page.py): planned generators by grid from eia860m_planned_generators
 * (the twelve months after the table's vintage month, by EIA status), and the installed capacity of the grids that are
 * whole states (eia_state_capacity_annual). */
export type HeadroomFile = {
  built: string; planned_table: string; vintage: string; from: string; to: string;
  planned: Record<string, { construction_mw: number; construction_n: number; approved_mw: number; approved_n: number; other_mw: number; other_n: number }>;
  capacity_table: string; capacity: Record<string, { states: string[]; year: number; mw: number }>;
  /** session 718: each grid's peak against its balancing authority's generators (grid_peak_vs_capacity, chain 043) */
  peak_capacity_table?: string;
  /** session 728: a zone's own demand growth, its EIA-930 sub-region's mean hourly demand in the newest whole year
   * held against the year before (eia930_subba_demand_hourly_<year>), for the rows whose zone EIA-930 names */
  zones?: { table: string; year: number; prior: number; rows: Record<string, { subba: string; name: string; year: number; prior: number; mean_mw: number; prior_mean_mw: number; hours: number; prior_hours: number; pct: number }> };
  peak_capacity?: Record<string, { year: number; peak_mw: number; capacity_mw: number; over_peak_pct: number; solar_mw: number; wind_mw: number; storage_mw: number; list: string; states: string; split_states: string }>;
  /** session 1027 (chain 071): ERCOT's planning reserve margin, its CDR report's first summer after the build's day at the
   * peak load and peak net load hours, and the report's first season below zero (ercot_cdr_reserve_margins) */
  reserve?: { table: string; as_of: string; report: string; vintage: string; retrieved: string; first: string; last: string;
    grids: Record<string, { start: string; peak: ReserveAt; net: ReserveAt | null; first_below_zero: (ReserveAt & { start: string }) | null }> };
  /** session 2923 (chain 153): generation with a signed interconnection agreement and no operation date, by grid, at the
   * queue's end (interconnection_agreements_by_grid, Berkeley Lab's Queued Up) */
  signed?: { table: string; queue_end: string; grids: Record<string, { mw_signed: number; projects_signed: number; active_mw: number; active_projects: number; signed_share_pct: number }> };
  /** session 2958 (chain 157): the active interconnection queue at each ISO's own snapshot (iso_queue_snapshot_summary),
   * CAISO, ERCOT and SPP; `held` the grids whose queue tables are held whole for a license */
  queue?: { table: string; grids: Record<string, { active_mw: number; active_count: number; snapshot: string }>; held: string[] };
  /** session 3785 (chain 212): the revision of each ISO's own forecast summer peak for `year`, the newest FERC-714 filing
   * (`report_year`) less the filing before (ferc714_forecast_growth, summer_peak_revision_1y_mw and _pct) */
  forecast?: { table: string; report_year: number; prior_report_year: number; year: number; grids: Record<string, { respondent: string; summer_mw: number; summer_pct: number | null }> };
  /** session 3802 (chain 215): the grid operators' own reserve margin assessments (iso_reserve_margin_reports, session
   * 3798's registry), the newest document of each grid with its figures as printed and their pages */
  reserve_reports?: { table: string; grids: Record<string, { document: string; period: string; source_url: string; figures: Record<string, number>; pages: Record<string, string> }> };
};
export type ReserveAt = { label: string; x_hour: number; pct: number; capacity_mw: number; firm_peak_mw: number };
export const BA_OF: Record<string, string> = { ercot: "ERCO", caiso: "CISO", nyiso: "NYIS", isone: "ISNE", spp: "SWPP", miso: "MISO", pjm: "PJM" };
/** The calendar hours of a month label. */
const hoursOfMonth = (m: string) => daysIn(m) * 24;
const monthBack = (m: string, k: number) => {
  const d = new Date(Date.UTC(Number(m.slice(0, 4)), Number(m.slice(5, 7)) - 1 - k, 1));
  return `${d.getUTCFullYear()}-${String(d.getUTCMonth() + 1).padStart(2, "0")}`;
};
/** Demand growth: the mean demand of the last twelve months the file holds over the twelve before, from the monthly
 * means weighted by each month's hours. Null when a month of the 24 is not held. */
export type Growth = { pct: number; mw: number; before: number; from: string; to: string; ba: string };
export function demandGrowth(d: DemandYears | undefined, grid: string): Growth | { why: string } {
  const ba = BA_OF[grid], a = ba ? d?.areas[ba] : undefined;
  if (!d || !a) return { why: `No EIA-930 demand is held for ${GRID_NAMES[grid]}.` };
  const mean = (end: string) => {
    let s = 0, h = 0;
    for (let k = 0; k < 12; k++) {
      const m = monthBack(end, k), v = a.years[m.slice(0, 4)]?.[`avg_demand_mw_m${m.slice(5, 7)}`];
      if (v === undefined) return null;
      s += v * hoursOfMonth(m); h += hoursOfMonth(m);
    }
    return s / h;
  };
  const to = d.ytd_through, now = mean(to), before = mean(monthBack(to, 12));
  if (now === null || before === null) return { why: `Twenty-four months of EIA-930 demand ending ${to} are not all held for ${a.name}.` };
  return { pct: 100 * (now / before - 1), mw: now, before, from: monthBack(to, 11), to, ba };
}
/** The grid's installed capacity against its last whole year's peak, for a grid that is whole states; else why. */
/** Session 718: the grid's net summer capacity over its last whole year's peak, percent above it, from
 * grid_peak_vs_capacity (the data machine's, by each generator's balancing authority: every grid, no state mapped);
 * before that table, session 706's whole states (NYISO and ISO-NE only). `pct` is capacity over peak less 100. */
export function capacityOverPeak(d: DemandYears | undefined, h: HeadroomFile | undefined, grid: string): { pct: number; mw: number; peak: number; year: number; peakYear: number; states: string[]; table: string; parts?: { solar: number; wind: number; storage: number }; split?: string } | { why: string } {
  const pc = h?.peak_capacity?.[grid];
  if (pc) return { pct: pc.over_peak_pct, mw: pc.capacity_mw, peak: pc.peak_mw, year: pc.year, peakYear: pc.year, states: pc.states.split(/[;,]\s*/).filter(Boolean), table: h!.peak_capacity_table ?? "grid_peak_vs_capacity",
    parts: { solar: pc.solar_mw, wind: pc.wind_mw, storage: pc.storage_mw }, split: pc.split_states };
  const c = h?.capacity[grid], a = d?.areas[BA_OF[grid] ?? ""];
  if (!c) return { why: `${GRID_NAMES[grid]} is not a set of whole states, so the state capacity table (eia_state_capacity_annual) cannot be read as its own. Reserve margins by zone are not held.` };
  const peak = a?.years[String(d!.last_year)]?.peak_demand_mw;
  if (!peak) return { why: `${GRID_NAMES[grid]}'s peak demand of ${d?.last_year} is not held.` };
  return { pct: (100 * c.mw) / peak - 100, mw: c.mw, peak, year: c.year, peakYear: d!.last_year, states: c.states, table: "eia_state_capacity_annual" };
}

/** Session 2923 (chain 153): the grid's generation with a signed interconnection agreement, not yet operating, at the
 * queue's end (interconnection_agreements_by_grid); else why. */
export function signedGeneration(h: HeadroomFile | undefined, grid: string) {
  const s = h?.signed, g = s?.grids[grid];
  if (!s || !g) return { why: `No count of ${GRID_NAMES[grid]}'s generation with a signed interconnection agreement is in the page's files (interconnection_agreements_by_grid).` };
  return { ...g, table: s.table, queue_end: s.queue_end };
}
/** Session 3802 (chain 215): the grid operator's own reserve margin assessment, where the ERW holds one (the CAISO's
 * summer assessment); null where it holds none (ERCOT's is its CDR, reserveMargin). */
export function reserveReport(h: HeadroomFile | undefined, grid: string) {
  const r = h?.reserve_reports, g = r?.grids[grid];
  if (!r || !g || g.figures.prm_achieved_pct === undefined) return null;
  return { ...g, table: r.table };
}
/** Session 3785 (chain 212): how the grid's own FERC-714 forecast of its summer peak moved between its last two filings,
 * for the year five years after the newer one's report year; else why. */
export function forecastRevision(h: HeadroomFile | undefined, grid: string) {
  const f = h?.forecast, g = f?.grids[grid];
  if (!f || !g) return { why: `No FERC-714 forecast revision of ${GRID_NAMES[grid]}'s own summer peak is in the page's files (ferc714_forecast_growth).` };
  return { ...g, table: f.table, report_year: f.report_year, prior_report_year: f.prior_report_year, year: f.year };
}
/** Session 2958 (chain 157): the grid's active interconnection queue at its ISO's own snapshot; else why and its words. */
export function queueCell(h: HeadroomFile | undefined, grid: string) {
  const q = h?.queue, g = q?.grids[grid];
  if (q && g) return { ...g, table: q.table };
  if (q?.held.includes(grid)) return { why: `${GRID_NAMES[grid]}'s interconnection queue is held whole for a license (it needs the publisher's written permission), so its active MW is not drawn.`, words: "license needed" };
  return { why: `No interconnection queue of ${GRID_NAMES[grid]}'s own is in the page's files (iso_queue_snapshot_summary).`, words: "not held" };
}
/** Session 2923: a county row's delivery-only company (the wires utility EIA files apart, eia861_delivery_only), the
 * largest by energy delivered to industry, and its industrial delivery revenue per MWh across the state; else null. */
export function wiresUtility(f: Files, r: Row) {
  const dl = f.utility?.county?.[r.id]?.delivery, c = dl?.companies[0];
  if (!dl || !c || !(c.sales_mwh > 0)) return null;
  return { ...c, year: dl.year, table: dl.table, rev: c.revenue_usd / c.sales_mwh };
}

/** Session 1047 (chain 072): the NERC assessment area EIA-411 reports each grid under, named so where it is not the grid
 * alone (eia411_capacity_margins_annual's `node`). */
export const EIA411_AREA: Record<string, string> = { ercot: "TRE (ERCOT)", caiso: "WECC, the whole Western Interconnection, of which CAISO is a part",
  nyiso: "NPCC, New York and New England together", isone: "NPCC, New England and New York together", spp: "SPP", miso: "MISO", pjm: "PJM" };
/** Session 1027: the grid's planning reserve margin where a report of the grid's own is held (ERCOT's CDR); else why.
 * Session 1047: the why names EIA-411's area for the grid and why its figures are not drawn (docs/methods/siting.md). */
export function reserveMargin(h: HeadroomFile | undefined, grid: string) {
  const r = h?.reserve, g = r?.grids[grid];
  if (!r || !g) return { why: `No current planning reserve margin of ${GRID_NAMES[grid]}'s is held: the ERW holds ERCOT's own (its Capacity, Demand and Reserves report) and the CAISO's (its summer assessment) alone. EIA-411 (eia411_capacity_margins_annual) gives margins by NERC assessment area, ${GRID_NAMES[grid]}'s under ${EIA411_AREA[grid] ?? "no area"}, but its last release is of November 2016: its figures for the coming summer are projections made then, so they are not drawn as the grid's.` };
  return { ...g, report: r.report, vintage: r.vintage.slice(0, 10), table: r.table };
}

// ---------------------------------------------------------------------------------------------------------------------
// carbon (session 707): the eGRID subregion's generation-weighted CO2 rate; over the hours run where hourly is held
// ---------------------------------------------------------------------------------------------------------------------

/** data/siting/carbon.json (warehouse/derived/siting_page.py): from egrid_power_plants, each eGRID subregion's CO2 and
 * net generation summed over its plants, and PJM's over the plants eGRID places in PJM (ISORTO); and from
 * carbon_intensity_hourly (intensity_demand, kg CO2 per MWh, as "Your load" reads it) each priced grid's hours of the
 * years the price window covers, in the grid's standard time as the price files are. */
export type CarbonArea = { co2_tons: number; gen_mwh: number; plants: number; plants_no_co2: number };
export type CarbonFile = { built: string; egrid_table: string; vintage: string; data_year: number; areas: Record<string, CarbonArea>;
  hourly_table: string; hourly_variable: string; hourly: Record<string, Record<string, { s: number; v: (number | null)[] }>> };
export const LB_PER_KG = 1 / 0.45359237;
/** The eGRID subregion each row sits in: ERCOT is ERCT; CAISO's hubs CAMX; New York's zones A to G NYUP, H to J (Westchester
 * and the city) NYCW, K NYLI; ISO-NE NEWE; SPP's North hub SPNO and South hub SPSO; MISO's hubs the subregion of their state;
 * PJM, which spans several subregions, its own plants (eGRID's ISO/RTO field). */
const NY_SUB: Record<string, string> = { "N.Y.C.": "NYCW", MILLWD: "NYCW", DUNWOD: "NYCW", LONGIL: "NYLI" };
const MISO_SUB: Record<string, string> = { "MINN.HUB": "MROW", "ILLINOIS.HUB": "SRMW", "INDIANA.HUB": "RFCW", "MICHIGAN.HUB": "RFCM", "ARKANSAS.HUB": "SRMV", "LOUISIANA.HUB": "SRMV", "MS.HUB": "SRMV", "TEXAS.HUB": "SRMV" };
export function subregionOf(r: Pick<Row, "grid" | "region">): { id: string; words: string } | null {
  switch (r.grid) {
    case "ercot": return { id: "ERCT", words: "eGRID subregion ERCT (ERCOT All)" };
    case "caiso": return { id: "CAMX", words: "eGRID subregion CAMX (WECC California)" };
    case "nyiso": { const s = NY_SUB[r.region] ?? "NYUP"; return { id: s, words: `eGRID subregion ${s} (${s === "NYCW" ? "NPCC NYC/Westchester" : s === "NYLI" ? "NPCC Long Island" : "NPCC Upstate NY"})` }; }
    case "isone": return { id: "NEWE", words: "eGRID subregion NEWE (NPCC New England)" };
    case "spp": return r.region === "SPPSOUTH_HUB" ? { id: "SPSO", words: "eGRID subregion SPSO (SPP South)" } : { id: "SPNO", words: "eGRID subregion SPNO (SPP North)" };
    case "miso": { const s = MISO_SUB[r.region]; return s ? { id: s, words: `eGRID subregion ${s}` } : null; }
    case "pjm": return { id: "PJM", words: "the plants eGRID places in PJM (its ISO/RTO field), which span several subregions" };
    default: return null;
  }
}
/** A subregion's rate: its plants' CO2 over their net generation, kg and lb per MWh. */
export function areaRate(c: CarbonFile | undefined, id: string): { kg: number; lb: number; a: CarbonArea } | null {
  const a = c?.areas[id];
  if (!a || a.gen_mwh <= 0) return null;
  const lb = (a.co2_tons * 2000) / a.gen_mwh;
  return { kg: lb / LB_PER_KG, lb, a };
}
/** The load's carbon over the hours it runs: the grid's hourly intensity (kg per MWh) weighted by the load in each hour of
 * the price window, where both are held; null when the intensity covers under 90 percent of the hours it runs. */
export function hourlyCarbon(c: CarbonFile | undefined, grid: string, t: ProfileTwelve): { kg: number; hours: number; of: number } | null {
  const hy = c?.hourly[grid];
  if (!hy || !t.weights) return null;
  let s = 0, e = 0, hours = 0, of = 0;
  for (const y of t.weights) {
    const ser = hy[String(y.year)];
    for (let i = 0; i < y.w.length; i++) {
      if (!y.win[i] || y.w[i] <= 0) continue;
      of++;
      const k = ser ? i - ser.s : -1, v = ser && k >= 0 && k < ser.v.length ? ser.v[k] : null;
      if (v === null || v === undefined) continue;
      s += v * y.w[i]; e += y.w[i]; hours++;
    }
  }
  return of && hours >= 0.9 * of && e > 0 ? { kg: s / e, hours, of } : null;
}
export type CarbonCell = { sub: { id: string; words: string }; kg: number; lb: number; plants: number; year: number;
  hourly: { kg: number; hours: number; of: number } | null; hourlyWhy: string } | { why: string; words: string };
export function carbonCell(dc: DC, f: Files, r: Row, x: Pick<SitingInputs, "profile" | "lf" | "strike">): CarbonCell {
  const sub = subregionOf(r);
  const rate = sub ? areaRate(f.carbon, sub.id) : null;
  if (!sub || !rate) return { why: `No eGRID subregion is known for ${r.region} (${GRID_NAMES[r.grid]}).`, words: "not held" };
  const p = PROFILES[x.profile];
  let hourly: { kg: number; hours: number; of: number } | null = null, hourlyWhy = "";
  if (p.curtail === "peaks_strike" || p.curtail === "below_strike") {
    const t = r.blank ? null : profileTwelve(dc, f, r.grid, r.kind === "node" ? NODE_HUB : r.region, x, f.cp);
    hourly = t ? hourlyCarbon(f.carbon, r.grid, t) : null;
    hourlyWhy = hourly ? "" : `The grid's hourly intensity does not cover 90 percent of the hours this load runs, or its prices are not held: the annual rate stands.`;
  }
  return { sub, kg: rate.kg, lb: rate.lb, plants: rate.a.plants, year: f.carbon!.data_year, hourly, hourlyWhy };
}

// ---------------------------------------------------------------------------------------------------------------------
// the utility (session 708): the largest seller to industry in the row's state, inside the grid
// ---------------------------------------------------------------------------------------------------------------------

/** data/siting/utility.json (warehouse/derived/siting_page.py, from eia861_utility_sales): for each state and grid
 * (balancing authority) the tab needs, the utility selling most to industry in the newest year held, among the rows
 * that sell energy (EIA's service types Bundled and Energy; Delivery rows are wires charges, not sales), with its
 * industrial sales and revenue that year and the year before. */
export type UtilityRow = { utility: string; number: string; part: string; service: string; sales_mwh: number; revenue_usd: number; sales_prior_mwh: number | null; sellers: number };
export type UtilityFile = { built: string; table: string; year: number; prior: number; by: Record<string, UtilityRow | null>;
  /** session 718: for a row whose name is a place, its county's utilities (utility_service_territories, chain 043), each
   * with the grids its sales rows name, and the largest seller to industry among them inside the row's grid */
  territory_table?: string;
  county?: Record<string, { state: string; county: string; ba: string; territory_year: number | null; utilities: { name: string; number: string; ba: string[] }[];
    top: { utility: string; number: string; service: string; sales_mwh: number; revenue_usd: number; sales_prior_mwh: number | null; year: number } | null;
    /** session 2923 (chain 153): the delivery-only companies among the county's utilities (eia861_delivery_only, Texas's
     * wires utilities), each one's industrial delivery revenue and energy delivered across the state in the newest year */
    delivery?: { table: string; year: number; companies: { utility: string; number: string; sales_mwh: number; revenue_usd: number }[] } }> };
/** The state a row's utility is read in: the grid's one state, the zone's own, or a hub's (MISO's hubs by their names;
 * SPP's North hub Kansas, South hub Oklahoma; ISO-NE's hub Massachusetts, its largest state). PJM spans thirteen states
 * and the District of Columbia: no one state. */
const ISONE_STATE: Record<string, string> = { ".Z.CONNECTICUT": "CT", ".Z.MAINE": "ME", ".Z.NEMASSBOST": "MA", ".Z.NEWHAMPSHIRE": "NH", ".Z.RHODEISLAND": "RI", ".Z.SEMASS": "MA", ".Z.VERMONT": "VT", ".Z.WCMASS": "MA", ".H.INTERNAL_HUB": "MA" };
const MISO_STATE: Record<string, string> = { "ARKANSAS.HUB": "AR", "ILLINOIS.HUB": "IL", "INDIANA.HUB": "IN", "LOUISIANA.HUB": "LA", "MICHIGAN.HUB": "MI", "MINN.HUB": "MN", "MS.HUB": "MS", "TEXAS.HUB": "TX" };
export function stateOf(r: Pick<Row, "grid" | "region">): string | null {
  switch (r.grid) {
    case "ercot": return "TX";
    case "caiso": return "CA";
    case "nyiso": return "NY";
    case "isone": return ISONE_STATE[r.region] ?? null;
    case "spp": return r.region === "SPPSOUTH_HUB" ? "OK" : "KS";
    case "miso": return MISO_STATE[r.region] ?? null;
    default: return null;
  }
}
export const UTILITY_STATES: [string, string][] = [["TX", "ERCO"], ["CA", "CISO"], ["NY", "NYIS"], ["CT", "ISNE"], ["ME", "ISNE"], ["MA", "ISNE"], ["NH", "ISNE"], ["RI", "ISNE"], ["VT", "ISNE"],
  ["KS", "SWPP"], ["OK", "SWPP"], ["AR", "MISO"], ["IL", "MISO"], ["IN", "MISO"], ["LA", "MISO"], ["MI", "MISO"], ["MN", "MISO"], ["MS", "MISO"], ["TX", "MISO"]];
export type CountyUtilities = NonNullable<UtilityFile["county"]>[string];
export type UtilityCell = ({ state: string; ba: string; u: UtilityRow; year: number; prior: number; rev: number; growth: number | null; county?: undefined }
  | { state: string; ba: string; county: CountyUtilities; u: UtilityRow | null; year: number; prior: number; rev: number | null; growth: number | null }) | { why: string; words: string };
export function utilityCell(f: Files, r: Row): UtilityCell {
  if (r.kind === "node") return { why: "The wires utility (TSP) at an ERCOT node is not named in the node tables (node_basis_daily holds no node's zone, hub or utility), and no county is known for a node, so the service territories cannot be read for it.", words: "not held" };
  // session 718: a row whose name is a place reads its county's utilities from the territories
  const cu = f.utility?.county?.[r.id];
  if (cu && f.utility) {
    const t = cu.top;
    const u: UtilityRow | null = t ? { utility: t.utility, number: t.number, part: "", service: t.service, sales_mwh: t.sales_mwh, revenue_usd: t.revenue_usd, sales_prior_mwh: t.sales_prior_mwh, sellers: cu.utilities.length } : null;
    return { state: cu.state, ba: cu.ba, county: cu, u, year: f.utility.year, prior: f.utility.prior, rev: u ? u.revenue_usd / u.sales_mwh : null, growth: u && u.sales_prior_mwh ? 100 * (u.sales_mwh / u.sales_prior_mwh - 1) : null };
  }
  const st = stateOf(r), ba = BA_OF[r.grid];
  if (!st) return { why: r.grid === "pjm" ? "PJM spans thirteen states and the District of Columbia: no one state's utility is its own. Service territories are not held." : `No state is known for ${r.region}.`, words: "not held" };
  const u = f.utility?.by[`${st}|${ba}`];
  if (!f.utility || !u) return { why: `No utility in ${st} selling to industry inside ${GRID_NAMES[r.grid]} (balancing authority ${ba}) is in eia861_utility_sales for ${f.utility?.year ?? "the newest year"}.`, words: "not held" };
  return { state: st, ba, u, year: f.utility.year, prior: f.utility.prior, rev: u.revenue_usd / u.sales_mwh, growth: u.sales_prior_mwh ? 100 * (u.sales_mwh / u.sales_prior_mwh - 1) : null };
}

/** Chain 302 (session 7201): the utilities a row of the hub table names, and its state, for the large-load rules its
 * Utility cell and its Time to connect cell open (lib/largeloadrules.ts, rowRules): the largest seller the cell prints,
 * and for a row whose name is a place every utility of its county and its delivery-only companies. */
export function rowUtilities(f: Files, r: Row): { state: string | null; utilities: { number: string; name: string }[] } {
  const c = utilityCell(f, r);
  if ("why" in c) return { state: stateOf(r), utilities: [] };
  if (!c.county) return { state: c.state, utilities: [{ number: c.u.number, name: c.u.utility }] };
  return { state: c.state, utilities: [...(c.u ? [{ number: c.u.number, name: c.u.utility }] : []), ...c.county.utilities.map((u) => ({ number: u.number, name: u.name })),
    ...(c.county.delivery?.companies ?? []).map((u) => ({ number: u.number, name: u.utility }))] };
}

// ---------------------------------------------------------------------------------------------------------------------
// the ERCOT node set (session 709): one row a node, the figures that differ from node to node
// ---------------------------------------------------------------------------------------------------------------------

/** A node's row of the node table: its own figures only. What every ERCOT node shares (the four-peak charge, which a
 * node pays on its hub's hours; capacity, none; the grid's time to connect, headroom and carbon) is drawn once, above
 * the table, so that no figure is drawn twice. */
export type NodeTableRow = { id: string; node: string; cls: string; types: string; county: string; zone: string; per: number | null; basis: number | null; days: number; due: number; allin: number | null; why: string;
  /** session 724: the daily basis's spread, its 90th percentile less its 10th over the file's twelve months (the panel's
   * own percentiles), USD per MWh: how far the node moves from day to day; null where the file holds no percentiles */
  spread: number | null;
  /** session 746: the mean of the day's four dearest day-ahead hours less its four cheapest, USD per MWh */
  swing: number | null };
export function nodeTable(dc: DC, f: Files, x: Pick<SitingInputs, "profile" | "lf" | "strike">): NodeTableRow[] {
  return nodeRows(f.nodes).map((r) => {
    const n = f.nodes.nodes.find((k) => k.id === r.region)!;
    const e = energyCell(dc, f, r);
    const pc = x.profile === "datacenter" ? null : profileCell(dc, f, r, x, f.cp);
    const per = pc ? ("why" in pc ? null : pc.per) : e.node?.per ?? null;
    const a = allInCell(dc, f, r, x);
    return { id: r.id, node: r.region, cls: n.cls, types: n.types, county: n.county ?? "", zone: n.zone ?? "", per, basis: e.node?.basis ?? null, days: e.node?.days ?? Object.values(n.dam_basis ?? {}).reduce((s, v) => s + v[1], 0),
      due: e.node?.due ?? 0, allin: "v" in a ? a.v : null, why: e.node ? (pc && "why" in pc ? pc.why : "") : e.why ?? "not held",
      spread: n.pct ? n.pct[2] - n.pct[0] : null, swing: n.swing ? n.swing[0] : null };
  });
}
/** Session 724: the months of the node file's percentile window in which no node holds every day, with the most days
 * any node holds and the days in the month: the days node_basis_daily lacks, named by month (the file counts days by
 * month, not by date). */
export function nodeShortMonths(f: Pick<NodeFile, "pct_from" | "pct_to" | "nodes">): { month: string; held: number; of: number }[] {
  if (!f.pct_from || !f.pct_to) return [];
  const out: { month: string; held: number; of: number }[] = [];
  let [y, m] = f.pct_from.split("-").map(Number);
  const [y1, m1] = f.pct_to.split("-").map(Number);
  while (y < y1 || (y === y1 && m <= m1)) {
    const month = `${y}-${String(m).padStart(2, "0")}`, of = new Date(Date.UTC(y, m, 0)).getUTCDate();
    const held = Math.max(0, ...f.nodes.map((n) => n.dam_basis?.[month]?.[1] ?? 0));
    if (held < of) out.push({ month, held, of });
    m += 1; if (m > 12) { m = 1; y += 1; }
  }
  return out;
}
/** The short months in words, for the node list's tips and its header line. */
export const shortMonthsWords = (s: { month: string; held: number; of: number }[]) =>
  s.length ? `node_basis_daily lacks days in ${s.map((v) => `${v.month} (${v.held} of ${v.of} days held)`).join(", ")}, for every node` : "node_basis_daily holds every day of the twelve months";
/** Session 726 (the utility planner's walk): the kind of a utility's revenue per MWh, from EIA-861's service type.
 * Bundled is energy and wires together; Delivery is the wires only (the energy bought from a retailer); Energy is a
 * retailer's energy only (the wires billed by the utility). The three are not alike, so the cell names the kind and
 * the A and B panel subtracts only like from like. */
export const SERVICE_WORDS: Record<string, string> = { Bundled: "", Delivery: "delivery only", Energy: "energy only" };
export function utilityKind(f: Files, r: Row): string | null {
  const c = utilityCell(f, r);
  return "why" in c || !c.u ? null : c.u.service;
}
export const UTILITY_KINDS_LINE = "The column's revenue per MWh is of three kinds, and each cell names its own: bundled (energy and wires together, no word), delivery only (the wires; the energy is bought from a retailer) and energy only (a retailer's energy; the wires are billed apart). Compare like with like.";
/** Session 728: a row's own zone's demand growth, where EIA-930 names its zone; else null (the grid's figure stands). */
export function zoneGrowth(h: HeadroomFile | undefined, r: Pick<Row, "id">) {
  return h?.zones?.rows[r.id] ?? null;
}
/** Session 730 (chain 062): a utility's large-load rate (data/siting/tariffs.json, once utility_large_load_tariffs has
 * landed; NOT WIRED: the table was not held when this was written). One rate as warehouse/derived/siting_page.py's
 * tariffs_file writes it. */
export type TariffRate = { rate: string; name: string; start: string; utility: string; sector: string; energy: number | null; demand: number | null; fixed: number | null; min_mw: number | null };
/** The rate a load of `mw` takes: among the utility's rates whose minimum demand the load meets, the newest (by its
 * start, then its label). None where no rate is open to the load. */
export function tariffFor(rates: TariffRate[] | undefined, mw: number): TariffRate | null {
  const open = (rates ?? []).filter((r) => r.min_mw === null || r.min_mw <= mw);
  return open.length ? [...open].sort((a, b) => b.start.localeCompare(a.start) || b.rate.localeCompare(a.rate))[0] : null;
}
/** A rate's charges per MWh for a load of `mw` at load factor `lf`, by the tariff's own terms: the demand charge (USD per
 * kW-month) over the MWh the load draws in a 730-hour month (its size times its load factor times 730), as the
 * four-peak charge is spread over the hours a load runs; the fixed charge likewise; the energy charge as written. The
 * parts are returned apart: a bundled rate's energy charge is a retail price, not a wires charge, so which parts a
 * column adds is the column's rule. */
export function tariffParts(r: TariffRate, mw: number, lf: number): { energy: number | null; demand: number | null; fixed: number | null; wires: number | null } {
  const mwh = mw * lf * 730;
  const demand = r.demand === null || mwh <= 0 ? null : (r.demand * mw * 1000) / mwh;
  const fixed = r.fixed === null || mwh <= 0 ? null : r.fixed / mwh;
  return { energy: r.energy, demand, fixed, wires: demand === null ? null : demand + (fixed ?? 0) };
}
/** Session 777 (chain 064): the node table handed to the browser column by column, not row by row: the same values,
 * without each field's name repeated on 873 rows, and without the id, which is the node's name after "ercot:". */
export type NodeColumns = { node: string[]; cls: string[]; types: string[]; county: string[]; zone: string[]; per: (number | null)[]; basis: (number | null)[]; days: number[]; due: number[];
  allin: (number | null)[]; why: string[]; spread: (number | null)[]; swing: (number | null)[] };
export function nodeColumns(rows: NodeTableRow[]): NodeColumns {
  return { node: rows.map((r) => r.node), cls: rows.map((r) => r.cls), types: rows.map((r) => r.types), county: rows.map((r) => r.county), zone: rows.map((r) => r.zone), per: rows.map((r) => r.per), basis: rows.map((r) => r.basis),
    days: rows.map((r) => r.days), due: rows.map((r) => r.due), allin: rows.map((r) => r.allin), why: rows.map((r) => r.why), spread: rows.map((r) => r.spread), swing: rows.map((r) => r.swing) };
}
export function nodeRowsOf(c: NodeColumns): NodeTableRow[] {
  return c.node.map((node, i) => ({ id: `ercot:${node}`, node, cls: c.cls[i], types: c.types[i], county: c.county[i], zone: c.zone[i], per: c.per[i], basis: c.basis[i], days: c.days[i], due: c.due[i],
    allin: c.allin[i], why: c.why[i], spread: c.spread[i], swing: c.swing[i] }));
}
/** The columns a node table sorts by, and the default: by name. */
// session 1048: county and zone last, so that the figures stay in view at 1280 and the place scrolls into it
export const NODE_SORTS = ["node", "cls", "energy", "basis", "spread", "swing", "allin", "days", "county", "zone"] as const;
export type NodeSort = (typeof NODE_SORTS)[number];
export function sortNodes(rows: NodeTableRow[], by: NodeSort, dir: "asc" | "desc"): NodeTableRow[] {
  const k = dir === "asc" ? 1 : -1;
  // session 1048: a node the table does not place has no county or zone and sorts last, as a row with no figure
  const val = (r: NodeTableRow): number | string | null => (by === "node" ? r.node : by === "cls" ? r.cls : by === "county" ? r.county || null : by === "zone" ? r.zone || null : by === "energy" ? r.per : by === "basis" ? r.basis : by === "spread" ? r.spread : by === "swing" ? r.swing : by === "allin" ? r.allin : r.days);
  // a row with no figure sorts last either way; ties by name
  return [...rows].sort((a, b) => {
    const va = val(a), vb = val(b);
    if (va === null && vb === null) return a.node.localeCompare(b.node);
    if (va === null) return 1;
    if (vb === null) return -1;
    const c = typeof va === "string" ? va.localeCompare(vb as string) : (va as number) - (vb as number);
    return c * k || a.node.localeCompare(b.node);
  });
}

// ---------------------------------------------------------------------------------------------------------------------
// the screen (session 710): sort by any column, filter, and two rows set side by side as A and B
// ---------------------------------------------------------------------------------------------------------------------

/** The figure a column sorts by for a row under the inputs: the cell's main figure; null where the cell draws none or
 * draws "license needed" (a held figure is never sorted by its value, which the order would give away). */
export function columnValue(dc: DC, f: Files, r: Row, x: Pick<SitingInputs, "profile" | "lf" | "strike">, col: ColumnId): number | null {
  switch (col) {
    case "energy": { if (x.profile === "datacenter") { const e = energyCell(dc, f, r); return e.node?.per ?? e.da?.per ?? null; } const c = profileCell(dc, f, r, x, f.cp); return "why" in c ? null : c.per; }
    case "transmission": { const c = cpCharge(dc, f, r, x); return "why" in c ? null : c.own; }
    case "capacity": { const c = capacityCell(f, r, x); return "zero" in c ? 0 : null; }
    case "connect": { const c = connectCell(f, r); return "median" in c.gen ? c.gen.median : null; }
    case "headroom": { const g = demandGrowth(f.demand, r.grid); return "pct" in g ? g.pct : null; }
    case "carbon": { const c = carbonCell(dc, f, r, x); return "kg" in c ? c.hourly?.kg ?? c.kg : null; }
    case "utility": { const u = utilityCell(f, r); return "rev" in u ? u.rev : null; }
    case "allin": { const a = allInCell(dc, f, r, x); return "v" in a ? a.v : null; }
  }
}
/** Session 793 (chain 065): the words a column's cell draws where it draws no figure ("license needed", "not held",
 * "no capacity market", "paused" and the like, each its cell function's own), or null where it draws a figure. The hub
 * table's download writes these words, never a number, where the page draws words. */
export function columnWords(dc: DC, f: Files, r: Row, x: Pick<SitingInputs, "profile" | "lf" | "strike">, col: ColumnId): string | null {
  const pick = (c: unknown) => (c && typeof c === "object" && "words" in c && typeof (c as { words: unknown }).words === "string" ? (c as { words: string }).words : "not held");
  if (col === "capacity") {
    const c = capacityCell(f, r, x);
    return "zero" in c ? "no capacity market" : "why" in c ? pick(c) : "license needed";
  }
  if (columnValue(dc, f, r, x, col) !== null) return null;
  switch (col) {
    case "energy": return pick(x.profile === "datacenter" ? energyCell(dc, f, r) : profileCell(dc, f, r, x, f.cp));
    case "transmission": return pick(cpCharge(dc, f, r, x));
    case "allin": return pick(allInCell(dc, f, r, x));
    case "carbon": return pick(carbonCell(dc, f, r, x));
    case "utility": return pick(utilityCell(f, r));
    default: return "not held";
  }
}
export type SortKey = ColumnId | "name";
export const SORT_WORDS: Record<SortKey, string> = { name: "grid, then name", energy: "energy", transmission: "transmission and the four peaks", capacity: "capacity", connect: "generators' median months in the queue", headroom: "demand growth", carbon: "carbon", utility: "the utility's industrial revenue per MWh", allin: "energy, transmission and capacity added" };
/** The rows shown: filtered by grid, by kind (load zones or hubs), by an energy band and to rows whose every cost part
 * is held; then sorted by the chosen column (a row with no figure last, ties by grid and name) or by grid and name. */
export function screen(dc: DC, f: Files, rows: Row[], x: SitingInputs): Row[] {
  let out = rows.filter((r) => (!x.grids.length || x.grids.includes(r.grid)) && (x.kind === "all" || r.kind === x.kind));
  if (x.band) out = out.filter((r) => { const v = columnValue(dc, f, r, x, "energy"); return v !== null && v >= x.band![0] && v <= x.band![1]; });
  if (x.held) out = out.filter((r) => columnValue(dc, f, r, x, "allin") !== null);
  if (x.sort === "name") return x.dir === "desc" ? [...out].sort(byGridThenName).reverse() : [...out].sort(byGridThenName);
  const k = x.dir === "asc" ? 1 : -1, v = new Map(out.map((r) => [r.id, columnValue(dc, f, r, x, x.sort as ColumnId)]));
  return [...out].sort((a, b) => {
    const va = v.get(a.id) ?? null, vb = v.get(b.id) ?? null;
    if (va === null && vb === null) return byGridThenName(a, b);
    if (va === null) return 1;
    if (vb === null) return -1;
    return (va - vb) * k || byGridThenName(a, b);
  });
}
/** A load's year at a row: the energy it uses (its draw while running times the hours it runs in a year) and what it
 * pays all-in. The draw is the size times the load factor for a load that runs every hour it is not curtailed, and the
 * size for one that runs only below a strike (its load factor is then the share of hours it runs). */
export function yearOf(dc: DC, f: Files, r: Row, x: Pick<SitingInputs, "profile" | "lf" | "strike" | "mw">): { mwh: number; usd: number; allin: number } | null {
  const a = allInCell(dc, f, r, x);
  if (!("v" in a)) return null;
  const t = profileTwelve(dc, f, r.grid, r.kind === "node" ? NODE_HUB : r.region, x, f.cp);
  if (!t || t.held <= 0) return null;
  const draw = PROFILES[x.profile].curtail === "below_strike" ? x.mw : x.mw * x.lf;
  const mwh = (draw * t.run * 8760) / t.held;
  return { mwh, usd: mwh * a.v, allin: a.v };
}
export const yearKey = (x: Pick<SitingInputs, "profile" | "lf" | "strike" | "mw">) => `${profileKey(x)}&mw=${x.mw}`;

// ---------------------------------------------------------------------------------------------------------------------
// the tracker joins the tab (session 719): where a tracked datacenter sits, by its county, else its state
// ---------------------------------------------------------------------------------------------------------------------

/** data/siting/facilities.json (warehouse/derived/siting_page.py), from public tables only: each state whose retail
 * sales are 85 percent or more inside one grid, every county whose utilities bill inside one grid only, and the tab's
 * row a county is placed at. Nothing of datacenter_facilities (held whole) is in it: the tracker places the rows it
 * shows, at request time. */
export type FacilityGridFile = { built: string; year: number; state_share: number; states: Record<string, { grid: string; share: number }>;
  counties: Record<string, { grid: string; utilities: number }>; county_rows: Record<string, string> };
export type FacilitySite = { grid: string; row: string; how: "county" | "state"; why: string };
const countyKey = (state: string, county: string) => `${state.trim().toUpperCase()}|${county.trim().replace(/ (County|Parish)$/i, "").trim().toLowerCase()}`;
/** The tab's row for a tracked facility: by its county where it names one and the county's utilities bill inside one
 * grid only (the county's own row where the tab places one, else the grid's main region); else by its state where
 * 85 percent or more of the state's retail sales are inside one grid; else none. The tracker names no node. */
export function facilitySite(f: FacilityGridFile, idx: Pick<Index, "grids" | "blank">, state: string, county: string): FacilitySite | null {
  const main = (grid: string) => idx.grids[grid]?.main ?? idx.blank[grid]?.main ? `${grid}:${idx.grids[grid]?.main ?? idx.blank[grid].main}` : grid === "pjm" ? "pjm:grid" : grid === "miso" ? `miso:${idx.blank.miso?.regions[0] ?? "grid"}` : null;
  const k = state && county ? countyKey(state, county) : "", c = k ? f.counties[k] : undefined, s = state ? f.states[state.trim().toUpperCase()] : undefined;
  // the grid: the county's where its utilities bill inside one grid only; else the state's, at 85 percent of its sales
  const grid = c?.grid ?? s?.grid;
  if (!grid) return null;
  // the row: the county's own where the tab places the county in that grid; else the grid's main region
  const own = k && f.county_rows[k]?.startsWith(`${grid}:`) ? f.county_rows[k] : null;
  const row = own ?? main(grid);
  if (!row) return null;
  const byCounty = !!c?.grid;
  const why = byCounty
    ? `${county}, ${state}: its ${c!.utilities} ${c!.utilities === 1 ? "utility" : "utilities"} (EIA-861's service territories) bill inside ${GRID_NAMES[grid]} only.`
    : `${state}: ${Math.round((s?.share ?? 0) * 100)} percent of its retail sales in ${f.year} were inside ${GRID_NAMES[grid]} (EIA-861)${county ? `; ${county}'s utilities do not bill inside one grid only, or the territories do not name it` : ""}.`;
  return { grid, row, how: byCounty ? "county" : "state", why: `${why} ${own ? `The tab's row for ${county}: ${row.split(":")[1]}.` : `The tab has no row of its own for the place: ${GRID_NAMES[grid]}'s main region.`}` };
}
/** The tab's address for a tracked facility: its grid's row as A and its MW as the load. The facility is named on the
 * tracker, beside the link, and not in the address: the tab draws no name a visitor could type. */
export const facilityHref = (s: FacilitySite, mw: number | null) =>
  `/cost-of-power?${new URLSearchParams({ view: "allgrids", ...(mw && mw >= SITING_LIMITS.mw[0] ? { mw: String(Math.min(mw, SITING_LIMITS.mw[1])) } : {}), a: s.row }).toString()}`;

// ---------------------------------------------------------------------------------------------------------------------
// the all-in column (session 702): drawn only where each part is held or is zero by market design
// ---------------------------------------------------------------------------------------------------------------------

/** One part of the all-in figure: a figure (with `zero`, the reason it is zero by market design), or not held, with
 * the cell's words ("not held", or "license needed" where the part is computed from an internal table, session 704). */
export type Part = { v: number; zero?: string } | { missing: string; words?: string };
export function allIn(parts: Record<"energy" | "transmission" | "capacity", Part>): { v: number } | { missing: string; words: string } {
  let v = 0;
  const gone = Object.entries(parts).filter(([, p]) => "missing" in p) as [string, { missing: string; words?: string }][];
  if (gone.length) return { missing: gone.map(([k, p]) => `${k}: ${p.missing}`).join(" "), words: gone.every(([, p]) => p.words === "license needed") ? "license needed" : "not held" };
  for (const p of Object.values(parts)) v += (p as { v: number }).v;
  return { v };
}

// ---------------------------------------------------------------------------------------------------------------------
// the check keys: allgrids|<column>|<row>[|<inputs>]
// ---------------------------------------------------------------------------------------------------------------------

export type Files = { index: Pick<Index, "grids" | "blank">; nodes: Pick<NodeFile, "nodes" | "projects" | "planned">; years: (grid: string) => YearFile[]; cp?: CpFile;
  /** session 703: the Commission's newest approved postage stamp rate (newestRate over texas_delivery.json's matrix) */
  rate?: Rate | null;
  /** chain 1010, SIT-01: Texas's rule for a large new load and the zones of a city-owned or cooperative utility (data/siting/tx_wires_rule.json, typed by hand) */
  txRule?: TxWiresRule;
  /** session 704: the capacity tables' newest periods and zones, no price (data/siting/capacity.json) */
  cap?: CapFile;
  /** session 705: the queue durations (data/siting/connect.json), the rules, ERCOT's large-load reports and the waits */
  connect?: ConnectFile; rules?: RulesFile; status?: LoadStatus; waits?: WaitsFile;
  /** session 706: "Your load"'s demand file and the tab's planned generation and state capacity */
  demand?: DemandYears; headroom?: HeadroomFile;
  /** session 707: eGRID's subregions and the grids' hourly intensity (data/siting/carbon.json) */
  carbon?: CarbonFile;
  /** session 708: the largest seller to industry by state and grid (data/siting/utility.json) */
  utility?: UtilityFile;
  /** session 3764: the filed large-load schedules and the connection rules (data/siting/tariffs.json, conn_rules.json) */
  tariffs?: TariffFile; connRules?: ConnRulesFile };
/** The figure a check key names, from the files the page reads; undefined when the key names none.
 *   allgrids|rows|hubs, allgrids|rows|nodes                the count of each row set (session 700)
 *   allgrids|rows|priced, allgrids|rows|pricedgrids        the hub and zone rows with a price, and their grids (chain 800, D9)
 *   allgrids|energy|<row>|da or rt                         a flat load's price over the last twelve whole months (701);
 *                                                          a node's da is its hub's plus its mean daily basis
 *   allgrids|basis|<node>                                  that mean daily basis (701)
 *   allgrids|energy|<row>|da|<profile key>                 the profile's day-ahead price over the hours it runs (702)
 *   allgrids|lost|<row>|<profile key>                      the hours of the window it was off (702)
 *   allgrids|tx|<row>|firm, curtailing or <profile key>    ERCOT's four-peak transmission charge, USD per MWh (703)
 *   allgrids|txshare|<row>|<profile key>                   the load's share of the four intervals it ran in (703)
 *   allgrids|allin|<row>|<profile key>                     energy plus transmission plus capacity (703)
 *   allgrids|connect|<row>                                 the grid's median months from queue entry to operation (705)
 *   allgrids|demand|<row>                                  demand growth, percent, last twelve months over the twelve before (706)
 *   allgrids|planned|<row>                                 MW under construction due in the twelve months after the vintage (706)
 *   allgrids|capratio|<row>                                installed capacity over the last whole year's peak, percent (706)
 *   allgrids|carbon|<row>, allgrids|carbonlb|<row>         the eGRID subregion's CO2 rate, kg and lb per MWh (707)
 *   allgrids|carbonh|<row>|<profile key>                   the grid's hourly intensity over the hours the load runs, kg (707)
 *   allgrids|utilrev|<row>, allgrids|utilgrowth|<row>      the utility's industrial revenue per MWh and sales growth (708)
 *   allgrids|year|<row>|<year key>, allgrids|mwh|<row>|<year key>   the load's year all-in, USD, and its MWh (710)
 *   allgrids|diff|<column>|<a>|<b>|<profile key>          B's figure less A's, a column of the A and B panel (710)
 *   allgrids|col|<column>|<row>|<profile key>             a row's figure in a column, as the panel draws it (710)
 *   allgrids|yeardiff|<a>|<b>|<year key>                   B's year all-in less A's, USD (710)
 *   allgrids|nodepct|<node>|10, 50 or 90                 a node's daily basis percentile over the file's twelve months (711)
 *   allgrids|nodespread|<node>                             its 90th percentile less its 10th, the node list's spread (724)
 *   allgrids|nodeswing|<node>[|10 or 90]                   its day-ahead intraday swing's mean, or a percentile (746)
 *   allgrids|nodemonth|<node>|<YYYY-MM>                    its month's mean daily day-ahead basis (794)
 *   allgrids|nodediff|<a>|<b>|spread or swing             B's basis spread or intraday swing less A's, two nodes (794)
 *   allgrids|zonegrowth|<row>                              its zone's mean demand, newest whole year over the one before, percent (728)
 *   allgrids|llapproved|<row>                              ERCOT's large loads approved to energize, MW, newest report (705)
 *   allgrids|signed|<row>                                  MW with a signed interconnection agreement, not yet operating (2923)
 *   allgrids|wiresrev|<row>                                the county's delivery-only company's industrial delivery revenue per MWh (2923)
 *   allgrids|queue|<row>                                   the grid's active interconnection queue MW at its ISO's snapshot (2958)
 *   allgrids|forecast|<row>                                the grid's FERC-714 forecast summer peak revision, MW, newest filing less the one before (3785)
 *   allgrids|reservereport|<row>                           the reserve margin the grid operator's own assessment achieves, percent (3802)
 *   (capacity, session 704: zero where there is no market, drawn as a figure of 0 with no key; elsewhere held internal,
 *   "license needed", and computed only where the tables are, by warehouse/derived/siting_page.py --internal) */
export function sitingStat(f: Files, key: string, dc?: DC): number | undefined {
  const p = key.split("|");
  if (p[0] !== "allgrids") return undefined;
  if (p[1] === "col") {
    const x = profileOfKey(p[4] ?? ""), r = rowOf(f, p[3]);
    if (!x || !r || !dc || !COLUMNS.some((c) => c.id === p[2])) return undefined;
    return columnValue(dc, f, r, x, p[2] as ColumnId) ?? undefined;
  }
  if (p[1] === "yeardiff") {
    const q = Object.fromEntries(new URLSearchParams(p[4] ?? "")), x = profileOfKey(p[4] ?? ""), mw = Number(q.mw), ra = rowOf(f, p[2]), rb = rowOf(f, p[3]);
    if (!x || !ra || !rb || !dc || !Number.isFinite(mw)) return undefined;
    const ya = yearOf(dc, f, ra, { ...x, mw }), yb = yearOf(dc, f, rb, { ...x, mw });
    return ya && yb ? yb.usd - ya.usd : undefined;
  }
  if (p[1] === "diff") {
    const x = profileOfKey(p[5] ?? ""), ra = rowOf(f, p[3]), rb = rowOf(f, p[4]);
    if (!x || !ra || !rb || !dc || !COLUMNS.some((c) => c.id === p[2])) return undefined;
    const va = columnValue(dc, f, ra, x, p[2] as ColumnId), vb = columnValue(dc, f, rb, x, p[2] as ColumnId);
    return va === null || vb === null ? undefined : vb - va;
  }
  if (p[1] === "rows" && (p[2] === "priced" || p[2] === "pricedgrids")) {
    if (!dc) return undefined;
    const pr = pricedRows(dc, f);
    return p[2] === "priced" ? pr.rows.length : pr.grids.length;
  }
  // ruling B2 (6 December 2026): allgrids|rows|table, the hub table's rows with each held grid as one row
  if (p[1] === "rows") return p[2] === "hubs" ? hubRows(f.index).length : p[2] === "table" ? tableRows(hubRows(f.index)).length : p[2] === "nodes" ? nodeRows(f.nodes).length : undefined;
  if (!dc) return undefined;
  const row = rowOf(f, p[2]);
  if (!row) return undefined;
  if ((p[1] === "energy" && p[4]) || p[1] === "lost") {
    const x = profileOfKey(p[1] === "lost" ? p[3] : p[4]);
    if (!x) return undefined;
    const c = profileCell(dc, f, row, x, f.cp);
    if ("why" in c) return undefined;
    return p[1] === "lost" ? c.t.lost : p[3] === "da" ? c.per : undefined;
  }
  if (p[1] === "energy") {
    const e = energyCell(dc, f, row);
    if (row.kind === "node") return p[3] === "da" ? e.node?.per : undefined;
    return p[3] === "da" ? e.da?.per : p[3] === "rt" ? e.rt?.per : undefined;
  }
  if (p[1] === "basis") return energyCell(dc, f, row).node?.basis;
  if (p[1] === "zonegrowth") { const z = zoneGrowth(f.headroom, row); return z ? z.pct : undefined; }
  if (p[1] === "nodemonth") { const n = f.nodes.nodes.find((k) => `ercot:${k.id}` === row.id); return n?.dam_basis?.[p[3]]?.[0]; }
  // session 1048 (chain 072): the transmission project phases of a placed node's county, by ERCOT's status
  if (p[1] === "nodeprojects") {
    const n = f.nodes.nodes.find((k) => `ercot:${k.id}` === row.id), c = n?.county ? f.nodes.projects?.counties[n.county] : undefined;
    return c && (p[3] === "future" || p[3] === "planned" || p[3] === "completed") ? c[p[3]] : undefined;
  }
  // session 1069 (chain 073): ERCOT's planned generation in a placed node's county, MW by EIA's status
  if (p[1] === "nodeplanned") {
    const n = f.nodes.nodes.find((k) => `ercot:${k.id}` === row.id), c = n?.county ? f.nodes.planned?.counties[n.county] : undefined;
    return c && (p[3] === "construction" || p[3] === "approved" || p[3] === "other") ? c[`${p[3]}_mw`] : undefined;
  }
  if (p[1] === "nodediff") {
    const na = f.nodes.nodes.find((k) => `ercot:${k.id}` === row.id), nb = f.nodes.nodes.find((k) => `ercot:${k.id}` === p[3]);
    if (p[4] === "spread") return na?.pct && nb?.pct ? (nb.pct[2] - nb.pct[0]) - (na.pct[2] - na.pct[0]) : undefined;
    if (p[4] === "swing") return na?.swing && nb?.swing ? nb.swing[0] - na.swing[0] : undefined;
    return undefined;
  }
  if (p[1] === "nodeswing") { const n = f.nodes.nodes.find((k) => `ercot:${k.id}` === row.id); if (!n?.swing) return undefined; return p[3] === "10" ? n.swing[1] : p[3] === "90" ? n.swing[2] : n.swing[0]; }
  if (p[1] === "nodespread") { const n = f.nodes.nodes.find((k) => `ercot:${k.id}` === row.id); return n?.pct ? n.pct[2] - n.pct[0] : undefined; }
  if (p[1] === "nodepct") { const n = f.nodes.nodes.find((k) => `ercot:${k.id}` === row.id); const i = ({ "10": 0, "50": 1, "90": 2 } as Record<string, number>)[p[3]]; return n?.pct && i !== undefined ? n.pct[i] : undefined; }
  if (p[1] === "tx" || p[1] === "txshare") {
    const x = profileOfKey(p[1] === "tx" && (p[3] === "firm" || p[3] === "curtailing") ? p[4] ?? "" : p[3]);
    if (!x) return undefined;
    const c = cpCharge(dc, f, row, x);
    if ("why" in c) return undefined;
    if (p[1] === "txshare") return c.share ?? undefined;
    return p[3] === "firm" ? c.firm : p[3] === "curtailing" ? c.curtailing ?? undefined : c.own ?? undefined;
  }
  if (p[1] === "carbon" || p[1] === "carbonlb") { const c = carbonCell(dc, f, row, { profile: "datacenter", lf: 0.9, strike: null }); return "kg" in c ? (p[1] === "carbon" ? c.kg : c.lb) : undefined; }
  if (p[1] === "carbonh") {
    const x = profileOfKey(p[3]);
    if (!x) return undefined;
    const c = carbonCell(dc, f, row, x);
    return "kg" in c ? c.hourly?.kg : undefined;
  }
  if (p[1] === "utilrev" || p[1] === "utilgrowth") { const u = utilityCell(f, row); return "rev" in u ? (p[1] === "utilrev" ? u.rev ?? undefined : u.growth ?? undefined) : undefined; }
  if (p[1] === "year" || p[1] === "mwh") {
    const q = Object.fromEntries(new URLSearchParams(p[3] ?? "")), x = profileOfKey(p[3] ?? ""), mw = Number(q.mw);
    if (!x || !Number.isFinite(mw)) return undefined;
    const y = yearOf(dc, f, row, { ...x, mw });
    return y ? (p[1] === "year" ? y.usd : y.mwh) : undefined;
  }
  if (p[1] === "demand") { const g = demandGrowth(f.demand, row.grid); return "pct" in g ? g.pct : undefined; }
  if (p[1] === "planned") return f.headroom?.planned[row.grid]?.construction_mw;
  if (p[1] === "capratio") { const c = capacityOverPeak(f.demand, f.headroom, row.grid); return "pct" in c ? c.pct : undefined; }
  if (p[1] === "signed") { const g = signedGeneration(f.headroom, row.grid); return "mw_signed" in g ? g.mw_signed : undefined; }
  if (p[1] === "wiresrev") return wiresUtility(f, row)?.rev;
  if (p[1] === "queue") { const q = queueCell(f.headroom, row.grid); return "active_mw" in q ? q.active_mw : undefined; }
  if (p[1] === "forecast") { const g = forecastRevision(f.headroom, row.grid); return "summer_mw" in g ? g.summer_mw : undefined; }
  if (p[1] === "reservereport") return reserveReport(f.headroom, row.grid)?.figures.prm_achieved_pct;
  if (p[1] === "reservemargin") { const m = reserveMargin(f.headroom, row.grid); return "peak" in m ? m.peak.pct : undefined; }
  if (p[1] === "connect" || p[1] === "llapproved") {
    const c = connectCell(f, row);
    return p[1] === "connect" ? ("median" in c.gen ? c.gen.median ?? undefined : undefined) : c.status?.approved;
  }
  if (p[1] === "allin") {
    const x = profileOfKey(p[3]);
    if (!x) return undefined;
    const a = allInCell(dc, f, row, x);
    return "v" in a ? a.v : undefined;
  }
  return undefined;
}
/** A row by its id, in either row set. */
export function rowOf(f: Pick<Files, "index" | "nodes">, id: string): Row | undefined {
  return hubRows(f.index).find((r) => r.id === id) ?? (id.startsWith("ercot:") ? nodeRows(f.nodes).find((r) => r.id === id) : undefined);
}
