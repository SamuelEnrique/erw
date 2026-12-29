// Energy Research Warehouse (ERW) site, session 237: the Now view of the Grid tool (/grid). One sentence of what the
// chosen grid is doing in the latest hours held, computed from the tables, then the numbers: demand, the mix, the
// exchange and carbon, each with its hour and its check key (scripts/check-values.mjs recomputes every one).
// Demand is the hourly snapshot's where its hour is newer than the daily table's (decided by chain 795 on 29 November 2026, ranked
// entry 24; lib/griddemand.ts); the Lower 48 and the same hour a week earlier stay on the daily table.
// All eight choices read the public EIA-930 tables (eia930_all_demand, eia930_all_generation), the carbon table built
// from them (carbon_intensity_hourly) and the network's snapshot of eia930_all_interchange (lib/network.ts); none of
// the four numbers depends on a grid operator's own table. Under them, what the grid's own page showed
// (components/grid/YourGrid.tsx) and its block of "Grid conditions" (components/grid/Conditions.tsx), as they were.
import snapJson from "@/data/grid_network.json";
import type { Snapshot } from "@/app/network/Network";
import { CaisoMixWithheld } from "@/components/CaisoMixWithheld";
import { NoData } from "@/components/NoData";
import { Num } from "@/components/Num";
import { ShareBar } from "@/components/ShareBar";
import { SiteLink as Link } from "@/components/SiteLink";
import { SourceLine, Tip, ToolSection, ToolTable } from "@/components/tool/ToolPage";
// chain 820 (look parts), applied by chain 800 (session 13041): the three figures as one HeadlineFigure, their paragraphs in a Fold
import { Fold, HeadlineFigure } from "@/components/look";
import { DEMAND_DAYS, daysAgo, series, type SeriesRow } from "@/lib/data";
import { pickDemand, type DemandRow } from "@/lib/griddemand";
import { shown } from "@/lib/format";
import { FUELS, fuelName, fuelOf, type GridData } from "@/lib/grid";
import { gridHref, zoneWords, type GridChoice } from "@/lib/gridtool";
import { holidayOf } from "@/lib/holidays";
import type { GridConfig } from "@/lib/markdown";
import { TIE_SIDE_WORDS, fetchHourly, pickSnapshot, tiesAt } from "@/lib/network";
import { completeHour } from "@/lib/networkV3";
import { attempt } from "@/lib/supabase";
// chain 800, session 13090 (the laptop's audit rows LA15, LA16, LA39): the storage group folded into Other for a reviewer,
// on the server, in the bar and in the rows; the source line's method into a Fold
import { internalRequest } from "@/lib/internalview";
import { foldRows, foldedKey, groupsFor } from "@/lib/reviewerfuels";
import { CaisoDemandRate } from "./CaisoDemandRate";  // chain 1010 (LIB-15)
import { GridYesterday } from "./Conditions";
import { GridNowParts } from "./YourGrid";

const DEMAND = "eia930_all_demand", GEN = "eia930_all_generation", CARBON = "carbon_intensity_hourly";
const H = 3_600_000;
/** The snapshot is read on each request: the hourly refresh may revise an hour, and a number shown must be the object's own. */
const FRESH = 0;
const committed = snapJson as unknown as Snapshot;
/** The EIA-930 code of each choice as "Grid conditions" names it (components/grid/Conditions.tsx BAS). */
const CONDITIONS_CODE: Record<string, string> = { ercot: "erco", caiso: "ciso", pjm: "pjm", miso: "miso", spp: "swpp", nyiso: "nyis", isone: "isne", us48: "us48" };

const hourOf = (ts: string, tz: string | null) => (tz
  ? zoneWords(new Intl.DateTimeFormat("en-US", { timeZone: tz, month: "short", day: "numeric", hour: "numeric", minute: "2-digit", timeZoneName: "short" }).format(new Date(ts)), tz)
  : `${ts.slice(0, 10)} ${ts.slice(11, 16)} UTC`);
/** Chain 800, hostile read G9, Samuel's word of 4 December 2026: the holiday an hour falls on, named after it (", Thanksgiving Day"),
 *  in the grid's own time zone; the Lower 48, drawn in UTC, is read in Eastern time and says so. Empty on any other day. */
