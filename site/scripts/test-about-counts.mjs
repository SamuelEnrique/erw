// Energy Research Warehouse (ERW) site, chain 805 (session 12410): window 3's hostile read S2, S4, S7, S13 and S14 on
// /about, checked on the repository's own catalogue (warehouse/metadata/coverage.csv, its public rows standing in for
// the live catalogue) and source registry (warehouse/metadata/sources.csv). Prints the counts the page would show.
//   node --import ./scripts/alias-register.mjs scripts/test-about-counts.mjs
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { counts, lineage, open, publisherOf } from "../lib/about.ts";
import { PAGES } from "../lib/pages.ts";

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "..");
function csv(file) {
  const text = fs.readFileSync(path.join(root, file), "utf8").split(/\r?\n/).filter((l) => l && !l.startsWith("#")).join("\n");
  const rows = []; let row = [], cell = "", q = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (q) { if (ch === '"' && text[i + 1] === '"') { cell += '"'; i++; } else if (ch === '"') q = false; else cell += ch; }
    else if (ch === '"') q = true; else if (ch === ",") { row.push(cell); cell = ""; } else if (ch === "\n") { row.push(cell); rows.push(row); row = []; cell = ""; } else cell += ch;
  }
  row.push(cell); rows.push(row);
  const [head, ...body] = rows;
  return body.map((r) => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ""])));
}

let failed = 0;
const check = (ok, what) => { if (!ok) { failed++; console.error("FAIL:", what); } };

const cat = csv("warehouse/metadata/coverage.csv").filter((r) => r.license === "public")
  .map((r) => ({ ...r, table_name: r.table, n_rows: Number(r.n_rows) || 0, iso: r.iso || null, tier: r.tier || null }));
const sources = csv("warehouse/metadata/sources.csv");
const kept = new Set(open(cat).map((r) => r.table_name));

for (const t of ["isone_dam_zone_prices", "nyiso_rtm_zone_prices"]) if (cat.some((r) => r.table_name === t)) check(!kept.has(t), `${t}, every row a held grid's, is not counted`);
for (const t of ["iso_rtm_hub_prices", "eia930_all_demand"]) check(kept.has(t), `${t} is counted`);
check(publisherOf("caiso:PRC_INTVL_LMP") === "caiso" && publisherOf("eia930:x") === "eia" && publisherOf("Bloomberg") === null, "publishers by prefix");

const c = counts(cat, sources);
const spellings = new Set(sources.filter((x) => (x.tables ?? "").split(";").some((t) => kept.has(t.trim())) && publisherOf(x.source) && publisherOf(x.source) !== "erw").map((x) => x.publisher)).size;
check(c.publishers > 5 && c.publishers < spellings, `each outside publisher counted once, not once a spelling (${c.publishers} of ${spellings} names)`);
check(c.reports >= c.publishers, "reports at least publishers");
check(c.derived > 0 && c.modelRead >= 0 && c.derived + c.modelRead < c.tables, "derived and model-read are parts of the whole");

const map = lineage(PAGES, cat);
const cop = map.tools.find((t) => t.href === "/cost-of-power");
check(!cop || cop.label === "Datacenters", `the map uses the menu's name (${cop?.label})`);
const grid = map.tools.find((t) => t.href === "/grid");
for (const t of ["carbon_intensity_daily", "eia930_daily_interchange", "eia930_event_hourly_interchange", "eia930_daily_demand"])
  check(grid?.tables.includes(t), `/grid's map names ${t}`);

console.log(`tables ${c.tables}, rows ${c.rows}, outside publishers ${c.publishers}, reports ${c.reports}, derived ${c.derived}, model-read ${c.modelRead}`);
if (failed) { console.error(`${failed} failed`); process.exit(1); }
console.log("ok: About's counts and map");
