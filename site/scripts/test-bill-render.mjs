// Energy Research Warehouse (ERW) site, session 7533 (chain 304): /learn/bill at the done line, drawn to HTML with the
// site's own code, no build. The faults this session fixed, each held here, and the decisions fold.
//   node --import ./scripts/tsx-register.mjs scripts/test-bill-render.mjs
// tests/test_session7533_bill.py runs it. Exits 1 on any failed check.
import fs from "node:fs";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const rules = JSON.parse(fs.readFileSync(new URL("../data/bill_rules.json", import.meta.url), "utf-8"));
const { BillCalc } = await import("../app/learn/bill/BillCalc.tsx");
const { BILL_DECISIONS, BillDecisions } = await import("../app/learn/bill/Decisions.tsx");
const { Num, heldBy, BILL_GRID } = await import("../components/Num.tsx");
const lib = await import("../lib/bill.ts");

let pass = 0, fail = 0;
const check = (ok, what) => { ok ? pass++ : fail++; console.log(`${ok ? "ok  " : "FAIL"} ${what}`); };
const W = { price: 40, month: "2026-09", partial: false };
const wholesale = Object.fromEntries(lib.BILL_KEYS.map((k) => [k, W]));
const clone = (o) => JSON.parse(JSON.stringify(o));
const draw = (r, first) => renderToStaticMarkup(h(BillCalc, { rules: r, wholesale, ...(first ? { first } : {}) }));
// the visible words only (the bar's width in its style attribute is not printed)
const noisy = (html) => (html.replace(/<[^>]+>/g, " ").match(/\d+\.\d{7,}/g) ?? []);

// 1. A bill's figures are not held for a license: no bill is in a held grid, and a total reads no table
for (const k of lib.BILL_KEYS) {
  check(heldBy(`bill|${k}|total`) === null, `bill|${k}|total is not held`);
  check(heldBy(`bill|${k}|wholesale|2026-09-01T00:00:00Z`) === null, `bill|${k}|wholesale is not held (${BILL_GRID[k]})`);
  check(heldBy(`bill|${k}|share|2026-09-01T00:00:00Z`) === null, `bill|${k}|share is not held`);
  check(BILL_GRID[k] === rules.bills[k].iso, `BILL_GRID of ${k} is the rules file's iso (${rules.bills[k].iso})`);
  const html = renderToStaticMarkup(h(Num, { check: `bill|${k}|total`, raw: 229.6299 }, "229.63"));
  check(html.includes(`data-check="bill|${k}|total"`) && !html.includes("license needed"), `the ${k} total draws as a checked number`);
}
check(heldBy("bill|ZZ|share|2026-09-01T00:00:00Z") !== null, "a bill of no known grid is held, as before");
check(heldBy("series|cost_of_power_monthly|isone:.H.INTERNAL_HUB|rt_load_weighted|2026-09-01T00:00:00Z") !== null, "an ISO-NE row of cost_of_power_monthly is still held");
check(heldBy("series|cost_of_power_monthly|ercot:HB_HUBAVG|rt_load_weighted|2026-09-01T00:00:00Z") === null, "an ERCOT row of cost_of_power_monthly is shown");

