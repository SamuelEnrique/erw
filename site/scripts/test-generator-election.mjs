// Energy Research Warehouse (ERW) site, chain 800, session 14100 (helper, wip/c800-s141-gen): the generator's negative-
// price dispatch and credit election (lib/generator/election.ts) against cases worked by hand in the comments, against
// the page's own finance (lib/seller/finance.ts), and on the page's own hours (data/seller/hybrid.json). No server, no
// browser, no network.
//
//   node scripts/test-generator-election.mjs             the assertions; exits 1 if any fails
//   node scripts/test-generator-election.mjs --figures   prints, as JSON, the figures the internal view draws at the
//                                                        defaults (tests/test_session14101_generator.py compares them
//                                                        with its Python mirror)
import fs from "node:fs";
import { register } from "node:module";
register("./alias-loader.mjs", import.meta.url);

const E = await import("../lib/generator/election.ts");
const F = await import("../lib/seller/finance.ts");
const H = await import("../lib/sellerhybrid.ts");
const M = await import("../lib/merchant.ts");

const HY = JSON.parse(fs.readFileSync(new URL("../data/seller/hybrid.json", import.meta.url), "utf-8"));
const defaultsOf = (fuel) => F.defaultsOf({ ...M.DEFAULTS[fuel], ...(fuel === "solar" ? { deg: F.SOLAR_DEG } : {}) });
const SIZE = 100000;   // the page's default, 100 MW

function figures(grid, fuel) {
  const days = H.daysOf(HY.grids[grid], fuel, 1), a = defaultsOf(fuel);
  const all = E.dispatch(days, -Infinity), stop = E.dispatch(days, 0);
  const base = { a, owner: "taxpayer", sizeKw: SIZE };
  const none = E.merchantCase(days, base, { kind: "none" }).result, itc30 = E.merchantCase(days, base, { kind: "itc", ratePct: 30 }).result;
  const be = E.breakevenPtc(days, base, 30);
  const sa = { ...base, owner: "standalone" };
  const saItc = E.merchantCase(days, sa, { kind: "itc", ratePct: 30 }).result;
  return { grid, fuel, hours: all.hours, all: { rev: all.revenueKw, energy: all.energyKw, bz: all.belowZeroKw, bzrev: all.belowZeroRevenueKw },
    stop: { rev: stop.revenueKw, energy: stop.energyKw, hours: stop.stoppedHours }, npvNone: none.npv, npvItc30: itc30.npv, breakeven: be,
    standaloneItc30: { npv: saItc.npv, lost: saItc.creditsLost } };
}

if (process.argv.includes("--figures")) {
  const out = [["ercot", "solar"], ["ercot", "wind"], ["caiso", "solar"], ["caiso", "wind"]].map(([g, f]) => figures(g, f));
  await new Promise((done) => process.stdout.write(JSON.stringify(out) + "\n", done));
  process.exit(0);
}

let failed = 0;
function check(ok, what, detail = "") {
  if (!ok) failed++;
  console.log(`${ok ? "ok  " : "FAIL"} ${what}${detail ? `: ${detail}` : ""}`);
}
const near = (a, b, tol = 1e-9) => a !== null && b !== null && Math.abs(a - b) <= tol;
const allNear = (xs, ys, tol = 1e-9) => xs.length === ys.length && xs.every((x, i) => near(x, ys[i], tol));

// --- 1. The statute's rates ---------------------------------------------------------------------------------------
check(E.itcRate(true, false, false) === 30 && E.itcRate(true, true, false) === 40 && E.itcRate(true, true, true) === 50, "48E: 30, 40 with an energy community, 50 with domestic content too");
check(E.itcRate(false, false, false) === 6 && E.itcRate(false, true, false) === 8 && E.itcRate(false, true, true) === 10, "48E at the base rate: 6, 8, 10");
check(near(E.ptcStatuteCents(true, false, false), 1.5) && near(E.ptcStatuteCents(true, true, false), 1.65) && near(E.ptcStatuteCents(true, true, true), 1.8) && near(E.ptcStatuteCents(false, false, false), 0.3),
  "45Y in the statute's dollars: 1.5 cents, 1.65 and 1.8 with the 10 percent increases, 0.3 at the base");
check(E.PTC_TERM === 10 && E.FEDERAL_RATE === F.TAX_RATE, "the credit's 10 years and the 21 percent rate are the page's own constants");

