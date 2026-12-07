// Energy Research Warehouse (ERW) site, chain 800, session 14100: the battery's after-tax model (lib/battery/aftertax.ts)
// against cases worked by hand in the comments. No server, no browser, no network.
//
//   node --import ./scripts/alias-register.mjs scripts/test-battery-aftertax.mjs     exits 1 if any check fails
import { register } from "node:module";
register("./alias-loader.mjs", import.meta.url);

const T = await import("../lib/battery/aftertax.ts");
const F = await import("../lib/battery/finance.ts");

let failed = 0;
function check(ok, what, detail = "") {
  if (!ok) failed++;
  console.log(`${ok ? "ok  " : "FAIL"} ${what}${detail ? `: ${detail}` : ""}`);
}
const near = (a, b, tol = 1e-9) => a !== null && b !== null && Math.abs(a - b) <= tol;
const allNear = (xs, ys, tol = 1e-9) => xs.length === ys.length && xs.every((x, i) => near(x, ys[i], tol));

// --- 1. The MACRS shares, computed from IRC 168(b) and (d)(1) -------------------------------------------------------
// 5-year, 200 percent declining balance (rate 0.4), half-year: y1 0.4 x 0.5 = 0.2; y2 0.8 x 0.4 = 0.32; y3 0.48 x 0.4 =
// 0.192; y4 0.288 x 0.4 = 0.1152 = 0.288 / 2.5 (the switch); y5 0.1728 / 1.5 = 0.1152; y6 what is left, 0.0576.
// Publication 946, table A-1, prints 20.00, 32.00, 19.20, 11.52, 11.52, 5.76: the page's own MACRS5.
check(allNear(T.macrsTable(5), [0.2, 0.32, 0.192, 0.1152, 0.1152, 0.0576], 1e-12), "5-year shares from the statute", JSON.stringify(T.macrsTable(5)));
check(allNear(T.macrsTable(5), F.MACRS5, 1e-12), "5-year shares equal the page's table (finance.ts MACRS5)");
// 7-year, rate 2/7: 1/7; 6/7 x 2/7 = 12/49; 30/49 x 2/7 = 60/343; 150/343 x 2/7 = 300/2401; then 750/2401 left with 3.5
// years: straight line 1500/16807 equals the declining balance's, and stays 1500/16807 in years 6 and 7; year 8 takes
// the 750/16807 left. Rounded: 14.29, 24.49, 17.49, 12.49, 8.92, 8.92, 8.92, 4.46 (table A-1 prints 8.93, 8.92, 8.93 in
// years 5 to 7, its rounding to a total of 100).
const seven = [1 / 7, 12 / 49, 60 / 343, 300 / 2401, 1500 / 16807, 1500 / 16807, 1500 / 16807, 750 / 16807];
check(allNear(T.macrsTable(7), seven, 1e-12), "7-year shares from the statute", JSON.stringify(T.macrsTable(7).map((v) => +(100 * v).toFixed(4))));
// 15-year, 150 percent (rate 0.1): y1 0.05, y2 0.095; y7 is the first straight-line year: what is left after six
// years, 0.95 x 0.9^5 = 0.5609655, over 9.5 years, 0.0590490.
const f15 = T.macrsTable(15);
check(f15.length === 16 && near(f15[0], 0.05, 1e-12) && near(f15[1], 0.095, 1e-12) && near(f15[6], (0.95 * 0.9 ** 5) / 9.5, 1e-12), "15-year: 16 shares, 0.05 and 0.095, straight line from year 7");
// 20-year, 150 percent (rate 0.075): y1 0.0375, 21 shares
const f20 = T.macrsTable(20);
check(f20.length === 21 && near(f20[0], 0.0375, 1e-12), "20-year: 21 shares, 0.0375 in year 1");
for (const y of T.RECOVERY) check(near(T.macrsTable(y).reduce((s, v) => s + v, 0), 1, 1e-12), `${y}-year shares add to 1`);

