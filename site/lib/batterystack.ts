// Session 67: the battery revenue stack ("What a battery earns", /cost-of-power/battery). Every number on the page is
// computed here from the rows of battery_stack_monthly and battery_stack_stress_daily (warehouse/derived/battery_stack.py),
// by the page, by its contract panel in the browser and by scripts/check-values.mjs alike (key
// bs|<inputs>|<stat>). No imports: Node runs this file as it is. docs/methods/battery_stack.md.
//
// The tables are per MW of rated power; the page scales by the reader's size. Energy and ancillary services are split
// hour by hour by one linear program a day, so the streams add up with nothing counted twice. No capacity payment is in
// it: ERCOT has none, California's is not held, and the other markets' capacity prices are internal and never read here.

export type Row = { variable: string; ts_utc: string; value: number };
export type Strategy = "foresight" | "dayahead";
export type Duration = 2 | 4 | 8;
export type Inputs = { grid: string; dur: Duration; strat: Strategy; mw: number; fom: number; ds: number };
export type Month = {
  m: string; held: boolean; daysHeld: number; daysOut: number; daysOutAncillary: number; daysOutEnergy: number; daysInMonth: number;
  energy: number | null; ancillary: number | null; total: number | null; products: Record<string, number>;
  /** session 195: every day of the month is in the table, solved or left out: the month has ended and is all there */
  whole: boolean;
};

export const TABLE = "battery_stack_monthly";
// Session 86: the grids in review (NYISO, SPP) are in a table of their own, held out of the live set; the page reads
// them from data/battery_stack_review.json, and only in the internal view.
export const REVIEW_TABLE = "battery_stack_review_monthly";
export const STRESS_TABLE = "battery_stack_stress_daily";
export const RTE = 0.86;   // round trip, as warehouse/derived/battery_stack.py and the seller tab
export const NEAR = 0.9;  // a month counts when at least this share of its days is held (the seller tab's rule)
export const DURATIONS: Duration[] = [2, 4, 8];
export const STRATEGIES: Record<Strategy, string> = { foresight: "Perfect foresight", dayahead: "Day-ahead schedule" };

/** The grids the tool is built for. Two are ready; the others are listed with the reason they are not.
 * Session 86: `review` marks a grid that is built and waits for approval (its energy and reserve prices are both
 * public): greyed for a visitor exactly as before, open in the internal view. A grid whose reserve prices are internal
 * is not built; it says "held, not shown: license needed". `at` is where energy is priced, when it is not a hub. */
export const GRIDS: { id: string; name: string; ready: boolean; review?: boolean; why?: string; hub?: string; at?: string; entity?: string; from?: string }[] = [
  { id: "ercot", name: "ERCOT", ready: true, hub: "HB_HUBAVG", entity: "ercot:HB_HUBAVG", from: "2018" },
  { id: "caiso", name: "CAISO", ready: true, hub: "SP15", entity: "caiso:TH_SP15_GEN-APND", from: "August 2023" },
  { id: "pjm", name: "PJM", ready: false, why: "license needed" },
  // the owner's yes of 30 November 2026, item 2: NYISO's figures are computed from its held prices, so it opens to nobody until a license is recorded
  { id: "nyiso", name: "NYISO", ready: false, why: "held, not shown: license needed", hub: "N.Y.C.", at: "N.Y.C. zone (New York City)", entity: "nyiso:N.Y.C.", from: "September 2024" },
  { id: "isone", name: "ISO-NE", ready: false, why: "held, not shown: license needed" },
  { id: "miso", name: "MISO", ready: false, why: "held, not shown: license needed" },
  { id: "spp", name: "SPP", ready: false, review: true, why: "coming", hub: "SPPNORTH_HUB", entity: "spp:SPPNORTH_HUB", from: "September 2024" },
];
export const READY = GRIDS.filter((g) => g.ready);
export const IN_REVIEW = GRIDS.filter((g) => g.review);
/** Whether a grid can be opened: a ready one by anyone, one in review only in the internal view. */
export const opens = (id: string | undefined, internal: boolean) => READY.some((g) => g.id === id) || (internal && IN_REVIEW.some((g) => g.id === id));
export const gridOf = (id: string) => GRIDS.find((g) => g.id === id)!;

/** The ancillary products of each market, in the order the page lists them. */
export const PRODUCTS: Record<string, { key: string; label: string }[]> = {
  ercot: [
    { key: "regup", label: "Regulation Up" }, { key: "regdn", label: "Regulation Down" }, { key: "rrs", label: "Responsive Reserve" },
    { key: "ecrs", label: "ECRS (from June 2023)" }, { key: "nspin", label: "Non-Spin" },
  ],
  caiso: [
    { key: "regup", label: "Regulation Up" }, { key: "regdn", label: "Regulation Down" }, { key: "spin", label: "Spinning Reserve" },
    { key: "nonspin", label: "Non-Spinning Reserve" },
  ],
  // session 86, in review
  nyiso: [{ key: "reg", label: "Regulation Capacity (up and down)" }, { key: "spin", label: "10-Minute Spinning Reserve" }],
  spp: [
    { key: "regup", label: "Regulation Up" }, { key: "regdn", label: "Regulation Down" }, { key: "spin", label: "Spinning Reserve" },
    { key: "supp", label: "Supplemental Reserve" },
  ],
};
/** What the capacity row says, in words: no number from a capacity table is ever shown. */
export const CAPACITY_WORDS: Record<string, string> = {
  ercot: "None: an energy-only market",
  caiso: "Not held: California's resource adequacy prices are contract statistics, not yet in the warehouse",
  nyiso: "Not shown: New York's capacity prices are held and their license is under review",
  spp: "None: SPP has no capacity market",
};
/** Chain 1010, item BAT-07: the grids whose page says, beside NPV, what leaving the capacity payment out means for the
 * battery shown, and the published benchmark the sentence is priced at. California's resource adequacy is the one: the
 * larger part of a California battery's income is not on the page. The owner's list of chain 1010 names the state
 * regulator's 2026 benchmark, a price per kW-month; the repository holds no source for that figure, and a publisher's
 * number is typed here only with its link, so the entry is null and the page states what each USD 1 per kW-month is
 * worth instead. Fill the entry
 * (the figure in USD per kW-month, who publishes it, the document and its address) and the page draws the list's
 * sentence: "Leaves out resource adequacy, about USD ... per kW a year for this battery at the state regulator's 2026
 * benchmark (... per kW-month on the ... MW it can hold for four hours). With it this battery's NPV would be USD ...". */
