import type { Metadata } from "next";
import Link from "next/link";
import { Fragment } from "react";
import { Brand } from "@/components/Brand";
import { SiteLink } from "@/components/SiteLink";
import { SupplyCountry } from "@/components/supply/Country";
import { Band, Trend } from "@/components/supply/SupplyCharts";
import { TableDownloads } from "@/components/tool/TableDownloads";
import { DecisionsBlock } from "@/components/tool/DecisionsBlock";
import { SUPPLY_DECISIONS } from "@/lib/decisions";
import fileJson from "@/data/supply.json";
import coalHeatJson from "@/data/supply_coal_heat.json";
import { HEADLINE, PLACEHOLDER, coalHeatWords, type CoalHeat, burnWeekWords, joinWords, choiceOf, dateWords, easternNow, fmt, holdRows, latestTitle, nextRelease, onHoliday, hrefOf, pct, reading, releaseWords, rowsOf, shortDate, signed, surprises, toggled, unitTitle, withPlaceWords, withUnitWords, burnPair, type BurnPair, type Choice, type Group, type Row, type SupplyFile } from "@/lib/supply";
import { licenseGridTitle, licenseHeldGrids } from "@/lib/license";
import { GRID_CHOICES, gridHref } from "@/lib/gridtool";
import { untilLive } from "@/lib/release";  // session 30064: the keep-away tag ends when this page opens

// Session 134: Supply and trade, for a trader in oil, gas and power. One question: is the market tighter or looser than
// last week, last year and normal for the season. Every number stands against those three, and the week's change against
// the five-year average change, with the surprise marked. Every figure is in the site's own file (data/supply.json,
// written by warehouse/derived/supply_page.py from tables in the warehouse). No method stands on the page face: it is in
// docs/methods/supply_and_trade.md. The whole state is in the address.
export const metadata: Metadata = untilLive("/supply", { title: "Supply and trade", robots: { index: false, follow: false } });

// session 7541: a grid held for a license on the day has its day-ahead cleared row drawn "license needed", made so
// here, on the server, so no held figure is in what the browser receives (lib/supply.ts, holdRows)
// (and, row 12 of the read, the states written in full in each place, as the price board names the same terminals)
const file = holdRows(withPlaceWords(withUnitWords(fileJson as unknown as SupplyFile)), licenseHeldGrids(), licenseGridTitle);
// session 7541: the grids of the fuel burned for power, each with the Grid page's Mix (generation by every source) and
// Network (what it takes from and sends to each neighbour, the last twelve months) views
const BURN_GRIDS = GRID_CHOICES.filter((g) => g.slug !== "us48");
const burnLabel = (slug: string) => BURN_GRIDS.find((g) => g.slug === slug)?.label ?? slug;
/** The change of source a mean over the common weeks crosses (California's), in the words of the rows above; null when none. */
const pairJoin = (ab: { a: string; b: string }, p: BurnPair) => [ab.a, ab.b].map((g) => { const r = file.rows.find((x) => x.id === `burn-${g}-${p.fuel}`); return r ? joinWords(r, p.from) : null; }).find((w) => w) ?? null;
const LAST_YEAR = "The value 52 weeks before for a weekly series (364 days, the same weekday, or the nearest within 3 days), as EIA's storage report sets a week beside the same week a year before; the same month a year before for a monthly series. The price board's Year takes the newest value at least 365 days before, so for a weekly series its base can be a week older: the date of each base is on hover in both";
const LAST_52 = "The last 52 values held: 52 weeks for a weekly series, 52 months (over four years) for a monthly one. A week or month not held is left out and the line closes over it, so a line can span more than 52 steps; each point's date is on hover";
// session 10222 (the supply audit, finding 3): what the five-year average is, and where it is not the season
const FIVE_YEARS = "The mean of the values 52, 104, 156, 208 and 260 weeks before (for a monthly series, the same month of the five years before), with their lowest and highest on hover; given only when all five are held. It stands for normal at this point of the year only for a series with a season and no trend. For production, which has grown, and for positioning, it measures the five years' trend, not the season; and where a series changed its level within the five years (New York's and SPP's oil burned for power fell to near zero from 2023), it stands for a level the series no longer has. Read the year before beside it";
const STORAGE_REGIONS = "East, Midwest, Mountain, Pacific and South Central are the five storage regions of EIA's Weekly Natural Gas Storage Report, each a group of states. They are not the electricity regions of the section \"The whole country\" below, which are EIA's groups of balancing authorities: the Midwest there has other borders";
const METHOD = "/data/methods/supply_and_trade";
// chain 1010 (AST-10): the one heat content of the coal rows beside what Texas's and PJM's coal held, each figure from a
// file (lib/supply.ts, coalHeatWords); the page's rule of no method on its face gives way to the owner's sentence here
const COAL_HEAT = coalHeatJson as unknown as CoalHeat;
const COAL_HEAT_WORDS = coalHeatWords(file, COAL_HEAT);
// session 333: the tables the file is built from, as its sources name them in brackets ("CFTC, ... (cftc_cot_positions)")
const TABLES = [...new Set((file.sources as string[]).flatMap((s) => [...s.matchAll(/\(([a-z0-9]+(?:_[a-z0-9]+)+)\)/g)].map((m) => m[1])))];
const NH = ({ why, words = "not held yet" }: { why: string; words?: string }) => <span className="cursor-help whitespace-nowrap border-b border-dotted border-muted text-[11px] italic text-muted" title={why} data-missing="1">{words}</span>;