// --- 2. Dispatch, a day worked by hand -----------------------------------------------------------------------------
// Prices 30, -5, -40, 10 and output 0.5, 1, 1, 0 MWh per MW. Every hour: 15 - 5 - 40 + 0 = -30 USD per MW, 2.5 MWh;
// below zero 2 MWh for -45. Stopping below zero: 15 USD, 0.5 MWh, 2 hours stopped. Down to -20: 15 - 5 = 10, 1.5 MWh,
// 1 MWh at -5 below zero, 1 hour stopped. Per kW, each a thousandth.
{
  const day = [{ p: [30, -5, -40, 10], g: [0.5, 1, 1, 0] }];
  const a = E.dispatch(day, -Infinity), z = E.dispatch(day, 0), m = E.dispatch(day, -20);
  check(near(a.revenueKw, -0.03) && near(a.energyKw, 0.0025) && near(a.belowZeroKw, 0.002) && near(a.belowZeroRevenueKw, -0.045) && a.stoppedHours === 0, "every hour sold", JSON.stringify(a));
  check(near(z.revenueKw, 0.015) && near(z.energyKw, 0.0005) && near(z.stoppedKw, 0.002) && z.stoppedHours === 2 && z.belowZeroKw === 0, "stops below zero", JSON.stringify(z));
  check(near(m.revenueKw, 0.01) && near(m.energyKw, 0.0015) && near(m.belowZeroKw, 0.001) && m.stoppedHours === 1, "runs down to -20", JSON.stringify(m));
  // the stopping price: (1 - 0.21) p + 27.65 >= 0, so p >= -35; with no credit, 0
  check(near(E.stopBelow(27.65, 21), -35) && E.stopBelow(0, 21) === 0 && near(E.stopBelow(0.9 * 27.65, 21), -31.5), "the stopping price: -v / (1 - tax)");
}

// --- 3. The flows, worked by hand -----------------------------------------------------------------------------------
// capex 1,000, no debt, fom 0, no degradation, life 3, hurdle 10, tax 20; revenue 250 a year. MACRS 5-year: 200, 320, 192.
// taxable 50, -70, 58.
//   taxpayer: tax 10, -14, 11.6; flows -1,000, 240, 264, 238.4.
//   standalone: year 2's loss of 70 is carried; year 3 uses min(70, 0.8 x 58 = 46.4), taxable 11.6, tax 2.32;
//     flows -1,000, 240, 250, 247.68.
const H3 = { capex: 1000, share: 0, rate: 0, term: 1, fom: 0, deg: 0, life: 3, hurdle: 10, tax: 20, cshare: 0, cprice: 0, ppa: 3, itc: 0, ptc: 0 };
{
  const tp = E.flowsAfterTax({ a: H3, revKw: 250, energyKw: 2, election: { kind: "none" }, owner: "taxpayer", sizeKw: 1e6 });
  check(allNear(tp.flows, [-1000, 240, 264, 238.4]), "taxpayer, no credit", JSON.stringify(tp.flows));
  const sa = E.flowsAfterTax({ a: H3, revKw: 250, energyKw: 2, election: { kind: "none" }, owner: "standalone", sizeKw: 1e6 });
  check(allNear(sa.flows, [-1000, 240, 250, 247.68]), "standalone: the loss carried, 80 percent of year 3's income", JSON.stringify(sa.flows));
  // a 30 percent investment credit: 300 at year 0; basis 1,000 x (1 - 0.15) = 850, depreciation 170, 272, 163.2;
  // taxable 80, -22, 86.8.
  //   taxpayer: f0 = -1,000 + 300; tax 16, -4.4, 17.36; flows -700, 234, 254.4, 232.64.
  //   standalone, 100 MW (the USD 25,000 of 38(c) is 0.25 per kW): tax 16, 0 (loss 22), year 3
  //     86.8 - min(22, 69.44) = 64.8, tax 12.96. Year 1 may use 16 - 0.25 x (16 - 0.25) = 12.0625 of the credit,
  //     year 3 12.96 - 0.25 x (12.96 - 0.25) = 9.7825; the rest, 278.155, is never used.
  //     flows -1,000, 250 - 3.9375, 250, 250 - 3.1775.
  //   transfer at 0.9: f0 = -1,000 + 270; tax as standalone without the credit: 16, 0, 12.96.
  const itc = { kind: "itc", ratePct: 30 };
  const t2 = E.flowsAfterTax({ a: H3, revKw: 250, energyKw: 2, election: itc, owner: "taxpayer", sizeKw: 1e5 });
  check(allNear(t2.flows, [-700, 234, 254.4, 232.64]), "taxpayer, 30 percent credit at year 0, basis cut by half of it", JSON.stringify(t2.flows));
  const s2 = E.flowsAfterTax({ a: H3, revKw: 250, energyKw: 2, election: itc, owner: "standalone", sizeKw: 1e5 });
  check(allNear(s2.flows, [-1000, 246.0625, 250, 246.8225]) && near(s2.creditsLost, 278.155, 1e-9), "(f) the credit carried within 38(c)(1), the rest unused", JSON.stringify([s2.flows, s2.creditsLost]));
  const s3 = E.flowsAfterTax({ a: H3, revKw: 250, energyKw: 2, election: itc, owner: "standalone", sizeKw: 1 });
  check(allNear(s3.flows, [-1000, 250, 250, 250]) && near(s3.creditsLost, 300 - 16 - 12.96), "a taxpayer of 1 kW: under USD 25,000 of tax the credit takes it all");
  const x2 = E.flowsAfterTax({ a: H3, revKw: 250, energyKw: 2, election: itc, owner: "transfer", transferPrice: 0.9, sizeKw: 1e5 });
  check(allNear(x2.flows, [-730, 234, 250, 237.04]), "the credit sold at 0.9 at year 0, not income; losses carried", JSON.stringify(x2.flows));
  // a production credit of USD 10 per MWh on 2 MWh per kW: 20 a year in years 1 to 3, cash to a taxpayer, not income
  const p2 = E.flowsAfterTax({ a: H3, revKw: 250, energyKw: 2, election: { kind: "ptc", usdMwh: 10 }, owner: "taxpayer", sizeKw: 1e5 });
  check(allNear(p2.flows, [-1000, 260, 284, 258.4]), "a production credit, cash as it arises", JSON.stringify(p2.flows));
  // the bonus allowance at 100 percent: 1,000 in year 1; taxable -750, 250, 250; taxpayer tax -150, 50, 50
  const b2 = E.flowsAfterTax({ a: H3, revKw: 250, energyKw: 2, election: { kind: "none" }, owner: "taxpayer", bonusPct: 100, sizeKw: 1e5 });
  check(allNear(b2.flows, [-1000, 400, 200, 200]), "the bonus allowance, 100 percent in year 1", JSON.stringify(b2.flows));
  check(E.flowsAfterTax({ a: { ...H3, share: 60, rate: 8, term: 3 }, revKw: 250, energyKw: 2, election: { kind: "itc", ratePct: 40 }, owner: "taxpayer", sizeKw: 1e5 }).irr === null,
    "no IRR where the credit equals the equity (40 percent on 60 percent debt)");
}

