import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Cite } from "@/components/Cite";
// chain 800, session 13090 (the laptop's audit row LA38): the Clean tab's grey notes, word for word, in Folds under their
// tables and chart (look B: no visible grey paragraph); the lead in ink, its Method link kept
import { Fold } from "@/components/look";
import { LineChart, type Line } from "@/components/LineChart";
import { NoData } from "@/components/NoData";
import { Num } from "@/components/Num";
import { Section } from "@/components/Section";
import { daysAgo, series, type SeriesRow } from "@/lib/data";
import { shown, utc } from "@/lib/format";
import { attempt } from "@/lib/supabase";
import { TIER_LABEL, TIER_TITLE } from "@/lib/tiers";
import { CaisoBreakNote } from "@/components/CaisoBreakNote";  // session 73
import { CaisoDemandRate } from "@/components/grid/CaisoDemandRate";  // chain 1010 (LIB-15)
import { CAISO_JOIN, caisoJoinDay, caisoRebuiltWords } from "@/lib/caisoJoin";  // chain 800, hostile read G6

/** Chain 800, hostile read G6, Samuel's word of 4 December 2026: the first whole month of California's intensity of
 *  generation from the join (its own month is not written, warehouse/derived/caiso_join.py), from the one constant. */
const joinFirstMonth = (() => { const d = new Date(CAISO_JOIN); const n = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 1)); return n.toISOString().slice(0, 7); })();

// Session 32 (Part B): carbon intensity per ISO, two blocks only: the latest hour per ISO, ranked, and the last 24
// hours as one chart. Every number is a value of carbon_intensity_hourly (derived from EIA's CO2 estimates,
// eia930_all_emissions, over EIA-930 generation and demand); the page computes nothing.
// Session 34: one more block, the monthly intensity since 2018-07 per ISO (carbon_intensity_monthly). Since session 34
// the denominators are the workbooks' own Demand and Net generation, so every table reaches back to 2018.
// Session 237: this file was app/emissions/page.tsx. /emissions redirects to the Clean view of the Grid tool (/grid,
// next.config.ts), which draws these three blocks as they were, the grid in view marked in the ranking.
import { lastDayFigures, type Fig } from "@/lib/gridKeys";  // session 1151
import { carbonLeftOut, carbonLeftOutMonths, monthRuns, CARBON_HYDRO_GAP } from "@/lib/carbonLeftOut";  // session 118

const T = "carbon_intensity_hourly";
const TM = "carbon_intensity_monthly"; // session 34
const METHOD = "/data/methods/emissions";
// session 118: EIA's CO2 estimates often run more than three days behind the clock. With a three-day window the two
// "now" sections said "no row in the last 3 days" while the table held hours four days old; the page looks back a week
const LOOK_BACK_DAYS = 7;
const ISOS = [
  { entity: "eia930:CISO", label: "CAISO", color: "var(--color-fuel-solar)" },
  { entity: "eia930:ERCO", label: "ERCOT", color: "accent" },
  { entity: "eia930:ISNE", label: "ISO-NE", color: "var(--color-fuel-gas)" },
  { entity: "eia930:MISO", label: "MISO", color: "var(--color-fuel-hydro)" },
  { entity: "eia930:NYIS", label: "NYISO", color: "var(--color-fuel-storage)" },
  { entity: "eia930:PJM", label: "PJM", color: "ink" },
  { entity: "eia930:SWPP", label: "SPP", color: "var(--color-fuel-coal)" },
];

function Tier() {
  return (
    <Link href="/data/standard" title={TIER_TITLE.derived} className="ml-1 border border-rule px-1 text-xs text-muted no-underline">
      {TIER_LABEL.derived}
    </Link>
  );
}

const N = (r?: SeriesRow) =>
  r ? <Num check={`series|${T}|${r.entity}|${r.variable}|${r.ts_utc}`} raw={r.value}>{shown(r.value)}</Num> : <span className="text-muted">not held</span>;

