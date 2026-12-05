// Energy Research Warehouse (ERW) site, chain 805 (session 12405): which method notes each tool links, for the data
// page's short list grouped by tool. For every page of lib/pages.ts, the route's own folder (app/<route>/, its page and
// the files beside it) is read for links of the form /data/methods/<slug>, and only slugs whose note exists in
// docs/methods are kept. Written to data/tool_methods.json; nothing typed by hand.
//
//   node --import ./scripts/alias-register.mjs scripts/write-tool-methods.mjs
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { PAGES } from "../lib/pages.ts";

const site = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const notes = new Set(fs.readdirSync(path.join(site, "..", "docs", "methods")).filter((f) => f.endsWith(".md")).map((f) => f.slice(0, -3)));

function files(dir) {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const p = path.join(dir, e.name);
    // a route's own folder, not the routes nested under it (each is its own page in lib/pages.ts)
    if (e.isDirectory()) return fs.existsSync(path.join(p, "page.tsx")) ? [] : files(p);
    return /\.(tsx?|mdx?)$/.test(e.name) ? [p] : [];
  });
}

const out = [];
for (const p of PAGES) {
  const parts = p.href.split("/").filter(Boolean);
  const dir = path.join(site, "app", ...parts);
  // and the folders and files named after the route's first word in components/ and lib/ (lib/thesis/, components/grid/,
  // lib/board.ts), where a tool keeps the address of its note
  const word = parts[0] ?? "";
  const named = parts.length === 1 && word ? [
    ...files(path.join(site, "components", word)), ...files(path.join(site, "lib", word)),
    ...[".ts", ".tsx"].map((x) => path.join(site, "lib", word + x)).filter((f) => fs.existsSync(f)),
  ] : [];
  const seen = [];
  for (const f of [...files(dir), ...named]) {
    for (const m of fs.readFileSync(f, "utf-8").matchAll(/\/data\/methods\/([a-z0-9_]+)/g)) {
      if (notes.has(m[1]) && !seen.includes(m[1])) seen.push(m[1]);
    }
  }
  // session 13508 (first-visit /data FD8): the menu's name, as the header and /start give it (lib/about.ts)
  if (seen.length) out.push({ href: p.href, label: p.menu ?? p.label, methods: seen });
}
const doc = { _about: "Chain 805 (session 12405): the method notes each tool's route links (site/scripts/write-tool-methods.mjs); read by the data page.", tools: out };
fs.writeFileSync(path.join(site, "data", "tool_methods.json"), JSON.stringify(doc, null, 1) + "\n");
console.log(`${out.length} tools, ${new Set(out.flatMap((t) => t.methods)).size} notes`);
for (const t of out) console.log(`${t.href}: ${t.methods.join(", ")}`);
