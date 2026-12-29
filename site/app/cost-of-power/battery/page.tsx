import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { AskErcotLink } from "@/components/AskErcotLink";
import { Num } from "@/components/Num";
import { SiteLink as Link } from "@/components/SiteLink";
import { SourceLine, ToolHeader, ToolPage, ToolSection } from "@/components/tool/ToolPage";
import { DecisionsBlock } from "@/components/tool/DecisionsBlock";
import { BATTERY_DECISIONS } from "@/lib/decisions";
import {
  CAPACITY_WORDS, COSTS, DURATION_WORDS, LEFT_OUT, PRODUCTS, REVIEW_TABLE, STRATEGIES, STRESS_BY, TABLE, awardsBeside, debtPerMw, eventMonths, fleetBeside, fleetCase, gridOf, inputsKey, inputsOf, last36, lastTwelve,
  monthName, monthsOf, outlier, stat, stress, typedNotes, years, type AwardsSnapshot, type Inputs, type Month,
} from "@/lib/batterystack";
import awardsData from "@/data/battery_awards_beside.json";
import stepsData from "@/data/battery_scenario_steps.json";
import carbonData from "@/data/battery_carbon.json";
import carbonMarginalData from "@/data/battery_carbon_marginal.json";
import { carbonCase, type CarbonFile } from "@/lib/battery/carbon";
import asBoundsData from "@/data/battery_as_bounds.json";
import { asBounds, type AsFile } from "@/lib/battery/asbounds";  // chain 900, session 21011: the ancillary bounds, the internal view only
import { batteryTables } from "@/lib/decisiontables";  // chain 820, session 15003: "Record this comparison", the internal view only
import { ATB, debtUsd, defaultsOf, isOldParam, isScenarioParam, parseScenarios, scenarioNotes, stepState, stepsOffered, type StepFile } from "@/lib/battery/finance";
import { parseView } from "@/lib/battery/view";
import { attempt } from "@/lib/supabase";
import { STORAGE_VARS as nodeVars, storageRows } from "@/lib/nodebasisread";
import { CostTabs } from "../Tabs";
import { AfterTax } from "./AfterTax";
import { AncillaryBounds } from "./AncillaryBounds";
import { Income } from "./Income";
import { V } from "./nums";
import { NODE_LIST, placeNotes } from "./place";
import { internalView, reviewRows, rowsOf, stressRowsOf } from "./read";
import { RealFleet } from "./RealFleet";   // chain 1010, BAT-01: the model's battery beside Texas's real fleet, under the headline
import { AlwaysAvailable, RegulationCalled } from "./Said";   // chain 1010, BAT-11 and BAT-13: in the note under the income
import { REAL_FLEET, realFleet } from "@/lib/battery/realfleet";
import { BatteryCharts, BatteryDecisions, BatteryHeadline, BatterySensitivity, Scenarios } from "./Scenarios";
import { Settings } from "./Settings";
import { StormCap } from "./Storm";   // chain 1010, BAT-04: the storm week's reserve prices beside the two caps
import { priceYears } from "@/lib/priceyearsread";

// Session 203: the page restyled on the brand, version 0 (docs/brand.md, direction A). The year chart names its series
// on the chart (the legend's own three words) where it had a legend box.
// Session 235 (the brand approved, 12 October 2026): the three families and the wrapper are components/Brand.tsx and
// every rule is in app/tokens.css; until then this page loaded the families itself and its rules were in brand.css.

