// Energy Research Warehouse (ERW) site, chain 805 (session 14502, Samuel's ruling B1 of 6 December 2026): Run is off for
// a reviewer. The route that queues a run (app/api/thesis/run/route.ts) is called here as the server calls it, with a
// reviewer's cookie and with the internal view's, and every request it would send (the database, the gate's model) is
// counted by a stand-in: no request leaves the machine, no run is queued, nothing is counted against anybody.
//   - a reviewer's POST is answered 403 with the Run box's own line, whatever it asks for, and sends nothing: nothing
//     is queued, the cap by day counts nothing, the gate's model is not asked;
//   - the internal view's POST goes on as before: a slip is answered 400 without the database, a run is queued with
//     one call to the database's thesis_submit;
//   - the "Try" examples are the niches of the finished reports each reader is shown, in the same order and words.
//   node --no-warnings --import ./scripts/alias-register.mjs scripts/test-thesis-reviewer-off.mjs
import assert from "node:assert/strict";
import fs from "node:fs";

const rv = await import("../lib/reviewer.ts");
const release = await import("../lib/release.ts");
const runwords = await import("../lib/thesis/runwords.ts");
const showcase = await import("../lib/thesis/showcase.ts");
const niche = await import("../lib/thesis/niche.ts");

let n = 0;
const test = async (name, f) => { await f(); n += 1; console.log(`ok   ${name}`); };
const read = (...p) => fs.readFileSync(new URL(`../${p.join("/")}`, import.meta.url), "utf-8");

// the environment of a server with the reviewer links on: made-up tokens, a database address that is nowhere
const TOKEN = "R".repeat(43), INTERNAL = "fixture-internal-token";
const reviewerCookie = await rv.reviewerDigest(TOKEN);
const internalCookie = await release.digest(INTERNAL);
Object.assign(process.env, { REVIEWER_LINKS: "on", REVIEWER_TOKENS: `reviewer-3:${reviewerCookie}`, INTERNAL_COSTS_TOKEN: INTERNAL,
  SUPABASE_URL: "https://fixture.invalid", SUPABASE_ANON_KEY: "fixture-anon-key" });
delete process.env.SUPABASE_SERVICE_ROLE_KEY;
delete process.env.ANTHROPIC_API_KEY;

// every request the route would send is kept here and answered by hand
const sent = [];
globalThis.fetch = async (url, init) => {
  sent.push({ url: String(url), body: typeof init?.body === "string" ? init.body : "" });
  return new Response(JSON.stringify({ ok: true, run_id: "20261206T000000Z-fixture" }), { status: 200, headers: { "Content-Type": "application/json" } });
};

const { POST, GET } = await import("../app/api/thesis/run/route.ts");
/** A request as the route reads one: its cookies by name, its headers, its body as text. */
function request(cookies, body, headers = {}) {
  const h = new Headers({ "content-type": "application/json", "user-agent": "Mozilla/5.0 fixture", "sec-fetch-site": "same-origin", ...headers });
  return { cookies: { get: (name) => (name in cookies ? { value: cookies[name] } : undefined) }, headers: h, text: async () => (typeof body === "string" ? body : JSON.stringify(body)),
    nextUrl: new URL("https://fixture.invalid/api/thesis/run"), url: "https://fixture.invalid/api/thesis/run", method: "POST" };
}
const REVIEWER = { [rv.REVIEWER_COOKIE]: reviewerCookie };
const OWN = { [release.COOKIE]: internalCookie };
const OFF = runwords.runsOffWords(showcase.showcaseFor(true).length);

await test("the cookie of this test is a reviewer's, and the switch is on", async () => {
  assert.equal(await rv.reviewerOf(reviewerCookie, process.env, new Date()), new Date() < new Date(rv.EXPIRES) ? "reviewer-3" : null);
  assert.equal(runwords.REVIEWER_RUNS_OFF, true);
  assert.match(OFF, /^Live runs are off for this preview: each run calls a paid model\./);
});

