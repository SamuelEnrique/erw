// Chain 820 (session 12802): CostTable drawn to static markup and held to its rules.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/CostTable.test.mjs
// The figures below are shapes for the test, not the warehouse's.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { h, render, tags, attr, noDashes, noMachineLook, sentenceCase } from "./testkit.mjs";

const { CostTable, ROW_HEIGHT } = await import("./CostTable.tsx");
const SRC = fs.readFileSync(new URL("./CostTable.tsx", import.meta.url), "utf8");
const columns = [
  { key: "grid", label: "Grid" },
  { key: "zone", label: "Zone" },
  { key: "energy", label: "Market energy, USD/MWh", numeric: true },
  { key: "bad", label: "A bad month, USD/MWh", numeric: true },
];
const rows = [
  { key: "a", cells: { grid: "ERCOT", zone: "North", energy: 41.2, bad: 88.01 } },
  { key: "b", cells: { grid: "CAISO", zone: "NP15", energy: 52.5, bad: null }, highlight: true },
  { key: "c", cells: { grid: "SPP", zone: "South", energy: 30, bad: 61.3 } },
];
const draw = (p = {}) => render(h(CostTable, { columns, rows, caption: "Cost by grid", source: "Source: test shape", ...p }));

test("rows 32 to 36 px tall", () => {
  assert.ok(ROW_HEIGHT >= 32 && ROW_HEIGHT <= 36);
  const trs = tags(draw(), "tr");
  assert.equal(trs.length, 4);
  for (const a of trs) assert.match(attr(a, "class"), /\bh-\[34px\]/);
  // a line of 14 px text at 1.5 leading (21 px) and 6 px above and below fits the row; a wrapped row grows, its lines
  // kept off the rules
  assert.ok(14 * 1.5 + 2 * 6 <= ROW_HEIGHT);
  const cells = [...tags(draw(), "td"), ...tags(draw(), "th").filter((t) => attr(t, "scope") === "row")];
  assert.ok(cells.length > 0);
  for (const a of cells) assert.match(attr(a, "class"), /(^|\s)py-1\.5(\s|$)/);
});

test("one dark rule under the header, light rules between rows, none after the last, no outer border", () => {
  const html = draw();
  const trs = tags(html, "tr").map((a) => attr(a, "class"));
  assert.match(trs[0], /border-b border-ink/);
  assert.match(trs[1], /border-b border-rule/);
  assert.match(trs[2], /border-b border-rule/);
  assert.ok(!/border/.test(trs[3]), "the last row is not ruled");
  assert.equal((html.match(/border-ink/g) ?? []).length, 1);
  for (const t of ["table", "div"]) for (const a of tags(html, t)) assert.ok(!/(^|\s)border(\s|$)/.test(attr(a, "class") ?? ""), `${t} has an outer border`);
});

test("a total row takes the ink rule above it", () => {
  const html = draw({ total: { key: "t", cells: { grid: "All", zone: "", energy: 41.23, bad: 74.66 } } });
  assert.match(html, /<tr data-row="total" class="h-\[34px\] border-t border-ink/);
});

test("no colored header band; the header grey, 12 px, sentence case", () => {
  const html = draw();
  const ths = [...html.matchAll(/<th scope="col" class="([^"]*)">([^<]*)<\/th>/g)];
  assert.equal(ths.length, 4);
  for (const m of ths) {
    assert.ok(m[1].includes("text-muted") && m[1].includes("text-xs"));
    assert.ok(!/bg-(accent|ink|paper)/.test(m[1]), "a band");
    sentenceCase(m[2], "header");
  }
  assert.ok(!/<thead[^>]*class=/.test(html) && !/<tr class="[^"]*bg-/.test(html.split("<tbody>")[0]));
});

test("numbers right-aligned in mono; text left in sans", () => {
  const html = draw();
  const tds = [...html.matchAll(/<td class="([^"]*)">([^<]*|<span[^>]*>[^<]*<\/span>)<\/td>/g)];
  const num = tds.filter((m) => /^\d/.test(m[2]));
  assert.equal(num.length, 5);
  for (const m of num) assert.ok(m[1].includes("text-right") && m[1].includes("font-mono"), m[2]);
  assert.ok(html.includes(">41.20<") && html.includes(">30.00<"));
  const north = tds.find((m) => m[2] === "North");
  assert.ok(north[1].includes("text-left") && north[1].includes("font-sans"));
});

test("the first column the only bold one", () => {
  const html = draw();
  const bold = [...html.matchAll(/class="([^"]*)"/g)].filter((m) => /\bfont-(semibold|bold)\b/.test(m[1]));
  assert.equal(bold.length, 3, "one a body row");
  for (const m of html.matchAll(/<th scope="row" class="([^"]*)"/g)) {
    assert.match(m[1], /font-semibold/);
    // the brand's `.brand-a .font-sans` sets weight 400 and outranks font-semibold: the first column never takes it
    assert.ok(!/(^|\s)font-sans(\s|$)/.test(m[1]), "font-sans would undo the bold");
    // the brand's first-column rule (min-width 5.5em) outranks a plain class: the widths carry the important mark
    assert.match(m[1], /(^|\s)min-w-\[12ch\]!(\s|$)/);
    assert.match(m[1], /(^|\s)sm:min-w-\[24ch\]!(\s|$)/);
  }
  for (const m of html.matchAll(/<td class="([^"]*)"/g)) assert.ok(!/font-(semibold|bold)/.test(m[1]));
});

test("a scroll box at phone width, the first column held in place, a name for the box", () => {
  const html = draw();
  assert.match(html, /<div role="region" aria-label="Cost by grid" tabindex="0"[^>]*class="overflow-x-auto"/);
  assert.ok(!/<table[^>]*whitespace-nowrap/.test(html), "words wrap");
  for (const m of html.matchAll(/<td class="([^"]*)">\d/g)) assert.match(m[1], /whitespace-nowrap/, "a figure on one line");
  for (const m of html.matchAll(/<th scope="row" class="([^"]*)"/g)) assert.match(m[1], /max-w-\[32ch\]/, "the first column capped");
  for (const m of html.matchAll(/<th scope="row" class="([^"]*)"/g)) assert.match(m[1], /sticky left-0/);
});

test("a row of words spans the figure columns, left in sans", () => {
  const html = draw({ rows: [...rows, { key: "cap", cells: { grid: "Capacity charges" }, wide: "no public figure" }] });
  // chain 800, session 13130 (laptop audit LA67): the words sit in a block held to 68 characters a line inside the cell,
  // so the pin reads the block; the cell's own classes are as they were
  assert.match(html, /<th scope="row"[^>]*>Capacity charges<\/th><td colSpan="3" data-wide="1" class="min-w-\[24ch\] py-1.5 pl-6 text-left font-sans"><div data-wide-measure="1" class="max-w-\[68ch\]">no public figure<\/div><\/td><\/tr>/);
});

test("a cell not held says so in grey, never a dash; the highlighted row on fog", () => {
  const html = draw();
  assert.match(html, /<span class="font-sans! text-muted">not held<\/span>/);
  assert.match(html, /<tr data-row="body" class="h-\[34px\] border-b border-rule bg-paper"/);
  noMachineLook(html, "CostTable");
  noDashes(html, "markup");
  noDashes(SRC, "CostTable.tsx");
  assert.ok(!/#[0-9A-Fa-f]{6}\b/.test(SRC));
});