// Session 67: "What a battery earns". What a grid battery of the reader's size and duration earned from energy and
// from ancillary services together, split hour by hour so nothing is counted twice, and whether that covers its debt.
// Every number is computed by lib/batterystack.ts from the rows of battery_stack_monthly (warehouse/derived/
// battery_stack.py), read from Supabase, and carries a check key (bs|<inputs>|<stat>) that scripts/check-values.mjs
// recomputes from its own read. No capacity price is read: the capacity table is internal and is named nowhere here.
// Session 71: the page leads with the last twelve months (the summary sentence, the first headline number, the first
// column of the income table); the average of every year held follows, and beside it the same average without the one
// month that is more than a quarter of everything held (ERCOT's February 2021), which stays in every other figure and
// on the chart. Wording, order and layout only: no number changed.
// Session 86: NYISO and SPP are built and in review. A visitor sees them greyed, as before; with the internal cookie
// they open, and their rows come from data/battery_stack_review.json (battery_stack_review_monthly, held out of the
// live set so no live number moves), not from Supabase. ISO-NE and MISO are not built: their reserve prices are
// internal, and the page says "held, not shown: license needed".
// Session 178: one line under the income table sets the model's day-ahead ancillary revenue beside what ERCOT's storage
// resources were really awarded, from data/battery_awards_beside.json (warehouse/derived/battery_awards_compare.py; no
// new read of the live set, check keys bsa|<strategy>_<N>h|<stat>). The lead links the step-by-step note
// (docs/methods/battery_earns_algorithm.md) and the source line offers the default case hour by hour, with its do-file.
// Session 179: "Scenarios A and B" (Scenarios.tsx): assumptions with their cited defaults and Resets, two scenarios on
// the same seven rows, and a sensitivity chart, all computed in the browser from the months above
// (lib/battery/finance.ts). The two assumptions inside the model, efficiency and cycles a day, take the steps of
// data/battery_scenario_steps.json (warehouse/derived/battery_scenario_steps.py) and nothing between. Both scenarios
// live in the address (two-letter parameters, defaults omitted).
// Session 195: scenario A sets the headline. "Your battery" holds no fixed O&M and no annual debt payments of its own:
// the page's inputs take both from scenario A as the address has it (an older link's `fom` and `ds` are read as A's),
// and the summary sentence, the three headline numbers and each month's coverage follow A in the browser as it is
// changed. The last twelve months end with the last complete month in the table (lib/batterystack.ts, lastTwelve).
// Session 208 (the owner's rulings of 12 October 2026): one page, three questions, nothing folded. (1) "What did it
// earn?": the headline, the three numbers, the year chart and the income table, unchanged, with one sentence under the
// table (energy at the hub, not the battery's node; reserves paid and never called) and a CSV of every month.
// (2) "Is it worth building?": scenarios A and B, with the contract's share and price as scenario assumptions (0 by
// default, so the default is fully merchant) and the results table. (3) "What matters most": the NPV sensitivity chart
// with one line on how to read it. Gone from the page: the standalone contract panel and "With your contract"
// (Contract.tsx stays on disk, undrawn), the "Other grids" table (one line under the grid picker), and the folds
// "Every month" (the CSV), "Stress days" (the table battery_stack_stress_daily is public) and "What this model cannot
// see" (docs/methods/battery_earns_algorithm.md, section 4.11). The defaults: hurdle rate 12 percent and debt share 20
// percent, Lazard's storage cases (lib/battery/finance.ts). At a contract share of 0 every number that stays is what
// it was.
// Session 257 (the owner's task of 13 October 2026, session 246's list): CAISO at ERCOT's depth on this page. (a) The
// sentence of the stress days names the events of the grid shown, read from battery_stack_stress_daily (read.ts,
// stressRowsOf): ERCOT's three by their names, as before, and CAISO's by their days, since a rule makes them from
// CAISO's own notices. (b) Under the income table CAISO has the line that ERCOT's awards line is for ERCOT: the model's
// 2025 energy and regulation income for a 4-hour battery on the day-ahead schedule (computed from
// battery_stack_monthly, check keys bs|<that case>|year_kw:2025:<streams>) beside what CAISO's market monitor says the
// real fleet earned (a cited constant, lib/batterystack.ts, FLEET_BESIDE). No ERCOT number moved.
// Session 296 (the owner's ten rulings of 15 October 2026, the page's pass 1): the left box is "Assumptions", five
// sections that open and close (Settings.tsx): the battery and the units, the headline figures (up to six of eight),
// the charts (up to three of four, at a linear, log or adjusted scale), the financing (the twelve assumptions of the
// scenario in view, the contract as a sub-group, moved here from the second question) and the sensitivity (a sourced
// range or a percent step, in NPV or IRR). The income table's columns are the calendar years, the last twelve months
// and one window the reader sets with year pickers, leaving out the grid's stress events by a checkbox each
// (Income.tsx): no window is the ERW's. Every grey note that explained is a hover tip; every chart and the income table
// have a Chart | Table toggle; the 8-hour defaults are NREL's Annual Technology Baseline 2025 (lib/batterystack.ts,
// COSTS). The three questions, their order and every figure at the defaults are unchanged, except the 8-hour page's
// cost figures and the sensitivity chart, which item 7 and item 8 move. The reader's view lives in the address with
// the scenarios (lib/battery/view.ts; nothing is requested).
export const metadata: Metadata = { title: "What a battery earns" };
export const dynamic = "force-dynamic";

