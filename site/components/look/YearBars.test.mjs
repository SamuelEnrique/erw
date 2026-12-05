// Chain 820 (session 12801): YearBars drawn to static markup and held to its rules.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/YearBars.test.mjs
// The figures below are shapes for the test, not the warehouse's: no page draws them.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { h, render, words, tags, attr, noDashes, noMachineLook, sentenceCase } from "./testkit.mjs";

const Y = await import("./YearBars.tsx");
const SRC = fs.readFileSync(new URL("./YearBars.tsx", import.meta.url), "utf8");
const bars = [
  { year: "2021", value: 10 }, { year: "2022", value: 12 }, { year: "2023", value: 30 },
  { year: "2024", value: 34 }, { year: "2025", value: 40 }, { year: "2026", value: 38, months: 11 },
];
const draw = (p = {}) => render(h(Y.YearBars, { id: "t", bars, unit: "USD/MWh", label: "Test cost by year", title: "Cost by year, USD/MWh", source: "Source: test shape", ...p }));
const barsOf = (html) => tags(html, "g").map((a) => attr(a, "data-bar")).filter(Boolean);

test("every bar ink but one, and exactly one in cardinal: the last full year by default", () => {
  const html = draw();
  const kinds = barsOf(html);
  assert.deepEqual(kinds, ["ink", "ink", "ink", "ink", "highlight", "hatched"]);
  assert.equal(kinds.filter((k) => k === "highlight").length, 1);
  assert.match(html, /data-year="2025" data-bar="highlight"/);
  assert.equal((html.match(/fill:var\(--color-accent\)/g) ?? []).length, 2, "the cardinal bar and its figure, nothing else");
});

test("a named year is highlighted instead; a partial or unheld year is never", () => {
  assert.match(draw({ highlight: "2023" }), /data-year="2023" data-bar="highlight"/);
  assert.equal(barsOf(draw({ highlight: "2026" })).filter((k) => k === "highlight").length, 1);
  assert.match(draw({ highlight: "2026" }), /data-year="2025" data-bar="highlight"/);
  assert.equal(Y.highlighted([{ year: "2026", value: 3, months: 4 }]), -1);
});

test("the incomplete year is hatched and says so in words on its bar", () => {
  const html = draw();
  assert.match(html, /data-year="2026" data-bar="hatched"><rect[^>]*fill="url\(#t-hatch\)"/);
  assert.match(html, /data-partial-words="1"[^>]*>2026, to date<\/text>/);
  assert.equal(Y.toDate({ year: "2026" }), "2026, to date");
});

// chain 800, session 13130 (laptop audit LA68): a server page names the words of each short year, as only the newest is to date
test("partialSays names a short year's words by year; a year it does not name keeps partialWords", () => {
  const short = [{ year: "2023", value: 30, months: 6 }, ...bars.slice(3)];
  const html = draw({ bars: short, partialSays: { "2023": "2023, 6 of 12 months" } });
  assert.ok(words(html).includes("6 of 12 months"), "the first year's words");
  assert.match(html, /data-partial-words="1"[^>]*>(2026, to date|<tspan[^>]*>2026,<\/tspan><tspan[^>]*>to date<\/tspan>)<\/text>/);
  assert.doesNotMatch(html, />2023, to date</);
});

test("with twelve years the words stand above the figure on two lines, inside the drawing", () => {
  const twelve = Array.from({ length: 12 }, (_, i) => ({ year: String(2015 + i), value: i === 11 ? 12 : 30 + (i % 5) * 2, ...(i === 11 ? { months: 11 } : {}) }));
  const html = render(h(Y.YearBars, { id: "w", bars: twelve, unit: "USD/MWh", label: "L" }));
  const m = html.match(/<text data-partial-words="1" x="([\d.]+)"[^>]*>(<tspan[^>]*>[^<]*<\/tspan>)(<tspan[^>]*>[^<]*<\/tspan>)<\/text>/);
  assert.ok(m, "two lines");
  assert.match(m[2], />2026,<\/tspan>$/);
  assert.match(m[3], /dy="13"[^>]*>to date<\/tspan>$/);
  const half = "to date".length * Y.CHAR / 2;
  assert.ok(Number(m[1]) + half <= Y.W - Y.PAD_X && Number(m[1]) - half >= Y.PAD_X, "inside the drawing");
  assert.deepEqual(Y.twoLines("2026, to date"), ["2026,", "to date"]);
  assert.match(html, /data-year="2026" data-bar="hatched"/);
});

test("each value above its bar, in mono", () => {
  const html = draw();
  const vals = [...html.matchAll(/<text data-value="1"[^>]*style="([^"]*)"[^>]*>([^<]*)</g)];
  assert.deepEqual(vals.map((m) => m[2]), ["10.00", "12.00", "30.00", "34.00", "40.00", "38.00"]);
  for (const m of vals) assert.match(m[1], /font-family:var\(--font-mono\)/);
});

test("no legend, no frame, no grid; the zero line only", () => {
  const html = draw();
  assert.ok(!/legend|data-direct-labels|Incomplete year/i.test(html), "a legend or key");
  assert.equal(tags(html, "line").length, 1, "one line: the zero line");
  assert.match(html, /<line[^>]*stroke:var\(--color-ink\)/);
  assert.ok(!/<rect[^>]*x="0"[^>]*width="760"[^>]*stroke/.test(html), "a frame");
  noMachineLook(html, "YearBars");
});

