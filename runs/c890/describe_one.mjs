// Chain 890 (session 17807): what a table holds, through the chat's own describe_table (no model): its variables, units,
// source reports and columns; no value of the table is printed.
//   cd site && node --import ./scripts/eval-register.mjs ../runs/c890/describe_one.mjs <table> [<table> ...]
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const envFile = [path.join(here, "..", "..", ".env"), path.join(here, "..", "..", "..", "erw", ".env")].find((p) => fs.existsSync(p));
const env = Object.fromEntries(fs.readFileSync(envFile, "utf8").split(/\r?\n/).filter((l) => /^[A-Z_][A-Z0-9_]*=/.test(l))
  .map((l) => { const i = l.indexOf("="); return [l.slice(0, i), l.slice(i + 1).replace(/^["']|["']$/g, "")]; }));
for (const k of ["SUPABASE_URL", "SUPABASE_ANON_KEY"]) if (!process.env[k] && env[k]) process.env[k] = env[k];
delete process.env.SUPABASE_SERVICE_KEY;
const { runTool } = await import("../../site/lib/chat/tools.ts");
for (const table of process.argv.slice(2)) {
  const d = await runTool("describe_table", { table }, null);
  const o = d.out;
  console.log(JSON.stringify({ table, shape: o.shape, variables: o.variables, units: o.units, entities: o.entities,
    columns: Array.isArray(o.columns) ? o.columns.map((c) => (typeof c === "string" ? c : c.name)) : o.columns, source_reports: o.source_reports, license: o.license }));
}
setTimeout(() => process.exit(0), 15000).unref();
