"use client";
// Session 186: the decisions block of /cost-of-power/seller, as session 179 built it for the battery. An assumptions
// panel (eight assumptions, each with its default, the default's source and a Reset), two scenarios A and B set side by
// side on the same eight rows, and a sensitivity chart for the scenario in view. Everything is computed in the browser
// (lib/seller/finance.ts) from figures the page already shows: the last twelve months at the hub chosen, the capture
// price, the months and the pair with a battery. A change sends no request: the address is rewritten in place
// (history.replaceState) so that a comparison can be shared as a link. No sentence here judges: each states a number.
// The formulas are in docs/methods/generator_earns_algorithm.md, section 11.
//
// Session 195: the panel, the two columns, the row in words and the chart are the component the three decision pages
// share (components/decisions/ScenarioBlock.tsx); this file hands it the generator's fields, rows and figures. The two
// scenarios are held above the page's sections (SellerDecisions), and scenario A sets the headline: the headline's
// coverage, the line of one month of debt payments, the section "Debt coverage" and each month's coverage are computed
// here from A's fixed O&M and A's debt payments (CoverHeadline, MonthsOfA, CoverageOfA, DscrOfA). "Your plant" no
// longer holds those two fields; their names in an older link are read as scenario A's (lib/seller/finance.ts,
// parseScenarios). No usage count is sent from here: the owner's ruling of 11 October 2026.
//
// Session 212 (the owner's chain prompt of 12 October 2026, the battery page's layout): the page asks three questions.
// The block answers the second, "Is it worth building?", with ten assumptions now: the contract's share and price are
// scenario assumptions, 0 by default, so the default is fully merchant and every figure at a share of 0 is what it
// was (for solar and wind a share of the energy at a price per MWh; for a battery and a peaker a toll on a share of
// the capacity, USD per kW-month). The standalone contract panel and "With your contract" are gone; the headline's
// coverage reads A's contract. The sensitivity chart answers the third question, "What matters most", in a section of
// its own (SellerSensitivity), so the block is handed no chart. MonthsOfA, CoverageOfA and DscrOfA stay for a page
// that draws the months; this page's months are its CSV (months.csv/route.ts).
//
// Session 235 (the owner's task of 12 October 2026): scenario B can be a PPA. One button under the assumptions, "Make B
// a PPA" (for a battery and a peaker, a toll), sets B's contract share to 100 percent and its contract price to B's own
// breakeven PPA price, rounded up to the cent, and puts B in view; both scenarios still open as merchant and no
// default moves. The results table has one more row, "Breakeven PPA price": the contract price at which NPV at the
// hurdle rate is zero, on the scenario's contract share, or on the whole plant when the scenario holds no contract
// (lib/seller/finance.ts, breakevenPpa). The row that was there, the price at which coverage reaches 1.25 times, stays.
//
// Session 264 (the owner's list of 14 October 2026): the panel grows by one field, the eleventh assumption "PPA term,
// years" (lib/seller/finance.ts, SPECS.ppa): the contract and the breakeven PPA price run for it, cut to the project
// life; its default is the asset's life, so no default figure moves. The capture row's note names the capture rate.
//
// Session 353 (the chain of 20 October 2026, night): Financing holds the two tax credits (lib/seller/finance.ts, 0 by
// default), each only for an asset it is offered for (model.ts, CREDITS_OF; one not offered is held at 0), and the
// contract has a shape, as generated or a flat block (Facts.shape, chosen under "Your plant"). No default figure moves.
//
// Chain 795 (29 November 2026, the generator audit's finding 1): the federal income tax rate is an assumption, 21 by
// default, so NPV, IRR and the breakeven PPA price are after tax; at 0 each is what it was (lib/seller/finance.ts, taxInYear).
import { useCallback, useMemo, type ReactNode } from "react";
import { ScenarioBlock, ScenarioState, Sensitivity, useScenarios, type Bar as ChartBar, type Cell, type Chart, type Field, type Row, type Side, type Values, type View } from "@/components/decisions/ScenarioBlock";
import { HeadlineNumber, Tip } from "@/components/tool/ToolPage";
import { CAPACITY_BENCHMARK, usdShort } from "@/lib/batterystack";
import { ttm, type Month } from "@/lib/merchant";
// chain 1010, the GENERATORS group of Part 2: what the block says beside its figures (lib/seller/said.ts)
import { MERCHANT_COVER, PTC_SHOWN, USUAL_PPA_YEARS, WHOLE_FOM, creditCover, debtShareAt, npvOnAverage, npvWithCapacity, nthLowest } from "@/lib/seller/said";
import {
  CREDIT_KEYS, KEYS, REVENUE_KEY, SPECS, TARGET, asPpa, bound, breakevenPpa, breakevenToll, contractPrice, contractUnits, contractYears, coverage as coverageOf, debtUsd, defaultsOf, ppaShare, differenceWords, differing, isOldParam, isScenarioParam, monthCoverage, parseScenarios, resultOf, scenarioQuery, sensitivity,
  type Assumptions, type Contract, type Key, type Scenarios as Both, type YearRevenue,
} from "@/lib/seller/finance";
import type { SellerCarbon, SellerCarbonMarginal } from "@/lib/seller/carbon";
import { CoverageLine, MonthlyRevenue } from "./SellerCharts";
import { Hint, Missing, U, V, count, longMonth } from "./nums";

