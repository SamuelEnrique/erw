// Chain 1010, item BAT-04 (session 49100; chain 1003's row C1003-24). The battery tab said of 2021 that reserve prices
// "stood near the cap for days". They cleared far above it. The count is the table's own: data/battery_storm_reserve.json
// is written by warehouse/derived/battery_storm_reserve.py from ercot_as_prices (public), and tests/test_c1010_bat04.py
// counts it again where the table is on the machine. The two caps are publishers' figures, each with its document.
// Nothing here says what such a week would pay under the cap of 2022: the model was not solved again on capped prices.
import data from "@/data/battery_storm_reserve.json";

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
