// Chain 1010 (LIB-10): what stands under California's year after year chart of the energy mix.
//
// The view draws one calendar month across the years, and California's years do not all come from one source. To the
// last early day of data/caiso_solar_clock.json (warehouse/derived/caiso_solar_clock.py, measured day by day on EIA's
// solar against CAISO's own supply) EIA's value for an hour fits what CAISO shows some tens of minutes later, so the
// day's solar stands early. The months the page's own file marks as CAISO's own (its `side`) are not EIA's at all.
// Nothing is computed here and no day, minute or month is typed: this reads the two files and words them.
import clockJson from "@/data/caiso_solar_clock.json";

export type ClockSide = { first_day: string; last_day: string; days: number; days_early: number; median_minutes: number; commonest_minutes: [number, number][] };
export type ClockFile = {
  built: string; rule: { early_from_minutes: number };
  early: ClockSide & { reading_minutes_after_hour: number };
  early_days_after: { day: string; minutes: number }[];
  other_days_within: { day: string; minutes: number }[];
  then: ClockSide | null;
};
export const CAISO_SOLAR_CLOCK = clockJson as unknown as ClockFile;

const at = (d: string) => new Date(`${d.length === 7 ? `${d}-01` : d}T12:00:00Z`);
const day = (d: string) => at(d).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
const month = (m: string) => at(m).toLocaleDateString("en-GB", { month: "long", year: "numeric", timeZone: "UTC" });
const SMALL = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"];
const count = (n: number) => (Number.isInteger(n) && n >= 0 && n <= 10 ? SMALL[n] : n.toLocaleString("en-US"));
const list = (xs: string[]) => (xs.length <= 1 ? xs.join("") : `${xs.slice(0, -1).join(", ")} and ${xs[xs.length - 1]}`);

/** The months of a grid's file that come from CAISO's own data, in words: a whole year the file holds by its number,
 *  any other run by its first and last month. Null when the file has none. */
export function ownMonthsWords(months: Record<string, { side?: string }>): string | null {
  const held = Object.keys(months).filter((m) => /^\d{4}-\d{2}$/.test(m)).sort();
  const runs: [string, string][] = [];
  let open: [string, string] | null = null;
  for (const m of held) {
    if (months[m].side === "caiso") {
      if (open) open[1] = m;
      else { open = [m, m]; runs.push(open); }
    } else open = null;
  }
  if (!runs.length) return null;
  const ofYear = (y: string) => held.filter((m) => m.startsWith(y));
  const names = runs.map(([a, b]) => {
    const y = a.slice(0, 4);
    const ys = ofYear(y);
    if (b.slice(0, 4) === y && ys[0] === a && ys[ys.length - 1] === b) return y;
    return a === b ? month(a) : `${month(a)} to ${month(b)}`;
  });
  return `${list(names)} ${names.length === 1 && runs[0][0] === runs[0][1] ? "is" : "are"} CAISO's own data.`;
}

/** The sentence under California's year after year chart and what its hover says, or null when there is nothing to say.
 *  `months` is the page's own file of California's months. */
export function caisoYearsWords(months: Record<string, { side?: string }>, f: ClockFile = CAISO_SOLAR_CLOCK): { words: string; why: string; lastDay: string } | null {
  const own = ownMonthsWords(months);
  const e = f.early;
  const held = Object.keys(months).filter((m) => /^\d{4}-\d{2}$/.test(m)).sort();
  const early = e.median_minutes >= f.rule.early_from_minutes && e.reading_minutes_after_hour > 0 && held.some((m) => m <= e.last_day.slice(0, 7) && months[m].side === "eia930");
  if (!early && !own) return null;
  const first = early
    ? `To ${day(e.last_day)} California's generation is EIA's reading taken about ${count(e.reading_minutes_after_hour)} minutes after each hour, so its solar stands about ${count(e.median_minutes)} minutes early.`
    : "";
  const strays = f.early_days_after.length ? ` ${list(f.early_days_after.map((s) => day(s.day)))} ${f.early_days_after.length === 1 ? "stands" : "stand"} early too.` : "";
  const then = f.then ? ` From ${day(f.then.first_day)} to ${day(f.then.last_day)} the median day stands ${count(f.then.median_minutes)} minutes early.` : "";
  const why = early
    ? `Measured on solar, each Pacific day from ${day(e.first_day)}: the minutes by which CAISO's own hourly supply has to be moved to stand closest to EIA's value. ` +
      `${e.days_early.toLocaleString("en-US")} of ${e.days.toLocaleString("en-US")} days to ${day(e.last_day)} stand early, ${e.commonest_minutes[0][1].toLocaleString("en-US")} of them by ${e.commonest_minutes[0][0]} minutes.` +
      `${strays}${then} What EIA's hour holds is centred half an hour after that: ${count(e.reading_minutes_after_hour)} minutes after the hour EIA stamps has ended.`
    : "The months the page's file marks as CAISO's own supply by fuel.";
  return { words: [first, own ?? ""].filter(Boolean).join(" "), why, lastDay: early ? e.last_day : "" };
}