const num = (v: number, d = 2) => v.toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
const plain = (v: number) => v.toLocaleString("en-US", { maximumFractionDigits: 2 });
/** The words "after federal income tax at 21 percent" where a figure is after tax; nothing at a rate of 0. */
const afterTax = (a: Assumptions, pre = "", post = "") => ((a.tax ?? 0) > 0 ? `${pre}after federal income tax at ${plain(a.tax)} percent${post}` : "");
const usd = (v: number) => `USD ${usdShort(Math.round(v))}`;

/** What the page hands the block: figures it already shows, for the grid, hub, asset and size chosen. A figure that is
 * not held is null and its reason is beside it. */
export type Facts = {
  /** `size` is the asset in words, with its size: "100 MW of solar", "a 100 MW gas peaker" */
  mw: number; size: string;
  /** `deg` and `degSource`: the cited degradation default of a battery (session 196); absent for the other assets */
  costs: { capex: number; fom: number; life: number; capexNote: string; fomNote: string; lifeNote: string; deg?: number; degSource?: string };
  /** the last twelve months at the hub chosen: revenue in USD per kW (a peaker: its margin over fuel), energy in MWh per kW */
  twelve: { revenueKw: number; energyKw: number; span: string; at: string } | null; twelveWhy: string;
  money: string;
  /** the headline's price beside it: the capture price (solar, wind), the price while selling or running (battery, peaker) */
  capture: { price: number; flat: number; ratio: number; words: string } | null; captureLabel: string; captureWhy: string;
  /** the lowest month of every month held, USD for the reader's size */
  lowest: { month: string; usd: number; months: number } | null;
  /** session 7523 (the read, row 6): every month held, its revenue in USD and energy in MWh for the reader's size, so a
   * scenario with an energy contract finds its own lowest month (absent: the market's lowest month alone is drawn) */
  heldMonths?: { m: string; usd: number; mwh: number }[];
  /** the contract's form: a price for a share of the energy (solar, wind), or a toll on a share of the capacity */
  contract: "energy" | "toll";
  /** the co-optimized pair and the plant alone at day-ahead prices, USD for the reader's sizes */
  battery: { withIt: number; without: number; words: string; cost?: number } | null; batteryWhy: string;
  /** chain 1010, the GENERATORS group of Part 2. `asset`: solar, wind, battery or peaker. `rank`: where the last twelve
   * months stand among every run of twelve held months in a row, 1 the lowest (null when the scenarios are priced on
   * another window or at a node). `capacityLeftOut`: the grid whose capacity payment the page leaves out for this asset
   * (California, a gas peaker). `battery.cost`: what the battery beside the plant costs a year, USD */
  asset?: string; rank?: { n: number; of: number } | null; capacityLeftOut?: string | null;
  /** session 353: the tax credits offered for the asset; the contract's shape; the hub's flat price a block settles at */
  credits?: Key[]; shape?: "generated" | "block"; flat?: number | null;
  /** chain 1010, item GEN-10: the last three whole years held at this price point, each year's revenue in USD per kW
   * (the sensitivity chart's revenue row); null where three are not held, or (`yearsWhy` "node") at a node, whose basis
   * is held for the last twelve months alone */
  years?: YearRevenue[] | null; yearsWhy?: "node";
};
/** The contract the arithmetic reads: the page's form of it and the last twelve months' energy (session 212); session
 * 353: its shape, and the flat price a block is settled against. */
const contractOf = (f: Pick<Facts, "contract" | "twelve" | "shape" | "flat">): Contract => ({ kind: f.contract, energyKw: f.twelve?.energyKw ?? 0, shape: f.shape ?? "generated", flat: f.flat ?? null });

/** The parameters of the address the scenarios replace: their own, and the two old names read as scenario A's. */
const drop = (name: string) => isScenarioParam(name) || isOldParam(name);

/** The two scenarios of the page, held above its sections: the block edits them, the headline reads scenario A. */
export function SellerDecisions({ costs, mw, initial, credits = CREDIT_KEYS, children }: { costs: { capex: number; fom: number; life: number; deg?: number }; mw: number; initial: Record<string, string | undefined>; credits?: Key[]; children: ReactNode }) {
  const d = useMemo(() => defaultsOf(costs), [costs]);
  const query = useCallback((s: { a: Values; b: Values; view: View }) => scenarioQuery(s as unknown as Both, d), [d]);
  // session 353: a credit not offered for this asset is held at its default, none, whatever an address says
  const start = parseScenarios(initial, d, mw);
  for (const p of ["a", "b"] as View[]) for (const k of CREDIT_KEYS) if (!credits.includes(k)) start[p][k] = d[k];
  return <ScenarioState start={start} query={query} drop={drop}>{children}</ScenarioState>;
}

/** One month as the page's coverage figures read it: its revenue in USD for the reader's size, and whether it is held. */
export type MonthRevenue = { m: string; revenue: number; held: boolean; share: number };
/** What the page's coverage figures read of scenario A: its fixed O&M and its debt payments, written into the check
 * key the page's library is recomputed from, and the months with the coverage those two give (lib/merchant.ts, months
 * and ttm, to the letter). */
function useA(mw: number, keyAsOpened: string, rows: MonthRevenue[] = []) {
  const { s } = useScenarios<Assumptions>();
  const fom = s.a.fom, ds = debtUsd(s.a, mw);
  const key = keyAsOpened.replace(/(^|&)ds=[^&]*/, `$1ds=${ds}`).replace(/(^|&)fom=[^&]*/, `$1fom=${fom}`);
  const dsMonth = ds / 12;
  const ms = rows.map((r) => { const cfads = r.revenue - (fom * 1000 * mw) / 12; return { ...r, cfads, dscr: dsMonth > 0 ? cfads / dsMonth : null }; });
  return { a: s.a, fom, ds, key, dsMonth, ms, t: ttm(ms as unknown as Month[], ds) };
}

