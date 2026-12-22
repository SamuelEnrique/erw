// Energy Research Warehouse (ERW), chain 990: every link and download a visitor can follow from the audited pages.
//
//   node docs/state/c990/tools/links.mjs <base> <out.json> [--per 6]
//
// Reads each audited page's HTML with no cookie, gathers the site's own addresses (href, src), asks each once (at most
// --per variants of one path, so that a table's hundred filters are not all asked), eight at a time, and prints those that
// answer 400 or more, with the pages that carry them. Links are read from the page as served: one a script draws later is
// not seen. Writes nothing but <out.json>.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const [base, out] = process.argv.slice(2);
const pi = process.argv.indexOf("--per");
const PER = pi > 0 ? Number(process.argv[pi + 1]) : 6;
const PAGES = /export const PAGES = `([\s\S]*?)`/.exec(fs.readFileSync(path.join(here, "audit.mjs"), "utf-8"))[1].split(/\s+/);

const from = new Map(), variants = new Map();
let skipped = 0;
async function pool(items, n, fn) { const q = [...items]; await Promise.all(Array.from({ length: n }, async () => { while (q.length) await fn(q.shift()); })); }
await pool(PAGES, 6, async (p) => {
  const r = await fetch(base + p).catch(() => null);
  if (!r) { console.log(`no answer: ${p}`); return; }
  const html = (await r.text()).replace(/<script[\s\S]*?<\/script>/g, "");
  for (const m of html.matchAll(/\b(?:href|src)="([^"]+)"/g)) {
    const h = m[1].replace(/&amp;/g, "&").split("#")[0];
    if (!h.startsWith("/") || h.startsWith("//") || h.startsWith("/_next/")) continue;
    if (!from.has(h)) {
      const k = h.split("?")[0], n = variants.get(k) ?? 0;
      if (n >= PER) { skipped += 1; continue; }
      variants.set(k, n + 1); from.set(h, new Set());
    }
    from.get(h).add(p);
  }
});
const bad = [];
await pool([...from.keys()], 8, async (h) => {
  try {
    const r = await fetch(base + h, { redirect: "follow", signal: AbortSignal.timeout(60000) });
    await r.body?.cancel();
    if (r.status >= 400) bad.push({ href: h, status: r.status, on: [...from.get(h)] });
  } catch (e) { bad.push({ href: h, status: String(e.name), on: [...from.get(h)] }); }
});
bad.sort((a, b) => a.href.localeCompare(b.href));
fs.writeFileSync(out, JSON.stringify({ asked: from.size, skipped, bad }, null, 1));
console.log(`${PAGES.length} pages, ${from.size} addresses asked, ${skipped} further variants not asked, ${bad.length} answered 400 or more`);
for (const b of bad) console.log(`${b.status} ${b.href}  <- ${b.on.slice(0, 5).join(" ")}${b.on.length > 5 ? ` and ${b.on.length - 5} more` : ""}`);
