// Chain 1010 (lane "sit", item AST-06): the sentence of /map's Projects tab, drawn by the page's own component on the
// page's own file (scripts/map-read-page.mjs) for four choices, beside the sums the page's own functions give for each
// (lib/projectmap.ts: parseChoice, select, totals). tests/test_c1010_ast06.py reads the one JSON line this prints.
// No server, no network, no click.
//   cd site; node --import ./scripts/tsx-register.mjs scripts/c1010-map-sentence.mjs
import { drawView, textOf, file } from "./map-read-page.mjs";

const L = await import("../lib/projectmap.ts");
const slug = (k) => file.kinds[k].slug;
const cases = {
  everything: "",
  operating_only: `?kind=${slug(L.KIND.operating)}`,
  planned_only: `?kind=${slug(L.KIND.planned)}`,
  texas_units: `?kind=${slug(L.KIND.operating)},${slug(L.KIND.planned)}&state=TX`,
};
const out = {};
for (const [name, search] of Object.entries(cases)) {
  const html = drawView(search);
  const m = html.match(/data-map-summary="1"[^>]*>([\s\S]*?)<\/p>/);
  const [op, pl, q, dc] = L.totals(file, L.select(file, L.parseChoice(search, file))).byKind;
  out[name] = { search, sentence: m ? textOf(m[1]).replace(/\s+/g, " ") : null, op, pl, q, dc };
}
console.log(JSON.stringify({ vintage: file.vintage, cases: out }));
