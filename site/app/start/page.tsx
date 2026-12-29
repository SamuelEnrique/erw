// Session 12202 (chain 800, part E): the start page, /start, where a reviewer link lands (lib/reviewer.ts). In review
// like every page. What the ERW is in Samuel's own sentence of 16 November 2026, live counts and the tools. The counts
// are read, never typed. No battery, no price board and no other tool is named here.
// Chain 800, session 13030 (look B): the counts as one sentence in ink, two wide doors and four in a ruled list, each
// door's three steps in a Fold. (That page is in git history; what it held is kept below: the steps, the counts' words.)
// Chain 800, session 14000 (the mockup "Start" of docs/brand/lookb-artboards.md, Samuel's word of 5 December 2026, 17:45
// PST): one answer first, then today's finding, then the five tools as a table.
// - The counts lead with the whole warehouse as STATUS.md has it (components/look/WarehouseCounts.tsx; the generated file
//   read at build, never typed), then, smaller, what the site's tools read (lib/about.ts counts, the same as /about and /data).
// - One answer first: a small working box prices a datacenter's power, the grid and the size, Show; the large figure with
//   the two beside it, from the Datacenters page's own model (app/cost-of-power/model.ts loadModel) at its defaults for
//   everything else, so the figures are the full page's for the same load, to the cent. A link opens the full page.
// - Today's finding with its chart (StartFinding.tsx; the approved findings only). With none dated today or before, the
//   box's grid price by year, with its chart, takes the place: never an empty slot.
// - The five tools as a table, each with one live figure and what it is. The six doors' steps and the counts' words fold
//   at the foot, word for word, so nothing a reader reached is lost.
import type { Metadata } from "next";
import type { ReactNode } from "react";
import { Brand } from "@/components/Brand";
import { Num } from "@/components/Num";
import { Fold, HeadlineFigure, WarehouseCounts, YearBars } from "@/components/look";
import { SiteLink as Link } from "@/components/SiteLink";
import { catalogue, newest } from "@/lib/data";
import { DOCS } from "@/lib/markdown";
import { attempt } from "@/lib/supabase";
import { doorsFor, ERW_SENTENCE, REVIEW_LIMITS, type Door } from "@/lib/start";
import { counts } from "@/lib/about";  // session 12410 (hostile read S1): one count for /start, /about and /data
import { INDEX } from "@/lib/datacenterdata";
import { DEFAULTS, RATED_MAX_WORDS, gpuHour, hrefOf, loadWords, two, usdShort } from "@/lib/datacenter";
import { inputsFrom, loadModel } from "@/app/cost-of-power/model";
import { approvedFindings } from "@/lib/daily";
import { todayPacific } from "@/lib/dailyrules";
import { STARTERS } from "@/lib/chat/starters";
import { showcaseFor } from "@/lib/thesis/showcase";
import { StartFinding } from "./StartFinding";
// session 14000: the finding's chart is drawn in the Research motion layout, whose styles the page brings, as Research does
import "@/components/research/motion/motion.css";

// session 14000: the box's answer is computed for the grid and size asked (the address's searchParams make each request
// its own); the reads under it keep the hour
export const revalidate = 3600;
// session 13030 (first-visit S3): the tab reads the full name, not "Start | ERW" (to a climate investor ERW is
// enhanced rock weathering); the layout's template is left out with absolute, as the home page's title is
export const metadata: Metadata = { title: { absolute: "Energy Research Warehouse" }, robots: { index: false, follow: false } };

const DC_METHOD = "/data/methods/datacenter_cost";
const H2 = "m-0 font-serif text-[22px] font-semibold text-ink";
const DEMAND = "eia930_all_demand";   // the Grid tool's Now view reads the Lower 48's demand from the same table

/** session 13030 (look B): a door's three steps; session 14000: all six in one Fold at the foot */
function Steps({ d }: { d: Door }) {
  return (
    <div className="mb-3" data-door={d.id}>
      <p className="m-0 text-sm font-medium"><Link href={d.href}>{d.title}</Link>: {d.line}</p>
      <ol className="ml-5 max-w-[68ch] list-decimal text-sm">{d.steps.map((s) => <li key={s}>{s}</li>)}</ol>
    </div>
  );
}

