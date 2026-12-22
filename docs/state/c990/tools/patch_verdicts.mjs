// Energy Research Warehouse (ERW), chain 990: sets fields of one page's entry in verdicts.mjs from a JSON file of changes.
//   node docs/state/c990/tools/patch_verdicts.mjs <changes.json>     {"/tour": {"s": "...", "read": "tour"}, ...}
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const file = path.join(path.dirname(fileURLToPath(import.meta.url)), "../verdicts.mjs");
let lines = fs.readFileSync(file, "utf-8").replace(/\r/g, "").split("\n"), n = 0;
for (const [p, set] of Object.entries(JSON.parse(fs.readFileSync(process.argv[2], "utf-8")))) {
  const i = lines.findIndex((l) => l.includes(`{ p: ${JSON.stringify(p)},`));
  if (i < 0) { console.error(`no entry: ${p}`); process.exitCode = 1; continue; }
  const e = { ...new Function(`return (${lines[i].trim().replace(/,$/, "")})`)(), ...set };
  lines[i] = "  { " + ["p", "n", "v", "hold", "s", "ph", "t", "m", "read"].map((k) => `${k}: ${JSON.stringify(e[k] ?? null)}`).join(", ") + " },";
  n += 1;
}
fs.writeFileSync(file, lines.join("\n"));
console.log(`${n} entries changed`);