export type CapacityBenchmark = { year: number; usdPerKwMonth: number; who: string; source: string; url: string };
export const CAPACITY_BENCHMARK: Record<string, CapacityBenchmark | null> = { caiso: null };

/** Lazard, "Levelized Cost of Energy+", June 2025, LCOS v10.0, utility-scale standalone storage, the midpoint of its low
 * and high: 100 MW / 200 MWh (capital 610 USD/kW, fixed O&M 11.2 USD/kW-yr) and 100 MW / 400 MWh (1,110 and 22), the
 * seller tab's defaults. Lazard prints no 8-hour case: until session 296 its line was the straight line through the 2-
 * and 4-hour figures (capital 2,110 USD/kW, fixed O&M 43.6 USD/kW-yr), an extrapolation and said so.
 * Session 296 (the owner's ruling of 15 October 2026, item 8): the 8-hour defaults are NREL's Annual Technology
 * Baseline 2025 (lib/battery/finance.ts, ATB: energy USD 241 per kWh times 8 hours plus power USD 372 per kW, in 2024
 * dollars, is 2,300; fixed O&M 4 percent of that a year is 92). The 8-hour page's debt payment, coverage and scenario
 * figures move with them; its revenue does not. `source` names the report a duration's two defaults come from. */
export const LAZARD_SOURCE = "Lazard, Levelized Cost of Energy+, June 2025 (LCOS v10.0)";
export const ATB_SOURCE = "NREL, Annual Technology Baseline 2025, utility-scale battery storage (Cole, Karmakar and Mann, NREL/TP-6A40-93281, June 2025, section 2.2)";
export const COSTS: Record<Duration, { capex: number; fom: number; note: string; source: string }> = {
  2: { capex: 610, fom: 11.2, note: "Lazard's 100 MW / 200 MWh case, midpoint of 340 to 880 USD/kW and of 3.0 to 8.2 USD/kWh-yr", source: LAZARD_SOURCE },
  4: { capex: 1110, fom: 22, note: "Lazard's 100 MW / 400 MWh case, midpoint of 620 to 1,600 USD/kW and of 3.0 to 8.0 USD/kWh-yr", source: LAZARD_SOURCE },
  8: { capex: 2300, fom: 92, note: "no Lazard case: the ATB's 2024 cost, USD 241 per kWh times 8 hours plus USD 372 per kW, in 2024 dollars, and its fixed O&M of 4 percent of that a year, which pays for augmentation", source: ATB_SOURCE },
};
// Session 208 (the owner's ruling of 12 October 2026): Lazard's storage cases, "20% debt at an 8% interest rate", over a
// 20-year life. From session 67 to 207 the share was 0.6, the structure of Lazard's generation cases.
export const DEBT = { share: 0.2, rate: 0.08, life: 20 };
export const crf = (rate: number, n: number) => rate / (1 - (1 + rate) ** -n);
/** The default annual debt payment per MW: the capital cost, 20 percent debt at 8 percent, level over 20 years. */
export const debtPerMw = (d: Duration) => COSTS[d].capex * 1000 * DEBT.share * crf(DEBT.rate, DEBT.life);

/** The inputs from a query (strings), each defaulted and bounded. */
export function inputsOf(q: Record<string, string | undefined>, internal = false): Inputs {
  const num = (v: string | undefined, d: number, lo: number, hi: number) => {
    const x = v === undefined || v === "" ? NaN : Number(v);
    return Number.isFinite(x) ? Math.min(hi, Math.max(lo, x)) : d;
  };
  const grid = opens(q.grid, internal) ? q.grid! : "ercot";  // session 86: a grid in review opens only in the internal view
  const dur = (DURATIONS.includes(Number(q.dur) as Duration) ? Number(q.dur) : 4) as Duration;
  const strat = (q.strat === "dayahead" ? "dayahead" : "foresight") as Strategy;
  const mw = num(q.mw, 100, 1, 5000);
  return { grid, dur, strat, mw, fom: num(q.fom, COSTS[dur].fom, 0, 500), ds: Math.round(num(q.ds, debtPerMw(dur) * mw, 0, 1e11)) };
}
/** Session 263: what the address asked for that the page does not show as asked, one sentence each, so that nothing
 * is replaced in silence: a grid the tool does not open, a duration or a strategy the model was not run at, a size
 * outside 1 to 5,000 MW (brought to the nearer bound) or not a number. Empty when every value was read as given. The
 * text the reader typed is never repeated, only a number read from it. */