// --- 2. The credit rate (IRC 48E(a)(2)(B), (a)(3), (e)) -------------------------------------------------------------
const cc = (alternative, energyCommunity, domesticContent, constructionYear = 2026) => ({ alternative, energyCommunity, domesticContent, constructionYear, eligiblePct: 100 });
check(T.creditRate(cc(true, false, false)) === 30, "alternative rate alone: 30");
check(T.creditRate(cc(false, false, false)) === 6, "base rate alone: 6");
check(T.creditRate(cc(true, true, true)) === 50, "alternative with both adders: 30 + 10 + 10 = 50");
check(T.creditRate(cc(false, true, true)) === 10, "base with both adders: 6 + 2 + 2 = 10");
check([2026, 2032, 2033, 2034, 2035, 2036].map(T.phaseOut).join(",") === "100,100,100,75,50,0", "phase-out by the year construction begins (applicable year 2032)");
check(T.creditRate(cc(true, true, false, 2034)) === 30, "alternative with the energy community, begun 2034: 40 x 0.75 = 30");
check(T.statutoryBonus(true, 2026) === 100 && T.statutoryBonus(false, 2025) === 40 && T.statutoryBonus(false, 2026) === null, "the statute's bonus: 100, 40, or not read");

// --- 3. The page's own model is a special case ----------------------------------------------------------------------
// Federal only, 5-year, no bonus, a tax-paying owner, the credit taken at year 0 in full, augmentation expensed and the
// scenario's debt share: the flows are finance.ts's to the digit.
const base = {
  credit: null, monetize: "claim", transferPrice: null, creditYear: 0, owner: "taxpayer", federalPct: 21, statePct: 0, stateBonus: false,
  recovery: 5, bonusPct: 0, augmentation: "expense", debt: "share", dscr: null, sculpt: true, merchantCountedPct: 0, maxDebtPct: null, sizeKw: 100000,
};
const d4 = F.defaultsOf({ capex: 1110, fom: 22 });
for (const [label, a, ctx, credit] of [
  ["the 4-hour defaults, USD 80.40 per kW", d4, {}, null],
  ["with the 30 percent credit", { ...d4, itc: 30 }, {}, cc(true, false, false)],
  ["with 50 percent contracted at USD 10 and a 10-year term", { ...d4, itc: 30, cshare: 50, cprice: 10, term: 10 }, {}, cc(true, false, false)],
  ["under the fade method, augmentation every 5 years", { ...d4, method: 1, aug: 5 }, { hours: 4 }, null],
]) {
  const r = T.afterTax(a, 80.4, ctx, { ...base, credit });
  check(r !== null && allNear(r.flows, F.flows(a, 80.4, ctx), 1e-9), `the page's flows reproduced: ${label}`, r ? `NPV ${r.npv.toFixed(2)} against ${F.npv(a.hurdle, F.flows(a, 80.4, ctx)).toFixed(2)}` : "null");
}

