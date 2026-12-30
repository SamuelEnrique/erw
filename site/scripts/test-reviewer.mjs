// Energy Research Warehouse (ERW) site, session 12201 (chain 800, part B): the reviewer link, without a server and
// without a network (site/lib/reviewer.ts, site/proxy.ts, site/app/api/reviewer/route.ts).
//
//   node --import ./scripts/alias-register.mjs scripts/test-reviewer.mjs
//
// With the switch off nothing opens; with it on, each listed page opens to a reviewer's cookie and five unlisted ones do
// not; the transport addresses of an unlisted page answer 404; a date past EXPIRES closes everything; one label switched
// off leaves the others working; no battery, storage or game page is ever reachable. Exits 1 on the first failure.
import assert from "node:assert/strict";

const proxy = await import("../proxy.ts");
const rv = await import("../lib/reviewer.ts");
// session 30079: what these tests hold is what a reviewer link opens among pages in review, whichever those are today
const { RELEASE } = await import("../lib/release.ts");
for (const p of Object.keys(RELEASE)) if (!p.startsWith("/demos")) RELEASE[p] = "review";
const route = await import("../app/api/reviewer/route.ts");

let n = 0;
const test = async (name, f) => { await f(); n += 1; console.log(`ok   ${name}`); };

// Chain 900 (session 21037): the links ended on Samuel's word of 18 December 2026 (EXPIRES is past). The tests of what
// a link did while it worked run on a clock set one day before EXPIRES; the last test reads the real clock.
const RealClock = globalThis.Date;
const OPEN = RealClock.parse(rv.EXPIRES) - 86_400_000;
globalThis.Date = class extends RealClock { constructor(...a) { super(...(a.length ? a : [OPEN])); } static now() { return OPEN; } };

// the answers of next/server the proxy gives, stood in for (the alias loader's stub has json alone)
const { NextResponse } = await import("next/server");
const headers = () => { const m = new Map(); return { set: (k, v) => m.set(k, v), get: (k) => m.get(k) }; };
NextResponse.next = () => ({ kind: "next", headers: headers() });
NextResponse.rewrite = (url) => ({ kind: "rewrite", to: `${url.pathname}${url.search}`, headers: headers() });
NextResponse.redirect = (url, status) => {
  const jar = [];
  return { kind: "redirect", to: url.pathname, status, headers: headers(), cookies: { set: (name, value, o) => jar.push({ name, value, ...o }) }, jar };
};

const TOKENS = { "reviewer-1": "A".repeat(43), "reviewer-2": "b_-".repeat(15), "reviewer-3": "z9".repeat(20) };
const DIGESTS = {};
for (const [label, t] of Object.entries(TOKENS)) DIGESTS[label] = await rv.reviewerDigest(t);
const pairs = Object.entries(DIGESTS).map(([l, d]) => `${l}:${d}`).join(",");

function env(on, extra = {}) {
  for (const k of ["REVIEWER_LINKS", "REVIEWER_TOKENS", "REVIEWER_OFF", "INTERNAL_COSTS_TOKEN"]) delete process.env[k];
  process.env.REVIEWER_TOKENS = pairs;
  if (on) process.env.REVIEWER_LINKS = "on";
  Object.assign(process.env, extra);
}
/** A request as the proxy reads it: the path, and the cookies by name. */
// session 12205: an address may carry a query; the pathname is the part before it
const req = (a, jar = {}) => ({
  url: `https://example.test${a}`,
  nextUrl: { pathname: a.split("?")[0], searchParams: new URLSearchParams(a.split("?")[1] ?? ""), protocol: "https:", clone: () => ({ pathname: a.split("?")[0], search: "" }) },
  cookies: { get: (name) => (name in jar ? { value: jar[name] } : undefined) },
});
const asReviewer = (label = "reviewer-1") => ({ [rv.REVIEWER_COOKIE]: DIGESTS[label] });

