// Chain 820 (session 12802): HeadlineFigure drawn to static markup and held to its rules.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/HeadlineFigure.test.mjs
// The figures below are shapes for the test, not the warehouse's.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { h, render, words, noDashes, noMachineLook, sentenceCase } from "./testkit.mjs";

const { HeadlineFigure, MAX_SECONDARY } = await import("./HeadlineFigure.tsx");
const SRC = fs.readFileSync(new URL("./HeadlineFigure.tsx", import.meta.url), "utf8");
const sec = [
  { value: "61.20", unit: "USD/MWh", label: "A bad month, the worst tenth" },
  { value: "0.0482", unit: "USD", label: "Power per GPU-hour" },
  { value: "9.99", label: "A third figure" },
];
const SENT = "A 100 MW flat load in ERCOT North paid this for energy over the last twelve months.";
const draw = (p = {}) => render(h(HeadlineFigure, { value: "47.80", unit: "USD/MWh", label: "Market energy, last twelve months", secondary: sec, sentence: SENT, ...p }));

test("one figure, very large, serif and cardinal; its unit beside it in ink", () => {
  const html = draw();
  const v = html.match(/<span data-headline-value="1" class="([^"]*)">47.80<\/span>/);
  assert.ok(v);
  for (const c of ["font-serif", "text-accent", "sm:text-[64px]"]) assert.ok(v[1].split(" ").includes(c), c);
  const u = html.match(/<span data-headline-unit="1" class="([^"]*)">USD\/MWh<\/span>/);
  assert.ok(u && u[1].includes("text-ink") && !u[1].includes("text-accent"));
  assert.equal((html.match(/text-accent/g) ?? []).length, 1, "cardinal once");
});

test("at most two secondary figures, in mono, each with a one-line label", () => {
  const html = draw();
  assert.equal(MAX_SECONDARY, 2);
  assert.equal((html.match(/data-secondary="1"/g) ?? []).length, 2);
  assert.ok(!html.includes("A third figure"));
  const dds = [...html.matchAll(/<dd class="([^"]*)">([^<]*)/g)];
  assert.deepEqual(dds.map((m) => m[2]), ["61.20", "0.0482"]);
  for (const m of dds) assert.ok(m[1].includes("font-mono"));
  for (const m of html.matchAll(/<dt class="([^"]*)">([^<]*)<\/dt>/g)) {
    assert.ok(m[1].includes("whitespace-nowrap"), "a label on one line");
    sentenceCase(m[2], "label");
  }
});

test("one sentence under it, at most 68 characters a line", () => {
  const html = draw();
  assert.match(html, /<p data-headline-sentence="1" class="[^"]*max-w-\[68ch\][^"]*">A 100 MW/);
  assert.equal((html.match(/data-headline-sentence/g) ?? []).length, 1);
  sentenceCase(words(html.match(/data-headline-sentence="1"[^>]*>([^<]*)/)[1]), "sentence");
});

test("no box: no border, no fill, no rounded corner, no shadow", () => {
  const html = draw();
  assert.ok(!/class="[^"]*\b(border|bg-)/.test(html), "a border or a fill");
  noMachineLook(html, "HeadlineFigure");
});

test("the figure's label is shown over it, first, as the secondary labels are; without secondaries or sentence nothing empty is drawn", () => {
  const html = render(h(HeadlineFigure, { value: "47.80", unit: "USD/MWh", label: "Market energy" }));
  assert.match(html, /<p class="m-0"><span data-headline-label="1" class="mb-1 block text-xs text-muted">Market energy<\/span><span data-headline-value="1"[^>]*>47.80<\/span>/);
  assert.ok(!/sr-only/.test(html), "the label is not hidden");
  assert.ok(!/aria-label/.test(html), "no name on a paragraph");
  assert.ok(!html.includes("<dl") && !html.includes("data-headline-sentence"));
});

test("the source line under the figures, last, in the captions grey", () => {
  const html = draw({ source: "Source: ercot_zone_prices_history" });
  assert.match(html, /<p data-source="1" class="[^"]*text-xs text-muted">Source: ercot_zone_prices_history<\/p><\/div>$/);
});

test("the figure carries the page's check key when given", () => {
  assert.match(draw({ stat: "l12_per" }), /<span data-headline-value="1" data-stat="l12_per" class="[^"]*">47.80<\/span>/);
});

test("no dash in the markup or the file, no hex color", () => {
  noDashes(draw(), "markup");
  noDashes(SRC, "HeadlineFigure.tsx");
  assert.ok(!/#[0-9A-Fa-f]{6}\b/.test(SRC));
});
