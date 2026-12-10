// Energy Research Warehouse (ERW) site, chain 820, session 15002 (part A item 1): one project, one year, from the page's
// own after-tax model (lib/battery/aftertax.ts), printed beside the hand calculation of
// docs/reviews/accelerator-2026-12-10/aftertax_read.md. No server, no network.
//
//   node --import ./scripts/alias-register.mjs scripts/c820-aftertax-year1.mjs
import { register } from "node:module";
register("./alias-loader.mjs", import.meta.url);

const T = await import("../lib/battery/aftertax.ts");
const F = await import("../lib/battery/finance.ts");

// ERCOT, 4 hours, perfect foresight, 100 MW; scenario A at the page's defaults; the last twelve months' revenue of the
// page's default case, USD 80.40 per kW (erw_2026_battery_replication.py, November 2025 to October 2026)
const a = F.defaultsOf({ capex: 1110, fom: 22 });
const revKw = 80.4;
const t = {
  credit: { alternative: true, energyCommunity: false, domesticContent: false, constructionYear: 2026, eligiblePct: 100 },
  monetize: "transfer", transferPrice: 0.92, creditYear: 0, owner: "standalone", federalPct: 21, statePct: 0, stateBonus: false,
  recovery: 5, bonusPct: 100, augmentation: "capitalize", debt: "share", dscr: null, sculpt: true, merchantCountedPct: 0, maxDebtPct: null, sizeKw: 100000,
};
const r = T.afterTax(a, revKw, { hours: 4 }, t);
const y = r.years[0];
const f = (v) => v.toFixed(4);
console.log(`credit rate ${r.rate}; credit ${f(r.credit)}; credit cash ${f(r.creditCash)}; basis ${f(r.basis)}; debt ${f(r.debt)}; equity in ${f(r.equityIn)}`);
console.log(`year 0 flow ${f(r.flows[0])}`);
console.log(`year 1: income ${f(y.income)}; fom ${f(y.fom)}; ebitda ${f(y.ebitda)}; debt service ${f(y.debtService)}; interest ${f(y.interest)}; principal ${f(y.principal)}`);
console.log(`year 1: federal depreciation ${f(y.fedDepreciation)}; federal taxable ${f(y.fedTaxable)}; loss carried ${f(y.fedNolLeft)}; regular tax ${f(y.regularTax)}; federal tax ${f(y.fedTax)}; state tax ${f(y.stateTax)}`);
console.log(`year 1: coverage ${y.dscr === null ? "none" : f(y.dscr)}; cash to equity ${f(y.equity)}`);
console.log(`life: NPV at ${a.hurdle} percent ${f(r.npv)} per kW (${(r.npv * 100000).toFixed(0)} USD for 100 MW); IRR ${r.irr === null ? "none" : f(r.irr)}; loss left at the end ${f(r.nolLeft)}`);
