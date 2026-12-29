// Energy Research Warehouse (ERW) site, chain 1010, lane "sit" (Part 2): a route of the site drawn to HTML by the site's
// own code on the committed files, without a build, waiting for every part that loads late (react-dom/static's
// prerender), for the chain's Python tests of /cost-of-power, /start and /ai-energy. scripts/c1010-page-draw.mjs draws
// with renderToStaticMarkup, which stops at a part that suspends; /cost-of-power has such parts.
//   node --no-warnings --import ./scripts/events-page-register.mjs scripts/c1010-cop-draw.mjs <spec.json> <out.json>
// spec: { "draws": [ { "id": "x", "page": "../app/cost-of-power/page.tsx", "query": { "view": "allgrids" } } ] }
// out: { "<id>": "<html>" or { "error": "..." } }.
// What a component would ask of the database is answered with no rows by a stand-in for fetch, so no request leaves
// the machine; next/navigation is a stand-in whose notFound and redirect throw. The output goes to a file. No network.
import fs from "node:fs";
import { register } from "node:module";
import { createElement as h } from "react";
import { prerender } from "react-dom/static";

register(`data:text/javascript,${encodeURIComponent(`
const NAV = "export function notFound() { throw new Error('notFound'); } export function redirect(u) { throw new Error('redirect ' + u); } export const usePathname = () => '/'; export const useRouter = () => ({ push() {}, replace() {}, refresh() {} }); export const useSearchParams = () => new URLSearchParams();";
export async function resolve(s, c, next) { return s === "next/navigation" ? { url: "erw-nav-stub:navigation", shortCircuit: true } : next(s, c); }
export async function load(u, c, next) {
  if (u === "erw-nav-stub:navigation") return { format: "module", source: NAV, shortCircuit: true };
  if (u.split("?")[0].endsWith(".css")) return { format: "module", source: "export default {};", shortCircuit: true };  // a style sheet draws no words
  return next(u, c);
}
`)}`);

globalThis.fetch = async () => new Response("[]", { status: 200, headers: { "content-type": "application/json" } });
process.env.SUPABASE_URL = "http://localhost:9/";
process.env.SUPABASE_ANON_KEY = "stand-in";

const [specFile, outFile] = process.argv.slice(2);
if (!specFile || !outFile) { console.error("usage: c1010-cop-draw.mjs <spec.json> <out.json>"); process.exit(2); }
const spec = JSON.parse(fs.readFileSync(specFile, "utf8"));
const out = {};
for (const d of spec.draws) {
  try {
    const mod = await import(d.page);
    const el = h(mod.default, { searchParams: Promise.resolve(d.query ?? {}), params: Promise.resolve(d.params ?? {}) });
    const { prelude } = await prerender(el);
    let html = "";
    const dec = new TextDecoder();
    for await (const chunk of prelude) html += dec.decode(chunk, { stream: true });
    out[d.id] = html + dec.decode();
  } catch (e) {
    out[d.id] = { error: String(e && e.stack ? e.stack : e).slice(0, 3000) };
  }
}
fs.writeFileSync(outFile, JSON.stringify(out));
console.log(`drawn ${Object.keys(out).length}: ${Object.entries(out).map(([k, v]) => `${k} ${typeof v === "string" ? v.length : "error"}`).join(", ")}`);
process.exit(0);