/** The third headline number: debt coverage over the last twelve months, at scenario A's fixed O&M and debt payments.
 * Session 212: with a contract in A the coverage is A's own, the contract plus the uncontracted share of the market,
 * and carries no check key (the table holds no contract); at a share of 0 it is the page's trailing-twelve-month
 * figure with its key, as before. */
export function CoverHeadline({ rows, mw, pre, facts }: { rows: MonthRevenue[]; mw: number; pre: string; facts?: Pick<Facts, "contract" | "twelve"> }) {
  const { a, ds, key, t } = useA(mw, pre, rows);
  const last = t.at(-1);
  const contracted = (a.cshare ?? 0) > 0 && !!facts?.twelve;
  const u = facts ? contractUnits(facts.contract) : null;
  const own = contracted ? coverageOf(a, facts!.twelve!.revenueKw, contractOf(facts!)) : null;
  return (
    <HeadlineNumber label="Debt coverage, last twelve months"
      value={!last ? <Missing why="No twelve consecutive months are held, so there is no twelve-month coverage." /> : ds > 0
        ? contracted ? <span data-stat="cover" data-headline-contract="1">{own === null ? "no debt" : num(own)}</span> : <span data-stat="cover"><V pre={key} stat="ttm_last" v={last.dscr} /></span>
        : <span data-stat="cover">no debt</span>}
      unit={last && ds > 0 ? "times" : undefined}
      note={last ? <>The twelve months to {longMonth(last.m)}: {contracted ? <span data-headline-contract="2">scenario A&apos;s contract ({plain(a.cshare)} {u!.shareUnit} at {u!.priceUnit.replace("USD", `USD ${plain(a.cprice)}`)}) plus the market on the rest, </span> : "revenue "}less fixed O&amp;M, over debt payments of USD <U pre={key} stat="ds" v={ds} /> a year.</> : null} />
  );
}

/** "Month by month": the chart with its line at one month of scenario A's debt payments, and the chart's legend. */
export function MonthsOfA({ rows, mw, pre }: { rows: MonthRevenue[]; mw: number; pre: string }) {
  const { ds, key, dsMonth } = useA(mw, pre);
  return (
    <>
      <MonthlyRevenue key={dsMonth} rows={rows} dsMonth={dsMonth} label="Revenue per month, USD; a dashed line marks one month of debt payments" />
      <p className="mb-2 flex flex-wrap gap-x-4 text-xs text-muted">
        <span><span aria-hidden="true" className="mr-1 inline-block h-2.5 w-2.5 bg-ink" />A month held</span>
        <span><span aria-hidden="true" className="mr-1 inline-block h-2.5 w-2.5 bg-accent" />Below a month of debt payments (USD <U pre={key} stat="ds" v={ds} /> a year over twelve)</span>
        <span><span aria-hidden="true" className="mr-1 inline-block h-2.5 w-2.5 bg-rule" /><Hint why="A month with less than 90 percent of its hours (a battery: days) priced is shown and not counted.">Under 90 percent held</Hint></span>
      </p>
    </>
  );
}

/** The section "Debt coverage", at scenario A's fixed O&M and debt payments. */
export function CoverageOfA({ rows, mw, pre }: { rows: MonthRevenue[]; mw: number; pre: string }) {
  const { fom, ds, key, ms, t } = useA(mw, pre, rows);
  const held = ms.filter((r) => r.held);
  const under1 = held.filter((r) => r.dscr !== null && r.dscr < 1), under125 = held.filter((r) => r.dscr !== null && r.dscr < 1.25);
  return (
    <>
      <p className="mb-2 max-w-3xl text-sm">
        <Hint why="Cash flow available for debt payments is the month's revenue less fixed O&M; coverage is that over one month of the annual debt payments.">Coverage</Hint> with fixed O&amp;M of {fom} USD/kW a year and debt payments of{" "}
        <U pre={key} stat="ds" v={ds} /> USD a year: of the <V pre={key} stat="n" v={held.length} d={count} /> months held,{" "}
        <strong><V pre={key} stat="under1" v={under1.length} d={count} /></strong> covered less than 1.0x and{" "}
        <strong><V pre={key} stat="under125" v={under125.length} d={count} /></strong> less than 1.25x.
        {t.length ? (
          <> Over trailing twelve months, coverage was <V pre={key} stat="ttm_last" v={t.at(-1)!.dscr} />x at {longMonth(t.at(-1)!.m)}, at its lowest{" "}
            <V pre={key} stat="ttm_min" v={Math.min(...t.map((r) => r.dscr))} />x; <V pre={key} stat="ttm_under1" v={t.filter((r) => r.dscr < 1).length} d={count} /> of {t.length} twelve-month
            windows fell under 1.0x and <V pre={key} stat="ttm_under125" v={t.filter((r) => r.dscr < 1.25).length} d={count} /> under 1.25x.</>
        ) : <> Twelve-month coverage: <Missing why="No twelve consecutive months are held here, so there is no trailing-twelve-month figure." />.</>}
      </p>
      {t.length >= 2 ? <CoverageLine key={`${fom}|${ds}`} rows={t.map((r) => ({ m: r.m, dscr: r.dscr }))} label="Trailing-twelve-month debt coverage; lines at 1.0 and 1.25 times" /> : null}
      {under1.length ? <p className="mt-1 text-xs text-muted">Months under 1.0x: {under1.map((r) => r.m).join(", ")}.</p> : null}
    </>
  );
}

