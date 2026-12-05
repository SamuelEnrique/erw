// Energy Research Warehouse (ERW) site, chain 800, session 13062 (the laptop's audit row LA29; the design is written in
// lib/fullpaths.ts). The internal view's form of /grid/authority/<code>: the balancing authority's facts file whole, its
// storage keys, plants and projects with it. The reviewer's form, at /grid/authority/<code>, leaves those out
// (lib/withoutstorage.ts). The proxy rewrites a request for /grid/authority/<code> that holds a valid internal cookie
// here; the proxy never runs under /internal, so this route checks the cookie itself and answers 404 without it.
import { internalRequest } from "@/lib/internalview";
import { authorityBody } from "@/lib/regionsdata";

export const dynamic = "force-dynamic";

const HIDDEN = { "Cache-Control": "private, no-store", "X-Robots-Tag": "noindex" };

export async function GET(_req: Request, { params }: { params: Promise<{ code: string }> }) {
  if (!(await internalRequest())) return new Response(null, { status: 404, headers: HIDDEN });
  const { code } = await params;
  const body = authorityBody(code);
  const headers = { ...HIDDEN, "Content-Type": "application/json; charset=utf-8" };
  if (!body) return new Response(JSON.stringify({ held: false, file: `data/regions/authority/${code}.json` }), { headers });
  return new Response(new Uint8Array(body), { headers });
}