export function typedNotes(q: Record<string, string | undefined>, x: Pick<Inputs, "grid" | "dur" | "strat" | "mw">): string[] {
  const out: string[] = [];
  const given = (k: string) => q[k] !== undefined && q[k] !== "";
  const n = (v: number) => v.toLocaleString("en-US", { maximumFractionDigits: 2 });
  if (given("grid") && q.grid !== x.grid) {
    const g = GRIDS.find((r) => r.id === q.grid);
    const why = !g ? "is not a grid this tool holds" : g.review ? "is in review and opens in the internal view only" : `is not ${g.entity ? "shown on" : "built for"} this tool (${g.why})`;
    out.push(`${g ? g.name : "The grid asked for"} ${why}: ${gridOf(x.grid).name} is shown.`);
  }
  if (given("dur") && Number(q.dur) !== x.dur) out.push(`The model is run at 2, 4 and 8 hours: ${x.dur} hours is shown.`);
  if (given("strat") && q.strat !== x.strat) out.push(`The strategy asked for is not one of the two: ${STRATEGIES[x.strat].toLowerCase()} is shown.`);
  if (given("mw") && Number(q.mw) !== x.mw) {
    const v = Number(q.mw);
    out.push(Number.isFinite(v) ? `${n(v)} MW is outside the size field's bounds, 1 to 5,000 MW: ${n(x.mw)} MW is shown.` : `The size asked for is not a number: ${n(x.mw)} MW is shown.`);
  }
  return out;
}
/** The inputs as a stable string: the check keys' and the links' form. */
export const inputsKey = (x: Inputs) => `grid=${x.grid}&dur=${x.dur}&strat=${x.strat}&mw=${x.mw}&fom=${x.fom}&ds=${x.ds}`;
export function parseKey(k: string, internal = false): Inputs {
  return inputsOf(Object.fromEntries(k.split("&").map((p) => p.split("=") as [string, string])), internal);
}
/** The query of a link: only what differs from the defaults of the chosen duration, so a duration link carries no stale
 * cost default. */
export function hrefOf(x: Inputs, change: Partial<Inputs> = {}): string {
  const y = { ...x, ...change };
  const q: string[] = [`grid=${y.grid}`, `dur=${y.dur}`, `strat=${y.strat}`];
  if (y.mw !== 100) q.push(`mw=${y.mw}`);
  // a cost the reader typed is kept across a strategy or grid change, and dropped when the duration changes (its
  // default scales with the duration)
  if (y.dur === x.dur) {
    if (y.fom !== COSTS[y.dur].fom) q.push(`fom=${y.fom}`);
    if (y.ds !== Math.round(debtPerMw(y.dur) * x.mw)) q.push(`ds=${y.ds}`);
  }
  return `/cost-of-power/battery?${q.join("&")}`;
}

/** The months of one strategy and duration from the table's rows of one hub, per MW. */
export function monthsOf(rows: Row[], strat: Strategy, dur: Duration): Month[] {
  const pre = `${strat}_${dur}h_`;
  const by = new Map<string, Record<string, number>>();
  for (const r of rows) {
    if (!r.variable.startsWith(pre)) continue;
    const m = r.ts_utc.slice(0, 7);
    if (!by.has(m)) by.set(m, {});
    by.get(m)![r.variable.slice(pre.length)] = Number(r.value);
  }
  const out: Month[] = [];
  for (const [m, v] of [...by.entries()].sort((a, b) => a[0].localeCompare(b[0]))) {
    const daysHeld = v.days_held ?? 0, daysInMonth = v.days_in_month ?? 0;
    const products: Record<string, number> = {};
    for (const [k, x] of Object.entries(v)) {
      const hit = /^revenue_(.+)_usd_per_mw$/.exec(k);
      if (hit && !["energy", "ancillary", "total"].includes(hit[1])) products[hit[1]] = x;
    }
    const has = v.revenue_total_usd_per_mw !== undefined;
    out.push({
      m, daysHeld, daysOut: v.days_left_out ?? 0, daysOutAncillary: v.days_left_out_ancillary ?? 0, daysOutEnergy: v.days_left_out_energy ?? 0, daysInMonth,
      held: has && daysInMonth > 0 && daysHeld / daysInMonth >= NEAR - 1e-9,
      whole: daysInMonth > 0 && daysHeld + (v.days_left_out ?? 0) >= daysInMonth,
      energy: has ? v.revenue_energy_usd_per_mw : null, ancillary: has ? v.revenue_ancillary_usd_per_mw : null,
      total: has ? v.revenue_total_usd_per_mw : null, products,
    });
  }
  return settle(out);
}

/** Session 1892 (session 1885's fault 2, the walk of 13 November 2026): the month the headline treats as incomplete is
 * held nowhere. lastTwelve ends the window with the newest held month that is whole (session 195), so a month that has
 * reached 90 percent of its days but is not yet whole, and is newer than every whole month, was outside the headline
 * while the year chart and the income table counted it ("2026, 10 months", 66.39 per kW, beside a headline ending
 * September 2026) and months.csv marked it "held: yes" (ERCOT's October 2026, 29 of 31 days solved and 1 left out).
 * Such a month is now not held, here, so every reader of the months (the headline, the year chart, the income table,
 * the averages, the bad month's window, months.csv, the check keys and site/scripts/price-years.mjs, which writes the
 * "Price years" choice) takes the same months. A month that is not whole but older than a whole month stays held, as
 * the headline counts it inside its window. The numbers' source is unchanged: only which months count. */
export function settle(ms: Month[]): Month[] {
  let lastWhole = "";
  for (const r of ms) if (r.whole && r.m > lastWhole) lastWhole = r.m;
  return ms.map((r) => (r.held && !r.whole && r.m > lastWhole ? { ...r, held: false } : r));
}
/** Session 1892: whether a month has 90 percent of its days solved but waits to be whole before it is held (the
 * running month the headline leaves out); months.csv says so beside its "held: no". */