// 2. A computed kWh in a line's words is printed to a tenth (16.9 x 30 printed 506.99999999999994)
check(lib.kwhs(16.9 * 30) === "507" && lib.kwhs(333 * 1.3) === "432.9" && lib.kwhs(195) === "195", "kwhs prints to a tenth");
{
  const r = clone(rules);
  r.bills.SCE.defaults.season = "summer";
  const html = draw(r, "SCE");
  check(html.includes("507 kWh within the Region 9 baseline"), "SCE, summer, Region 9: 507 kWh within the baseline");
  check(noisy(html).length === 0, `SCE, summer, Region 9: no floating-point noise (${noisy(html).join(", ")})`);
}
{
  const r = clone(rules);
  r.bills.SDGE.defaults.baseline_kwh = 333;
  const html = draw(r, "SDGE");
  check(html.includes("432.9 kWh (up to 130 percent of your 333 kWh allowance)"), "SDG&E, a 333 kWh allowance: 432.9 kWh");
  check(noisy(html).length === 0, "SDG&E: no floating-point noise");
}
let worst = [];
for (const season of ["summer", "winter"]) {
  for (const t of Object.keys(rules.bills.CA.baseline_quantities.code_B)) for (const kwh of [150, 600, 1234]) {
    const r = clone(rules); Object.assign(r.bills.CA.defaults, { season, territory: t, kwh });
    worst = worst.concat(noisy(draw(r)));
  }
  for (const g of Object.keys(rules.bills.SCE.baseline_quantities.basic)) for (const kwh of [150, 600, 1234]) {
    const r = clone(rules); Object.assign(r.bills.SCE.defaults, { season, region: g, kwh });
    worst = worst.concat(noisy(draw(r, "SCE")));
  }
}
check(worst.length === 0, `every PG&E territory and SCE region, both seasons, three uses: no floating-point noise (${worst.slice(0, 3).join(", ")})`);

// 3. SCE's summer has no super off-peak hours: the field says so in summer, and only there
{
  const r = clone(rules);
  r.bills.SCE.defaults.season = "summer";
  check(draw(r, "SCE").includes('data-sce-summer-super="1"'), "SCE, summer: the line under the super off-peak share");
  check(!draw(rules, "SCE").includes("data-sce-summer-super"), "SCE, winter: no such line");
  r.bills.SDGE.defaults.season = "summer";
  check(!draw(r, "SDGE").includes("data-sce-summer-super"), "SDG&E, summer: no such line (its super off-peak hours run all year)");
  const a = lib.billTOU(rules, "SCE", { ...lib.defaultsTOU(rules, "SCE"), season: "summer", superShare: 0 }).total;
  const b = lib.billTOU(rules, "SCE", { ...lib.defaultsTOU(rules, "SCE"), season: "summer", superShare: 0.5 }).total;
  check(Math.abs(a - b) < 1e-9, "SCE, summer: the super off-peak share moves nothing (as the line says)");
}

// 4. The calculator opens on PG&E unless told otherwise
check(draw(rules).includes("Base Services Charge (Income Tier 3)"), "the calculator opens on PG&E");
check(draw(rules, "TXC").includes("Delivery (CenterPoint)"), "first=TXC opens on CenterPoint");

