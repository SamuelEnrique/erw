// Energy Research Warehouse (ERW) site, chain 1010, item LIB-07: the status file's rows as the bundle reads them, and
// the counts part drawn with them. The figures below are shapes for the test, not the warehouse's. No build, no network.
//   node --import ./scripts/tsx-register.mjs scripts/test-c1010-lib07.mjs
import assert from "node:assert/strict";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const { parseStatus } = await import("./warehouse-status.mjs");
const { WarehouseCounts } = await import("../components/look/WarehouseCounts.tsx");

const head = "# ERW status\n\nGenerated 2026-12-29 17:10 UTC by `warehouse/metadata/build_status.py`.\n\n## Tables\n\n| | Tables | Rows |\n|---|---|---|\n";
const words = (html) => html.replace(/<[^>]+>/g, "").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ");

// 1. a status file as the builder writes it since this item: Public by the verdict, the row of the tables that wait
const now = parseStatus(`${head}| All | 700 | 9,000 |\n| Public | 500 | 6,000 |\n| Waiting, not shown | 80 | 1,000 |\n| Internal (never shown publicly) | 120 | 2,000 |\n\n80 more wait for a publisher's permission and are not shown (7 of them for the publisher's terms to be read).\n`);
assert.deepEqual(now, { generated: "2026-12-29 17:10 UTC", all: { tables: 700, rows: 9000 }, public: { tables: 500, rows: 6000 }, waiting: { tables: 80, rows: 1000, unread: 7 } });
const drawn = words(renderToStaticMarkup(h(WarehouseCounts, { status: now, site: null })));
assert.ok(drawn.includes("500 tables, 6,000 rows"), drawn);
assert.ok(drawn.includes("80 more wait for a publisher's permission and are not shown (7 of them for the publisher's terms to be read)."), drawn);

// 2. none waits for a read: the sentence without its bracket
const noRead = parseStatus(`${head}| All | 700 | 9,000 |\n| Public | 500 | 6,000 |\n| Waiting, not shown | 80 | 1,000 |\n| Internal (never shown publicly) | 120 | 2,000 |\n\n80 more wait for a publisher's permission and are not shown.\n`);
assert.equal(noRead.waiting.unread, 0);
const plain = words(renderToStaticMarkup(h(WarehouseCounts, { status: noRead, site: null })));
assert.ok(plain.includes("80 more wait for a publisher's permission and are not shown."), plain);
assert.ok(!plain.includes("of them"), plain);

// 3. a status file written before this item (no such row): read as before, and no sentence is invented
const old = parseStatus(`${head}| All | 700 | 9,000 |\n| Public | 580 | 7,000 |\n| Internal (never shown publicly) | 120 | 2,000 |\n`);
assert.deepEqual(old, { generated: "2026-12-29 17:10 UTC", all: { tables: 700, rows: 9000 }, public: { tables: 580, rows: 7000 } });
assert.ok(!words(renderToStaticMarkup(h(WarehouseCounts, { status: old, site: null }))).includes("more wait"));

// 4. a file that cannot be read as a status file: null, as before
assert.equal(parseStatus("# something else\n"), null);

console.log("ok   the status file's row of the tables that wait is read, and the counts part prints its sentence");
