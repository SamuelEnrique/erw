// Energy Research Warehouse (ERW) site, chain 1010, item TEA-25: which of the chart-maker's two sources a day's chart
// of the Digest came from, and the words the home page and /research print under it. The chart-maker
// (warehouse/analysis/findings/daily_chart.py) takes the scanner's strongest new flag of the day or, when the scanner
// has none, the largest change on the watch list; its record says which in "source", which the bundle carries as
// "from" (site/scripts/build-content.mjs). No import and no file read: plain node loads this file.

/** The words under a chart of a watch-list day. */
export const WATCH_WORDS = "the scanner had no new flag, so this is the largest change on a fixed watch list";
/** The words under a chart of a scanner day, as the pages had them. */
export const SCANNER_WORDS = "the scanner's strongest flag of the day";

/** "watch" or "scanner" as the record names it; "" for no record, or a bundle built before the field was carried. */
export function chartFrom(c: { from?: string } | null | undefined): "watch" | "scanner" | "" {
  return c?.from === "watch" ? "watch" : c?.from === "scanner" ? "scanner" : "";
}

/** The words for a record: the watch list's on a watch day, else the scanner's (what the pages said of every day). */
export function drawnFrom(c: { from?: string } | null | undefined): string {
  return chartFrom(c) === "watch" ? WATCH_WORDS : SCANNER_WORDS;
}
