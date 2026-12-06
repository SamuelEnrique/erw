// Energy Research Warehouse (ERW) site, session 13072 (chain 800, laptop audit LA5): the words of a reviewer's Thesis
// cap (lib/thesis/runwords.ts), read by /start (lib/start.ts) and by the Run box (components/thesis/RunForm.tsx).
//
//   node --import ./scripts/alias-register.mjs scripts/test-thesis-runwords.mjs
//
// Exit 1 on a failure. Nothing is requested.
import assert from "node:assert/strict";
import { runBoxLine, runBoxValue, thesisRuns } from "../lib/thesis/runwords.ts";
import { REVIEW_LIMITS, THESIS_REVIEW_CAP } from "../lib/start.ts";
import { THESIS_RUNS_PER_TOKEN } from "../lib/reviewer.ts";

let count = 0;
const test = (name, fn) => { fn(); count += 1; console.log(`ok   ${name}`); };

test("the day's cap alone (migration 041 not applied)", () => {
  assert.equal(thesisRuns(2, null), "up to 2 runs a day");
  assert.equal(runBoxLine({ preview: false, cap: 2, perDay: 2, left: null }), "This link starts up to 2 runs a day.");
});

test("the cap over the review, no larger than the day's", () => {
  assert.equal(thesisRuns(2, 2), "up to 2 runs in all, a failed run not counted");
  assert.equal(runBoxLine({ preview: false, cap: 2, perDay: 2, left: 1 }), "1 of 2 runs left with this link.");
  assert.equal(runBoxLine({ preview: false, cap: 2, perDay: 2, left: 0 }), "This link has started its 2 runs.");
});

test("a cap over the review larger than the day's names both", () => {
  assert.equal(thesisRuns(2, 5), "up to 5 runs in all, a failed run not counted, and at most 2 a day");
  assert.equal(runBoxLine({ preview: false, cap: 5, perDay: 2, left: 4 }), "4 of 5 runs left with this link, at most 2 a day.");
});

test("the preview starts no run", () => {
  assert.equal(runBoxLine({ preview: true, cap: 2, perDay: 2, left: null }), "Preview: this box starts no run.");
});

// session 14000 (look B, the mockup "Thesis"): the fold's summary says the same counts in short
test("the Run box's fold states the count in short", () => {
  assert.equal(runBoxValue({ preview: false, cap: 2, perDay: 2, left: null }), "up to 2 a day");
  assert.equal(runBoxValue({ preview: false, cap: 2, perDay: 2, left: 1 }), "1 of 2 left");
  assert.equal(runBoxValue({ preview: false, cap: 2, perDay: 2, left: 0 }), "none left");
  assert.equal(runBoxValue({ preview: false, cap: 5, perDay: 2, left: 4 }), "4 of 5 left, at most 2 a day");
  assert.equal(runBoxValue({ preview: true, cap: 2, perDay: 2, left: null }), "none from a preview");
});

// session 14100 (Samuel's ruling B1 of 6 December 2026): a reviewer cannot start a run, so /start promises none
test("/start promises no Thesis runs; the Run box keeps its own constant", () => {
  assert.equal(THESIS_REVIEW_CAP, null);   // question 4's default: 041 not applied
  const phrase = thesisRuns(THESIS_RUNS_PER_TOKEN, THESIS_REVIEW_CAP);
  assert.ok(!REVIEW_LIMITS.includes("Thesis"), REVIEW_LIMITS);
  assert.ok(runBoxLine({ preview: false, cap: THESIS_RUNS_PER_TOKEN, perDay: THESIS_RUNS_PER_TOKEN, left: null }).includes(phrase));
});

console.log(`${count} tests passed`);
