// Chain 1001: Hallmark's static findings by gate, without the ones waived here (20, its stamp; 7a, a pure white page, which the spec
// asks for; 48, color literals inside the page's own token block). node docs/state/c1001/tools/hall.mjs <hallmark.json>
import fs from "node:fs";
const j = JSON.parse(fs.readFileSync(process.argv[2], "utf-8")), waived = new Set(["20", "7a", "48"]), by = {};
for (const f of j.findings) (by[f.gate] ??= []).push(f);
for (const [g, l] of Object.entries(by)) console.log(`${waived.has(g) ? "waived " : ""}gate ${g} ${l[0].grade} x${l.length}${waived.has(g) ? "" : l.slice(0, 4).map((f) => `\n    ${f.file.split(/[\\/]/).pop()}:${f.line} ${String(f.evidence).slice(0, 130)}`).join("")}`);
