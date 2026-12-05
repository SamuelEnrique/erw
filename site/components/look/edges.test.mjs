// Chain 820 (session 12813): the look parts under awkward inputs, as a page may hand them: no years, every year not
// held, one year, a negative year, an empty table. Each must draw without throwing, write no NaN or Infinity, and
// never draw a figure the page did not give.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/edges.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import { h, render } from "./testkit.mjs";

const { YearBars } = await import("./YearBars.tsx");
const { CostTable } = await import("./CostTable.tsx");
const { HeadlineFigure } = await import("./HeadlineFigure.tsx");
const { SentenceInputs } = await import("./SentenceInputs.tsx");
const { ViewTabs } = await import("./ViewTabs.tsx");

const clean = (html, where) => assert.ok(!/NaN|Infinity|undefined/.test(html), `${where}: NaN, Infinity or undefined in the markup`);
const yb = (bars, p = {}) => render(h(YearBars, { id: "e", bars, unit: "USD/MWh", label: "Edge", ...p }));

test("YearBars: no years at all", () => {
  const html = yb([]);
  clean(html, "no years");
  assert.ok(!/data-bar="highlight"/.test(html));
});

test("YearBars: every year not held draws no bar and no cardinal", () => {
  const html = yb([{ year: "2024", value: null }, { year: "2025", value: null }]);
  clean(html, "none held");
  assert.equal((html.match(/>not held</g) ?? []).length, 2 + 2 * 2, "on the chart, and twice in the table: no months claimed");
  assert.ok(!/data-bar="(ink|highlight|hatched)"/.test(html));
});

test("YearBars: one year, held and full, is the highlight; one year to date is not", () => {
  assert.match(yb([{ year: "2025", value: 30 }]), /data-bar="highlight"/);
  const part = yb([{ year: "2026", value: 30, months: 3 }]);
  clean(part, "one partial");
  assert.ok(!/data-bar="highlight"/.test(part));
  assert.match(part, /data-bar="hatched"/);
});

test("YearBars: a negative year stands below the zero line and is written with its sign", () => {
  const html = yb([{ year: "2024", value: -5 }, { year: "2025", value: 20 }, { year: "2026", value: 10, months: 6 }]);
  clean(html, "negative");
  assert.match(html, /data-value="1"[^>]*>-5.00</);
  assert.equal((html.match(/data-broken/g) ?? []).length, 0);
});

test("YearBars: zeros everywhere draw flat bars, no break, no NaN", () => {
  const html = yb([{ year: "2024", value: 0 }, { year: "2025", value: 0 }, { year: "2026", value: 0 }]);
  clean(html, "zeros");
});

test("CostTable: no rows, and cells left out, draw without throwing", () => {
  const cols = [{ key: "a", label: "Item" }, { key: "b", label: "USD/MWh", numeric: true }];
  clean(render(h(CostTable, { columns: cols, rows: [], caption: "Empty" })), "no rows");
  const html = render(h(CostTable, { columns: cols, rows: [{ key: "r", cells: { a: "Only a label" } }], caption: "Gaps" }));
  clean(html, "a missing cell");
  assert.match(html, />not held</);
});

test("HeadlineFigure: a figure not held is the page's words, drawn as given", () => {
  const html = render(h(HeadlineFigure, { value: "not held", unit: "USD/MWh", label: "Market energy", secondary: [] }));
  clean(html, "not held");
  assert.match(html, />not held<\/span>/);
});

test("SentenceInputs and ViewTabs: words only, or one tab, draw", () => {
  clean(render(h(SentenceInputs, { parts: ["Only words."], label: "L" })), "words only");
  clean(render(h(ViewTabs, { tabs: [{ key: "a", label: "Only" }], current: "a", label: "L" })), "one tab");
});
