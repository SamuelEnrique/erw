// Energy Research Warehouse (ERW) site, chain 1010 (the January 4 method fixes), lane "for": a page or one component of
// the site drawn to HTML by the site's own code on the committed files, without a build, for the chain's Python tests
// (tests/test_c1010_*.py). It is not a test itself: it draws what it is asked and writes it to a file.
//   node --import ./scripts/events-page-register.mjs scripts/c1010-page-draw.mjs <spec.json> <out.json>
// spec: { "draws": [
//   { "id": "x", "page": "../app/conditions/page.tsx", "query": { "a": "caiso" } },          a route's default export
//   { "id": "y", "component": "../components/demand/CountryForecast.tsx", "name": "CountryForecast", "props": { ... } } ] }
// out: { "<id>": "<html>" or { "error": "..." } }.
// What a shared component would ask of the database is answered with no rows by a stand-in for fetch, so no request
// leaves the machine (as scripts/test-reader-pages-render.mjs does); next/navigation is a stand-in whose notFound and
// redirect throw. The output goes to a file, never to the pipe. No network.
import fs from "node:fs";
import { register } from "node:module";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

register(`data:text/javascript,${encodeURIComponent(`
const NAV = "export function notFound() { throw new Error('notFound'); } export function redirect(u) { throw new Error('redirect ' + u); } export const usePathname = () => '/'; export const useRouter = () => ({ push() {}, replace() {}, refresh() {} }); export const useSearchParams = () => new URLSearchParams();";
export async function resolve(s, c, next) { return s === "next/navigation" ? { url: "erw-nav-stub:navigation", shortCircuit: true } : next(s, c); }
export async function load(u, c, next) { return u === "erw-nav-stub:navigation" ? { format: "module", source: NAV, shortCircuit: true } : next(u, c); }
`)}`);

const [specPath, outPath] = process.argv.slice(2);
if (!specPath || !outPath) { console.error("usage: c1010-page-draw.mjs <spec.json> <out.json>"); process.exitCode = 2; }
else {
  const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
  const { resolveAsync } = await import("./events-pages.mjs");
  process.env.SUPABASE_URL = "http://localhost:9/";
  process.env.SUPABASE_ANON_KEY = "stand-in";
  globalThis.fetch = async () => new Response("[]", { status: 200, headers: { "content-type": "application/json" } });
  const out = {};
  for (const d of spec.draws) {
    try {
      if (d.page) {
        const mod = await import(d.page);
        const el = await mod.default({ searchParams: Promise.resolve(d.query ?? {}), params: Promise.resolve(d.params ?? {}) });
        out[d.id] = renderToStaticMarkup(await resolveAsync(el));
      } else {
        const mod = await import(d.component);
        out[d.id] = renderToStaticMarkup(await resolveAsync(h(mod[d.name], d.props ?? {})));
      }
    } catch (e) {
      out[d.id] = { error: String(e?.stack ?? e).slice(0, 1500) };
    }
  }
  fs.writeFileSync(outPath, JSON.stringify(out));
}
