// Energy Research Warehouse (ERW) site, chain 1010 (the January 4 method fixes), lane "sup": a page drawn to HTML by the
// site's own code, without a build, with the rows a test hands in standing for the live set, for the chain's Python
// tests of pages that read the database (tests/test_c1010_ast11.py: /storage). It is not a test itself: it draws what
// it is asked and writes it to a file.
//   node --import ./scripts/events-page-register.mjs scripts/c1010-storage-draw.mjs <spec.json> <out.json>
// spec: { "draws": [ { "id": "x", "page": "../app/storage/page.tsx", "query": { "tab": "fleet" },
//                      "rows": { "storage_capacity": [ ... ], "storage_daily_cycle": [ ... ] } } ] }
// out: { "<id>": "<html>" or { "error": "..." } }.
// A read of the live set is answered here and never sent: the rows the draw names for the table asked (the request's
// table_name), once, and no rows for any other table or any later page. The rows are shapes a test made up, not data.
// next/navigation is a stand-in whose notFound and redirect throw. The output goes to a file. No network.
import fs from "node:fs";
import { register } from "node:module";
import { renderToStaticMarkup } from "react-dom/server";

register(`data:text/javascript,${encodeURIComponent(`
const NAV = "export function notFound() { throw new Error('notFound'); } export function redirect(u) { throw new Error('redirect ' + u); } export const usePathname = () => '/'; export const useRouter = () => ({ push() {}, replace() {}, refresh() {} }); export const useSearchParams = () => new URLSearchParams();";
export async function resolve(s, c, next) { return s === "next/navigation" ? { url: "erw-nav-stub:navigation", shortCircuit: true } : next(s, c); }
export async function load(u, c, next) { return u === "erw-nav-stub:navigation" ? { format: "module", source: NAV, shortCircuit: true } : next(u, c); }
`)}`);

const [specPath, outPath] = process.argv.slice(2);
if (!specPath || !outPath) { console.error("usage: c1010-storage-draw.mjs <spec.json> <out.json>"); process.exitCode = 2; }
else {
  const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
  const { resolveAsync } = await import("./events-pages.mjs");
  process.env.SUPABASE_URL = "http://localhost:9/";
  process.env.SUPABASE_ANON_KEY = "stand-in";
  let rows = {};
  globalThis.fetch = async (u) => {
    const q = new URL(String(u)).searchParams;
    const table = (q.get("table_name") ?? "").replace(/^eq\./, "");
    const body = rows[table] && (q.get("offset") ?? "0") === "0" ? rows[table] : [];
    return new Response(JSON.stringify(body), { status: 200, headers: { "content-type": "application/json" } });
  };
  const out = {};
  for (const d of spec.draws) {
    rows = d.rows ?? {};
    try {
      const mod = await import(d.page);
      const el = await mod.default({ searchParams: Promise.resolve(d.query ?? {}), params: Promise.resolve(d.params ?? {}) });
      out[d.id] = renderToStaticMarkup(await resolveAsync(el));
    } catch (e) {
      out[d.id] = { error: String(e?.stack ?? e).slice(0, 1500) };
    }
  }
  fs.writeFileSync(outPath, JSON.stringify(out));
}
