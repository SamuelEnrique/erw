// Chain 800, session 14100 (helper, wip/c800-s141-gen; Samuel's part F of 6 December 2026, the generator tool in the
// internal view only). "Negative prices and the credit election": a server component, drawn by page.tsx only when the
// request carries the internal view's cookie (lib/internalview.ts, internalRequest), so a reviewer's or a visitor's
// browser receives none of it, in the HTML or in the payload. Every figure is lib/generator/election.ts on the hours the
// page already reads (data/seller/hybrid.json: the main hub's day-ahead price and the fleet's output per MW, hour by
// hour, over the pair's twelve months) and on scenario A as the address holds it. Nothing is fetched and nothing is
// written. The method, every step and source: docs/methods/generator_earns_algorithm.md, section 14.
import { ToolTable } from "@/components/tool/ToolPage";
import { hubName, monthName } from "@/lib/capture";
import type { Assumptions } from "@/lib/seller/finance";
import { daysOf, type HybridGrid } from "@/lib/sellerhybrid";
import {
  FEDERAL_RATE, ITC_ALTERNATIVE, ITC_EC_ALTERNATIVE, PTC_ALTERNATIVE_CENTS, PTC_TERM, breakevenPtc, dispatch, itcRate, merchantCase, ptcCase,
  type Day, type Election, type Owner, type Result,
} from "@/lib/generator/election";

const two = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const whole = (v: number) => v.toLocaleString("en-US", { maximumFractionDigits: 0 });
const pct = (v: number | null) => (v === null ? "none" : `${v.toFixed(1)}`);

/** The figures a test and scripts read: the element carries data-gen-election and each figure its own data key. */
function Fig({ k, v, text }: { k: string; v: number | null; text: string }) {
  return <span data-gen={k} data-raw={v === null ? "" : String(v)}>{text}</span>;
}

