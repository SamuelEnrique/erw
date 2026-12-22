// Energy Research Warehouse (ERW), chain 985 (sessions 33051 to 33055): the figures of the Problem sets, Tour, Data and Terms directions, by the site's own rules.
// From site: node --import ./scripts/tsx-register.mjs ../docs/state/c985/tools/design_final_data.mjs [out folder]
//   sets     data/problem_editions/2026-11-21.json, the newest dated edition: each set's title, line, minutes, and its first question that rests on no held measure, with the worked answer
//   tour     lib/tour.ts STOPS: the stops of today's tour, their seconds and their lines
//   tables   warehouse/metadata/coverage.csv by lib/about.ts open and lib/license.ts: public, listed, not held for a license; a row in words from data/codebook_methods.json
//   terms    content/docs.json's source registry by lib/toolheld.ts registryListed and app/terms/sourceLicense.ts, as /terms lists it
import fs from "node:fs"; import path from "node:path";
import { open } from "../../../../site/lib/about.ts"; import { STOPS } from "../../../../site/lib/tour.ts"; import { registryListed } from "../../../../site/lib/toolheld.ts";
import { sourceLicense } from "../../../../site/app/terms/sourceLicense.ts"; import { licenseNeeded } from "../../../../site/lib/license.ts";
const out = process.argv[2] ?? "data/design985", read = (f) => JSON.parse(fs.readFileSync(f, "utf8"));
const csv = (t) => { const all = []; let row = [], v = "", q = false; for (let i = 0; i < t.length; i += 1) { const c = t[i]; if (q) { if (c === '"' && t[i + 1] === '"') { v += '"'; i += 1; } else if (c === '"') q = false; else v += c; } else if (c === '"') q = true; else if (c === ",") { row.push(v); v = ""; } else if (c === "\n") { row.push(v.replace(/\r$/, "")); all.push(row); row = []; v = ""; } else v += c; } return all; };

const ed = read("data/problem_editions/2026-11-21.json"), words = (p) => p.map((x) => (typeof x === "string" ? x : { v: x.v, u: x.u ?? "" }));
const sets = ed.sets.map((s) => ({ slug: s.slug, title: s.title, line: s.line, minutes: Number(/About (\d+) minutes/.exec(s.teacher)?.[1]), n: s.questions.length, ...((q) => ({ q: q.q, answer: words(q.answer), steps: q.steps.map(words), why: q.why ?? "" }))(s.questions.find((q) => !q.tables.some((t) => /merchant_revenue|battery_stack/.test(t)) && !/capture|debt/.test(q.q))) }));
if (sets.some((s) => !s.minutes)) throw new Error("a set without its minutes");
const tour = STOPS.map((s) => ({ href: s.href, title: s.title, seconds: s.seconds, line: s.line }));

const [head, ...body] = csv(fs.readFileSync("../warehouse/metadata/coverage.csv", "utf8").replace(/^#.*\r?\n/gm, "")), rows = body.filter((r) => r.length === head.length).map((r) => Object.fromEntries(head.map((h, i) => [h, r[i]])));
const code = read("data/codebook_methods.json"), said = {}; for (const list of Object.values(code)) for (const c of Array.isArray(list) ? list : []) said[c.table] = c.row;
const D = read("content/docs.json"), pub = D.table_publishers, listed = open(rows.map((r) => ({ ...r, table_name: r.table, n_rows: Number(r.n_rows) }))).filter((r) => !licenseNeeded(r.table_name));
const tables = listed.filter((r) => said[r.table]).map((r) => [r.table, said[r.table], r.sector.split(";")[0], (r.ts_min ?? "").slice(0, 4), (r.ts_max ?? "").slice(0, 4), r.n_rows]);
console.log("tables listed", listed.length, "with a row in words", tables.length, "publishers sample", JSON.stringify(Object.entries(pub)[0]).slice(0, 160));

const src = D.sources.filter(registryListed), terms = src.map((s) => [s.publisher, s.report.replace(/\s*\[[^\]]*\]/g, "").replace(/\s*\([^)]*(session|docs\/|warehouse\/|site\/)[^)]*\)/g, "").slice(0, 110), sourceLicense(s, D.license_verdicts ?? [])]);
const n = {}; for (const t of terms) n[t[2]] = (n[t[2]] ?? 0) + 1;
const by = {}; for (const [p, r, l] of terms) { by[p] ??= {}; (by[p][l] ??= []).push(r); }
const who = Object.entries(by).map(([p, v]) => [p, Object.entries(v).map(([l, r]) => [l, r.length, r.slice(0, 2)])]).sort((a, b) => a[0].localeCompare(b[0]));
console.log("sources", src.length, n, "publishers", who.length, "news", D.sources.filter((s) => s.report.startsWith("news stories")).length);
const f = path.join(out, "final.json"), g = path.join(out, "tables.json");
fs.writeFileSync(f, JSON.stringify({ _about: "Written by docs/state/c985/tools/design_final_data.mjs", edition: ed.date, sets, tour, sources: { n: src.length, by: n, who } }));
fs.writeFileSync(g, JSON.stringify({ _about: "Written by docs/state/c985/tools/design_final_data.mjs", listed: listed.length, rows: listed.reduce((s, r) => s + r.n_rows, 0), tables }));
console.log("bytes", fs.statSync(f).size, fs.statSync(g).size, "sets", sets.length, "stops", tour.length, tour.reduce((s, x) => s + x.seconds, 0));