// chain 800, session 12210 (hostile read M1, M2, M7 and L1, Samuel's word of 4 December 2026): a Research week page, the
// held grids' method notes and the notes holding a held price or the seller's method are no longer open to a reviewer;
// a Research card and the Datacenters page's own method (cost_of_power) stay open
const LISTED = ["/start", "/grid", "/grid/caiso/alerts", "/cost-of-power", "/ask", "/ask/ercot", "/research", "/research/card/negative_prices_west", "/thesis",
  "/about", "/data", "/data/methods/cost_of_power", "/data/methods/grid_network", "/data/methods/eia860m_operating_generators",
  "/data/methods/noaa_ncei_storm_events", "/terms", "/privacy"];
const UNLISTED = ["/", "/board", "/cost-of-power/battery", "/cost-of-power/seller", "/storage", "/data/methods/battery_stack", "/data/methods/storage", "/map",
  "/research/2026-w48", "/research/2026-W45", "/research/2026-W45/", "/research/2026-W45?x=1", "/research/2026-W45#chart",
  "/data/methods/pjm_rpm_capacity_prices", "/data/methods/PJM_RPM_Capacity_Prices", "/data/methods/pjm_rpm_capacity_prices/",
  "/data/methods/pjm_rpm_capacity_prices?a=b", "/data/methods/pjm_rpm_capacity_prices#rows", "/data/methods/%70jm_rpm_capacity_prices",
  "/data/methods/nyiso_dam_zone_prices", "/data/methods/isone_rtm_zone_prices", "/data/methods/miso_as_prices", "/data/methods/miso_pause",
  "/data/methods/reserve_quantities_nyiso_spp", "/data/methods/datacenter_pays_algorithm", "/data/methods/Datacenter_Pays_Algorithm/",
  "/data/methods/events", "/data/methods/events?x=1", "/data/methods/EVENTS#a", "/data/methods/generator_earns_algorithm",
  "/data/methods/generator_earns_algorithm/", "/data/methods/Generator_Earns_Algorithm?x=1"];
const FORBIDDEN = ["/cost-of-power/battery", "/cost-of-power/seller", "/battery", "/battery/customer", "/storage", "/storage/buildout", "/shoulder",
  "/play", "/play/battery", "/play/ev", "/demos/battery", "/cost-of-power/battery/awards", "/research/card/battery_revenue", "/grid/pjm", "/grid/miso",
  "/ask/../cost-of-power/battery", "/grid/%62attery",
  "/data/methods/pjm_rpm_capacity_prices.rsc", "/research/2026-W45.rsc", "/data/methods/generator_earns_algorithm.rsc"];

await test("no battery, storage or game page is on the list or reachable under it", () => {
  for (const e of rv.REVIEWER_PAGES) assert.equal(rv.NEVER.test(e.path), false, `${e.path} is on the list and matches NEVER`);
  for (const p of FORBIDDEN) {
    assert.equal(rv.reviewerMay(p), false, p);
    assert.equal(proxy.reviewerGets(p), false, p);
  }
  for (const p of LISTED) assert.equal(rv.reviewerMay(p), true, p);
});

await test("with the switch off: /r/<token> answers the in-review page, and a reviewer's cookie opens nothing", async () => {
  env(false);
  const r = await proxy.proxy(req(`/r/${TOKENS["reviewer-1"]}`));
  assert.equal(r.kind, "rewrite");
  assert.equal(r.to, `/in-review?path=${encodeURIComponent(`/r/${TOKENS["reviewer-1"]}`)}`);
  for (const p of LISTED) assert.equal((await proxy.proxy(req(p, asReviewer()))).kind, "rewrite", p);
  for (const v of ["off", "yes", "1", "true", ""]) {
    env(false, { REVIEWER_LINKS: v });
    assert.equal(await rv.reviewerOf(DIGESTS["reviewer-1"], process.env, new Date()), null, v);
  }
});

