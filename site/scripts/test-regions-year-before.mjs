// Session 11416 (branch wip/ready-allgrids-trend-year-before): the regions section's trend hovers, drawn without a build on the files this checkout holds.
//   cd site; node --import ./scripts/tsx-register.mjs scripts/test-regions-year-before.mjs [fixture]
// Prints the count of trend hovers and of those naming the same month a year before, over the table and every opened
// place, and Salt River Project's peak hover. With "fixture", draws the tests' made-up fixture's ERCOT instead.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const SITE = path.join(HERE, "..");
const req = createRequire(path.join(SITE, "package.json"));
const { createElement: h } = req("react");
const { renderToStaticMarkup } = req("react-dom/server");
if (process.argv[2] === "fixture") process.env.ERW_SITING_REGIONS_DIR = path.join(SITE, "..", "tests", "fixtures", "siting_regions");
else delete process.env.ERW_SITING_REGIONS_DIR;
const { RegionsSection } = await import(pathToFileURL(path.join(SITE, "app", "cost-of-power", "RegionsSection.tsx")).href);
const ent = (s) => s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">");
const tips = (s) => [...s.matchAll(/<span role="tooltip"[^>]*>([\s\S]*?)<\/span>/g)].map((m) => ent(m[1].replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim());
const draw = (query) => renderToStaticMarkup(h(RegionsSection, { q: Object.fromEntries(new URLSearchParams(query)) }));
if (process.argv[2] === "fixture") {
  const er = draw("view=allgrids&sropen=op-ercot");
  for (const t of tips(er).filter((x) => / by month/.test(x))) console.log(t);
} else {
  const idx = JSON.parse(fs.readFileSync(path.join(SITE, "data", "siting", "regions", "index.json"), "utf-8"));
  const seen = new Set();
  let all = 0, named = 0;
  for (const q of ["view=allgrids", ...idx.places.map((p) => `view=allgrids&sropen=${p.id}`)]) {
    const html = draw(q);
    for (const t of tips(html).filter((x) => / by month/.test(x))) {
      const key = q.includes("sropen") ? `${q}|${t.split(":")[0]}` : `table|${t.split(":")[0]}|${t.length}`;
      if (seen.has(key)) continue;
      seen.add(key);
      all += 1;
      if (t.includes("the same month a year before")) named += 1;
    }
  }
  console.log(`trend hovers drawn (each opened place's own): ${all}; naming the same month a year before: ${named}`);
  const srp = draw("view=allgrids&sropen=ba-srp");
  for (const t of tips(srp).filter((x) => /^Peak demand[^:]* by month/.test(x))) console.log("SRP: " + t);
}
