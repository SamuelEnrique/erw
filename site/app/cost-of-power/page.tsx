import type { Metadata } from "next";
import type { ReactNode } from "react";
import { Brand } from "@/components/Brand";
import { InternalOnly } from "@/components/grid/InternalOnly";  // chain 800, session 14100: the CSV links, internal view alone
import { Num } from "@/components/Num";
import { ParamChoice } from "@/components/tool/ParamChoice";
import { PriceYearsNav } from "@/components/tool/PriceYearsNav";
import { highLow, windowWords } from "@/lib/priceyears";
import { SiteLink as Link } from "@/components/SiteLink";
import { SourceLine, Tip, ToolHeader, ToolPage, ToolSection, ToolTable } from "@/components/tool/ToolPage";
import { CostTable, Fold, HeadlineFigure, ViewTabs, YearBars, type CostColumn, type CostRow } from "@/components/look";
import { ASSUMED, CONTROLLABLE_LOAD_WORDS, GPU_HOUR_LABEL, LIMITS, connectionWords, hrefOf, loadWords, monthName, two, usdShort, whole, type Inputs } from "@/lib/datacenter";
import { KINDS, KIND_LABELS, conditionOf, deliveryStat, kindOf, slugOf, type UtilityDelivery } from "@/lib/datacenter/delivery";
import { KEYS as SCENARIO_KEYS, SPECS, held as heldWays } from "@/lib/datacenter/finance";
import { DELIVERY, INDEX, type MatrixRow } from "@/lib/datacenterdata";
import { shown } from "@/lib/format";
import { AllGridsView } from "./AllGridsView";
import { GridsView } from "./GridsView";
import { LoadPanel } from "./LoadPanel";
import { HowClean, HowSoon, PowerThere, type ListsProp } from "./LoadAnswers";
import { GpuHourOfA, GpuOfA } from "./LoadHeadline";
import { LoadDecisions, LoadScenarios, LoadSensitivity } from "./LoadScenarios";
import { LoadSiteB } from "./LoadSiteB";
import { FORESEEN, FORESEEN_WHY, NY_SHOWN, NYLOAD, day, inputsFrom, loadModel } from "./model";
import { CostTabs } from "./Tabs";
import { DecisionsBlock } from "@/components/tool/DecisionsBlock";
import { DATACENTER_DECISIONS } from "@/lib/decisions";
import { largeLoadStatements } from "@/lib/largeloadpublic";
import { GRID_STATE, listsOf, statedOf, type Stated, type Statement } from "@/lib/datacenter/statements";
import { RULES_ANCHOR, lines } from "@/lib/largeloadrules";
import { LARGE_LOAD, SITING_FILES } from "@/lib/sitingdata";
import { UTILITY_ZONE_WORDS, utilityZone } from "@/lib/siting";  // chain 1010, Part 2 (SIT-15): the four zones of a city or cooperative utility
import { TxRuleNote } from "./TxRuleNote";  // chain 1010, SIT-01: Texas's rule for a large new load, drawn only once its figures are typed
import { crossChecks, crossWords } from "@/lib/datacenter/crosschecks";
import { DOCS } from "@/lib/markdown";

// Session 138: "What a datacenter pays", the mirror of /cost-of-power/battery for a buyer. A load the reader describes
// (grid, region, size, how it runs, how it buys) and four questions: what it will cost, whether the power is there, how
// clean it is, how soon it can be had. The cost is computed here, on the server, by lib/datacenter.ts from the site's
// own files of hourly hub and zone prices (data/datacenter, warehouse/derived/datacenter_page.py); the contract is
// computed in the browser and never sent. The other three questions show headline numbers of the mix, demand and queue
// tools, read from those tools' own files, and link to them: nothing of theirs is rebuilt here. What the tab showed
// before session 138 is the view "Grid by grid" (GridsView.tsx). The page face carries no method: a figure that is
// missing is a short placeholder with its reason on hover, and the rest is in the Method note
// (docs/methods/datacenter_cost.md).
//
// Session 213 (the owner's chain prompt of 12 October 2026): the battery page's layout, one page on three questions,
// nothing folded. (1) "What will it pay?": the summary sentence, the three headline numbers, the cost chart by year
// and the cost table "What will it cost" (its rows as they were, the delivery rows among them), one sentence of what
// the model cannot see, the links to the grid's own tools, and the two CSV downloads. (2) "Which option is better?":
// scenarios A and B, with the contract's share of the energy and its price as two of their assumptions (0 by default,
// so the default is fully merchant) and the results table with B set against A. (3) "What matters most": the
// sensitivity chart with one line on how to read it. Gone from the page, into the CSV downloads: the three grid
// questions "Will the power be there", "How clean" and "How soon" with the waits by stage and the rules in motion, the
// folds (every year, every month, the transmission matrix, every region) and New York's load in line. Gone outright:
// the standalone contract panel and "With your contract" (LoadContract.tsx stays on disk, undrawn). What the page
// computes is model.ts, shared with the downloads; the three cells the grid questions drew are grid-cells.tsx, undrawn.
// The defaults stay (hurdle rate 9.6). At a contract share of 0 every number is what it was.
//
// Session 228: the page's four questions are four sections again, each computed for the load: what will it pay, will
// the power be there, how clean, how soon (LoadAnswers.tsx), before the two of the decisions.
//
// Session 236 (the owner's chain prompt of 12 October 2026): the page takes the brand (components/Brand.tsx; every rule
// in app/tokens.css; no color, font or spacing of its own: the legend and the view switch name tokens, the chart reads
// them at its box). It serves a buyer of power: the four questions stay, in their order, and scenarios A and B compare
// two sites or two contracts (B may stand at a site of its own, `bsite` in the address; the contract's share and price
// are two of each scenario's assumptions). The scarcity level stays USD 1,000 per MWh for every grid, stated beside
// the count, with each grid's own signal as a second count where a table is held. Texas's delivery charges are one
// row a component in USD per MWh, with their total (lib/datacenter/delivery.ts); the tariff's own lines are in
// tables.csv. No default and no number at the default changed.
// session 14000 (review page question 18, its default): the tab title is the page's menu name, "Datacenters", as the
// header, the start page and the mockups call it, where it read "What a datacenter pays"
export const metadata: Metadata = { title: "Datacenters" };
export const dynamic = "force-dynamic";

const METHOD = "/data/methods/datacenter_cost";
// Session 190: every number of the page, step by step, is docs/methods/datacenter_pays_algorithm.md, and the source line
// offers the default case hour by hour as CSV with its Stata do-file and Python mirror (site/public/datacenter, written
// by warehouse/derived/datacenter_hourly_export.py from this page's own files). No number of the page changed.
const ALGORITHM = "/data/methods/datacenter_pays_algorithm";
// Session 194: the decisions. One more section after "With your contract", "Scenarios A and B" (LoadScenarios.tsx on
// lib/datacenter/finance.ts): eight assumptions with their defaults and Resets, two scenarios on the same rows, B set
// against A, and a sensitivity chart, all computed in the browser from the two ways of running this function hands over
// (the load run flat, and run flexible, over the same last twelve months). No number above it changed.
const HOURLY_CSV = "/datacenter/erw_2026_datacenter_hourly.csv", DO_FILE = "/datacenter/erw_2026_datacenter_replication.do", MIRROR = "/datacenter/erw_2026_datacenter_replication.py";
const MONTHS_CSV = "/cost-of-power/months.csv", TABLES_CSV = "/cost-of-power/tables.csv";
// Chain 800, hostile read D1, Samuel's word of 4 December 2026: the summary sentence ("paid USD 34.07 per MWh over the
// last twelve months, USD 29.85 million in all") never said it is the market's energy alone, while the page's own
// delivery table adds more on top. The sentence says so for every grid it is drawn for; the first headline card's label
// says the same (LoadHeadline.tsx).
const ENERGY_ONLY = "wholesale energy only, before delivery and fees";
// Chain 800, hostile read D2, Samuel's word of 4 December 2026: the foot counts what the comparison with published
// figures shows, from the note's own table (lib/datacenter/crosschecks.ts), never a typed count.
const CROSS = crossChecks(DOCS.methods["datacenter_pays_algorithm"]);

