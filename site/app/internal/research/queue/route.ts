// Energy Research Warehouse (ERW) site, session 12600 (chain 810): Research's findings that wait for the owner's yes
// or no, for the internal view of /research.
//   GET /internal/research/queue     answers { awaiting: Finding[] }
// Only a browser in the internal view is answered (the cookie /internal/open sets); anything else, a reviewer's
// browser among them, gets 404 with an empty body, as /internal/findings/approved does. A finding reaches a reader
// only once the owner has approved it, so the ones that wait are never part of the page a reader is sent.
// Never cached, never indexed.
import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";
import { COOKIE } from "@/lib/release";
import { awaitingFindings } from "@/lib/daily";
import { internalOk } from "@/lib/thesis/server";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const NO_STORE = { "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } as const;

export async function GET(req: NextRequest) {
  if (!(await internalOk(req.cookies.get(COOKIE)?.value))) return new NextResponse(null, { status: 404, headers: NO_STORE });
  return NextResponse.json({ awaiting: awaitingFindings() }, { headers: NO_STORE });
}
