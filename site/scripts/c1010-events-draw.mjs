// Energy Research Warehouse (ERW) site, chain 1010 (the January 4 method fixes), lane "for": /events and its nine event
// pages drawn to HTML without a build, on the public rows the replication keeps (replication/events/window_rows.csv and
// notice_rows.csv), with scripts/events-pages.mjs's own drawPage. No table of the warehouse, no server, no network.
//
//   node --import ./scripts/events-page-register.mjs scripts/c1010-events-draw.mjs <out.json> [<slug> ...]
//
// <out.json> gets { "<slug>": { "html": ..., "text": ... } | { "error": ... } } for each page named (every page when
// none is named). `text` is the page as lines, with each hover kept and marked (pageText). With EVENTS_DRAW_UNHELD=1
// the figures of the grids held for a license are drawn as numbers, as the replication draws them; without it they are
// drawn as a visitor's build draws them. The tests of chain 1010's event items read this file.
import fs from "node:fs";
import { csvRows, drawPage, pageText, PAGES } from "./events-pages.mjs";

const [out, ...want] = process.argv.slice(2);
if (!out) { console.error("usage: c1010-events-draw.mjs <out.json> [<slug> ...]"); process.exit(2); }
const here = (p) => new URL(p, import.meta.url);
const tables = {
  event_window_daily: csvRows(here("../../replication/events/window_rows.csv")),
  caiso_grid_emergencies: csvRows(here("../../replication/events/notice_rows.csv")),
};
const rowsOf = (name) => tables[name] ?? null;
const drawn = {};
for (const [slug, file] of PAGES) {
  if (want.length && !want.includes(slug)) continue;
  try {
    const { html } = await drawPage(file, rowsOf);
    drawn[slug] = { html, text: pageText(html) };
  } catch (e) {
    drawn[slug] = { error: String(e && e.stack ? e.stack : e).slice(0, 2000) };
  }
}
fs.writeFileSync(out, JSON.stringify(drawn));
console.log(`${Object.keys(drawn).length} pages drawn`);
