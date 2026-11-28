// Session 11411: the board drawn to HTML with the site's own code (BoardView after holdRows), no build, for the words
// branches of the second board audit. Writes the week section's hovers (each once, with its count), its stale marks
// and visible text, and the name hovers of the rows named. For a builder branch, a JSON file of {row id prefix or
// group: basis words} sets the interval words the next build would write (the builder's own constant, printed by
// basis_words.py), so the drawing is what the page would show after that build.
// node --import ./scripts/tsx-register.mjs ../runs/c11411/draw_board.mjs <out file> [<basis overrides json>]   (from site/)
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { createRequire } from "node:module";

const site = process.cwd();
const req = createRequire(path.join(site, "package.json"));
const { createElement: h } = await import(pathToFileURL(req.resolve("react")).href);
const { renderToStaticMarkup } = await import(pathToFileURL(req.resolve("react-dom/server")).href);
const B = await import(pathToFileURL(path.join(site, "lib", "board.ts")).href);
const { BoardView } = await import(pathToFileURL(path.join(site, "components", "board", "BoardView.tsx")).href);
const raw = JSON.parse(fs.readFileSync(path.join(site, "data", "board.json"), "utf-8"));
const over = process.argv[3] ? JSON.parse(fs.readFileSync(process.argv[3], "utf-8")) : {};
let changed = 0;
for (const r of raw.rows) {
  for (const [k, words] of Object.entries(over)) {
    const hit = k.startsWith("group:") ? r.group === k.slice(6) : r.id.endsWith(k);
    if (hit && r.status === "ok") { r.basis = words; changed += 1; }
  }
}
const html = renderToStaticMarkup(h(BoardView, { file: B.holdRows(raw, ["NYISO", "ISO-NE", "MISO", "PJM"]) }));
const unq = (s) => s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">");
const start = html.indexOf('<section id="week"');
const week = html.slice(start, html.indexOf("</section>", start) + 10);
const counts = {};
for (const m of week.matchAll(/title="([^"]*)"/g)) {
  const t = unq(m[1]).replace(/\d{1,2} [A-Z][a-z]{2} \d{4}/g, "<date>");
  counts[t] = (counts[t] || 0) + 1;
}
const marks = [...week.matchAll(/data-week-(?:mean-)?stale="([^"]+)"/g)].map((m) => m[1]);
const lines = [`board built ${raw.built}; rows given new interval words: ${changed}; page ${html.length} characters; em dashes in the page: ${html.split(String.fromCharCode(0x2014)).length - 1}`, "",
  "== the week section's hovers (count, words; dates as <date>)"];
for (const [t, n] of Object.entries(counts)) if (!/^Code: |interval starting/.test(t)) lines.push(`${n}x ${t}`);
lines.push("", `== stale marks in the week section: ${marks.length}`, marks.join(", "));
const ids = ["ercot-hb-hubavg-heat", "caiso-th-sp15-gen-apnd-heat", "eia-retail-price-us-all", "eia-retail-price-tx-res"];
lines.push("", "== name hovers of rows");
for (const id of ids) {
  const i = html.indexOf(`data-row-open="${id}"`);
  const seg = i < 0 ? "" : html.slice(i, i + 3000);
  const m = seg.match(/title="(Code: [^"]*|Formula: [^"]*|Interval: [^"]*|Source: [^"]*)"/);
  const row = raw.rows.find((r) => r.id === id);
  lines.push(`${id}: ${m ? unq(m[1]).replace(/\n/g, " | ") : `(in a folded group on the first view; the page's own nameTitle gives) ${row ? (B.nameTitle(row, raw.sources) ?? "").replace(/\n/g, " | ") : "no row"}`}`);
}
lines.push("", "== the week section's visible text", unq(week.replace(/<[^>]+>/g, " ").replace(/\s+/g, " ")));
fs.writeFileSync(process.argv[2], lines.join("\n"));
console.log(`written ${process.argv[2]}`);
