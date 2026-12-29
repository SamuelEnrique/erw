// Energy Research Warehouse (ERW) site, chain 1010 (TEA-01): which days a problem set's "latest days" are.
//
// Three questions of /learn/problems compared one day with one day (the batteries' discharge in ERCOT and in CAISO on
// "the latest day both are held", its share of ERCOT's demand on one day) or added seven. One day of batteries is an
// odd day as often as not, so they now add the thirty latest days and name the first and the last. The choice of days
// is made here, once, so that the page, scripts/check-values.mjs and the replication can make the same one.
//
// Each figure the page prints is a sum over one unbroken range of time (check key series_sum|...|<from>|<to>|<entity>),
// which the check adds again from the live set. So the days are chosen as a range in which the sum over the range is
// the sum over the days named: see each function. Pure: no request, no import.

export const THIRTY = 30;
const DAY = 86_400_000;
const before = (d: string) => new Date(Date.parse(`${d}T00:00:00Z`) - DAY).toISOString().slice(0, 10);

/** "thirty" for 30 and "seven" for 7, else the figure: how many days the question says it adds. */
export const dayCount = (n: number) => (n === 30 ? "thirty" : n === 7 ? "seven" : String(n));

/** The latest n days one series holds, oldest first (fewer when it holds fewer). */
export function latestDays(days: Iterable<string>, n = THIRTY): string[] {
  return [...new Set(days)].sort().slice(-n);
}

/** The latest n days both series hold, oldest first. A day inside the range that only one of them holds would enter
 *  that one's sum over the range and not the other's, so the range starts after the newest such day: fewer than n days
 *  then, and the question says how many. */
export function latestCommonDays(a: Iterable<string>, b: Iterable<string>, n = THIRTY): string[] {
  const A = new Set(a), B = new Set(b);
  let take = [...A].filter((d) => B.has(d)).sort().slice(-n);
  if (!take.length) return [];
  const first = take[0], last = take[take.length - 1];
  const oneSided = [...new Set([...A, ...B])].filter((d) => d >= first && d <= last && !(A.has(d) && B.has(d))).sort();
  if (oneSided.length) take = take.filter((d) => d > oneSided[oneSided.length - 1]);
  return take;
}

/** The latest run of up to n calendar days in a row, every one of them in `ok`, ending at the newest day of `ok`,
 *  oldest first. For a sum of hours over the run: a day missing in the middle would leave hours out of it. */
export function latestRun(ok: Iterable<string>, n = THIRTY): string[] {
  const S = new Set(ok), sorted = [...S].sort();
  if (!sorted.length) return [];
  const out = [sorted[sorted.length - 1]];
  while (out.length < n && S.has(before(out[0]))) out.unshift(before(out[0]));
  return out;
}
