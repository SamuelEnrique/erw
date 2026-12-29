// Chain 1010 (lane "sit", session 49101): /impact's own view (app/impact/Forecast.tsx) drawn to HTML for one address,
// with the page's own parameter files and the JEDI rows of tests/fixtures/forecast/jedi_rows.json (ten states' rows of
// nlr_jedi_multipliers, the fixture the plant pins use). The tests of chain 1010's local impact items read the HTML.
// No server, no network, no click. Prints one JSON object: { html, planned }.
//
//   cd site; node --import ./scripts/tsx-register.mjs scripts/c1010-impact-draw.mjs "<query string>" [a|b] [planned.json]
//
// planned.json, when given, is a list of energy_projects rows as the page's read returns them (name, state, county,
// technology, mw, cost_usd_per_kw, operation_date, entity, extra): the test's own rows, to draw the project list.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const here = path.dirname(fileURLToPath(import.meta.url));
const F = await import("../lib/forecast.ts");
const D = await import("../lib/forecastdata.ts");
const U = await import("../lib/forecastui.ts");
const { Forecast } = await import("../app/impact/Forecast.tsx");

const [qs = "", view = "a", plannedFile] = process.argv.slice(2);
const ROWS = JSON.parse(fs.readFileSync(path.join(here, "..", "..", "tests", "fixtures", "forecast", "jedi_rows.json"), "utf8")).rows;
const P = D.params();
const P2 = D.dcParams(), dcList = D.dcProjectList();
const rows = plannedFile ? JSON.parse(fs.readFileSync(plannedFile, "utf8")) : [];
const planned = rows.length ? F.groupPlanned(rows) : [];
const leftOut = rows.length && F.plannedLeftOut ? F.plannedLeftOut(rows) : [];
const q = Object.fromEntries(new URLSearchParams(qs));
const start = U.withProjects(U.parse({ ...q, ...(view === "b" ? { view: "b" } : {}) }), q, planned.map((p) => p.id), dcList.map((p) => p.id), dcList);
const html = renderToStaticMarkup(h(Forecast, { P, P2, dcList, jedi: F.pack(ROWS), start, rules: D.gasSeverance(), planned, leftOut }));
console.log(JSON.stringify({ html, planned: planned.length }));
