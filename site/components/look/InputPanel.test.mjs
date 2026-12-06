// Chain 820 (session 12802): InputPanel drawn to static markup and held to its rules.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/InputPanel.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { h, render, tags, attr, inner, words, noDashes, noMachineLook, sentenceCase } from "./testkit.mjs";

const { InputPanel, Field, Select, NumberInput, InputsAndResults } = await import("./InputPanel.tsx");
const { Fold } = await import("./Fold.tsx");
const SRC = fs.readFileSync(new URL("./InputPanel.tsx", import.meta.url), "utf8");
const nodes = Array.from({ length: 12 }, (_, i) => ({ value: `n${i}`, label: `Node ${i}` }));
const panel = () => render(h(InputPanel, { title: "Your load", submit: "Show the cost" },
  h(Field, { id: "mw", label: "Load, MW" }, h(NumberInput, { id: "mw", name: "mw", defaultValue: 100 })),
  h(Field, { id: "run", label: "How it runs" }, h(Select, { id: "run", name: "run", defaultValue: "flat", options: [{ value: "flat", label: "Flat" }, { value: "flex", label: "Flexible" }] })),
  h(Fold, { label: "Price node", value: "ERCOT North hub" }, h(Field, { id: "node", label: "Node" }, h(Select, { id: "node", name: "node", options: nodes }))),
));

test("a left fog panel: fog, a rule-colored edge, square", () => {
  const html = panel();
  const form = tags(html, "form")[0];
  assert.match(html, /^<form data-look="input-panel" aria-label="Your load"/);
  assert.equal(attr(form, "method"), "get");
  assert.match(attr(form, "class"), /border border-rule bg-paper p-4/);
  noMachineLook(html, "InputPanel");
});

test("every field has a label tied to it, in sentence case", () => {
  const html = panel();
  const ids = [...tags(html, "input"), ...tags(html, "select")].map((a) => attr(a, "id"));
  assert.deepEqual(ids.sort(), ["mw", "node", "run"]);
  for (const id of ids) {
    const m = html.match(new RegExp(`<label for="${id}"[^>]*>([^<]*)</label>`));
    assert.ok(m, `no label for ${id}`);
    sentenceCase(m[1], `label ${id}`);
  }
});

test("each field at least 44 px tall, the button too", () => {
  const html = panel();
  for (const a of [...tags(html, "input"), ...tags(html, "select"), ...tags(html, "button")]) assert.match(attr(a, "class"), /\bmin-h-\[44px\]/);
});

test("a long list sits in a Fold that says its value while closed", () => {
  const html = panel();
  assert.match(html, /<details data-look="fold"[^>]*>[\s\S]*Price node:[\s\S]*ERCOT North hub[\s\S]*<select id="node"/);
  assert.equal(tags(html, "option").length, 14);
});

test("one primary button, in cardinal, the last thing in the panel", () => {
  const html = panel();
  const b = tags(html, "button");
  assert.equal(b.length, 1);
  assert.match(attr(b[0], "class"), /\bbg-accent\b/);
  assert.equal(attr(b[0], "type"), "submit");
  assert.match(html, /Show the cost<\/button><\/form>$/);
  assert.equal((html.match(/bg-accent/g) ?? []).length, 1);
});

test("the title in the serif, and left to a screen reader when asked", () => {
  assert.match(panel(), /<h2 class="[^"]*font-serif[^"]*">Your load<\/h2>/);
  const html = render(h(InputPanel, { title: "Your load", submit: "Show", showTitle: false }, null));
  assert.ok(!html.includes("<h2") && html.includes('aria-label="Your load"'));
});

test("inputs at the left, results at the right, one column on a phone", () => {
  const html = render(h(InputsAndResults, { inputs: h("form", null) }, h("p", null, "Result")));
  assert.match(html, /class="grid gap-8 lg:grid-cols-\[320px_minmax\(0,1fr\)\]"><div><form><\/form><\/div><div[^>]*><p>Result<\/p>/);
});

// session 14502: /thesis as a reviewer reads it puts the results over the inputs on a phone
test("resultsFirst puts the results over the inputs in a phone's one column, and each class list is whole", () => {
  const html = render(h(InputsAndResults, { inputs: h("form", null), resultsFirst: true }, h("p", null, "Result")));
  assert.match(html, /<div class="order-2 lg:order-none"><form><\/form><\/div><div class="order-1 flex min-w-0 flex-col gap-12 lg:order-none"><p>Result<\/p>/);
  // a class name joined to a template expression is not read by the stylesheet's scan (the results lost their gap so)
  assert.ok(!/[a-z0-9\]]\$\{/.test(SRC));
});

test("no visible grey paragraph, no dash in the markup or the file", () => {
  const html = panel();
  assert.equal(inner(html, "p").length, 0);
  noDashes(html, "markup");
  noDashes(SRC, "InputPanel.tsx");
  assert.ok(!/#[0-9A-Fa-f]{6}\b/.test(SRC));
  assert.ok(words(html).length > 0);
});