/** A short placeholder with its reason on hover. */
function Missing({ why, words = "not held yet" }: { why: string; words?: string }) {
  return <span className="cursor-help border-b border-dotted border-muted italic text-muted" title={why} data-missing="1">{words}</span>;
}
/** A figure or a label with its explanation on hover. */
function Hover({ why, children }: { why: string; children: ReactNode }) {
  return <span className="cursor-help border-b border-dotted border-muted" title={why}>{children}</span>;
}
const usd = (v: number | null, why: string) => (v === null ? <Missing why={why} /> : <>USD {usdShort(v)}</>);
const perMwh = (v: number | null, why: string) => (v === null ? <Missing why={why} /> : <>{two(v)}</>);
/** Session 213: a heading inside one of the three questions (the cost table's). */
function Sub({ children }: { children: ReactNode }) {
  return <h3 className="mb-3 mt-2 border-t border-rule pt-3 font-serif text-lg">{children}</h3>;
}

// chain 820 (look parts): the views as plain text tabs, the current one in ink with a cardinal underline
function ViewNav({ x }: { x: Inputs }) {
  return (
    <div className="mb-6" data-views="1">
      <ViewTabs label="Views" current={x.view} tabs={[
        { key: "load", label: "Your load", href: hrefOf(x, { view: "load" }) },
        { key: "allgrids", label: "All grids", href: hrefOf(x, { view: "allgrids" }) },
        { key: "grids", label: "Grid by grid", href: hrefOf(x, { view: "grids" }) },
      ]} />
    </div>
  );
}

/** Chain 820 (look parts): "What will it cost" as the brand's table; its rows are the ToolTable rows they were. */
const lower = (t: string) => t.charAt(0).toLowerCase() + t.slice(1);
function costColumns(size: string): CostColumn[] {
  return [{ key: "item", label: "Cost" }, { key: "per", label: "USD per MWh", numeric: true }, { key: "usd", label: `USD, ${size}`, numeric: true }, { key: "note", label: "Note" }];
}
function costRows(rows: { key: string; cells: ReactNode[]; highlight?: boolean; wide?: ReactNode }[]): CostRow[] {
  return rows.map((r) => ({ key: r.key, highlight: r.highlight, wide: r.wide, cells: { item: r.cells[0], per: r.cells[1] ?? "", usd: r.cells[2] ?? "", note: r.cells[3] ?? "" } }));
}

