// Energy Research Warehouse (ERW) site: the published on-peak block on a hub's page (app/prices/[entity]/page.tsx; ranked
// entry 98, decided by chain 795 on 29 November 2026; docs/methods/power_prices.md, "On-peak and off-peak"). No rule is
// written here: the hours, each grid's days and the holidays are the price board's own (warehouse/derived/price_board.py,
// PEAK_HOURS, PEAK_DAYS and nerc_holidays), which its --peak-calendar writes to data/peak_calendar.json, and
// tests/test_c795_prices_peak.py holds the file equal to the code and this split equal to its is_peak.
import type { SeriesRow } from "./data";
import calendar from "@/data/peak_calendar.json";

type Calendar = { first_year: number; last_year: number; peak_hours: number[]; grids: Record<string, { tz: string; peak_days: number[] }>; holidays: string[] };
export const PEAK_CALENDAR = calendar as Calendar;
const HOLIDAYS = new Set(PEAK_CALENDAR.holidays);
const WEEKDAY: Record<string, number> = { Mon: 0, Tue: 1, Wed: 2, Thu: 3, Fri: 4, Sat: 5, Sun: 6 };   // Monday 0, as Python counts

/** A hub's rows split by the start of each interval in the grid's own clock: on-peak (hours ending 7 to 22 on the grid's
 *  peak days, a holiday never one) and off-peak, every other. Null for a grid the calendar does not name, or a row dated
 *  outside its years. Every row is in exactly one of the two. */
export function splitPeak(rows: SeriesRow[], grid: string): { on: SeriesRow[]; off: SeriesRow[] } | null {
  const g = PEAK_CALENDAR.grids[grid];
  if (!g) return null;
  const fmt = new Intl.DateTimeFormat("en-US", { timeZone: g.tz, weekday: "short", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", hourCycle: "h23" });
  const hours = new Set(PEAK_CALENDAR.peak_hours), days = new Set(g.peak_days);
  const on: SeriesRow[] = [], off: SeriesRow[] = [];
  for (const r of rows) {
    const p = Object.fromEntries(fmt.formatToParts(new Date(r.ts_utc)).map((x) => [x.type, x.value]));
    const y = Number(p.year);
    if (y < PEAK_CALENDAR.first_year || y > PEAK_CALENDAR.last_year) return null;
    const peak = days.has(WEEKDAY[p.weekday]) && hours.has(Number(p.hour)) && !HOLIDAYS.has(`${p.year}-${p.month}-${p.day}`);
    (peak ? on : off).push(r);
  }
  return { on, off };
}

/** The block in words, for a hover: "Monday to Friday", or "Monday to Saturday" where the calendar says so. */
export function blockWords(grid: string, part: "on-peak" | "off-peak"): string {
  const sat = (PEAK_CALENDAR.grids[grid]?.peak_days ?? []).includes(5);
  const days = sat ? "Monday to Saturday" : "Monday to Friday";
  return part === "on-peak"
    ? `Hours ending 7 to 22 local (06:00 to 22:00), ${days}, NERC's six holidays left out, as the price board counts them. Over the intervals held.`
    : `Every other hour: the nights, ${sat ? "Sundays" : "Saturdays and Sundays"} and NERC's six holidays (New Year's Day, Memorial Day, Independence Day, Labor Day, Thanksgiving and Christmas; one on a Sunday moves to the Monday). Over the intervals held.`;
}
