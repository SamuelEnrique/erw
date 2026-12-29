// Energy Research Warehouse (ERW) site, chain 1010, item BAT-20: the build-out tab of /storage, ERCOT's view, sets the
// market monitor's count of Texas's batteries at the end of 2025 beside EIA's, and says why they differ. The monitor's
// two figures are typed with their report (lib/buildout.ts, MONITOR_FLEET); EIA's are two rows of
// storage_buildout_monthly, drawn with their check keys. Drawn here from the page's fixture
// (tests/fixtures/session69, real values cut from the table). No build, no request.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-c1010-bat20.mjs      (tests/test_c1010_bat20.py runs it)
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { fixtureRows } from "./buildout-stub.mjs";

const here = path.dirname(fileURLToPath(import.meta.url));
const L = await import("../lib/buildout.ts");
const P = await import("../app/storage/buildout/parts.tsx");
const words = (s) => s.replace(/<!--.*?-->/g, "").replace(/<[^>]+>/g, " ").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ").replace(/ ([.,;:)])/g, "$1").trim();
const rows = fixtureRows();
const grid = (slug) => L.GRIDS.find((g) => g.slug === slug);

// 1. the publisher's figures, with the report
assert.ok(L.MONITOR_FLEET && L.MONITOR_FLEET.ercot, "the market monitor's count is held with its report");
const pub = L.MONITOR_FLEET.ercot;
assert.deepEqual([pub.year, pub.mw, pub.mwh], [2025, 17000, 31500]);
assert.match(pub.url, /^https:\/\/www\.potomaceconomics\.com\/.*2025-State-of-the-Market-Report-for-ERCOT\.pdf$/);

// 2. EIA's two rows, from the table: the end of the monitor's year
const mine = (variable) => rows.find((r) => r.entity === "iso:ercot" && r.variable === variable && r.ts_utc.slice(0, 7) === "2025-12");
const mw = mine("battery_operating_mw"), mwh = mine("battery_operating_mwh");
assert.ok(mw && mwh, "the fixture holds December 2025 for ERCOT");
for (const measure of ["mw", "mwh"]) {
  const v = L.view(rows, grid("ercot"), measure);
  assert.ok(v.monitor, `ERCOT's view holds the comparison (${measure})`);
  assert.equal(v.monitor.mw.value, mw.value);
  assert.equal(v.monitor.mwh.value, mwh.value);
  const html = renderToStaticMarkup(h(P.MonitorFleet, { v }));
  const said = words(html);
  const want = `ERCOT's market monitor puts Texas above 17,000 MW and 31,500 MWh at the end of 2025, where EIA lists ${L.whole(mw.value)} MW and ${L.whole(mwh.value)} MWh. ERCOT counts a battery once it can be dispatched, EIA once its owner reports it operating.`;
  assert.ok(said.includes(want), `${said} | wanted: ${want}`);
  assert.ok(html.includes(`data-check="${L.checkKey(mw)}"`) || html.includes(L.checkKey(mw).replace(/\|/g, "|")), "EIA's MW carries its check key");
  assert.ok(html.includes(L.checkKey(mwh)), "EIA's MWh carries its check key");
  assert.ok(html.includes(`href="${pub.url}"`), "the report is linked");
  assert.ok(!html.includes(String.fromCharCode(0x2014)));
}
// the list's own figures, to the MW and the MWh, on the table as cut for the fixture
assert.equal(L.whole(mw.value), "13,909");
assert.equal(L.whole(mwh.value), "21,579");

// 3. no other grid says it
for (const g of L.GRIDS) if (g.slug !== "ercot") {
  const v = L.view(rows, g, "mw");
  assert.equal(v.monitor, null, `${g.slug} holds no comparison`);
  assert.equal(renderToStaticMarkup(h(P.MonitorFleet, { v })), "");
}

// 4. in the view it stands in sight: before the first fold, after the summary
const src = fs.readFileSync(path.join(here, "..", "app", "storage", "buildout", "view.tsx"), "utf-8");
const at = src.indexOf("<MonitorFleet v={v} />");
assert.ok(at > 0, "the view draws it");
assert.ok(at > src.indexOf('data-summary="1"') && at < src.indexOf("<Fold "), "after the summary and outside every fold");
console.log(`ok: EIA ${L.whole(mw.value)} MW and ${L.whole(mwh.value)} MWh at the end of 2025 beside the monitor's 17,000 and 31,500`);
