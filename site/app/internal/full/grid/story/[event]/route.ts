// Energy Research Warehouse (ERW) site, chain 800, session 13062 (the laptop's audit row LA48; the design is written in
// lib/fullpaths.ts). The internal view's form of /grid/story/<event>: the Network view's story file whole, its batteries
// with it. The proxy rewrites a request for /grid/story/<event> that holds a valid internal cookie here; the proxy never
// runs under /internal, so this route checks the cookie itself and answers 404 without it.
import { internalRequest } from "@/lib/internalview";
import { storyBody } from "@/lib/stories";

export const dynamic = "force-dynamic";

const HIDDEN = { "Cache-Control": "private, no-store", "X-Robots-Tag": "noindex" };

export async function GET(_req: Request, { params }: { params: Promise<{ event: string }> }) {
  if (!(await internalRequest())) return new Response(null, { status: 404, headers: HIDDEN });
  const { event } = await params;
  const body = storyBody(event);
  const headers = { ...HIDDEN, "Content-Type": "application/json; charset=utf-8" };
  if (!body) return new Response(JSON.stringify({ held: false, event }), { status: 404, headers });
  return new Response(body, { headers });
}
