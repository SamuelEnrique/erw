// Chain 1002 (session 44013): one version of chain 996's geothermal thesis and its data files, copied into the site's data folder.
//   node docs/state/c1002/tools/geo_import.mjs <folder that holds geothermal_thesis_vN.md and charts/> <N>
// The text is kept letter for letter with its sha256. Each data file becomes a list of rows; a cell that is a number is a number.
// Run again on the next version, then run tests/test_c1002_geothermal.py: it names every word of the pages the new text no longer bears.
import fs from "node:fs";
import path from "node:path";
import { createHash } from "node:crypto";
const [dir, n] = process.argv.slice(2), OUT = path.resolve("site/data/thesis"), md = fs.readFileSync(path.join(dir, `geothermal_thesis_v${n}.md`), "utf-8").replace(/\r\n/g, "\n");
const report = { report: `docs/state/c996/thesis/geothermal_thesis_v${n}.md, branch wip/c996-thesis-best`, sha256: createHash("sha256").update(md).digest("hex"), md };
fs.writeFileSync(path.join(OUT, "next-generation-geothermal.json"), JSON.stringify(report, null, 1) + "\n");
const csv = (s) => { const rows = [[]]; let cell = "", q = false; for (let i = 0; i < s.length; i += 1) { const c = s[i];
  if (q) { if (c === '"' && s[i + 1] === '"') { cell += '"'; i += 1; } else if (c === '"') q = false; else cell += c; }
  else if (c === '"') q = true; else if (c === ",") { rows.at(-1).push(cell); cell = ""; } else if (c === "\n") { rows.at(-1).push(cell); cell = ""; rows.push([]); } else cell += c; }
  if (cell || rows.at(-1).length) rows.at(-1).push(cell); return rows.filter((r) => r.length > 1); };
const data = {};
for (const f of fs.readdirSync(path.join(dir, "charts")).filter((x) => x.endsWith(".csv")).sort()) {
  const s = fs.readFileSync(path.join(dir, "charts", f), "utf-8").replace(/\r\n/g, "\n").split("\n").filter((l) => !l.startsWith("#")).join("\n"), [head, ...rows] = csv(s);
  if (/rounds_class|rounds_reported/.test(f)) continue;      // the rounds stand on the profiles; the press annex is not part of the pages
  data[f.replace(/^geothermal_\d+_|\.csv$/g, "")] = rows.map((r) => Object.fromEntries(head.map((h, i) => [h, /^-?\d+(\.\d+)?$/.test(r[i] ?? "") && !/date|^place|founded/.test(h) ? Number(r[i]) : r[i] ?? ""])));
}
fs.writeFileSync(path.join(OUT, "next-generation-geothermal.data.json"), JSON.stringify({ about: `The data files of the geothermal thesis, version ${n} (docs/state/c996/thesis/charts/), row for row, written by docs/state/c1002/tools/geo_import.mjs.`, ...data }, null, 1) + "\n");
console.log(report.sha256, Object.keys(data).join(" "));
