// Chain 1001 (session 43000): the edition strip's two numbers, counted from the newest coverage by the rule tables.json was counted by (lib/about.ts open, lib/license.ts licenseNeeded; docs/state/c985/tools/design_final_data.mjs).
// Session 49201 (chain 1011): a copy of docs/state/c1001/tools/count_now.mjs (kept there as it was) for the data machine's daily step, started by
// warehouse/derived/design_pages.py from the folder site/ (the two rules are read from that folder's lib/):
//   node --import ./scripts/tsx-register.mjs ../warehouse/derived/design_pages_count.mjs <warehouse/metadata/coverage.csv> <the file to write>
// The day written is the newest run the coverage names (its column last_run). Reads files only; a fault throws, so the exit is not 0 and nothing is written.
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
const lib = (f) => import(pathToFileURL(path.resolve(process.cwd(), "lib", f)).href);
const { open } = await lib("about.ts"), { licenseNeeded } = await lib("license.ts");
const [file, out] = process.argv.slice(2); if (!file || !out) throw new Error("the coverage file and the file to write");
const lines = (t) => { const all = []; let row = [], v = "", q = false; for (let i = 0; i < t.length; i += 1) { const c = t[i]; if (q) { if (c === '"' && t[i + 1] === '"') { v += '"'; i += 1; } else if (c === '"') q = false; else v += c; } else if (c === '"') q = true; else if (c === ",") { row.push(v); v = ""; } else if (c === "\n") { row.push(v); all.push(row); row = []; v = ""; } else if (c !== "\r") v += c; } if (v || row.length) { row.push(v); all.push(row); } return all; };
const [head, ...body] = lines(fs.readFileSync(file, "utf8").replace(/^#.*\r?\n/gm, "")), rows = body.filter((r) => r.length === head.length).map((r) => Object.fromEntries(head.map((h, i) => [h, r[i]])));
const day = rows.map((r) => (r.last_run ?? "").slice(0, 10)).filter((d) => /^\d{4}-\d\d-\d\d$/.test(d)).sort().at(-1); if (!day) throw new Error("the coverage names no run");
const listed = open(rows.map((r) => ({ ...r, table_name: r.table, n_rows: Number(r.n_rows) }))).filter((r) => !licenseNeeded(r.table_name)), n = listed.reduce((s, r) => s + r.n_rows, 0);
if (listed.length < 500 || !Number.isFinite(n)) throw new Error(`${listed.length} tables, ${n} rows`);
fs.mkdirSync(path.dirname(out), { recursive: true });
fs.writeFileSync(out, JSON.stringify({ _about: "Written by warehouse/derived/design_pages_count.mjs (warehouse/derived/design_pages.py) from warehouse/metadata/coverage.csv", day, listed: listed.length, rows: n }) + "\n"); console.log(listed.length, n, day);