await test("with it on: /r/<token> sets one httpOnly cookie holding the digest and goes to /start", async () => {
  env(true);
  const r = await proxy.proxy(req(`/r/${TOKENS["reviewer-2"]}`));
  assert.equal(r.kind, "redirect");
  assert.equal(r.to, "/start");
  assert.equal(r.status, 303);
  assert.equal(r.jar.length, 1);
  assert.equal(r.jar[0].name, rv.REVIEWER_COOKIE);
  assert.equal(r.jar[0].value, DIGESTS["reviewer-2"]);
  assert.notEqual(r.jar[0].value, TOKENS["reviewer-2"]);
  assert.equal(r.jar[0].httpOnly, true);
  assert.equal(r.jar[0].secure, true);
  assert.ok(r.jar[0].maxAge > 0 && r.jar[0].maxAge <= rv.secondsLeft(new Date()));
  assert.equal(r.headers.get("Referrer-Policy"), "no-referrer");
  // a wrong token, a malformed one, an address under it: the in-review page, no cookie
  for (const p of [`/r/${"Q".repeat(43)}`, "/r/short", `/r/${TOKENS["reviewer-2"]}/x`, "/r/"]) assert.equal((await proxy.proxy(req(p))).kind, "rewrite", p);
});

await test("with it on: each listed page opens to a reviewer, five unlisted do not, and nothing opens without the cookie", async () => {
  env(true);
  for (const p of LISTED) {
    const r = await proxy.proxy(req(p, asReviewer()));
    assert.equal(r.kind, "next", p);
    assert.equal(r.headers.get("Cache-Control"), "private, no-store", p);
    assert.equal((await proxy.proxy(req(p))).kind, "rewrite", `${p} without the cookie`);
  }
  for (const p of UNLISTED.slice(0, 5)) assert.equal((await proxy.proxy(req(p, asReviewer()))).kind, "rewrite", p);
  for (const p of UNLISTED) assert.equal((await proxy.proxy(req(p, asReviewer()))).kind, "rewrite", p);
  // a cookie that is not a live token's digest
  assert.equal((await proxy.proxy(req("/grid", { [rv.REVIEWER_COOKIE]: "0".repeat(64) }))).kind, "rewrite");
  assert.equal((await proxy.proxy(req("/grid", { [rv.REVIEWER_COOKIE]: TOKENS["reviewer-1"] }))).kind, "rewrite");
});

await test("the transport addresses of an unlisted page answer 404 to a reviewer; a listed page's open", async () => {
  env(true);
  for (const page of ["/board", "/cost-of-power/battery", "/storage"]) {
    for (const t of [`${page}.rsc`, `${page}.segments/_tree.segment.rsc`, `${page}.segments${page}/__PAGE__.segment.rsc`]) {
      assert.equal(proxy.visitorGets(t), "closed", t);
      assert.equal(proxy.reviewerGets(t), false, t);
    }
  }
  // the 404 is the proxy's own line for a closed address (read from the source: the stub is not a class)
  for (const t of ["/grid.rsc", "/cost-of-power.rsc", "/start.rsc"]) {
    assert.equal(proxy.reviewerGets(t), true, t);
    assert.equal((await proxy.proxy(req(t, asReviewer()))).kind, "next", t);
  }
  // an address one reading of which is unlisted is closed
  assert.equal(proxy.reviewerGets("/grid.segments/board.segments/_full.segment.rsc"), false);
});

await test("a date past EXPIRES closes everything", async () => {
  env(true);
  const past = new Date(Date.parse(rv.EXPIRES) + 1000);
  assert.equal(rv.expired(past), true);
  assert.equal(await rv.reviewerOf(DIGESTS["reviewer-1"], process.env, past), null);
  assert.equal(rv.secondsLeft(past), 0);
  const RealDate = globalThis.Date;
  globalThis.Date = class extends RealDate { constructor(...a) { super(...(a.length ? a : [past.getTime()])); } static now() { return past.getTime(); } };
  try {
    assert.equal((await proxy.proxy(req(`/r/${TOKENS["reviewer-1"]}`))).kind, "rewrite");
    for (const p of LISTED) assert.equal((await proxy.proxy(req(p, asReviewer()))).kind, "rewrite", p);
  } finally {
    globalThis.Date = RealDate;
  }
  assert.equal(await rv.reviewerOf(DIGESTS["reviewer-1"], process.env, new Date(Date.parse(rv.EXPIRES) - 1000)), "reviewer-1");
});

