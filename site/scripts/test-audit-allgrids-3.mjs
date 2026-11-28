// Session 11415 (chain 770, part D), finding 3 of docs/reviews/allgrids-model-audit-2026-11-28.md: the regions
// section's hovers did not say where a price is read (the reference hub, a trading hub), the clock of its periods
// (UTC days), the dollars a price is in (each hour's own), or that the queue is of generators, not loads. Drawn to HTML
// with the site's own code on the files of the head; words only: every figure drawn is its file's own, as before.
//   node --import ./scripts/tsx-register.mjs scripts/test-audit-allgrids-3.mjs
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
const draw = (query) => renderToStaticMarkup(h(RegionsSection, { q: Object.fromEntries(new URLSearchParams(query)) }));
const head = (html, key) => (html.match(new RegExp(`<th[^>]*data-sr-col="${key.replace(/\./g, "\\.")}"[^>]*>([\\s\\S]*?)</th>`)) ?? ["", ""])[1];
const row = (html, id) => (html.match(new RegExp(`<tr[^>]*data-sr-row="${id}"[^>]*>([\\s\\S]*?)</tr>`)) ?? ["", ""])[1];
const cell = (r, key) => (r.match(new RegExp(`<td[^>]*data-sr-cell="${key.replace(/\./g, "\\.")}"[^>]*>([\\s\\S]*?)</td>`)) ?? ["", ""])[1];
const figs = (html) => [...html.matchAll(/data-check="(pf\|siting\/regions\/[^"]+)" data-raw="([^"]+)"[^>]*>([^<]*)</g)].map((m) => ({ key: ent(m[1]), raw: m[2], text: m[3] }));

// the words, on any files
ok(L.periodClock("2025-11-01..2026-10-31") === ", UTC days" && L.periodClock("2025-12-31") === "" && L.periodClock(null) === "", "a period of days is said to be in UTC days; a single day or none adds nothing");
ok(L.columnNote({ key: "price.mean_da", section: "price", unit: "USD/MWh" }).includes("reference hub") && L.columnNote({ key: "price.mean_da", section: "price", unit: "USD/MWh" }).includes("not adjusted for inflation"), "a price column says its hub and its dollars");
ok(L.columnNote({ key: "queue.active_mw", section: "queue", unit: "MW" }).includes("generators and storage") && L.columnNote({ key: "queue.active_mw", section: "queue", unit: "MW" }).includes("not loads"), "the queue says it is of generators, not loads");
ok(L.refHubWords("caiso:TH_SP15_GEN-APND") === "CAISO SP15 trading hub" && L.refHubWords("x:Y") === "x:Y" && L.refHubWords(null) === null, "a reference hub in words, else its code");

const got = loadRegions();
if (got.state !== "files") {
  console.log(`ok: ${n} checks of finding 3 (the files are the contract's examples: the drawn checks are skipped)`);
} else {
  const html = draw("view=allgrids");
  const priceTip = tips(head(html, "price.mean_da")).join(" ");
  ok(priceTip.includes("reference hub") && priceTip.includes("not the price where a load settles") && priceTip.includes("Hours in UTC") && priceTip.includes("each hour's own dollars"), `the day-ahead price column's hover says its hub, its clock and its dollars (${priceTip.slice(0, 160)})`);
  ok(tips(head(html, "tightness.peak_mw")).join(" ").includes("Period: 1 Nov 2025 to 31 Oct 2026, UTC days."), "the peak's column says its period is in UTC days");
  ok(tips(head(html, "queue.active_mw")).join(" ").includes("generators and storage asking to connect to the grid, not loads"), "the queue's column says it is of generators and storage");
  const cal = row(html, "region-cal");
  ok(tips(cell(cal, "price.mean_da")).join(" ").startsWith("Day-ahead price, mean, California, at the CAISO SP15 trading hub, USD/MWh."), `California's price names its hub (${tips(cell(cal, "price.mean_da"))[0]?.slice(0, 120)})`);
  ok(tips(cell(row(html, "op-ercot"), "price.mean_da")).join(" ").includes("ERCOT, at the ERCOT Hub Average"), "ERCOT's price names its hub");
  const opened = draw("view=allgrids&sropen=op-ercot");
  ok(tips(opened).some((t) => t.includes("Mean price by month") && t.includes("each year's own dollars, not adjusted for inflation")), "a price's whole years say they are each year's own dollars");
  ok(!tips(opened).some((t) => t.includes("Peak demand, ERCOT by month") && t.includes("dollars")), "a count that is no price says nothing of dollars");
  ok(L.tableCsv(got.table, got.table.rows, got.table.columns.filter((c) => c.key === "price.mean_da"), "/cost-of-power?view=allgrids#regions").split("\n")[2].includes("reference hub"), "the CSV's line for a price column says its hub");
  // words only: every figure drawn is its file's own, in the value check's form
  for (const q of ["view=allgrids", "view=allgrids&sropen=op-ercot", "view=allgrids&sra=op-caiso&srb=op-spp"]) {
    const f = figs(draw(q));
    ok(f.length > 50 && f.every((x) => pfValue(x.key) === Number(x.raw)), `${q}: each of the ${f.length} figures is its file's own`);
  }
  console.log(failed ? `${failed} of ${n} checks failed` : `ok: ${n} checks of finding 3 (the hovers say the hub, the clock, the dollars and the queue's kind)`);
}
process.exitCode = failed ? 1 : 0;
