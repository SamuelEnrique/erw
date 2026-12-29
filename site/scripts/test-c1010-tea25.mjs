// Energy Research Warehouse (ERW) site, chain 1010, item TEA-25: the words under the daily chart, chosen by the
// record's own source. Reads the stored records of docs/digest/charts as the bundle does; no build, no network.
//   node --import ./scripts/alias-register.mjs scripts/test-c1010-tea25.mjs
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const { chartFrom, drawnFrom, WATCH_WORDS, SCANNER_WORDS } = await import("../lib/chartfrom.ts");

const dir = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "..", "docs", "digest", "charts");
// the bundle's own line (site/scripts/build-content.mjs): the record's source is carried as "from"
const bundled = (r) => ({ from: r.source ?? "", source: r.flag?.source ?? "", rule: r.flag?.rule ?? "" });
const record = (day) => bundled(JSON.parse(fs.readFileSync(path.join(dir, `${day}.json`), "utf8")));

// 1. the record of 24 December 2026: a watch day
const dec24 = record("2026-12-24");
assert.equal(chartFrom(dec24), "watch");
assert.equal(drawnFrom(dec24), WATCH_WORDS);
assert.equal(WATCH_WORDS, "the scanner had no new flag, so this is the largest change on a fixed watch list");

// 2. every stored record: a watch day gets the watch words, a scanner day the scanner's, and none is left unnamed
let watch = 0, scanner = 0;
for (const f of fs.readdirSync(dir).filter((x) => /^\d{4}-\d{2}-\d{2}\.json$/.test(x))) {
  const c = record(f.slice(0, 10));
  const from = chartFrom(c);
  assert.ok(from === "watch" || from === "scanner", f);
  assert.equal(drawnFrom(c), from === "watch" ? WATCH_WORDS : SCANNER_WORDS, f);
  if (from === "watch") { watch += 1; assert.equal(c.rule, "", f); } else { scanner += 1; assert.notEqual(c.rule, "", f); }
}
assert.ok(watch > 0 && scanner > 0);

// 3. a bundle built before this item (no "from"), or no record: the words the page had
assert.equal(chartFrom({}), "");
assert.equal(chartFrom(null), "");
assert.equal(drawnFrom({}), SCANNER_WORDS);
assert.equal(SCANNER_WORDS, "the scanner's strongest flag of the day");

console.log(`ok   the words under the daily chart follow the record's source (${watch} watch days, ${scanner} scanner days held)`);
