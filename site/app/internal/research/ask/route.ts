// Energy Research Warehouse (ERW) site, chain 825 (part B): the typed path's queue.
//   POST /internal/research/ask  { question }   queues the question for the data machine's worker; answers { ok, id }
// Internal view only, and never from another site's page. The worker (warehouse/analysis/findings/worker.py, finding
// research_question) answers it with the research engine (warehouse/analysis/research/engine.py) and writes the card
// into the queue row, which GET /api/analysis?id=<id> reads back. Nothing here calls a model; since chain 840 the worker may
// (the general path, warehouse/analysis/research/general.py, within its own daily limit).
import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";
import { COOKIE } from "@/lib/release";
import { rpc } from "@/lib/supabase";
import { internalOk } from "@/lib/thesis/server";
import { sameOrigin } from "@/lib/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const NO_STORE = { "Cache-Control": "no-store", "X-Robots-Tag": "noindex" } as const;
const hidden = () => new NextResponse(null, { status: 404, headers: NO_STORE });
const json = (body: unknown, status = 200) => NextResponse.json(body, { status, headers: NO_STORE });
const RESEARCH_QUESTION = "research_question";

export async function POST(req: NextRequest) {
  if (!sameOrigin(req)) return hidden();
  if (!(await internalOk(req.cookies.get(COOKIE)?.value))) return hidden();
  let question = "";
  try {
    const raw = await req.text();
    if (raw.length > 1000) return json({ ok: false, reason: "too long" }, 400);
    const body = JSON.parse(raw) as { question?: unknown };
    question = typeof body.question === "string" ? body.question.replace(/\s+/g, " ").trim() : "";
  } catch {
    return json({ ok: false, reason: "send JSON" }, 400);
  }
  if (question.length < 8 || question.length > 300) return json({ ok: false, reason: "a question of 8 to 300 characters" }, 400);
  try {
    const r = await rpc<{ ok: boolean; reason?: string; id?: string }>("analysis_request", {
      p_token: process.env.INTERNAL_COSTS_TOKEN ?? "", p_kind: "run", p_finding: RESEARCH_QUESTION, p_params: JSON.stringify({ question }),
    });
    return r?.ok ? json({ ok: true, id: r.id }) : json({ ok: false, reason: r?.reason ?? "not queued" }, 400);
  } catch (e) {
    return json({ ok: false, reason: (e as Error).message.slice(0, 120) }, 502);
  }
}
