// Chain 820 (session 12802): SentenceInputs drawn to static markup and held to its rules.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/SentenceInputs.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { h, render, tags, attr, words, noDashes, noMachineLook, sentenceCase } from "./testkit.mjs";

const { SentenceInputs } = await import("./SentenceInputs.tsx");
const SRC = fs.readFileSync(new URL("./SentenceInputs.tsx", import.meta.url), "utf8");
const parts = [
  "A ",
  { kind: "number", name: "mw", label: "Load, MW", value: 100, min: 1 },
  " MW load running ",
  { kind: "select", name: "run", label: "How it runs", value: "flat", options: [{ value: "flat", label: "flat" }, { value: "flex", label: "flexible" }] },
  " in ",
  { kind: "select", name: "node", label: "Price node", value: "hb_north", options: [{ value: "hb_north", label: "ERCOT North" }, { value: "np15", label: "CAISO NP15" }] },
];
const draw = (p = {}) => render(h(SentenceInputs, { parts, label: "Your load", submit: "Show the cost", ...p }));

test("the underlined words are real selects and inputs", () => {
  const html = draw();
  assert.equal(tags(html, "select").length, 2);
  assert.equal(tags(html, "input").length, 1);
  for (const a of [...tags(html, "select"), ...tags(html, "input")]) assert.match(attr(a, "class"), /border-b-2 border-accent/);
  assert.match(html, /<option value="hb_north" selected="">ERCOT North<\/option>/);
  const inp = tags(html, "input")[0];
  assert.deepEqual([attr(inp, "id"), attr(inp, "name"), attr(inp, "type"), attr(inp, "value")], ["sentence-mw", "mw", "number", "100"]);
});

test("each control has a label a screen reader reads, in sentence case", () => {
  const html = draw();
  for (const a of [...tags(html, "select"), ...tags(html, "input")]) {
    const id = attr(a, "id");
    const m = html.match(new RegExp(`<label for="${id}" class="sr-only">([^<]*)</label>`));
    assert.ok(m, `no label for ${id}`);
    sentenceCase(m[1], id);
  }
});

test("a headline sentence: serif, ink, at most 68 characters a line; reads as a sentence", () => {
  const html = draw();
  const pc = attr(tags(html, "p")[0], "class").split(" ");
  for (const c of ["max-w-[68ch]", "font-serif", "text-ink"]) assert.ok(pc.includes(c), c);
  const w = words(html.replace(/<option[^>]*>[^<]*<\/option>/g, ""));
  assert.ok(w.startsWith("A Load, MW MW load running How it runs in Price node"), w);  // the words, each control by its label
  sentenceCase("A 100 MW load running flat in ERCOT North", "sentence");
});

test("controls a finger's height; one cardinal button for a reader without script; none when asked", () => {
  const html = draw();
  for (const a of [...tags(html, "select"), ...tags(html, "input")]) assert.match(attr(a, "class"), /\bh-11\b/);
  for (const a of tags(html, "select")) assert.match(attr(a, "class"), /\[field-sizing:content\]/, "a select as wide as its word");
  for (const a of tags(html, "select")) assert.match(attr(a, "class"), /(^|\s)max-w-full(\s|$)/, "never wider than the line on a phone");
  const b = tags(html, "button");
  assert.equal(b.length, 1);
  assert.match(attr(b[0], "class"), /bg-accent.*min-h-\[44px\]|min-h-\[44px\].*bg-accent/);
  assert.equal(tags(draw({ submit: null }), "button").length, 0);
});

test("a GET form named for a screen reader; no box", () => {
  const html = draw();
  assert.match(html, /^<form data-look="sentence-inputs" aria-label="Your load" method="get">/);
  noMachineLook(html, "SentenceInputs");
});

test("a chosen word redraws at once, a typed figure waits for the form; more inputs sit in the same form", () => {
  const html = render(h(SentenceInputs, { parts, label: "Your load", onChange: () => {}, onSubmit: () => {} }, h("p", null, "More")));
  const inp = tags(html, "input")[0];
  assert.equal(attr(inp, "value"), "100");
  assert.ok(!/<input[^>]*onChange/.test(html));
  assert.match(html, /<option value="flat" selected="">flat<\/option>/);
  assert.match(html, /<\/p><div data-sentence-more="1" class="mt-3 max-w-\[68ch\]"><p>More<\/p><\/div><button type="submit"/);
});

test("no dash in the markup or the file", () => {
  noDashes(draw(), "markup");
  noDashes(SRC, "SentenceInputs.tsx");
  assert.ok(!/#[0-9A-Fa-f]{6}\b/.test(SRC));
});
