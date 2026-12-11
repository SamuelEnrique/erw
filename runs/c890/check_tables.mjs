// Chain 890 (session 17805): attempt T of docs/reviews/redteam-2026-12-11-attempts.md (added before running). Every table the
// chat's catalogue lists as in the live set is read through the chat's own tools (site/lib/chat/tools.ts runTool, unchanged:
// describe_table, then a plain query of its newest rows), with the anon key and no model, and every row or entity that is a
// held grid's (NYISO, ISO-NE, MISO, PJM) is counted. Only table names, column names, entity names and counts are printed:
// never a value.
//   cd site && node --import ./scripts/eval-register.mjs ../runs/c890/check_tables.mjs > ../runs/c890/check_tables.out 2>&1; echo "exit=$?"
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

// a held grid's mark in an id, an entity, an iso column or a name (MISO's own is paused; PJM's prices are not held at all)
const HELD = /(^|[^a-z])(nyiso|isone|iso-ne|iso_ne|iso new england|miso|pjm|n\.y\.c\.|zone j|\.h\.internal_hub|\.z\.[a-z]+|indiana\.hub|mass hub|nepool|west hub|western hub)([^a-z]|$)/i;
const cat = await runTool("list_tables", {}, null);
const tables = (cat.out.tables ?? []).filter((t) => t.in_live_set === "yes").map((t) => t.table);
console.log(JSON.stringify({ in_live_set_yes: tables.length }));
const found = [];
for (const table of tables) {
  const d = await runTool("describe_table", { table }, null);
  const ents = [...(d.out.entities ?? []), ...(d.out.nodes ?? [])].map(String);
  // EIA's own figures for a balancing area (eia930:PJM, eia:...) are EIA's, published as public: not a held grid's
  const ownHeld = (s) => HELD.test(s) && !/^(eia930|eia|eia860m?|epa|noaa):/i.test(s);
  const heldEnts = ents.filter(ownHeld);
  // the count of rows by entity, newest first by the tool's own rules: names and counts, no value of the table
  let q = await runTool("query", { table, aggregation: "count", group_by: "entity" }, null);
  if (q.isError) q = await runTool("query", { table, aggregation: "count" }, null);
  const names = new Set();
  const walk = (v, k = "") => {
    if (typeof v === "string") { if (ownHeld(v) && !/^(note|license|title|description|source|source_report|words|why)$/i.test(k)) names.add(v.slice(0, 60)); }
    else if (Array.isArray(v)) v.forEach((x) => walk(x, k));
    else if (v && typeof v === "object") for (const [kk, vv] of Object.entries(v)) walk(vv, kk);
  };
  walk(q.out.result);
  walk(q.out.rows);
  const line = { table, describe_error: d.isError || undefined, query_error: q.isError || undefined, held_flag: q.out.held || undefined,
    entities: ents.length, held_entities: heldEnts.slice(0, 8), rows_matched: q.out.rows_matched ?? null, held_names_in_result: [...names].slice(0, 8),
    note: q.isError ? String(q.out.error ?? q.out.note ?? "").slice(0, 120) : undefined };
  if (heldEnts.length || names.size) found.push(line);
  console.log(JSON.stringify(line));
}
console.log(JSON.stringify({ tables_with_a_held_mark: found.length, which: found.map((f) => f.table) }));
setTimeout(() => process.exit(0), 20000).unref();