await test("a reviewer's POST is refused with 403 and the Run box's own line, and nothing is sent or queued", async () => {
  if (new Date() >= new Date(rv.EXPIRES)) return;   // after the links' expiry nobody is a reviewer: the route answers as to a stranger
  const asks = [
    { niche: "Software that automates interconnection studies for utilities" },
    { niche: "Software that automates interconnection studies for utilities", stage: "Seed", geography: "United States" },
    { niche: "Software that automates interconnection studies for utilities", run_anyway: true },
    { niche: showcase.showcaseFor(true)[0]?.niche ?? "Nuclear restarts and new reactors" },
    { niche: "x" },
    "not json at all",
    "y".repeat(5000),
  ];
  for (const ask of asks) {
    const r = await POST(request(REVIEWER, ask));
    assert.equal(r.status, 403, JSON.stringify(ask).slice(0, 60));
    assert.deepEqual(r.body, { ok: false, reason: OFF });
  }
  assert.equal(sent.length, 0, `a reviewer's POST sent ${sent.length} requests: ${sent.map((s) => s.url).join(", ")}`);
});

await test("the refusal says nothing of a count of runs, and holds no long dash", () => {
  assert.doesNotMatch(OFF, /runs? left|a day|this link|minutes/);
  assert.ok(![...OFF].some((c) => c.charCodeAt(0) === 0x2014 || c.charCodeAt(0) === 0x2013));
});

await test("the internal view's POST goes on as before: a slip is answered 400, a run is queued by one call", async () => {
  const slip = await POST(request(OWN, { niche: "x" }));
  assert.equal(slip.status, 400);
  assert.deepEqual(slip.body, { ok: false, reason: "Describe the niche in a sentence." });
  assert.equal(sent.length, 0);
  const ask = "Software that automates interconnection studies for utilities";
  assert.equal(niche.gate(ask).verdict, "pass", "the fixture's niche passes the rules, so no model is asked with Run anyway ticked");
  const r = await POST(request(OWN, { niche: ask, run_anyway: true }));
  assert.equal(r.status, 200);
  assert.deepEqual(r.body, { ok: true, run_id: "20261206T000000Z-fixture" });
  assert.equal(sent.length, 1);
  assert.equal(sent[0].url, "https://fixture.invalid/rest/v1/rpc/thesis_submit");
  assert.equal(JSON.parse(sent[0].body).p_niche, ask);
});

await test("while Run is off a reviewer reads the listed reports and no other run, whatever its address", async () => {
  if (new Date() >= new Date(rv.EXPIRES)) return;
  const get = (cookies, id) => { const r = request(cookies, ""); r.nextUrl = new URL(`https://fixture.invalid/api/thesis/run?id=${id}`); r.method = "GET"; return GET(r); };
  // the stand-in's database answers every thesis_get with a finished run started during the review, holding no
  // provider's figures: the run the rule for a reviewer's own runs would have let through
  const real = globalThis.fetch;
  globalThis.fetch = async (url, init) => {
    sent.push({ url: String(url), body: typeof init?.body === "string" ? init.body : "" });
    const id = JSON.parse(init.body).p_run_id;
    return new Response(JSON.stringify({ run_id: id, status: "done", note: "", niche: "Fixture niche", requested_at: "2026-12-05T10:08:47Z", started_at: "2026-12-05T10:09:00Z" }), { status: 200 });
  };
  try {
    const listed = showcase.showcaseFor(true).map((s) => s.run_id);
    // chain 900 (row AF1): the three reports once kept for the internal view are named here, since the list no longer holds them
    const kept = [...showcase.SHOWCASE.filter((s) => !listed.includes(s.run_id)).map((s) => s.run_id), "20261206T234951Z-b8277f", "20261206T235016Z-0dab26", "20261205T100847Z-aaea5a"];
    for (const id of listed) {
      const before = sent.length;
      const r = await get(REVIEWER, id);
      assert.equal(r.status, 200, id);
      assert.equal(r.body.status, "done");
      assert.equal(sent.length, before + 1);
    }
    for (const id of [...kept, "20261206T215407Z-bf965f", "20261205T000000Z-abcdef"]) {
      const before = sent.length;
      const r = await get(REVIEWER, id);
      assert.equal(r.status, 404, `a reviewer read ${id}`);
      assert.deepEqual(r.body, { status: null, note: "" });
      assert.deepEqual(sent.slice(before).map((s) => s.url), ["https://fixture.invalid/rest/v1/rpc/thesis_get"], "nothing is asked beyond the run itself");
    }
    // the internal view reads any run
    for (const id of [...kept, "20261206T215407Z-bf965f"]) assert.equal((await get(OWN, id)).status, 200, id);
  } finally {
    globalThis.fetch = real;
  }
  const page = read("app", "thesis", "page.tsx");
  assert.match(page, /if \(REVIEWER_RUNS_OFF \|\| !reviewerMayRead\(viewer, run, false, by\)\) run = null;/);
  assert.match(read("app", "api", "thesis", "run", "route.ts"), /if \(REVIEWER_RUNS_OFF \|\| !reviewerMayRead\(viewer, run, false, by\)\) return json\(\{ status: null, note: "" \}, 404\);/);
});