const METHOD = "/data/methods/battery_stack";
const MONITOR = `${METHOD}#caiso-market-monitor`;
const ALGORITHM = "/data/methods/battery_earns_algorithm";
const REAL_FLEET_NOTE = `${ALGORITHM}#real-fleet`;   // chain 1010, BAT-01: how the fleet's figure under the headline is counted
const DISPATCH = "/battery/erw_2026_battery_dispatch.csv", DO_FILE = "/battery/erw_2026_battery_replication.do", MIRROR = "/battery/erw_2026_battery_replication.py";
const MONTHS_CSV = "/cost-of-power/battery/months.csv";
const STRESS_DOWNLOAD = "/api/download?table=battery_stack_stress_daily";

export default async function Battery({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const sp = await searchParams;
  const internal = await internalView();
  const q = Object.fromEntries(Object.entries(sp).map(([k, v]) => [k, typeof v === "string" ? v : undefined]));
  const asked = inputsOf(q, internal);
  const g = gridOf(asked.grid);
  // a grid in review is read from the committed snapshot, never from Supabase
  const read = g.review ? { ok: true as const, data: reviewRows(asked.grid, asked) } : await attempt(() => rowsOf(g.entity!, asked));
  const rows = read.ok ? read.data : [];
  const ms: Month[] = monthsOf(rows, asked.strat, asked.dur);
  // session 195: scenario A, as the address has it, sets the page's fixed O&M and annual debt payments
  const steps = stepsData as unknown as StepFile;
  const stepCase = steps.cases[`${asked.grid}|${asked.strat}|${asked.dur}`] ?? null;
  const offered = stepsOffered(steps, stepState(stepCase, ms, (last36(ms)?.months ?? []).map((r) => r.m)));
  const A = parseScenarios(q, defaultsOf(COSTS[asked.dur]), offered, asked.mw).a;
  // session 296: the reader's view, as the address has it
  const view = parseView(q);
  // session 352: the price years held for the battery shown (price_years_by_window), offered in the box; the page's own
  // last twelve months stay the default
  const py = g.entity ? await priceYears("battery", g.entity, `${asked.strat}_${asked.dur}h`) : null;
  const pyWs = py?.ok ? py.ws : [];
  // session 355 (the chain of 20 October 2026, night): the band of ERCOT's storage nodes against the hub, over the
  // battery's last twelve months (node_basis_summary, the data machine's session 358): each month's four-hour spread at
  // the 10th percentile, median and 90th of the storage nodes, the hub's own spread over the same days, and the share of
  // nodes wider than the hub; the twelve months' means weighted by the days held. Shown beside the figures, added to none.
  const l12m = lastTwelve(ms)?.map((r) => r.m) ?? [];
  // chain 820, session 15005 (the laptop's row FW19): ERCOT's twelve months stop while its ancillary prices are held
  // (ERCOT's hourly ancillary service prices, newest hour 30 October 2026, held by the ruling of 6 November 2026). Said in the internal view only
  // until chain 1010 (item BAT-15, the owner's list): a visitor is shown the note too, whole, since the months a visitor reads stop there as well;
  // and only while the newest month held is two or more months behind the current one (one is the usual lag)
  const lastHeld = l12m.length === 12 ? l12m[11] : null;
  const now = new Date();
  const behind = lastHeld ? now.getUTCFullYear() * 12 + now.getUTCMonth() - (Number(lastHeld.slice(0, 4)) * 12 + Number(lastHeld.slice(5, 7)) - 1) : 0;
  const ercotWaits = asked.grid === "ercot" && lastHeld !== null && behind >= 2;
  const nodeRead = asked.grid === "ercot" && g.entity === "ercot:HB_HUBAVG" && l12m.length === 12 ? await storageRows() : null;
  type NodeMonth = { m: string; ts: string } & Record<(typeof nodeVars)[number], number>;
  const nodeMonths: NodeMonth[] | null = nodeRead?.ok ? (() => {
    const out = l12m.map((m) => {
      const at = (v: string) => nodeRead.data.find((r) => r.ts_utc.slice(0, 7) === m && r.variable === `dam_storage_${v}`);
      if (nodeVars.some((v) => !at(v))) return null;
      return { m, ts: at("days")!.ts_utc, ...Object.fromEntries(nodeVars.map((v) => [v, Number(at(v)!.value)])) } as NodeMonth;
    });
    return out.every(Boolean) ? (out as NodeMonth[]) : null;
  })() : null;
  const nodeDays = nodeMonths ? nodeMonths.reduce((a, r) => a + r.days, 0) : 0;
  const nodeMean = (v: (typeof nodeVars)[number]) => (nodeMonths && nodeDays ? nodeMonths.reduce((a, r) => a + r[v] * r.days, 0) / nodeDays : 0);
  const nodeWhy = asked.grid !== "ercot" ? "" : !nodeRead ? "" : !nodeRead.ok ? `node_basis_summary could not be read: ${nodeRead.reason}`
    : !nodeMonths ? `node_basis_summary does not hold the storage nodes for every one of the battery's last twelve months (${monthName(l12m[0])} to ${monthName(l12m[11])}).` : "";
  // session 263: what the address asked for and the page does not show as asked is said, in one line, never replaced in silence
  const asItWas = [...typedNotes(q, asked), ...scenarioNotes(q, defaultsOf(COSTS[asked.dur]), offered)];
  // session 7519 (the read as a developer choosing between two nodes, row 1): a hub, a zone or a node named in the
  // address is not held by this tool, and the status line says so (place.ts)
  asItWas.push(...placeNotes(q, g));
  const x: Inputs = { ...asked, fom: A.fom, ds: debtUsd(A, asked.mw) };
  const key = inputsKey(x);
  const held = ms.filter((r) => r.held);
  const st = (s: string) => stat(rows, [], x, s);
  const ys = years(ms);
  const top = outlier(ms);
  const size = `${x.mw.toLocaleString("en-US")} MW, ${x.dur}-hour`;
  const leftOut = ms.reduce((a, r) => a + r.daysOut, 0), leftAnc = ms.reduce((a, r) => a + r.daysOutAncillary, 0);
  const defaultDs = Math.round(debtPerMw(x.dur) * x.mw);
  const products = PRODUCTS[x.grid];
  const scenarioParams = Object.fromEntries(Object.entries(q).filter(([k, v]) => (isScenarioParam(k) || isOldParam(k)) && v !== undefined).sort(([a], [b]) => a.localeCompare(b))) as Record<string, string>;
  const beside = awardsBeside(awardsData as unknown as AwardsSnapshot, x.grid, x.strat, x.dur);
  const asView = internal ? asBounds(asBoundsData as unknown as AsFile, x.grid, x.strat, x.dur, x.mw) : null;
  // session 257: the events of the grid shown, from the stress table's rows (a grid in review holds none and is not asked)
  const stressRead = g.review || !read.ok ? null : await attempt(() => stressRowsOf(g.entity!, asked));
  const events = stressRead?.ok ? stress(stressRead.data, x.strat, x.dur) : [];
  // session 296: each event's revenue by month, for the income table's "leave out" boxes
  const em = stressRead?.ok ? eventMonths(stressRead.data, x.strat, x.dur) : {};
  // session 297: the grid's peak stress event, by its window's revenue, for the stress repeats (USD per kW)
  const peakEvent = events.length ? events.reduce((a, e) => (e.total > a.total ? e : a)) : null;
  // chain 1010, BAT-04: the strategy and duration go with it, for the storm window solved under the cap (Storm.tsx)
  const peak = peakEvent ? { kw: peakEvent.total / 1000, label: peakEvent.label, event: peakEvent.event, strat: x.strat, dur: x.dur } : null;
  // session 257: the published real-fleet figures beside the model's own case (CAISO: a 4-hour battery, day-ahead, 2025).
  // The case's months are the page's own rows when it is the battery shown, else one more read of the same table
  const fleet = g.review || !read.ok ? null : fleetBeside(x.grid);
  const fleetX = fleet ? fleetCase(fleet, x.grid, x.mw) : null;
  const fleetRead = !fleet ? null : fleet.strat === asked.strat && fleet.dur === asked.dur ? { ok: true as const, data: rows } : await attempt(() => rowsOf(g.entity!, fleet));
  const fleetRows = fleetRead?.ok ? fleetRead.data : [];
  const fleetKey = fleetX ? inputsKey(fleetX) : "";
  const fleetStat = (s: string) => (fleetX ? stat(fleetRows, [], fleetX, s) : null);
  const fleetEnergy = fleet ? fleetStat(`year_kw:${fleet.year}:energy`) : null, fleetReg = fleet ? fleetStat(`year_kw:${fleet.year}:${fleet.regulationStreams}`) : null;
  // chain 1010, BAT-01: what Texas's real fleet made over the months its table holds whole, beside this battery over
  // the same months, both from the page file (lib/battery/realfleet.ts; no new read). ERCOT at the hub average only
  const real = x.grid === "ercot" && g.entity === REAL_FLEET.model_entity && read.ok ? realFleet(x.strat, x.dur) : null;
  const two = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const broken = (() => { const t = ys.map((r) => r.energy + r.ancillary).sort((a, b) => b - a); return t.length > 2 && t[0] > 2.5 * t[1] ? ys.find((r) => r.energy + r.ancillary === t[0])! : null; })();
  const before2024 = ys.some((r) => r.y < "2024");
  // the year chart's first line (session 296: in its hover tip, handed to the chart from here)
  const upper = before2024
    ? "This is optimistic, not an upper bound: before 2024 it is mostly payment for holding reserves, to a battery longer than any Texas then had, and 2021 is one week of February. Recent years are the ones to read."
    : `This is optimistic, not an upper bound: the battery is assumed to sell as much of its power as reserves as it likes at the posted price, and is never called. ${g.name} is held from ${g.from}, so every year here is a recent one.`;
  const topName = top ? `${monthName(top.m)}${top.m === "2021-02" ? " (Winter Storm Uri)" : ""}` : "";
  const strategyLine = x.strat === "foresight"
    ? "Perfect foresight: energy at the hourly real-time price and ancillary services at day-ahead prices, all known in advance. Optimistic, not a forecast, and not an upper bound: hourly prices and an empty start each day leave some of what foresight could earn out."
    : "Day-ahead schedule: the battery is scheduled against day-ahead energy and ancillary prices and paid those prices, with no real-time trading. It assumes its offers clear at the day-ahead price.";
  // the CSV of every month takes the page's own four parameters and scenario A's, as this request has them
  const monthsQuery = new URLSearchParams();
  for (const [k, v] of Object.entries(q)) if (v !== undefined && (["grid", "dur", "strat", "mw"].includes(k) || isScenarioParam(k) || isOldParam(k))) monthsQuery.set(k, v);
  const monthsHref = `${MONTHS_CSV}${monthsQuery.size ? `?${monthsQuery.toString()}` : ""}`;
  const stepMeta = { built: steps.built, rte_steps: steps.rte_steps, cycle_steps: steps.cycle_steps };
  const costs = COSTS[x.dur];

  // data-no-usage: no usage count on this tool page (the owner's ruling of 11 October 2026; components/Usage.tsx). Until
  // session 208 the contract panel's promise "sent or stored" silenced the counter; the mark says it outright
  return (
    <Brand noUsage>
    <ToolPage>
      <ToolHeader
        title="What a battery earns"
        crumb={<CostTabs active="battery" />}
        lead={<>What a grid battery would have earned from energy and from ancillary services together, by year and by stream, whether that covers its debt, and whether it is worth building. The battery is split hour by hour between the two, so nothing is counted twice. <Link href={METHOD}>Method</Link>. <Link href={ALGORITHM}>Every number, step by step</Link>.</>}
      />
      {/* session 92: drawn only in the internal view while /ask/ercot is in review (components/AskErcotLink.tsx) */}
      {x.grid === "ercot" ? <AskErcotLink context={{ view: "/cost-of-power/battery", title: "What a battery earns", settings: { grid: "ERCOT", duration: `${x.dur} hours`, strategy: `${STRATEGIES[x.strat]} (${x.strat})`, size: `${x.mw} MW` } }} /> : null}
      <BatteryDecisions key={`${x.grid}|${x.dur}|${x.strat}|${x.mw}|${JSON.stringify(scenarioParams)}`} ms={ms} mw={x.mw} costs={costs} stepCase={stepCase}
        stepMeta={stepMeta} initial={scenarioParams} view={view} peak={peak} hours={x.dur} years={pyWs}>
        <div className="grid gap-8 lg:grid-cols-[290px_minmax(0,1fr)]">
          <aside>
            {/* session 296: the box "Assumptions", five sections (Settings.tsx) */}
            <Settings x={x} internal={internal} gridName={g.name} costs={costs} defaultDs={defaultDs} stepMeta={stepMeta} years={pyWs} yearsRead={py?.ok ?? false} />
          </aside>

          <div className="min-w-0">
            {asItWas.length ? (
              <p className="mb-6 border border-rule bg-paper px-3 py-2 text-sm" role="status" data-typed-notes={asItWas.length}>{asItWas.join(" ")}</p>
            ) : null}
            {g.review ? (
              <p className="mb-6 border-l-2 border-accent bg-paper px-4 py-3 text-sm" data-in-review-grid={x.grid}>
                <strong>{g.name} is in review and shown in the internal view only.</strong> {DURATION_WORDS[x.grid]} {LEFT_OUT[x.grid]}.
              </p>
            ) : null}
            {!read.ok ? (
              <p className="mb-6 border border-rule bg-paper px-3 py-2 text-sm" role="status">The table could not be read, so no number is shown: {read.reason}</p>
            ) : !held.length ? (
              <p className="mb-6 border border-rule bg-paper px-3 py-2 text-sm" role="status">No month is held for this battery in {g.name}.</p>
            ) : (
              <>
                <div data-question="1">
                <ToolSection title="What did it earn?" id="earned">
                  {/* session 195: the summary sentence and the headline numbers are scenario A's (Scenarios.tsx) */}
                  <BatteryHeadline ms={ms} x={x} gridName={g.name} gridFrom={g.from} />
                  {/* chain 1010, BAT-01: real batteries beside the model's, over the months the fleet's table holds whole */}
                  {real ? <RealFleet pair={real} more={<Link href={REAL_FLEET_NOTE}>How the fleet is counted</Link>} /> : null}

                  {/* session 296: the charts the reader picked; by default the year chart alone, as before */}
                  <BatteryCharts ms={ms} x={x} ys={ys} upper={upper} strategyLine={strategyLine}
                    brokenNote={broken ? <> {broken.y} is off the scale at <V pre={key} s={`year:${broken.y}:total`} v={st(`year:${broken.y}:total`)} /> USD per kW: Winter Storm Uri, when reserve prices cleared far above the offer cap for days. <StormCap /></> : null} />

                  <Income ms={ms} x={x} pre={key} gridName={g.name} products={products} capacityWords={CAPACITY_WORDS[x.grid]} em={em}
                    events={events.map((e) => ({ event: e.event, short: e.short, label: e.label }))} />
                  {/* chain 900, session 21011 (part C): the ancillary income between the model's prices and ERCOT's storage awards, the internal view only (AncillaryBounds.tsx) */}
                  {internal && asView ? <AncillaryBounds v={asView} gridName={g.name} /> : null}
                  {beside ? (
                    <p className="mt-3 max-w-3xl text-sm" data-awards-beside={`${x.strat}_${x.dur}h`}>
                      Day-ahead ancillary services, {monthName(beside.first)} to {monthName(beside.last)}: this model takes USD <Num check={`bsa|${x.strat}_${x.dur}h|model`} raw={beside.model}>{two(beside.model)}</Num> per
                      kW a month; ERCOT&apos;s storage resources were awarded USD <Num check={`bsa|${x.strat}_${x.dur}h|fleet`} raw={beside.fleet}>{two(beside.fleet)}</Num> per kW of their power a month;
                      the model is <Num check={`bsa|${x.strat}_${x.dur}h|ratio`} raw={beside.ratio}>{two(beside.ratio)}</Num> times the awards. <Link href={ALGORITHM}>How this is counted</Link>.
                    </p>
                  ) : null}
                  {/* session 257: for CAISO, the market monitor's real fleet plays the part of ERCOT's awards line */}
                  {fleet && fleetEnergy !== null && fleetReg !== null ? (
                    <p className="mt-3 max-w-3xl text-sm" data-fleet-beside={`${x.grid}_${fleet.year}`}>
                      In {fleet.year}, for a {fleet.dur}-hour battery on the day-ahead schedule, this model takes USD <V pre={fleetKey} s={`year_kw:${fleet.year}:energy`} v={fleetEnergy} /> per
                      kW from energy and USD <V pre={fleetKey} s={`year_kw:${fleet.year}:${fleet.regulationStreams}`} v={fleetReg} /> from regulation; {g.name}&apos;s market monitor reports that real batteries in its area
                      with a full year of operation earned about USD <span data-fleet-published="energy">{fleet.energy}</span> per kW from energy and USD <span data-fleet-published="regulation">{fleet.regulation}</span> from regulation
                      ({fleet.publisher}, <a href={fleet.url} rel="noopener">{fleet.report}</a>, {fleet.where}). <span data-fleet-why="1">The two differ in regulation: this model sells it as if the market had no size, and the monitor writes that &ldquo;there is a large amount of battery capacity competing to provide a relatively low amount of required regulation&rdquo;.</span> <Link href={MONITOR}>How this is counted</Link>.
                    </p>
                  ) : null}
                  {/* session 208 (ruling 2): one sentence of what the model cannot see; the rest is in the methods note.
                      Session 296: kept in view, not a hover tip, for its checked number and its link */}
                  <p className="mt-2 max-w-3xl text-xs text-muted" data-income-note="1">
                    Energy is priced at {g.name}&apos;s {g.at ?? `${g.hub} hub`}, not the battery&apos;s own node; reserves are paid for being held and are assumed never called.
                    {/* chain 1010, items BAT-13 and BAT-11 (Said.tsx): what ERCOT's telemetry shows of regulation, and what the model's battery is beside the real fleet */}
                    <RegulationCalled grid={x.grid} more={<Link href={`${ALGORITHM}#said-beside`}>What that is worth is in the method</Link>} /><AlwaysAvailable grid={x.grid} />
                    {top ? <> {topName} alone is <V pre={key} s="top_share" v={st("top_share")} /> percent of everything this battery would have earned in the {held.length} months held; leave it out of your window to see the average without it.</> : null}
                    {" "}<Link href={`${ALGORITHM}#cannot-see`}>What else the model cannot see</Link>.
                    {/* session 7519 (the read, row 2): where the site holds a settlement point by its name, and two side by side */}
                    {x.grid === "ercot" ? <span data-node-list="1"> A settlement point by ERCOT&apos;s own name, and two of them side by side (day-ahead prices against the hub average, not a battery&apos;s income): <Link href={NODE_LIST}>the ERCOT node list</Link>.</span> : null}
                  </p>
                  {nodeMonths ? (
                    <div className="mt-2 max-w-3xl text-xs text-muted" data-node-band="storage">
                      {/* session 355: ERCOT's storage nodes against the hub, each month with its keys (node_basis_summary) */}
                      <p>
                        At its own node: over the same twelve months ({nodeDays} days held), the day-ahead four-hour spread at ERCOT&apos;s storage nodes averaged USD {nodeMean("spread_4h_p10").toFixed(2)} per MWh at the
                        10th percentile, {nodeMean("spread_4h_p50").toFixed(2)} at the median and {nodeMean("spread_4h_p90").toFixed(2)} at the 90th, against {nodeMean("hub_spread_4h").toFixed(2)} at the hub;
                        {" "}{nodeMean("share_wider_pct").toFixed(1)} percent of storage nodes had a wider spread than the hub. The median node&apos;s spread is {(100 * nodeMean("spread_4h_p50") / nodeMean("hub_spread_4h")).toFixed(1)} percent
                        of the hub&apos;s: the energy this page counts at the hub would scale about with it, the reserves not at all. Added to no figure (node_basis_summary).
                      </p>
                      <details className="mt-1">
                        <summary className="cursor-pointer py-1">Each month: days held; the storage nodes&apos; four-hour spread at the 10th percentile, median and 90th; the hub&apos;s; the share wider</summary>
                        <ul className="mt-1 space-y-0.5">
                          {nodeMonths.map((r) => {
                            const k = (v: string) => `series|node_basis_summary|ercot:HB_HUBAVG|dam_storage_${v}|${r.ts}`;
                            return <li key={r.m}>{monthName(r.m)}: <Num check={k("days")} raw={r.days}>{r.days}</Num> days; <Num check={k("spread_4h_p10")} raw={r.spread_4h_p10}>{r.spread_4h_p10.toFixed(2)}</Num>, <Num check={k("spread_4h_p50")} raw={r.spread_4h_p50}>{r.spread_4h_p50.toFixed(2)}</Num>, <Num check={k("spread_4h_p90")} raw={r.spread_4h_p90}>{r.spread_4h_p90.toFixed(2)}</Num>; hub <Num check={k("hub_spread_4h")} raw={r.hub_spread_4h}>{r.hub_spread_4h.toFixed(2)}</Num>; <Num check={k("share_wider_pct")} raw={r.share_wider_pct}>{r.share_wider_pct.toFixed(2)}</Num> percent wider</li>;
                          })}
                        </ul>
                      </details>
                    </div>
                  ) : nodeWhy ? <p className="mt-2 max-w-3xl text-xs text-muted" data-node-band="none">At its own node: {nodeWhy}</p> : null}
                  <p className="mt-2 max-w-3xl text-xs text-muted" data-months-csv="1">
                    <a href={monthsHref} download>Every month, CSV</a>: energy, ancillary and total for {size}, each month&apos;s coverage at scenario A&apos;s costs, days held and days left out
                    (<V pre={key} s="out" v={st("out")} /> {st("out") === 1 /* session 5501, battery faults row 12: not "1 days" */ ? "day" : "days"} in all{leftOut ? `, ${leftAnc} of them for a missing ancillary price` : ""}).
                    {/* session 257: the events of the grid shown, read from the table: ERCOT's by name, CAISO's by their days */}
                    {events.length ? <span data-stress-days={events.map((e) => e.event).join(" ")}> The stress days{STRESS_BY[x.grid] ? `, ${STRESS_BY[x.grid]}` : ""} ({events.map((e) => e.short).join(", ")}): <a href={STRESS_DOWNLOAD} download>the table, CSV</a>.</span>
                      : stressRead && !stressRead.ok ? <span data-stress-days=""> The stress days: <a href={STRESS_DOWNLOAD} download>the table, CSV</a>.</span> : null}
                  </p>
                </ToolSection>
                </div>

                <div data-question="2">
                <ToolSection title="Is it worth building?" id="scenarios">
                  {ercotWaits && lastHeld ? (
                    <p className="mb-4 max-w-3xl text-sm text-muted" data-ercot-months-wait="1">
                      ERCOT&apos;s last twelve months end with {monthName(lastHeld)} and stay there for now. The model needs ERCOT&apos;s
                      day-ahead ancillary prices, which the warehouse holds to 30 October 2026: ERCOT publishes them on paths its robots
                      file disallows, and since a ruling of 6 November 2026 the warehouse does not ask those paths. The months move when
                      those prices come in by another way.
                    </p>
                  ) : null}
                  {/* chain 820, session 15001: the CO2 row, the internal view only (lib/battery/carbon.ts) */}
                  <Scenarios x={x} carbon={internal ? carbonCase(carbonData as unknown as CarbonFile, x.grid, x.strat, x.dur) : null} carbonMarginal={internal ? carbonCase(carbonMarginalData as unknown as CarbonFile, x.grid, x.strat, x.dur) : null} carbonOn={internal}
                    record={internal ? { place: `${g.name}, ${g.entity?.split(":")[1] ?? g.hub}`, tables: batteryTables() } : null} />
                  {/* chain 800, session 14100: the after-tax model to an operator's depth, the internal view only (AfterTax.tsx) */}
                  {internal ? <AfterTax mw={x.mw} /> : null}
                </ToolSection>
                </div>

                <div data-question="3">
                <ToolSection title="What matters most" id="matters">
                  <BatterySensitivity x={x} />
                </ToolSection>
                </div>
              </>
            )}
          </div>
        </div>
      </BatteryDecisions>
      {/* session 5001 (chain 233): the decisions on the page, as the generator's and the datacenter's foot carries them, open (nothing collapsed) */}
      <DecisionsBlock id="5001" title="Decisions on this page" items={BATTERY_DECISIONS} open />
      <SourceLine tables={g.review
        ? [REVIEW_TABLE, "iso_hub_prices_history", ...(x.grid === "nyiso" ? ["nyiso_rtm_zone_prices", "nyiso_dam_zone_prices", "nyiso_as_prices"] : ["iso_rtm_hub_prices", "iso_dam_hub_prices", "spp_as_prices"])]
        : [TABLE, ...(x.grid === "ercot" ? ["ercot_all_hub_prices_history", "iso_rtm_hub_prices", "iso_dam_hub_prices", "ercot_as_prices"] : ["iso_hub_prices_history", "iso_rtm_hub_prices", "iso_dam_hub_prices", "caiso_as_prices"]),
          // session 585 (the trader path's walk): the awards line and the storage nodes' band draw figures from two more
          // tables, named here whenever they are drawn
          ...(beside ? [(awardsData as unknown as { fleet_table: string }).fleet_table] : []), ...(nodeMonths ? ["node_basis_summary"] : [])]}
        note={<>Derived by the ERW from {g.name}&apos;s public prices; {g.review ? "the first table is what this page reads, from the site's own copy of it" : "the first table is what this page reads"}. Cost defaults: Lazard, Levelized Cost of Energy+, June 2025, at 2 and 4 hours; at 8 hours <a href={ATB.url} rel="noopener">NREL&apos;s Annual Technology Baseline 2025</a>. Solar, wind and gas peakers are on <Link href="/cost-of-power/seller">the seller tab</Link>. The default case hour by hour: <a href={DISPATCH} download>CSV</a>, with a <a href={DO_FILE} download>Stata do-file</a> and its <a href={MIRROR} download>Python mirror</a> that rebuild the headline numbers from it. <span data-checked-against="25">Checked against: 25 published figures (Lazard, the Annual Technology Baseline, CAISO&apos;s market monitor, ERCOT&apos;s awards, EIA, and seven comparisons with published ERCOT battery figures). <Link href="/data/methods/battery_earns_algorithm#cross-checks">Each comparison, with its gap and the reason</Link>.</span></>} />
    </ToolPage>
    </Brand>
  );
}
