// Energy Research Warehouse (ERW) site, chain 805, session 13519 (the laptop's audit of main, 5 December 2026, row LB43;
// Samuel's ruling of 4 December 2026, "batteries are out"). POST /api/ask closed its battery, storage and shoulder tables
// to a reviewer's request only: the same request sent without the reviewer's cookie was a visitor's, read them, and was
// not counted in the reviewer's 20 a day. Two rules now:
//   1. While /ask is in review (lib/release.ts), the route answers 404 with an empty body to a request that holds neither
//      the internal view's cookie, a live reviewer's cookie, nor the evaluation's token (as /api/play does, lib/playgate.ts).
//      No live page asks it (/demos and its three pages hold no chat).
//   2. Every request that is not the internal view's reads with the tables closed (CLOSED_TO_REVIEWER), a reviewer's and
//      a visitor's alike. An evaluation counts as the internal view's, as it did, unless it carries a reviewer's cookie:
//      then it is a reviewer's, so that an evaluation of a reviewer's view meets the closure.
import "server-only";
import { NextResponse } from "next/server";
import { statusOf } from "@/lib/release";
import { internalCookieOf } from "@/lib/playgate";
import { internalOk } from "@/lib/thesis/server";
import { cookieFromHeader, reviewerOf } from "@/lib/reviewer";

/** The page the route serves. */
export const ASK_PAGE = "/ask";

export type AskAccess = { internal: boolean; reviewer: boolean };

/** Who sends the request: the internal view (its cookie) and a live reviewer (its cookie). */
export async function askAccess(req: Request, env: Record<string, string | undefined> = process.env, now = new Date()): Promise<AskAccess> {
  const header = req.headers.get("cookie");
  const internal = await internalOk(internalCookieOf(header));
  const reviewer = (await reviewerOf(cookieFromHeader(header), env, now)) !== null;
  return { internal, reviewer };
}

/** A 404 with an empty body while /ask is in review and the request is neither the internal view's, a reviewer's nor an
 * evaluation's; null otherwise. */
export function askClosed(access: AskAccess, evaluation: boolean): NextResponse | null {
  if (statusOf(ASK_PAGE) === "live" || access.internal || access.reviewer || evaluation) return null;
  return new NextResponse(null, { status: 404, headers: { "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } });
}

/** Rule 2: does this request read with the tables closed? Every request but the internal view's, and an evaluation's
 * that carries no reviewer's cookie. */
export function askReadsClosed(access: AskAccess, evaluation: boolean): boolean {
  if (access.internal) return false;
  if (evaluation) return access.reviewer;
  return true;
}
