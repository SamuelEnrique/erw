// Energy Research Warehouse (ERW) site, chain 805 (session 12401): who may open Thesis Builder, and how many runs a
// reviewer may start.
//
// Two kinds of reader: the internal view (the cookie /internal/unlock sets, as before), and a reviewer let in by the
// reviewer link that window 1 builds in site/lib/reviewer.ts (chain 800, part B: a run cap per token, default two).
// Until that file lands, the reviewer is read through reviewerLabel() below, which answers null (no reviewer), and the
// cap through runCap(), with the same default. When reviewer.ts lands, these two functions are the only lines to
// change: reviewerLabel() returns the label of the reviewer's token ("reviewer-1" to "reviewer-8") or null, and
// runCap() returns reviewer.ts's cap. Nothing else on the page reads the reviewer link.
//
// The internal view may also look at the page as a reviewer sees it, with ?as=reviewer in the address, so that the
// reviewer's page can be checked on a local build before the link exists. That preview starts no run.
import "server-only";
import { COOKIE } from "@/lib/release";
import { internalOk } from "./server";

/** A reviewer's runs, when reviewer.ts gives no number (chain 800, part B6). */
export const RUN_CAP_DEFAULT = 2;

type Jar = { get(name: string): { value: string } | undefined };

/** The label of the reviewer whose cookie this is, or null. A stand-in until site/lib/reviewer.ts lands. */
export async function reviewerLabel(_jar: Jar): Promise<string | null> {
  return null;
}

/** How many runs one reviewer may start in all. */
export function runCap(): number {
  const v = Number(process.env.REVIEWER_THESIS_RUNS);
  return Number.isInteger(v) && v >= 0 && v <= 20 ? v : RUN_CAP_DEFAULT;
}

export type Viewer =
  | { kind: "internal"; preview: false }
  | { kind: "reviewer"; label: string; preview: boolean };

/** Who reads the page: the internal view, a reviewer, or nobody (null: the page answers not found). */
export async function viewerOf(jar: Jar, as?: string | null): Promise<Viewer | null> {
  if (await internalOk(jar.get(COOKIE)?.value)) {
    return as === "reviewer" ? { kind: "reviewer", label: "preview", preview: true } : { kind: "internal", preview: false };
  }
  const label = await reviewerLabel(jar);
  return label ? { kind: "reviewer", label, preview: false } : null;
}
