// Energy Research Warehouse (ERW) site, chain 805 (session 14505): the hunt's drafts read again, beside each draft at
// /internal/findings. The audit of 26 November 2026 (docs/reviews/analysis-model-audit-2026-11-26.md) found that the
// hunt's five tests let through drafts a reader would take wrongly: a step read as a change between two years, a mean
// of clock hours, hours chosen by net load, a held grid. Fewer than eight years is a note and not a flag (the ruling
// decided on 29 November 2026: no floor of eight years). warehouse/analysis/findings/deep/
// review.py runs those findings as checks over every draft's own yearly file and writes data/findings_review.json,
// read here at build. A flag names what to look at before the sentence is used; it does not say the figure is wrong,
// and a draft with no flag is not approved: only the owner approves. Server code only, the internal view only.
import "server-only";
import file from "@/data/findings_review.json";

export type ReviewRow = {
  flags: string[]; notes: string[]; years: number | null; first_year: number | null; last_year: number | null;
  shape: string | null; break_year: string | null; p_trend: number | null; spike_years: string; order: number;
};
export type ReviewFile = {
  made: string; made_by: string; audit: string; rulings: string; doc: string; flags: Record<string, string>; notes: Record<string, string>;
  counts: { drafts: number; forty_no_flag: number; rest_no_flag: number; listed: number };
  list: string[]; drafts: Record<string, ReviewRow>;
};

export const REVIEW = file as unknown as ReviewFile;

/** The checks' row for a draft, or null for a draft the findings hunt over the whole warehouse did not write. */
export const reviewOf = (id: string): ReviewRow | null => REVIEW.drafts[id] ?? null;

/** The line's words: what the checks found, in one sentence, with each flag in the checks' own words. */
export function reviewWords(row: ReviewRow): string {
  if (row.flags.length === 0) {
    return row.order > 0 ? `no flag; number ${row.order} of ${REVIEW.counts.listed} on the reading list` : "no flag";
  }
  const words = row.flags.map((k) => REVIEW.flags[k] ?? k);
  return `${row.flags.length} ${row.flags.length === 1 ? "flag" : "flags"}: ${words.join("; ")}`;
}

/** The notes beside a draft, in the checks' own words: never a flag, and no reason to leave a draft off the list. */
export function reviewNotes(row: ReviewRow): string {
  return (row.notes ?? []).map((k) => REVIEW.notes[k] ?? k).join("; ");
}

/** What the checks measured, for the hover: the years, the shape by the engine's own rule, the straight line's p. */
export function reviewMeasures(row: ReviewRow): string {
  if (row.years === null) return "The draft's yearly file does not hold the claim's first and last year, so nothing was measured.";
  const shape = row.shape === "step" ? `a step at ${row.break_year}` : row.shape === "trend" ? "a trend" : "too few years to say";
  const p = row.p_trend === null ? "not computed" : row.p_trend < 0.0001 ? "under 0.0001" : String(row.p_trend);
  const spike = row.spike_years ? ` A year that leaves and comes back: ${row.spike_years.split(";").join(", ")}.` : "";
  return `${row.years} full years, ${row.first_year} to ${row.last_year}. By the engine's own rule: ${shape}. A straight line through the years: p ${p}.${spike}`;
}
