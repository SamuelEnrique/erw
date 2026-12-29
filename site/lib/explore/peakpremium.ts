// Energy Research Warehouse (ERW) site, session 403: the ERCOT peak premium explorer's own parts
// (/explore/ercot-peak-premium; the frame is components/explore/Explore.tsx). It reads the two derived tables
// ercot_peak_premium_annual and ercot_peak_premium_monthly (docs/methods/ercot_peak_premium.md) as they stand, and
// computes nothing: every figure it shows is a row of one of them, with that row's check key. Chain 1010 (items PRI-17
// and TEA-22): but two, the traded block's premium over off-peak and the peak spread less the midday spread, each made
// of three rows here (tradedPremium and spreadGap below) and drawn with no check key, since neither is a row.
// The block of 21:00 to 12:00 is "The other 15 hours" on the page (its label was the one word overnight: it is the night and the whole
// morning); the tables' columns keep the name overnight.

export const ANNUAL = "ercot_peak_premium_annual";
export const MONTHLY = "ercot_peak_premium_monthly";
export const THESIS_HUB = "ercot:HB_HUBAVG";   // the hub of the thesis (the method note)

export type Row = { entity: string; variable: string; ts_utc: string; value: number };

/** The four time-of-day blocks, by the local (America/Chicago) hour an interval starts (the method note's table). */
export const BLOCKS = [
  { key: "overnight", label: "The other 15 hours", hours: "21:00 to 12:00" },
  { key: "midday", label: "Midday", hours: "12:00 to 16:00" },
  { key: "peak", label: "Peak", hours: "16:00 to 21:00" },
  { key: "all", label: "All intervals", hours: "24 hours" },
] as const;
export const STATS = ["min", "q1", "median", "q3", "max"] as const;

/** The thesis's figures (the method note's "Thesis reproduction" table and the metrics it defines), in the order shown. */
export const FIGURES = [
  { v: "all_median", label: "Median, all intervals", unit: "USD/MWh" },
  { v: "all_p999", label: "99.9th percentile, all intervals", unit: "USD/MWh" },
  { v: "worst_interval_multiple", label: "Worst-interval multiple (99.9th percentile over the median)", unit: "ratio" },
  { v: "peak_iqr", label: "Peak-block IQR (Q3 minus Q1, 16:00 to 21:00)", unit: "USD/MWh" },
  { v: "peak_minus_midday_median", label: "Peak median minus midday median", unit: "USD/MWh" },
  { v: "midday_min", label: "Midday minimum", unit: "USD/MWh" },
  { v: "n_scarcity", label: "Intervals at or above 1,000 USD/MWh", unit: "count" },
  { v: "n_negative", label: "Intervals at or below 0 USD/MWh", unit: "count" },
  { v: "n_intervals", label: "15-minute intervals in the period", unit: "count" },
] as const;

/** Decided by chain 795 on 29 November 2026 (ranked entry 96; built by session 7708): the means and the traded block
 *  beside the medians. Each is a row of the table, written by the builder (warehouse/derived/ercot_peak_premium.py); a
 *  table built before the decision holds none of them, and the section is not drawn. */
export const MEANS = [
  { v: "peak_median", label: "Peak median (16:00 to 21:00), as on the page", unit: "USD/MWh" },
  { v: "peak_mean", label: "Peak mean (16:00 to 21:00)", unit: "USD/MWh" },
  { v: "all_median", label: "Median, all intervals", unit: "USD/MWh" },
  { v: "all_mean", label: "Mean, all intervals", unit: "USD/MWh" },
  { v: "all_mean_load_weighted", label: "Mean weighted by ERCOT's system load, all intervals", unit: "USD/MWh" },
  { v: "traded_median", label: "Median, 06:00 to 22:00 on weekdays (the traded block)", unit: "USD/MWh" },
  { v: "traded_mean", label: "Mean, 06:00 to 22:00 on weekdays (the traded block)", unit: "USD/MWh" },
] as const;

/** Session 7516 (chain 304, part B): the figures drawn for two hubs side by side (the address's `vs`), in the order
 *  shown: the peak block first, then the blocks it is read against, then the thesis's tail figures. Each is a row of the
 *  table for its own hub; the page takes no difference between the two. */
export const SIDE = [
  { v: "peak_median", label: "Peak median (16:00 to 21:00)", unit: "USD/MWh" },
  { v: "peak_q1", label: "Peak Q1", unit: "USD/MWh" },
  { v: "peak_q3", label: "Peak Q3", unit: "USD/MWh" },
  { v: "peak_iqr", label: "Peak-block IQR (Q3 minus Q1)", unit: "USD/MWh" },
  { v: "midday_median", label: "Midday median (12:00 to 16:00)", unit: "USD/MWh" },
  { v: "peak_minus_midday_median", label: "Peak median minus midday median", unit: "USD/MWh" },
  { v: "overnight_median", label: "The other 15 hours, median (21:00 to 12:00)", unit: "USD/MWh" },
  { v: "all_median", label: "Median, all intervals", unit: "USD/MWh" },
  { v: "all_p999", label: "99.9th percentile, all intervals", unit: "USD/MWh" },
  { v: "all_max", label: "Maximum, all intervals", unit: "USD/MWh" },
  { v: "n_scarcity", label: "Intervals at or above 1,000 USD/MWh", unit: "count" },
  { v: "n_negative", label: "Intervals at or below 0 USD/MWh", unit: "count" },
  { v: "n_intervals", label: "15-minute intervals in the period", unit: "count" },
] as const;