const holidayWords = (ts: string, tz: string | null) => {
  const h = holidayOf(ts, tz ?? "America/New_York");
  return h ? `${h}${tz ? "" : " in Eastern time"}` : "";
};
const key = (t: string, r: SeriesRow) => `series|${t}|${r.entity}|${r.variable}|${r.ts_utc}`;
const N = ({ t, r }: { t: string; r: SeriesRow }) => <Num check={key(t, r)} raw={r.value}>{shown(r.value)}</Num>;
const byTime = (a: SeriesRow, b: SeriesRow) => a.ts_utc.localeCompare(b.ts_utc);

export async function NowView({ grid, cfg, data }: { grid: GridChoice; /** the grid's page config and reads (lib/grid.ts), null for the Lower 48 */ cfg: GridConfig | null; data: GridData | null }) {
  const entity = `eia930:${grid.ba}`;
  const tz = cfg?.tz ?? null;
  const [dem, gen, ci, fetched] = await Promise.all([
    // session 11000 (chain 750): DEMAND_DAYS, so the same hour a week earlier is read while the loads are days behind
    attempt(() => series(DEMAND, { entity, variable: "demand_mw", since: daysAgo(DEMAND_DAYS) })),
    attempt(() => series(GEN, { entity, since: daysAgo(34) })),
    attempt(() => series(CARBON, { entity, since: daysAgo(7) })),
    fetchHourly(FRESH),
  ]);
  // demand: the daily table's rows; the hour drawn is picked below, once the hourly snapshot is read
  const demand = dem.ok ? [...dem.data].sort(byTime) : [];
  const dTable = demand.at(-1);
  // the mix: the latest hour that holds the total, its fuels largest first
  const withheld = grid.slug === "caiso";  // session 118: EIA-930's generation for California is not drawn
  const rows = gen.ok && !withheld ? gen.data : [];
  const total = rows.filter((r) => r.variable === "net_generation_mw").sort(byTime).at(-1);
  const fuels = total ? rows.filter((r) => r.ts_utc === total.ts_utc && r.variable !== "net_generation_mw" && r.variable.startsWith("net_generation_")).sort((a, b) => b.value - a.value) : [];
  const top = fuels[0];
  // the exchange: the network's snapshot, the newest hour every reporting pair holds
  const { snap } = pickSnapshot(fetched, committed);
  const complete = completeHour(snap.hours, snap.links);
  const xHour = complete.hour ?? snap.hours[snap.hours.length - 1];
  const ties = grid.slug === "us48" ? [] : tiesAt(snap, grid.ba, xHour);
  const net = ties.reduce((a, t) => a + t.mw, 0) || 0;
  // a net import is written as one: the same sum from the other side, with its own key
  const out = net >= 0;
  const netNum = <Num check={`net|${out ? "export" : "import"}|${grid.ba}|${xHour}`} raw={out ? net : -net}>{shown(out ? net : -net)}</Num>;
  // session 266: how old the exchange's hour is, in hours before the snapshot's hourly refresh (net|lag in lib/network.ts)
  const lag = Math.round((Date.parse(snap.built) - Date.parse(xHour)) / H);
  const lagNum = <Num check={`net|lag|${xHour}|${snap.built}`} raw={lag}>{shown(lag)}</Num>;
  // decided by chain 795 on 29 November 2026 (ranked entry 24): demand is the hourly snapshot's, as the Network tab reads it, where its hour
  // is newer than the daily table's newest hour; the same hour a week earlier from the table
  const nd = grid.slug === "us48" ? undefined : snap.nodes.find((n) => n.id === grid.ba);
  const { d, fromSnap } = pickDemand(dTable as unknown as DemandRow | undefined, nd, entity) as unknown as { d: SeriesRow | undefined; fromSnap: boolean };
  const dWeek = d ? demand.find((r) => Date.parse(r.ts_utc) === Date.parse(d.ts_utc) - 7 * 24 * H) : undefined;
  // chain 800, hostile read G9, Samuel's word of 4 December 2026: a holiday on either side of the comparison is named
  const dHoliday = d ? holidayWords(d.ts_utc, tz) : "";
  const weekHoliday = dWeek ? holidayWords(dWeek.ts_utc, tz) : "";
  const DemNum = ({ r }: { r: SeriesRow }) => fromSnap && r === d ? <Num check={`netsnap|${grid.ba}|demand_mw|${r.ts_utc}`} raw={r.value}>{shown(r.value)}</Num> : <N t={DEMAND} r={r} />;
  // carbon: the latest hour EIA has estimated
  const cg = ci.ok ? ci.data.filter((r) => r.variable === "intensity_generation").sort(byTime).at(-1) : undefined;
  const cd = cg && ci.ok ? ci.data.find((r) => r.variable === "intensity_demand" && r.ts_utc === cg.ts_utc) : undefined;
  // session 13090 (LA15, LA16): a reviewer's bar and rows carry no storage group or row: its MW are in Other
  const reviewer = !(await internalRequest());
  const shownFuels = foldRows(fuels, reviewer).sort((a, b) => b.value - a.value);

  return (
    <div data-grid-view="now">

      {/* chain 820 (look parts, wiring-grid-mix.patch), applied by chain 800 (the Grid's look B, session 13041): the three
          figures as one HeadlineFigure (demand the figure, the exchange and carbon its two secondary figures), their
          paragraphs moved word for word into the Fold under it. Every figure keeps its Num and its check key (the
          part's value takes the page's own figure part since session 13041). */}
      <div className="mb-8" data-now-figures={grid.slug}>
        <HeadlineFigure label="Demand" unit={d ? "MW" : ""} value={d ? <DemNum r={d} /> : "not read"}
          sentence={d ? <span className="font-sans text-base font-normal" data-now-short={grid.slug}>{grid.slug === "us48" ? "The Lower 48 states" : grid.label} in the hour starting {hourOf(d.ts_utc, tz)}{dHoliday ? ` (${dHoliday})` : ""}.{dWeek && weekHoliday ? ` The week-earlier hour fell on ${weekHoliday}.` : ""}</span> : undefined}
          secondary={[
            // session 14000 (look B, the mockup "GridMix"): the Lower 48 has no net exchange of its own ("by grid"), so its
            // first secondary figure is the mockup's, demand in the same hour a week earlier (its Num and check key as in the fold)
            ...(grid.slug === "us48" && !ties.length && dWeek ? [{ label: "MW, the same hour a week earlier", value: <N t={DEMAND} r={dWeek} /> }] : [
            // session 1898 (lab path fault 3 of session 1885): the unit only beside a figure; the Lower 48's card read "by grid MW"
            { label: ties.length && !out ? "Net import" : "Net export", unit: ties.length ? "MW" : undefined, value: ties.length ? netNum : <span className="text-muted">{grid.slug === "us48" ? "by grid" : "not reported"}</span> },
            ]),
            { label: "Carbon intensity", unit: cg ? "kg CO2/MWh" : undefined, value: cg ? <N t={CARBON} r={cg} /> : <span className="text-muted">not read</span> },
          ]} />
        <div className="mt-4">
          <Fold label="About these figures">
            {/* session 14000 (look B, the mockup "GridMix"): the paragraph that opened the tab, word for word, first in this fold; the figures lead */}
              <p className="mb-3 mt-0 max-w-3xl text-sm" data-now-sentence={grid.slug}>
                {d ? (
                  <>
                    {/* chain 800, hostile read G7, Samuel's word of 4 December 2026: the hour is the newest the page's read holds, not
                        the latest EIA has published (a newer hour can be held elsewhere), so the words name the read it came from */}
                    In the hour starting {hourOf(d.ts_utc, tz)}{dHoliday ? ` (${dHoliday})` : ""},{" "}
                    {fromSnap ? <span data-demand-from="snapshot">the newest hour of demand in the hourly snapshot of EIA-930, as the Network tab reads it</span>
                      : <span data-demand-from="table">the newest hour of demand the daily table holds</span>}, {grid.slug === "us48" ? "the Lower 48 states" : grid.label} used <DemNum r={d} /> MW
                    {dWeek ? <>, {d.value > dWeek.value ? "more than" : d.value < dWeek.value ? "less than" : "the same as"} the <N t={DEMAND} r={dWeek} /> MW of the same hour a week earlier{weekHoliday ? <span data-week-holiday={weekHoliday}>, which fell on {weekHoliday}</span> : null}</> : null}.
                  </>
                ) : <>The latest hour of demand could not be read just now. </>}
                {top && total ? (
                  <> {fuelName(top.variable).replace(/^./, (c) => c.toUpperCase())} was its largest source: <N t={GEN} r={top} /> MW of the <N t={GEN} r={total} /> MW of net generation EIA reports in all for the hour starting {hourOf(total.ts_utc, tz)}.</>
                ) : null}
                {ties.length ? (
                  <> Over its {ties.length} reporting ties it {net > 0 ? "sent out more than it took in" : net < 0 ? "took in more than it sent out" : "sent out as much as it took in"}: a net {out ? "export" : "import"} of{" "}
                    {netNum} MW in the hour starting {hourOf(xHour, tz)}, {lagNum} hours before the latest hourly refresh of EIA-930&apos;s interchange ({`${snap.built.slice(0, 16).replace("T", " ")} UTC`}), which EIA publishes about two days late. The sum reads {TIE_SIDE_WORDS}.</>
                ) : null}
                {cg ? <> Each MWh it generated carried <N t={CARBON} r={cg} /> kg of CO2 in the hour starting {hourOf(cg.ts_utc, tz)}, the latest EIA has estimated: its CO2 estimates come days after the hour, so this hour is older than the hour of demand named first.</> : null}
              </p>
            <dl className="m-0 flex max-w-3xl flex-col gap-3 text-sm">
              <div data-now-note="demand"><dt className="font-medium">Demand</dt>
                <dd className="m-0">{d ? <>Hour starting {hourOf(d.ts_utc, tz)}.{dWeek ? <> A week earlier{weekHoliday ? ` (${weekHoliday})` : ""}: <N t={DEMAND} r={dWeek} /> MW.</> : null}</> : dem.ok ? "No hour of demand in the last nine days." : dem.reason}</dd></div>
              <div data-now-note="exchange"><dt className="font-medium">{ties.length && !out ? "Net import" : "Net export"}</dt>
                <dd className="m-0">{ties.length
                  ? <>Hour starting {hourOf(xHour, tz)}, over <Num check={`net|ties|${grid.ba}|${xHour}`} raw={ties.length}>{shown(ties.length)}</Num> ties. <Link href={gridHref(grid.slug, "gravity")}>Each neighbour</Link>.</>
                  : grid.slug === "us48" ? <>Trade between its grids cancels inside the Lower 48; its own exchange is with Canada and Mexico. <Link href={gridHref(grid.slug, "gravity")}>The exchange of each grid</Link>.</>
                    : <>No tie of {grid.label} reported in the hour starting {hourOf(xHour, tz)}, the newest hour every reporting pair holds; nothing stands in for it.</>}</dd></div>
              <div data-now-note="carbon"><dt className="font-medium">Carbon intensity</dt>
                <dd className="m-0">{cg ? <>Of generation, hour starting {hourOf(cg.ts_utc, tz)}: an average over all the power made, not what an added MWh would emit.{cd ? <> Of the power used here, imports counted at EIA&apos;s estimate: <N t={CARBON} r={cd} />.</> : null}</> : ci.ok ? "No hour in the last seven days." : ci.reason}
                  {/* chain 1010 (LIB-15): beside California's rate of demand, what the ERW divides by and what EIA does */}
                  {cg && cd && grid.slug === "caiso" ? <CaisoDemandRate className="mb-0 mt-1" /> : null}</dd></div>
            </dl>
          </Fold>
        </div>
      </div>

      {/* chain 800, hostile read G12, Samuel's word of 4 December 2026: the mix's hour is often not the hour of demand named
          above (SPP's was 17 hours older), so the heading names its own hour, from the row's timestamp. The newer hour of
          eia930_generation_latest is not read here: this view reads eia930_all_generation alone. */}
      <ToolSection title={total ? `The mix in the hour starting ${hourOf(total.ts_utc, tz)}` : "The mix in the latest hour held"} id="now-mix">
        {withheld ? <CaisoMixWithheld what="California's generation by fuel" /> : !gen.ok ? <NoData what="generation by fuel" reason={gen.reason} /> : !total || !fuels.length ? <NoData what="generation by fuel" reason={`${GEN} holds no hour for ${grid.label} in the last 34 days`} /> : (
          <>
            {/* chain 800, hostile read G14, Samuel's word of 4 December 2026: the total is EIA's net generation of the
                balancing authority (its region data) and each fuel comes from its fuel-type data, reported apart, so
                the rows need not add to the total; the page says so rather than show a sum it does not hold */}
            {/* session 14000 (a cold read: two headings, two hours, read as stale data): when the mix's hour is older than the
                demand's named above, one line says why */}
            {d && Date.parse(total.ts_utc) < Date.parse(d.ts_utc) ? (
              <p className="mb-1 max-w-3xl text-sm text-muted" data-mix-older="1">An older hour than the demand above: the mix is read from EIA&apos;s table of generation by fuel, whose newest hour comes later than the newest hour of demand.</p>
            ) : null}
            <p className="mb-2 max-w-3xl text-sm" data-mix-total-apart="1">
              {/* chain 800 (the Grid's look B, session 13041): the explanation is the hover tip, word for word */}
              Hour starting {hourOf(total.ts_utc, tz)}: <N t={GEN} r={total} /> MW of net generation, EIA&apos;s total for the hour.<Tip label="the total and the fuels" id={`mix-total-apart-${grid.slug}`}>EIA reports each fuel apart from that total, so the fuel rows below can add to a little more or less than it.</Tip> <Link href={gridHref(grid.slug, "mix")}>The mix over days, months and years</Link>.
            </p>
            {/* session 14000 (look B, the mockup "GridMix"): the five largest sources of the hour as bars, the largest in
                cardinal, each with its figure (its Num and check key, as in the rows under it); the share bar and the rows,
                fuel by fuel, fold under them. Session 30019: at a phone's width the longest bar leaves 9.5rem for its name and
                figure (every bar is of the same full length, so their proportions hold); the line ran past the screen before */}
            <ol className="m-0 mb-3 flex max-w-2xl list-none flex-col gap-2.5 border-l border-ink py-1.5 pl-0" data-now-top={grid.slug} aria-label={`${grid.label}: the five largest sources in the hour, MW`}>
              {shownFuels.slice(0, 5).map((s, i) => {
                const r = fuels.find((x) => x.variable === s.variable);
                const max = shownFuels[0].value || 1;
                return (
                  <li key={s.variable} className="flex items-center gap-2.5">
                    <span aria-hidden="true" className={`block h-[30px] shrink-0 ${i ? "bg-ink" : "bg-accent"}`} style={{ width: `max(0.5%, calc(min(70%, 100% - 9.5rem) * ${(Math.max(0, s.value) / max).toFixed(4)}))` }} />
                    <span className={`min-w-0 text-sm ${i ? "text-ink" : "font-semibold text-accent"}`}>
                      {fuelName(s.variable).replace(/^./, (c) => c.toUpperCase())} <span className="whitespace-nowrap font-mono">{r && !s.folded ? <N t={GEN} r={r} /> : shown(s.value)}</span>
                    </span>
                  </li>
                );
              })}
            </ol>
            <div className="max-w-xl"><Fold label="Every source as one bar">
            <ShareBar parts={groupsFor(FUELS, reviewer).map((f) => ({ name: f.label, value: fuels.filter((r) => foldedKey(fuelOf(r.variable), reviewer) === f.key).reduce((a, r) => a + r.value, 0), color: `var(--color-fuel-${f.key})` }))}
              unit="MW" ariaLabel={`${grid.label} generation by fuel, the latest hour`} file={`erw-${grid.slug}-mix-now`} />
            </Fold></div>
            {/* chain 800 (session 13041): one chart a panel: the bar is the figure; its rows, fuel by fuel, in a Fold under it,
                every figure with its check key as before */}
            <div className="mt-3 max-w-xl">
              <Fold label="Fuel by fuel" value={`${shownFuels.length} rows, MW`}>
                {/* session 13090 (LA16): the internal view's rows are EIA's, each with its check key; a reviewer's other row,
                    which holds the storage rows' MW, is their sum (the internal view's rows are the check) */}
                <ToolTable caption={`${grid.label} net generation by fuel, the latest hour`} minWidth={280} head={["Fuel, as EIA names it", "MW"]}
                  rows={shownFuels.map((s) => { const r = fuels.find((x) => x.variable === s.variable);
                    return { key: s.variable, cells: [fuelName(s.variable), r && !s.folded ? <N key="v" t={GEN} r={r} /> : <span key="v" data-folded="other">{shown(s.value)}</span>] }; })} />
              </Fold>
            </div>
          </>
        )}
      </ToolSection>

      {cfg && data ? <GridNowParts g={cfg} d={data} /> : null}
      <GridYesterday code={CONDITIONS_CODE[grid.slug]} />
      {/* session 13090 (LA39): the source line names its tables and "Public domain (EIA)"; how the figures are read, word
          for word, in a Fold under it */}
      <SourceLine tables={[DEMAND, GEN, CARBON, "eia930_all_interchange"]} note={<>Public domain (EIA, Form EIA-930).</>} />
      <div className="mt-2 max-w-3xl" data-now-method="1"><Fold label="How these figures are read">
        <p className="m-0 text-sm">The exchange is read from the network&apos;s hourly snapshot of the interchange table; demand is that snapshot&apos;s where its hour is newer than the daily table&apos;s, and the same hour a week earlier is the daily table&apos;s. Hours are hour starts.</p>
      </Fold></div>
    </div>
  );
}
