// Energy Research Warehouse (ERW) site, chain 800, session 13061 (the laptop's audit of main, 5 December 2026, row LA10;
// Samuel's ruling of 4 December 2026, "batteries are out": no battery file, page, name or figure reaches a reviewer).
// The home battery game's three routes (/api/play/top, /api/play/score, /api/play/finish) answered anyone: /api/ is not
// behind the release gate (lib/release.ts exempt), and the routes tested no cookie, so a typed address read the game's
// leaderboard and its words ("preset: not one the game writes ..."). While the game's page is in review they answer
// 404 with an empty body to any request without the internal view's cookie, as /api/analysis does
// (app/api/analysis/route.ts); the game's own pages, which only the internal view opens, send that cookie. Once
// /play/battery is live again the routes answer everyone, as they did.
import "server-only";
import { NextResponse } from "next/server";
import { COOKIE, statusOf } from "@/lib/release";
import { internalOk } from "@/lib/thesis/server";

/** The page the routes serve. */
export const PLAY_PAGE = "/play/battery";

/** The internal view's cookie read from a request's Cookie header. */
export function internalCookieOf(header: string | null | undefined): string | undefined {
  for (const part of (header ?? "").split(";")) {
    const i = part.indexOf("=");
    if (i > 0 && part.slice(0, i).trim() === COOKIE) return part.slice(i + 1).trim();
  }
  return undefined;
}

/** Chain 800, session 13125 (the laptop's audit row LA84; "batteries are out"): the same gate for another route that
 *  serves one page only. GET /api/entity answered anyone with a whole row of energy_projects (a battery unit of EIA's
 *  list or a battery queue position among them); its one caller is the project map (/map), in review, whose own pages
 *  only the internal view opens. A 404 with an empty body while `page` is in review and the request holds no internal
 *  cookie; null otherwise. */
export async function pageRouteClosed(req: Request, page: string): Promise<NextResponse | null> {
  if (statusOf(page) === "live") return null;
  if (await internalOk(internalCookieOf(req.headers.get("cookie")))) return null;
  return new NextResponse(null, { status: 404, headers: { "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } });
}

/** The page /api/entity serves. */
export const MAP_PAGE = "/map";

/** A 404 with an empty body while the game is in review and the request holds no internal cookie; null otherwise. */
export async function playClosed(req: Request): Promise<NextResponse | null> {
  if (statusOf(PLAY_PAGE) === "live") return null;
  if (await internalOk(internalCookieOf(req.headers.get("cookie")))) return null;
  return new NextResponse(null, { status: 404, headers: { "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } });
}
