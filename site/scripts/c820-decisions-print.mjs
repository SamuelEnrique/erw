// Energy Research Warehouse (ERW) site, chain 820, session 15003 (part B): print the three worked decision records as
// /internal/decisions computes them (lib/decisionworked.ts), with each citation line. No server, no network.
//
//   node --import ./scripts/alias-register.mjs scripts/c820-decisions-print.mjs
import { register } from "node:module";
register("./alias-loader.mjs", import.meta.url);

const W = await import("../lib/decisionworked.ts");
const R = await import("../lib/decisionrecord.ts");
const recs = W.workedRecords();
for (const r of recs) {
  console.log(`\n${r.id}: ${r.question}\n  ${r.period}`);
  for (const o of [r.a, r.b]) {
    console.log(`  ${o.label} | ${o.place} | ${o.mw} MW | usd ${o.usd === null ? `none (${o.usdWhy})` : o.usd.toFixed(2)} | t ${o.t === null ? `none (${o.tWhy})` : o.t.toFixed(4)}`);
    for (const [k, v] of o.rows ?? []) console.log(`      ${k}: ${v}`);
  }
  console.log(`  B less A: usd ${R.difference(r.a.usd, r.b.usd)?.toFixed(2)}; t ${R.difference(r.a.t, r.b.t)?.toFixed(4)}`);
  console.log(`  tables: ${r.tables.map((t) => `${t.table} [${t.license}${t.status ? `, ${t.status}` : ""}; ${t.retrieved}]`).join("; ")}`);
  console.log(`  citation: ${R.citation(r)}`);
}
const c = R.countOf(recs);
console.log(`\ncount: ${c.records} records, ${c.mw} MW (option A of each); B less A by record: ${c.tByRecord.map((x) => `${x.id} ${x.t.toFixed(1)} t`).join("; ")}; same dispatch: ${c.tSame}`);
