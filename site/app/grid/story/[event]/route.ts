// Energy Research Warehouse (ERW) site, chain 800, session 13062 (the laptop's audit of main, 5 December 2026, row LA48;
// Samuel's ruling of 4 December 2026, "batteries are out"). A Network view story as a reviewer receives it: the file
// public/network/story_<event>.json without its batteries by the hour, missing.batteries_reported and the storage
// table's name among its sources (lib/withoutstorage.ts). Until this session the view fetched the file itself, which
// carried EIA-930's battery megawatts for three grids, two of them held. The file now answers 404 to any browser but
// the internal view's (proxy.ts HELD_FILES); the internal view's form of this address, the file whole, is
// /internal/full/grid/story/<event>, where the proxy sends a request holding the internal cookie (lib/fullpaths.ts).
// Under /grid and without an extension, so the release gate covers it as it covers the page. Made when the site is built.
import { storyBody, storyEvents } from "@/lib/stories";
import { withoutStorageBytes } from "@/lib/withoutstorage";

export const dynamic = "force-static";
export const dynamicParams = false;

export function generateStaticParams() {
  const events = storyEvents();
  return (events.length ? events : ["none"]).map((event) => ({ event }));
}

export async function GET(_req: Request, { params }: { params: Promise<{ event: string }> }) {
  const { event } = await params;
  const body = storyBody(event);
  const headers = { "Content-Type": "application/json; charset=utf-8", "X-Robots-Tag": "noindex" };
  if (!body) return new Response(JSON.stringify({ held: false, event }), { status: 404, headers });
  return new Response(withoutStorageBytes(body), { headers });
}