export const waiting = (r: Month): boolean =>
  !r.held && !r.whole && r.total !== null && r.daysInMonth > 0 && r.daysHeld / r.daysInMonth >= NEAR - 1e-9;

export type Stream = "energy" | "ancillary" | "total" | string;
const pick = (r: Month, s: Stream): number | null =>
  s === "energy" ? r.energy : s === "ancillary" ? r.ancillary : s === "total" ? r.total : r.total === null ? null : (r.products[s] ?? 0);

/** An average year of one stream, per MW: the mean of each calendar month's held months, summed over the twelve
 * calendar months, so a window that is not a whole number of years does not count one season more than another.
 * Null unless every calendar month has a held month. */
export function averageYear(ms: Month[], s: Stream): number | null {
  let sum = 0;
  for (let k = 1; k <= 12; k++) {
    const xs = ms.filter((r) => r.held && Number(r.m.slice(5, 7)) === k).map((r) => pick(r, s)).filter((v): v is number => v !== null);
    if (!xs.length) return null;
    sum += xs.reduce((a, v) => a + v, 0) / xs.length;
  }
  return sum;
}

const prevMonth = (m: string, k: number) => new Date(Date.UTC(Number(m.slice(0, 4)), Number(m.slice(5, 7)) - 1 - k, 1)).toISOString().slice(0, 7);

/** The last twelve months: the newest held month that is whole, and whose eleven months before it are all held. Null
 * if there is none. Session 195 (the owner's ruling on session 178's finding): the window ends with the last complete
 * month in the table. A month is held from 90 percent of its days, so until this session the running month entered the
 * window about three days before it ended, with the revenue of its solved days only; it now enters when every one of
 * its days is in the table, solved or left out. */
export function lastTwelve(ms: Month[]): Month[] | null {
  const by = new Map(ms.map((r) => [r.m, r]));
  for (const r of [...ms].reverse()) {
    if (!r.held || !r.whole) continue;
    const twelve = Array.from({ length: 12 }, (_, k) => by.get(prevMonth(r.m, k)));
    if (twelve.every((t) => t && t.held)) return (twelve as Month[]).reverse();
  }
  return null;
}
export const sumOf = (ms: Month[], s: Stream) => ms.reduce((a, r) => a + (pick(r, s) ?? 0), 0);

/** The 10th-percentile month of the held months by total revenue (nearest rank): one month in ten earned that or less. */
export function badMonth(ms: Month[]): Month | null {
  const sorted = ms.filter((r) => r.held).sort((a, b) => a.total! - b.total! || a.m.localeCompare(b.m));
  return sorted.length ? sorted[Math.max(0, Math.ceil(0.1 * sorted.length) - 1)] : null;
}

/** The one month that carries the window: the held month with the highest total, when it alone is more than a quarter
 * of everything the held months earned (ERCOT's February 2021, Winter Storm Uri; session 71's rule). The income table
 * then gives the average of every year held without it, beside the average with it, so a reader is not misled by one
 * storm. Nothing is removed from the data: the month stays in every other figure and on the chart. Null when no month
 * weighs that much. */
export function outlier(ms: Month[]): { m: string; share: number; averageWithout: number | null } | null {
  const held = ms.filter((r) => r.held);
  const sum = held.reduce((a, r) => a + r.total!, 0);
  if (held.length < 12 || sum <= 0) return null;
  const top = held.reduce((a, r) => (r.total! > a.total! ? r : a));
  const share = top.total! / sum;
  if (share <= 0.25) return null;
  return { m: top.m, share: share * 100, averageWithout: averageYear(ms.filter((r) => r.m !== top.m), "total") };
}
/** The average of every year held without the outlier month, one stream, per MW (null when there is no outlier). */
export function averageWithout(ms: Month[], s: Stream): number | null {
  const o = outlier(ms);
  return o ? averageYear(ms.filter((r) => r.m !== o.m), s) : null;
}

/** Session 71: the last 36 months, the window of the page's bad month: the 36 calendar months ending with the last
 * twelve months' last month (else the newest held month), and the held months in it. A market held for less than 36
 * months gives fewer; the page says how many. */
export function last36(ms: Month[]): { from: string; to: string; months: Month[] } | null {
  const held = ms.filter((r) => r.held);
  if (!held.length) return null;
  const to = (lastTwelve(ms)?.[11] ?? held.at(-1)!).m;
  const from = prevMonth(to, 35);
  return { from, to, months: held.filter((r) => r.m >= from && r.m <= to) };
}

/** Session 71: the last three full calendar years: the newest calendar year with all twelve months held, and the two
 * before it, each also complete. Null when three such years are not held (CAISO, held from August 2023 since session 273). */
export function lastThreeYears(ms: Month[]): string[] | null {
  const full = years(ms).filter((y) => y.complete).map((y) => y.y);
  const newest = full.at(-1);
  if (!newest) return null;
  const want = [0, 1, 2].map((k) => String(Number(newest) - k)).reverse();
  return want.every((y) => full.includes(y)) ? want : null;
}
/** The average of the last three full calendar years, one stream, per MW: their months' sum over three. */
export function threeYearAverage(ms: Month[], s: Stream): number | null {
  const ys = lastThreeYears(ms);
  if (!ys) return null;
  return ms.filter((r) => r.held && ys.includes(r.m.slice(0, 4))).reduce((a, r) => a + (pick(r, s) ?? 0), 0) / 3;
}

