// Session 11412: /impact drawn to HTML with the site's own Forecast view for coal (Wyoming) and the CSP trough (North
// Dakota), from the test fixture's JEDI rows; prints the Operating spending hover and the size, cost, build and life
// hovers as the page writes them. Run from site/: node --import ./scripts/tsx-register.mjs scripts/audit-changed-2-draw.mjs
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
for (const qs of ["tech=coal&state=wy", "tech=csp_trough&state=nd", "tech=biopower&state=ga", "tech=land_based_wind&state=tx"]) {
  const q = Object.fromEntries(new URLSearchParams(qs));
  const start = U.withProjects(U.parse(q), q, [], dcList.map((p) => p.id), dcList);
  const html = renderToStaticMarkup(h(Forecast, { P, P2, dcList, jedi, start, rules, planned: [] }));
  const text = html.replace(/&#x27;|&apos;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&");
  console.log(`== ${qs}: ${html.length} characters of HTML`);
  for (const m of text.matchAll(/JEDI's default operating and maintenance spending[^<"]*/g)) console.log("  om: " + m[0]);
  for (const m of text.matchAll(/(NREL's parabolic trough reference plant \(NREL\/TP[^<"]*|EIA's case size[^<"]*|EIA's overnight cost[^<"]*)/g)) console.log("  src: " + m[0].slice(0, 220));
}