export default async function Start({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const sp = await searchParams;
  const one = (k: string) => (typeof sp[k] === "string" ? (sp[k] as string) : undefined);
  // the box asks for the grid and the size; every other input is the Datacenters page's default
  const q: Record<string, string | undefined> = { grid: one("grid"), mw: one("mw") };
  const [cat, dem, M] = await Promise.all([
    attempt(catalogue),
    // the newest hour, however old: EIA-930 runs a day or more behind, and a window of the last two days empties when
    // it runs later than that (session 14000)
    attempt(() => newest(DEMAND, "eia930:US48", "demand_mw")),
    attempt(() => loadModel(inputsFrom(q), false, q.grid, q)),
  ]);
  const c = cat.ok ? counts(cat.data, DOCS.sources) : null;
  const lastDemand = dem.ok ? dem.data : null;
  const m = M.ok ? M.data : null;
  const x = m?.x ?? inputsFrom(q);
  const s12 = m && !m.failed && m.side && m.s12 && m.s12.per !== null ? m.s12 : null;
  const gridName = INDEX.grids[x.grid]?.name ?? x.grid.toUpperCase();
  // session 14000 (a cold read: "LZ_NORTH" is jargon on a first screen): the region in words where the index names it
  // ("North load zone (LZ_NORTH)"), its code alone where it does not; the source line keeps the code
  // the CAISO and SPP hubs, which the index does not name, in the words their codes spell (TH_SP15_GEN-APND: the SP15
  // trading hub; SPPNORTH_HUB: the North hub); a code that matches neither stays a code
  const hubName = (id: string) => { const c = id.match(/^TH_([A-Z0-9]+)_GEN-APND$/); if (c) return `${c[1]} trading hub`; const s = id.match(/^SPP(NORTH|SOUTH)_HUB$/); return s ? `${s[1][0]}${s[1].slice(1).toLowerCase()} hub` : undefined; };
  const regionName = INDEX.grids[x.grid]?.regions.find((r) => r.id === x.region)?.name ?? hubName(x.region);
  const placeWords = `${regionName ? `the ${regionName} (${x.region})` : x.region} in ${gridName}`;
  const full = hrefOf(x);   // the full page for the same load
  const built = todayPacific();
  // the approved findings near today only: the browser picks the day among them (yesterday, today and tomorrow, as built)
  const near = approvedFindings().filter((f) => f.date <= nextDay(built)).slice(0, 3);
  const doneToDate = approvedFindings().filter((f) => f.date <= built).length;
  const report = showcaseFor(true)[0] ?? null;
  const cells: [string, string, string, string][] = [
    ["tables", "Tables with public rows", c ? c.tables.toLocaleString("en-US") : "not read", "Tables on the site's live catalogue with rows their publishers allow to be shown, each with its source and license; a table held for a license or not yet settled is not counted (the catalogue on Data and methods)."],
    ["rows", "Rows", c ? c.rows.toLocaleString("en-US") : "not read", "Rows in those tables, as last counted."],
    ["publishers", "Publishers", c ? c.publishers.toLocaleString("en-US") : "not read", "Outside publishers whose own reports the counted tables are read from: grid operators, federal agencies and regulators. The ERW's own derived tables and news outlets are not counted (the source registry on Terms)."],
    ["refresh", "Last updated", c?.newest ? `${c.newest.slice(0, 10)} ${c.newest.slice(11, 16)} UTC` : "not read", "The latest time a table on the site was loaded."],
  ];
  const fallback = m && m.ys.length ? (
    <section className="flex flex-col gap-3" aria-labelledby="start-grid-chart" data-start-finding="grid">
      <h2 id="start-grid-chart" className={H2}>{gridName}&apos;s price by year, USD per MWh</h2>
      <YearBars id="start-year-cost" unit="USD/MWh" bars={m.ys.map((r) => ({ year: r.y, value: r.flat, months: r.months, partial: !r.complete }))}
        partialSays={Object.fromEntries(m.ys.filter((r) => !r.complete).map((r) => [r.y, r.y === m.ys.at(-1)?.y ? `${r.y}, to date` : `${r.y}, ${r.months} of 12 months`]))}
        title={`Cost by year, USD per MWh, ${x.region}, ${m.market}`} label={`Cost of power by year at ${m.place}, ${m.market}, USD per MWh`}
        source={m.side ? <>Source: {gridName}&apos;s own {m.market} prices at {x.region}, {m.side.tables.join(" and ")}; computed by the ERW. <Link href={DC_METHOD}>Method note</Link>.</> : null} />
    </section>
  ) : <p className="m-0 text-sm" data-start-finding="none">No finding is approved for today, and the grid&apos;s prices were not read just now.</p>;

  return (
    <Brand>
      <div data-start="1" className="flex flex-col gap-7">
        <header className="flex flex-col gap-3 border-b border-rule pb-5">
          <h1 className="m-0 font-serif text-[32px] font-semibold text-ink sm:text-[38px]">Energy Research Warehouse</h1>
          <p className="m-0 max-w-[620px] text-base leading-normal" data-start-sentence="1">{ERW_SENTENCE}</p>
          <div className="mt-2">
            <WarehouseCounts status={DOCS.warehouse_status} site={c ? { tables: c.tables, rows: c.rows } : null}
              more={<Link href="/data#coverage">Every table and source</Link>} />
          </div>
        </header>

        <div className="flex flex-wrap items-start gap-x-12 gap-y-10">
          {/* the box: every input on the left, the answer on the right (the brand's tool anatomy) */}
          <form action="/start" method="get" className="m-0 box-border flex max-w-[320px] flex-[1_1_280px] flex-col gap-4 bg-paper p-6" data-start-box="1" aria-labelledby="start-box">
            <h2 id="start-box" className="m-0 font-serif text-xl font-semibold">Start here: price a datacenter&apos;s power</h2>
            <label className="flex flex-col gap-1.5 text-[13px] font-semibold">Grid
              <select name="grid" defaultValue={x.grid} className="box-border min-h-[44px] w-full rounded-sm border border-muted bg-surface px-2.5 text-[15px] font-normal text-ink">
                {Object.entries(INDEX.grids).map(([id, g]) => <option key={id} value={id}>{g.name}</option>)}
              </select>
            </label>
            <label className="flex flex-col gap-1.5 text-[13px] font-semibold">Size, MW
              <input name="mw" type="number" inputMode="decimal" min={0.1} max={10000} step="any" defaultValue={x.mw}
                className="box-border min-h-[44px] w-full rounded-sm border border-muted bg-surface px-2.5 font-mono text-[15px] font-normal text-ink" />
            </label>
            <button type="submit" className="min-h-[44px] cursor-pointer rounded-sm border-0 bg-accent px-4 text-[15px] font-semibold text-white">Show</button>
            <p className="m-0 border-t border-rule pt-3.5 text-[13px] leading-normal text-muted">
              Region, how the load runs and how it buys are on the full page. <Link href={full} data-start-full="1">Open Datacenters</Link>
            </p>
          </form>

          <div className="flex min-w-0 flex-[999_1_560px] flex-col gap-10">
            <section className="flex flex-col gap-4 border-b border-rule pb-7" aria-label="The answer" data-start-answer={s12 ? "1" : "0"}>
              {s12 && m ? (
                <HeadlineFigure value={two(s12.per!)} stat="l12_per" unit="USD per MWh" label={`Wholesale energy only, last twelve months, ${placeWords}`}
                  secondary={[
                    { value: <span data-stat="l12_cost">{usdShort(s12.cost * x.mw)}</span>, unit: "USD", label: "For the twelve months" },
                    { value: <span data-stat="gpu_hour">{gpuHour(s12.per!, DEFAULTS.gpu, DEFAULTS.pue).toFixed(4)}</span>, unit: "USD", label: "Per GPU-hour, power alone" },
                  ]}
                  sentence={<span data-summary="1">{loadWords(x)} at {placeWords}, buying {m.market}, {m.l12Span ?? "the last twelve months"}. Wholesale energy only, before delivery and fees.</span>}
                  source={m.side ? <>Source: {gridName}&apos;s own {m.market} prices at {x.region}, {m.side.tables.join(" and ")}; computed by the ERW as the Datacenters page computes them, at {DEFAULTS.gpu} kW per GPU, <span data-rated-max="1">{RATED_MAX_WORDS}</span>, and an overhead ratio of {DEFAULTS.pue}. <Link href={DC_METHOD}>Method note</Link>.</> : null} />
              ) : (
                <p className="m-0 text-base" data-summary="1">
                  {M.ok ? (m?.failed ? `The price files could not be read, so no figure is shown: ${m.failed}` : `No price is held for ${x.region} in ${gridName} for the last twelve months.`) : `The prices were not read just now, so no figure is shown: ${M.reason}`}
                </p>
              )}
            </section>

            <StartFinding approved={near} built={built} fallback={fallback} />

            <section className="flex flex-col gap-2.5" aria-labelledby="start-tools" data-start-tools="1">
              <h2 id="start-tools" className={H2}>Five tools on one warehouse</h2>
              <div className="overflow-x-auto">
                <table className="w-full min-w-[640px] border-collapse text-sm">
                  <thead>
                    <tr className="border-b border-ink text-xs text-muted">
                      <th scope="col" className="py-2 pr-3 text-left font-medium">Tool</th>
                      <th scope="col" className="px-3 py-2 text-right font-medium">A figure from it</th>
                      <th scope="col" className="py-2 pl-3 text-left font-medium">What the figure is</th>
                    </tr>
                  </thead>
                  <tbody>
                    <Row id="grid" href="/grid" title="The grid" line="What each US grid burns, trades and emits, hour by hour"
                      figure={lastDemand ? <Num check={`series|${DEMAND}|${lastDemand.entity}|${lastDemand.variable}|${lastDemand.ts_utc}`} raw={lastDemand.value}>{Math.round(lastDemand.value).toLocaleString("en-US")} MW</Num> : "not read"}
                      what={lastDemand ? `Demand in the Lower 48, hour starting ${lastDemand.ts_utc.slice(0, 10)} ${lastDemand.ts_utc.slice(11, 16)} UTC (EIA, Form EIA-930)` : "Demand in the Lower 48: not read just now"} />
                    <Row id="datacenters" href="/cost-of-power" title="Datacenters" line="What a large load pays for power, grid by grid"
                      figure={s12 ? `${two(s12.per!)} USD per MWh` : "not held"}
                      what={`${loadWords(x)} at ${x.region}, the last twelve months (the answer above)`} />
                    <Row id="ask" href="/ask" title="Ask" line="A question in plain words, answered from the tables it names"
                      figure={`${STARTERS.length} questions`} what="Ready to start with, on US power and gas" />
                    <Row id="research" href="/research" title="Research" line="One finding a day, with its chart and its data"
                      figure={`${doneToDate} ${doneToDate === 1 ? "finding" : "findings"}`} what="Approved and shown so far, one a day, each with its table and publisher" />
                    <Row id="thesis" href="/thesis" title="Thesis Builder" line="A market report on one energy niche, every claim cited"
                      figure={report ? `${report.sources} sources` : "none yet"} what={report ? `Cited in the finished report on ${report.niche.toLowerCase()}, written in ${report.minutes} minutes` : "No finished report is shown yet"} />
                  </tbody>
                </table>
              </div>
            </section>

            <div className="flex flex-col">
              <Fold label="Try this" value="three steps for each">
                {/* session 14100 (ruling B1): the Thesis door's steps follow the reviewer's showcase (lib/start.ts doorsFor) */}
                {doorsFor(showcaseFor(true).length).map((d) => <Steps key={d.id} d={d} />)}
              </Fold>
              {/* session 13030 (look B): the words the "i" tips held, word for word, at the foot behind a Fold */}
              <Fold label="How these are counted">
                <dl className="max-w-[68ch] text-sm" data-start-counts="1">
                  {cells.map(([k, label, value, tip]) => (
                    <div key={k} className="mb-2">
                      <dt className="font-medium">{label}: <span className="tabular-nums" data-start-count={k}>{value}</span></dt>
                      <dd>{tip}</dd>
                    </div>
                  ))}
                </dl>
              </Fold>
              <p className="mt-4 max-w-[68ch] text-xs text-muted" data-start-limits="1">{REVIEW_LIMITS}</p>
            </div>
          </div>
        </div>
      </div>
    </Brand>
  );
}

function nextDay(d: string): string {
  const t = new Date(`${d}T12:00:00Z`);
  t.setUTCDate(t.getUTCDate() + 1);
  return t.toISOString().slice(0, 10);
}

/** session 14000: one row of the tools table, as the mockup draws it: the tool's name (its link) and line, one figure, what it is */
function Row({ id, href, title, line, figure, what }: { id: string; href: string; title: string; line: string; figure: ReactNode; what: string }) {
  return (
    <tr className="border-b border-rule" data-start-tool={id}>
      <th scope="row" className="py-3 pr-3 text-left font-normal"><Link href={href} className="font-semibold">{title}</Link><br /><span className="text-muted">{line}</span></th>
      <td className="whitespace-nowrap px-3 py-3 text-right font-mono" data-start-tool-figure={id}>{figure}</td>
      <td className="py-3 pl-3 text-muted">{what}</td>
    </tr>
  );
}