// --- 4. The page's own flows, reproduced -------------------------------------------------------------------------
// With a tax-paying owner and every hour sold, the flows are finance.ts's flows to the last digit: no credit, a 30
// percent investment credit, and a production credit of 25 on the dispatch's energy, at each default.
for (const [grid, fuel] of [["ercot", "solar"], ["ercot", "wind"], ["caiso", "solar"], ["caiso", "wind"]]) {
  const days = H.daysOf(HY.grids[grid], fuel, 1), a = defaultsOf(fuel), d = E.dispatch(days, -Infinity);
  const c = { kind: "energy", energyKw: d.energyKw };
  const mine = (election) => E.flowsAfterTax({ a, revKw: d.revenueKw, energyKw: d.energyKw, election, owner: "taxpayer", sizeKw: SIZE }).flows;
  check(allNear(mine({ kind: "none" }), F.flows(a, d.revenueKw, c), 1e-9)
    && allNear(mine({ kind: "itc", ratePct: 30 }), F.flows({ ...a, itc: 30 }, d.revenueKw, c), 1e-9)
    && allNear(mine({ kind: "ptc", usdMwh: 25 }), F.flows({ ...a, ptc: 25 }, d.revenueKw, c), 1e-9),
  `the page's flows reproduced: ${grid} ${fuel}, no credit, ITC 30, PTC 25`);
}

// --- 5. The page's hours ----------------------------------------------------------------------------------------
// Every hour sold reproduces the pair file's own check of the plant alone (its "check" rows: USD per MW and MWh per MW
// over the twelve months, written by warehouse/derived/seller_hybrid.py).
for (const grid of ["ercot", "caiso"]) for (const fuel of ["solar", "wind"]) {
  const row = HY.grids[grid].check.find((r) => r.fuel === fuel);
  const d = E.dispatch(H.daysOf(HY.grids[grid], fuel, 1), -Infinity);
  check(row && near(d.revenueKw * 1000, row.plant, 1e-4) && near(d.energyKw * 1000, row.energy, 1e-4), `${grid} ${fuel}: the hybrid file's own check of the plant alone`, row ? `${d.revenueKw * 1000} against ${row.plant}` : "no check row");
}
{
  const f = figures("ercot", "solar"), base = { a: defaultsOf("solar"), owner: "taxpayer", sizeKw: SIZE };
  const days = H.daysOf(HY.grids.ercot, "solar", 1);
  check(f.breakeven !== null && near(E.ptcCase(days, base, f.breakeven).result.npv, f.npvItc30, 1e-3), "the breakeven production credit gives the investment credit's NPV", String(f.breakeven));
  check(f.stop.rev > f.all.rev && f.stop.energy < f.all.energy, "stopping below zero earns more and sells less");
  const s = E.merchantCase(days, { ...base, owner: "standalone" }, { kind: "itc", ratePct: 30 }).result;
  const used = s.years.reduce((t, y) => t + y.creditUsed, 0);
  check(near(used + s.creditsLost, 0.3 * 1375, 1e-9), "standalone: the credit used and the credit lost add to the credit", `${used} + ${s.creditsLost}`);
}

console.log(failed ? `${failed} failed` : "all passed");
process.exit(failed ? 1 : 0);