test("the short note stands where no bar reaches; a long one goes under the chart", () => {
  const html = draw({ note: "Prices rose after 2022" });
  const m = html.match(/<text data-note="chart" x="([\d.]+)"/);
  assert.ok(m, "the note on the chart");
  const g = Y.geometry(bars, (v) => v.toFixed(2), Y.toDate);
  const x = Number(m[1]), w = "Prices rose after 2022".length * Y.CHAR;
  bars.forEach((_, i) => {
    const a = Y.PAD_X + i * g.gw;
    if (a < x + w && a + g.gw > x) assert.ok(g.reach[i] > Y.TOP + 2, `bar ${i} reaches the note`);
  });
  assert.ok(x < 3 * g.gw, "over the short early bars");
  const tall = bars.map((b) => ({ ...b, value: 40 }));
  assert.match(render(h(Y.YearBars, { id: "u", bars: tall, unit: "USD/MWh", label: "L", note: "Every year near the top" })), /data-note="below"/);
  assert.match(draw({ note: "x".repeat(61) }), /data-note="below"/);
});

test("on a phone the brand keeps the drawing 600 px wide and scrolls it: the shape its rule needs", () => {
  // app/tokens.css, the chain 780 rules: figure:not([data-chart-width]) > [data-bars-hover] > svg[role="img"] keeps a
  // min-width of 600px under 640 px, so the 12 px labels of a 760-unit drawing read at about 9.5 px, not under 6
  const html = draw();
  assert.match(html, /^<figure data-look="year-bars"/);
  assert.ok(!/data-chart-width/.test(html), "a measured chart is left out of the rule");
  assert.match(html, /<\/figcaption><div data-bars-hover="1"[^>]*><svg [^>]*role="img"/);
  assert.equal(Y.W, 760);
  assert.ok(12 * 600 / Y.W >= 9);
});

test("values reachable by keyboard and hover, and as a table for a screen reader", () => {
  const html = draw();
  assert.match(html, /data-bars-hover="1"[^>]*role="group"[^>]*tabindex="0"/);
  assert.equal((html.match(/data-hit="1"/g) ?? []).length, 6);
  assert.match(html, /aria-live="polite"/);
  assert.match(html, /<table class="sr-only"[^>]*><caption>Test cost by year<\/caption>/);
  assert.match(html, /<th scope="row">2026<\/th><td>38.00<\/td><td>11<\/td>/);
  assert.match(html, /<svg[^>]*role="img"[^>]*aria-label="Test cost by year"/);
});

test("a year far above the rest is broken and written whole; the others keep their height", () => {
  const uri = [{ year: "2019", value: 36.35 }, { year: "2020", value: 21.82 }, { year: "2021", value: 150.61 }, { year: "2022", value: 62.93 }, { year: "2023", value: 48.69 }];
  const html = render(h(Y.YearBars, { id: "b", bars: uri, unit: "USD/MWh", label: "L" }));
  assert.match(html, /data-year="2021" data-bar="ink" data-broken="1"><rect[^>]*><\/rect><path data-break="1"/);
  assert.match(html, /data-value="1"[^>]*>150.61<\/text>/);
  assert.equal((html.match(/data-broken="1"/g) ?? []).length, 1);
  const g = Y.geometry(uri, (v) => v.toFixed(2), Y.toDate);
  assert.ok(Math.abs(g.cap - 62.93 * 1.25) < 1e-9);
  const h2022 = g.y(0) - g.y(62.93), full = g.y(0) - g.y(g.cap);
  assert.ok(h2022 / full > 0.75, "the next highest keeps most of the height");
  assert.equal(Y.capOf([10, 12, 14]), null);
  assert.ok(!/data-broken/.test(render(h(Y.YearBars, { id: "c", bars: uri, unit: "USD/MWh", label: "L", breaks: false }))));
});

test("a year not held is written so, never drawn as zero", () => {
  const html = render(h(Y.YearBars, { id: "n", bars: [{ year: "2024", value: null }, { year: "2025", value: 5 }], unit: "USD/MWh", label: "L" }));
  assert.match(html, /data-bar="none"><text[^>]*>not held<\/text>/);
  assert.match(html, /<th scope="row">2024<\/th><td>not held<\/td><td>not held<\/td>/, "no months claimed for a year not held");
});

test("a finger's tap opens a year's card as a mouse does", () => {
  const hit = SRC.split("\n").find((l) => l.includes('data-hit="1"'));
  assert.match(hit, /onMouseEnter=\{\(\) => setOn\(i\)\}/);
  assert.match(hit, /onClick=\{\(\) => setOn\(i\)\}/, "a tap");
});

test("sentence case, the source under it, no dash in the markup or the file", () => {
  const html = draw();
  sentenceCase(words(html.match(/<figcaption[^>]*>([^<]*)</)[1]), "title");
  assert.match(html, /<\/table><p data-source="1"[^>]*>Source: test shape<\/p><\/figure>$/);
  noDashes(html, "markup");
  noDashes(SRC, "YearBars.tsx");
  assert.ok(!/#[0-9A-Fa-f]{6}\b/.test(SRC), "a hex color in the component");
});