await test("one token switched off leaves the others working", async () => {
  env(true, { REVIEWER_OFF: "reviewer-2" });
  assert.equal(await rv.reviewerOf(DIGESTS["reviewer-2"], process.env, new Date()), null);
  assert.equal(await rv.reviewerOf(DIGESTS["reviewer-1"], process.env, new Date()), "reviewer-1");
  assert.equal(await rv.reviewerOf(DIGESTS["reviewer-3"], process.env, new Date()), "reviewer-3");
  assert.equal((await proxy.proxy(req(`/r/${TOKENS["reviewer-2"]}`))).kind, "rewrite");
  assert.equal((await proxy.proxy(req("/grid", asReviewer("reviewer-2")))).kind, "rewrite");
  assert.equal((await proxy.proxy(req("/grid", asReviewer("reviewer-3")))).kind, "next");
  // a label not of the eight, or a digest of the wrong shape, is not read
  env(true, { REVIEWER_TOKENS: `reviewer-9:${DIGESTS["reviewer-1"]},alice:${DIGESTS["reviewer-2"]},reviewer-3:abc` });
  assert.deepEqual(rv.tokensOf(process.env), []);
});

await test("a held grid named in the query stays closed to a reviewer, as by its path (PJM stays internal)", async () => {
  env(true);
  const jar = asReviewer("reviewer-2");
  for (const a of ["/grid?grid=pjm", "/grid?grid=PJM&view=network", "/grid?grid=miso", "/grid?grid=nyiso&view=mix", "/grid?grid=isone",
    "/cost-of-power?grid=pjm", "/cost-of-power?grid=ercot&grids=ercot,nyiso", "/grid?view=mix&area=ISNE"]) {
    assert.notEqual((await proxy.proxy(req(a, jar))).kind, "next", a);
    assert.equal(rv.reviewerMay(a), false, a);
  }
  for (const a of ["/grid?grid=ercot", "/grid?grid=caiso&view=network", "/grid?grid=spp&view=clean", "/grid?grid=us48", "/cost-of-power?grid=ercot&mw=100"]) {
    assert.equal((await proxy.proxy(req(a, jar))).kind, "next", a);
    assert.equal(rv.reviewerMay(a), true, a);
  }
});

await test("the internal view is unchanged: the internal cookie still opens every page", async () => {
  env(false, { INTERNAL_COSTS_TOKEN: "a-stand-in-token-of-thirty-two-chars" });
  const release = await import("../lib/release.ts");
  const jar = { [release.COOKIE]: await release.digest("a-stand-in-token-of-thirty-two-chars") };
  for (const p of ["/board", "/cost-of-power/battery", "/grid", "/storage"]) assert.equal((await proxy.proxy(req(p, jar))).kind, "next", p);
});

await test("/api/reviewer says whether the browser is a reviewer's, and names no label or token", async () => {
  env(true);
  const ask = async (cookie) => JSON.parse(await (await route.GET(new Request("https://example.test/api/reviewer", { headers: cookie ? { cookie } : {} }))).text());
  assert.deepEqual(await ask(null), { reviewer: false });
  const yes = await ask(`a=b; ${rv.REVIEWER_COOKIE}=${DIGESTS["reviewer-3"]}`);
  assert.equal(yes.reviewer, true);
  assert.deepEqual(yes.pages, rv.REVIEWER_PAGES.map((p) => p.path));
  assert.equal(JSON.stringify(yes).includes("reviewer-3"), false);
  env(false);
  assert.deepEqual(await ask(`${rv.REVIEWER_COOKIE}=${DIGESTS["reviewer-3"]}`), { reviewer: false });
});

await test("today the links have ended (Samuel's word of 18 December 2026): /r/<token> answers the in-review page, the cookie opens nothing", async () => {
  globalThis.Date = RealClock;
  env(true);
  assert.equal(rv.expired(new Date()), true);
  assert.equal(rv.secondsLeft(new Date()), 0);
  for (const label of Object.keys(TOKENS)) {
    assert.equal(await rv.reviewerOf(DIGESTS[label], process.env, new Date()), null, label);
    assert.equal((await proxy.proxy(req(`/r/${TOKENS[label]}`))).kind, "rewrite", label);
  }
  for (const p of LISTED) assert.equal((await proxy.proxy(req(p, asReviewer()))).kind, "rewrite", p);
});

console.log(`\n${n} tests passed`);
