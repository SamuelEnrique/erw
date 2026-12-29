// Session 126: demand growth with the weather taken out (since session 152 the second view of /demand, in review:
// lib/demandpage.ts; built as /demand/weather). Pure functions over the site's
// own copy of eia930_demand_weather (data/demand_weather.json, written by warehouse/derived/demand_weather.py
// --snapshot). Nothing is computed here that the table does not hold: these choose, order and format.

export type Figure = {
  actual: number; expected: number; base: number; growth_pct: number; weather_pct: number; unexplained_pct: number;
  uncertainty_pct: number | null; holdouts: number; finding: boolean; window: string; used: number; wanted: number; at: string | null; outside?: boolean;
};
export type Held = { growth_pct: number; weather_pct: number; unexplained_pct: number; actual: number; expected: number };
export type Fit = {
  hours: number; kinds: number; in_sample_mape_pct: number; oos_mape_pct: number; oos_daily_mape_pct: number; plain_oos_mape_pct: number;
  oos_by_year: Record<string, { mape_pct: number; hours: number }>; hours_not_used: number; hours_held: number; shed_hours: number;
};
export type Grid = {
  name: string; tz: string; fit: Fit; through: string; newest: number;
  years: Record<string, Record<string, Figure | null>>; holdout: Record<string, Record<string, Held | null>>;
};
export type Station = {
  ba: string; usaf: string; wban: string; weight: number; metro: string; name: string; state: string; hours: number; measured: number;
  population?: number; cbsa?: string; cbsa_name?: string; weight_stated?: number;
  interpolated: number; missing: number; longest_gap: number; agree: number; agree_synoptic: number; mean_diff_c: number; shared_hours: number;
};
export type Shift = { mape_pct: number | null; bias_pct: number | null; hours: number };
export type WeatherFile = {
  built_at: string; table: string; train: number[]; through: string; metrics: string[]; grids: Record<string, Grid>;
  equal_weights: { moved: { largest_energy: number; largest_any: number; figures: number } | null } | null;
  california: { late_to: string; join: string; windows: { label: string; start: string; end: string; a_year_earlier: boolean; shifts: Record<string, Shift> }[] };
  dew?: { adopted: boolean; threshold_f: number; by_grid: Record<string, { without: { hour: number; day: number }; with_dew: { hour: number; day: number } }> };
  isne_four_of_five?: { years: Record<string, Record<string, Figure | null>>; hours_held: number; hours: number; hours_on_four: number; least: number } | null;
  weather?: { rows_read: number; ceiling: number; through: string; rule_check?: string[]; stations: Record<string, Station>; grids: Record<string, { hours_held: number; hours: number; hours_with_interpolation: number; days: number }> };
};

export const TABLE = "eia930_demand_weather";
export const ORDER = ["ERCO", "CISO", "PJM", "MISO", "SWPP", "NYIS", "ISNE"];
export const FIGURES = [
  { slug: "energy", key: "energy", name: "The year's energy", what: "the mean of the year's hours" },
  { slug: "summer", key: "summer_peak", name: "The summer peak", what: "the highest hour of June to September" },
  { slug: "winter", key: "winter_peak", name: "The winter peak", what: "the highest hour of December of the year before to February" },
  { slug: "night", key: "overnight_min", name: "The overnight minimum", what: "the mean over the year's days of the lowest hour from midnight to 6 am, local time" },
] as const;

export const whole = (v: number) => Math.round(v).toLocaleString("en-US");
export const one = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
/** A growth figure with its sign, to one decimal: "+7.2" or "-0.4". */
export const signed = (v: number) => `${v > 0 ? "+" : ""}${one(v)}`;
/** The address of a figure and year: the second view of the one demand page (session 152; until then the page stood at
 *  /demand/weather, which now redirects here: next.config.ts). */
export const href = (figure: string, year: string | number) => `/demand?view=weather&figure=${figure}&year=${year}`;

/** Session 8420 (chain 503, part C): the grid objects alone, and which of them are read. The view of the whole country
 *  (components/demand/Country.tsx) gives these functions the `weather` objects of one or two regions' page files, which
 *  have the form of a grid object here, with their own codes as `order`. Without `order` each function reads the seven
 *  grids as before; nothing the weather view reads moved. */