// --- 4. Cases by hand: capex 1,000, no debt, revenue 300 a year flat, no O&M, a life of 6 years -------------------------
const h = { ...F.defaultsOf({ capex: 1000, fom: 0 }), share: 0, deg: 0, life: 6, hurdle: 10 };
const run = (t) => T.afterTax(h, 300, {}, { ...base, ...t });
const eq = (r) => r.flows.slice(1);
// (a) a tax-paying owner, 5-year, no bonus: depreciation 200, 320, 192, 115.2, 115.2, 57.6; taxable 100, -20, 108,
// 184.8, 184.8, 242.4; tax at 21 percent 21, -4.2, 22.68, 38.808, 38.808, 50.904; equity 300 less the tax.
let r = run({});
check(allNear(eq(r), [279, 304.2, 277.32, 261.192, 261.192, 249.096], 1e-9) && r.flows[0] === -1000, "(a) a tax-paying owner uses the year-2 loss", JSON.stringify(eq(r)));
// (b) standalone: year 2's loss of 20 is carried; year 3 deducts it (20 is under 80 percent of 108): tax 0.21 x 88 = 18.48
r = run({ owner: "standalone" });
check(allNear(eq(r), [279, 300, 281.52, 261.192, 261.192, 249.096], 1e-9) && near(r.years[1].fedNolLeft, 20) && near(r.years[2].fedNolUsed, 20), "(b) a standalone project carries the loss to year 3", JSON.stringify(eq(r)));
// (c) standalone with 100 percent bonus: year 1 taxable 300 - 1,000 = -700, carried. Years 2 and 3 deduct 240 each (80
// percent of 300), tax 0.21 x 60 = 12.6; year 4 deducts the last 220, tax 0.21 x 80 = 16.8; years 5 and 6 pay 63.
r = run({ owner: "standalone", bonusPct: 100 });
check(allNear(eq(r), [300, 287.4, 287.4, 283.2, 237, 237], 1e-9) && near(r.nolLeft, 0), "(c) bonus depreciation's loss carried within the 80 percent limit", JSON.stringify(eq(r)));
// the same with a tax-paying owner: year 1 tax 0.21 x -700 = -147, then 63 a year
r = run({ bonusPct: 100 });
check(allNear(eq(r), [447, 237, 237, 237, 237, 237], 1e-9), "(c') a tax-paying owner takes the bonus loss at once", JSON.stringify(eq(r)));
// (d) a state rate of 5: year 1 state tax 0.05 x 100 = 5; federal taxable 100 - 5 = 95, tax 19.95; together 24.95
r = run({ statePct: 5 });
check(near(r.years[0].stateTax, 5) && near(r.years[0].fedTax, 19.95) && near(eq(r)[0], 275.05), "(d) the state tax is deducted from federal taxable income (IRC 164(a)(3))");
// (e) state 5 without the federal bonus, federal bonus 100: year 1 state deducts MACRS 200: state tax 5; federal taxable
// 300 - 1,000 - 5 = -705, tax -148.05. Year 2: state taxable 300 - 320 = -20, state tax -1; federal 300 - 0 + 1 = 301, 63.21.
r = run({ statePct: 5, bonusPct: 100, stateBonus: false });
check(near(r.years[0].stateTax, 5) && near(r.years[0].fedTax, -148.05) && near(r.years[1].stateTax, -1) && near(r.years[1].fedTax, 63.21), "(e) a state that does not follow the bonus");
// (f) the 30 percent credit claimed by a standalone project of 1 MW (the USD 25,000 of 38(c) is USD 25 per kW): basis 1,000
// - 150 = 850; depreciation 170, 272, 163.2, 97.92, 97.92, 48.96; regular tax 27.3, 5.88, 28.728, 42.4368, 42.4368,
// 52.7184. Year 1 may use 27.3 - 0.25 x 2.3 = 26.725 (tax 0.575); year 2 all 5.88 (under 25); year 3 28.728 - 0.25 x
// 3.728 (tax 0.932); years 4 and 5 tax 0.25 x 17.4368 = 4.3592; year 6 0.25 x 27.7184 = 6.9296. Used 182.345, left 117.655.
r = run({ owner: "standalone", credit: cc(true, false, false), sizeKw: 1000 });
check(near(r.credit, 300) && near(r.basis, 850) && r.flows[0] === -1000, "(f) credit 300, basis 850, no cash at year 0");
check(allNear(r.years.map((y) => y.fedTax), [0.575, 0, 0.932, 4.3592, 4.3592, 6.9296], 1e-9) && near(r.creditLeft, 117.655, 1e-9), "(f) the credit carried within 38(c)(1)", JSON.stringify(r.years.map((y) => +y.fedTax.toFixed(6))));
// (g) the same credit sold under 6418 at 0.90: 270 of cash at year 0 (not income, 6418(b)); the basis is still cut
// (6418(g)(3)(A)): year 1 equity 300 - 27.3 = 272.7. In year 1 instead: flows[0] -1,000 and year 1 gets the 270.
r = run({ credit: cc(true, false, false), monetize: "transfer", transferPrice: 0.9 });
check(near(r.flows[0], -730) && near(eq(r)[0], 272.7) && near(r.basis, 850), "(g) the credit sold at 0.90 at year 0");
r = run({ credit: cc(true, false, false), monetize: "transfer", transferPrice: 0.9, creditYear: 1 });
check(near(r.flows[0], -1000) && near(eq(r)[0], 542.7), "(g') sold at 0.90 in year 1");
// (h) the debt by a coverage target: rate 10, term 2, 50 percent contracted at USD 10 per kW-month (60 a year), target
// 1.2 on the contract alone: each payment 50, the debt 50 / 1.1 + 50 / 1.21 = 86.776860; interest 8.677686 then
// 4.545455. A cap of 5 percent of capex: 50, each payment 50 x 50 / 86.776860 = 28.809524.
const hd = { ...h, rate: 10, term: 2, cshare: 50, cprice: 10 };
const D = T.debtOf(hd, 300, {}, { ...base, debt: "dscr", dscr: 1.2 });
check(near(D.amount, 50 / 1.1 + 50 / 1.21, 1e-9) && near(D.interest[1], 0.1 * (50 / 1.1 + 50 / 1.21), 1e-9) && near(D.interest[2], 50 / 1.1 / 10, 1e-9) && near(D.balance[2], 0, 1e-9) && D.service[3] === 0, "(h) sculpted debt on the contract, 1.2 times", JSON.stringify({ amount: D.amount, int: D.interest.slice(1, 3) }));
const Dl = T.debtOf(hd, 300, {}, { ...base, debt: "dscr", dscr: 1.2, sculpt: false });
check(near(Dl.amount, D.amount, 1e-9), "(h) level debt equals sculpted when the contract is flat");
const Dc = T.debtOf(hd, 300, {}, { ...base, debt: "dscr", dscr: 1.2, maxDebtPct: 5 });
check(near(Dc.amount, 50) && near(Dc.service[1], 50 * 50 / (50 / 1.1 + 50 / 1.21), 1e-9) && near(Dc.balance[2], 0, 1e-9), "(h) the cap scales the payments");
r = T.afterTax(hd, 300, {}, { ...base, debt: "dscr", dscr: 1.2 });
// income in years 1 and 2: 60 + 0.5 x 300 = 210; coverage 210 / 50 = 4.2
check(near(r.years[0].dscr, 4.2) && near(r.minDscr, 4.2) && near(r.flows[0], -(1000 - D.amount)), "(h) coverage of all the year's cash: 4.2");
// (i) a 7-year class over a 6-year life: the shares of years 7 and 8 (2,250/16,807) are deducted in year 6
r = run({ recovery: 7 });
check(near(r.years.reduce((s, y) => s + y.fedDepreciation, 0), 1000, 1e-9) && near(r.years[5].fedDepreciation, 1000 * (1500 + 2250) / 16807, 1e-9), "(i) the basis left at the end of the life is deducted in its last year");
// (j) augmentation capitalized: fade 10 percent, every 3 years, 2 hours, USD 100 per kWh: in year 3, (1 - 0.9^3) x 2 x
// 100 = 54.2; depreciated from year 4 on the 5-year table, its years 4 to 6 shares 0.2, 0.32, then 0.48 left in year 6
const ha = { ...h, method: 1, fade: 10, aug: 3, augcost: 100 };
r = T.afterTax(ha, 300, { hours: 2 }, { ...base, augmentation: "capitalize" });
const aug = (1 - 0.9 ** 3) * 2 * 100;
check(near(r.years[2].augmentation, aug, 1e-9) && near(r.years[2].ebitda, 300 * 0.81, 1e-9) && near(r.years[3].fedDepreciation, 115.2 + 0.2 * aug, 1e-9) && near(r.years[5].fedDepreciation, 57.6 + 0.48 * aug, 1e-9), "(j) augmentation capitalized and depreciated from the next year");

