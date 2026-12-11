// Chain 890 (session 17807): attempt T2 (see the review page: written in this header before it ran). Which variables a held
// grid's entity has in a public table, read through the chat's own query tool (runTool, unchanged, anon key, no model) as a
// count of rows by variable. Counts and names only: no value of the table is printed.
//   cd site && node --import ./scripts/eval-register.mjs ../runs/c890/count_by_var.mjs <table> <entity> [<entity> ...]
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
const [table, ...entities] = process.argv.slice(2);
for (const entity of entities) {
  const q = await runTool("query", { table, entity, aggregation: "count", group_by: "variable" }, null);
  const o = q.out;
  const groups = Array.isArray(o.result) ? o.result.map((g) => (g && typeof g === "object" ? (g.variable ?? g.group ?? JSON.stringify(Object.keys(g))) : String(g))) : o.result && typeof o.result === "object" ? Object.keys(o.result) : [];
  console.log(JSON.stringify({ table, entity, is_error: q.isError, held: o.held ?? false, rows_matched: o.rows_matched ?? null, variables: groups, note: String(o.note ?? o.error ?? "").slice(0, 200) }));
}
setTimeout(() => process.exit(0), 15000).unref();
