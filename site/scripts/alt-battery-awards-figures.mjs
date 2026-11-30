// Energy Research Warehouse (ERW) site, /cost-of-power/battery/awards (session 7705, 17 November 2026; on the page by
// chain 795's decision of 29 November 2026, entry 85). The page's own library (lib/storageawards.ts) run on
// the public tables as the warehouse writes them, cut as the page's reads cut them, so that the figures are
// pinned with the site's code: the 2-hour and the 4-hour model beside the awards,
// by month and by year, and the 2-hour model's gap in three parts.
//   node --import ./scripts/tsx-register.mjs scripts/alt-battery-awards-figures.mjs <tables dir>
import fs from "node:fs";
import path from "node:path";

const A = await import("../lib/storageawards.ts");
const dir = process.argv[2];
function read(table, entity, variables, from = "") {
  const want = new Set(variables), rows = [];
  let head = null;
  for (const line of fs.readFileSync(path.join(dir, `${table}.csv`), "utf-8").split(/\r?\n/)) {
    if (!line || line.startsWith("#")) continue;
    if (!head) { head = line; continue; }
    const c = line.split(",");
    if (c[0] !== entity || !want.has(c[1]) || (from && c[2] < from)) continue;
    rows.push({ variable: c[1], ts_utc: c[2], value: c[3] });
  }
  return rows;
}
const fleet = read(A.TABLE, A.ENTITY, A.VARIABLES);
const model = read(A.MODEL_TABLE, A.MODEL_ENTITY, [...A.MODEL_VARIABLES, ...A.MODEL_VARIABLES_4H]);
const offers = read(A.OFFERS_TABLE, A.ENTITY, A.OFFER_VARIABLES);
const firstOffer = offers.reduce((a, r) => (a === "" || r.ts_utc < a ? r.ts_utc : a), "");
const gapModel = read(A.MODEL_TABLE, A.MODEL_ENTITY, A.MODEL_GAP_VARIABLES, firstOffer);
const ms2 = A.monthsOf(fleet, model), ms4 = A.monthsOf(fleet, model, A.MODEL_PREFIX_4H);
const y2 = A.years(ms2).find((y) => y.y === "2026"), y4 = A.years(ms4).find((y) => y.y === "2026");
const g2 = A.gapOf(fleet, offers, gapModel);
const month = (ms, m) => ms.find((r) => r.m === m)?.model?.total ?? null;
const parts = (g) => g && { months: g.months, model: g.modelKw, awards: g.awardsKw, gap: g.gapKw, never: g.neverOfferedKw, unawarded: g.offeredNotAwardedKw, price: g.priceKw };
process.stdout.write(JSON.stringify({
  july: [month(ms2, "2026-07"), month(ms4, "2026-07")], january: [month(ms2, "2026-01"), month(ms4, "2026-01")],
  year2026: { months: y2.completeMonths, awards: y2.awardsComplete, model2: y2.modelComplete, model4: y4.modelComplete },
  gap2: parts(g2),
}));