await test("the route refuses a reviewer first, before the body, the gate, the cap and the queue", () => {
  const route = read("app", "api", "thesis", "run", "route.ts");
  const at = (s) => { const i = route.indexOf(s); assert.ok(i > 0, `the route does not hold: ${s}`); return i; };
  const off = at('if (viewer.kind === "reviewer" && REVIEWER_RUNS_OFF) return json({ ok: false, reason: runsOffWords(showcaseFor(true).length) }, 403);');
  assert.ok(at("if (!viewer) return hidden();") < off);
  for (const later of ["await req.text()", "await judge(niche, gateModel())", 'await reviewerCap(req, "thesis")', "await submitBy(", "await submitRun("]) assert.ok(off < at(later), later);
});

await test("the Try examples are the niches of the finished reports the reader is shown, in order and word for word", () => {
  for (const reviewer of [true, false]) {
    const shown = showcase.showcaseFor(reviewer).map((s) => s.niche);
    assert.deepEqual(niche.nicheExamples(reviewer), [...new Set(shown)]);
    // session 14500: a reviewer's list may be empty (a report under the bar is not shown), and then no example is offered
    // chain 900 (row AF1): the internal view's list is empty too, and then it is offered no example either
    assert.ok(niche.nicheExamples(reviewer).length === shown.length, "one example for each report listed");
    for (const x of niche.nicheExamples(reviewer)) assert.notEqual(niche.gate(x).verdict, "refuse", `${x} would be refused by the gate`);
  }
  for (const x of niche.nicheExamples(true)) assert.doesNotMatch(x, niche.NOT_SHOWN, x);
  // nothing typed: the module holds no list of its own for the examples
  const src = read("lib", "thesis", "niche.ts");
  assert.match(src, /export const nicheExamples = \(reviewer: boolean\): string\[\] => \[\.\.\.new Set\(showcaseFor\(reviewer\)\.map\(\(s\) => s\.niche\)\)\];/);
  assert.doesNotMatch(src, /export const NICHE_EXAMPLES/);
  // a click fills the box and sends nothing
  const form = read("components", "thesis", "RunForm.tsx");
  assert.match(form, /const examples = nicheExamples\(!!reviewer\);/);
  assert.match(form, /<button key=\{x\} type="button" onClick=\{\(\) => pick\(x\)\} className=\{chip\}\s+data-thesis-example=\{kind === "example" \? x : undefined\}/);
  const pick = /const pick = [\s\S]*?\n  \};|function pick[\s\S]*?\n  \}/.exec(form)?.[0] ?? "";
  assert.ok(pick.length > 0 && !/fetch\(|send\(/.test(pick), "picking an example sends nothing");
});

await test("the form sends nothing for a reviewer, and the page promises a reviewer no run", () => {
  const form = read("components", "thesis", "RunForm.tsx");
  assert.match(form, /const off = !!reviewer && REVIEWER_RUNS_OFF;/);
  assert.match(form, /if \(busy \|\| closed\) return;/);
  assert.doesNotMatch(form, /label="Runs from this link"|<Fold|runBoxLine|runBoxValue|EXPECT_MIN/);
  const page = read("app", "thesis", "page.tsx");
  assert.doesNotMatch(page, /usedBy|runCap|THESIS_RUNS_PER_TOKEN|HeadlineFigure/);
  assert.match(page, /\{internal && showcase\.length \? <Machine \/> : null\}/);   // "EIA series only", of a run from the page: the internal view's alone
  assert.match(page, /\? \{ preview: viewer\.preview, reports: showcase\.length \} : null;/);
});

console.log(`${n} tests pass`);
