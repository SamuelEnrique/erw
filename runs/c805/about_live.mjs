// Chain 805 (session 12410): About's counts and map, before and after the S2/S4/S7/S13/S14 change, on the live catalogue
// (runs/c805/catalogue_live.json) and the registry. Run from site/: node --import ./scripts/alias-register.mjs ../runs/c805/about_live.mjs
import fs from "node:fs";
import { counts, lineage, open } from "../../site/lib/about.ts";
import { PAGES } from "../../site/lib/pages.ts";
import { licenseNeeded, licenseByGrid, licenseByRow } from "../../site/lib/license.ts";

const cat = JSON.parse(fs.readFileSync("../runs/c805/catalogue_live.json", "utf8")).map((r) => ({ ...r, n_rows: Number(r.n_rows) || 0 }));
const text = fs.readFileSync("../warehouse/metadata/sources.csv", "utf8");
const lines = text.split(/\r?\n/).filter(Boolean);
const parse = (line) => { const out = []; let cell = "", q = false; for (let i = 0; i < line.length; i++) { const ch = line[i]; if (q) { if (ch === '"' && line[i + 1] === '"') { cell += '"'; i++; } else if (ch === '"') q = false; else cell += ch; } else if (ch === '"') q = true; else if (ch === ",") { out.push(cell); cell = ""; } else cell += ch; } out.push(cell); return out; };
const head = parse(lines[0]);
const sources = lines.slice(1).map((l) => Object.fromEntries(parse(l).map((v, i) => [head[i], v])));

const before = cat.filter((r) => !licenseNeeded(r.table_name) || licenseByGrid(r.table_name) || licenseByRow(r.table_name));
const after = open(cat);
console.log("before: tables", before.length, "after:", after.length);
console.log("dropped:", before.filter((r) => !after.includes(r)).map((r) => `${r.table_name} (${r.iso})`).join(", "));
const c = counts(cat, sources);
console.log(JSON.stringify(c));
const ids = new Set();
const names = new Set(after.map((r) => r.table_name));
for (const s of sources) if (!s.report.startsWith("news stories") && s.tables.split(";").some((t) => names.has(t.trim())) && s.source.includes(":") && !s.source.startsWith("erw:")) ids.add(s.source.split(":")[0]);
console.log("publishers:", [...ids].sort().join(", "));
const map = lineage(PAGES, cat);
for (const t of map.tools) console.log(t.href, t.label, t.tables.length, t.tables.join(" "));
