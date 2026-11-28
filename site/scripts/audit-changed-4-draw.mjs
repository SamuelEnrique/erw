// Session 11412 (changes since the audits, /impact finding 4): /impact drawn to HTML with the site's own Forecast view
// for the CSP trough in North Dakota and Arizona and coal in Wyoming, from the test fixture's JEDI rows; prints the
// capacity factor hover and the field's value as the page writes them.
// Run from site/: node --import ./scripts/tsx-register.mjs scripts/audit-changed-4-draw.mjs
import fs from "node:fs";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const F = await import("../lib/forecast.ts");
const D = await import("../lib/forecastdata.ts");
const U = await import("../lib/forecastui.ts");
const { Forecast } = await import("../app/impact/Forecast.tsx");

const rows = JSON.parse(fs.readFileSync("../tests/fixtures/forecast/jedi_rows.json", "utf8")).rows;
const P = D.params(), P2 = D.dcParams(), dcList = D.dcProjectList();
const jedi = F.pack(rows), rules = D.gasSeverance();
for (const qs of ["tech=csp_trough&state=nd", "tech=csp_trough&state=az", "tech=coal&state=wy"]) {
  const q = Object.fromEntries(new URLSearchParams(qs));
  const start = U.withProjects(U.parse(q), q, [], dcList.map((p) => p.id), dcList);
  const html = renderToStaticMarkup(h(Forecast, { P, P2, dcList, jedi, start, rules, planned: [] }));
  const text = html.replace(/&#x27;|&apos;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&");
  console.log(`== ${qs}: ${html.length} characters of HTML; the field's value ${U.resolve(P, start.a).cf}`);
  for (const m of text.matchAll(/JEDI's default for its (trough|coal) plant[^<"]*/g)) console.log("  cf: " + m[0]);
}