/** A difference the page writes as zero carries no reading. */
const moved = (diff: number, row: Row) => /[1-9]/.test(signed(diff, row.unit, row.last!.v));

function Tag({ r }: { r: "tighter" | "looser" | null }) {
  if (!r) return null;
  return <span className={`ml-1 border px-1 text-[10px] ${r === "tighter" ? "border-up text-up" : "border-down text-down"}`}>{r}</span>;
}

/** One comparison: the difference with its sign, the percent where the series cannot be negative, and the reading. */
function Against({ row, diff, percent, from, what, note }: { row: Row; diff: number | null | undefined; percent?: number | null; from?: { t: string; v: number }; what: string; note?: string | null }) {
  if (diff === null || diff === undefined) return <NH why={`The value this is measured against is not held (${what}).`} />;
  // session 10222 (the supply audit, finding 1): a comparison across California's change of source says so on hover
  const tail = note ? `. ${note}` : "";
  return (
    <span className="whitespace-nowrap" title={`${from ? `against ${fmt(from.v, row.unit)} ${row.unit}, ${what}${from.t ? ` (${dateWords(from.t, row.freq)})` : ""}` : what}${tail}`}>
      {signed(diff, row.unit, row.last!.v)}
      {percent !== null && percent !== undefined ? <span className="ml-1 text-[10px] text-muted">{pct(percent)}</span> : null}
      <Tag r={moved(diff, row) ? reading(row.sense, diff) : null} />
    </span>
  );
}

function Surprise({ row }: { row: Row }) {
  const c = row.change;
  if (!c) return <NH why="The value one step before the latest is not held." />;
  if (c.surprise === null || c.avg5 === null) return <NH why="The same change is not held for each of the five years before." />;
  const join = joinWords(row, null);
  const title = `this ${row.freq === "M" ? "month" : "week"}'s change ${signed(c.v, row.unit, row.last!.v)} ${row.unit}; the five-year average change of the same ${row.freq === "M" ? "month" : "week"} ${signed(c.avg5, row.unit, row.last!.v)}; the five years' changes ran from ${signed(c.lo!, row.unit, row.last!.v)} to ${signed(c.hi!, row.unit, row.last!.v)}${join ? `. ${join}` : ""}`;
  return (
    <span className={`whitespace-nowrap ${c.outside ? "border border-accent bg-paper px-1 font-semibold" : ""}`} title={title} data-surprise={c.outside ? row.id : undefined}>
      {signed(c.surprise, row.unit, row.last!.v)}{c.outside ? <span className="ml-1 text-[10px] font-normal text-accent">outside range</span> : null}
    </span>
  );
}

