// Energy Research Warehouse (ERW) site, session 135: Thesis Builder (/thesis).
//   POST /api/thesis/run   { niche, stage?, geography?, run_anyway? }   queues a run; answers { ok, run_id } or { ok: false, reason }
//   GET  /api/thesis/run?id=<run_id>                        answers { status, note, requested_at, started_at } of one run, nothing else
// Chain 805: a reviewer let in by the reviewer link (lib/thesis/access.ts) may start runs up to the cap the database
// counts (migration 041, thesis_submit_by) and read the showcase's runs and its own; never a forced run.
// Session 14502 (Samuel's ruling B1 of 6 December 2026): Run is off for a reviewer; a reviewer's POST is answered
//   403 { ok: false, reason: "Live runs are off for this preview: each run calls a paid model. ..." }
// before anything is read, counted or queued. A reviewer still reads the showcase's runs through GET.
// /api/* is not behind the release gate, so this route protects itself: it answers only a browser in the internal view
// (the cookie /internal/unlock sets, as the proxy checks it). Anything else gets 404 with an empty body, as if the
// route were not there. The database function counts the day's runs and dispatches the workflow (migration 024).
//
// Session 169, the gate on the niche (lib/thesis/niche.ts, the same module the form reads): a sector or a market
// topic is refused here before the database is asked, with three to five narrower niches:
//   422 { ok: false, refused: true, reason: <the refusal's sentence>, suggestions: [...] }
// { run_anyway: true } starts the run all the same; what the gate read is then stored with the run (thesis_runs.gate,
// migration 026) and its report is flagged. Until that migration is applied a forced run cannot be stored, and is
// answered in plain words instead of being queued without its flag.
import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";
import { reviewerMayRead, runCap, viewerOf } from "@/lib/thesis/access";
import { NOT_OPEN_WORDS, NOT_SHOWN, forReviewer, forcedOf, judge } from "@/lib/thesis/niche";
import { gateModel } from "@/lib/thesis/nicheModel";
import { COOKIE } from "@/lib/release";
import { NO_STORE, getRun, internalOk, runBy, submitBy, submitForced, submitRun } from "@/lib/thesis/server";
import { isShowcase, showcaseFor } from "@/lib/thesis/showcase";
import { REVIEWER_RUNS_OFF, runsOffWords } from "@/lib/thesis/runwords";
import { REFUSED, reviewerCap } from "@/lib/reviewercap";
import { RUN_ID } from "@/lib/thesis/view";
import { sameOrigin } from "@/lib/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const hidden = () => new NextResponse(null, { status: 404, headers: NO_STORE });
const json = (body: unknown, status = 200) => NextResponse.json(body, { status, headers: NO_STORE });
const REASON: Record<string, string> = { day: "Today's runs are used up.", input: "Describe the niche in a sentence.", cap: "You have used the runs this link allows." };
const field = (v: unknown) => (typeof v === "string" ? v.replace(/\s+/g, " ").trim() : "");