export type Grids = Pick<WeatherFile, "grids">;
/** The years after the fit's, in order. */
export function years(f: Grids, order: readonly string[] = ORDER): string[] {
  return [...new Set(order.flatMap((b) => Object.keys(f.grids[b].years)))].sort();
}
/** The newest year that is whole (the newest of all is partial unless its last day is 31 December). */
export function lastWholeYear(f: Grids, order: readonly string[] = ORDER): string {
  const ys = years(f, order);
  const newest = Math.max(...order.map((b) => f.grids[b].newest));
  const partial = order.some((b) => f.grids[b].newest === newest && f.grids[b].through < "12-31");
  return partial ? String(ys.filter((y) => Number(y) < newest).pop() ?? ys[ys.length - 1]) : String(newest);
}
/** The figure and the year the address asks for, or the year's energy in the last whole year. */
export function choices(f: WeatherFile, q: Record<string, string | undefined>) {
  const figure = FIGURES.find((x) => x.slug === q.figure) ?? FIGURES[0];
  const ys = years(f);
  const year = q.year && ys.includes(q.year) ? q.year : lastWholeYear(f);
  return { figure, year };
}
export const figureOf = (f: Grids, ba: string, year: string, key: string): Figure | null => f.grids[ba].years[year]?.[key] ?? null;

/** What a figure's remainder may be called: a finding only when it is larger than its uncertainty. */
export function reading(g: Figure | null): "not held" | "a finding" | "smaller than its uncertainty" | "beyond the weather the fit saw" {
  if (!g || g.uncertainty_pct === null) return "not held";
  if (g.finding) return "a finding";
  return g.outside ? "beyond the weather the fit saw" : "smaller than its uncertainty";
}
/** The grids of one figure and year, split by whether the growth the weather does not explain is a finding. */
export function split(f: WeatherFile, year: string, key: string) {
  const all = ORDER.map((ba) => ({ ba, name: f.grids[ba].name, g: figureOf(f, ba, year, key) }));
  const found = all.filter((x) => x.g && x.g.finding).sort((a, b) => Math.abs(b.g!.unexplained_pct) - Math.abs(a.g!.unexplained_pct));
  return { found, not: all.filter((x) => x.g && !x.g.finding), absent: all.filter((x) => !x.g) };
}
/** Chain 1010 (ECO-04): California read apart. EIA's demand for California counts the power its batteries draw to
 *  charge, the fit is made on 2019 to 2021 when the fleet was small, and so the fleet's growth lands in the part the
 *  temperature does not explain. data/demand_weather_charging.json (warehouse/derived/demand_weather_charging.py)
 *  holds California's figures from the same fit with the charging taken off hour by hour first. Where it holds the
 *  figure of a year, California leaves the summary sentence's count and has its own sentence after it; where it does
 *  not, California is counted as before. Nothing is computed here: these choose and word. */
export type ChargingWeather = {
  grid: string; built: string; site_file_built_at: string; through: string | null; newest: number;
  hours: { demand: number; charging_held: number; hours_kept: number };
  years: Record<string, Record<string, Figure | null>>;
};
export const APART = "CISO";
export type Apart = { ba: string; printed: Figure; less: Figure };
/** California's figure of one year as EIA prints demand and without the charging, or null where either is not held. */
export function apartOf(f: Grids, c: ChargingWeather | null | undefined, year: string, key: string): Apart | null {
  if (!c || c.grid !== APART || !f.grids[APART]) return null;
  const printed = figureOf(f, APART, year, key), less = c.years[year]?.[key] ?? null;
  return printed && less && printed.uncertainty_pct !== null && less.uncertainty_pct !== null ? { ba: APART, printed, less } : null;
}
/** split(), with California taken out of the three lists where apartOf() holds its figure. */
export function counted(f: WeatherFile, c: ChargingWeather | null | undefined, year: string, key: string) {
  const apart = apartOf(f, c, year, key);
  const s = split(f, year, key);
  const keep = <T extends { ba: string }>(xs: T[]) => (apart ? xs.filter((x) => x.ba !== apart.ba) : xs);
  return { found: keep(s.found), not: keep(s.not), absent: keep(s.absent), apart, grids: ORDER.length - s.absent.length - (apart ? 1 : 0) };
}
/** California's own sentence, in three parts so the page can mark its two numbers. Where EIA's figure is a finding
 *  and the figure without the charging is not one, or is one the other way, the remainder is the charging. */
