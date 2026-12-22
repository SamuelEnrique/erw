// Energy Research Warehouse (ERW), chain 990: one read of the live set with the anon key, printed as rows, nothing saved.
//   node docs/state/c990/tools/q.mjs "<table>?<postgrest query>" ...
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const env = Object.fromEntries(fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "../../../../site/.env.local"), "utf-8").split(/\r?\n/).filter((l) => l.includes("=")).map((l) => [l.slice(0, l.indexOf("=")), l.slice(l.indexOf("=") + 1).replace(/^"|"$/g, "")]));
const url = env.SUPABASE_URL.replace(/\/$/, "").replace(/\/rest\/v1$/, "") + "/rest/v1/", key = env.SUPABASE_ANON_KEY;
await Promise.all(process.argv.slice(2).map(async (q) => {
  const t = Date.now();
  const r = await fetch(url + q, { headers: { apikey: key, Authorization: `Bearer ${key}` } });
  const j = await r.json();
  const rows = Array.isArray(j) ? j.map((x) => Object.values(x).join(" | ")) : [JSON.stringify(j).slice(0, 300)];
  console.log(`== ${q} (${r.status}, ${Date.now() - t} ms)\n${Array.isArray(j) && j[0] ? Object.keys(j[0]).join(" | ") : ""}\n${rows.slice(0, 25).join("\n")}`);
}));
