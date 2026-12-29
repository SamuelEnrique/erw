// Energy Research Warehouse (ERW) site, chain 1010, item TEA-23: the stops of the tour a visitor is shown, as a plain
// function with no code import, so plain node and a test load it. site/lib/tour.ts stays the whole written path
// (site/scripts/check-tour.mjs reads it); the tour's three files read the path through here (./stops.ts).
//   1. A stop whose page is shut is on no page of the tour: `open` is asked for the stop's page, without its query.
//   2. While the newsletters are paused, the Digest's stop says what a visitor finds there: an archive, and since when,
//      the day being that of the newest Digest held (handed in, not typed here).
import type { Stop } from "@/lib/tour";

const dayWords = (iso: string) => new Date(`${iso}T00:00:00Z`).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });

/** The Digest's stop while no Digest is written: the same page, title and headings, with words that promise no issue of today. */
function pausedDigest(s: Stop, newest: string): Stop {
  return {
    ...s,
    line: `The weekday brief, an archive, paused since ${dayWords(newest)}: each day's energy news, scored and ranked, with that day's numbers from the warehouse and a chart.`,
    look: "Open the newest issue the page names, or the newest under \"Archive\", and read its opening number, then its numbers.",
  };
}

/** The stops shown, in the path's order: those whose page `open` says is open; the Digest's as an archive while `paused`
 *  and a newest Digest is held. */
export function shownOf(stops: Stop[], open: (href: string) => boolean, paused: boolean, newest: string | undefined): Stop[] {
  return stops
    .filter((s) => open(s.href.split(/[?#]/)[0]))
    .map((s) => (paused && newest && s.href === "/digest" ? pausedDigest(s, newest) : s));
}

/** The length of the stops shown: their seconds, rounded to the nearest minute. */
export const minutesOf = (stops: Stop[]): number => Math.round(stops.reduce((a, s) => a + s.seconds, 0) / 60);
