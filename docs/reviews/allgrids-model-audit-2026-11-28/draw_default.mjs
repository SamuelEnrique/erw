// Session 11415 (chain 770, part D): the regions section of the All grids tab drawn to HTML with the site's own code,
// on the files of the head audited, in its default view (view=allgrids) and a few other views. Writes what a reader
// sees (figures, words, hovers) to a JSON file for the restatement (restate.py) to compare. No server, no network.
//   cd site; node --import ./scripts/tsx-register.mjs ../runs/c770/s11415/draw_default.mjs <out.json> [query ...]
import fs from "node:fs";
import { createRequire } from "node:module";
// react from the site's own folder (this script stands outside it)
const req = createRequire(new URL("../../../site/package.json", import.meta.url));
const { createElement: h } = req("react");
const { renderToStaticMarkup } = req("react-dom/server");

const L = await import("../../../site/app/cost-of-power/regions.ts");
const { RegionsSection } = await import("../../../site/app/cost-of-power/RegionsSection.tsx");
const { loadRegions } = await import("../../../site/app/cost-of-power/regionsdata.ts");

const out = process.argv[2];
const queries = process.argv.slice(3).length ? process.argv.slice(3) : ["view=allgrids"];
const ent = (s) => s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&nbsp;| /g, " ");
const noTips = (s) => s.replace(/<span role="tooltip"[^>]*>[\s\S]*?<\/span>/g, "");
const words = (s) => ent(noTips(s).replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();
const tips = (s) => [...s.matchAll(/<span role="tooltip"[^>]*>([\s\S]*?)<\/span>/g)].map((m) => ent(m[1].replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim());
const links = (s) => [...s.matchAll(/<a [^>]*href="([^"]+)"/g)].map((m) => ent(m[1]));

const res = {};
for (const query of queries) {
  const q = Object.fromEntries(new URLSearchParams(query));
  const html = renderToStaticMarkup(h(RegionsSection, { q }));
  const rows = [...html.matchAll(/<tr[^>]*data-sr-row="([^"]+)"[^>]*>([\s\S]*?)<\/tr>/g)].map((m) => {
    const cells = [...m[2].matchAll(/<td[^>]*data-sr-cell="([^"]+)"[^>]*>([\s\S]*?)<\/td>/g)].map((c) => {
      const fig = c[2].match(/data-check="([^"]+)" data-raw="([^"]+)"/);
      const held = c[2].match(/data-sr-held="([^"]+)"/);
      const lic = c[2].match(/data-license-held="([^"]+)"/);
      return { key: c[1], text: words(c[2]), check: fig ? ent(fig[1]) : null, raw: fig ? fig[2] : null, held: held ? held[1] : null, license: lic ? lic[1] : null, tips: tips(c[2]), links: links(c[2]) };
    });
    return { id: m[1], head: words(m[2].match(/<th[^>]*>([\s\S]*?)<\/th>/)?.[1] ?? ""), cells };
  });
  const heads = [...html.matchAll(/<th[^>]*data-sr-col="([^"]+)"[^>]*>([\s\S]*?)<\/th>/g)].map((m) => ({ key: m[1], text: words(m[2]), tips: tips(m[2]), links: links(m[2]) }));
  const lead = html.match(/<p[^>]*data-sr-lead="1"[^>]*>([\s\S]*?)<\/p>/);
  const status = html.match(/<p[^>]*data-sr-shown="[^"]*"[^>]*>([\s\S]*?)<\/p>/);
  res[query] = { lead: lead ? words(lead[1]) : null, leadTips: lead ? tips(lead[1]) : [], status: status ? words(status[1]) : null, heads, rows, allWords: words(html), allTips: tips(html), bytes: html.length };
  // the CSV the download button makes, by the section's own function on the rows and columns shown
  const got = loadRegions();
  if (got.state === "files") {
    const c = L.choiceOf(q, got.table, got.index);
    res[query].csv = L.tableCsv(got.table, L.rowsShown(got.table, c), L.colsDrawn(got.table, c), L.srHref(q, {}, L.ANCHOR));
  }
}
fs.writeFileSync(out, JSON.stringify(res, null, 1));
console.log(`drawn ${queries.length} view(s) to ${out}`);
