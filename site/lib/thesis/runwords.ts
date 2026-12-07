// Session 13070 (chain 800, laptop audit LA5, 5 December 2026): the words of a reviewer's Thesis cap, one function read
// by /start (lib/start.ts) and by the Run box on /thesis (components/thesis/RunForm.tsx), so the two pages say the same
// thing. What the server counts (app/api/thesis/run/route.ts):
//   - by day: every run a link starts in a UTC day, a failed one included (lib/reviewercap.ts: site_rate_admit over a
//     window of 86,400 seconds, cut at midnight UTC; THESIS_RUNS_PER_TOKEN of lib/reviewer.ts);
//   - over the review, only once migration 041 is applied (Samuel's question 4 on docs/reviews/scv-2026-12-04.md): the
//     runs a label started that did not fail (thesis_used_by), up to runCap() of lib/thesis/access.ts, which is the same
//     constant unless the server's REVIEWER_THESIS_RUNS names another.
// No import: the Run box is drawn in the browser, and every number is passed in. The Run box knows which count holds
// (its page reads thesis_used_by for the viewer); /start, cached for an hour and read by anyone, passes the count in
// force under the ruling of question 4 (its default: 041 not applied, the day's cap alone), named in lib/start.ts.

/** The cap as a phrase after "starts": "up to 2 runs a day" while only the day's count holds (`cap` null: migration 041
 *  not applied, or its count not read); once the count over the review holds, "up to 2 runs in all, a failed run not
 *  counted", with ", and at most N a day" when the day's count is the smaller. */
export function thesisRuns(perDay: number, cap: number | null): string {
  if (cap === null) return `up to ${perDay} runs a day`;
  return `up to ${cap} runs in all, a failed run not counted${cap > perDay ? `, and at most ${perDay} a day` : ""}`;
}

/** Session 14000 (look B, the mockup "Thesis"): the Run box's line folds under "Runs from this link", and the fold's
 *  summary states the count in short, the same counts as runBoxLine: "up to 2 a day", "1 of 2 left", "none left". */
export function runBoxValue(r: { preview: boolean; cap: number; perDay: number; left: number | null }): string {
  if (r.preview) return "none from a preview";
  if (r.left === null) return `up to ${r.perDay} a day`;
  if (r.left === 0) return "none left";
  return `${r.left} of ${r.cap} left${r.cap > r.perDay ? `, at most ${r.perDay} a day` : ""}`;
}

/** The Run box's line for a reviewer, before the minutes a run takes: the same counts as thesisRuns, said of this link. */
export function runBoxLine(r: { preview: boolean; cap: number; perDay: number; left: number | null }): string {
  if (r.preview) return "Preview: this box starts no run.";
  if (r.left === null) return `This link starts ${thesisRuns(r.perDay, null)}.`;
  if (r.left === 0) return `This link has started its ${r.cap} runs.`;
  return `${r.left} of ${r.cap} runs left with this link${r.cap > r.perDay ? `, at most ${r.perDay} a day` : ""}.`;
}

/** Session 14502 (chain 805, Samuel's ruling B1 of 6 December 2026): Run is off for a reviewer. A reviewer still sees
 *  the form, its Run button disabled with the line below under it, and the route refuses a reviewer's POST with the same
 *  words (app/api/thesis/run/route.ts, HTTP 403, before anything is read, counted or queued). The internal view runs as
 *  before. Typed as a boolean, not as `true`, so the route's code for a reviewer's run still type-checks as written for
 *  the day the switch is turned; the three functions above are then the Run box's words again (git, session 14000). */
export const REVIEWER_RUNS_OFF = true as boolean;

/** What a reviewer reads under the disabled Run button, and the route's refusal: `reports` is the number of finished
 *  reports the reviewer's page lists (lib/thesis/showcase.ts showcaseFor(true)). Session 14504 (the ruling's own words,
 *  B1: "one plain line says live runs are off for this preview because each run calls a paid model, and that the
 *  reports beside it were written by this tool"): the line gives the reason, and names the reports only when the page
 *  lists one. Until then it read "Runs are switched off during the review.", which gave no reason. */
export function runsOffWords(reports: number): string {
  const off = "Live runs are off for this preview: each run calls a paid model.";
  if (reports <= 0) return off;
  return `${off} ${reports === 1 ? "The report on this page was" : "The reports on this page were"} written by this tool.`;
}
