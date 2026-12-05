// Energy Research Warehouse (ERW) site, chain 805 (sessions 12401 and 12404): who may open Thesis Builder, and how many
// runs a reviewer may start.
//
// Two kinds of reader: the internal view (the cookie /internal/unlock sets, as before), and a reviewer let in by the
// reviewer link of chain 800 (site/lib/reviewer.ts: a valid reviewer cookie, only while REVIEWER_LINKS is on and before
// the link's expiry). A reviewer's runs are counted twice over: by day through lib/reviewercap.ts (site_rate_admit, 2 a
// token a day, chain 800), and over the whole review by the database once migration 041 is applied (thesis_submit_by,
// runCap() runs a label, failed runs not counted: Samuel's "2 runs a token" of 4 December 2026).
//
// The internal view may also look at the page as a reviewer sees it, with ?as=reviewer in the address, so that the
// reviewer's page can be checked on a local build while the link is switched off. That preview starts no run.
import "server-only";
import { COOKIE } from "@/lib/release";
import { REVIEWER_COOKIE, THESIS_RUNS_PER_TOKEN, reviewerOf } from "@/lib/reviewer";
import { NOT_SHOWN } from "./niche";
import { internalOk } from "./server";

/** A reviewer's runs over the review, when the environment names no other number (chain 800, part B6). */
export const RUN_CAP_DEFAULT = THESIS_RUNS_PER_TOKEN;

type Jar = { get(name: string): { value: string } | undefined };

/** The label of the reviewer whose cookie this is ("reviewer-1" to "reviewer-8"), or null. */
export async function reviewerLabel(jar: Jar): Promise<string | null> {
  return reviewerOf(jar.get(REVIEWER_COOKIE)?.value, process.env, new Date());
}

/** How many runs one reviewer may start over the whole review (counted by migration 041 once it is applied). */
export function runCap(): number {
  const v = Number(process.env.REVIEWER_THESIS_RUNS);
  return Number.isInteger(v) && v >= 0 && v <= 20 ? v : RUN_CAP_DEFAULT;
}

export type Viewer =
  | { kind: "internal"; preview: false }
  | { kind: "reviewer"; label: string; preview: boolean };

/** Who reads the page: the internal view, a reviewer, or nobody (null: the page answers not found). */
export async function viewerOf(jar: Jar, as?: string | null, internal?: boolean): Promise<Viewer | null> {
  // internal: the internal view's answer when the caller has read it already (the routes read it themselves, first)
  if (internal ?? (await internalOk(jar.get(COOKIE)?.value))) {
    return as === "reviewer" ? { kind: "reviewer", label: "preview", preview: true } : { kind: "internal", preview: false };
  }
  const label = await reviewerLabel(jar);
  return label ? { kind: "reviewer", label, preview: false } : null;
}

/** The first day of the review: a reviewer's own runs are started on or after it. */
export const REVIEW_START = "2026-12-04T00:00:00Z";
// session 13505 (first-visit FT4): the pattern lives in lib/thesis/niche.ts, read by the form and the route as well

/** May this reviewer read this run? The showcase's runs, and the runs the reviewer started: by the label the database
 *  holds (migration 041; `by` is that label or null), or, while 041 is not applied (`by` undefined), any run started since
 *  the review began that holds no provider's figures and names no battery niche. Its address is the only way to it. */
export function reviewerMayRead(viewer: Viewer, run: { run_id: string; niche?: unknown; requested_at?: unknown; pitchbook?: unknown }, showcase: boolean, by: string | null | undefined): boolean {
  if (viewer.kind !== "reviewer") return true;
  if (showcase) return true;
  if (viewer.preview) return false;
  if (by !== undefined) return by === viewer.label;
  const at = typeof run.requested_at === "string" ? run.requested_at : "";
  return at >= REVIEW_START && !run.pitchbook && !NOT_SHOWN.test(String(run.niche ?? ""));
}