export default async function CostOfPower({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const sp = await searchParams;
  const q = Object.fromEntries(Object.entries(sp).map(([k, v]) => [k, typeof v === "string" ? v : undefined]));
  const x = inputsFrom(q);
  return (
    <Brand noUsage>
    <ToolPage>
      <ToolHeader
        title="Datacenters"
        crumb={<CostTabs active="buy" />}
        /* session 12204 (chain 800, part D 2; Samuel's words of 4 December 2026, "it has SO MUCH TEXT"): the lead is a hover
           tip on one plain line; the summary sentence with its figures opens the results */
        lead={<><span data-lead="1">What a large load pays for power, grid by grid<Tip label="this page" id="dc-lead">What a buyer of power pays at a site, whether the power is there when it is needed, how clean it is and how soon it can be had, each computed for a load you describe; then two sites or two contracts side by side, and what moves the figure most.</Tip></span> <Link href={METHOD}>Method note</Link>. <Link href={ALGORITHM}>Every number, step by step</Link>.</>}
      />
      <ViewNav x={x} />
      {/* session 700: the All grids tab, every grid, hub, zone and ERCOT node in one table (AllGridsView.tsx, lib/siting.ts) */}
      {x.view === "grids" ? <GridsView /> : x.view === "allgrids" ? <AllGridsView q={q} /> : <LoadView asked={x} buyGiven={typeof sp.buy === "string"} gridAsked={typeof sp.grid === "string" ? sp.grid : undefined} q={q} />}
    </ToolPage>
    </Brand>
  );
}

/** Session 265: each value of the address that lies outside its bounds, in words: the page uses the nearest bound (the
 * load's size, hours, shares; each scenario's assumptions), and a value that is not a number is the default. The
 * bounds are LIMITS in lib/datacenter.ts and SPECS in lib/datacenter/finance.ts, which bring the value inside. */
function outsideOf(q: Record<string, string | undefined>, x: Inputs, gridName: string = x.grid.toUpperCase()): string[] {
  const out: string[] = [];
  // a grid or a region the page's files do not hold is the first one held (inputsOf in lib/datacenter.ts)
  if (q.grid && q.grid !== x.grid) out.push(`Grid: "${q.grid}" is not held here, so ${gridName} is shown.`);
  else if (q.region && q.region !== x.region) out.push(`Region: "${q.region}" is not held for this grid, so ${x.region} is shown.`);
  const one = (name: string, label: string, lo: number, hi: number, unit: string) => {
    const s = q[name];
    if (s === undefined || s === "") return;
    const v = Number(s);
    if (!Number.isFinite(v)) out.push(`${label}: "${s}" is not a number, so the default is used.`);
    else if (v < lo || v > hi) out.push(`${label}: ${s} is outside ${lo} to ${hi}${unit}, so ${v < lo ? lo : hi} is used.`);
  };
  one("mw", "Size", LIMITS.mw[0], LIMITS.mw[1], " MW");
  one("n", "Hours a year off", LIMITS.n[0], LIMITS.n[1], " hours");
  one("pct", "Percent of hours off", LIMITS.pct[0], LIMITS.pct[1], " percent");
  one("shift", "Percent of a day's energy moved", LIMITS.shift[0], LIMITS.shift[1], " percent");
  for (const side of ["a", "b"] as const) {
    for (const k of SCENARIO_KEYS) {
      const f = SPECS[k];
      if (k === "run") continue;
      one(`${side}${f.letter}`, `Scenario ${side.toUpperCase()}, ${f.label}`, f.min, f.max, ` ${f.unit}`);
    }
  }
  return out;
}

/** Session 7524 (chain 304, part B, the read of 16 November 2026, row 12). An address that names PJM or MISO, whose
 * prices the page does not show, met one line ('Grid: "pjm" is not held here, so ERCOT is shown.') and then ERCOT's
 * figures, with one card under "How soon?" (the rules in motion) that is the grid asked for. This line says why the
 * grid is not priced (the index's own words), that the rules in motion are that grid's and every other figure the grid
 * shown, and where the grid's large-load rules are read (the All grids tab's table, filtered by the grid, as its grid
 * panel links it: lib/largeloadrules.ts). The count is the rules file's (largeload|rules|grid|<grid>, the key the All
 * grids tab's panel carries). */
function BlankGrid({ asked, shown: shownName }: { asked: string | undefined; shown: string }) {
  const id = (asked ?? "").trim().toLowerCase();
  const b = INDEX.blank[id];
  if (!b) return null;
  const n = lines(LARGE_LOAD).filter((l) => l.grid === id).length;
  return (
    <p className="mt-2 text-xs leading-snug" role="note" data-blank-grid={id}>
      {b.name}&apos;s prices are not shown on this page: {b.words}. The rules in motion under &quot;How soon?&quot; are {b.name}&apos;s; every other figure is {shownName}&apos;s.
      {n ? <> {b.name}&apos;s large-load rules are on the All grids tab: <Link href={`/cost-of-power?view=allgrids&rgrid=${id}#${RULES_ANCHOR}`} data-blank-grid-rules={id}><Num check={`largeload|rules|grid|${id}`} raw={n}>{n}</Num> rules read in {b.name}</Link>, by state.</> : null}
    </p>
  );
}

async function LoadView({ asked, buyGiven, gridAsked, q }: { asked: Inputs; buyGiven: boolean; gridAsked?: string; q: Record<string, string | undefined> }) {
  const M = await loadModel(asked, buyGiven, gridAsked, q);
  // session 265b: the large-load statements on a public document for the load's grid (large_load_public, public by the
  // owner's ruling of 14 October 2026: facts with a link, no quoted text), read once; a failed read says so in its place
  let stated: { s: Stated; grid: string } | { failed: string } | null = null;
  // session 280: the same rows listed one by one, with those of the grid's state outside it (a second read, of every row,
  // only for a grid that lies in one state)
  let lists: ListsProp = null;
  try {
    const gridRows = (await largeLoadStatements(M.x.grid)) as unknown as Statement[];
    stated = { s: statedOf(gridRows), grid: M.x.grid };
    const allRows = GRID_STATE[M.x.grid] ? (await largeLoadStatements()) as unknown as Statement[] : [];
    lists = { ...listsOf(gridRows, allRows, M.x.grid), grid: M.x.grid };
  }
  catch (e) { stated = { failed: e instanceof Error ? e.message : String(e) }; }
  const { x, g, failed, side, flex, s12, sh12, rule, bad, badPer, ys, place, market, noYear, savedH, saved, ref12, l12Span, size, facts, scenarioParams, matrix, utilities, deliveryParts } = M;
  const region = M.region;
  // session 236: the three answers at scenario B's own site, when it has one
  const siteB = M.bSite && M.answerFactsB ? { a: M.answersB?.ok ? M.answersB.data : null, f: M.answerFactsB, reason: M.answersB && !M.answersB.ok ? M.answersB.reason : null } : null;
  // the two downloads take the page's own parameters and the scenarios', as this request has them
  const query = new URLSearchParams();
  for (const [n, v] of Object.entries(q)) if (v !== undefined && n !== "view") query.set(n, v);
  const suffix = query.size ? `?${query.toString()}` : "";

  return (
     <LoadDecisions key={`${hrefOf(x)}|${JSON.stringify(scenarioParams)}`} load={facts.load} open={heldWays(facts.ways)} initial={scenarioParams}>
      {/* data-no-usage: no usage count on this tool page (the owner's ruling of 11 October 2026; components/Usage.tsx). Until
          session 213 the contract panel's promise "sent or stored" silenced the counter; the mark says it outright, as the
          battery page's does since session 208 */}
      {/* chain 820 (look A, inputs left): the panel drawn with the look parts (LoadPanel.tsx; components/look) */}
      <div className="grid gap-8 lg:grid-cols-[320px_minmax(0,1fr)]" data-no-usage="1">
        <aside>
          <LoadPanel key={hrefOf(x)} x={x} grids={M.grids}
            extra={<>
              {/* session 352: the price years the scenarios are priced on (price_years_by_window, the page's own run at its defaults) */}
              {M.pyOffered ? <Fold label="Price years" value={lower(M.win ? windowWords(M.win).label : "the last twelve months")}><PriceYearsNav ws={M.pyWs} read={M.pyRead} value={M.win?.id ?? "last_12"} unit="USD per MWh, a flat load" path="/cost-of-power" /></Fold> : null}
              {/* session 354: ERCOT's four summer peaks, counted in the flexible way's cost or not (ercot_4cp_intervals) */}
              {M.cp && M.cp.perMw !== null ? (
                <Fold label="Four summer peaks" value={M.cp.on ? "counted" : "not counted"}>
                  <ParamChoice name="cp" value={M.cp.on ? "1" : ""} dflt="" label="Four summer peaks" path="/cost-of-power"
                    options={[["", "Not counted (default)"], ["1", "Counted: the newest summer held"]]}
                    note={<>Default: not counted, the page&apos;s market energy alone. Counted, the flexible way&apos;s cost falls by the share of its four-peak demand it avoided in summer {M.cp.newest!.year} at the Commission&apos;s {M.cp.rate!.year} rate (ercot_4cp_intervals; the transmission matrix).<TxRuleNote at="input" /></>} />
                </Fold>
              ) : null}
              {/* chain 830 (look B, inputs left): the power per GPU the headline's per GPU-hour figure uses, a Fold that states its value; it is set in scenario A below.
                  Chain 800, session 13130 (laptop audit LA65): the value is scenario A's, read in the browser as GpuHourOfA
                  reads it (LoadHeadline.tsx), so a change to A moves the Fold with the headline; it printed the defaults */}
              <Fold label="Power per GPU" value={<span data-fold-gpu="1"><GpuOfA /></span>}>
                <p className="text-sm"><GpuOfA sentence />: set in <a href="#scenarios">scenario A</a>.</p>
              </Fold>
            </>} />
            {/* session 265: a typed value outside its bounds is brought inside them, and this line says so */}
            {outsideOf(q, x, g?.name).length ? <p className="mt-3 text-xs leading-snug" role="status" data-clamped="1">{outsideOf(q, x, g?.name).join(" ")}</p> : null}
            {/* session 7524 (the read of 16 November 2026, row 12): an address naming a grid the page prices nowhere */}
            <BlankGrid asked={q.grid} shown={g?.name ?? x.grid.toUpperCase()} />
        </aside>

        <div className="min-w-0">
          {failed ? (
            <p className="mb-6 border border-rule bg-paper px-3 py-2 text-sm" role="status">The price files could not be read, so no number is shown: {failed}</p>
          ) : !side ? (
            <p className="mb-6 border border-rule bg-paper px-3 py-2 text-sm" role="status">{x.region}: <Missing why={`No ${market} price is held for ${place}.`} /></p>
          ) : (
            <>
              <div data-question="1">
              <ToolSection title="What will it pay?" id="pays">
                {/* chain 820 (look parts): one figure very large, two beside it, one sentence; the three boxed figures and the
                    paragraphs under them are gone (LoadHeadline.tsx stays on disk, undrawn). Chain 800 (session 13000), look B
                    merged with main: what the cards said is kept here: the summary's wholesale-only words (D1), the foreseen
                    figures (session 140), and the bad month's count (D15) on the figure's hover. Session 13130 (laptop audit
                    LA66): the figure takes no source line of its own; the chart's line under it (D8) names the same tables
                    for "the figures above and this chart", so the grey line and its Method note were said twice */}
                {s12 && s12.per !== null ? (
                  <div className="mb-8">
                    <HeadlineFigure value={two(s12.per)} stat="l12_per" unit="USD/MWh" label={`Wholesale energy only, last twelve months, ${place}`}
                      secondary={[
                        { value: badPer !== null ? (M.badNote ? <Hover why={`${monthName(M.badNote.m)}. ${M.badNote.n} of the ${M.badNote.of} months held from ${monthName(M.badNote.first)} to ${monthName(M.badNote.to)} cost this or more.`}><span data-bad-count={M.badNote.n}>{two(badPer)}</span></Hover> : two(badPer)) : <Missing why={noYear} />, unit: "USD/MWh", label: bad ? `A bad month, ${monthName(bad.m)}` : "A bad month" },
                        { value: <>USD <span data-stat="gpu_hour"><GpuHourOfA per={s12.per} /></span></>, label: GPU_HOUR_LABEL },
                      ]}
                      sentence={<span data-summary="1">{loadWords(x)} at {place}, buying {market}: USD <span data-stat="l12_cost">{usdShort(s12.cost * x.mw)}</span> over the last twelve months, <span data-energy-only="1">{ENERGY_ONLY}</span>{flex && saved !== null ? <>, USD <span data-stat="l12_saved">{two(saved)}</span> per MWh less than a flat load{savedH !== null ? <> (<Hover why={FORESEEN_WHY}>USD <span data-stat="l12_saved_foreseen">{two(savedH)}</span> {FORESEEN}</Hover>)</> : null}</> : null}{flex && sh12?.per != null ? <>; <Hover why={FORESEEN_WHY}><span data-stat="l12_per_foreseen">USD {two(sh12.per)}</span> per MWh {FORESEEN}</Hover></> : null}.</span>} />
                    {/* chain 1010, Part 2 (SIT-14, SIT-15): beside the headline, what delivery adds on Oncor's lines for a load
                        this size (the fold's own total), or, in a city or cooperative utility's zone, that the utility's own rate is paid */}
                    <DeliveredLine grid={x.grid} region={x.region} parts={deliveryParts} />
                  </div>
                ) : (
                  <p className="mb-6 max-w-[68ch] font-serif text-xl leading-snug" data-summary="1">{loadWords(x)} at {place}, buying {market}: last twelve months <Missing why={noYear} />.</p>
                )}
                {/* session 298 (the owner's ruling 5c of 18 October 2026): a load that runs in under a tenth of the hours is said so under the headline */}
                {flex && s12 && s12.held > 0 && (s12.held - s12.down) / s12.held < 0.1 ? (
                  <p className="-mt-4 mb-6 max-w-3xl text-sm" role="note" data-runs-little={String(Math.round(((s12.held - s12.down) / s12.held) * 1000) / 10)}>
                    This load ran in {Math.round(((s12.held - s12.down) / s12.held) * 100)} percent of the hours held, fewer than one in ten: its price is the cheapest hours&apos; alone, and a load that runs more would pay more.
                  </p>
                ) : null}

                {/* chain 820 (look parts): the year chart, every bar ink, the last full year cardinal, the year to date hatched and
                    named on its bar, no key; a flexible load's bars are the load's own. Chain 800 (session 13000), look B merged
                    with main: the chart's source line is hostile read D8's (Samuel's word of 4 December 2026), and a flexible
                    load's flat, foreseen and saved figures by year, which the old chart's key and notes drew, are in the Fold under it */}
                {/* session 13130 (laptop audit LA68): only the newest year is "to date"; a first year held from part way
                    through (CAISO's zones from July 2023) is "2023, 6 of 12 months", as the Fold's table below writes it */}
                <YearBars id="year-cost" unit="USD/MWh"
                  bars={ys.map((r) => ({ year: r.y, value: flex ? r.per : r.flat, months: r.months, partial: !r.complete }))}
                  partialSays={Object.fromEntries(ys.filter((r) => !r.complete).map((r) => [r.y, r.y === ys.at(-1)?.y ? `${r.y}, to date` : `${r.y}, ${r.months} of 12 months`]))}
                  title={`Cost by year, USD per MWh, ${x.region}, ${market}${flex ? ", this load" : ""}`}
                  label={`Cost of power by year at ${place}, ${market}, USD per MWh${flex ? ", this load" : ""}`}
                  source={side ? <span data-cards-source="1">Source of the figures above and of this chart: {g?.name ?? x.grid}&apos;s own {market} prices at {x.region}, {side.tables.join(" and ")}, held from {day(side.first)} to {day(side.last)}; computed by the ERW, the price files built {day(INDEX.built)}. <Link href={METHOD}>Method note</Link>.</span> : <>Hourly {market} prices at {place} ({INDEX.tables.join(", ")}). <Link href={METHOD}>Method note</Link>.</>} />
                {flex ? (
                  <div className="mt-4" data-year-ways="1">
                    <Fold label="Each year, three ways" value={`${ys.length} years`}>
                      <ToolTable caption={`Cost by year, USD per MWh, ${x.region}, ${market}: a flat load, this load and this load ${FORESEEN}`} minWidth={560}
                        head={["Year", "Flat load", "This load", "Saved", <Hover key="f" why={FORESEEN_WHY}>{FORESEEN}</Hover>, ...(M.off ? ["Hours off"] : [])]}
                        rows={ys.map((r) => {
                          const f = M.ysH.find((h) => h.y === r.y)?.per ?? null;
                          const v = (n: number | null | undefined) => (n == null ? "not held" : two(n));
                          return { key: r.y, cells: [r.complete ? r.y : `${r.y}, ${r.months} of 12 months`, v(r.flat), v(r.per), r.flat != null && r.per != null ? two(r.flat - r.per) : "not held", v(f), ...(M.off ? [r.down ? r.down.toLocaleString("en-US") : ""] : [])] };
                        })} />
                    </Fold>
                  </div>
                ) : null}

                <Sub>What will it cost</Sub>
                <CostTable caption="What will it cost" columns={costColumns(size)}
                  rows={costRows([
                    { key: "flat", cells: ["Market energy, a flat load, last twelve months", perMwh(s12?.flat ?? null, noYear), usd(s12 ? s12.flatCost * x.mw : null, noYear), <div key="n" className="text-xs text-muted">{l12Span ?? ""}</div>] },
                    ...(flex ? [
                      { key: "load", highlight: true, cells: [<Hover key="h" why={rule}>Market energy, this load, last twelve months</Hover>, perMwh(s12?.per ?? null, noYear), usd(s12 ? s12.cost * x.mw : null, noYear), <div key="n" className="text-xs text-muted">{s12 ? `${whole(s12.energy * x.mw)} MWh` : ""}</div>] },
                      // session 7524 (the read of 16 November 2026, row 3): the dollars are the bill's fall, and for a load
                      // that turns off most of it is energy not bought (compute not run), not a lower price; the hover splits the two
                      { key: "saved", cells: [<Hover key="h" why={rule}>What the flexibility saves</Hover>, perMwh(saved, noYear),
                        s12 && saved !== null && s12.flat !== null && x.run !== "shift"
                          ? <span key="u" data-saved-split="1"><Hover why={`Of the USD ${usdShort((s12.flatCost - s12.cost) * x.mw)} less than a flat load: USD ${usdShort(saved * s12.energy * x.mw)} is the lower price on the ${whole(s12.energy * x.mw)} MWh bought (USD ${two(saved)} per MWh), and USD ${usdShort(s12.flat * (s12.held - s12.energy) * x.mw)} is the ${whole((s12.held - s12.energy) * x.mw)} MWh not bought, at the flat load's USD ${two(s12.flat)} per MWh: power the site did not use, so work it did not do in those hours.`}>USD {usdShort((s12.flatCost - s12.cost) * x.mw)}</Hover></span>
                          : usd(s12 ? (s12.flatCost - s12.cost) * x.mw : null, noYear),
                        <div key="n" className="text-xs text-muted">{s12 ? (x.run === "shift" ? <span data-shift-connection="1">the same energy, moved within each day: {connectionWords(x)}</span> : `off in ${whole(s12.down)} hours; ${whole((s12.held - s12.energy) * x.mw)} MWh not bought`) : ""}</div>] },
                      { key: "foreseen", cells: [<Hover key="h" why={FORESEEN_WHY}>This load, {FORESEEN}</Hover>, <span key="p" data-foreseen="per">{perMwh(sh12?.per ?? null, noYear)}</span>, usd(sh12 ? sh12.cost * x.mw : null, noYear),
                        <div key="n" className="text-xs text-muted">{savedH !== null ? `would have saved ${two(savedH)} per MWh${saved !== null && savedH > 0 ? `; the rule kept ${whole((100 * saved) / savedH)} percent of it` : ""}` : ""}</div>] },
                    ] : []),
                    ...(region?.ref ? [{ key: "ref", cells: [<>The hub beside it, {region.ref}, a flat load</>, <span key="p" data-ref-hub="1">{perMwh(ref12?.flat ?? null, `Twelve complete months of ${market} prices are not held for ${region.ref} over the same months.`)}</span>, usd(ref12 ? ref12.flatCost * x.mw : null, noYear),
                      <div key="n" className="text-xs text-muted">{ref12?.flat != null && s12?.flat != null ? `the load zone is ${two(Math.abs(s12.flat - ref12.flat))} per MWh ${s12.flat >= ref12.flat ? "above" : "below"} its hub` : ""}</div>] }] : []),
                    { key: "bad", cells: ["A bad month", perMwh(badPer, noYear), usd(bad ? bad.cost * x.mw : null, noYear), <div key="n" className="text-xs text-muted">{bad ? monthName(bad.m) : ""}</div>] },
                    { key: "gpu", cells: ["Power per GPU-hour", s12?.per != null ? <GpuHourOfA key="g" per={s12.per} /> : <Missing key="m" why={noYear} />, "", <div key="n" className="text-xs text-muted">USD per GPU-hour, not per MWh</div>] },
                    ...(x.grid === "ercot"
                      ? (utilities.length || DELIVERY.withheld.length
                        ? [...DELIVERY.withheld.map((w) => ({ key: `d-${w.utility}`, cells: [<>Delivery and transmission, {w.utility}</>], wide: <Missing words={w.words} why={w.why} /> })),
                          { key: "matrix", cells: ["Wholesale transmission, all of ERCOT: the Commission's rate to the wires utilities, not a line of a retail tariff"], wide: matrix.length ? <MatrixCell rows={matrix} /> : <Missing why="The Commission's transmission charge matrices are not in this page's files yet." /> }]
                        : [{ key: "delivery", cells: ["Delivery and transmission charges"], wide: <Missing why="The four large Texas wires utilities' tariff charges are not in this page's files yet." /> }])
                      : [{ key: "delivery", cells: ["Delivery charges"], wide: <Missing why={`The delivery and transmission tariffs of ${g.name}'s utilities are not in the warehouse. Texas's four large wires utilities are.`} /> }]),
                    // session 354: capacity charges, only from a public table; none is held, so no figure but ERCOT's own words
                    { key: "capacity", cells: ["Capacity charges"], wide: x.grid === "ercot"
                      ? <span data-capacity="ercot">None: ERCOT is an energy-only market with no capacity charge. Its four summer peaks set the transmission charge (the row above, and the four peaks under the scenarios).<TxRuleNote at="capacity" /></span>
                      : <Missing words="no public figure" why={CAPACITY_WHY[x.grid] ?? `No public table of ${g.name}'s capacity prices is held.`} /> },
                  ])} />
                {/* session 236: Texas's delivery charges, one row a component in USD per MWh, and the total; the tariff's own
                    lines (the schedule names, the rates as filed) are in the download */}
                {/* chain 830 (look B): the monthly ranges, the delivery charges, the assumptions and the method, each a closed Fold */}
                <div className="mt-6">
                {M.nodeBand || (x.grid === "ercot" && M.nodeBandWhy) ? <Fold label="Monthly ranges" value="a node's basis to the hub, each month">
                {M.nodeBand ? (
                  <div className="mt-2 max-w-3xl text-xs text-muted" data-node-band="1">
                    {/* session 354: the band of a node's day-ahead basis to the hub, ERCOT, each month with its keys */}
                    <p>
                      At a node<Tip label="at a node" id="dc-node">A load settles at its load zone ({x.region}), <span data-controllable-load="1">{CONTROLLABLE_LOAD_WORDS}</span>; a site behind a generator&apos;s meter is paid and charged at that generator&apos;s node. Over the same twelve months, ERCOT&apos;s resource nodes&apos;
                      day-ahead basis to the hub average averaged USD {two(M.nodeBand.p10)} per MWh at the 10th percentile, {two(M.nodeBand.p50)} at the median and {two(M.nodeBand.p90)} at the 90th (node_basis_summary).
                      Not added to any figure.</Tip>
                    </p>
                    <details className="mt-1">
                      <summary className="cursor-pointer py-1">Each month, USD per MWh: 10th percentile, median, 90th</summary>
                      <ul className="mt-1 grid grid-cols-1 gap-x-4 sm:grid-cols-2">
                        {M.nodeBand.months.map((r) => <li key={r.m}>{monthName(r.m)}: <Num check={`series|node_basis_summary|ercot:HB_HUBAVG|dam_all_basis_p10|${r.ts}`} raw={r.p10}>{two(r.p10)}</Num>, <Num check={`series|node_basis_summary|ercot:HB_HUBAVG|dam_all_basis_p50|${r.ts}`} raw={r.p50}>{two(r.p50)}</Num>, <Num check={`series|node_basis_summary|ercot:HB_HUBAVG|dam_all_basis_p90|${r.ts}`} raw={r.p90}>{two(r.p90)}</Num></li>)}
                      </ul>
                    </details>
                  </div>
                ) : x.grid === "ercot" && M.nodeBandWhy ? <p className="mt-2 max-w-3xl text-xs text-muted" data-node-band="0">At a node: {M.nodeBandWhy}</p> : null}
                </Fold> : null}
                {x.grid === "ercot" && deliveryParts.length ? <Fold label="Delivery charges" value="Texas wires utilities, USD per MWh"><DeliveryTable parts={deliveryParts} mw={x.mw} size={size} href={`${TABLES_CSV}${suffix}`} /></Fold> : null}
                {/* chain 820 (look parts): what the figure leaves out, the grid's own figures and the downloads, in one Fold */}
                <Fold label="Assumptions" value="what the figure leaves out, the grid's own figures, two CSV files">
                {/* session 213: one sentence of what the model cannot see; the rest is in the methods note */}
                <p className="mt-2 max-w-3xl text-xs text-muted" data-income-note="1">
                  What the figure leaves out<Tip label="what the figure leaves out" id="dc-income">Market energy at {x.region}&apos;s {market} price, for {size}: no delivery, transmission, capacity or ancillary charge is added to it (Texas&apos;s delivery charges stand in their own table above, never added), the load buys every hour at the hour&apos;s price with no hedge, its own demand is taken not to move that price (at hundreds of megawatts and more it would: every dollar here is the figure for 1 MW times the size), and a flexible load follows a rule decided before each hour, not the year&apos;s prices.
                  {" "}<Link href={`${ALGORITHM}#cannot-see`}>What else the model cannot see</Link>.</Tip>
                </p>
                <p className="mt-2 max-w-3xl text-xs text-muted" data-grid-links="1">
                  The grid&apos;s own figures<Tip label="the grid's own figures" id="dc-grid-links">On their pages: <Link href={`/demand?area=${x.grid}`}>demand growth</Link>, <Link href={`/grid?view=mix&grid=${x.grid}&mix=stress`}>how hard the grid works</Link>, <Link href={`/grid?view=clean&grid=${x.grid}`}>how clean, and when</Link>, <Link href={`/queues?grid=${x.grid}&tech=all`}>interconnection queues</Link>, <Link href="/datacenters">the datacenter tracker</Link>.</Tip>
                </p>
                {/* chain 800, session 14100 (audit F1, F2; Samuel's rule of 6 December 2026: every link on a reviewer page opens):
                    the two CSV routes answer 404 to all but the internal view while the page is in review (months.csv and
                    tables.csv, route.ts), so the links are drawn for the internal view alone, decided on the server */}
                <InternalOnly>
                <p className="mt-2 max-w-3xl text-xs text-muted" data-months-csv="1">
                  <a href={`${MONTHS_CSV}${suffix}`} download>Every month, CSV</a><Tip label="every month, CSV" id="dc-months">A flat load&apos;s price, this load&apos;s, the foreseen price, the hours off and the cost for {size}, each month and each year held, and the hours at or above the scarcity level and the grid&apos;s carbon intensity in each.</Tip>
                  {" "}<a href={`${TABLES_CSV}${suffix}`} download>The other tables, CSV</a><Tip label="the other tables, CSV" id="dc-tables">The three answers below (the scarce hours by month and clock hour, the carbon by way and by year, the large load reports), the grid&apos;s own figures as the page once drew them (the queue, the large load, how long a large load waits by stage, the rules in motion), every region of {g.name} over its own last twelve months, {x.grid === "ercot" ? "Texas's delivery tariffs line by line as filed, " : ""}the Commission&apos;s transmission charge matrix{x.grid === "nyiso" && NY_SHOWN ? `, and New York's load in line, request by request (${whole(NYLOAD.total.requests)})` : ""}.</Tip>
                </p>
                </InternalOnly>
                </Fold>
                <Fold label="Method" value="how the figures are computed">
                  <p className="text-sm"><Link href={METHOD}>Method note</Link>. <Link href={ALGORITHM}>The algorithm, step by step</Link>.</p>
                </Fold>
                </div>
              </ToolSection>
              </div>

              {/* session 228: the three answers beside "What will it pay?", computed for this load from the live set and the
                  page's own files (lib/datacenter/answers.ts); each number carries its check key */}
              <div data-question="power">
              {/* chain 800, hostile read D12, Samuel's word of 4 December 2026: the section counts the hours the price
                  reached the scarcity level, not whether a load can connect or be served, so its title asks that */}
              <ToolSection title="How often was power scarce?" id="there">
                {M.answers?.ok ? <PowerThere a={M.answers.data} f={M.answerFacts} b={siteB} /> : <p className="max-w-3xl text-sm" role="status" data-answer="power" data-answer-none="1">{M.answers ? `The live set could not be read, so no figure is shown: ${M.answers.reason}` : `Twelve complete months are not held for ${x.region}, so the hours short in them cannot be counted.`}</p>}
              </ToolSection>
              </div>
              <div data-question="clean">
              <ToolSection title="How clean?" id="clean">
                {M.answers?.ok ? <HowClean a={M.answers.data} f={M.answerFacts} b={siteB} /> : <p className="max-w-3xl text-sm" role="status" data-answer="clean" data-answer-none="1">{M.answers ? `The live set could not be read, so no figure is shown: ${M.answers.reason}` : `Twelve complete months are not held for ${x.region}, so the load's carbon over them cannot be counted.`}</p>}
              </ToolSection>
              </div>
              <div data-question="soon">
              <ToolSection title="How soon?" id="soon">
                {M.answers?.ok ? <HowSoon a={M.answers.data} f={M.answerFacts} rules={M.rules} b={siteB} stated={stated} lists={lists} /> : <p className="max-w-3xl text-sm" role="status" data-answer="soon" data-answer-none="1">{M.answers ? `The live set could not be read, so no figure is shown: ${M.answers.reason}` : M.rules.words}</p>}
              </ToolSection>
              </div>

              <div data-question="2">
              <ToolSection title="Which option is better?" id="scenarios">
                {/* session 236: what A and B are for, in the block's own title and one line; B's site is set here */}
                <Sub>Scenarios A and B: two sites, or two contracts</Sub>
                <p className="mb-3 max-w-3xl text-sm" data-how-to-compare="1">
                  {/* session 13130 (laptop audit LA69): since look B scenario A moves only the power per GPU-hour above (GpuHourOfA); the large figure, the bad month and the sentence are the server's */}
                  How to compare<Tip label="how to compare" id="dc-compare">Scenario A is the load under &quot;Your load&quot;, and it sets the power per GPU-hour above. To compare two sites, give scenario B a site of its own here: another zone or hub, or another grid. To compare two contracts, give A and B a different contract share and price below. The table then sets B against A.</Tip>
                </p>
                <LoadSiteB sites={M.sitesB} current={M.bSite ? `${M.bSite.grid}:${M.bSite.region}` : ""} asked={typeof q.bsite === "string" ? q.bsite : ""} aPlace={place} keep={Object.entries(q).filter(([n, v]) => v !== undefined && n !== "bsite") as [string, string][]} />
                {M.win ? (
                  <p className="mb-3 max-w-3xl text-sm" data-price-years={M.win.id}>
                    {/* session 352: the window the scenarios are priced on, the flat load's price per MWh from the table with its key */}
                    Price years<Tip label="price years" id="dc-price-years">The scenarios are priced {windowWords(M.win).sentence}: a flat load paid USD <Num check={`series|price_years_by_window|${M.win.entity}|${M.win.variable}|${M.win.ts}`} raw={M.win.value}>{two(M.win.value)}</Num> per
                    MWh at {place}. The flexible way and scenario B at its own site read their own rows of the same window; a run away from its default holds none. The figures above stay on the last twelve months.</Tip>
                  </p>
                ) : null}
                <LoadScenarios facts={facts} />
                {M.cp ? (
                  <div className="mt-3 max-w-3xl text-sm" data-four-peaks={M.cp.on ? "1" : "0"}>
                    {/* session 354: the four summer peaks against the flexible way's own hours, each interval's load with its key */}
                    <p>
                      ERCOT&apos;s four summer peaks<Tip label="ERCOT's four summer peaks" id="dc-4cp">Transmission is charged on a load&apos;s demand in the four 15-minute intervals of June to September&apos;s monthly peaks, for the next year.<TxRuleNote at="four-peaks" />
                      {M.cp.newest && M.cp.perMw !== null ? <> In summer {M.cp.newest.year} the flexible way ({facts.words[1]}) drew {two(100 * (1 - M.cp.newest.avoided!))} percent of its load in those intervals, so it avoided {two(100 * M.cp.newest.avoided!)} percent of its four-peak demand: USD {two(M.cp.perMw / 1000)} per kW a year at the Commission&apos;s {M.cp.rate!.year} rate of USD {M.cp.rate!.value.toFixed(6)} per kW of four-peak demand, {M.cp.on ? "taken off the flexible way's cost at this site in scenario A and B" : 'not counted in scenario A and B ("Four summer peaks" in the box counts it)'}. The newest summer held is {M.cp.summers.at(-1)!.year}.</>
                        : <> {M.cpWhy || "The flexible way's hours are not held for every interval of a summer held."}</>}</Tip>
                    </p>
                    <details className="mt-1 text-xs">
                      <summary className="cursor-pointer py-1">Each summer held, its four intervals and the flexible way&apos;s load in each</summary>
                      <ul className="mt-1 space-y-1">
                        {M.cp.summers.map((k) => (
                          <li key={k.year}>{k.year}: {k.intervals.map((iv, i) => <span key={iv.ts}>{i ? "; " : ""}{iv.ts.slice(5, 10)} {iv.ts.slice(11, 16)} UTC (<span data-cp-local="1">{new Date(Date.parse(iv.ts) - (g?.std_hours_behind_utc ?? 6) * 3600000).toISOString().slice(11, 16)} {g?.std_name ?? "US Central standard time"}</span>), ERCOT <Num check={`series|ercot_4cp_intervals|ercot:system|cp4_load_mw|${iv.ts}`} raw={iv.mw}>{whole(iv.mw)}</Num> MW, the load {iv.w === null ? "not held" : iv.w === 0 ? "off" : iv.w === 1 ? "on" : `${two(100 * iv.w)} percent on`}</span>)}{k.avoided === null ? "" : `: avoided ${two(100 * k.avoided)} percent`}</li>
                        ))}
                      </ul>
                    </details>
                  </div>
                ) : null}
                {(() => {
                  const bw = highLow(M.pyWs);
                  if (!bw) return null;
                  const one = (w: typeof bw.high) => <>USD <Num check={`series|price_years_by_window|${w.entity}|${w.variable}|${w.ts}`} raw={w.value}>{two(w.value)}</Num> per MWh in {w.id.slice(5)}</>;
                  return <p className="mt-3 max-w-3xl text-sm" data-years-line="1">Cheapest and dearest years<Tip label="cheapest and dearest years" id="dc-years">A flat load at {place} paid {one(bw.low)}, its cheapest whole year held, and {one(bw.high)}, its dearest; the &quot;Price years&quot; choice prices the scenarios on any of them.</Tip></p>;
                })()}
              </ToolSection>
              </div>

              <div data-question="3">
              <ToolSection title="What matters most" id="matters">
                <LoadSensitivity facts={facts} />
              </ToolSection>
              </div>
            </>
          )}
        </div>
      </div>
      {/* session 462 (chain 019): every modelling choice of the page, one line each, with the session that made it and the
          ruling where one exists (lib/decisions.ts; docs/methods/datacenter_pays_algorithm.md, section 12). Words only */}
      <DecisionsBlock id="462" title="Decisions on this page" items={DATACENTER_DECISIONS} />
      <SourceLine tables={[...INDEX.tables, "carbon_intensity_monthly", "carbon_intensity_hourly", ...(x.grid === "caiso" || M.bSite?.grid === "caiso" ? ["caiso_grid_emergencies"] : []), ...(x.grid === "ercot" ? ["ercot_large_load_status", "ercot_rtm_price_adders"] : []), ...(x.grid === "ercot" || x.grid === "caiso" ? ["scarcity_hours_by_grid"] : []), "large_load_public", "large_load_rules", "clean_energy_summary", "grid_stress_yearly", "eia930_demand_growth", "interconnection_queue_summary",...(g?.demand_source && !M.withheld ? [g.demand_source.split(" ")[0]] : []), ...(DELIVERY.table && x.grid === "ercot" ? [DELIVERY.table, ...(DELIVERY.matrix_table ? [DELIVERY.matrix_table] : [])] : []), ...(x.grid === "nyiso" ? ["nyiso_load_queue"] : []), ...(M.cFile?.clean ? ["clean_energy_hourly"] : [])]}
        note={<>The price files were built {day(INDEX.built)}. Defaults: <span className="cursor-help border-b border-dotted border-muted" title={ASSUMED.gpu.source}>power per GPU</span>, <span className="cursor-help border-b border-dotted border-muted" title={ASSUMED.pue.source}>overhead ratio</span>. The default case hour by hour: <a href={HOURLY_CSV} download data-download="csv">CSV</a>, <a href={DO_FILE} download data-download="do">Stata do-file</a>, <a href={MIRROR} download data-download="py">Python mirror</a>. <Link href={METHOD}>Method note</Link>. <span data-checked-against={CROSS.length}>{CROSS.length ? <>Compared with {CROSS.length} published figures (EIA, Lazard, the Annual Technology Baseline): {crossWords(CROSS)}.</> : <>Compared with published figures: the list of comparisons could not be read.</>} <Link href="/data/methods/datacenter_pays_algorithm#cross-checks">Each comparison, with its gap and the reason</Link>.</span></>} />
     </LoadDecisions>
  );
}

/** Session 236: Texas's delivery charges, one row a component (transmission, distribution, other riders) and the total,
 * a column a wires utility, in USD per MWh for a flat load of the reader's size served at transmission voltage. Each
 * figure is lib/datacenter/delivery.ts's sum of that utility's tariff lines of that kind and carries its check key
 * (dcd|<mw>|<utility>:<component>), which scripts/check-values.mjs recomputes from the site's file. Its own table: never
 * added to the market cost. The tariff's own lines are in the download (tables.csv, the table "delivery").
 * Session 265 (the owner's list of 14 October 2026: the table states only what the tariffs state, with no added
 * assumption): a figure that rests on a line billed per kVA (a power factor of 1) or per meter (one meter) is labelled
 * "conditional"; the first total sums only the lines with no condition (dcd|<mw>|<utility>:held) and is drawn only where
 * no line rests on one; the second total, labelled conditional, is session 236's (dcd|<mw>|<utility>:total). A line the
 * tariff applies only to some loads is in neither total, and the note names it. Each figure's hover names the tariff
 * lines it sums, with their schedule, page, date and document (linesTip, after the table). */
/** Chain 1010, Part 2 (SIT-14, SIT-15): one line beside the headline of an ERCOT load, outside every fold. The headline
 * is wholesale energy alone, so the line says what delivery adds: Oncor's total for a load this size, the lines with no
 * condition, as the fold "Delivery charges" draws it (deliveryOf, the same rows; the fold's figure carries the check
 * key). In one of the four zones of a city-owned or cooperative utility (data/siting/tx_wires_rule.json) no wires
 * utility's tariff applies, and the line says whose rate is paid instead. */
function DeliveredLine({ grid, region, parts }: { grid: string; region: string; parts: UtilityDelivery[] }): ReactNode {
  if (grid !== "ercot") return null;
  const by = utilityZone(SITING_FILES, region);
  if (by) return <p className="mt-3 max-w-[68ch] text-sm" role="note" data-utility-zone={region}>{region}: {UTILITY_ZONE_WORDS}</p>;
  const o = parts.find((p) => /^Oncor/.test(p.utility));
  if (!o || !(o.held > 0) || o.unread > 0 || o.assumed > 0) return null;  // only a total that rests on no condition and no unread line
  return <p className="mt-3 max-w-[68ch] text-sm" role="note" data-delivered="oncor">Delivered, a load this size on Oncor&apos;s lines pays about USD <span data-delivered-usd={two(o.held)}>{Math.round(o.held)}</span> more per MWh. See the fold.</p>;
}

function DeliveryTable({ parts, mw, size, href }: { parts: UtilityDelivery[]; mw: number; size: string; href: string }): ReactNode {
  const fig = (u: string, what: string) => {
    const v = deliveryStat(DELIVERY.rows, mw, `${slugOf(u)}:${what}`);
    return v === undefined ? <Missing why="No line of this kind is in the utility's tariff as the page's file holds it." /> : <Num check={`dcd|${mw}|${slugOf(u)}:${what}`} raw={v}>{shown(v)}</Num>;
  };
  const cond = (why: string) => <span className="ml-1 cursor-help border-b border-dotted border-muted text-xs italic text-muted" title={why} data-delivery-conditional="1">conditional</span>;
  const part = (d: UtilityDelivery, k: (typeof KINDS)[number]) => {
    const c = d.components.find((x) => x.kind === k);
    return (
      <span title={linesTip(d.utility, k)}>{fig(d.utility, k)}{c && c.assumed ? cond(`${c.assumed} of the ${c.lines} lines summed here are billed per kVA or per meter. The figure counts a kVA as a kW (a power factor of 1) and the site as one meter; the tariff states neither. Left out of the total without conditions.`) : null}</span>
    );
  };
  const left = parts.reduce((a, d) => a + d.conditional, 0), unread = parts.reduce((a, d) => a + d.unread, 0), lines = parts.reduce((a, d) => a + d.lines, 0);
  const named = conditionalLines();
  return (
    <div data-delivery="1">
      <Sub>Delivery charges in Texas, as the tariffs state them, USD per MWh</Sub>
      <ToolTable caption="Delivery charges in Texas by component, USD per MWh for a flat load" minWidth={560} head={["Component", ...parts.map((d) => d.utility)]}
        rows={[
          ...KINDS.map((k) => ({ key: k, cells: [KIND_LABELS[k], ...parts.map((d) => <span key={d.utility} data-delivery-kind={k}>{part(d, k)}</span>)] })),
          { key: "held", highlight: true, cells: ["Total delivery, the lines with no condition", ...parts.map((d) => <span key={d.utility} data-delivery-held={slugOf(d.utility)}>{d.assumed
            ? <Missing words="conditional" why={`${d.assumed} of ${d.utility}'s ${d.lines} lines are billed per kVA or per meter, and the tariff states neither the power factor nor the number of meters: no total is stated without them. The next row is the total with them.`} />
            : fig(d.utility, "held")}</span>)] },
          { key: "total", cells: [<Hover key="l" why="The total read another way: a kVA counted as a kW and the site as one meter, neither of which the tariff states. Where no line rests on either, it is the total above.">Total with the conditional lines: a power factor of 1, one meter</Hover>, ...parts.map((d) => <span key={d.utility} data-delivery-total={slugOf(d.utility)}>{fig(d.utility, "total")}</span>)] },
        ]} />
      <p className="mt-2 max-w-3xl text-xs text-muted" data-delivery-note="1">
        How these are counted<Tip label="how these charges are counted" id="dc-delivery">For a flat {size} load served at transmission voltage, in the area of each of Texas&apos;s four large wires utilities, as one retail customer. A component is the sum of that utility&apos;s tariff lines of that kind ({lines} lines in all): a rate per kW a month is counted on the load&apos;s size, a rate per retail customer a month is spread over the year&apos;s energy, a rate per kWh stands as it is. Two conversions are not the tariff&apos;s: a rate per kVA needs the load&apos;s power factor and a rate per meter or per ESI ID the site&apos;s count of meters, so a figure resting on either is marked conditional and is left out of the first total; the second total counts them at a power factor of 1 and one meter.
        {left ? ` In neither total, because the tariff applies them only to some loads: ${named.join("; ")}.` : ""}{unread ? ` ${unread} lines whose unit names no basis are left out too.` : ""} Each figure is rounded to the cent, so a total can differ from the sum of its rows by a cent. These charges are never added to the market cost above; to count one in a scenario, type its total as that scenario&apos;s delivery and other charges.
        {/* chain 800, session 14100 (audit F3): the tables.csv route answers 404 to all but the internal view (see above) */}
        <InternalOnly>{" "}<a href={href} download>The tariff lines as filed, CSV</a>: each schedule&apos;s name, its rate and unit as printed, its page, its date and its document (the table &quot;delivery&quot;).</InternalOnly></Tip>
      </p>
    </div>
  );
}

const matrixTip = (r: MatrixRow) => `${r.document}, filed ${r.filed}, page ${r.page ?? "not printed"} of the attachment${r.scan_page ? ` (page ${r.scan_page} of the filed scan)` : ""}. Column "${r.header}". Read from the line: "${r.sentence}".${r.digits_spaced ? " The text of the file prints this figure with its digits spaced." : ""} ${r.docket_status}.`;
/** Session 265: the tariff lines a delivery figure sums, each with its rate as printed, its schedule's page, its date and
 * its document, for the figure's hover: every figure names the charges the cited tariffs state. */
function linesTip(utility: string, kind: string): string {
  const mine = DELIVERY.rows.filter((r) => r.utility === utility && kindOf(r) === kind && conditionOf(r) !== "tariff");
  return mine.map((r) => `${r.charge.trim()}:${r.value_as_written} ${r.unit}${conditionOf(r) ? " (conditional)" : ""}; ${r.document}, page ${r.page ?? "not printed"}, effective ${r.effective ?? "not printed"}`).join(". ");
}
/** Session 265: the lines a tariff applies only to some loads, by name and condition: in neither total. */
function conditionalLines(): string[] {
  return DELIVERY.rows.filter((r) => conditionOf(r) === "tariff").map((r) => `${r.utility}'s ${r.charge.trim()} (${(r.applies ?? "").replace(/^conditional:\s*/i, "")})`);
}
/** Session 354: why no capacity figure is shown outside ERCOT. The ISO-NE and NYISO auction results are held in
 * iso_all_capacity_prices, an internal table (not in the live set); the data machine can split NYISO's public rows
 * into a public table. CAISO's resource adequacy and SPP have no market price held. */
const CAPACITY_WHY: Record<string, string> = {
  nyiso: "NYISO's capacity (ICAP spot) prices are held in the warehouse's internal table iso_all_capacity_prices, with other grids' licensed rows, and not in a public table this page may read: no public figure.",
  isone: "ISO-NE's Forward Capacity Auction results are held in the warehouse's internal table iso_all_capacity_prices, under ISO-NE's terms, and not in a public table: no public figure.",
  caiso: "California's resource adequacy is bought in bilateral contracts; no public market price of it is held in the warehouse: no public figure.",
  spp: "SPP has no capacity market; its planning reserve is met by each load-responsible entity, and no public price of it is held: no public figure.",
};

/** The Commission's wholesale transmission rate for all of ERCOT (the postage stamp rate), each year as printed, with
 * what it comes to per MWh for a flat load. Its own row: never added to the market cost. */
function MatrixCell({ rows }: { rows: MatrixRow[] }): ReactNode {
  const rates = rows.filter((r) => r.quantity === "postage_stamp_rate" && r.matrix !== "B");
  return (
    <span className="block text-ink" data-matrix="1">
      {rates.map((r) => (
        <span key={`${r.year}${r.matrix}`} className="mr-4 inline-block">
          <a href={r.scan_url || r.url} className="cursor-help no-underline hover:underline" title={`USD ${r.value.toFixed(6)} per kW of four-peak demand a year, as printed. ${matrixTip(r)}`} data-matrix-rate={r.year}>{r.year}</a>:
          {" "}<span className="cursor-help border-b border-dotted border-muted" title={`A flat load's demand in the four summer peak intervals is its size, so ${r.value.toFixed(6)} per kW a year over 8,760 hours is USD ${two((r.value * 1000) / 8760)} per MWh. This is the rate distribution providers pay for the whole grid's transmission; a retail customer pays it through its utility's transmission factor above. Not added to the market cost.`}>USD {two((r.value * 1000) / 8760)} per MWh, a flat load</span>
          <span className="ml-1 text-xs text-muted">{r.status === "approved" ? "approved" : "filed, not approved"}</span>
        </span>
      ))}
    </span>
  );
}
