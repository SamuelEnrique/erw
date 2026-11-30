// Energy Research Warehouse (ERW) site, session 11418 (chain 770, part C; finding 61 of gate 3's read): the Northwest's
// view of /forecast and its net demand, wind and solar CSV, drawn with the site's own code from the site's own files
// (site/data/predict), without a build and without a network. Prints one JSON line of what is drawn: each
// generation-only block (its id, its day, its hours, its line names), and the CSV's rows by place, line and part with
// the mean of what happened. tests/test_ready_forecast_nw_genonly.py reads it.
//   cd site && node --import ./scripts/events-page-register.mjs scripts/test-forecast-beside.mjs
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

delete process.env.ERW_PREDICT_DIR;
const { ForecastView } = await import("../app/forecast/view.tsx");
const { GET } = await import("../app/forecast/net/route.ts");

const html = renderToStaticMarkup(h(ForecastView, { query: { a: "region-nw" } }));
const at = html.indexOf("<div data-fc-beside-block=");
// where the block of generation-only charts ends (its divs balanced)
let end = at;
if (at >= 0) {
  let depth = 0;
  const tags = /<div\b|<\/div>/g;
  tags.lastIndex = at;
  for (let m; (m = tags.exec(html)); ) { depth += m[0] === "<div" ? 1 : -1; if (depth === 0) { end = tags.lastIndex; break; } }
}
const blocks = [];
const re = /data-fc-beside="([^"]+)" data-fc-beside-of="([^"]+)" data-fc-beside-hours="([^"]+)"/g;
for (let m; (m = re.exec(html)); ) blocks.push({ id: m[1], day: m[2], hours: Number(m[3]) });
for (let i = 0; i < blocks.length; i++) {
  const from = html.indexOf(`data-fc-beside="${blocks[i].id}"`);
  const to = i + 1 < blocks.length ? html.indexOf(`data-fc-beside="${blocks[i + 1].id}"`) : end;
  const part = html.slice(from, to);
  blocks[i].lines = [...new Set([...part.matchAll(/<text[^>]*>((?:Wind|Solar)[^<]*)<\/text>/g)].map((x) => x[1]))].sort();
  blocks[i].title = (part.match(/ERW forecast of [^<]*? and what happened/) ?? [""])[0].replace(/&#x27;/g, "'");
}
// the page with the generation-only blocks taken out, to compare with the page as it was
const without = at >= 0 ? html.slice(0, at) + html.slice(end) : html;
// chain 795: the day's peak table of "Every place", the last of its section, is taken out too: what is left is the page as it was
const peakAt = without.indexOf('<div class="mt-5" data-fc-all-peak='), peakEnd = peakAt >= 0 ? without.indexOf("</section>", peakAt) : -1;
const own = peakAt >= 0 && peakEnd > peakAt ? without.slice(0, peakAt) + without.slice(peakEnd) : without;
const res = GET(new Request("https://erw-flame.vercel.app/forecast/net?place=region-nw"));
const csv = await res.text();
const lines = csv.split("\n");
const head = lines.find((l) => l && !l.startsWith("#")).split(",");
const rows = {};
for (const l of lines.filter((l) => l && !l.startsWith("#")).slice(1)) {
  const c = l.split(",");
  const k = `${c[head.indexOf("place")]}|${c[head.indexOf("line")]}|${c[head.indexOf("part")]}`;
  const a = c[head.indexOf("actual")];
  rows[k] ??= { rows: 0, actual_sum: 0, actual_n: 0 };
  rows[k].rows++;
  if (a !== "") { rows[k].actual_sum += Number(a); rows[k].actual_n++; }
}
const own_csv = lines.filter((l) => (l.startsWith("#") ? !l.startsWith("# beside:") && !l.startsWith("# ba-") : !l.startsWith("ba-"))).join("\n");
const { createHash } = await import("node:crypto");
const sha = (s) => createHash("sha256").update(s).digest("hex").slice(0, 16);
process.stdout.write(`${JSON.stringify({ status: res.status, blocks, rows, own_html_sha: sha(own), own_html_len: own.length, own_csv_sha: sha(own_csv), beside_header: lines.filter((l) => l.startsWith("# beside:")) })}\n`);
process.exitCode = 0;
