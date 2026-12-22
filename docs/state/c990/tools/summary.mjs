// Energy Research Warehouse (ERW), chain 990: the audit's measurements in one table, and what to look at first.
//
//   node docs/state/c990/tools/summary.mjs <pages-dir> [out.csv]
//
// One row a page: status, load time, license marks, charts that answered the mouse at 1280 px and a finger at 390 px, what is
// wider than the phone, exceptions, and the marks of unfinished text.
import fs from "node:fs";
import path from "node:path";

const [dir, csv] = process.argv.slice(2);
const rows = new Map();
for (const f of fs.readdirSync(dir).filter((x) => x.endsWith(".json"))) {
  const d = JSON.parse(fs.readFileSync(path.join(dir, f), "utf-8"));
  const r = rows.get(d.page) ?? {};
  r[d.width] = d; rows.set(d.page, r);
}
const cells = [["page", "status", "load_ms", "height_1280", "height_390", "words", "license_needed", "no_data", "charts", "answer_mouse", "tapped", "answer_finger", "wide_390", "small_text_pct", "small_targets_390", "exceptions", "h1", "tells"]];
for (const [p, r] of rows) {
  const a = r[1280] ?? {}, b = r[390] ?? {};
  const tells = Object.entries(a.tells ?? {}).map(([k, v]) => `${k}:${v.n}`).join(" ");
  cells.push([p, a.error ? "ERR" : a.status, a.load, a.height, b.height, a.words, a.licenseNeeded, a.noData, a.charts, (a.hover ?? []).filter((x) => x.answers).length + "/" + (a.hover ?? []).length,
    (b.tap ?? []).length, (b.tap ?? []).filter((x) => x.answers).length + "/" + (b.tap ?? []).length, b.m390?.wideCount ?? "", b.smallShare, b.smallTargets, (a.exceptions ?? []).length + (b.exceptions ?? []).length, (a.h1 ?? []).join(" / "), tells]);
}
if (csv) fs.writeFileSync(csv, cells.map((c) => c.map((v) => /[",\n]/.test(String(v ?? "")) ? `"${String(v).replace(/"/g, '""')}"` : v ?? "").join(",")).join("\n") + "\n");
for (const c of cells) console.log(c.map((v) => v ?? "").join(" | "));