export function apartWords(a: Apart, year: string): { lead: string; before: string; u: string; pm: string; after: string; all: string } {
  const p = a.printed, l = a.less;
  const isCharging = p.finding && (!l.finding || (p.unexplained_pct >= 0) !== (l.unexplained_pct >= 0));
  const lead = isCharging ? "California's remainder is the charging of its batteries, which EIA counts as demand."
    : "California is read apart, because EIA counts the charging of its batteries as demand.";
  const part = /^1 January to \d\d-\d\d$/.test(l.window) ? `, read through ${day(`${year}-${l.window.slice(-5)}T00:00:00Z`)},` : "";
  const before = `Without it the ${year} figure${part} is `;
  const u = signed(l.unexplained_pct), pm = one(l.uncertainty_pct!);
  const after = l.finding ? `, which is a finding: growth by ${l.unexplained_pct >= 0 ? "more" : "less"} than the temperature explains.` : ", which is not a finding.";
  return { lead, before, u, pm, after, all: `${lead} ${before}${u} percent, give or take ${pm}${after}` };
}
/** Session 7543 (the read of /demand, rows 3 and 4): the grids of the summary sentence in four parts. A finding above
 *  zero grew by more than the temperature explains, one below zero by less; of the rest, a peak beyond the weather the
 *  fit saw is not a finding for that reason, and the others are inside the fit's own error. */
export function summaryParts<T extends { g: Figure | null }>(found: T[], not: T[]) {
  return {
    up: found.filter((x) => x.g!.unexplained_pct >= 0), down: found.filter((x) => x.g!.unexplained_pct < 0),
    within: not.filter((x) => !x.g!.outside), beyond: not.filter((x) => x.g!.outside),
  };
}
/** Session 7543 (the read, row 2): the hover of a "Metered, MW" cell. The figure is read on the hours the fit holds (all
 *  five stations' weather held), so a year's energy can stand some MW from the as-metered view's average of the same
 *  year, which uses every hour that passes the screen. `m` is that year's row of the as-metered table (or undefined). */
export function meteredWhy(name: string, year: string, key: string, g: Figure, m: Record<string, number> | undefined): string {
  const hours = `${whole(g.used)} of ${whole(g.wanted)} ${key === "overnight_min" ? "days" : "hours"}`;
  const on = key === "energy" ? `the mean of the ${hours} whose weather all five stations hold, the hours the fit is read on`
    : key === "overnight_min" ? `the mean over the ${hours} whose six night hours are all used`
    : `the highest of the ${hours} of the season whose weather all five stations hold`;
  let beside = "";
  if (key === "energy") {
    beside = m?.avg_demand_mw !== undefined
      ? ` The as-metered view's average of ${year} is ${whole(m.avg_demand_mw)} MW, over the ${whole(m.hours_used)} hours it uses (every hour that passes the screen, weather or not): ${whole(Math.abs(g.actual - m.avg_demand_mw))} MW apart.`
      : ` The as-metered view's year so far runs to the end of its last whole month, another window.`;
  } else if (key !== "overnight_min") {
    const peak = m?.peak_demand_mw ?? m?.ytd_peak_demand_mw;
    if (peak !== undefined) beside = ` The as-metered view's highest hour of ${year}${m?.peak_demand_mw === undefined ? " so far" : ""} is ${whole(peak)} MW${Math.round(peak) === Math.round(g.actual) ? ": the same hour" : ""}.`;
  }
  return `${name}, ${year}: ${whole(g.actual)} MW, ${on}.${beside}`;
}
/** Every finding of the table, strongest first: by how many times its uncertainty the remainder is. */
export function strongest(f: WeatherFile, n = 5) {
  const out: { ba: string; name: string; year: string; key: string; g: Figure; times: number }[] = [];
  for (const ba of ORDER) for (const [year, row] of Object.entries(f.grids[ba].years)) for (const [key, g] of Object.entries(row)) {
    if (g && g.finding && g.uncertainty_pct) out.push({ ba, name: f.grids[ba].name, year, key, g, times: Math.abs(g.unexplained_pct) / g.uncertainty_pct });
  }
  return out.sort((a, b) => b.times - a.times).slice(0, n);
}
export const day = (ts: string) => new Date(ts).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