// --- 5. What is missing, and the grid ---------------------------------------------------------------------------------
check(T.afterTax(h, 300, {}, { ...base, statePct: null }) === null && T.check({ ...base, statePct: null })[0].startsWith("the state"), "no state rate: nothing computed, and it says so");
check(T.check({ ...base, credit: cc(true, false, false), monetize: "transfer" }).some((m) => /price/.test(m)), "a sale with no price: it says so");
check(T.check({ ...base, debt: "dscr" }).some((m) => /coverage target/.test(m)), "coverage sizing with no target: it says so");
const g = T.grid(h, 300, {}, { ...base, credit: cc(true, false, false), monetize: "transfer", transferPrice: 0.9 }, [-10, 0, 10], [0.85, 0.9]);
check(g.length === 3 * 4 * 2, "the grid: 3 capital costs x 4 pairs of adders x 2 prices");
const g0 = g.find((c) => c.capexPct === 0 && c.price === 0.9 && !c.energyCommunity && !c.domesticContent);
check(g0 && near(g0.npv, run({ credit: cc(true, false, false), monetize: "transfer", transferPrice: 0.9 }).npv), "the grid's middle cell is the scenario");
const gb = g.find((c) => c.capexPct === 0 && c.price === 0.9 && c.energyCommunity && c.domesticContent);
// both adders: 50 percent, credit 500, cash 450 against 270: 180 more at year 0, less the tax on 100 less basis (50 x the MACRS shares)
check(gb && gb.npv > g0.npv && near(T.afterTax(h, 300, {}, { ...base, credit: cc(true, true, true), monetize: "transfer", transferPrice: 0.9 }).credit, 500), "both adders: credit 500, a higher NPV");

console.log(failed ? `${failed} failed` : "all passed");
process.exit(failed ? 1 : 0);
