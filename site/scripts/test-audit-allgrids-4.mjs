// Session 11415 (chain 770, part D), finding 4 of docs/reviews/allgrids-model-audit-2026-11-28.md: a trend's hover in
// the regions section names its first and its last month, 23 months apart and so different months of the year; the
// hover now says their gap holds the season. Drawn to HTML with the site's own code; words only.
//   node --import ./scripts/tsx-register.mjs scripts/test-audit-allgrids-4.mjs
import { readFileSync } from "node:fs";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const L = await import("../app/cost-of-power/regions.ts");
const { pfValue } = await import("../lib/pagefile.ts");
const { RegionsSection } = await import("../app/cost-of-power/RegionsSection.tsx");
const { loadRegions } = await import("../app/cost-of-power/regionsdata.ts");

let n = 0, failed = 0;
const ok = (c, what) => { n += 1; if (!c) { failed += 1; console.log(`FAIL ${what}`); } };
const ent = (s) => s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">");
const tips = (s) => [...s.matchAll(/<span role="tooltip"[^>]*>([\s\S]*?)<\/span>/g)].map((m) => ent(m[1].replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim());
const figs = (html) => [...html.matchAll(/data-check="(pf\|siting\/regions\/[^"]+)" data-raw="([^"]+)"[^>]*>([^<]*)</g)].map((m) => ({ key: ent(m[1]), raw: m[2] }));

ok(L.seasonWords("2024-11-01", "2026-10-01") === " Nov 2024 and Oct 2026 are different months of the year, so the gap between them holds the season, not only a change.", "two different months of the year are said to hold the season");
ok(L.seasonWords("2024-10-01", "2026-10-01") === "" && L.seasonWords("x", "2026-10") === "", "the same month of the year, or a month not read, adds nothing");

if (loadRegions().state === "files") {
  const html = renderToStaticMarkup(h(RegionsSection, { q: { view: "allgrids", sropen: "ba-srp" } }));
  const t = tips(html).find((x) => x.startsWith("Peak demand, Salt River Project") || (x.includes("Peak demand") && x.includes("by month")));
  // session 30094: the two months and their figures are the file's own, which rolls a month forward each month
  const pk = JSON.parse(readFileSync(new URL("../data/siting/regions/ba-srp.json", import.meta.url), "utf8")).sections.tightness.peak_mw.trend;
  const held = pk.months.map((m, i) => [L.monthWords(m), pk.v[i]]).filter(([, v]) => v !== null), [a, b] = [held[0], held.at(-1)];
  ok(!!t && t.includes(`${a[1].toLocaleString("en-US")} in ${a[0]}, ${b[1].toLocaleString("en-US")} in ${b[0]}`) && t.includes(`${a[0]} and ${b[0]} are different months of the year`), `the peak's trend of an authority says its two months are different months of the year (${(t ?? "").slice(0, 200)})`);
  const f = figs(html);
  ok(f.length > 20 && f.every((x) => pfValue(x.key) === Number(x.raw)), `words only: each of the ${f.length} figures drawn is its file's own`);
}
console.log(failed ? `${failed} of ${n} checks failed` : `ok: ${n} checks of finding 4 (a trend's two months are said to hold the season)`);
process.exitCode = failed ? 1 : 0;
