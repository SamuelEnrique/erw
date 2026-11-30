// Session 11415 (chain 770, part D), finding 2 of docs/reviews/allgrids-model-audit-2026-11-28.md: the regions section
// of the All grids tab blanked a count of a table the site holds for a license, yet sorted by it and printed it in the
// CSV. On the tests' fixture (tests/fixtures/siting_regions: MADE-UP values; the datacenter counts carried as if shown,
// as the builder's first files of 28 November carried them) the table sorted by "Facilities held" must keep the
// file's order, and the CSV must hold no figure there. Then the files of the head: the CSV and every sort as before.
//   node --import ./scripts/tsx-register.mjs scripts/test-audit-allgrids-2.mjs
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FIXTURE = path.join(HERE, "..", "..", "tests", "fixtures", "siting_regions");
const L = await import("../app/cost-of-power/regions.ts");
const S = await import("../app/cost-of-power/RegionsSection.tsx");
const D = await import("../app/cost-of-power/regionsdata.ts");

let n = 0, failed = 0;
const ok = (c, what) => { n += 1; if (!c) { failed += 1; console.log(`FAIL ${what}`); } };
const rowIds = (html) => [...html.matchAll(/<tr[^>]*data-sr-row="([^"]+)"/g)].map((m) => m[1]);

process.env.ERW_SITING_REGIONS_DIR = FIXTURE;
const got = D.loadRegions();
ok(got.state === "files", "the fixture is read");
const KEY = "datacenters.facilities_n";
const ci = L.colIndex(got.table, KEY);
ok(got.table.rows.some((r) => typeof r.v[ci] === "number"), "the fixture carries a datacenter count as if shown (the case)");
const fileOrder = got.index.places.map((p) => p.id);
const sorted = renderToStaticMarkup(h(S.RegionsSection, { q: { view: "allgrids", srsort: KEY } }));
ok(JSON.stringify(rowIds(sorted)) === JSON.stringify(fileOrder), `sorted by a held column the rows keep the file's order (${rowIds(sorted).join(", ")})`);
const shown = S.shownTable(got.table, got.index);
const c = L.choiceOf({ view: "allgrids", srsort: KEY }, shown, got.index);
const csv = L.tableCsv(shown, L.rowsShown(shown, c), L.colsDrawn(shown, c), "/cost-of-power?view=allgrids#regions");
// a CSV line split at its commas outside quotes (a place's name may hold a comma)
const cells = (l) => { const out = []; let cur = "", q = false; for (const ch of l) { if (ch === '"') q = !q; else if (ch === "," && !q) { out.push(cur); cur = ""; } else cur += ch; } out.push(cur); return out; };
const lines = csv.split("\n").filter((l) => l && !l.startsWith("#")).map(cells);
const head = lines[0], at = head.indexOf(KEY);
ok(at > 0 && lines.slice(1).every((l) => l[at] === "" && l[at + 1] === "license needed"), `the CSV holds no figure of the held column, and says license needed beside it (${lines.slice(1).map((l) => `${l[at]}|${l[at + 1]}`).join(" ")})`);
ok(shown.rows.every((r) => r.v[ci] === null && r.cell?.[String(ci)]?.held?.startsWith("license needed: the site holds datacenter_facilities")), "the table the section reads holds the count as held, with the site's words");

// the files of the head: nothing a reader sees moves
delete process.env.ERW_SITING_REGIONS_DIR;
const real = D.loadRegions();
if (real.state === "files") {
  const same = S.shownTable(real.table, real.index);
  ok(JSON.stringify(same.rows) === JSON.stringify(real.table.rows), "on the data machine's files every row is as the file writes it (no cell is held by the site alone)");
}
console.log(failed ? `${failed} of ${n} checks failed` : `ok: ${n} checks of finding 2 (a held count neither sorts nor downloads)`);
process.exitCode = failed ? 1 : 0;
