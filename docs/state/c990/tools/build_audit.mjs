// Energy Research Warehouse (ERW), chain 990: builds docs/reviews/launch-audit-2026-12-22.md.
//
//   node docs/state/c990/tools/build_audit.mjs
//
// Joins the judgements (docs/state/c990/verdicts.mjs) to the measurements (measure.csv, values_by_page.tsv) and the words
// written by hand (audit_words.md, whose lines "<<tools>>", "<<pages>>", "<<sorts>>" and "<<each>>" are where the tables go).
// It stops if a page audited has no judgement, a judgement has no measurement, or a line holds an em dash.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { TOOLS, PAGES } from "../verdicts.mjs";

const here = path.dirname(fileURLToPath(import.meta.url)), dir = path.join(here, ".."), root = path.join(here, "../../../..");
const read = (f) => fs.readFileSync(path.join(dir, f), "utf-8").replace(/\r/g, "");
const cells = (line) => [...line.matchAll(/("(?:[^"]|"")*"|[^,]*)(?:,|$)/g)].map((m) => m[1].replace(/^"|"$/g, "").replace(/""/g, '"'));
const [head, ...rest] = read("measure.csv").trim().split("\n");
const cols = cells(head);
const M = new Map(rest.map((l) => { const c = cells(l); return [c[0], Object.fromEntries(cols.map((k, i) => [k, c[i]]))]; }));
const V = new Map(read("values_by_page.tsv").trim().split("\n").map((l) => { const [n, p] = l.split("\t"); return [p, Number(n)]; }));

// pages measured that a visitor cannot reach or that repeat another: said in the words, not given a line
const LEFT = new Set((process.env.LEFT ?? "").split(",").filter(Boolean).concat([
  "/thesis?as=reviewer", "/severance/lease/real", "/reports/draft/shape-premium", "/tour/1", "/data/methods", "/prices/ercot%3AHB_HUBAVG", "/grid?grid=us48&view=mix"]));
const all = [...TOOLS, ...PAGES], bad = [];
for (const r of all) if (!M.has(r.p)) bad.push(`no measurement: ${r.p}`);
for (const p of M.keys()) if (!all.some((r) => r.p === p) && !LEFT.has(p)) bad.push(`no judgement: ${p}`);
for (const r of all) if (r.read && !fs.existsSync(path.join(dir, "reads", `${r.read}.md`))) bad.push(`no read kept: ${r.p} (${r.read})`);

const WORD = { R: "Ready now", M: "Ready with mends", N: "Not for 4 January" };
const esc = (s) => String(s ?? "").replace(/\|/g, "\\|");
const answers = (s) => (!s || s === "0/0" ? "none drawn" : s.replace("/", " of "));
const table = (rows) => ["| Page | Verdict | What most holds it back |", "|---|---|---|", ...rows.map((r) => `| ${esc(r.n)}, \`${esc(r.p)}\` | ${r.v === "R" ? "**Ready now**" : WORD[r.v]} | ${esc(r.hold)} |`)].join("\n");
const sorts = ["R", "M", "N"].map((v) => {
  const rows = all.filter((r) => r.v === v);
  if (v === "M") return `**${WORD[v]} (${rows.length}).** The rows named are in \`docs/state/landing_request_window1.md\`, one landing each; those that serve the whole site (C990-3, C990-5) are named only where they decide it.\n\n| Page | Its rows |\n|---|---|\n` + rows.map((r) => `| ${esc(r.n)} | ${r.m || "no row: what it needs is written in its line below, or is a ruling"} |`).join("\n");
  return `**${WORD[v]} (${rows.length}).** ` + rows.map((r) => r.n).join("; ") + ".";
}).join("\n\n");
const each = all.map((r) => {
  const m = M.get(r.p) ?? {}, val = V.get(r.p);
  const bits = [
    `**Loads:** ${m.status === "200" ? "yes" : m.status}, ${(Number(m.load_ms) / 1000).toFixed(1)} s here; ${Number(m.height_390).toLocaleString("en-US")} px long on a phone.`,
    `**Values:** ${val ? `${val.toLocaleString("en-US")} checked, all match` : "no checked figure"}.`,
    `**License needed:** ${m.license_needed}.`,
    `**Charts:** mouse ${answers(m.answer_mouse)}, finger ${answers(m.answer_finger)}.`,
    r.s ? `**Thirty seconds:** ${r.s}` : `**Thirty seconds:** not yet read by a stranger.`,
    r.ph ? `**Phone:** ${r.ph}` : "", r.t ? `**Unfinished or machine-made:** ${r.t}` : "", r.m ? `**Rows:** ${r.m}.` : "",
  ].filter(Boolean);
  return `### ${r.n}, \`${r.p}\`\n\n${WORD[r.v]}. ${r.hold}\n\n${bits.join(" ")}`;
}).join("\n\n");
const count = (v) => all.filter((r) => r.v === v).length;
const words = read("audit_words.md").replace("<<tools>>", table(TOOLS)).replace("<<pages>>", table(PAGES)).replace("<<sorts>>", sorts).replace("<<each>>", each)
  .replaceAll("<<n>>", all.length).replaceAll("<<nr>>", count("R")).replaceAll("<<nm>>", count("M")).replaceAll("<<nn>>", count("N"))
  .replaceAll("<<tr>>", TOOLS.filter((r) => r.v === "R").length).replaceAll("<<tm>>", TOOLS.filter((r) => r.v === "M").length).replaceAll("<<tn>>", TOOLS.filter((r) => r.v === "N").length)
  .replaceAll("<<reads>>", fs.readdirSync(path.join(dir, "reads")).length);
if (words.includes(String.fromCharCode(0x2014))) bad.push("an em dash");
if (/<<\w+>>/.test(words)) bad.push("a mark not filled: " + words.match(/<<\w+>>/)[0]);
if (bad.length) { console.error(bad.join("\n")); process.exitCode = 1; }
else {
  fs.writeFileSync(path.join(root, "docs/reviews/launch-audit-2026-12-22.md"), words);
  console.log(`written: ${all.length} pages, ${count("R")} ready, ${count("M")} with mends, ${count("N")} not; ${words.split("\n").length} lines`);
}