export type Year = { y: string; months: number; complete: boolean; energy: number; ancillary: number };
/** Revenue by calendar year per MW, the held months only; a year is complete when all twelve of its months are held. */
export function years(ms: Month[]): Year[] {
  const out = new Map<string, Year>();
  for (const r of ms) {
    if (!r.held) continue;
    const y = r.m.slice(0, 4);
    if (!out.has(y)) out.set(y, { y, months: 0, complete: false, energy: 0, ancillary: 0 });
    const t = out.get(y)!;
    t.months++; t.energy += r.energy!; t.ancillary += r.ancillary!;
  }
  return [...out.values()].map((t) => ({ ...t, complete: t.months === 12 })).sort((a, b) => a.y.localeCompare(b.y));
}

/** Session 257: one calendar year of one stream, or of several streams added (their names joined by "+"), in USD per kW:
 * the held months' sum over 1,000. Null unless all twelve months of the year are held, or when no stream is named. */
export function yearKw(ms: Month[], y: string, streams: string | undefined): number | null {
  const names = (streams ?? "").split("+").filter(Boolean);
  const held = ms.filter((r) => r.held && r.m.slice(0, 4) === y);
  if (!names.length || held.length !== 12) return null;
  return held.reduce((a, r) => a + names.reduce((s, n) => s + (pick(r, n) ?? 0), 0), 0) / 1000;
}

/** Debt coverage over the last twelve months: the twelve months' revenue for the reader's size, less a year of fixed
 * O&M, over the annual debt payments. `market` is the twelve months' revenue per MW. */
export function coverage(marketPerMw: number, x: Pick<Inputs, "mw" | "fom" | "ds">): number | null {
  return x.ds > 0 ? (marketPerMw * x.mw - x.fom * 1000 * x.mw) / x.ds : null;
}

export type Contract = { share: number; price: number; end: string };  // percent, USD/kW-month, YYYY-MM
/** The contract panel's results, computed in the browser. The contracted share of the battery is paid the contract
 * price per kW-month and earns nothing from the market; the rest earns the market's revenue. */
export function contractResult(ms: Month[], x: Inputs, c: Contract) {
  const s = Math.min(100, Math.max(0, c.share)) / 100;
  const contracted = s * x.mw * 1000 * c.price * 12;
  const avg = averageYear(ms, "total");
  const l12 = lastTwelve(ms);
  const market12 = l12 ? sumOf(l12, "total") : null;
  // session 71: the market lines lead with the last twelve months; the average of every year held is shown beside them
  return {
    contracted,
    market12: market12 === null ? null : (1 - s) * market12 * x.mw,
    marketAverage: avg === null ? null : (1 - s) * avg * x.mw,
    coverageWith: market12 === null || x.ds <= 0 ? null : (contracted + (1 - s) * market12 * x.mw - x.fom * 1000 * x.mw) / x.ds,
    coverageWithout: market12 === null ? null : coverage(market12, x),
    after12: market12 === null ? null : market12 * x.mw,
    afterAverage: avg === null ? null : avg * x.mw,
    first: l12 ? l12[0].m : null,
    last: l12 ? l12[11].m : null,
  };
}

export type StressRow = { variable: string; ts_utc: string; value: number; event: string };
export const EVENTS: Record<string, string> = { uri_2021: "Winter Storm Uri, February 2021", elliott_2022: "Winter Storm Elliott, December 2022", ercot_heat_2023: "The summer 2023 heat" };
// Session 257 (session 246's list for the page): the events are read from the rows of the grid shown, not from the list
// above. ERCOT's three are named events and keep their names. CAISO's are made by a rule from CAISO's own notices
// (docs/methods/battery_stack.md, "CAISO's stress days"; an id `caiso_notices_<YYYYMMDD>`), so each is labelled by its
// days, and a notice that makes a new event needs no line here.
export const EVENT_SHORT: Record<string, string> = { uri_2021: "Uri", elliott_2022: "Elliott", ercot_heat_2023: "the 2023 heat" };
/** What makes a grid's stress days, where it is a rule and not a list of named events: said in the page's sentence. */
export const STRESS_BY: Record<string, string> = { caiso: "the days of CAISO's system-wide notices" };
const dayParts = (d: string) => {
  const t = new Date(`${d.slice(0, 10)}T12:00:00Z`);
  return { day: t.getUTCDate(), month: t.toLocaleString("en-US", { month: "long", timeZone: "UTC" }), year: t.getUTCFullYear() };
};
/** An event's days in words, from its first and last held day and their count: "4 to 9 September 2024", "20 and 21
 * January 2025", "30 September to 2 October 2026". */
export function daysLabel(first: string, last: string, n: number): string {
  const a = dayParts(first), b = dayParts(last);
  if (first.slice(0, 10) === last.slice(0, 10)) return `${a.day} ${a.month} ${a.year}`;
  const join = n === 2 ? "and" : "to";
  if (a.year !== b.year) return `${a.day} ${a.month} ${a.year} ${join} ${b.day} ${b.month} ${b.year}`;
  if (a.month !== b.month) return `${a.day} ${a.month} ${join} ${b.day} ${b.month} ${b.year}`;
  return `${a.day} ${join} ${b.day} ${a.month} ${a.year}`;
}
export type StressEvent = { event: string; label: string; short: string; days: number; first: string; last: string; energy: number; ancillary: number; total: number; best: { day: string; v: number } };
/** Each stress event's held days for one strategy and duration, per MW: the window's revenue by stream and its best day.
 * The events are the ones the rows hold, in the order of their first day; `label` is a named event's name, else its
 * days, and `short` is what the page's one sentence calls it. */
