// Chain 1010, item BAT-04 (session 49100; chain 1003's row C1003-24). The battery tab said of 2021 that reserve prices
// "stood near the cap for days". They cleared far above it. The count is the table's own: data/battery_storm_reserve.json
// is written by warehouse/derived/battery_storm_reserve.py from ercot_as_prices (public), and tests/test_c1010_bat04.py
// counts it again where the table is on the machine. The two caps are publishers' figures, each with its document.
// Nothing here says what such a week would pay under the cap of 2022: the model was not solved again on capped prices.
// (BAT-04's second commit, lane gen: it now has been. data/battery_storm_capped.json is written by
// warehouse/derived/battery_storm_capped.py, which solves the storm window's days with the model's own day solver at the
// prices as they cleared and again with every price held to the cap since 2022. stormCapped below reads it. It is a flat
// cap in every hour and no more; the page's repeats are still paid at the prices as they cleared.)
import data from "@/data/battery_storm_reserve.json";
import cappedData from "@/data/battery_storm_capped.json";

export type StormService = { name: string; hours: number; above_cap: number; highest: number; highest_at: string };
export type StormFile = {
  table: string; days: string; hours: number;
  cap_2021_usd_per_mwh: number; cap_2021_source: string; cap_2021_url: string;
  cap_since_usd_per_mwh: number; cap_since_day: string; cap_since_source: string; cap_since_url: string;
  services: Record<string, StormService>;
};
export const STORM = data as unknown as StormFile;
/** The stress table's name for the event these prices belong to (lib/batterystack.ts, EVENTS). */
export const STORM_EVENT = "uri_2021";
/** The service the sentence names: the one the storm's income mostly came from (docs/methods/battery_stack.md). */
export const STORM_SERVICE = "ercot:RRS";

const whole = (v: number) => Math.round(v).toLocaleString("en-US");
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
/** "2022-01-01" as "1 January 2022". */
export function dayWords(iso: string): string {
  const [y, m, d] = iso.slice(0, 10).split("-").map(Number);
  return `${d} ${MONTHS[m - 1]} ${y}`;
}

export type StormCappedCase = { as_cleared: number; capped: number; days: number };
export type StormCappedFile = {
  event: string; from: string; to: string; unit: string; cap_usd_per_mwh: number; cap_since_day: string; tables: string[];
  cases: Record<string, StormCappedCase>;
};
export const STORM_CAPPED = cappedData as unknown as StormCappedFile;

/** "2021-02-07" and "2021-02-24" as "7 to 24 February 2021"; two months or two years as two whole days. */
export function spanWords(a: string, b: string): string {
  return a.slice(0, 7) === b.slice(0, 7) ? `${Number(a.slice(8, 10))} to ${dayWords(b)}` : `${dayWords(a)} to ${dayWords(b)}`;
}

/** The storm window for one strategy and duration, from the file: what the model gives at the prices as they cleared
 * and with every price held to the cap since 2022, in USD per kW. Null when the file has no such case, when the file's
 * cap is not the cap the storm sentence names, or when the capped sum is not the smaller (the file is then wrong and
 * nothing is said). */
export function stormCapped(strat: string, dur: number, file: StormCappedFile = STORM_CAPPED, storm: StormFile = STORM) {
  const c = file.cases[`${strat}_${dur}h`];
  if (!c || file.event !== STORM_EVENT || file.cap_usd_per_mwh !== storm.cap_since_usd_per_mwh || !(c.capped > 0) || !(c.capped < c.as_cleared)) return null;
  const perKw = (usdPerMw: number) => usdPerMw / (file.unit === "USD/MW" ? 1e3 : 1);
  return {
    cap: whole(file.cap_usd_per_mwh), days: c.days, when: spanWords(file.from, file.to),
    capped: perKw(c.capped), cleared: perKw(c.as_cleared), cappedWords: whole(perKw(c.capped)), clearedWords: whole(perKw(c.as_cleared)),
  };
}

/** The figures of the sentence, each from the file: the hours of the five days, the hours above the cap of the time,
 * the highest price, and the two caps as written. */
export function stormFacts(file: StormFile = STORM) {
  const s = file.services[STORM_SERVICE];
  return {
    service: s.name, days: file.days, hours: s.hours, above: s.above_cap, highest: whole(s.highest), table: file.table,
    cap2021: whole(file.cap_2021_usd_per_mwh), cap2021Source: file.cap_2021_source, cap2021Url: file.cap_2021_url,
    capSince: whole(file.cap_since_usd_per_mwh), capSinceDay: dayWords(file.cap_since_day), capSinceSource: file.cap_since_source, capSinceUrl: file.cap_since_url,
  };
}
