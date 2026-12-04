// Session 12201 (chain 800, part B): is this browser a reviewer's (lib/reviewer.ts)? GET /api/reviewer answers
// {"reviewer": true, "pages": [...]} to a browser whose httpOnly reviewer cookie opens pages now, and
// {"reviewer": false} to any other. The menu reads it once a page to show a reviewer only the pages they can open. It
// names no label and no token, and sets no cookie.
import { REVIEWER_PAGES, cookieFromHeader, reviewerOf } from "@/lib/reviewer";

export const dynamic = "force-dynamic";

export async function GET(req: Request) {
  const label = await reviewerOf(cookieFromHeader(req.headers.get("cookie")), process.env, new Date());
  const body = label ? { reviewer: true, pages: REVIEWER_PAGES.map((p) => p.path) } : { reviewer: false };
  return new Response(JSON.stringify(body), {
    headers: { "Content-Type": "application/json", "Cache-Control": "private, no-store", "X-Robots-Tag": "noindex" },
  });
}