export function stress(rows: StressRow[], strat: Strategy, dur: Duration): StressEvent[] {
  const pre = `${strat}_${dur}h_revenue_`;
  const byEvent = new Map<string, Map<string, Record<string, number>>>();
  for (const r of rows) {
    if (!r.event || !r.variable.startsWith(pre)) continue;
    if (!byEvent.has(r.event)) byEvent.set(r.event, new Map());
    const days = byEvent.get(r.event)!;
    const d = r.ts_utc.slice(0, 10);
    if (!days.has(d)) days.set(d, {});
    days.get(d)![r.variable.slice(pre.length).replace("_usd_per_mw", "")] = Number(r.value);
  }
  const out: StressEvent[] = [];
  for (const [event, days] of byEvent) {
    const list = [...days.entries()].sort((a, b) => a[0].localeCompare(b[0]));
    const sum = (k: string) => list.reduce((a, [, v]) => a + (v[k] ?? 0), 0);
    const best = list.reduce((a, [d, v]) => (v.total > a.v ? { day: d, v: v.total } : a), { day: list[0][0], v: list[0][1].total });
    const first = list[0][0], last = list.at(-1)![0];
    const label = EVENTS[event] ?? daysLabel(first, last, list.length);
    out.push({ event, label, short: EVENT_SHORT[event] ?? label, days: list.length, first, last, energy: sum("energy"), ancillary: sum("ancillary"), total: sum("total"), best });
  }
  return out.sort((a, b) => a.first.localeCompare(b.first) || a.event.localeCompare(b.event));
}

// Session 296 (the owner's ruling of 15 October 2026, item 6): the income table's columns are the calendar years the
// chart draws, the last twelve months, and one window the reader sets (its first and last year, and the stress events
// left out of it). No window is the ERW's: the columns "last three full years", "every year held" and "without the one
// month" are gone, and the reader's window at its default (every year held, nothing left out) is the old average.
export type EventMonth = { energy: number; ancillary: number; total: number };
/** The stress events' revenue by month, per MW, from the daily stress table's rows for one strategy and duration:
 * event id, then month (YYYY-MM), then the window's days in that month added up by stream. */
export function eventMonths(rows: StressRow[], strat: Strategy, dur: Duration): Record<string, Record<string, EventMonth>> {
  const pre = `${strat}_${dur}h_revenue_`;
  const out: Record<string, Record<string, EventMonth>> = {};
  for (const r of rows) {
    if (!r.event || !r.variable.startsWith(pre)) continue;
    const s = r.variable.slice(pre.length).replace("_usd_per_mw", "");
    if (s !== "energy" && s !== "ancillary" && s !== "total") continue;
    const m = r.ts_utc.slice(0, 7);
    const e = (out[r.event] ??= {});
    const t = (e[m] ??= { energy: 0, ancillary: 0, total: 0 });
    t[s] += Number(r.value);
  }
  return out;
}
/** The held months of a window of calendar years, first to last, with the left-out events' days taken out of each
 * month's energy, ancillary and total (the daily table holds those three streams; a product's row is not held when
 * an event is left out). An event id the rows do not hold takes nothing out. */
export function windowMonths(ms: Month[], from: string, to: string, leftOut: string[], em: Record<string, Record<string, EventMonth>>): Month[] {
  return ms.filter((r) => r.held && r.m.slice(0, 4) >= from && r.m.slice(0, 4) <= to).map((r) => {
    let energy = r.energy ?? 0, ancillary = r.ancillary ?? 0, total = r.total ?? 0;
    for (const id of leftOut) {
      const t = em[id]?.[r.m];
      if (!t) continue;
      energy -= t.energy; ancillary -= t.ancillary; total -= t.total;
    }
    return leftOut.length ? { ...r, energy, ancillary, total, products: {} } : r;
  });
}
/** The revenue of one calendar year's held months, one stream, per MW; null when none of its months is held. */
export function yearStream(ms: Month[], y: string, s: Stream): number | null {
  const held = ms.filter((r) => r.held && r.m.slice(0, 4) === y);
  return held.length ? sumOf(held, s) : null;
}
/** The window's average year of one stream, per MW: the twelve-calendar-month mean of its months (`averageYear`),
 * with the left-out events taken out first; null unless every calendar month has a held month in the window, and
 * null for a product's row once an event is left out. `leftOut` is the event ids, in any order. */
export function windowAverage(ms: Month[], from: string, to: string, leftOut: string[], em: Record<string, Record<string, EventMonth>>, s: Stream): number | null {
  if (leftOut.length && !["energy", "ancillary", "total"].includes(s)) return null;
  return averageYear(windowMonths(ms, from, to, leftOut, em), s);
}
/** The years the chart draws and the pickers offer: every calendar year with a held month, oldest first. */
export const yearsHeld = (ms: Month[]) => years(ms).map((y) => y.y);
/** The window's part of a check key: `<from>:<to>:<left-out ids joined by +, or none>`. */
export const windowKey = (from: string, to: string, leftOut: string[]) => `${from}:${to}:${leftOut.length ? [...leftOut].sort().join("+") : "none"}`;

/** One number for a check key's stat (bs|<inputs>|<stat>), for the reader's size: what the page shows and
 * check-values recomputes from its own read of the tables. */
