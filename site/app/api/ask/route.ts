// Energy Research Warehouse (ERW) site: POST /api/ask, read-only question answering.
//
// Runs the loop in lib/chat/ask.ts on the server, with ANTHROPIC_API_KEY from the environment
// and the Supabase anon key for data (public rows only). Nothing is written anywhere.
// Rate limit: 10 questions per IP per hour. The count is kept in this server instance's
// memory, so on a platform that runs several instances (Vercel) each keeps its own count:
// the limit is per instance, a floor rather than a guarantee.
// Session 128: the ceilings that hold whatever the instance (lib/chat/limits.ts): before a question goes to a model the
// database is asked whether the day's and the month's spend are under their ceilings and whether this visitor is under
// the day's number of questions. When it says no, or cannot be asked, the answer is a plain message and no model is
// called. Each admitted question is numbered, and every model call it makes carries the number into the cost ledger.
// Session 177 (lib/guard.ts): before any of that, a request from another site's page, from a stock command-line client
// or with a body that does not say it is JSON is refused; and the hourly limit is counted by the database as well
// (site_rate_admit, migration 028), so it holds across instances. Without that migration the memory's count stands.
import { NextResponse } from "next/server";
import { ask } from "@/lib/chat/ask";
import { cleanQuestion } from "@/lib/chat/plaintime";
import { CLOSED_TO_REVIEWER, scopeOf } from "@/lib/chat/tools";
import { cleanContext, cleanHistory, ercotProfile } from "@/lib/chat/ercot";
import { EVAL_STEP, admit, admitEvaluation, questionId, readEvalCap, readEvalToken, readLimits, readSalt } from "@/lib/chat/limits";
import { rpc } from "@/lib/supabase";
import { limited, sameOrigin, sameSecret, scripted, typed } from "@/lib/guard";
import { REFUSED, reviewerCap } from "@/lib/reviewercap";
import { askAccess, askClosed, askReadsClosed } from "@/lib/askgate";   // session 13519 (LB43)

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
export const maxDuration = 120;

const LIMIT = 10;
const WINDOW_MS = 3_600_000;
const MAX_QUESTION = 500;
const MAX_BODY = 60_000;   // session 177: a question, a view and a conversation's history; anything larger is not read
const seen = new Map<string, number[]>();

function clientIp(req: Request): string {
  const fwd = req.headers.get("x-forwarded-for");
  if (fwd) return fwd.split(",")[0].trim();
  return req.headers.get("x-real-ip") ?? "unknown";
}

function allow(ip: string, now: number): { ok: boolean; retryAfter: number } {
  const recent = (seen.get(ip) ?? []).filter((t) => now - t < WINDOW_MS);
  if (recent.length >= LIMIT) {
    seen.set(ip, recent);
    return { ok: false, retryAfter: Math.ceil((recent[0] + WINDOW_MS - now) / 1000) };
  }
  recent.push(now);
  seen.set(ip, recent);
  return { ok: true, retryAfter: 0 };
}