/** One month's coverage in the fold "Every month", at scenario A's fixed O&M and debt payments. */
export function DscrOfA({ m, revenue, mw, pre }: { m: string; revenue: number; mw: number; pre: string }) {
  const { fom, key, dsMonth } = useA(mw, pre);
  return dsMonth > 0 ? <V pre={key} stat={`dscr:${m}`} v={(revenue - (fom * 1000 * mw) / 12) / dsMonth} /> : null;
}

/** What the block and the chart both read: the scenarios, the defaults, the two columns and the bars of the scenario
 * in view (session 212, as the battery's Scenarios.tsx holds them). */
function useBlock(f: Facts) {
  const { s } = useScenarios<Assumptions>();
  const d = useMemo(() => defaultsOf(f.costs), [f.costs]);
  const a = s[s.view];
  const scale = 1000 * f.mw;
  const c = contractOf(f);
  const col = (p: View) => ({ p, y: s[p], r: f.twelve ? resultOf(s[p], f.twelve.revenueKw, c) : null });
  const cols = { a: col("a"), b: col("b") };
  // chain 1010, item GEN-10: the revenue row, from the last three whole years the page holds (absent where they are not)
  const bars = f.twelve ? sensitivity(a, f.twelve.revenueKw, c, f.years ?? null) : [];
  const rev = bars.find((b) => b.key === REVENUE_KEY) ?? null;
  const side = (t: Side | null) => (t ? `${usd(t.v)} at ${plain(t.value)}` : "no step inside its bounds");
  // a side of the revenue row names its year: "USD -52.1 million on 2023 (USD 44.83 per kW)"
  const yearSide = (t: Side | null, y: string | undefined) => (t ? `${usd(t.v)} on ${y} (USD ${num(t.value)} per kW)` : "not held");
  const chartBars: ChartBar[] = bars.map((b) => ({ key: b.key, label: b.label, step: b.key === "cprice" ? contractUnits(f.contract).priceStep : b.step, base: b.base * scale, size: b.size * scale,
    down: b.down ? { value: b.down.value, v: b.down.npv * scale } : null, up: b.up ? { value: b.up.value, v: b.up.npv * scale } : null }));
  const chart: Chart | null = chartBars.length ? { bars: chartBars, moves: "NPV", axis: "NPV", fmt: usd, pad: 1,
    says: (b) => (b.key === REVENUE_KEY && rev
      ? `${b.label}: NPV is ${yearSide(b.down, rev.down?.year)} and ${yearSide(b.up, rev.up?.year)}; ${usd(b.base)} on ${f.twelve ? `${f.twelve.span} (USD ${num(f.twelve.revenueKw)} per kW)` : "the scenario's own revenue"}. Every assumption is held.`
      : `${b.label}, moved by ${b.step}: NPV is ${side(b.down)} and ${side(b.up)}; ${usd(b.base)} at ${plain(a[b.key as Key])}.`),
    sizeWords: (b) => usd(b.size), stepWords: (b) => (b.key === REVENUE_KEY ? `(${b.step})` : `by ${b.step}`),
    heads: ["NPV, lowered", "NPV, raised"], side: (b, t) => (b.key === REVENUE_KEY && rev ? yearSide(t, t === b.down ? rev.down?.year : rev.up?.year) : side(t)) } : null;
  return { s, d, a, scale, c, cols, chart, rev };
}

const tonsOf = (v: number) => Math.round(v).toLocaleString("en-US");

