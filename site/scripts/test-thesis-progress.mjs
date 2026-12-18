// Energy Research Warehouse (ERW) site, chain 805 (session 12405): Thesis Builder's progress box and its reviewer's
// page, the parts that are pure functions (lib/thesis/progress.ts, lib/thesis/showcase.ts, lib/thesis/niche.ts).
//
//   node --import ./scripts/alias-register.mjs scripts/test-thesis-progress.mjs
//
// Exit 1 on a failure. Nothing is requested and no model is called. The cases are chain 805's part A2, broken on purpose:
// a run reloaded halfway (its state read again from its row), a run whose job was stopped (still "running" past the
// job's limit), a run never picked up, a failed run, and the battery niches no reviewer is shown.
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import * as p from "../lib/thesis/progress.ts";
import * as sc from "../lib/thesis/showcase.ts";
import * as n from "../lib/thesis/niche.ts";

const site = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const read = (...f) => fs.readFileSync(path.join(site, ...f), "utf-8");
let count = 0;
const test = async (name, fn) => { await fn(); count += 1; console.log(`ok   ${name}`); };
const at = Date.parse("2026-12-04T10:00:00Z");
const ago = (min) => new Date(at - min * 60000).toISOString();

await test("the strip names the seven stages in the report's order", () => {
  assert.deepEqual(p.STAGES.map((s) => s.id), ["scope", "trends", "capital", "policy", "risks", "incumbents", "timing"]);
});

await test("a run reloaded halfway is told from its row: its stage and its minutes since Run", () => {
  const t = p.tell({ status: "running", note: "stage: market structure", requested_at: ago(3), started_at: ago(2) }, at);
  assert.equal(t.kind, "running");
  assert.equal(t.stage, 1);
  assert.equal(Math.round(t.minutes), 2);
  const q = p.tell({ status: "queued", note: "", requested_at: ago(1) }, at);
  assert.deepEqual([q.kind, Math.round(q.minutes)], ["queued", 1]);
});

await test("the runner's second research pass, for the companies, is told as the Companies stage (session 14502)", () => {
  const t = p.tell({ status: "running", note: "stage: market research companies", requested_at: ago(3), started_at: ago(2) }, at);
  assert.deepEqual([t.kind, t.stage, t.words], ["running", 5, "Reading the sources on the companies"]);
  assert.equal(p.STAGES[t.stage].id, "incumbents");
  assert.equal(p.STAGES[t.stage].label, "Companies");
  const first = p.tell({ status: "running", note: "stage: market research", started_at: ago(1) }, at);
  assert.deepEqual([first.stage, first.words], [0, "Reading the sources"]);
});

await test("a stage the runner names that the strip does not know is told as running, never as a stage it is not", () => {
  const t = p.tell({ status: "running", note: "stage: something new", started_at: ago(1) }, at);
  assert.deepEqual([t.kind, t.stage, t.words], ["running", null, "Running"]);
});

await test("a run whose job was stopped is told as stopped past the job's limit, with what to do", () => {
  const t = p.tell({ status: "running", note: "stage: market research", started_at: ago(p.STALE_MIN + 1) }, at);
  assert.deepEqual(t, { kind: "stopped", note: p.STOPPED_WORDS });
  assert.ok(p.STALE_MIN > 40, "longer than the job's 40 minutes");
  assert.match(read("..", ".github", "workflows", "thesis.yml"), /timeout-minutes:\s*40\b/);
});

await test("a run never picked up is told so, in plain words, with what to do", () => {
  const t = p.tell({ status: "queued", requested_at: ago(p.QUEUE_MIN + 1) }, at);
  assert.deepEqual(t, { kind: "stopped", note: p.NOT_STARTED_WORDS });
  // session 13505 (first-visit FT15): no "the job", "picked up" or "Nothing was spent" (a reviewer's run is counted)
  assert.equal(p.NOT_STARTED_WORDS, "The run did not start. Start it again.");
  assert.equal(p.STOPPED_WORDS, "The run stopped before the report was written. Start it again.");
  for (const w of [p.NOT_STARTED_WORDS, p.STOPPED_WORDS]) assert.doesNotMatch(w, /job|picked up|spent/);
});

await test("a failed run shows its own note, or plain words; nothing partial", () => {
  assert.deepEqual(p.tell({ status: "failed", note: "The model call failed." }, at), { kind: "failed", note: "The model call failed." });
  assert.deepEqual(p.tell({ status: "failed", note: "" }, at), { kind: "failed", note: p.FAILED_WORDS });
  assert.deepEqual(p.tell({ status: "weird" }, at), { kind: "failed", note: p.FAILED_WORDS });
});

await test("minutes are said in words, never zero", () => {
  assert.equal(p.minutesWords(0), "1 minute");
  assert.equal(p.minutesWords(2.6), "3 minutes");
});

await test("no battery niche among the examples, the suggestions or the showcase (Samuel's ruling of 4 December 2026)", () => {
  // session 14502: the examples are the showcase's niches for each reader (lib/thesis/niche.ts nicheExamples)
  const all = [...n.nicheExamples(true), ...n.nicheExamples(false), ...n.DEFAULT_SUGGESTIONS, ...n.TABLE.flatMap((t) => t.suggestions), ...sc.SHOWCASE.map((s) => s.niche)];
  for (const x of all) assert.doesNotMatch(x, /batter|long-duration storage/i, x);
});

