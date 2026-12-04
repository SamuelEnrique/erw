// Session 12205 (chain 800, part B 6): the reviewer link's caps (lib/reviewercap.ts), with a stand-in for the database's
// counter: no request leaves the machine. Run: node --no-warnings --import ./scripts/alias-register.mjs scripts/test-reviewer-cap.mjs
import assert from "node:assert/strict";

const rv = await import("../lib/reviewer.ts");
const cap = await import("../lib/reviewercap.ts");

let n = 0;
const test = async (name, f) => { await f(); n += 1; console.log(`ok   ${name}`); };

const TOKEN = "Q".repeat(43);
const digest = await rv.reviewerDigest(TOKEN);
const env = { REVIEWER_LINKS: "on", REVIEWER_TOKENS: `reviewer-4:${digest}` };
const NOW = new Date("2026-12-11T12:00:00Z");
const request = (cookie) => new Request("https://example.test/api/ask", { method: "POST", headers: cookie ? { cookie } : {} });

// a stand-in for lib/guard.ts limited: counts by bucket, as site_rate_admit does with everybody: true
function counter() {
  const seen = new Map(); const calls = [];
  const f = async (_req, bucket, limit, windowS, opts) => {
    calls.push({ bucket, limit, windowS, opts });
    const k = seen.get(bucket) ?? 0; seen.set(bucket, k + 1);
    return { ok: k + 1 <= limit, retryAfter: k + 1 <= limit ? 0 : 3600, by: "database" };
  };
  return { f, calls };
}

await test("a request without a reviewer's cookie is not counted: null, and its own limits stand", async () => {
  const c = counter();
  assert.equal(await cap.reviewerCap(request(null), "ask", env, NOW, c.f), null);
  assert.equal(await cap.reviewerCap(request(`${rv.REVIEWER_COOKIE}=${"0".repeat(64)}`), "ask", env, NOW, c.f), null);
  assert.equal(c.calls.length, 0);
});

await test("Ask: 20 questions a token a day, then refused", async () => {
  const c = counter();
  const r = request(`a=b; ${rv.REVIEWER_COOKIE}=${digest}`);
  for (let i = 0; i < 20; i++) assert.equal((await cap.reviewerCap(r, "ask", env, NOW, c.f)).ok, true, `question ${i + 1}`);
  const over = await cap.reviewerCap(r, "ask", env, NOW, c.f);
  assert.equal(over.ok, false);
  assert.equal(over.label, "reviewer-4");
  assert.deepEqual(c.calls[0], { bucket: "reviewer_ask_4", limit: 20, windowS: 86400, opts: { everybody: true } });
});

await test("Thesis: 2 runs a token a day, then refused; its count is apart from Ask's", async () => {
  const c = counter();
  const r = request(`${rv.REVIEWER_COOKIE}=${digest}`);
  await cap.reviewerCap(r, "ask", env, NOW, c.f);
  assert.equal((await cap.reviewerCap(r, "thesis", env, NOW, c.f)).ok, true);
  assert.equal((await cap.reviewerCap(r, "thesis", env, NOW, c.f)).ok, true);
  assert.equal((await cap.reviewerCap(r, "thesis", env, NOW, c.f)).ok, false);
  assert.equal(c.calls[1].bucket, "reviewer_thesis_4");
});

await test("every bucket is one the database takes, and every window is at most a day", async () => {
  for (const l of rv.LABELS) for (const k of ["ask", "thesis"]) assert.match(cap.bucketOf(k, l), /^[a-z][a-z0-9_]{2,31}$/, `${k} ${l}`);
  for (const k of ["ask", "thesis"]) assert.ok(cap.WINDOW_S[k] >= 10 && cap.WINDOW_S[k] <= 86400, k);
});

await test("with the switch off, or after the expiry, nothing is a reviewer's", async () => {
  const c = counter();
  const r = request(`${rv.REVIEWER_COOKIE}=${digest}`);
  assert.equal(await cap.reviewerCap(r, "ask", { ...env, REVIEWER_LINKS: "off" }, NOW, c.f), null);
  assert.equal(await cap.reviewerCap(r, "ask", env, new Date("2026-12-21T00:00:01Z"), c.f), null);
});

console.log(`\n${n} tests passed`);
