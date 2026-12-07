// Energy Research Warehouse (ERW) site, chain 805, session 14503 (window 1's reviewer link audit of 6 December 2026,
// faults F6 and F7): a link into the repository, as a reviewer's page draws it (site/lib/repolinks.ts), goes to a method
// note's page only when the site serves that page. Without a server, without a network and without a build:
//
//   node --import ./scripts/alias-register.mjs scripts/test-repolinks.mjs
//
// The list of served notes is the content bundle's methods (content/docs.json, written by scripts/build-content.mjs; the
// alias loader writes a missing one), the same keys app/data/methods/[slug]/page.tsx builds its pages from. Exits 1 on
// the first failure.
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const rl = await import("../lib/repolinks.ts");
const rv = await import("../lib/reviewer.ts");
const { default: docs } = await import("@/content/docs.json");

const repo = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "..");
const served = new Set(Object.keys(docs.methods));
const url = (file) => `${rl.REPO.replace(/\/+$/, "")}/blob/main/${file}`;
const NOT_BUILT = ["forecast", "thesis_builder"];   // the two of the audit: internal notes the build leaves out
const OPEN = "hub_price_comparison";                // a note a reviewer opens (tests/test_session13010_reviewer_payload.py SAMPLE)

let n = 0;
const test = (name, f) => { f(); n += 1; console.log(`ok   ${name}`); };

test("a method note in the bundle maps to its page", () => {
  assert.ok(served.has(OPEN), `${OPEN} is not in the bundle`);
  assert.ok(rl.methodServed(OPEN));
  assert.equal(rl.sitePageOf(`docs/methods/${OPEN}.md`), `/data/methods/${OPEN}`);
  assert.equal(rl.sitePageOf(`docs/methods/${OPEN}.md#the-rule`), `/data/methods/${OPEN}#the-rule`);
  assert.equal(rl.repoHref(url(`docs/methods/${OPEN}.md`)), `/data/methods/${OPEN}`);
  // every bundled note: its page when a reviewer may open it, else no page; never another address
  let open = 0;
  for (const slug of served) {
    const page = rl.sitePageOf(`docs/methods/${slug}.md`);
    if (rv.reviewerMay(`/data/methods/${slug}`)) { assert.equal(page, `/data/methods/${slug}`); open += 1; }
    else assert.equal(page, null, slug);
  }
  assert.ok(open > 100, `only ${open} bundled notes map to a page`);
});

test("a method note the build left out maps to no page", () => {
  for (const slug of NOT_BUILT) {
    assert.ok(fs.existsSync(path.join(repo, "docs", "methods", `${slug}.md`)), `docs/methods/${slug}.md is gone: choose another internal note`);
    assert.ok(!served.has(slug), `${slug} is in the bundle now: choose another internal note`);
    assert.ok(rv.reviewerMay(`/data/methods/${slug}`), `${slug}: the reviewer's list alone would have linked it (the fault)`);
    assert.equal(rl.methodServed(slug), false);
    assert.equal(rl.sitePageOf(`docs/methods/${slug}.md`), null, slug);
    assert.equal(rl.sitePageOf(`docs/methods/${slug}.md#section-11`), null, slug);
    assert.equal(rl.repoHref(url(`docs/methods/${slug}.md`)), null, slug);
  }
  // a note that never was, and a name every object carries
  for (const slug of ["no_such_note_14503", "constructor", "toString", "__proto__"]) {
    assert.equal(rl.methodServed(slug), false, slug);
    assert.equal(rl.sitePageOf(`docs/methods/${slug}.md`), null, slug);
  }
});

test("every method page a source's report would link is one the methods page serves", () => {
  // all of the registry's rows, the ones /terms lists among them (app/terms/page.tsx reportHref is repoHref)
  let linked = 0, words = 0;
  const unbuilt = [];
  for (const s of docs.sources) {
    if (!s.report_url || !rl.isRepoUrl(s.report_url)) continue;
    const href = rl.repoHref(s.report_url);
    const m = /\/docs\/methods\/([\w-]+)\.md/.exec(s.report_url);
    if (href === null) {
      words += 1;
      if (m && !served.has(m[1])) unbuilt.push(`${s.source} (${m[1]})`);
      continue;
    }
    linked += 1;
    const got = /^\/data\/methods\/([\w-]+)(#.*)?$/.exec(href);
    assert.ok(got, `${s.source}: ${href} is not a method page`);
    assert.ok(served.has(got[1]), `${s.source}: ${href} is not served (404)`);
    assert.ok(rv.reviewerMay(href), `${s.source}: ${href} is shut to a reviewer`);
  }
  assert.ok(linked > 0, "no source's report links a method page: the test reads nothing");
  // an address outside the repository is left as it is
  assert.equal(rl.repoHref("https://www.eia.gov/electricity/"), "https://www.eia.gov/electricity/");
  console.log(`     ${linked} reports link a served method page, ${words} are words alone; of an unbuilt note: ${unbuilt.join(", ") || "none"}`);
});

test("a method note's own link to a note without a page is its words alone", () => {
  const dead = `<p>See <a href="${url("docs/methods/forecast.md")}">the forecast note</a>.</p>`;
  assert.equal(rl.withoutRepoLinks(dead), '<p>See <span data-repo-file="docs/methods/forecast.md">the forecast note</span>.</p>');
  const live = `<p>See <a href="${url(`docs/methods/${OPEN}.md`)}">the comparison</a>.</p>`;
  assert.equal(rl.withoutRepoLinks(live), `<p>See <a href="/data/methods/${OPEN}">the comparison</a>.</p>`);
  assert.equal(rl.withoutRepoLinks(dead, true), dead);   // the internal view's form keeps the repository's link
});

console.log(`${n} tests passed`);
