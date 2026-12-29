// Energy Research Warehouse (ERW) site, chain 1010, item BAT-01. The battery tab said that a battery "earned" what the
// model gives it. Under the headline it now sets the model's battery beside Texas's real fleet over the same months.
//
//   the fleet: what ERCOT's storage fleet made in its day-ahead and real-time markets, real time at the hub average's
//     price, per MW of the fleet's power, by month (ERCOT's 60-day disclosures). The awards page draws the same sum.
//     Contracts outside the market are not in it.
//   the model: this page's battery at the hub average, the same months.
//
// Both come from data/battery_real_fleet.json, the months copied from the two tables by
// warehouse/derived/battery_real_fleet.py: no new read of the live set, as the awards line of session 178. The page
// adds the months up here. The sentence is drawn only when the model holds every month the fleet's table holds whole;
// nothing is scaled or filled, and no figure of the pair is typed. The fleet's hours are a publisher's figure, typed
// with its document.
import data from "@/data/battery_real_fleet.json";

export type RealFleetFile = {
  fleet_table: string; model_table: string; model_entity: string;
  /** the months the fleet's table holds whole, YYYY-MM, oldest first */
  months: string[];
  /** USD per MW of power, by month: the fleet, and the model for each <strategy>_<N>h */
  fleet: Record<string, number>;
  model: Record<string, Record<string, number>>;
};
export const REAL_FLEET = data as unknown as RealFleetFile;

/** How many hours Texas's fleet holds on average, as ERCOT's market monitor states it for the end of 2025. */
export const FLEET_HOURS = {
  hours: 1.83,
  source: "Potomac Economics, 2025 State of the Market Report for the ERCOT Electricity Markets, June 2026, pages 13 and 21",
  url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf",
};

export type RealFleet = {
  months: string[];
  /** the months in words, "From February to July 2026" for a run, "In ..." for a single month or a list */
  when: string;
  /** USD per kW over those months: the model's battery, and the fleet per kW of its power */
  model: number; fleet: number;
  /** what the page may say of the two: "far less" when the fleet made half the model's figure or less */
  less: "far less" | "less" | null;
  table: string;
};

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const name = (m: string) => `${MONTHS[Number(m.slice(5, 7)) - 1]} ${m.slice(0, 4)}`;
const index = (m: string) => Number(m.slice(0, 4)) * 12 + Number(m.slice(5, 7));

/** The months in words: "From February to July 2026" for a run within a year, each month named otherwise. */
export function whenWords(ms: string[]): string {
  if (ms.length === 1) return `In ${name(ms[0])}`;
  const run = ms.every((m, i) => i === 0 || index(m) - index(ms[i - 1]) === 1);
  if (!run) return `In ${ms.map(name).join(", ")}`;
  const first = ms[0], last = ms[ms.length - 1];
  return first.slice(0, 4) === last.slice(0, 4) ? `From ${MONTHS[Number(first.slice(5, 7)) - 1]} to ${name(last)}` : `From ${name(first)} to ${name(last)}`;
}

/** The pair for one strategy and duration, or null when the file holds no whole month or the model lacks one of them. */
export function realFleet(strat: string, dur: number, file: RealFleetFile = REAL_FLEET): RealFleet | null {
  const ms = file.months, mod = file.model[`${strat}_${dur}h`];
  if (!ms.length || !mod || ms.some((m) => !Number.isFinite(file.fleet[m]) || !Number.isFinite(mod[m]))) return null;
  const f = ms.reduce((a, m) => a + file.fleet[m], 0) / 1000, m = ms.reduce((a, k) => a + mod[k], 0) / 1000;
  return { months: ms, when: whenWords(ms), model: m, fleet: f, less: f <= m / 2 ? "far less" : f < m ? "less" : null, table: file.fleet_table };
}