export function stat(rows: Row[], stressRows: StressRow[], x: Inputs, what: string): number | null {
  const ms = monthsOf(rows, x.strat, x.dur);
  const parts = what.split(":");
  const [a, b, c] = parts;
  const scaled = (v: number | null) => (v === null ? null : Math.round(v * x.mw));  // whole US dollars for the reader's size
  const l12 = lastTwelve(ms);
  // session 296: a calendar year's held months (yr:<year>:<stream>, yr_kw:...) and the reader's window
  // (win:<from>:<to>:<left out>:<stream>, win_kw:...), the window with the named events' days taken out
  const win = () => windowAverage(ms, parts[1], parts[2], parts[3] === "none" ? [] : parts[3].split("+"), eventMonths(stressRows, x.strat, x.dur), parts[4]);
  switch (a) {
    case "yr": return scaled(yearStream(ms, b, c));
    case "yr_kw": { const v = yearStream(ms, b, c); return v === null ? null : v / 1000; }
    case "win": return parts.length === 5 ? scaled(win()) : null;
    case "win_kw": { if (parts.length !== 5) return null; const v = win(); return v === null ? null : v / 1000; }
    case "avg": return scaled(averageYear(ms, b));
    case "avg_kw": return (() => { const v = averageYear(ms, b); return v === null ? null : v / 1000; })();
    case "share": { const t = averageYear(ms, "total"), v = averageYear(ms, b); return t === null || v === null || t === 0 ? null : Math.round((v / t) * 100); }
    case "l12": return l12 ? scaled(sumOf(l12, b)) : null;
    case "p10": return scaled(badMonth(ms)?.total ?? null);
    case "cover": return l12 ? coverage(sumOf(l12, "total"), x) : null;
    case "n": return ms.filter((r) => r.held).length;
    case "top_share": { const o = outlier(ms); return o ? Math.round(o.share) : null; }
    case "avg_without_top": return scaled(outlier(ms)?.averageWithout ?? null);
    // session 71: the last twelve months per kW and by share; the bad month of the last 36 months; the last three full
    // years; the average of every year held without the outlier month
    case "l12_kw": return l12 ? sumOf(l12, b) / 1000 : null;
    case "l12_share": { if (!l12) return null; const t = sumOf(l12, "total"); return t === 0 ? null : Math.round((sumOf(l12, b) / t) * 100); }
    case "p10_36": return scaled(badMonth(last36(ms)?.months ?? [])?.total ?? null);
    case "n36": { const w = last36(ms); return w ? w.months.length : null; }
    case "y3": return scaled(threeYearAverage(ms, b));
    case "y3_kw": { const v = threeYearAverage(ms, b); return v === null ? null : v / 1000; }
    case "avg_without": return scaled(averageWithout(ms, b));
    case "avg_without_kw": { const v = averageWithout(ms, b); return v === null ? null : v / 1000; }
    case "ds": return x.ds;
    case "year": { const y = years(ms).find((t) => t.y === b); return y ? (c === "energy" ? y.energy : c === "ancillary" ? y.ancillary : y.energy + y.ancillary) / 1000 : null; }
    // session 257: one calendar year's held months of one stream, or of several added ("regup+regdn"), in USD per kW
    case "year_kw": return yearKw(ms, b, c);
    case "month": { const r = ms.find((t) => t.m === b); return r ? scaled(pick(r, c)) : null; }
    case "days": { const r = ms.find((t) => t.m === b); return r ? (c === "out" ? r.daysOut : r.daysHeld) : null; }
    case "out": return ms.reduce((s, r) => s + r.daysOut, 0);
    case "stress": { const e = stress(stressRows, x.strat, x.dur).find((t) => t.event === b); return e ? scaled(c === "best" ? e.best.v : c === "energy" ? e.energy : c === "ancillary" ? e.ancillary : e.total) : null; }
    default: return null;
  }
}

/** US dollars, short, as scripts/check-values.mjs formats data-format usd. */
export function usdShort(v: number): string {
  const t = (x: number) => x.toLocaleString("en-US", { maximumFractionDigits: 2 });
  if (Math.abs(v) >= 1e9) return `${t(v / 1e9)} billion`;
  if (Math.abs(v) >= 1e6) return `${t(v / 1e6)} million`;
  return v.toLocaleString("en-US");
}
export const monthName = (m: string) => new Date(`${m}-15T12:00:00Z`).toLocaleString("en-US", { month: "long", year: "numeric", timeZone: "UTC" });

/** Each product's required duration (the stored energy an upward reserve must have behind it), as
 * warehouse/derived/battery_stack.py applies it, with its source. "Assumed" marks a requirement that could not be
 * checked against the market operator's own document in session 67: one hour is used. */