function Table({ group, c, ab = null }: { group: Group; c: Choice; ab?: { a: string; b: string; rows: BurnPair[] } | null }) {
  const rows = rowsOf(file, group.id);
  const pos = group.id === "position";
  return (
    <section id={group.id} className="mb-7 scroll-mt-4" data-group={group.id}>
      {/* session 10222 (the supply audit, finding 5): the storage regions are not the electricity regions of "The whole country" */}
      <h2 className="mb-1 border-b border-accent pb-0.5 font-serif text-lg text-accent" title={group.id === "gasstor" ? STORAGE_REGIONS : undefined}>{group.title}</h2>
      {group.id === "burn" ? (
        <p className="mb-1 text-xs" data-grid-links="1">
          <span title="The Grid page's Mix view: each grid's generation by every source (gas, coal, nuclear, wind, solar, hydro, batteries), hour by hour and month by month, from the same EIA-930 hours as the rows below. Its Network view: what the grid takes from and sends to each neighbour, the last twelve months.">Each grid&apos;s generation by every source, and what it takes from and sends to each neighbour, on the Grid page:</span>{" "}
          {BURN_GRIDS.map((g, i) => (
            // chain 305 (session 7602, browser read row 179): the "; " stands outside the unbreakable span, so the line can break
            // between two grids; inside it, there was no space between spans and at 390 px the line ran to 899 px
            <Fragment key={g.slug}>{i ? "; " : ""}<span className="whitespace-nowrap">{g.label} <SiteLink href={gridHref(g.slug, "mix")} data-grid-mix={g.slug}>mix</SiteLink>, <SiteLink href={gridHref(g.slug, "network")} data-grid-network={g.slug}>neighbours</SiteLink></span></Fragment>
          ))}
        </p>
      ) : null}
      <div className="overflow-x-auto">
        <table className="w-full min-w-[1080px] border-collapse text-sm tabular-nums">
          <thead>
            <tr className="border-b border-rule text-[10px] uppercase tracking-wide text-muted">
              <th className="py-1 pl-2 text-left font-normal">Series</th>
              <th className="pr-3 text-right font-normal">Latest</th>
              <th className="pr-3 text-right font-normal">Its date</th>
              <th className="pr-3 text-right font-normal" title="The latest less the value one step before: a week for a weekly series, a month for a monthly one">On the period before</th>
              <th className="pr-3 text-right font-normal" title={LAST_YEAR} data-head="year">On last year</th>
              <th className="pr-3 text-right font-normal" title={FIVE_YEARS} data-head="avg5">Five-year average</th>
              <th className="pr-3 text-right font-normal">Against the average</th>
              <th className="pr-3 text-right font-normal" title="The period's change less the five-year average change of the same period">Change against the five-year average change</th>
              <th className="pr-3 text-right font-normal" title={LAST_52} data-head="last52">Last 52</th>
              {pos ? <><th className="pr-3 text-right font-normal">Long</th><th className="pr-3 text-right font-normal">Short</th><th className="pr-2 text-right font-normal">In its three-year range</th></> : null}
            </tr>
          </thead>
          <tbody>
            {rows.map((r) => {
              const name = (
                <th scope="row" className="whitespace-nowrap py-1 pl-2 pr-3 text-left font-normal">
                  {r.status === "ok"
                    ? <Link href={`${hrefOf(c, { s: r.id })}#chart`} scroll className="text-ink underline decoration-rule underline-offset-2 hover:text-accent" title={`${r.source !== undefined ? `Source: ${file.sources[r.source]}. ` : ""}Open its seasonal chart.`} data-open={r.id}>{r.label}</Link>
                    : <span className="text-muted">{r.label}</span>}
                  <span className="ml-1.5 text-[11px] text-muted">{r.at}</span>
                </th>
              );
              if (r.status !== "ok") {
                return <tr key={r.id} className="border-b border-rule/70" data-row={r.id} data-status={r.status}>{name}<td colSpan={pos ? 11 : 8} className="py-1 pr-2 text-left"><NH why={r.note ?? ""} words={PLACEHOLDER[r.status]} /></td></tr>;
              }
              const last = r.last!;
              return (
                <tr key={r.id} className={`border-b border-rule/70 ${c.s === r.id ? "bg-paper" : ""}`} data-row={r.id}>
                  {name}
                  <td className="whitespace-nowrap py-1 pr-3 text-right font-semibold"><span data-n={`${r.id}|last`} title={latestTitle(r)} data-latest-title={latestTitle(r) ? r.id : undefined}>{fmt(last.v, r.unit)}</span><span className="ml-1 cursor-help text-[10px] font-normal text-muted" title={unitTitle(r.unit)} data-unit={r.unit}>{r.unit}</span></td>
                  <td className="whitespace-nowrap py-1 pr-3 text-right text-[11px] text-muted" title={burnWeekWords(file, r) ?? (r.freq === "M" ? "a monthly series" : "a weekly series: the date its week ends")} data-week-behind={burnWeekWords(file, r) ? r.id : undefined}>{dateWords(last.t, r.freq)}</td>
                  <td className="py-1 pr-3 text-right text-xs"><Against row={r} diff={r.prev?.ch} from={r.prev ?? undefined} what={r.freq === "M" ? "the month before" : "the week before"} /></td>
                  <td className="py-1 pr-3 text-right text-xs"><Against row={r} diff={r.year?.ch} percent={r.year?.pct} from={r.year ?? undefined} what="a year before" note={joinWords(r, r.year?.t)} /></td>
                  <td className="py-1 pr-3 text-right text-xs">{r.avg5 ? <span title={`the five years before ran from ${fmt(r.avg5.lo, r.unit, last.v)} to ${fmt(r.avg5.hi, r.unit, last.v)} ${r.unit} at this point of the year${joinWords(r, null) ? `. ${joinWords(r, null)}` : ""}`} data-n={`${r.id}|avg5`}>{fmt(r.avg5.v, r.unit, last.v)}</span> : <NH why="One of the five years before does not hold this point of the year." />}</td>
                  <td className={`py-1 pr-3 text-right text-xs ${r.avg5?.outside ? "font-semibold" : ""}`}>{r.avg5 ? <Against row={r} diff={r.avg5.ch} percent={r.avg5.pct} what={`the five-year average${r.avg5.outside ? "; the latest is outside the five years' range" : ""}`} note={joinWords(r, null)} /> : <NH why="One of the five years before does not hold this point of the year." />}</td>
                  <td className="py-1 pr-3 text-right text-xs"><Surprise row={r} /></td>
                  <td className="py-0.5 pr-3 text-right"><Trend row={r} /></td>
                  {pos ? <>
                    <td className="py-1 pr-3 text-right text-xs">{r.long !== undefined ? fmt(r.long, "contracts") : ""}</td>
                    <td className="py-1 pr-3 text-right text-xs">{r.short !== undefined ? fmt(r.short, "contracts") : ""}</td>
                    <td className="whitespace-nowrap py-1 pr-2 text-right text-xs">{r.three_year?.pos !== null && r.three_year?.pos !== undefined
                      ? <span title={`between ${fmt(r.three_year.lo, "contracts")} and ${fmt(r.three_year.hi, "contracts")} contracts over the last ${r.three_year.n} weeks; open interest ${fmt(r.open_interest ?? 0, "contracts")}, net position ${r.net_share_pct ?? ""}% of it`}>{Math.round(r.three_year.pos * 100)}% of the way up</span> : null}</td>
                  </> : null}
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
      {group.id === "burn" && COAL_HEAT_WORDS ? (
        <p className="mt-2 max-w-[68ch] text-xs" data-coal-heat="1">
          {COAL_HEAT_WORDS} What each grid&apos;s coal held is the heat over the tons its power plants burned for electricity in {COAL_HEAT.year}, from EIA&apos;s <a href={COAL_HEAT.source_url}>Form EIA-923</a>.
        </p>
      ) : null}
      {/* two grids side by side over the weeks both hold (decided by chain 795 on 29 November 2026, ranked entry 103) */}
      {group.id === "burn" ? (
        <div id="ab" className="mt-3 border border-rule bg-paper px-3 py-2 text-sm" data-burn-ab={ab ? `${ab.a}|${ab.b}` : "none"}>
          <form method="get" action="/supply#ab" className="mb-2 flex flex-wrap items-end gap-2" title="Two grids' fuel burned for power set side by side over the weeks both hold. The table above sets each grid's own newest week in one column, and two grids' newest weeks can differ">
            {c.groups.length ? <input type="hidden" name="g" value={c.groups.join(",")} /> : null}
            {c.s ? <input type="hidden" name="s" value={c.s} /> : null}
            {(["a", "b"] as const).map((k) => (
              <label key={k} className="block">
                <span className="font-semibold">Grid {k.toUpperCase()}</span>{" "}
                <select name={`burn${k}`} defaultValue={ab ? ab[k] : ""} className="border border-rule bg-white px-2 py-1">
                  <option value="">Choose</option>
                  {BURN_GRIDS.map((g) => <option key={g.slug} value={g.slug}>{g.label}</option>)}
                </select>
              </label>
            ))}
            <button type="submit" className="border border-rule bg-white px-2 py-1">Side by side</button>
          </form>
          {/* session 8401 (browser row 366): the table scrolls inside its own frame, as the burn table above does; without
              one its six cells a row, each figure on one line, made the page 490 px wide on a 390 px phone. The frame's
              fade is on the box's own colour (app/tokens.css, [data-burn-ab]) */}
          {ab ? (ab.rows.length ? (
            <div className="overflow-x-auto">
            <table className="border-collapse text-sm tabular-nums">
              <thead><tr className="text-[10px] uppercase tracking-wide text-muted">
                <th className="py-1 pr-3 text-left font-normal">Fuel</th>
                <th className="pr-3 text-right font-normal" title="The newest week both grids hold">Common week</th>
                <th className="pr-3 text-right font-normal">{burnLabel(ab.a)}</th><th className="pr-3 text-right font-normal">{burnLabel(ab.b)}</th>
                <th className="pr-3 text-right font-normal">A less B</th>
                <th className="pr-3 text-right font-normal" title="The means over every week both grids hold, in the rows' last 52 weeks">Means over the common weeks</th>
              </tr></thead>
              <tbody>
                {ab.rows.map((p) => (
                  <tr key={p.fuel} className="border-t border-rule" data-burn-ab-row={p.fuel}>
                    <td className="py-1 pr-3"><span title={`Fuel burned for power, ${p.unit}, derived from EIA-930's hourly generation at stated heat rates, as the rows above, which set each grid's own newest week in one column.`}>{p.fuel.replace("-", " ")}</span></td>
                    <td className="pr-3 text-right">{dateWords(p.week)}</td>
                    <td className="pr-3 text-right" data-burn-ab-a={p.fuel}>{fmt(p.a, p.unit)}</td>
                    <td className="pr-3 text-right" data-burn-ab-b={p.fuel}>{fmt(p.b, p.unit)}</td>
                    <td className="pr-3 text-right">{signed(p.a - p.b, p.unit, p.a)}</td>
                    <td className="pr-3 text-right" title={`over ${p.weeks} weeks, from the week ending ${dateWords(p.from)}${pairJoin(ab, p) ? `. ${pairJoin(ab, p)}` : ""}`}>{fmt(p.meanA, p.unit)} and {fmt(p.meanB, p.unit)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            </div>
          ) : <p>The two grids hold no common week of any fuel.</p>) : null}
        </div>
      ) : null}
      {group.id === "burn" ? <span data-burn-ab-end="1"></span> : null}
    </section>
  );
}

export default async function Supply({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const c = choiceOf(await searchParams, file);
  const q = await searchParams;
  // two grids' burn rows over the weeks both hold (chain 795). `burna` and `burnb`, not `a` and `b`: the section "The
  // whole country" below reads `b` as its second region
  const one = (v: string | string[] | undefined) => (Array.isArray(v) ? v[0] : v);
  const slugs: string[] = BURN_GRIDS.map((g) => g.slug), ga = one(q.burna), gb = one(q.burnb);
  const ab = ga && gb && ga !== gb && slugs.includes(ga) && slugs.includes(gb) ? { a: ga, b: gb, rows: burnPair(file, ga, gb) } : null;
  const shown = file.groups.filter((g) => !c.groups.length || c.groups.includes(g.id));
  const open = c.s ? file.rows.find((r) => r.id === c.s) ?? null : null;
  const head = HEADLINE.map((id) => file.rows.find((r) => r.id === id && r.status === "ok")).filter((r): r is Row => !!r);
  const sur = surprises(file).slice(0, 8);
  const eastern = easternNow(new Date());      // the page is rendered when it is asked for: the next releases are as of now
  const bands = shown.filter((g) => g.band).flatMap((g) => rowsOf(file, g.id).filter((r) => r.status === "ok" && r.season && !/salt/.test(r.at) && r.id !== "eia-wcsstus1"));
  return (
    <Brand>
    <div className="border border-rule bg-white px-3 py-4 text-ink sm:px-5" data-supply="1">
      <header className="mb-3 flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1 border-b border-rule pb-2">
        <h1 className="font-serif text-3xl text-accent">Supply and trade</h1>
        <p className="text-xs text-muted"><SiteLink href={METHOD}>Method, sources and gaps</SiteLink>{" | "}<span title={`The page's file was built at ${file.built}.`}>built {dateWords(file.built)}</span></p>
      </header>

      <section className="mb-5" aria-label="Tighter or looser" data-headline="1">
        <h2 className="mb-1 text-xs uppercase tracking-wide text-muted">Tighter or looser than last week, last year and normal for the season</h2>
        <div className="grid gap-px border border-rule bg-rule sm:grid-cols-2 xl:grid-cols-5">
          {head.map((r) => (
            <Link key={r.id} href={`${hrefOf(c, { s: r.id })}#chart`} className="block bg-white px-2 py-1.5 text-ink no-underline hover:bg-paper" title={`${r.label}, ${r.at}. Open its seasonal chart.`}>
              <span className="block text-[10px] uppercase tracking-wide text-muted">{r.label}, {r.at}</span>
              <span className="block font-serif text-xl tabular-nums"><span data-n={`head|${r.id}`}>{fmt(r.last!.v, r.unit)}</span><span className="ml-1 font-sans text-[10px] text-muted"><span title={unitTitle(r.unit)} data-unit={r.unit}>{r.unit}</span>, {shortDate(r.last!.t)}</span></span>
              {([["Week", r.prev?.ch, null], ["Year", r.year?.ch, r.year?.pct], ["Normal", r.avg5?.ch, r.avg5?.pct]] as const).map(([k, d, p]) => (
                <span key={k} className="block text-[11px] tabular-nums">
                  <span className="inline-block w-12 text-muted">{k}</span>
                  {d === null || d === undefined ? <NH why="The value this is measured against is not held." /> : <>{signed(d, r.unit, r.last!.v)}{p !== null && p !== undefined ? <span className="ml-1 text-muted">{pct(p)}</span> : null}<Tag r={moved(d, r) ? reading(r.sense, d) : null} /></>}
                </span>
              ))}
            </Link>
          ))}
        </div>
      </section>

      <div className="mb-5 grid gap-4 lg:grid-cols-[minmax(0,2fr)_minmax(0,1fr)]">
        <section aria-label="Surprises" className="min-w-0" data-surprises="1">
          <h2 className="mb-1 text-xs uppercase tracking-wide text-muted">Changes outside the five years&apos; range, in the newest reports</h2>
          {sur.length ? (
            <ul className="grid grid-cols-1 gap-x-6 text-xs tabular-nums sm:grid-cols-2">
              {sur.map((r) => (
                <li key={r.id} className="flex min-w-0 justify-between gap-2 border-b border-rule/60 py-0.5">
                  <Link href={`${hrefOf(c, { s: r.id })}#chart`} className="min-w-0 truncate text-ink underline decoration-rule underline-offset-2" title={`${r.label}, ${r.at}, ${dateWords(r.last!.t, r.freq)}`}>{r.label}, {r.at}</Link>
                  <span className="whitespace-nowrap" title={`changed ${signed(r.change!.v, r.unit, r.last!.v)} ${r.unit}; the five-year average change is ${signed(r.change!.avg5!, r.unit, r.last!.v)}`}>
                    <strong>{signed(r.change!.surprise!, r.unit, r.last!.v)}</strong> <span className="text-muted">{r.unit}</span>
                  </span>
                </li>
              ))}
            </ul>
          ) : <NH why="No series' newest change stands outside its five years' changes." words="none this week" />}
        </section>
        <section aria-label="Release calendar" className="min-w-0" data-calendar="1">
          <h2 className="mb-1 text-xs uppercase tracking-wide text-muted">Next releases</h2>
          <ul className="text-xs">
            {file.calendar.reports.map((r) => { const n = nextRelease(r, eastern); const off = onHoliday(n);
              return (
                <li key={r.id} className="flex justify-between gap-2 border-b border-rule/60 py-0.5" title={`${r.publisher}, ${r.name}: ${r.rule}; ${r.covers}. ${n.moved ? `This one is ${n.moved}. ` : ""}${off ? `That day is ${off}: ${r.publisher} can move the release, and its own schedule names the day. ` : ""}Read from ${r.read}.`}>
                  <span>{r.publisher} {r.name}</span>
                  <span className="whitespace-nowrap tabular-nums" data-release={r.id}>{releaseWords(n.next)}{n.moved ? <span className="ml-1 text-accent">moved</span> : null}{off ? <span className="ml-1 text-accent">a holiday, may move</span> : null}</span>
                </li>
              ); })}
          </ul>
        </section>
      </div>

      <div className="mb-5 flex flex-wrap items-center gap-1 border-y border-rule py-2 text-[11px]" role="group" aria-label="Select" data-controls="1">
        <span className="mr-1 text-muted">Select</span>
        <Link href={hrefOf(c, { groups: [] })} scroll={false} style={{ color: c.groups.length ? "var(--color-ink)" : "var(--color-surface)" }} className={`border px-1.5 py-px no-underline ${c.groups.length ? "border-rule bg-white hover:border-accent" : "border-accent bg-accent"}`}>Everything</Link>
        {file.groups.map((g) => { const on = c.groups.includes(g.id);
          return <Link key={g.id} href={hrefOf(c, { groups: toggled(c.groups, g.id) })} scroll={false} data-chip={g.id} style={{ color: on ? "var(--color-surface)" : "var(--color-ink)" }} className={`border px-1.5 py-px no-underline ${on ? "border-accent bg-accent" : "border-rule bg-white hover:border-accent"}`}>{g.title.replace(/, (weekly|monthly).*$/, "")}</Link>; })}
      </div>

      {open ? (
        <section id="chart" className="mb-6 scroll-mt-4 border border-rule bg-paper p-3" data-open-chart={open.id}>
          <div className="mb-1 flex flex-wrap items-baseline justify-between gap-2">
            <h2 className="font-serif text-lg text-accent">{open.label}, {open.at}: this year against the five years before</h2>
            <Link href={hrefOf(c, { s: null })} scroll={false} className="border border-rule bg-white px-1.5 py-0.5 text-[11px] text-ink no-underline hover:border-accent">Close</Link>
          </div>
          <Band row={open} height={360} />
        </section>
      ) : null}

      {bands.length ? (
        <section className="mb-7" aria-label="Seasonal bands" data-bands="1">
          <h2 className="mb-2 border-b border-accent pb-0.5 font-serif text-lg text-accent">Storage and stocks through the year, against the five years before</h2>
          <div className="grid gap-4 lg:grid-cols-2 2xl:grid-cols-3">
            {bands.map((r) => <div key={r.id} className="min-w-0"><h3 className="mb-1 text-sm font-semibold">{r.label}, {r.at}</h3><Band row={r} height={250} /></div>)}
          </div>
        </section>
      ) : null}

      {shown.map((g) => <Table key={g.id} group={g} c={c} ab={g.id === "burn" ? ab : null} />)}
      {/* session 8430 (chain 503): EIA's thirteen regions, from the data machine's files of the whole country; it stands
          between its own marks, reads its own choices of the address (region, b, year) and carries this page's (g, s) */}
      <SupplyCountry searchParams={searchParams} keep={{ g: c.groups.join(","), s: c.s ?? "" }} />
      {/* session 333: the tables to download, as CSV with a Python and a Stata reader (session 328's shared line) */}
      <DecisionsBlock id="7018-supply" title="Decisions on this page (each with its default and its source on hover)" items={SUPPLY_DECISIONS} />
      <TableDownloads tables={TABLES} />
    </div>
    </Brand>
  );
}