export async function POST(req: NextRequest) {
  if (!sameOrigin(req)) return hidden();   // session 177: never from another site's page, whatever cookie comes with it
  // chain 805: the internal view first, as before; else a reviewer let in by chain 800's link (lib/thesis/access.ts)
  const internal = await internalOk(req.cookies.get(COOKIE)?.value);
  const viewer = await viewerOf(req.cookies, null, internal);
  if (!viewer) return hidden();
  // session 14502 (Samuel's ruling B1 of 6 December 2026): Run is off for a reviewer. Refused here, first: before the
  // body is read, before the gate's model call, before the day's cap counts a run and before anything is queued,
  // whatever the cap says. The words are the Run box's own (lib/thesis/runwords.ts). The reviewer's code below stays as
  // it was written, for the day the switch is turned.
  if (viewer.kind === "reviewer" && REVIEWER_RUNS_OFF) return json({ ok: false, reason: runsOffWords(showcaseFor(true).length) }, 403);
  let body: { niche?: unknown; stage?: unknown; geography?: unknown; run_anyway?: unknown };
  try {
    const raw = await req.text();
    if (raw.length > 4000) return json({ ok: false, reason: REASON.input }, 400);
    body = JSON.parse(raw);
  } catch {
    return json({ ok: false, reason: REASON.input }, 400);
  }
  if (typeof body !== "object" || body === null) return json({ ok: false, reason: REASON.input }, 400);
  const niche = field(body.niche), stage = field(body.stage), geography = field(body.geography);
  // the same limits the database function holds, so a plain slip is answered without asking it
  if (niche.length < 8 || niche.length > 400 || stage.length > 80 || geography.length > 80) return json({ ok: false, reason: REASON.input }, 400);
  // session 13505 (first-visit FT5): a reviewer's battery or storage niche is refused here, before the gate's model call
  // and before the cap counts a run; such a run would be hidden from the reviewer (lib/thesis/access.ts, the same pattern).
  // A plain answer, not a refusal with chips.
  if (viewer.kind === "reviewer" && NOT_SHOWN.test(niche)) return json({ ok: false, reason: NOT_OPEN_WORDS }, 400);
  // session 169: the gate. A ticked "Run anyway" asks nothing of the model: the rules alone say whether the run is a
  // forced one (an input they pass is an ordinary run, whatever the box says).
  // a reviewer's run is never a forced one: a refusal's narrower niches are offered, and one of them is run
  const forced = body.run_anyway === true && viewer.kind === "internal" ? forcedOf(niche) : null;
  if (body.run_anyway !== true || viewer.kind !== "internal") {
    const d = await judge(niche, gateModel());
    if (!d.ok) return json({ ok: false, refused: true, reason: d.message, suggestions: viewer.kind === "reviewer" ? forReviewer(d.suggestions) : d.suggestions }, 422);
  }
  if (viewer.kind === "reviewer") {
    if (viewer.preview) return json({ ok: false, reason: "This is the internal view's preview of a reviewer's page: it starts no run." }, 403);
    // chain 800's cap by day (lib/reviewercap.ts, site_rate_admit, every browser of the label together), counted here
    const rc = await reviewerCap(req, "thesis");
    if (rc && !rc.ok) return NextResponse.json({ ok: false, reason: REFUSED.thesis }, { status: 429, headers: { ...NO_STORE, "Retry-After": String(rc.retryAfter) } });
    try {
      // the cap over the whole review (migration 041): the database counts the label's runs and refuses at the cap
      const r = await submitBy(viewer.label, runCap(), niche, stage, geography);
      if (r && r.ok && typeof r.run_id === "string") return json({ ok: true, run_id: r.run_id });
      const why = r && !r.ok ? r.reason : "";
      return json({ ok: false, reason: REASON[why] ?? "The run could not be queued." }, why === "day" || why === "cap" ? 429 : 400);
    } catch (e) {
      // a database that does not hold migration 041 yet: the cap by day above stands alone, and the run is queued plainly
      if (!/thesis_submit_by: HTTP 404/.test((e as Error).message)) {
        console.error(`[erw] thesis/run (reviewer): ${(e as Error).message}`);
        return json({ ok: false, reason: "The run could not be queued." }, 502);
      }
    }
  }
  try {
    const r = forced ? await submitForced(niche, stage, geography, forced) : await submitRun(niche, stage, geography);
    if (r && r.ok && typeof r.run_id === "string") return json({ ok: true, run_id: r.run_id });
    const why = r && !r.ok ? r.reason : "";
    return json({ ok: false, reason: REASON[why] ?? "The run could not be queued." }, why === "day" ? 429 : 400);
  } catch (e) {
    console.error(`[erw] thesis/run: ${(e as Error).message}`);
    // a database that does not hold migration 026 yet has no place for the flag: the run is not queued without it
    if (forced && /thesis_submit_forced: HTTP 404/.test((e as Error).message)) return json({ ok: false, reason: "Run anyway is not switched on yet. Pick a narrower niche." }, 503);
    return json({ ok: false, reason: "The run could not be queued." }, 502);
  }
}

export async function GET(req: NextRequest) {
  // the internal view first, as before chain 805; else a reviewer let in by chain 800's link (lib/thesis/access.ts)
  const internal = await internalOk(req.cookies.get(COOKIE)?.value);
  const viewer = await viewerOf(req.cookies, null, internal);
  if (!viewer) return hidden();
  const id = req.nextUrl.searchParams.get("id") ?? "";
  if (!RUN_ID.test(id)) return json({ status: null, note: "" }, 404);
  try {
    const run = await getRun(id);
    if (!run) return json({ status: null, note: "" }, 404);
    // chain 805: a reviewer reads the showcase's runs and the runs that reviewer started, and no other (lib/thesis/access.ts)
    if (viewer.kind === "reviewer" && !isShowcase(id, true)) {
      // session 14502: while Run is off for a reviewer no reviewer holds a run of their own: the listed reports only
      const by = REVIEWER_RUNS_OFF ? null : await runBy(id).then((v) => (typeof v === "string" ? v : null), (e: Error) => (/HTTP 404/.test(e.message) ? undefined : null));
      if (REVIEWER_RUNS_OFF || !reviewerMayRead(viewer, run, false, by)) return json({ status: null, note: "" }, 404);
    }
    // chain 805: the run's two times as well, for the minutes since Run on the progress box (lib/thesis/progress.ts)
    return json({ status: run.status, note: typeof run.note === "string" ? run.note : "", requested_at: run.requested_at ?? null, started_at: run.started_at ?? null });
  } catch (e) {
    console.error(`[erw] thesis/run: ${(e as Error).message}`);
    return json({ status: null, note: "The run could not be read." }, 502);
  }
}
