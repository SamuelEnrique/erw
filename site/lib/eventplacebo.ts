// Chain 1010 (ECO-03): what the event study's 95 percent interval is worth, measured on ordinary days.
//
// The interval comes from a regression that treats each day as an independent draw (lib/eventstudy.ts, HC1 standard
// errors). data/event_study_placebo.json holds the test of it: the same estimator run on ordinary stretches of days,
// where no event is, in the eight series the event pages estimate on, and how often the interval excluded zero
// (warehouse/derived/event_study_placebo.py, from EIA-930's daily demand; docs/methods/event_study.md). An interval
// that was what it says would exclude zero in about 5 of 100 such stretches. The words below are worked out from the
// file: no share is typed here.
import placebo from "@/data/event_study_placebo.json";

type Count = { stretches: number; excludes_zero: number; share_pct: number; apart: { stretches: number; excludes_zero: number; share_pct: number; days: number; days_exclude_zero: number; days_share_pct: number } };
export type Placebo = { lengths: number[]; expected_share_pct: number; grids: Record<string, string>; by_length: Record<string, { all: Count; grids: Record<string, { first_start: string | null; last_start: string | null }> }> };

const FILE = placebo as unknown as Placebo;
const and = (v: (string | number)[]) => (v.length < 2 ? v.join("") : `${v.slice(0, -1).join(", ")} and ${v[v.length - 1]}`);
const one = (v: number) => v.toFixed(1);
const day = (d: string) => new Date(`${d}T12:00:00Z`).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });

/** The sentence that stands where the page said "The interval excludes zero", and its hover. `kind` is "half" when the
 *  interval excluded zero in more than half of the ordinary stretches of every length tested, "shares" otherwise. */
export function intervalVerdict(f: Placebo = FILE): { kind: "half" | "shares"; words: string; why: string } {
  const all = f.lengths.map((n) => f.by_length[String(n)].all);
  const lead = "This interval treats days as independent.";
  const tested = `Tested on ordinary stretches of ${and(f.lengths)} days it excludes zero`;
  const half = all.every((a) => a.share_pct > 50);
  const words = half
    ? `${lead} ${tested} more than half the time, so it is not evidence that the event moved demand.`
    : `${lead} ${tested} ${and(all.map((a) => one(a.share_pct)))} percent of the time; ${f.expected_share_pct} percent is expected of an interval that is what it says.`;
  const starts = Object.values(f.by_length).flatMap((b) => Object.values(b.grids)).flatMap((g) => [g.first_start, g.last_start]).filter((d): d is string => !!d).sort();
  const why = `${f.lengths.map((n, i) => `Of ${all[i].stretches.toLocaleString("en-US")} ordinary stretches of ${n} days, ${one(all[i].share_pct)} percent excluded zero`).join("; ")}. `
    + `An interval that was what it says would exclude zero in about ${f.expected_share_pct} of 100. `
    + `The stretches: every run of days that touches no event window, in ${Object.keys(f.grids).length} series (the seven grids and the Lower 48), EIA-930 daily demand${starts.length ? `, starting ${day(starts[0])} to ${day(starts[starts.length - 1])}` : ""}; the method note has the test.`;
  return { kind: half ? "half" : "shares", words, why };
}

/** The same test for one day's interval (the dots of the chart): the share of ordinary days whose own interval excluded
 *  zero, lowest and highest over the lengths tested, in whole percent. */
export function dayVerdict(f: Placebo = FILE): { lo: number; hi: number; words: string } {
  const s = f.lengths.map((n) => f.by_length[String(n)].all.apart.days_share_pct);
  const lo = Math.round(Math.min(...s)), hi = Math.round(Math.max(...s));
  const share = lo === hi ? `${lo}` : `${lo} to ${hi}`;
  const words = lo > 2 * f.expected_share_pct
    ? `A day's interval treats days as independent too: on ordinary days it excludes zero ${share} percent of the time, where ${f.expected_share_pct} is expected, so a filled dot alone is not evidence.`
    : `On ordinary days a day's interval excludes zero ${share} percent of the time; ${f.expected_share_pct} is expected.`;
  return { lo, hi, words };
}