/** Session 13090: a note, word for word, in a Fold under its table or chart (it stood as a grey paragraph). */
function Note({ label, mark, children }: { label: string; mark: string; children: React.ReactNode }) {
  return <div className="mt-2 max-w-3xl" data-clean-note={mark}><Fold label={label}><p className="m-0 text-sm">{children}</p></Fold></div>;
}

function Monthly({ rows }: { rows: SeriesRow[] }) {
  // session 118: a month computed on an impossible hour, and California's months without hydro, are not shown
  // (lib/carbonLeftOut.ts): the table behind this page holds them until its next build (Samuel's ruling of 30 November 2026)
  const of = (e: string) => rows.filter((r) => r.entity === e && r.variable === "intensity_generation" && !carbonLeftOut(r.entity, r.variable, r.ts_utc)).sort((a, b) => a.ts_utc.localeCompare(b.ts_utc));
  const out = carbonLeftOutMonths("intensity_generation");
  const lines: Line[] = ISOS.map((i) => ({ label: i.label, color: i.color, points: of(i.entity).map((r) => ({ t: new Date(r.ts_utc).getTime() / 1000, v: r.value })) }));
  return (
    <>
      <LineChart lines={lines} unit="kg CO2/MWh" height={280} x="month" ariaLabel="Carbon intensity of generation per ISO, monthly since 2018" />  {/* session 416: x="month", so the axis reads 2018-07 to 2026-09, not 08-01 to 09-01 */}
      <div className="mt-2 flex flex-wrap gap-x-4 gap-y-1 text-sm tabular-nums">
        {ISOS.map((i) => {
          const first = of(i.entity)[0];
          const last = of(i.entity).at(-1);
          return last && first ? (
            <span key={i.entity}>
              {i.label}: <Num check={`series|${TM}|${first.entity}|${first.variable}|${first.ts_utc}`} raw={first.value}>{shown(first.value)}</Num>{" "}
              <span className="text-xs text-muted">({first.ts_utc.slice(0, 7)})</span> to{" "}
              <Num check={`series|${TM}|${last.entity}|${last.variable}|${last.ts_utc}`} raw={last.value}>{shown(last.value)}</Num>{" "}
              <span className="text-xs text-muted">({last.ts_utc.slice(0, 7)})</span>
            </span>
          ) : null;
        })}
      </div>
      <Note label="About this chart" mark="monthly">
        Intensity of generation, kg CO2/MWh: each month&apos;s CO2 over its net generation, for UTC months whose every day is
        complete; a month with a missing day is left out, so a line can have gaps. The first and the latest complete month
        per ISO are given in figures.
      </Note>
      {out.length ? (
        <p className="mt-2 max-w-3xl border-l-2 border-accent bg-paper px-3 py-1.5 text-xs" data-carbon-left-out={out.length}>
          <strong>Left out of this chart: {out.length} months the table still holds.</strong>{" "}
          {ISOS.filter((i) => out.some((m) => m.entity === i.entity)).map((i, k, a) => (
            <span key={i.entity}>
              {i.label}: {monthRuns(out.filter((m) => m.entity === i.entity).map((m) => m.month))}
              {k < a.length - 1 ? "; " : ". "}
            </span>
          ))}
          California&apos;s months from October 2019 to July 2020 are computed on a file with no hydro in it ({CARBON_HYDRO_GAP.hours.toLocaleString("en-US")} hours
          in a row, so the intensity reads high); the others hold an hour of net generation that did not happen, and
          a month&apos;s CO2 over such an hour is not that month&apos;s intensity. Nothing is corrected or filled: the months are not drawn. <Link href="/data/faults">Known data faults</Link>;{" "}
          <Link href="/data/methods/impossible_hours">the rule</Link>.
        </p>
      ) : null}
    </>
  );
}

// Session 1151 (chain 077): a figure of "The last 24 hours" with its one-line source as the hover tip
function F({ f }: { f: Fig }) {
  return <span title={f.tip} className="cursor-help border-b border-dotted border-muted"><Num check={f.check} raw={f.raw}>{shown(f.raw)}</Num></span>;
}

