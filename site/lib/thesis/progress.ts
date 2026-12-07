// Energy Research Warehouse (ERW) site, chain 805 (session 12404): Thesis Builder (/thesis), the stages of a run as the
// page shows them, and the state a reader is told. Pure functions, no I/O (site/scripts/test-thesis-progress.mjs).
//
// The stages are the run's own (warehouse/thesis/run.py, MARKET_STAGES), in the order the report reads them: scope,
// trends, capital, policy, risks, incumbents, timing. While a run is running the runner writes the stage it has reached
// into the row's note ("stage: market research"); the page names it. A run that never finishes is not shown as running
// for ever: its job is stopped at 40 minutes (.github/workflows/thesis.yml), so a run still "running" after STALE_MIN
// minutes, or still queued after QUEUE_MIN, is told as stopped, with what the reader can do.

/** The stages of a report, as the strip "What a report covers" shows them: what each holds and, where it differs from
 *  the page's lead ("from cited sources"), the kind of source it reads. Session 13505 (the first-visit read of
 *  5 December, FT2, FT3, FT10 to FT12): a run from the page holds no warehouse series and no policy table (its job
 *  restores no table), so Trends reads "EIA data" and Policy "Web sources"; the four "Web sources, cited" were cut.
 *  Session 14502 (Samuel's rulings of 6 December 2026): Run is off for a reviewer, so the table describes the reports
 *  the page shows, each written on the ERW's own machine with the warehouse's tables: Trends reads "ERW tables and EIA
 *  data" and Policy "The ERW's policy monitor" (the internal view's Run box still says what a run from the page reads).
 *  The tab "Incumbents" is "Companies" (its id stays, so every address opens the tab it did), and the lines say what a
 *  report written from 6 December holds: up to five trends, every one drawn; each company's status and latest round;
 *  the open questions under the risks; what changed in the last twelve months. */
export const STAGES = [
  { id: "scope", label: "Scope", line: "What the niche is, what is in and out, its terms.", reads: "" },
  { id: "trends", label: "Trends", line: "Up to five trends, each with a number and a chart of a published series.", reads: "ERW tables and EIA data" },
  { id: "capital", label: "Capital", line: "Where money goes: programs, grants, loans, announced rounds.", reads: "Public sources, cited" },
  { id: "policy", label: "Policy", line: "The policy actions that bear on the niche.", reads: "The ERW's policy monitor" },
  { id: "risks", label: "Risks", line: "What could go wrong for the market, and the open questions.", reads: "" },
  { id: "incumbents", label: "Companies", line: "The companies the sources name: public or private, their role, the latest round a source gives.", reads: "" },
  { id: "timing", label: "Timing", line: "Still in pilots or deploying at scale, and what changed in the last twelve months.", reads: "" },
] as const;

/** Session 14502: how a run works, in the order the runner does it (warehouse/thesis/run.py execute_market and
 *  MARKET_STAGES: the research, the scope and the trends, then capital, the companies and the risks, the series, the
 *  policy actions, the check of every number, the stored report; the niche is checked first, by the form and the route,
 *  lib/thesis/niche.ts). Drawn open on the page as numbered steps (components/thesis/HowItWorks.tsx RunSteps), so a
 *  reader who starts no run still sees what a run does. A short name and one line each; no step is a promise of a run. */
export const RUN_STEPS = [
  { id: "niche", label: "The niche is checked", line: "One product for one customer. A sector or a market topic is refused." },
  { id: "research", label: "The web is researched", line: "Cited sources only. Report mills and licensed databases are never read." },
  { id: "scope", label: "Scope and trends are written", line: "What the niche is, and the trends its sources state." },
  { id: "money", label: "Capital, companies and risks are written", line: "From the cited sources. No company is searched for or ranked." },
  { id: "series", label: "Each trend is matched to a series", line: "From the ERW's tables or the EIA. A trend is drawn only when a real series measures it." },
  { id: "policy", label: "Policy actions are picked", line: "From the ERW's policy monitor, those that bear on the niche." },
  { id: "check", label: "Every number is checked", line: "Against its cited source. A number no source holds is not shown." },
  { id: "open", label: "The report is stored and opened", line: "Tab by tab, every claim beside its source." },
] as const;