export const REQUIREMENTS: Record<string, { product: string; rule: string; source: string; assumed: boolean }[]> = {
  ercot: [
    { product: "Regulation Up, Regulation Down, Responsive Reserve", rule: "30 minutes from 5 December 2025", source: "ERCOT NPRR 1282", assumed: false },
    { product: "Regulation Up, Regulation Down, Responsive Reserve", rule: "1 hour before 5 December 2025", source: "assumed", assumed: true },
    { product: "ECRS", rule: "2 hours from its start in June 2023; 1 hour from 5 December 2025", source: "ERCOT NPRR 1096 and NPRR 1282", assumed: false },
    { product: "Non-Spin", rule: "4 hours from 9 December 2022", source: "ERCOT NPRR 1096", assumed: false },
    { product: "Non-Spin", rule: "1 hour before 9 December 2022", source: "assumed", assumed: true },
  ],
  caiso: [
    { product: "Regulation Up, Regulation Down", rule: "1 hour in the day-ahead market", source: "CAISO tariff, section 8.4.1.1(g)", assumed: false },
    { product: "Spinning Reserve, Non-Spinning Reserve", rule: "30 minutes", source: "CAISO tariff, section 8.4.3", assumed: false },
  ],
  // session 86 assumed one hour for both. Session 100 read the operators' own documents (docs/methods/
  // reserve_quantities_nyiso_spp.md): SPP's protocols state 60 minutes for all four products; NYISO's tariff states one
  // hour for operating reserves from storage and no time for regulation, which stays an assumption (session 102).
  nyiso: [
    { product: "10-Minute Spinning Reserve", rule: "1 hour", source: "NYISO Market Administration and Control Area Services Tariff, section 4.4.2.1, effective 16 September 2026", assumed: false },
    { product: "Regulation Capacity", rule: "1 hour", source: "the tariff states no time (Rate Schedule 3, section 15.3.2.1(e), lets NYISO reduce a storage resource's regulation capacity for its energy level), so one hour is used", assumed: true },
  ],
  spp: [
    { product: "Regulation Up, Regulation Down, Spinning Reserve, Supplemental Reserve", rule: "60 minutes", source: "SPP Integrated Marketplace Protocols, Revision 119, section 4.2.2", assumed: false },
  ],
};
/** Session 102: how long a reserve must be backed on a grid in review, in words (session 100's verified rules). */
export const DURATION_WORDS: Record<string, string> = {
  nyiso: "How long a reserve must be backed is NYISO's own rule for spinning reserve, one hour (its tariff, section 4.4.2.1). For regulation the tariff states no time, so one hour is assumed; a shorter requirement would raise these numbers and a longer one lower them.",
  spp: "How long a reserve must be backed is SPP's own rule, 60 minutes for each of the four products (Integrated Marketplace Protocols, Revision 119, section 4.2.2).",
};
/** Session 86: what the model leaves out on a grid in review, in words. */
export const LEFT_OUT: Record<string, string> = {
  nyiso: "NYISO's 10-minute non-synchronous and 30-minute reserves are left out: in every hour held, 10-minute spinning reserve paid at least as much for the same megawatt. Regulation is one product in New York, up and down together, so an award takes the battery's power in both directions",
  spp: "SPP's ramp capability and uncertainty products are left out: what a battery must hold behind them was not read",
};

// Session 178: the model's day-ahead ancillary revenue beside what ERCOT's storage resources were really awarded, over
// the months both hold whole, in USD per kW of power and month. The page reads it from data/battery_awards_beside.json
// (warehouse/derived/battery_awards_compare.py --snapshot), never from the live set: one line, ERCOT only.
// docs/methods/battery_earns_algorithm.md, "Beside ERCOT's real awards", has the caveats.
export type AwardsCase = { first: string; last: string; months: number; model: number; fleet: number; ratio: number };
export type AwardsSnapshot = { built: string; cases: Record<string, AwardsCase> };
/** The comparison for one strategy and duration, or null when the snapshot holds none (or the grid is not ERCOT). */
export function awardsBeside(snap: AwardsSnapshot, grid: string, strat: Strategy, dur: Duration): AwardsCase | null {
  if (grid !== "ercot") return null;
  const c = snap?.cases?.[`${strat}_${dur}h`];
  const ok = c && [c.months, c.model, c.fleet, c.ratio].every((v) => typeof v === "number" && Number.isFinite(v)) && c.months > 0 && c.fleet > 0;
  return ok ? c : null;
}
// Session 257 (session 246's list for the page): what plays the part of ERCOT's awards line for CAISO. CAISO's storage
// awards are not held, so the real fleet's figures are a published report's, not a table's: CAISO's Department of Market
// Monitoring says batteries in CAISO's area with a full year of operation earned "nearly $35/kW-yr in market revenues
// for energy and $9/kW-yr for regulation" in 2025. The two figures are typed here from docs/methods/battery_stack.md,
// "CAISO beside its market monitor" (tests/test_session257.py holds them to that note). The model's two figures beside
// them are not typed: the page computes them from battery_stack_monthly for the case the note compares, a 4-hour
// battery on the day-ahead schedule over the same year (yearKw; check keys bs|<that case>|year_kw:2025:<streams>).
export type FleetBeside = { year: string; dur: Duration; strat: Strategy; energy: number; regulation: number; regulationStreams: string; publisher: string; report: string; where: string; url: string };
export const FLEET_BESIDE: Record<string, FleetBeside> = {
  caiso: {
    year: "2025", dur: 4, strat: "dayahead", energy: 35, regulation: 9, regulationStreams: "regup+regdn",
    publisher: "CAISO Department of Market Monitoring", report: "2025 Annual Report on Market Issues and Performance", where: "June 2026, section 1.3.3, Tables 1.7 and 1.8",
    url: "https://www.caiso.com/documents/2025-annual-report-on-market-issues-and-performance.pdf",
  },
};
/** The published real-fleet figures to set beside a grid's model, or null when none is held for it (ERCOT has its
 * awards line, awardsBeside; the grids in review have neither). */
export const fleetBeside = (grid: string): FleetBeside | null => FLEET_BESIDE[grid] ?? null;
/** The inputs of the case the published fleet figures are set beside, at the reader's size: its check keys' inputs. */
export function fleetCase(f: FleetBeside, grid: string, mw: number): Inputs {
  return inputsOf({ grid, dur: String(f.dur), strat: f.strat, mw: String(mw) });
}

/** One number of a check key bsa|<strategy>_<N>h|<model, fleet, ratio or months>, from the snapshot. */
export function awardsStat(snap: AwardsSnapshot, k: string, what: string): number | null {
  const hit = /^(foresight|dayahead)_(2|4|8)h$/.exec(k);
  const c = hit ? awardsBeside(snap, "ercot", hit[1] as Strategy, Number(hit[2]) as Duration) : null;
  return c && ["model", "fleet", "ratio", "months"].includes(what) ? (c as unknown as Record<string, number>)[what] : null;
}
