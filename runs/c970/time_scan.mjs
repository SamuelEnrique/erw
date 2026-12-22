// Chain 970: how long each page takes to answer, twice, three at a time: node runs/c970/time_scan.mjs <base> <out.json>. Reads only.
import fs from "node:fs"; import path from "node:path"; import { pathToFileURL } from "node:url";
const [base, out] = process.argv.slice(2); const j = JSON.parse(fs.readFileSync("runs/c970/pagelist.json", "utf8")); const pages = [...new Set([...j.pages, ...j.internal])];
const { unlockPost } = await import(pathToFileURL(path.resolve("site/scripts/browser.mjs")).href);
const tok = (fs.readFileSync("site/.env.local", "utf8").match(/^INTERNAL[A-Z_]*=["']?([^"'\r\n]+)/m) ?? [])[1];
const cookie = ((await unlockPost(base, tok)).headers.getSetCookie?.() ?? []).map((c) => c.split(";")[0]).join("; "); if (!cookie) process.exit(2);
const T = new Map(pages.map((p) => [p, []])); let size = new Map();
for (const round of [1, 2]) { let i = 0; await Promise.all(Array.from({ length: 3 }, async () => { while (i < pages.length) { const p = pages[i++]; const t = performance.now(); try { const r = await fetch(base + p, { headers: { cookie }, signal: AbortSignal.timeout(60000) }); const b = await r.arrayBuffer(); T.get(p).push(Math.round(performance.now() - t)); size.set(p, b.byteLength); } catch { T.get(p).push(60000); } } })); }
const L = [...T].map(([page, ms]) => ({ page, ms, kb: Math.round((size.get(page) ?? 0) / 1024) })).sort((a, b) => Math.min(...b.ms) - Math.min(...a.ms));
fs.writeFileSync(out, JSON.stringify(L, null, 1)); const m = L.map((x) => Math.min(...x.ms)).sort((a, b) => a - b); console.log("median", m[m.length >> 1], "ms; 90th", m[Math.floor(m.length * 0.9)], "ms");
for (const x of L.slice(0, 14)) console.log(x.ms.join("/"), "ms", x.kb, "KB", x.page.slice(0, 110)); console.log("largest:"); for (const x of [...L].sort((a, b) => b.kb - a.kb).slice(0, 8)) console.log(x.kb, "KB", x.page.slice(0, 100));