await test("a reviewer is offered no battery or storage chip, and at least three (first-visit FT4)", () => {
  assert.ok(String(n.NOT_SHOWN).startsWith("/batter|storage|"), String(n.NOT_SHOWN));   // session 13519 (LB48): battery words beside these two
  const reviewerSees = [...n.nicheExamples(true), ...n.TABLE.flatMap((t) => n.forReviewer(t.suggestions)), ...n.forReviewer(n.DEFAULT_SUGGESTIONS)];
  for (const x of reviewerSees) assert.doesNotMatch(x, n.NOT_SHOWN, x);
  for (const t of n.TABLE) assert.ok(n.forReviewer(t.suggestions).length >= 3, t.id);
  assert.deepEqual(n.forReviewer(["Thermal storage for commercial HVAC", "A", "B", "C"]), ["A", "B", "C"]);
  assert.deepEqual(n.forReviewer(["Battery recycling", "A"]), ["A", n.DEFAULT_SUGGESTIONS[0], n.DEFAULT_SUGGESTIONS[1]]);
  assert.match(read("lib", "thesis", "access.ts"), /import \{ NOT_SHOWN \} from "\.\/niche";/);
  assert.doesNotMatch(read("lib", "thesis", "access.ts"), /const NOT_SHOWN/);
});

await test("a reviewer's battery or storage niche is answered before the gate and before the cap (first-visit FT5)", () => {
  assert.equal(n.NOT_OPEN_WORDS, "Battery and storage niches are not open with this link. Try another niche.");
  const route = read("app", "api", "thesis", "run", "route.ts");
  const refuse = route.indexOf('if (viewer.kind === "reviewer" && NOT_SHOWN.test(niche)) return json({ ok: false, reason: NOT_OPEN_WORDS }, 400);');
  assert.ok(refuse > 0, "the route refuses the niche");
  assert.ok(refuse < route.indexOf("await judge(niche"), "before the gate's model call");
  assert.ok(refuse < route.indexOf('await reviewerCap(req, "thesis")'), "before the cap counts a run");
  const form = read("components", "thesis", "RunForm.tsx");
  const said = form.indexOf("if (reviewer && NOT_SHOWN.test(asked)) {");
  assert.ok(said > 0 && said < form.indexOf("const g = gate(asked);"), "the form says it before the gate");
  assert.ok(said < form.indexOf('fetch("/api/thesis/run"'), "and sends nothing");
});

await test("the showcase's runs are named once each, with their minutes, dollars and charts", () => {
  const ids = sc.SHOWCASE.map((s) => s.run_id);
  assert.equal(new Set(ids).size, ids.length);
  for (const s of sc.SHOWCASE) {
    assert.match(s.run_id, /^\d{8}T\d{6}Z-[0-9a-f]{6}$/);
    // session 14500: a report written from the research earlier runs kept carries the minutes and dollars of all of them
    // (a single run stops at USD 1; such a report rested on four)
    assert.ok(s.minutes > 0 && s.usd > 0 && s.usd < 3 && s.drawn >= 1 && s.drawn <= 5 && s.sources > 0, s.run_id);
    assert.ok(sc.isShowcase(s.run_id, false));
  }
  assert.equal(sc.isShowcase("20261204T000000Z-000000", false), false);
  assert.equal(sc.isShowcase("20261204T000000Z-000000", true), false);
});

// session 14000 (Samuel's word of 5 December 17:47 PST): transmission and interconnection software leaves a reviewer's
// showcase and stays in the internal view; a reviewer cannot open it by its address either (isShowcase is false)
// chain 900 (session 21037), row AF1 of docs/state/after_freeze.md: the three reports kept for the internal view leave it
// too (none cleared the bar), so both lists are empty and no reader opens any of the three as a finished report
await test("no reader's showcase lists the three reports under the bar, the internal view's included", () => {
  const ids = ["20261206T234951Z-b8277f", "20261206T235016Z-0dab26", "20261205T100847Z-aaea5a"];
  assert.deepEqual(sc.showcaseFor(false), sc.SHOWCASE);
  assert.deepEqual(sc.SHOWCASE, []);
  const rev = sc.showcaseFor(true);
  // session 14500 (the owner's word of 6 December: "three strong ones or fewer, never a weak third"): the list may be empty
  assert.ok(rev.length <= 3 && rev.every((s) => !s.internalOnly), "a reviewer sees three finished reports or fewer, none kept for the internal view");
  for (const id of ids) for (const reviewer of [true, false]) assert.equal(sc.isShowcase(id, reviewer), false, id);
  const page = read("app", "thesis", "page.tsx");
  assert.match(page, /const showcase = showcaseFor\(viewer\.kind === "reviewer"\);/);
  assert.match(page, /<Cards selected=\{choice\.run\} list=\{showcase\} facts=\{facts\} reviewer=\{!internal\} \/>/);   // session 14502: each card's finding beside the list
  assert.match(page, /!isShowcase\(run\.run_id, true\)/);
  assert.ok(!/SHOWCASE/.test(page), "the page draws the viewer's list, never the whole list");
  assert.match(read("app", "api", "thesis", "run", "route.ts"), /!isShowcase\(id, true\)/);
});

await test("a reviewer's page starts no forced run and reads only the showcase and the reviewer's own runs", () => {
  const route = read("app", "api", "thesis", "run", "route.ts");
  assert.match(route, /if \(viewer\.preview\) return json\(/);
  assert.match(route, /const rc = await reviewerCap\(req, "thesis"\);/);
  assert.match(route, /reviewerMayRead\(viewer, run, false, by\)/);
  const form = read("components", "thesis", "RunForm.tsx");
  assert.match(form, /anyway && !reviewer \? \{ run_anyway: true \}/);
});

console.log(`${count} tests pass`);