/** The runner's stage names (run.py MARKET_STAGES and the queue) and the strip's stage each one is working on. */
const RUNNER: Record<string, { at: number; words: string }> = {
  "market research": { at: 0, words: "Reading the sources" },
  // session 14502: the runner's second research pass (from 6 December 2026), for the companies' status and latest
  // round, the last twelve months and the open questions; the strip's stage it serves is Companies
  "market research companies": { at: 5, words: "Reading the sources on the companies" },
  "market structure": { at: 1, words: "Writing the scope and the trends" },
  "market structure rest": { at: 2, words: "Writing capital, companies and risks" },
  "series pick": { at: 1, words: "Drawing the trends' series" },
  "market write": { at: 1, words: "Writing each trend's fact" },
  "policy pick": { at: 3, words: "Reading the policy monitor" },
};

/** Minutes from Run to report, as measured on 4 December 2026: about 1.5 queued while the job starts, 2 to 3 running. */
export const EXPECT_MIN = { low: 3, high: 5 } as const;
/** A run queued this long has not been picked up; a run running this long was stopped with its job (40 minutes). */
export const QUEUE_MIN = 30;
export const STALE_MIN = 45;

export type Told =
  | { kind: "queued"; minutes: number }
  | { kind: "running"; minutes: number; stage: number | null; words: string }
  | { kind: "done" }
  | { kind: "failed"; note: string }
  | { kind: "stopped"; note: string };

const minutesSince = (iso: string | null | undefined, now: number): number => {
  const t = iso ? Date.parse(iso) : NaN;
  return Number.isFinite(t) ? Math.max(0, (now - t) / 60000) : 0;
};

/** What the reader is told of a run, from its status, its note and its times. */
export function tell(run: { status?: unknown; note?: unknown; requested_at?: unknown; started_at?: unknown }, now: number): Told {
  const status = typeof run.status === "string" ? run.status : "";
  const note = typeof run.note === "string" ? run.note : "";
  const requested = typeof run.requested_at === "string" ? run.requested_at : null;
  const started = typeof run.started_at === "string" ? run.started_at : null;
  if (status === "done") return { kind: "done" };
  if (status === "failed") return { kind: "failed", note: note || FAILED_WORDS };
  if (status === "queued") {
    const m = minutesSince(requested, now);
    if (m >= QUEUE_MIN) return { kind: "stopped", note: NOT_STARTED_WORDS };
    return { kind: "queued", minutes: m };
  }
  if (status === "running") {
    const m = minutesSince(started ?? requested, now);
    if (m >= STALE_MIN) return { kind: "stopped", note: STOPPED_WORDS };
    const name = note.startsWith("stage: ") ? note.slice(7) : "";
    const r = RUNNER[name];
    return { kind: "running", minutes: m, stage: r ? r.at : null, words: r ? r.words : "Running" };
  }
  return { kind: "failed", note: FAILED_WORDS };
}

export const FAILED_WORDS = "The run failed before it finished. Nothing partial is shown.";
// session 13505 (first-visit FT15): no process words ("the job", "picked up"), and no "Nothing was spent", which is not
// true of a reviewer's run (the day's cap counts it before it is queued)
export const NOT_STARTED_WORDS = "The run did not start. Start it again.";
export const STOPPED_WORDS = "The run stopped before the report was written. Start it again.";

/** "about 3 minutes" for a minute count, never "0 minutes". */
export function minutesWords(m: number): string {
  const n = Math.max(1, Math.round(m));
  return `${n} minute${n === 1 ? "" : "s"}`;
}