export function GeneratorElection({ grid, fuel, a, mw, transferPrice }: { grid: HybridGrid | undefined; fuel: "solar" | "wind" | null; a: Assumptions; mw: number; transferPrice: number | null }) {
  if (!fuel) return null;
  const f = grid?.fuels[fuel];
  if (!grid || !f) {
    return <p className="mt-6 max-w-3xl text-sm" data-gen-election="none">Negative prices and the credit election (internal view): held for ERCOT and CAISO at their main hub, where the page holds the fleet&apos;s output hour by hour (the pair&apos;s file); not for this grid.</p>;
  }
  const days: Day[] = daysOf(grid, fuel, 1);
  const hub = hubName(grid.hub), span = `${monthName(f.months[0])} to ${monthName(f.months[f.months.length - 1])}`;
  const sizeKw = mw * 1000, tax = a.tax ?? FEDERAL_RATE;
  const all = dispatch(days, -Infinity), stop = dispatch(days, 0);
  const owners: [Owner, string][] = [["taxpayer", "A tax-paying owner"], ["standalone", "A project company alone"], ...(transferPrice !== null ? [["transfer", `Credit sold at ${two(transferPrice)}`] as [Owner, string]] : [])];
  const itc30 = ITC_ALTERNATIVE, itc40 = itcRate(true, true, false);
  const be = Object.fromEntries(owners.map(([o]) => [o, breakevenPtc(days, { a, owner: o, sizeKw, transferPrice: transferPrice ?? undefined }, itc30)])) as Record<Owner, number | null>;

  type Row = { key: string; label: string; run: (o: Owner) => { result: Result; threshold: number } | null };
  const merch = (e: Election) => (o: Owner) => { const c = merchantCase(days, { a, owner: o, sizeKw, transferPrice: transferPrice ?? undefined }, e); return { result: c.result, threshold: c.dispatch.threshold }; };
  const ptc = (v: (o: Owner) => number | null) => (o: Owner) => { const x = v(o); if (x === null) return null; const c = ptcCase(days, { a, owner: o, sizeKw, transferPrice: transferPrice ?? undefined }, x); return { result: c.result, threshold: c.dispatch.threshold }; };
  const rows: Row[] = [
    { key: "none", label: "No credit, stops below zero", run: merch({ kind: "none" }) },
    { key: "itc30", label: `Investment credit (48E), ${itc30} percent`, run: merch({ kind: "itc", ratePct: itc30 }) },
    { key: "itc40", label: `Investment credit, ${itc40} percent (with an energy community)`, run: merch({ kind: "itc", ratePct: itc40 }) },
    { key: "ptcbe", label: `Production credit (45Y) at the price that equals ${itc30} percent`, run: ptc((o) => be[o]) },
    ...(a.ptc > 0 ? [{ key: "ptcA", label: `Production credit at scenario A's USD ${two(a.ptc)} per MWh`, run: ptc(() => a.ptc) }] : []),
    ...(a.itc > 0 && a.itc !== itc30 && a.itc !== itc40 ? [{ key: "itcA", label: `Investment credit at scenario A's ${two(a.itc)} percent`, run: merch({ kind: "itc", ratePct: a.itc }) }] : []),
  ];
  const cell = (r: Row, o: Owner) => {
    const x = r.run(o);
    if (!x) return <span key={o} className="italic text-muted" data-gen={`${r.key}|${o}|npv`} data-raw="">no such price under USD 200</span>;
    return (
      <span key={o}>
        <Fig k={`${r.key}|${o}|npv`} v={x.result.npv} text={two(x.result.npv)} />
        <span className="block text-xs text-muted">IRR <Fig k={`${r.key}|${o}|irr`} v={x.result.irr} text={pct(x.result.irr)} />{x.result.creditsLost > 0.005 ? <>; credit unused <Fig k={`${r.key}|${o}|lost`} v={x.result.creditsLost} text={two(x.result.creditsLost)} /></> : null}</span>
      </span>
    );
  };
  const below = (all.belowZeroKw / all.energyKw) * 100, gain = ((stop.revenueKw - all.revenueKw) / all.revenueKw) * 100;
  const bt = be.taxpayer;
  const btDisp = bt === null ? null : ptcCase(days, { a, owner: "taxpayer", sizeKw }, bt).dispatch;

  return (
    <div className="mt-8 border-t border-rule pt-4" data-gen-election={`${grid.name.toLowerCase()}|${fuel}`}>
      <h3 className="mb-2 font-serif text-lg">Negative prices and the credit election <span className="text-sm font-normal text-muted">(internal view)</span></h3>
      <p className="mb-3 max-w-3xl text-sm">
        On the hours the page holds hour by hour: {grid.name}&apos;s {fuel} fleet per MW against {hub}&apos;s day-ahead price, {span} ({whole(all.hours)} hours, the pair&apos;s file),
        not the real-time figures above. The plant above sells every hour; here it sold <Fig k="below_share" v={below} text={below.toFixed(1)} /> percent of its energy below zero,
        and stopping in those hours earns <Fig k="stop_gain" v={gain} text={gain.toFixed(1)} /> percent more.
      </p>
      <ToolTable caption={`${grid.name} ${fuel} at ${hub}, day-ahead, ${span}: the plant by its rule for stopping, per kW`} minWidth={640}
        head={["Rule", "Revenue, USD per kW", "Energy, MWh per kW", "Sold below zero, MWh per kW", "Revenue below zero, USD per kW", "Hours stopped"]}
        rows={[
          { key: "all", cells: ["Sells every hour (the page)", <Fig key="r" k="all|rev" v={all.revenueKw} text={two(all.revenueKw)} />, <Fig key="e" k="all|energy" v={all.energyKw} text={all.energyKw.toFixed(3)} />, <Fig key="b" k="all|bz" v={all.belowZeroKw} text={all.belowZeroKw.toFixed(3)} />, <Fig key="v" k="all|bzrev" v={all.belowZeroRevenueKw} text={two(all.belowZeroRevenueKw)} />, "0"] },
          { key: "stop", cells: ["Stops below zero (merchant, no credit)", <Fig key="r" k="stop|rev" v={stop.revenueKw} text={two(stop.revenueKw)} />, <Fig key="e" k="stop|energy" v={stop.energyKw} text={stop.energyKw.toFixed(3)} />, "0", "0", <Fig key="h" k="stop|hours" v={stop.stoppedHours} text={whole(stop.stoppedHours)} />] },
          ...(btDisp ? [{ key: "ptc", cells: [`Runs down to USD ${two(btDisp.threshold)} (the credit below, after tax)`, <Fig key="r" k="ptc|rev" v={btDisp.revenueKw} text={two(btDisp.revenueKw)} />, <Fig key="e" k="ptc|energy" v={btDisp.energyKw} text={btDisp.energyKw.toFixed(3)} />, <Fig key="b" k="ptc|bz" v={btDisp.belowZeroKw} text={btDisp.belowZeroKw.toFixed(3)} />, <Fig key="v" k="ptc|bzrev" v={btDisp.belowZeroRevenueKw} text={two(btDisp.belowZeroRevenueKw)} />, <Fig key="h" k="ptc|hours" v={btDisp.stoppedHours} text={whole(btDisp.stoppedHours)} />] }] : []),
        ]} />
      <p className="mb-3 mt-4 max-w-3xl text-sm">
        The election, to equity after federal tax at {two(tax)} percent: net present value at scenario A&apos;s {two(a.hurdle)} percent, USD per kW, with scenario A&apos;s capital cost, debt, fixed O&amp;M,
        degradation and life (as the address held them when the page was drawn), merchant (a contract of scenario A is not applied here), 5-year MACRS with no bonus allowance, as the page.
      </p>
      <ToolTable caption="The credit election by owner: NPV to equity after federal tax, USD per kW, and IRR, percent" minWidth={640}
        head={["Credit", ...owners.map(([, w]) => w)]}
        rows={rows.map((r) => ({ key: r.key, cells: [r.label, ...owners.map(([o]) => cell(r, o))] }))} />
      <p className="mt-2 max-w-3xl text-sm" data-gen-breakeven="1">
        {bt !== null
          ? <>For a tax-paying owner the production credit is worth more than a {itc30} percent investment credit above USD <Fig k="be|taxpayer" v={bt} text={two(bt)} /> per MWh in each of its {PTC_TERM} years.</>
          : <>For a tax-paying owner no production credit under USD 200 per MWh is worth a {itc30} percent investment credit.</>}
        {" "}The statute writes the credit as {PTC_ALTERNATIVE_CENTS} cents per kWh (USD {two(PTC_ALTERNATIVE_CENTS * 10)} per MWh) with the wage and apprenticeship requirements met (45Y(a)(2)(B)), in 1992 dollars, raised each year by the inflation adjustment factor of 45Y(c) and rounded to a tenth of a cent; the year&apos;s amount is not held in this repository: compare the price here with the year&apos;s published amount.
        {be.standalone === null ? <> A project company alone has no taxable income to use either credit against in its life at these revenues, so a credit it cannot sell is lost.</> : null}
        {" "}Energy community: {ITC_EC_ALTERNATIVE} points on the investment credit, 10 percent on the production credit.
      </p>
      <p className="mt-2 max-w-3xl text-xs text-muted">
        Sources: IRC 45Y, 48E, 50(c), 172, 38(c), 39 and 6418 as section 14 of the algorithm note cites them; the hours, data/seller/hybrid.json (warehouse/derived/seller_hybrid.py, the page&apos;s own file). A credit sold is priced only when the address gives gq (USD per USD of credit); no price is held.
        Wind and solar facilities: 45Y(d)(4)(A) and 48E(e)(4)(A), added by Pub. L. 119-21, end both credits for a wind or solar facility placed in service after 31 December 2027; under that law&apos;s sections 70512 and 70513 the change applies to facilities whose construction begins after 4 July 2026 (12 months after its enactment). Whether a project qualifies is not on this page.
      </p>
    </div>
  );
}