// 5. The decisions fold
{
  const html = renderToStaticMarkup(h(BillDecisions));
  check(html.includes('data-decisions="7533"') && !/<details[^>]* open/.test(html), "the fold is drawn, closed to start");
  check((html.match(/data-decision="/g) ?? []).length === BILL_DECISIONS.length && BILL_DECISIONS.length === 14, `14 choices (${BILL_DECISIONS.length})`);
  check(BILL_DECISIONS.every((d) => html.includes(`data-decision-default="${d.key}"`) && html.includes(`data-decision-source="${d.key}"`)), "each choice has its default and its source in a tip");
  check(html.includes('href="/data/methods/bill"'), "the fold links the method note");
  check(!html.includes(String.fromCharCode(0x2014)), "no em dash in the fold");  // chain 1010: the dash by its code, so this file holds none
  for (const d of BILL_DECISIONS.filter((x) => /Change it in the field "([^"]+)"/.test(x.text))) {
    const field = d.text.match(/Change it in the field "([^"]+)"/)[1];
    const any = lib.BILL_KEYS.some((k) => draw(rules, k).includes(field.replace(/'/g, "&#x27;")));
    check(any, `the field "${field}" the fold names is on the calculator`);
  }
}
// chain 1010 (BIL-07): "Everything else" in two parts where the bill has its own lines for power (wholesale at 40 here:
// 600 kWh x 0.0870 = 52.20, less 24.00 of wholesale energy = 28.20; the total 95.28 less 52.20 = 43.08. BIL-08 moved
// both: they were 30.42 and 40.85 on the energy charge of 0.0907 and the delivery lines read in September 2026)
{
  const html = draw(clone(rules), "TX");
  const i = html.indexOf("the charge for power above the wholesale price"), before = html.slice(0, Math.max(0, i));
  check(i > 0 && before.lastIndexOf("<details") < before.lastIndexOf("</details>") && html.includes('data-bill-power-above="1">$28.20<') && html.includes('data-bill-rest="1">$43.08<'),
    "Oncor: the charge for power above the wholesale price and the rest, outside a fold");
  const usdOf = (re) => Number((html.match(re) ?? [0, "NaN"])[1]);
  const a = usdOf(/data-bill-power-above="1">\$([\d.]+)</), r = usdOf(/data-bill-rest="1">\$([\d.]+)</), e = usdOf(/Everything else, \$([\d.]+):/);
  check(Math.abs(a + r - e) < 0.011, `Oncor: the two parts sum to everything else (${a} + ${r} = ${e})`);
  const s = draw(clone(rules), "SDGE");
  check(!s.includes("data-bill-split") && s.includes('data-bill-no-split="1"') && s.includes("Everything else, $"), "SDG&E: one total rate, so no split, and the page says so");
}

// chain 1010 (BIL-09): Edison's links are pages of sce.com a visitor can open, and the words after each link say where
// the sheet is on the page
{
  const html = draw(clone(rules), "SCE");
  const hrefs = [...html.matchAll(/<a href="(https:[^"]+)"/g)].map((m) => m[1]).filter((h) => /sce|edison/i.test(h));
  check(hrefs.length > 0 && hrefs.every((h) => h.startsWith("https://www.sce.com/")) && !html.includes("sharepoint")
    && html.includes("</a>; on that page of SCE&#x27;s tariff book, open Residential Rates, then the file ELECTRIC_SCHEDULES_TOU-D)"),
    "SCE: every source link is a page of sce.com, with where the sheet is on it");
}

// chain 1010 (BIL-08): Oncor's Rider MG (December only) and Rider IS (ended with December 2026) are not monthly lines; a
// note under the table names both, outside a fold
{
  const html = draw(clone(rules), "TX");
  const i = html.indexOf('data-not-monthly="1"'), before = html.slice(0, Math.max(0, i)), tbody = html.slice(html.indexOf("<tbody>"), html.indexOf("</tbody>"));
  check(!tbody.includes("Mobile Generation Rider (MG)") && !tbody.includes("Interim Surcharge (IS)") && i > 0 && before.lastIndexOf("<details") < before.lastIndexOf("</details>")
    && html.includes("Mobile Generation Rider (MG), $0.001027 per kWh: charged once a year") && html.includes("Interim Surcharge (IS), $0.003633 per kWh: ended with December 2026")
    && html.includes("Rider MG shall be effective each December calendar month.") && html.includes("Rider IS shall remain in effect through December 2026."),
    "Oncor: the two riders are not lines, and the note under the table names both with their reasons");
  check(!draw(clone(rules), "TXC").includes("data-not-monthly"), "CenterPoint: no such note");
}

// chain 1010 (BIL-04): SDG&E opens on the coastal zone's allowance and the hours in force since 1 April 2026
{
  const html = draw(clone(rules), "SDGE");
  check(html.includes("358.8 kWh (up to 130 percent of the coastal zone&#x27;s 276 kWh allowance, 9.2 kWh a day for 30 days)"), "SDG&E as it opens: the coastal zone's allowance");
  check(html.includes('data-sdge-zone="1"') && ["Coastal: 9 kWh a day in summer, 9.2 in winter", "Inland: 10.4", "Mountain: 13.6", "Desert: 15.9"].every((w) => html.includes(w)), "SDG&E: the four climate zones are offered");
  check(html.includes("287.84") && !html.includes("332.91"), "SDG&E as it opens: 287.84");
  check(noisy(html).length === 0, `SDG&E as it opens: no floating-point noise (${noisy(html).join(", ")})`);
}

const page = fs.readFileSync(new URL("../app/learn/bill/page.tsx", import.meta.url), "utf-8");
check(/<BillDecisions \/>\s*\n\s*<TableDownloads/.test(page), "the page mounts the fold above the downloads");

console.log(`${pass} of ${pass + fail} passed`);
if (fail) process.exitCode = 1;
