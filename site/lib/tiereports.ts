// Energy Research Warehouse (ERW) site, chain 1010 (the January 4 method fixes), item ECO-12, 29 December 2026.
//
// Both ends of a tie report it to EIA, and the two reports need not agree. The event pages' table of power between
// regions and the network's stories draw one report of each tie (the first side's where held). This file writes the
// sentence that says so with the two reports of the PJM and MISO tie side by side, the largest tie that disagrees:
//
//   "Both ends of a tie report it to EIA. Over these days PJM reported 8,807 MW to MISO and MISO reported 4,643."
//
// No figure is typed: data/tie_two_reports.json holds each side's mean over each event's days, written by
// warehouse/derived/tie_two_reports.py from the yearly tables of hourly interchange (each side's report its own row).
// The days are EIA's own, Eastern time, from midnight of the first to the midnight after the last.
import file from "@/data/tie_two_reports.json";

export type TieReport = {
  first_day: string; last_day: string; start: string; end: string; hours: number; a_hours: number; b_hours: number;
  /** the first side's own report of its flow to the second, mean MW (positive: it sends) */
  a_reports_to_b_mw: number;
  /** the second side's report of the same tie, turned to the same direction, mean MW */
  b_reports_from_a_mw: number;
};
type TieFile = { tie: { a: string; b: string }; clock: string; events: Record<string, TieReport> };

const whole = (v: number) => Math.round(Math.abs(v)).toLocaleString("en-US");

/** The two reports over one event's days, or null when the file does not hold the event. */
export function tieReport(event: string, f: TieFile = file as TieFile): TieReport | null {
  return f.events?.[event] ?? null;
}

export const TIE_BOTH_ENDS_WORDS = "Both ends of a tie report it to EIA.";

/** The sentence, or null when the event is not held. The owner's form when both reports run from the first side to
 *  the second; the same figures the other way round when both run back; and a plain word when the two disagree on the
 *  direction itself. */
export function tieWords(event: string, f: TieFile = file as TieFile): string | null {
  const r = tieReport(event, f);
  if (!r) return null;
  const { a, b } = f.tie, x = r.a_reports_to_b_mw, y = r.b_reports_from_a_mw;
  const said = x >= 0 && y >= 0 ? `${a} reported ${whole(x)} MW to ${b} and ${b} reported ${whole(y)}`
    : x <= 0 && y <= 0 ? `${b} reported ${whole(y)} MW to ${a} and ${a} reported ${whole(x)}`
    : `${a} reported ${whole(x)} MW ${x >= 0 ? "to" : "from"} ${b} and ${b} reported ${whole(y)} MW the other way`;
  return `${TIE_BOTH_ENDS_WORDS} Over these days ${said}.`;
}

/** For a network story's note (itself a hover, so the days are said in the words): a space, the sentence and the days
 *  it is over; empty when the event is not held or the story's days are not the file's. */
export function tieStoryNote(event: string, window: [string, string] | string[], f: TieFile = file as TieFile): string {
  const r = tieReport(event, f), said = tieWords(event, f);
  if (!r || !said || window[0] !== r.first_day || window[1] !== r.last_day) return "";
  return ` ${said} Each is that side's own mean over the Eastern days ${r.first_day} to ${r.last_day}; a tie is drawn here by one report, the first side's where it is held.`;
}

/** The hover: which days, how many hours each side reported, and where the figures come from. */
export function tieWhy(event: string, f: TieFile = file as TieFile): string | null {
  const r = tieReport(event, f);
  if (!r) return null;
  const { a, b } = f.tie;
  return `Each figure is the mean of that side's own hourly report of the tie over the Eastern days ${r.first_day} to ${r.last_day} (${r.hours.toLocaleString("en-US")} hours; ${a} reported ${r.a_hours.toLocaleString("en-US")} of them, ${b} ${r.b_hours.toLocaleString("en-US")}), ${b}'s turned to the same direction. Nothing is netted or made to agree. A table or a map here draws one report of a tie, the first side's where it is held. Source: EIA Form EIA-930, hourly interchange between balancing authorities, as each side filed it.`;
}
