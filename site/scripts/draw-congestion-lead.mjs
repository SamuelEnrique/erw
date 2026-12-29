// Energy Research Warehouse (ERW) site, session 30067: /congestion drawn to HTML with the site's own code, its opening sentence
// and the first cells of its two lists printed as JSON, one line a query. No request, nothing written.
//   node --import ./scripts/tsx-register.mjs scripts/draw-congestion-lead.mjs      (tests/test_session30067_congestion_words.py runs it)
import { register } from "node:module";
import { prerender } from "react-dom/static.edge";

register("./font-stub-loader.mjs", import.meta.url);
const { default: Page } = await import("../app/congestion/page.tsx");
const text = (h) => (h ?? "").replace(/<!--.*?-->/gs, "").replace(/<[^>]+>/g, "").replace(/&#x27;/g, "'").replace(/&gt;/g, ">").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
// chain 1010, PRI-01: other views can be asked for, each a JSON query on the command line; with none, the four of session 30067
const asked = process.argv.slice(2).map((a) => JSON.parse(a));
for (const q of asked.length ? asked : [{}, { op: "spp" }, { op: "caiso" }, { op: "spp", year: "all" }]) {
  const { prelude } = await prerender(await Page({ searchParams: Promise.resolve(q) }), { onError: () => {} });
  const h = await new Response(prelude).text();
  const tables = [...h.matchAll(/<table[^>]*>.*?<\/table>/gs)].slice(0, 2).map((t) => ({
    head: [...t[0].matchAll(/<th[^>]*>(.*?)<\/th>/gs)].slice(0, 5).map((m) => text(m[1])),
    first: [...(t[0].match(/<tbody>.*?<\/tr>/s)?.[0] ?? "").matchAll(/<t[dh][^>]*>(.*?)<\/t[dh]>/gs)].map((m) => text(m[1])),
  }));
  console.log(JSON.stringify({ q, lead: text(h.match(/data-congestion-lead=[^>]*>(.*?)<\/p>/s)?.[1]), tables }));
}
