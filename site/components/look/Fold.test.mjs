// Chain 820 (session 12802): Fold drawn to static markup and held to its rules.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/Fold.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { h, render, words, noDashes, noMachineLook, sentenceCase } from "./testkit.mjs";

const { Fold } = await import("./Fold.tsx");
const SRC = fs.readFileSync(new URL("./Fold.tsx", import.meta.url), "utf8");
const draw = (p = {}) => render(h(Fold, { label: "Price years", value: "the last twelve months", ...p }, h("p", null, "Inside")));

test("closed by default, and its summary states its current value", () => {
  const html = draw();
  assert.match(html, /^<details data-look="fold"/);
  assert.ok(!/<details[^>]*\sopen/.test(html));
  const s = words(html.match(/<summary[^>]*>([\s\S]*?)<\/summary>/)[1]);
  assert.equal(s, "+ − Price years: the last twelve months");
  sentenceCase("Price years: the last twelve months", "summary");
});

test("ruled above and below, no box", () => {
  const html = draw();
  assert.match(html, /<details[^>]*class="group border-y border-rule/);
  assert.ok(!/bg-/.test(html), "a fill");
  noMachineLook(html, "Fold");
});

test("opens in place: a native details, its contents after the summary, open when asked", () => {
  const html = draw({ open: true, id: "years", name: "inputs" });
  assert.match(html, /<details id="years" name="inputs" open=""/);
  assert.match(html, /<\/summary><div[^>]*><p>Inside<\/p><\/div><\/details>$/);
});

test("the row is a finger's height, the marker hidden from a screen reader", () => {
  const html = draw();
  assert.match(html, /<summary class="[^"]*min-h-\[44px\]/);
  assert.match(html, /<span aria-hidden="true"[^>]*font-mono/);
});

test("no dash in the markup or the file", () => {
  noDashes(draw(), "markup");
  noDashes(SRC, "Fold.tsx");
});
