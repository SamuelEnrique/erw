// Chain 1001 (session 43000): the edition strip's two numbers, counted from main's newest coverage by the rule tables.json was counted by (lib/about.ts open, lib/license.ts licenseNeeded; docs/state/c985/tools/design_final_data.mjs).
//   git show origin/main:warehouse/metadata/coverage.csv > <file>, then from site: node --import ./scripts/tsx-register.mjs ../docs/state/c1001/tools/count_now.mjs <file> <the day of that commit, YYYY-MM-DD>
import fs from "node:fs";
import { open } from "../../../../site/lib/about.ts"; import { licenseNeeded } from "../../../../site/lib/license.ts";
const [file, day] = process.argv.slice(2); if (!/^\d{4}-\d\d-\d\d$/.test(day ?? "")) throw new Error("the commit's day, YYYY-MM-DD");
const lines = (t) => { const all = []; let row = [], v = "", q = false; for (let i = 0; i < t.length; i += 1) { const c = t[i]; if (q) { if (c === '"' && t[i + 1] === '"') { v += '"'; i += 1; } else if (c === '"') q = false; else v += c; } else if (c === '"') q = true; else if (c === ",") { row.push(v); v = ""; } else if (c === "\n") { row.push(v); all.push(row); row = []; v = ""; } else if (c !== "\r") v += c; } if (v || row.length) { row.push(v); all.push(row); } return all; };
const [head, ...body] = lines(fs.readFileSync(file, "utf8").replace(/^#.*\r?\n/gm, "")), rows = body.filter((r) => r.length === head.length).map((r) => Object.fromEntries(head.map((h, i) => [h, r[i]])));
const listed = open(rows.map((r) => ({ ...r, table_name: r.table, n_rows: Number(r.n_rows) }))).filter((r) => !licenseNeeded(r.table_name)), n = listed.reduce((s, r) => s + r.n_rows, 0);
if (listed.length < 500 || !Number.isFinite(n)) throw new Error(`${listed.length} tables, ${n} rows`);
fs.writeFileSync("data/design1001/count.json", JSON.stringify({ _about: "Written by docs/state/c1001/tools/count_now.mjs from warehouse/metadata/coverage.csv on main", day, listed: listed.length, rows: n }) + "\n"); console.log(listed.length, n);