export function SellerScenarios({ facts: f, carbon = null, carbonMarginal = null }: { facts: Facts; carbon?: SellerCarbon | null; carbonMarginal?: SellerCarbonMarginal | null }) {
  const { s, d, a: inView, scale, c: contract, cols } = useBlock(f);
  const { update } = useScenarios<Assumptions>();
  // session 235: scenario B as a PPA (a toll for a battery and a peaker): the whole plant at B's own breakeven price
  const ppa = f.twelve ? asPpa(s.b, f.twelve.revenueKw, contractOf(f)) : null;
  type Col = (typeof cols)["a"];
  const u = contractUnits(f.contract);
  const sourceOf = (k: Key) => (k === "capex" ? `${SPECS[k].source}, ${f.costs.capexNote}` : k === "fom" ? `${SPECS[k].source}, ${f.costs.fomNote}` : k === "life" || k === "term" || k === "ppa" ? `${SPECS[k].source}, ${f.costs.lifeNote}` : k === "deg" && f.costs.degSource ? f.costs.degSource : SPECS[k].source);

  // chain 1010, GEN-07 and GEN-18: what stands beside two defaults, worked out for the scenario in view.
  // GEN-07, the fixed cost: Lazard's range is near the system's upkeep alone; a publisher's whole operating cost for the
  // asset (lib/seller/said.ts, WHOLE_FOM: NREL's for solar) and the coverage it would give.
  // GEN-18, the contract's length: the default is the asset's life; the breakeven price at 20 years beside it.
  const said = (k: Key): ReactNode => {
    if (!f.twelve) return null;
    const w = k === "fom" && f.asset ? WHOLE_FOM[f.asset] : undefined;
    if (w) {
      const cv = coverageOf({ ...inView, fom: w.usdKw }, f.twelve.revenueKw, contract);
      return <span data-said="fom"> It leaves out most property tax, insurance and land. {w.who}&apos;s whole operating cost for {f.asset} is USD {num(w.usdKw)} per kW a year{cv === null ? "" : `; coverage would then be ${num(cv)} times`}. Source: <a className="underline" href={w.url}>{w.source}</a>.</span>;
    }
    if (k === "ppa" && contractYears(inView) > USUAL_PPA_YEARS) {
      const at = breakevenPpa({ ...inView, ppa: USUAL_PPA_YEARS }, f.twelve.revenueKw, contract), own = breakevenPpa(inView, f.twelve.revenueKw, contract);
      if (at === null || own === null) return null;
      return <span data-said="ppa-term"> Few contracts run this long. At {USUAL_PPA_YEARS} years the price is USD {num(at)} {u.priceUnit.replace("USD ", "")}: scenario {s.view.toUpperCase()}&apos;s breakeven {f.contract === "energy" ? "PPA price" : "toll"}, USD {num(own)} at {plain(contractYears(inView))} years.</span>;
    }
    return null;
  };
  // session 353: a tax credit is a field only for an asset it is offered for
  const fields: Field[] = KEYS.filter((k) => !CREDIT_KEYS.includes(k) || (f.credits ?? CREDIT_KEYS).includes(k)).map((k) => {
    const sp = SPECS[k];
    // session 212: the contract's units are the asset's (a share of the energy at a price per MWh; a toll on the capacity)
    const unit = k === "cshare" ? u.shareUnit : k === "cprice" ? u.priceUnit : sp.unit;
    return { key: k, label: sp.label, unit, min: sp.min, max: sp.max, whole: sp.whole, note: <>Default {plain(d[k])}. {sourceOf(k)}.{sp.hover ? <Tip id={`default-${k}`} label={sp.label.toLowerCase()}>{sp.hover}</Tip> : null}{said(k)}</> };
  });
  // chain 1010, the sentences under the table, each worked out for scenario A (lib/seller/said.ts)
  const average = f.twelve ? npvOnAverage(s.a, contract, f.years) : null;
  const bench = f.capacityLeftOut ? CAPACITY_BENCHMARK[f.capacityLeftOut] ?? null : null;
  const withCapacity = (kwYear: number) => (f.twelve ? npvWithCapacity(s.a, f.twelve.revenueKw, contract, kwYear) * scale : 0);
  const credit = f.twelve && (f.credits ?? []).includes("ptc") ? creditCover(s.a, f.twelve.revenueKw, contract) : null;
  const bank = f.asset ? MERCHANT_COVER[f.asset] ?? null : null;
  const bankShare = bank && f.twelve ? debtShareAt(s.a, f.twelve.revenueKw, contract, bank.times) : null;
  const none = (why: string, v = "not held"): Cell => ({ v, raw: null, why });
  const noDebt: Cell = { v: "no debt", raw: null };
  const row = (key: string, label: string, note: string, cell: (c: Col) => Cell): Row => ({ key, label, note, cell: (p) => cell(cols[p]) });
  const block = f.shape === "block" && f.contract === "energy" && f.flat !== null && f.flat !== undefined;
  const contractNote = (c: Col) => (c.y.cshare > 0 ? `contract ${plain(c.y.cshare)} percent at USD ${plain(c.y.cprice)} ${u.priceUnit.replace("USD ", "")}${block ? `, a flat block settled at the hub's average of USD ${num(f.flat!)}` : ""}; ` : "");
  // session 353: the tax credits a scenario holds, in words, where a row reads them
  const creditWords = (y: Assumptions) => [y.itc > 0 ? SPECS.itc.words(y.itc) : "", y.ptc > 0 ? SPECS.ptc.words(y.ptc) : ""].filter(Boolean).join(" and ");
  const rows: Row[] = [
    row("revenue", `${f.money}, last twelve months`, "USD per kW, the market's",
      () => (f.twelve ? { v: `USD ${num(f.twelve.revenueKw)}`, raw: f.twelve.revenueKw, note: `${f.twelve.span}, priced at ${f.twelve.at}` } : none(f.twelveWhy))),
    row("capture", f.captureLabel, "USD per MWh, and the capture rate: its percent of the flat average of every hour",
      () => (f.capture ? { v: `USD ${num(f.capture.price)}`, raw: f.capture.price, note: `a capture rate of ${num(f.capture.ratio, 1)} percent of USD ${num(f.capture.flat)}; ${f.capture.words}` } : none(f.captureWhy))),
    row("month", "The worst month", `the lowest of the months held, for ${f.size}`,
      (c) => {
        if (!f.lowest) return none(f.twelveWhy);
        const cover = monthCoverage(c.y, f.lowest.usd / scale);
        // session 7523 (the read, row 6): a scenario with an energy contract as generated has its own worst month, the
        // contract's share paid at its price on the month's energy and the market on the rest, as the coverage row counts
        // it; the market's worst month stays in the note. A block is drawn as before (its monthly volume is not held here).
        if (f.contract === "energy" && c.y.cshare > 0 && !block && f.heldMonths?.length) {
          const sh = c.y.cshare / 100;
          const withIt = f.heldMonths.map((h) => ({ m: h.m, usd: (1 - sh) * h.usd + sh * h.mwh * c.y.cprice }));
          const w = withIt.reduce((lo, h) => (h.usd < lo.usd ? h : lo), withIt[0]);
          const cw = monthCoverage(c.y, w.usd / scale);
          return { v: usd(w.usd), raw: w.usd, note: `${longMonth(w.m)}, of ${withIt.length} months, with the contract (${plain(c.y.cshare)} percent at USD ${plain(c.y.cprice)} per MWh on that month's energy, the market on the rest)${cw === null ? "" : `; coverage that month ${num(cw)} times`}. In the market alone: ${f.lowest.month}, ${usd(f.lowest.usd)}${cover === null ? "" : `, ${num(cover)} times`}` };
        }
        return { v: usd(f.lowest.usd), raw: f.lowest.usd, note: `${f.lowest.month}, of ${f.lowest.months} months; ${cover === null ? "no debt" : `coverage that month ${num(cover)} times, in the market`}` };
      }),
    row("coverage", "Debt coverage", "last twelve months: the contract plus the market on the rest, less fixed O&M, over debt payments",
      (c) => (c.r ? (c.r.coverage === null ? noDebt : { v: `${num(c.r.coverage)} times`, raw: c.r.coverage, note: `${contractNote(c)}debt payments ${usd(c.r.debt * scale)} a year${creditWords(c.y) ? "; tax credits not counted" : ". No tax credit is counted."}` }) : none(f.twelveWhy))),  // chain 1010, GEN-03
    row("npv", "NPV at the hurdle rate", `to equity, for ${f.size}`,
      (c) => (c.r ? { v: usd(c.r.npv * scale), raw: c.r.npv, note: `USD ${num(c.r.npv)} per kW at ${plain(c.y.hurdle)} percent${afterTax(c.y, ", ")}${creditWords(c.y) ? `, with the ${creditWords(c.y)}` : ""}` } : none(f.twelveWhy))),
    row("irr", "IRR", "to equity, percent a year",
      (c) => (c.r ? (c.r.irr === null ? { v: "none", raw: null, note: `no single rate from -99 to 1,000 percent sets NPV${afterTax(c.y, ", ", ",")} to zero` } : { v: `${num(c.r.irr, 1)} percent`, raw: c.r.irr, note: afterTax(c.y) || undefined }) : none(f.twelveWhy))),
    // chain 1010, GEN-09: the price is solved on the first year's energy and costs, and the row says so
    row("contract", `Contract price at which coverage reaches ${TARGET} times in the first year`,
      f.contract === "energy" ? "a contract for the whole of the energy, USD per MWh" : "a toll on the whole of the capacity, USD per kW-month",
      (c) => {
        if (f.contract === "toll") { const t = breakevenToll(c.y); return t === null ? noDebt : { v: `USD ${num(t)}`, raw: t }; }
        if (!f.twelve) return none(f.twelveWhy);
        const p = contractPrice(c.y, f.twelve.energyKw);
        return p === null ? noDebt : { v: `USD ${num(p)}`, raw: p, note: `on ${Math.round(f.twelve.energyKw * 1000).toLocaleString("en-US")} MWh a year per MW, ${f.twelve.span}` };
      }),
    // session 235: the breakeven PPA price, the contract price at which NPV is zero (lib/seller/finance.ts, breakevenPpa)
    row("ppa", f.contract === "energy" ? "Breakeven PPA price" : "Breakeven toll, NPV at zero",
      `the contract price at which NPV at the hurdle rate, after the federal income tax, is zero, ${u.priceUnit}`,
      (c) => {
        if (!f.twelve) return none(f.twelveWhy);
        const share = ppaShare(c.y), p = breakevenPpa(c.y, f.twelve.revenueKw, contractOf(f));
        if (p === null) return none("The last twelve months hold no energy to price a contract on.", "none");
        const on = `on ${plain(share)} ${u.shareUnit} for a PPA term of ${plain(contractYears(c.y))} years${c.y.cshare > 0 ? "" : ", the scenario holding no contract"}`;
        if (p <= 0) return { v: "none needed", raw: p, note: `NPV is at or above zero with the contracted share paid nothing; ${on}` };
        return { v: `USD ${num(p)}`, raw: p, note: `${on}${c.y.cshare > 0 ? `; the scenario's own price is USD ${plain(c.y.cprice)}` : ""}` };
      }),
    row("battery", "Revenue with and without the battery beside it", "the co-optimized pair and the plant alone, energy at day-ahead prices",
      // chain 1010, GEN-16: the battery's own cost a year, which no figure of the table counts (model.ts, Facts.battery.cost)
      () => (f.battery ? { v: `${usd(f.battery.withIt)} with`, raw: f.battery.withIt, note: `${usd(f.battery.without)} without; ${f.battery.words}${f.battery.cost === undefined ? "" : `. The battery's own cost is in no figure of this table: ${usd(f.battery.cost)} a year at this page's battery defaults (its fixed O&M and the payments on its debt; the equity's return is not in it)`}` } : none(f.batteryWhy, "not modeled"))),
    // chain 820, session 15005 (part A item 5): the CO2 row, the internal view only (page.tsx hands `carbon` only there,
    // and only for solar and wind). The output is the model's, the same in A and B, so B less A is 0 t
    ...(carbon ? [row("co2", "CO2 of its output, last twelve months", `metric tons, for ${f.size}, at the grid's average rate in each hour it produced; not the CO2 it displaces`,
      (c) => {
        const t = carbon.tPerMw * f.mw;
        const out = carbon.daysOut;
        const days = out.length ? `over ${carbon.days - out.length} of ${carbon.days} days; left out, no intensity held: ${out.slice(0, 4).join(", ")}${out.length > 4 ? ` and ${out.length - 4} more` : ""}` : `over all ${carbon.days} days`;
        const rate = carbon.kgPerMwh === null ? "" : `${num(carbon.kgPerMwh, 1)} kg per MWh; `;
        return { v: `${tonsOf(t)} t`, raw: Math.round(t * 1000) / 1000, note: `${c.p === "b" ? "B less A: 0 t, the two differ in money, not in output; " : ""}${longMonth(carbon.first)} to ${longMonth(carbon.last)}; ${rate}${days}` };
      })] : []),
    // chain 840, session 15802: the CO2 its output displaces at EPA AVERT's marginal rate, beside the row above (unchanged)
    ...(carbonMarginal ? [row("co2m", "CO2 its output displaces at the marginal rate, last twelve months", `metric tons, for ${f.size}, at EPA AVERT's marginal rate (2023 fleet) for the hour of day and month`,
      (c) => {
        const m = carbonMarginal;
        const t = m.tPerMw * f.mw;
        const rate = m.kgPerMwh === null ? "" : `${num(m.kgPerMwh, 1)} kg per MWh; `;
        const epa = m.epaKgPerMwh === null ? "" : `; EPA's published ${f.size.includes("wind") ? "onshore wind" : "utility solar"} rate, ${num(m.epaKgPerMwh, 1)} kg per MWh, gives ${tonsOf((m.epaTPerMw ?? 0) * f.mw)} t`;
        return { v: `${tonsOf(t)} t`, raw: Math.round(t * 1000) / 1000, note: `${c.p === "b" ? "B less A: 0 t; " : ""}${rate}over the same ${m.days - m.daysOut.length} of ${m.days} days as the average row${epa}` };
      })] : []),
  ];

  return (
    <ScenarioBlock
      fields={fields} defaults={d} bound={(k, v) => bound(k as Key, v, d)} head={`For ${f.size}`} rows={rows}
      // session 298: the panel in a section that opens and closes, as the battery page's Financing (session 296); open to start
      fold={{ id: "financing", title: "Financing", summary: (a, view) => `Scenario ${view.toUpperCase()}: ${plain(a.share)}% debt at ${plain(a.rate)}%, ${plain(a.hurdle)}% hurdle, ${(a.tax ?? 0) > 0 ? `${plain(a.tax)}% tax, ` : ""}${a.cshare > 0 ? `${SPECS.cshare.short(a.cshare)}, ${SPECS.cprice.short(a.cprice)}` : "no contract"}${a.itc > 0 ? `, ${SPECS.itc.short(a.itc)}` : ""}${a.ptc > 0 ? `, ${SPECS.ptc.short(a.ptc)}` : ""}` }}
      differing={differing(s.a, s.b)} short={(k, v) => SPECS[k as Key].short(v)} differs={differenceWords(s.a, s.b)}
      sentence={cols.a.r && f.twelve ? (
        <>
          <p className="mt-3 max-w-3xl text-sm" data-npv-sentence="a">
            Scenario A, {f.size}: at a hurdle rate of {plain(s.a.hurdle)} percent{afterTax(s.a, " and ")}, NPV is {usd(cols.a.r.npv * scale)}.
            {/* chain 1010, GEN-11: what the NPV repeats, where those twelve months stand among the runs of twelve held, and
                the NPV on the mean of the last three whole years (lib/seller/said.ts) */}
            {f.rank ? (
              <span data-said="repeats" data-rank={`${f.rank.n}|${f.rank.of}`}> This repeats the last twelve months&apos; {f.money.toLowerCase()} for the whole life{s.a.deg > 0 ? ", less the fade," : ""} with no growth in prices.
                Those months are the {nthLowest(f.rank.n, f.rank.of)} of the {f.rank.of} twelve month spans held.{average ? ` On the ${average.from} to ${average.to} average the NPV would be ${usd(average.npv * scale)}.` : ""}</span>
            ) : null}
            {/* chain 1010, GEN-17: the capacity payment the page leaves out, the sentence of the battery page (BAT-07) for a
                plant whose capacity counts whole; priced only when a published benchmark is held with its link */}
            {f.capacityLeftOut ? (bench
              ? <span data-capacity-left-out="seller"> Leaves out resource adequacy, about USD {num(12 * bench.usdPerKwMonth, 0)} per kW a year for this plant at {bench.who}&apos;s {bench.year} benchmark ({plain(bench.usdPerKwMonth)} per kW-month on its whole capacity; <a className="underline" href={bench.url}>{bench.source}</a>). With it this plant&apos;s NPV would be {usd(withCapacity(12 * bench.usdPerKwMonth))}.</span>
              : <span data-capacity-left-out="seller"> Leaves out resource adequacy, and this page holds no price of it. Each USD 1 per kW-month paid on its whole capacity is USD 12 per kW a year and moves this plant&apos;s NPV by {usd(withCapacity(12) - withCapacity(0))}.</span>) : null}
          </p>
          {/* chain 1010, GEN-03: the production credit beside the coverage that counts none */}
          {credit ? (
            <p className="mt-2 max-w-3xl text-sm" data-said="credit">
              At the production credit the Annual Technology Baseline uses, USD {plain(PTC_SHOWN.usdMwh)} per MWh (<a className="underline" href={PTC_SHOWN.url}>{PTC_SHOWN.source}</a>), the federal credit would be
              USD {num(credit.creditKw)} per kW in year one, against USD {num(f.twelve.revenueKw)} per kW of power sold; counted at {plain(PTC_SHOWN.counted * 100)} percent, coverage would be {num(credit.cover)} times.
            </p>
          ) : null}
          {/* chain 1010, GEN-08: the debt share is a convention; the share a bank's coverage would carry, when one is held */}
          <p className="mt-2 max-w-3xl text-sm" data-said="debt">
            Sixty percent is Lazard&apos;s convention for comparing costs, not a loan on offer.
            {bank && bankShare !== null ? <> At the {plain(bank.times)} times one bank asked in {bank.year} of {f.asset} with no contract, this revenue would carry debt of {Math.round(bankShare)} percent of the cost (<a className="underline" href={bank.url}>{bank.source}</a>).</> : null}
          </p>
        </>
      ) : null}
      chart={null}
      foot={(
        <p className="mt-4 border-t border-rule pt-3 text-xs text-muted" data-ppa="1">
          <button type="button" data-make-ppa="1" disabled={!ppa} className="mr-2 border border-accent bg-white px-3 py-1 text-accent disabled:text-muted"
            onClick={() => { if (ppa) update({ ...s, b: ppa, view: "b" }); }}>Make B a {f.contract === "energy" ? "PPA" : "toll"}</button>
          {ppa
            ? <>Sets scenario B&apos;s contract share to 100 {u.shareUnit} and its contract price to <span data-ppa-price={ppa.cprice}>USD {num(ppa.cprice)}</span> {u.priceUnit.replace("USD ", "")}: B&apos;s breakeven {f.contract === "energy" ? "PPA price" : "toll"}, the price at which its NPV is zero with its other assumptions as they are, rounded up to the cent. A starting point to move to an offer in hand; no published price is held. A and every default stay as they are.</>
            : <>Scenario B cannot be made a contract here: {f.twelve ? "the last twelve months hold no energy to price one on" : f.twelveWhy}</>}
          {carbon ? (
            <span className="mt-2 block" data-carbon-method="1">
              CO2 method<Tip id="seller-carbon-method" label="the CO2 method">Each hour of the twelve months: the plant&apos;s output in the model (its grid&apos;s whole {f.size.includes("wind") ? "wind" : "solar"} fleet that hour over the fleet&apos;s nameplate that month, EIA-930 and EIA-860M) times the grid&apos;s carbon intensity in that hour ({carbon.table}, {carbon.entity}, kg CO2 per MWh consumed, EIA). This is the average rate of the grid in the hours the plant produced, not the CO2 its output displaces{carbonMarginal ? "; the row under it gives the CO2 displaced at the marginal rate (its method is beside this one)." : ": the warehouse holds no marginal rate for this plant."} A day with output in an hour with no intensity is left out whole; nothing is scaled up for it. Built {carbon.built.slice(0, 10)}; intensity retrieved {carbon.retrieved}.</Tip>
            </span>
          ) : null}
          {carbonMarginal ? (
            <span className="mt-1 block" data-carbon-marginal-method="1">
              Marginal CO2 method<Tip id="seller-carbon-marginal-method" label="the marginal CO2 method">The same hours, output and days as the row above, with each hour&apos;s rate the marginal CO2 rate of the fossil units that answer a small change in load: EPA AVERT v4.3&apos;s displacement on its 2023 regional data files ({carbonMarginal.table}, {carbonMarginal.entity}). The rate is the mean of 2023&apos;s hours with the same month and hour of day, not the rate of each hour of the twelve months. EPA&apos;s own 2023 rate for the resource ({carbonMarginal.epaTable}, {carbonMarginal.epaVariable}) is given beside it for a check. AVERT models fossil units only, so an hour when curtailed solar is on the margin still gets a fossil rate. Built {carbonMarginal.built.slice(0, 10)}.</Tip>
            </span>
          ) : null}
        </p>
      )}
    />
  );
}

/** Session 212: the sensitivity chart of the scenario in view, in the page's third section, with one line on how to
 * read it (the battery page's BatterySensitivity). Drawn only when the scenario has a result. */
export function SellerSensitivity({ facts: f }: { facts: Facts }) {
  const { s, chart, rev } = useBlock(f);
  if (!chart) return <p className="max-w-3xl text-sm text-muted" data-sensitivity-none="1">No twelve consecutive months are held, so there is no NPV to move.</p>;
  return (
    <>
      <p className="mb-2 max-w-3xl text-sm" data-how-to-read="1">
        Each row moves one assumption of scenario {s.view.toUpperCase()} down and up by the step named, holds the others, and draws where NPV lands from the
        scenario&apos;s own NPV (the line); the longest bars are the assumptions that matter most.
        {rev && rev.down && rev.up && f.twelve ? (
          <span data-revenue-row={`${rev.down.year}|${rev.up.year}`}> The revenue row is not a step: it holds every assumption and prices the scenario on the lowest and
            on the highest of the last three whole years held, {rev.down.year} (USD {num(rev.down.value)} per kW) and {rev.up.year} (USD {num(rev.up.value)} per kW),
            where the line is priced on {f.twelve.span} (USD {num(f.twelve.revenueKw)} per kW).</span>
        ) : f.yearsWhy === "node" ? (
          <span data-revenue-row="node"> No revenue row is drawn at a node: the node&apos;s basis is held for the last twelve months alone.</span>
        ) : (
          <span data-revenue-row="none"> No revenue row is drawn: three whole years in a row are not held here.</span>
        )}
      </p>
      <Sensitivity c={chart} view={s.view} />
    </>
  );
}
