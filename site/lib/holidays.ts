// Chain 800, hostile read G9, Samuel's word of 4 December 2026: the Grid tool compares an hour of demand with the same
// hour a week earlier, and in the walk of 4 December that hour was Thanksgiving Day (SPP's, in Central time, the day
// after), which the page did not say. This names the day an hour falls on, in a given time zone, when it is one of
// NERC's six holidays (the ones the price board leaves out of on-peak, lib/peakblock.ts: New Year's Day, Memorial
// Day, Independence Day, Labor Day, Thanksgiving and Christmas; one on a Sunday moves to the Monday) or the day after
// Thanksgiving, when demand also runs low. The rules are the calendar's; nothing here is a figure.

/** The local date of an instant in a time zone, as [year, month 1 to 12, day]. */
function localDate(ms: number, tz: string): [number, number, number] {
  const parts = new Intl.DateTimeFormat("en-US", { timeZone: tz, year: "numeric", month: "numeric", day: "numeric" }).formatToParts(new Date(ms));
  const n = (t: string) => Number(parts.find((p) => p.type === t)?.value);
  return [n("year"), n("month"), n("day")];
}

/** The day of the week of a calendar date, 0 Sunday to 6 Saturday. */
const weekday = (y: number, m: number, d: number) => new Date(Date.UTC(y, m - 1, d)).getUTCDay();

/** The day of the month of the nth given weekday of a month (n = -1 for the last). */
function nthWeekday(y: number, m: number, wd: number, n: number): number {
  if (n > 0) return 1 + ((wd - weekday(y, m, 1) + 7) % 7) + 7 * (n - 1);
  const last = new Date(Date.UTC(y, m, 0)).getUTCDate();
  return last - ((weekday(y, m, last) - wd + 7) % 7);
}

/** A fixed-date holiday: the date itself, and the Monday after, named as observed, when it falls on a Sunday (NERC's rule). */
const fixed = (name: string, y: number, m: number, d: number): [string, [number, number]][] =>
  (weekday(y, m, d) === 0 ? [[name, [m, d]], [`${name} (observed)`, [m, d + 1]]] : [[name, [m, d]]]);

/** The holiday the hour starting `ts` falls on in time zone `tz`, by name, or null. */
export function holidayOf(ts: string, tz: string): string | null {
  const [y, m, d] = localDate(Date.parse(ts), tz);
  const thanksgiving = nthWeekday(y, 11, 4, 4);
  const days: [string, [number, number]][] = [
    ...fixed("New Year's Day", y, 1, 1),
    ["Memorial Day", [5, nthWeekday(y, 5, 1, -1)]],
    ...fixed("Independence Day", y, 7, 4),
    ["Labor Day", [9, nthWeekday(y, 9, 1, 1)]],
    ["Thanksgiving Day", [11, thanksgiving]],
    ["the day after Thanksgiving", [11, thanksgiving + 1]],
    ...fixed("Christmas Day", y, 12, 25),
  ];
  return days.find(([, [mm, dd]]) => mm === m && dd === d)?.[0] ?? null;
}