export async function EmissionsParts({ focus = null, grid }: { focus?: string | null; /** session 1151: the Grid tool's grid in view, which names the keyed panel under the chart */ grid?: string }) {
  const [got, monthly] = await Promise.all([
    attempt(() => series(T, { since: daysAgo(LOOK_BACK_DAYS) })),
    attempt(() => series(TM, { variable: "intensity_generation" })),
  ]);
  const rows = got.ok ? got.data : [];
  const of = (e: string, v: string) => rows.filter((r) => r.entity === e && r.variable === v).sort((a, b) => a.ts_utc.localeCompare(b.ts_utc));
  const latest = ISOS.map((i) => {
    const g = of(i.entity, "intensity_generation").at(-1);
    const d = g ? of(i.entity, "intensity_demand").find((r) => r.ts_utc === g.ts_utc) : undefined;
    return { ...i, g, d };
  })
    .filter((x) => x.g)
    .sort((a, b) => a.g!.value - b.g!.value);
  const newest = rows.length ? Math.max(...rows.map((r) => new Date(r.ts_utc).getTime())) : 0;
  const lines: Line[] = ISOS.map((i) => ({
    label: i.label,
    color: i.color,
    points: of(i.entity, "intensity_generation")
      .filter((r) => new Date(r.ts_utc).getTime() > newest - 24 * 3_600_000)
      .map((r) => ({ t: new Date(r.ts_utc).getTime() / 1000, v: r.value })),
  }));
  return (
    <>
      <CaisoBreakNote />
      <p className="mb-5 max-w-3xl text-sm text-ink">
        How much CO2 each ISO&apos;s power carries, from EIA&apos;s hourly CO2 estimates for EIA-930. <Link href={METHOD}>Method</Link>.
      </p>

      <Section title="Carbon intensity, each ISO's latest hour, ranked" aside={<Tier />}>
        {!got.ok ? (
          <NoData what="carbon intensity" reason={got.reason} />
        ) : latest.length === 0 ? (
          <NoData what="carbon intensity" reason={`${T} has no row in the last ${LOOK_BACK_DAYS} days`} />
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full min-w-[460px] text-sm tabular-nums">
              <thead>
                <tr className="border-b border-rule text-left text-xs text-muted">
                  <th className="py-0.5 font-normal">ISO, lowest first</th>
                  <th className="pr-2 font-normal">Latest hour (start, UTC)</th>
                  <th className="pr-2 text-right font-normal">Of generation, kg CO2/MWh</th>
                  <th className="pr-2 text-right font-normal">Of demand, kg CO2/MWh</th>
                </tr>
              </thead>
              <tbody>
                {latest.map((x, i) => (
                  <tr key={x.entity} className={`border-b border-rule ${x.entity === focus ? "bg-paper font-semibold" : ""}`} data-focus={x.entity === focus ? "1" : undefined}>
                    <td className="py-0.5 pr-2">
                      <span className="text-muted">{i + 1}.</span> {x.label}
                    </td>
                    <td className="pr-2 text-xs text-muted">{utc(x.g!.ts_utc)}</td>
                    <td className="pr-2 text-right font-semibold">{N(x.g)}</td>
                    <td className="pr-2 text-right">{N(x.d)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            {/* chain 1010 (LIB-15): beside California's rate of demand, what the ERW divides by and what EIA does (lib/caisodemandrate.ts) */}
            {latest.some((x) => x.entity === "eia930:CISO" && x.d) ? <CaisoDemandRate /> : null}
            <Note label="Of generation, of demand: how each is counted" mark="latest">
              Of generation: the CO2 EIA estimates for the power made in the ISO (each fuel&apos;s generation in the hour times one emission factor for that fuel, so which plant ran does not enter), over its net generation; from {caisoJoinDay()} California&apos;s is over CAISO&apos;s own supply, imports excluded. Of demand: the CO2 of
              the power used there, imports counted at EIA&apos;s own estimate of their CO2 and exports taken out, over its demand; the two differ by trade. Both are averages over all the power of the hour, not the CO2 an added MWh of load would cause, which can be half the average or half as much again. EIA
              publishes generation a day or more late, so the latest hour is not the current one.
            </Note>
          </div>
        )}
        {/* chain 800, hostile read G6, Samuel's word of 4 December 2026: California's generation side is over CAISO's own supply from the join (warehouse/derived/caiso_join.py) */}
        <Cite tables={[T]} note={`Derived from eia930_all_emissions (EIA's CO2 estimates) over the Demand and Net generation columns of the same EIA workbooks; California's intensity of generation from ${caisoJoinDay()} over CAISO's own supply, imports excluded`} />
      </Section>

      <Section title="The last 24 hours" aside={<Tier />}>
        {got.ok && newest ? (
          <>
            <LineChart lines={lines} unit="kg CO2/MWh" height={260} ariaLabel="Carbon intensity of generation per ISO, the last 24 hours" />
            {/* session 1151: the chart's headline figures, each a key of carbon_intensity_hourly with its source in the tip */}
            <div className="mt-3 overflow-x-auto" data-grid-panel={`grid_clean24_${grid ?? "all"}`}>
              <table className="w-full min-w-[520px] text-sm tabular-nums">
                <caption className="sr-only">Latest, lowest and highest intensity of generation per ISO in the 24 hours drawn</caption>
                <thead>
                  <tr className="border-b border-rule text-left text-xs text-muted">
                    <th className="py-0.5 font-normal">ISO</th>
                    <th className="pr-2 text-right font-normal">Latest hour, kg CO2/MWh</th>
                    <th className="pr-2 text-right font-normal">Lowest of the 24 hours</th>
                    <th className="pr-2 text-right font-normal">Highest of the 24 hours</th>
                  </tr>
                </thead>
                <tbody>
                  {lastDayFigures(rows, ISOS.map((i) => i.entity), newest).map((d) => (
                    <tr key={d.entity} className={`border-b border-rule ${d.entity === focus ? "bg-paper font-semibold" : ""}`} data-focus={d.entity === focus ? "1" : undefined}>
                      <td className="py-0.5 pr-2">{ISOS.find((i) => i.entity === d.entity)!.label}</td>
                      <td className="pr-2 text-right"><F f={d.latest} /> <span className="text-xs text-muted">{d.latest.ts.slice(11, 16)}</span></td>
                      <td className="pr-2 text-right"><F f={d.low} /> <span className="text-xs text-muted">{d.low.ts.slice(11, 16)}</span></td>
                      <td className="pr-2 text-right"><F f={d.high} /> <span className="text-xs text-muted">{d.high.ts.slice(11, 16)}</span></td>
                    </tr>
                  ))}
                </tbody>
              </table>
              <Note label="About these figures" mark="last24">The hour beside each figure is its hour start, UTC. Hover a figure for its table, entity and hour.</Note>
            </div>
          </>
        ) : (
          <NoData what="the last 24 hours" reason={got.ok ? `${T} has no row in the last ${LOOK_BACK_DAYS} days` : got.reason} />
        )}
        <Cite tables={[T]} note={newest ? `Intensity of generation, hourly, the 24 hours to ${utc(new Date(newest).toISOString())} (hour start)` : undefined} />
      </Section>

      <Section title="Monthly since 2018" aside={<Tier />}>
        {monthly.ok && monthly.data.length ? (
          <Monthly rows={monthly.data} />
        ) : (
          <NoData what="the monthly intensity" reason={monthly.ok ? `${TM} returned no rows` : monthly.reason} />
        )}
        <Cite tables={[TM]} note={`Derived from eia930_all_emissions over the Demand and Net generation columns of the same EIA workbooks, from 2018-07, when EIA's CO2 estimates start; California's intensity of generation from ${joinFirstMonth} over CAISO's own supply, imports excluded. ${caisoRebuiltWords()}`} />
      </Section>
    </>
  );
}
