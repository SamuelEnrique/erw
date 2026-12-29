// Energy Research Warehouse (ERW) site, chain 1010 (the January 4 method fixes), lane "for": /forecast drawn to HTML by
// the site's own code on the committed page files (site/data/predict), without a build, for the chain's Python tests
// (tests/test_c1010_for*.py). It is not a test itself: it draws what it is asked and writes it to a file.
//   node --import ./scripts/events-page-register.mjs scripts/c1010-forecast-draw.mjs <spec.json> <out.json>
// spec: { "queries": [{ "a": "region-tex", "s": "demand" }, ...], "keep": "html" | "verdict", "dir": "<folder>" }
//   keep "html": each query's whole page; keep "verdict": each query's sentence above the charts, its marks and words.
//   dir: a folder of page files to draw instead of the site's own (a test's fixture); left out, the site's own.
// out: [{ "query": ..., "html": "..." }] or [{ "query": ..., "closer": "erw", "rival": "operator", "words": "..." }].
// The output goes to a file, never to the pipe (a long page on a pipe is cut when the process ends). No network.
import fs from "node:fs";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const [specPath, outPath] = process.argv.slice(2);
if (!specPath || !outPath) { console.error("usage: c1010-forecast-draw.mjs <spec.json> <out.json>"); process.exitCode = 2; }
else {
  const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
  if (spec.dir) process.env.ERW_PREDICT_DIR = spec.dir;
  const { ForecastView } = await import("../app/forecast/view.tsx");
  const text = (html) => html.replace(/<title>[^<]*<\/title>/g, " ").replace(/<[^>]+>/g, " ").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/\s+/g, " ").trim();
  const out = [];
  for (const query of spec.queries) {
    const html = renderToStaticMarkup(h(ForecastView, { query }));
    if (spec.keep === "verdict") {
      const m = /<p[^>]*data-fc-verdict="a"[^>]*>[\s\S]*?<\/p>/.exec(html);
      const attr = (name) => (m ? new RegExp(`${name}="([^"]*)"`).exec(m[0])?.[1] ?? null : null);
      out.push({ query, closer: attr("data-fc-closer"), rival: attr("data-fc-rival"), why: attr("data-fc-not-compared"), words: m ? text(m[0]) : null });
    } else out.push({ query, html });
  }
  fs.writeFileSync(outPath, JSON.stringify(out));
}
