// Session 12205 (chain 800, part B 6): the caps a reviewer's link carries, on the server only (lib/reviewer.ts is read by
// the proxy and by the browser, so the database is kept out of it). Thesis: THESIS_RUNS_PER_TOKEN runs a token a day;
// Ask: ASK_QUESTIONS_PER_TOKEN_DAY questions a token a day. Samuel's words were 2 Thesis runs a token, over the review:
// site_rate_admit (migration 028) counts over a window of a day at most and deletes a count a day old, so a count over
// the whole review needs a migration of his (the review page, docs/reviews/scv-2026-12-04.md, asks). Each is counted by the database's
// site_rate_admit (lib/guard.ts limited) in a bucket of its own per label, every browser of the label together, so a
// link passed on or opened on two machines shares one count. A request that is not a reviewer's gets null: its own
// limits stand as they were, and a reviewer's request meets these on top of them, never in their place.
import { limited, type Limited } from "@/lib/guard";
import { ASK_QUESTIONS_PER_TOKEN_DAY, THESIS_RUNS_PER_TOKEN, cookieFromHeader, reviewerOf } from "@/lib/reviewer";

export type Kind = "ask" | "thesis";
/** The window each cap is counted over: a day, the longest site_rate_admit takes. */
export const WINDOW_S: Record<Kind, number> = { ask: 86_400, thesis: 86_400 };
export const LIMIT: Record<Kind, number> = { ask: ASK_QUESTIONS_PER_TOKEN_DAY, thesis: THESIS_RUNS_PER_TOKEN };

/** The bucket of a label's cap, in the shape site_rate_admit takes (^[a-z][a-z0-9_]{2,31}$): reviewer_ask_3. */
export const bucketOf = (kind: Kind, label: string) => `reviewer_${kind}_${label.replace(/^reviewer-/, "")}`;

/** The words a refused reviewer reads. */
export const REFUSED: Record<Kind, string> = {
  ask: `This review link has asked its ${ASK_QUESTIONS_PER_TOKEN_DAY} questions for today; it can ask again tomorrow.`,
  thesis: `This review link has started its ${THESIS_RUNS_PER_TOKEN} Thesis runs for today; it can start more tomorrow.`,
};

/** Counts one use of a reviewer's cap and says whether it is allowed; null when the request is not a reviewer's. */
export async function reviewerCap(req: Request, kind: Kind, env: Record<string, string | undefined> = process.env, now = new Date(),
  count: typeof limited = limited): Promise<(Limited & { label: string }) | null> {
  const label = await reviewerOf(cookieFromHeader(req.headers.get("cookie")), env, now);
  if (!label) return null;
  return { ...(await count(req, bucketOf(kind, label), LIMIT[kind], WINDOW_S[kind], { everybody: true })), label };
}