/** Quarter hours in a full ERCOT operating year (the method note's completeness rule). */
export function fullYear(y: number): number {
  return (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0 ? 35_136 : 35_040;
}

/** Quarter hours in a full calendar month of America/Chicago: its days times 96, four fewer in the month the clocks go
 *  forward (March) and four more in the month they go back (November), as the United States has set them since 2007
 *  (the tables start in 2015). */
export function fullMonth(y: number, m: number): number {
  const days = new Date(Date.UTC(y, m, 0)).getUTCDate();
  return days * 96 + (m === 3 ? -4 : m === 11 ? 4 : 0);
}

/** Whether a month's interval count is short of a full month: the newest month of the table, which the header calls
 *  partial. Session 7507 (chain 304): held to the month's exact count. Until then the rule was "below days times 96
 *  less four" for every month, so a month up to an hour short (two hours in November) was drawn as complete and could
 *  become a view's default second year. */
export function partialMonth(y: number, m: number, n: number): boolean {
  return n < fullMonth(y, m);
}

/** The label timestamp of a period, as the tables write it: a year's first day, or a month's. */
export function periodTs(year: number, month: number | null): string {
  return `${year}-${String(month ?? 1).padStart(2, "0")}-01T00:00:00Z`;
}

/** One row's value, by variable and label timestamp, among the rows of one hub. */
export function valueOf(rows: Row[], variable: string, ts: string): number | undefined {
  const t = new Date(ts).getTime();
  return rows.find((r) => r.variable === variable && new Date(r.ts_utc).getTime() === t)?.value;
}

// ---- chain 1010, items PRI-17 and TEA-22: the two figures the page works out from rows of the table ----------------
// Until this chain the page computed nothing. These two are each made of three rows of the table for one hub and one
// period, on the page, so that they follow the hub, the years and the month the filters choose; neither is typed.

/** Weekdays (Monday to Friday) of a year, or of one calendar month of it. */
export function weekdays(y: number, month: number | null): number {
  const first = Date.UTC(y, month ? month - 1 : 0, 1), end = month ? Date.UTC(y, month, 1) : Date.UTC(y + 1, 0, 1);
  let n = 0;
  for (let t = first; t < end; t += 86_400_000) {
    const d = new Date(t).getUTCDay();
    if (d !== 0 && d !== 6) n++;
  }
  return n;
}

/** PRI-17: the premium of the traded on-peak block, USD/MWh: the mean price of the 06:00 to 22:00 weekday block
 *  (`traded_mean`) less the mean of every other interval of the period ("off-peak"). The table holds no off-peak mean;
 *  it follows from three rows: off-peak = (all_mean x n_intervals less traded_mean x k) / (n_intervals less k), where
 *  k is the block's count of intervals, 64 on each weekday (the clocks change on a Sunday at 02:00, so no weekday gains
 *  or loses one; holidays are left in, as the builder leaves them). Only for a period that is over: a year or a month
 *  short of its intervals has no k the calendar can give, and no figure. */
export function tradedPremium(rows: Row[], y: number, month: number | null): number | undefined {
  const ts = periodTs(y, month);
  const all = valueOf(rows, "all_mean", ts), traded = valueOf(rows, "traded_mean", ts), n = valueOf(rows, "n_intervals", ts);
  if (all === undefined || traded === undefined || n === undefined) return undefined;
  if (n !== (month ? fullMonth(y, month) : fullYear(y))) return undefined;
  const k = weekdays(y, month) * 64;
  return k > 0 && n > k ? traded - (all * n - traded * k) / (n - k) : undefined;
}

/** PRI-17: the sentence under the page's definition. The premium of each period named is rounded to the dollar; a
 *  period with no figure (not over, or not held) is left out, and with none the sentence ends at "block". */
export const DAY_SHAPE = "It is a measure of the day's shape, not the premium of the traded on-peak block";
export function dayShape(parts: { when: string; usd: number | undefined }[]): string {
  const held = parts.filter((p): p is { when: string; usd: number } => p.usd !== undefined)
    .map((p) => { const r = Math.round(p.usd) || 0; return { when: p.when, usd: Math.abs(r), over: r >= 0 }; });
  if (held.length === 0) return `${DAY_SHAPE}.`;
  const [a, b] = held;
  const first = `${DAY_SHAPE}, which averaged about USD ${a.usd} per MWh ${a.over ? "over" : "under"} off-peak in ${a.when}`;
  if (!b) return `${first}.`;
  if (a.over === b.over) return a.usd === b.usd ? `${first} and in ${b.when}.` : `${first} and about USD ${b.usd} in ${b.when}.`;
  return `${first} and about USD ${b.usd} ${b.over ? "over" : "under"} it in ${b.when}.`;
}

/** TEA-22: the peak block's spread less the midday block's, USD/MWh: `peak_iqr` less (`midday_q3` less `midday_q1`),
 *  three rows of the table (it holds no midday IQR of its own). To the cent, a half rounded up after the sum is cleaned
 *  of binary noise at its fourth decimal (the quartiles carry four): 34.12 less 14.345 is 19.775 and reads 19.78. */
export function spreadGap(rows: Row[], y: number, month: number | null): number | undefined {
  const ts = periodTs(y, month);
  const p = valueOf(rows, "peak_iqr", ts), q1 = valueOf(rows, "midday_q1", ts), q3 = valueOf(rows, "midday_q3", ts);
  if (p === undefined || q1 === undefined || q3 === undefined) return undefined;
  return Math.round(Math.round((p - (q3 - q1)) * 1e4) / 100) / 100;
}

/** The "Last input interval" of a table's header (the newest interval the tables were computed from), or null. */
export function lastInput(header: string[]): string | null {
  const l = header.find((x) => x.startsWith("Last input interval:"));
  const m = l?.match(/(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)/);
  return m ? m[1] : null;
}
