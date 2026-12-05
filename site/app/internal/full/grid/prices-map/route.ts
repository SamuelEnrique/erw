// Energy Research Warehouse (ERW) site, chain 800, session 13124 (the laptop's audit row LA86; the design is written in
// lib/fullpaths.ts). The internal view's form of /grid/prices-map: the price map's file whole, the held grids' price
// points and the names of their own price tables with it. The reviewer's form, at /grid/prices-map, leaves those out
// (lib/heldnodes.ts heldPricesOut). The proxy rewrites a request for /grid/prices-map that holds a valid internal cookie
// here; the proxy never runs under /internal, so this route checks the cookie itself and answers 404 without it.
import fs from "node:fs";
import path from "node:path";
import { internalRequest } from "@/lib/internalview";

export const dynamic = "force-dynamic";

const HIDDEN = { "Cache-Control": "private, no-store", "X-Robots-Tag": "noindex" };

export async function GET() {
  if (!(await internalRequest())) return new Response(null, { status: 404, headers: HIDDEN });
  const headers = { ...HIDDEN, "Content-Type": "application/json; charset=utf-8" };
  let body: Buffer | null = null;
  try { body = fs.readFileSync(path.join(process.cwd(), "data", "regions", "prices_map.json")); } catch { body = null; }
  if (!body) return new Response(JSON.stringify({ held: false, file: "data/regions/prices_map.json" }), { headers });
  return new Response(new Uint8Array(body), { headers });
}
