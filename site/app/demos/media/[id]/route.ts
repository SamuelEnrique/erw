// Session 11803 (chain 790, part E): a demo's recording, for the pages under /demos. Its address has no file extension, so the
// release gate's curtain (proxy.ts) answers for it as for its page: a visitor is not given it while /demos is in review.
// A range of bytes is answered as one (a phone asks for the first two bytes, then for the rest).
import fs from "node:fs";
import { demoFile } from "@/lib/demos";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function GET(req: Request, { params }: { params: Promise<{ id: string }> }) {
  const f = demoFile((await params).id);
  if (!f) return new Response("Not found", { status: 404 });
  const all = fs.readFileSync(f);
  const headers: Record<string, string> = { "Content-Type": "video/mp4", "Accept-Ranges": "bytes", "Cache-Control": "private, max-age=3600", "X-Robots-Tag": "noindex" };
  const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get("range") ?? "");
  if (!m || (m[1] === "" && m[2] === "")) return new Response(new Uint8Array(all), { headers: { ...headers, "Content-Length": String(all.length) } });
  const from = m[1] === "" ? Math.max(0, all.length - Number(m[2])) : Number(m[1]);
  const to = m[1] === "" || m[2] === "" ? all.length - 1 : Math.min(Number(m[2]), all.length - 1);
  if (from > to || from >= all.length) return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${all.length}` } });
  const part = all.subarray(from, to + 1);
  return new Response(new Uint8Array(part), { status: 206, headers: { ...headers, "Content-Range": `bytes ${from}-${to}/${all.length}`, "Content-Length": String(part.length) } });
}