export async function POST(req: Request) {
  if (!sameOrigin(req)) return NextResponse.json({ error: "this route answers this site's own pages" }, { status: 403 });
  // session 13519 (lib/askgate.ts, the laptop's audit row LB43): 404 while /ask is in review, but for the internal view, a
  // reviewer and an evaluation (after the origin check: another site's page is refused with 403 as before)
  const evalTokenEarly = readEvalToken();
  const evaluationEarly = evalTokenEarly !== null && sameSecret(req.headers.get("x-erw-ask-eval") ?? "", evalTokenEarly);
  const access = await askAccess(req);
  const shut = askClosed(access, evaluationEarly);
  if (shut) return shut;
  if (scripted(req)) return NextResponse.json({ error: "this route answers a browser" }, { status: 403 });
  if (!typed(req, "json")) return NextResponse.json({ error: "send JSON: {\"question\": \"...\"}" }, { status: 415 });
  let question: unknown, grid: unknown, profile: unknown, context: unknown, history: unknown, stream: unknown;
  try {
    const raw = await req.text();
    if (raw.length > MAX_BODY) return NextResponse.json({ error: "the request is too large" }, { status: 413 });
    const body: unknown = JSON.parse(raw);
    if (typeof body !== "object" || body === null || Array.isArray(body)) throw new Error("not an object");
    ({ question, grid, profile, context, history, stream } = body as { question?: unknown; grid?: unknown; profile?: unknown; context?: unknown; history?: unknown; stream?: unknown });
  } catch {
    return NextResponse.json({ error: "send JSON: {\"question\": \"...\"}" }, { status: 400 });
  }
  if (typeof question !== "string" || !question.trim()) {
    return NextResponse.json({ error: "question is required" }, { status: 400 });
  }
  // session 35: a grid page's scoped chat (/ask?grid=<slug>)
  if (grid !== undefined && grid !== null && grid !== "" && (typeof grid !== "string" || !scopeOf(grid))) {
    return NextResponse.json({ error: "unknown grid" }, { status: 400 });
  }
  // session 92: Ask ERCOT, the reference version (/ask/ercot): {profile: "ercot", context: the view the reader came from}
  if (profile !== undefined && profile !== null && profile !== "" && profile !== "ercot") {
    return NextResponse.json({ error: "unknown profile" }, { status: 400 });
  }
  if (question.length > MAX_QUESTION) {
    return NextResponse.json({ error: `a question is at most ${MAX_QUESTION} characters` }, { status: 400 });
  }
  const now = Date.now();
  // session 314: an evaluation (lib/chat/limits.ts, EVAL_STEP) is known by its header and the server's ASK_EVAL_TOKEN; it
  // skips the hourly limit (its runner asks from one address) and the public ceilings, is admitted by its own day
  // ceiling against its own step's spend, and every model call it makes is written under its step, strictly
  const evalToken = readEvalToken();
  const evaluation = evalToken !== null && sameSecret(req.headers.get("x-erw-ask-eval") ?? "", evalToken);
  let gate = evaluation ? { ok: true, retryAfter: 0 } : allow(clientIp(req), now);
  if (gate.ok && !evaluation) {
    const hour = await limited(req, "ask_hour", LIMIT, WINDOW_MS / 1000);   // session 177: the same limit, counted by the database
    if (!hour.ok) gate = { ok: false, retryAfter: hour.retryAfter };
  }
  if (!gate.ok) {
    const mins = Math.ceil(gate.retryAfter / 60);   // first-visit read K3 (session 13504): a sentence, not a log line
    return NextResponse.json(
      { error: `The limit is ${LIMIT} questions an hour. Try again in ${mins} ${mins === 1 ? "minute" : "minutes"}.` },
      { status: 429, headers: { "Retry-After": String(gate.retryAfter) } },
    );
  }
  // session 128: the spending ceilings and the visitor's daily number, counted by the database. A refusal is logged
  // with its reason and nothing about the visitor or the question.
  const limits = readLimits();
  const admitted = evaluation
    ? await admitEvaluation(now, readEvalCap(), () => rpc("internal_ask_spend", { p_token: process.env.INTERNAL_COSTS_TOKEN ?? "" }, { privileged: true }))
    : await admit(clientIp(req), now, limits, readSalt(), (a) => rpc("site_ask_admit", a as unknown as Record<string, string>, { privileged: true }));   // session 301: the write key
  if (!admitted.ok) {
    console.log(JSON.stringify({ erw_ask: { at: new Date(now).toISOString(), status: "refused", reason: admitted.reason, why: admitted.why, ...(evaluation ? { step: EVAL_STEP } : {}) } }));
    return NextResponse.json({ error: evaluation ? `${admitted.message} (${admitted.why})` : admitted.message, refused: admitted.reason }, { status: admitted.status, headers: { "Cache-Control": "no-store" } });
  }
  // chain 805 (chain 800's reviewer link, lib/reviewercap.ts): a reviewer's 20 questions a day, counted on top of the
  // limits above and never in their place; a request that is not a reviewer's is not counted (null)
  let reviewer = false;
  if (!evaluation) {
    const rc = await reviewerCap(req, "ask");
    if (rc && !rc.ok) return NextResponse.json({ error: REFUSED.ask }, { status: 429, headers: { "Retry-After": String(rc.retryAfter), "Cache-Control": "no-store" } });
    reviewer = rc !== null;
  }
  // session 1111: an evaluation's answer carries every tool call and its result (its record), a visitor's never
  const ledgerOpts = evaluation ? { step: EVAL_STEP, strictLedger: true, record: true } : {};
  // chain 805 (session 12410), hostile read A13: a reviewer's question reads no battery or storage table (ask() reads
  // opts.closed; added here so that the three calls below keep their words)
  // session 13519 (lib/askgate.ts, LB43): closed to every request that is not the internal view's, a visitor's too
  if (reviewer || askReadsClosed(access, evaluation)) Object.assign(ledgerOpts, { closed: CLOSED_TO_REVIEWER });
  const qid = questionId();
  // session 168: a question pasted with a quote mark at its end (or a pair around it) is asked, logged and shown without it
  const asked = cleanQuestion(question);
  // session 143: the stages of an answer are counted from the request's arrival; the admission above is its first step
  const timing = { startedAt: now, before: [{ stage: "other" as const, what: "admit", ms: Date.now() - now }] };
  // session 121: the per-question line of the log also holds what the question cost and how long it took
  const logged = (r: Record<string, unknown>) => console.log(JSON.stringify({ erw_ask: { at: new Date(now).toISOString(), grid: grid || (profile === "ercot" ? "ercot (reference)" : null), question: asked,
    status: r.status ?? "answered", question_id: qid, ...(evaluation ? { step: EVAL_STEP } : {}), cost_usd: r.cost_usd ?? null, seconds: r.seconds ?? null, seconds_first: r.seconds_first ?? null, tool_calls: r.tool_calls ?? null, turns_before: cleanHistory(history).length,
    seconds_words: r.seconds_words ?? null, stages_ms: r.stages_ms ?? null } }));
  // session 121, Ask ERCOT only: {stream: true} answers as lines of JSON, one per thing a reader can be shown: first
  // {"type":"reading","table":...} as each query starts, then {"type":"result",...} (the same object the plain answer
  // is) or {"type":"error","error":...}. The answer itself is never sent in pieces: it is checked whole first.
  // Session 143: between the two a line {"type":"words","answer":...} may come: the answer's words, whole, once their
  // numbers, their form and their premise have passed the check, while the citations, the series and the questions to
  // ask next are still being written; the result that follows is the whole answer, checked as before. Should the whole
  // draft not bear the words out, {"type":"withdrawn"} takes them back before anything else is sent.
  if (profile === "ercot" && stream === true) {
    const enc = new TextEncoder();
    const body = new ReadableStream<Uint8Array>({
      async start(ctrl) {
        const send = (o: unknown) => ctrl.enqueue(enc.encode(JSON.stringify(o) + "\n"));
        send({ type: "started" });
        try {
          const r = await ask(asked, undefined, null, ercotProfile(), cleanContext(context), { history: cleanHistory(history), onEvent: send, questionId: qid, ...timing, ...ledgerOpts });
          logged(r);
          send({ type: "result", ...r });
        } catch (e) {
          console.log(JSON.stringify({ erw_ask: { at: new Date(now).toISOString(), question: asked, status: "error" } }));
          console.error(`[erw ask] ${(e as Error).message}`);
          send({ type: "error", error: "The question could not be answered. Try again." });
        }
        ctrl.close();
      },
    });
    return new Response(body, { headers: { "Content-Type": "application/x-ndjson; charset=utf-8", "Cache-Control": "no-store", "X-Accel-Buffering": "no" } });
  }
  try {
    const r = profile === "ercot"
      ? await ask(asked, undefined, null, ercotProfile(), cleanContext(context), { history: cleanHistory(history), questionId: qid, ...timing, ...ledgerOpts })
      : await ask(question.trim(), undefined, typeof grid === "string" && grid ? grid : null, null, null, { questionId: qid, history, ...ledgerOpts });   // session 1129: the general chat's turns
    // session 21 (/terms): each question is logged without identity: the time, the question and the
    // outcome, never the IP address (which lives only in memory, for the hourly limit) or any other identifier
    console.log(JSON.stringify({ erw_ask: { at: new Date(now).toISOString(), grid: grid || (profile === "ercot" ? "ercot (reference)" : null), question: question.trim(), status: (r as { status?: string }).status ?? "answered", question_id: qid, ...(evaluation ? { step: EVAL_STEP } : {}), cost_usd: (r as { cost_usd?: number | null }).cost_usd ?? null } }));
    return NextResponse.json(r);
  } catch (e) {
    console.log(JSON.stringify({ erw_ask: { at: new Date(now).toISOString(), question: question.trim(), status: "error" } }));
    console.error(`[erw ask] ${(e as Error).message}`);
    return NextResponse.json({ error: "The question could not be answered. Try again." }, { status: 502 });
  }
}
