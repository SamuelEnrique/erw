// Chain 800 (session 14000): WarehouseCounts drawn to static markup and held to its rules.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/WarehouseCounts.test.mjs
// The figures below are shapes for the test, not the warehouse's.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { h, render, words, noDashes } from "./testkit.mjs";

const { WarehouseCounts } = await import("./WarehouseCounts.tsx");
const SRC = fs.readFileSync(new URL("./WarehouseCounts.tsx", import.meta.url), "utf8");
const status = { generated: "2026-12-05 16:39 UTC", all: { tables: 700, rows: 123456789 }, public: { tables: 600, rows: 98765432 } };
const site = { tables: 90, rows: 1234567 };

test("the whole warehouse leads, from the status file; the site's tools follow, smaller", () => {
  const html = render(h(WarehouseCounts, { status, site }));
  const w = words(html);
  assert.ok(w.indexOf("123,456,789") < w.indexOf("The site's tools read"), "warehouse first");
  for (const s of ["Rows in the warehouse", "123,456,789", "700", "600 tables, 98,765,432 rows", "90", "1,234,567", "generated 2026-12-05 16:39 UTC"]) assert.ok(w.includes(s), s);
  assert.equal((html.match(/text-accent/g) ?? []).length, 1, "cardinal once: the warehouse's rows");
});

test("a status file not read shows no warehouse figure and says so; a catalogue not read the same", () => {
  const w = words(render(h(WarehouseCounts, { status: null, site: null })));
  assert.ok(w.includes("status file was not read"));
  assert.ok(w.includes("live catalogue was not read"));
  assert.ok(!/\d/.test(w), "no figure invented");
});

test("no figure is typed in the part; no long dash", () => {
  assert.ok(!/\b\d{2,3},\d{3}\b/.test(SRC), "no typed count");
  noDashes(SRC, "WarehouseCounts.tsx");
  noDashes(render(h(WarehouseCounts, { status, site })), "markup");
});
