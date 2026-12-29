import { QUEUE_ADDRESS } from "@/lib/queueaddress";
import { AskErcotLink } from "@/components/AskErcotLink";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Cite } from "@/components/Cite";
import { InlineSpark } from "@/components/InlineSpark";
import { LineChart, type Line } from "@/components/LineChart";
import { Num, heldBy } from "@/components/Num";   // session 1898: heldBy, the news section held whole
import { LICENSE_NEEDED, licenseGridTitle, licenseHeldGrid, licenseHeldRow, licenseTitle } from "@/lib/license";   // session 9811
import { Section } from "@/components/Section";
import { ShareBar } from "@/components/ShareBar";
import { StackedArea } from "@/components/StackedArea";
import type { SeriesRow, StorageUnit } from "@/lib/data";
import { amount, count, shown } from "@/lib/format";
import { FUELS, fuelName, fuelOf, type GridData } from "@/lib/grid";
import { gridHref, zoneWords } from "@/lib/gridtool";
import { holidayOf } from "@/lib/holidays";   // chain 800, hostile read G9
import { CAISO_JOIN } from "@/lib/caisoJoin";   // chain 800, hostile read G6
import { DOCS, render, type GridConfig } from "@/lib/markdown";
import { TIER_LABEL, TIER_TITLE } from "@/lib/tiers";
import { Reliability } from "./Reliability";
import { InternalOnly } from "./InternalOnly";   // chain 800, hostile read G1; session 12213: a server wrapper
import { CaisoBreakNote } from "@/components/CaisoBreakNote";  // session 73
import { CaisoDemandRate } from "./CaisoDemandRate";  // chain 1010 (LIB-15)
import { CaisoMixWithheld } from "@/components/CaisoMixWithheld";  // session 118
import { carbonLeftOut, carbonLeftOutMonths, monthRuns } from "@/lib/carbonLeftOut";  // session 118
// chain 800, session 13090 (the laptop's audit rows LA15 to LA17, LA19, LA32, LA35 to LA37, LA43, LA44): the storage group
// folded into Other for a reviewer, on the server; each block's grey note, word for word, in a Fold under it (look B: no
// visible grey paragraph); the notes left in the open held to 68 characters a line
import { Fold } from "@/components/look";
import { Tip } from "@/components/tool/ToolPage";
import { internalRequest } from "@/lib/internalview";
import { STORAGE_WORD, foldRows, foldedKey, groupsFor } from "@/lib/reviewerfuels";

// Session 35: "Ask your grid". One template, seven pages (docs/grids/grids.json), for a student in a first energy
// course: who runs the grid, where the power comes from now, what it costs, how clean it is, what is being built,
// what is different. Each block renders only when the warehouse holds this grid's rows; otherwise it says so in one
// line and names where EIA (or the ISO) publishes it. Every number is a row of a live-set table or a sum of rows,
// each with a check key that site/scripts/check-values.mjs recomputes. The written layer is docs/grids/<slug>.md.
// Session 237: this file was app/grid/[iso]/page.tsx, the seven grid pages. The Grid tool (/grid, lib/gridtool.ts) is the one
// page now; /grid/<iso> redirects to it (next.config.ts) and its blocks are drawn by the tool's views: GridNowParts in
// Now, GridMixParts in Mix, GridCleanParts in Clean. The Ask box is the tool's Ask view (components/grid/AskView.tsx).
// Nothing a grid page showed is dropped; each block is as it was.

const H = 3_600_000;
const EIA = (g: GridConfig) => `https://www.eia.gov/electricity/gridmonitor/dashboard/electric_overview/balancing_authority/${g.entity.split(":")[1]}`;
const isoTs = (t: number) => new Date(t).toISOString().replace(/\.\d{3}Z$/, "Z");
const local = (ts: string, tz: string, withDay = true) =>
  zoneWords(new Intl.DateTimeFormat("en-US", { timeZone: tz, ...(withDay ? { month: "short", day: "numeric" } : {}), hour: "numeric", minute: "2-digit", timeZoneName: "short" }).format(new Date(ts)), tz);
const localDay = (t: number, tz: string) => new Intl.DateTimeFormat("en-CA", { timeZone: tz, year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date(t));

function Chip({ tier }: { tier: "source" | "derived" | "model_extracted" | "written" }) {
  const label = tier === "written" ? "written, cited" : TIER_LABEL[tier];
  const title = tier === "written" ? "Text written for this site, with its sources named; not data" : TIER_TITLE[tier];
  return (
    <Link href="/data/standard" title={title} className="ml-1 border border-rule px-1 text-xs text-muted no-underline">
      {label}
    </Link>
  );
}

/** The one line a block shows when the warehouse does not hold this grid's data. */
function NotYet({ what, where, href }: { what: string; where: string; href: string }) {
  return (
    <p className="border border-dashed border-rule bg-panel px-3 py-2 text-sm text-muted" role="status">
      <span className="font-semibold text-ink">Not in the warehouse yet:</span> {what}. {where}: <a href={href} className="break-all">{href}</a>.
    </p>
  );
}

/** Session 13090: a block's note, word for word, in a Fold under it (it stood as a grey paragraph). */
function Note({ label, children, mark }: { label: string; children: React.ReactNode; mark?: string }) {
  return <div className="mt-2 max-w-3xl" data-grid-note={mark ?? label}><Fold label={label}><div className="text-sm">{children}</div></Fold></div>;
}

const key = (t: string, r: SeriesRow) => `series|${t}|${r.entity}|${r.variable}|${r.ts_utc}`;
const N = ({ t, r }: { t: string; r?: SeriesRow }) => (r ? <Num check={key(t, r)} raw={r.value}>{shown(r.value)}</Num> : <span className="text-muted">none</span>);
const latestOf = (rows: SeriesRow[], v: string) => rows.filter((r) => r.variable === v).sort((a, b) => a.ts_utc.localeCompare(b.ts_utc)).at(-1);

// ------------------------------------------------------------------ 1. right now

function RightNow({ g, d }: { g: GridConfig; d: GridData }) {
  const T = "eia930_all_demand";
  const rows = d.demand.filter((r) => r.variable === "demand_mw").sort((a, b) => a.ts_utc.localeCompare(b.ts_utc));
  const last = rows.at(-1);
  if (!last) return <NotYet what={`${g.iso}'s hourly demand`} where="EIA publishes it in its Hourly Electric Grid Monitor" href={EIA(g)} />;
  const lt = Date.parse(last.ts_utc);
  const today = localDay(lt, g.tz);
  const so = rows.filter((r) => localDay(Date.parse(r.ts_utc), g.tz) === today);
  const weekAgo = rows.filter((r) => localDay(Date.parse(r.ts_utc) + 7 * 24 * H, g.tz) === today);
  const sameHour = rows.find((r) => Date.parse(r.ts_utc) === lt - 7 * 24 * H);
  const start = so[0].ts_utc, end = isoTs(lt + H);
  const peak = so.reduce((a, b) => (b.value > a.value ? b : a));
  const lines: Line[] = [
    { label: `${today} so far`, color: "accent", points: so.map((r) => ({ t: Date.parse(r.ts_utc) / 1000, v: r.value })) },
    { label: "Same day last week", color: "muted", points: weekAgo.map((r) => ({ t: (Date.parse(r.ts_utc) + 7 * 24 * H) / 1000, v: r.value })) },
  ];
  return (
    <>
      <div className="grid gap-6 lg:grid-cols-[18rem_1fr]">
        <div className="text-sm">
          {/* session 13090 (LA32): the page's one large demand figure is the headline above (the hourly snapshot's newest
              hour); the daily table's newest hour, often older, is a plain line here, under the title "Today so far" */}
          <div className="text-xs text-muted">The daily table&apos;s newest hour ({local(last.ts_utc, g.tz)})</div>
          <div className="mb-2 tabular-nums"><N t={T} r={last} /> MW</div>
          {/* chain 800, hostile read G9, Samuel's word of 4 December 2026: a holiday a week earlier is named, in the grid's own time zone */}
          <div className="text-xs text-muted">The same hour a week earlier{sameHour && holidayOf(sameHour.ts_utc, g.tz) ? `, ${holidayOf(sameHour.ts_utc, g.tz)}` : ""}</div>
          <div className="mb-2 tabular-nums">{sameHour ? <><N t={T} r={sameHour} /> MW</> : <span className="text-muted">not held</span>}</div>
          <div className="text-xs text-muted">Highest hour so far on {today} ({g.tz_label})</div>
          <div className="tabular-nums">
            <Num check={`series_max|${T}|demand_mw|${start}|${end}|${g.entity}`} raw={peak.value}>{shown(peak.value)}</Num> MW at {local(peak.ts_utc, g.tz, false)}
          </div>
        </div>
        <div className="min-w-0">
          <LineChart lines={lines} unit="MW" height={220} ariaLabel={`${g.iso} hourly demand today so far and the same day last week`} />
        </div>
      </div>
      <Note label="About this block" mark="demand">
        Demand is how much power customers use each hour. EIA publishes each grid&apos;s hourly demand an hour or so after the hour; this block draws
        the daily table, whose newest hour can be a day or more older than the hourly snapshot&apos;s above. Last week&apos;s line is moved forward seven days so the two days line up.
      </Note>
      <Cite tables={[T]} note="EIA-930 hourly demand, MW; hour starts" />
    </>
  );
}

// ------------------------------------------------------------------ 2. where the power comes from

function Power({ g, d, reviewer }: { g: GridConfig; d: GridData; reviewer: boolean }) {
  const T = "eia930_all_generation";
  // session 118: EIA-930's generation for California is the series the faults register calls changed; it is not drawn
  if (g.iso === "CAISO") return <CaisoMixWithheld />;
  const fuelRows = d.gen.filter((r) => r.variable !== "net_generation_mw" && r.variable.startsWith("net_generation_"));
  const totals = d.gen.filter((r) => r.variable === "net_generation_mw");
  if (!fuelRows.length || !totals.length) return <NotYet what={`${g.iso}'s generation by fuel`} where="EIA publishes it in its Hourly Electric Grid Monitor" href={EIA(g)} />;
  const lastT = Math.max(...totals.map((r) => Date.parse(r.ts_utc)));
  const from24 = lastT - 23 * H;
  const x: number[] = [];
  for (let t = from24; t <= lastT; t += H) x.push(t);
  const byT = new Map<string, number>();
  // session 13090 (LA15): a reviewer's layers hold no storage group: its MW are in Other
  const groupOf = (v: string) => foldedKey(fuelOf(v), reviewer);
  for (const r of fuelRows) byT.set(`${groupOf(r.variable)}|${Date.parse(r.ts_utc)}`, (byT.get(`${groupOf(r.variable)}|${Date.parse(r.ts_utc)}`) ?? 0) + r.value);
  const present = groupsFor(FUELS, reviewer).filter((f) => fuelRows.some((r) => groupOf(r.variable) === f.key && Date.parse(r.ts_utc) >= from24));
  const layers = present.map((f) => ({ key: f.key, label: f.label, color: `var(--color-fuel-${f.key})`, values: x.map((t) => byT.get(`${f.key}|${t}`) ?? null) }));
  // the last 30 complete UTC days (24 hours of net generation each) to the latest complete one
  const hours = new Map<string, number>();
  for (const r of totals) hours.set(r.ts_utc.slice(0, 10), (hours.get(r.ts_utc.slice(0, 10)) ?? 0) + 1);
  const complete = Array.from(hours.entries()).filter(([, n]) => n === 24).map(([k]) => k).sort();
  const endDay = complete.at(-1);
  const end = endDay ? Date.parse(`${endDay}T00:00:00Z`) + 24 * H : lastT + H;
  const start = end - 30 * 24 * H;
  const inWin = (r: SeriesRow) => Date.parse(r.ts_utc) >= start && Date.parse(r.ts_utc) < end;
  const vars = Array.from(new Set(fuelRows.map((r) => r.variable))).sort();
  const sums = vars.map((v) => ({ v, mwh: fuelRows.filter((r) => r.variable === v && inWin(r)).reduce((a, r) => a + r.value, 0), n: fuelRows.filter((r) => r.variable === v && inWin(r)).length }))
    .filter((s) => s.n > 0).sort((a, b) => b.mwh - a.mwh);
  const total = totals.filter(inWin).reduce((a, r) => a + r.value, 0);
  const s0 = isoTs(start), s1 = isoTs(end);
  // session 13090 (LA16): a reviewer's rows fold the storage rows into "other" (summed, so the rows add as before); the
  // internal view's rows are EIA's, each with its check key, and they are the check of the folded row
  const shownSums = foldRows(sums.map((s) => ({ variable: s.v, value: s.mwh })), reviewer).map((r) => ({ ...r, s: sums.find((x) => x.v === r.variable) }))
    .sort((a, b) => b.value - a.value);
  return (
    <>
      <p className="mb-1 text-xs text-muted">The last 24 hours EIA has published, by fuel, MW (hour starts, to {local(isoTs(lastT), g.tz)})</p>
      <StackedArea x={x} layers={layers} unit="MW" ariaLabel={`${g.iso} generation by fuel, the last 24 hours`} height={220} />
      <div className="mt-4 text-xs text-muted">
        The mix over 30 UTC days, {s0.slice(0, 10)} to {isoTs(end - 24 * H).slice(0, 10)}: <Num check={`series_sum|${T}|net_generation_mw|${s0}|${s1}|${g.entity}`} raw={total}>{amount(total)}</Num> MWh net
      </div>
      <ShareBar parts={groupsFor(FUELS, reviewer).map((f) => ({ name: f.label, value: sums.filter((s) => groupOf(s.v) === f.key).reduce((a, s) => a + s.mwh, 0), color: `var(--color-fuel-${f.key})` }))}
        unit="MWh" ariaLabel={`${g.iso} generation by fuel, 30 days`} file={`erw-${g.slug}-mix-30d`} />
      <div className="mt-2 overflow-x-auto">
        <table className="w-full min-w-[360px] text-sm tabular-nums">
          <thead><tr className="border-b border-rule text-left text-xs text-muted"><th className="py-0.5 font-normal">Fuel (as EIA names it)</th><th className="pr-2 text-right font-normal">MWh, 30 days</th><th className="pr-2 text-right font-normal">Hours held</th></tr></thead>
          <tbody>
            {shownSums.map(({ variable, value, folded, s }) => (
              <tr key={variable} className="border-b border-rule">
                <td className="py-0.5 pr-2">{fuelName(variable)}</td>
                <td className="pr-2 text-right">{s && !folded ? <Num check={`series_sum|${T}|${s.v}|${s0}|${s1}|${g.entity}`} raw={s.mwh}>{amount(s.mwh)}</Num> : <span data-folded="other">{amount(value)}</span>}</td>
                <td className="pr-2 text-right">{s && !folded ? count(s.n) : ""}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <Note label="About this block" mark="power">
        {/* chain 800, hostile read G1 (the sweep), Samuel's word of 4 December 2026: the sentence names no battery; session
            13090 (LA17): and a reviewer's names no storage, whose rows are in "other" */}
        Net generation: what the plants produce minus what they use themselves.{reviewer ? <> A reviewer&apos;s &quot;other&quot; row holds every fuel EIA reports outside the six named ones.</> : <> Storage can be negative: it takes power in when it charges.</>}
        {" "}A fuel with fewer hours than the others is one EIA did not report for every hour.
      </Note>
      <Cite tables={[T]} note="EIA-930 hourly net generation by fuel, MW; a day's hourly MW add up to its MWh" />
    </>
  );
}

// ------------------------------------------------------------------ 3. batteries

function Batteries({ g, d }: { g: GridConfig; d: GridData }) {
  const T = "storage_daily_cycle";
  const dis = d.cycle.filter((r) => r.variable === "mwh_discharged").sort((a, b) => a.ts_utc.localeCompare(b.ts_utc));
  const last = dis.at(-1);
  const at = (v: string) => (last ? d.cycle.find((r) => r.variable === v && r.ts_utc === last.ts_utc) : undefined);
  const by = (s: string[]) => d.units.filter((u) => s.includes(u.status ?? ""));
  const mw = (us: StorageUnit[]) => Math.round(us.reduce((a, u) => a + (u.capacity_mw ?? 0), 0) * 10) / 10;
  const mwh = (us: StorageUnit[]) => Math.round(us.filter((u) => u.mwh).reduce((a, u) => a + Number(u.mwh), 0) * 10) / 10;
  const op = by(["operating"]);
  return (
    <>
      {last ? (
        <div className="mb-3 text-sm">
          <div className="text-xs text-muted">
            The latest complete day, {last.ts_utc.slice(0, 10)}{g.storage_source === "caiso" ? <>: CAISO&apos;s own data<Chip tier="derived" /></> : null}
          </div>
          <div className="flex flex-wrap gap-x-6 tabular-nums">
            <span>Discharged <N t={T} r={last} /> MWh</span>
            <span>Charged <N t={T} r={at("mwh_charged")} /> MWh</span>
            {at("peak_discharge_hour") ? <span>Most discharge at <Num check={key(T, at("peak_discharge_hour")!)} raw={at("peak_discharge_hour")!.value}>{String(at("peak_discharge_hour")!.value)}</Num>:00 local</span> : null}
          </div>
          <div className="mt-1 max-w-sm">
            <InlineSpark values={dis.slice(-30).map((r) => ({ t: r.ts_utc, v: r.value }))} label={`${g.iso} battery MWh discharged per day, last 30 days`} />
          </div>
          <Cite tables={[T]} note={g.storage_source === "caiso" ? "CAISO's rows from its own 5-minute Total batteries series (caiso_battery_storage), averaged to hours, complete Pacific days" : "From EIA-930's hourly battery net generation, complete local days"} />
        </div>
      ) : (
        <NotYet what={`a daily battery cycle for ${g.iso}: EIA-930 has no battery series for this grid`} where="EIA publishes each grid's hourly generation by fuel" href={EIA(g)} />
      )}
      {d.units.length ? (
        <div className="text-sm tabular-nums">
          <div className="text-xs text-muted">Battery units in {g.iso}&apos;s footprint (EIA-860M, the unit&apos;s balancing authority)</div>
          <div className="flex flex-wrap gap-x-6">
            <span>Operating: <Num check={`storage|iso_mw|${g.iso}|operating`} raw={mw(op)}>{amount(mw(op))}</Num> MW, <Num check={`storage|iso_mwh|${g.iso}|operating`} raw={mwh(op)}>{amount(mwh(op))}</Num> MWh</span>
            <span>Under construction: <Num check={`storage|iso_mw|${g.iso}|under_construction`} raw={mw(by(["under_construction"]))}>{amount(mw(by(["under_construction"])))}</Num> MW</span>
            <span>Planned: <Num check={`storage|iso_mw|${g.iso}|planned`} raw={mw(by(["planned"]))}>{amount(mw(by(["planned"])))}</Num> MW</span>
          </div>
          <p className="mt-1 text-xs text-muted">MW is how fast a battery can deliver power; MWh is how much energy it holds. EIA-860M gives MWh for operating units, not planned ones.</p>
          <Cite tables={["storage_capacity"]} note="Sums of the battery units whose balancing authority is this grid" />
        </div>
      ) : (
        <NotYet what={`battery units mapped to ${g.iso}`} where="EIA publishes the generator inventory, EIA-860M" href="https://www.eia.gov/electricity/data/eia860m/" />
      )}
      <p className="mt-1 text-xs text-muted"><Link href="/data/methods/storage">Method</Link>.</p>
    </>
  );
}

// ------------------------------------------------------------------ 4. how clean

function Clean({ g, d, reviewer }: { g: GridConfig; d: GridData; reviewer: boolean }) {
  const T = "carbon_intensity_hourly", TM = "carbon_intensity_monthly";
  const gen = d.ci.filter((r) => r.variable === "intensity_generation").sort((a, b) => a.ts_utc.localeCompare(b.ts_utc));
  const last = gen.at(-1);
  if (!last) return <NotYet what={`${g.iso}'s carbon intensity`} where="EIA publishes hourly CO2 estimates per grid in its Grid Monitor workbooks" href={EIA(g)} />;
  const dem = d.ci.find((r) => r.variable === "intensity_demand" && r.ts_utc === last.ts_utc);
  const lt = Date.parse(last.ts_utc);
  // session 118: a month computed on an impossible hour, and California's months without hydro, are not shown
  const m = d.monthly.filter((r) => !carbonLeftOut(r.entity, r.variable, r.ts_utc)).sort((a, b) => a.ts_utc.localeCompare(b.ts_utc));
  const out = carbonLeftOutMonths("intensity_generation", g.entity);
  return (
    <>
      <div className="grid gap-6 lg:grid-cols-[18rem_1fr]">
        <div className="text-sm">
          <div className="text-xs text-muted">The latest hour EIA has estimated ({local(last.ts_utc, g.tz)})</div>
          <div className="text-3xl tabular-nums"><N t={T} r={last} /></div>
          <div className="mb-2 text-xs text-muted">kg of CO2 per MWh generated here, an average over all the power made</div>
          {/* session 30033 (row C990-18): a grid with no estimate for the hour read "none kg CO2 per MWh used here" */}
          {dem
            ? <div className="tabular-nums"><N t={T} r={dem} /> <span className="text-xs text-muted">kg CO2 per MWh used here (imports counted at EIA&apos;s estimate)</span></div>
            : <div className="text-xs text-muted" data-no-demand-intensity="1">EIA has no estimate yet for the power used here in that hour, imports counted.</div>}
          {/* chain 1010 (LIB-15): beside California's rate of demand, what the ERW divides by and what EIA does */}
          {dem && g.entity === "eia930:CISO" ? <CaisoDemandRate /> : null}
        </div>
        <div className="min-w-0">
          <LineChart lines={[{ label: "Of generation", color: "accent", points: gen.filter((r) => Date.parse(r.ts_utc) > lt - 24 * H).map((r) => ({ t: Date.parse(r.ts_utc) / 1000, v: r.value })) }]}
            unit="kg CO2/MWh" height={180} ariaLabel={`${g.iso} carbon intensity, the last 24 hours`} />
        </div>
      </div>
      {/* chain 800, hostile read G6, Samuel's word of 4 December 2026: from the join (site/lib/caisoJoin.ts) California's
          intensity of generation is EIA's CO2 over CAISO's own supply, imports excluded (warehouse/derived/caiso_join.py,
          docs/methods/eia930_caiso_break.md), so its cite names that denominator when the newest hour lies after it */}
      <Cite tables={[T]} note={g.entity === "eia930:CISO" && Date.parse(last.ts_utc) - 24 * H >= Date.parse(CAISO_JOIN)
        // session 13090 (LA19): a reviewer's line names no battery
        ? reviewer ? "EIA's hourly CO2 estimates over CAISO's own supply, imports excluded, for the power made here, and over EIA's demand for the power used here, the latest 24 hours"
          : "EIA's hourly CO2 estimates over CAISO's own supply (every source but imports, batteries net) for the power made here, and over EIA's demand for the power used here, the latest 24 hours"
        : "EIA's hourly CO2 estimates over EIA's net generation and demand, the latest 24 hours"} />
      {m.length ? (
        <div className="mt-3">
          {/* session 13090 (LA44): a p, so the 68-character measure of app/tokens.css holds it */}
          <p className="text-xs text-muted">
            Monthly since 2018: <Num check={key(TM, m[0])} raw={m[0].value}>{shown(m[0].value)}</Num> in {m[0].ts_utc.slice(0, 7)},{" "}
            <Num check={key(TM, m.at(-1)!)} raw={m.at(-1)!.value}>{shown(m.at(-1)!.value)}</Num> in {m.at(-1)!.ts_utc.slice(0, 7)} (kg CO2 per MWh generated; months with a missing day are left out)
          </p>
          <LineChart lines={[{ label: "Of generation, monthly", color: "ink", points: m.map((r) => ({ t: Date.parse(r.ts_utc) / 1000, v: r.value })) }]} x="month" unit="kg CO2/MWh" height={180} ariaLabel={`${g.iso} carbon intensity by month since 2018`} />
          {out.length ? (
            <div className="mt-2 max-w-3xl" data-carbon-left-out={out.length}><Fold label="Months left out of this line" value={String(out.length)}>
              <p className="m-0 text-sm">
              Left out of this line, though the table still holds them: {monthRuns(out.map((x) => x.month))}. Each rests on hours that did
              not happen or, in California from October 2019 to July 2020, on a file with no hydro in it:{" "}
              <Link href="/data/faults">known data faults</Link>.
              </p>
            </Fold></div>
          ) : null}
          <Cite tables={[TM]} />
        </div>
      ) : null}
      <p className="mt-1 text-xs text-muted">Carbon intensity is the CO2 released per MWh of electricity: lower is cleaner. <Link href="/data/methods/emissions">Method</Link>.</p>
    </>
  );
}

// ------------------------------------------------------------------ 5. what it costs

function Cost({ g, d }: { g: GridConfig; d: GridData }) {
  const T = "price_board_latest", TP = "price_board_peak_offpeak";
  if (!g.prices_public) return <NotYet what={`${g.iso}'s prices: ${(g.prices_note ?? "not public here").replace(/[.]$/, "")}`} where={`${g.iso} publishes them`} href={g.prices_url ?? "https://www.eia.gov/electricity/wholesale/"} />;
  // session 30027: ISO-NE's, NYISO's and MISO's prices are held and not shown; the line said they were not in the warehouse
  if (!d.prices.length && licenseHeldGrid(g.iso)) return (
    <p className="border border-dashed border-rule bg-panel px-3 py-2 text-sm text-muted" role="status" data-license-held={`${g.iso}'s hub prices`} title={g.iso === "MISO" ? undefined : licenseGridTitle(g.iso)}>
      {g.iso}&apos;s hub prices: {g.iso === "MISO" ? "paused while terms are reviewed" : LICENSE_NEEDED}.
    </p>
  );
  if (!g.hub || !d.prices.length) return <NotYet what={`${g.iso}'s hub prices`} where="EIA summarizes wholesale prices" href="https://www.eia.gov/electricity/wholesale/" />;
  const daMean = latestOf(d.prices, "da_latest_day_mean"), rtMean = latestOf(d.prices, "rt_latest_day_mean"), avg30 = latestOf(d.prices, "da_avg_30d");
  const daily = d.prices.filter((r) => r.variable === "da_daily_mean").sort((a, b) => a.ts_utc.localeCompare(b.ts_utc));
  const pk = latestOf(d.peak, "da_peak_mean");
  const off = pk ? d.peak.find((r) => r.variable === "da_offpeak_mean" && r.ts_utc === pk.ts_utc) : undefined;
  return (
    <>
      <div className="text-xs text-muted">{g.hub.label}, USD per MWh</div>
      <div className="mt-1 grid grid-cols-2 gap-px border border-rule bg-rule text-sm tabular-nums sm:grid-cols-4">
        <div className="bg-panel p-2"><div className="text-xs text-muted">Day-ahead, {daMean?.ts_utc.slice(0, 10)}</div><div className="text-xl"><N t={T} r={daMean} /></div></div>
        <div className="bg-panel p-2"><div className="text-xs text-muted">Real-time, {rtMean?.ts_utc.slice(0, 10)}</div><div className="text-xl"><N t={T} r={rtMean} /></div></div>
        <div className="bg-panel p-2"><div className="text-xs text-muted">Day-ahead peak, {pk?.ts_utc.slice(0, 10)}</div><div className="text-xl"><N t={TP} r={pk} /></div></div>
        <div className="bg-panel p-2"><div className="text-xs text-muted">Day-ahead off-peak, same day</div><div className="text-xl"><N t={TP} r={off} /></div></div>
      </div>
      <div className="mt-2 flex flex-wrap items-center gap-3 text-sm">
        <span className="text-xs text-muted">Day-ahead daily mean, 30 days (average <N t={T} r={avg30} />)</span>
        <span className="w-48"><InlineSpark values={daily.map((r) => ({ t: r.ts_utc, v: r.value }))} label={`${g.iso} day-ahead daily mean price, 30 days`} /></span>
      </div>
      <Note label="About these prices" mark="cost">
        Wholesale prices, what power plants are paid, not what a household pays. Day-ahead is the price agreed the day before; real-time is the price at
        the moment. Peak hours are the busy daytime hours of working days, as the price board&apos;s method defines them; off-peak is the rest. <Link href="/data/methods/price_board">Method</Link>.
      </Note>
      <Cite tables={[T, TP]} note="Daily means of the ISO's own hourly prices" />
    </>
  );
}

// ------------------------------------------------------------------ 6. what is being built

// session 13096 (Samuel's ruling of 4 December 2026, batteries are out of anything a reviewer reaches; found by the payload
// check's Grid rule): the queue's "storage" kind is the internal view's; the table has no total, so nothing sums without it
function Building({ g, d, reviewer = false }: { g: GridConfig; d: GridData; reviewer?: boolean }) {
  const states = Object.keys(g.states).sort();
  const dcMw = Math.round(d.dcs.reduce((a, x) => a + (x.capacity_mw ?? 0), 0) * 10) / 10;
  const dcN = d.dcs.length;
  let queue: React.ReactNode;
  if (!g.queue_table) {
    queue = <NotYet what={`${g.iso}'s interconnection queue`} where={`${g.iso} publishes it`} href={g.queue_url ?? "https://www.eia.gov/electricity/data/eia860m/"} />;
  } else if (licenseHeldRow("energy_projects", `${g.queue_table.replace(/_interconnection_queue$/, "_queue")}:x`)) {
    // session 9811: a held grid's queue positions never reach the page (lib/supabase.ts heldRowId); its cell says why
    queue = <span className="text-muted" role="status" data-license-held={`${g.iso}'s interconnection queue`} title={licenseTitle("energy_projects")}>{LICENSE_NEEDED}</span>;
  } else if (!d.queue.length) {
    // session 30026: the queue is held, so an empty read is not "not in the warehouse yet"; the address is the queue's own
    const at = QUEUE_ADDRESS[g.queue_table.split("_")[0]];
    queue = (
      <p className="border border-dashed border-rule bg-panel px-3 py-2 text-sm text-muted" role="status">
        No position of {g.iso}&apos;s interconnection queue could be read for this page.{at ? <> {g.iso} publishes the queue: <a href={at} className="break-all">{at}</a>.</> : null}
      </p>
    );
  } else {
    const techs = Array.from(new Set(d.queue.map((q) => q.tech ?? "unknown")));
    const rows = techs.map((t) => {
      const a = d.queue.filter((q) => (q.tech ?? "unknown") === t && q.status === "active");
      return { t, n: a.length, mw: Math.round(a.reduce((s, q) => s + (q.capacity_mw ?? 0), 0) * 10) / 10, done: d.queue.filter((q) => (q.tech ?? "unknown") === t && q.status === "completed").length };
    }).filter((r) => (r.n || r.done) && !(reviewer && STORAGE_WORD.test(r.t))).sort((a, b) => b.mw - a.mw);
    const k = (s: string, t: string, what: string) => `gridq|${g.queue_table}|${s}|${t}|${what}`;
    queue = (
      <>
        <div className="overflow-x-auto">
          <table className="w-full min-w-[420px] text-sm tabular-nums">
            <thead><tr className="border-b border-rule text-left text-xs text-muted"><th className="py-0.5 font-normal">Kind of project</th><th className="pr-2 text-right font-normal">Waiting (active)</th><th className="pr-2 text-right font-normal">Active MW</th><th className="pr-2 text-right font-normal">Completed</th></tr></thead>
            <tbody>
              {rows.map((r) => (
                <tr key={r.t} className="border-b border-rule">
                  <td className="py-0.5 pr-2">{r.t.replace(/_/g, " ")}</td>
                  <td className="pr-2 text-right"><Num check={k("active", r.t, "n")} raw={r.n}>{count(r.n)}</Num></td>
                  <td className="pr-2 text-right"><Num check={k("active", r.t, "mw")} raw={r.mw}>{amount(r.mw)}</Num></td>
                  <td className="pr-2 text-right"><Num check={k("completed", r.t, "n")} raw={r.done}>{count(r.done)}</Num></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <Note label="About the queue" mark="queue">
          The interconnection queue is the waiting list of projects asking to connect to the grid; many never get built. Withdrawn projects are left out.
          Kinds are the ERW&apos;s grouping of the ISO&apos;s own fuel names. <Link href="/data/methods/energy_projects">Method</Link>.
        </Note>
        <Cite tables={["energy_projects", g.queue_table]} note={`Queue positions of ${g.queue_table}, as energy_projects groups them`} />
      </>
    );
  }
  return (
    <>
      {queue}
      <div className="mt-4 text-sm">
        <div className="text-xs text-muted">Datacenter facilities mapped to {g.iso}<Chip tier="model_extracted" /></div>
        <div className="tabular-nums">
          {/* session 30054: the words read the same with a figure and with "license needed" (it said "license needed facilities; license needed MW") */}
          Facilities: <Num check={`griddc|${g.slug}|n`} raw={dcN}>{count(dcN)}</Num>. MW where a source states it: <Num check={`griddc|${g.slug}|mw`} raw={dcMw}>{amount(dcMw)}</Num>.{" "}
          {/* chain 800, hostile read G13, Samuel's word of 4 December 2026: /datacenters is closed to a reviewer, for whom the link would be plain text pointing at nothing */}
          <InternalOnly><Link href="/datacenters" className="underline">All datacenters</Link>.</InternalOnly>
        </div>
        <Note label="How facilities are counted" mark="datacenters">
          A facility from {g.iso}&apos;s interconnection queue, or whose utility is one of {g.iso}&apos;s, is counted here; any other is counted by its
          state, for the states wholly or mostly inside {g.iso} ({states.map((s) => g.states[s]).join(", ")}), so one there may be served by a
          neighboring grid. Many rows come from news stories read by a model: check each against its source.{" "}
          <Link href="/data/methods/datacenter_facilities">Method</Link>.
        </Note>
        <Cite tables={["datacenter_facilities"]} />
      </div>
    </>
  );
}

// ------------------------------------------------------------------ 7. in the news

function News({ g, d }: { g: GridConfig; d: GridData }) {
  const n = d.news.length;
  const key = `gridnews|${g.slug}|${d.newsSince}|n`;
  // session 1898 (lab path fault 4 of session 1885): while the stories are held for a license the section says only
  // that; it read "license needed scored stories since ..." and then "No story in the last 14 days matched", a search
  // of the held table that found nothing
  const held = heldBy(key);
  if (held) {
    return (
      <>
        {/* session 13090 (LA37): one short line; the rest of the words, as they were, its hover tip */}
        <p className="max-w-3xl text-sm text-ink" data-license-held={held.table} title={held.title}>
          The scored stories are held for a license (license needed).<Tip label="the held stories" id={`news-held-${g.slug}`}>The outlets&apos; terms ask for permission and none is recorded yet, so this section shows neither their count nor their headlines.</Tip>
        </p>
        <Cite tables={["news_index"]} />
      </>
    );
  }
  return (
    <>
      <div className="mb-2 text-sm">
        <Num check={key} raw={n}>{count(n)}</Num> scored stories since {d.newsSince.slice(0, 10)} whose headline names{" "}
        {g.names.join(" or ")}{Object.keys(g.states).length ? ` or whose region is ${Object.values(g.states).join(", ")}` : ""}.
      </div>
      {n ? (
        <ul className="space-y-1 text-sm">
          {d.news.slice(0, 12).map((r) => (
            <li key={r.event_id}>
              <a href={r.source_url}>{r.extra?.headline || "(no headline)"}</a>{" "}
              <span className="text-xs text-muted">{r.source}, {r.event_date.slice(0, 10)}; significance {r.extra?.significance ?? ""}</span>
            </li>
          ))}
        </ul>
      ) : (
        // chain 800, hostile read G13, Samuel's word of 4 December 2026: /digest is closed to a reviewer, so its pointer is not drawn for one
        <p className="text-sm text-muted">No story in the last 14 days matched.<InternalOnly> <Link href="/digest">The Energy Digest</Link> has every day&apos;s news.</InternalOnly></p>
      )}
      <Note label="About these stories" mark="news">Headlines and scores are written by a model reading each story; the link goes to the outlet.</Note>
      <Cite tables={["news_index"]} />
    </>
  );
}

// ------------------------------------------------------------------ the page

function Written({ md, slug }: { md: string; slug: string }) {
  return <div className="prose-erw max-w-3xl text-sm" dangerouslySetInnerHTML={{ __html: render(md, `docs/grids/${slug}.md`) }} />;
}

/** Session 237: a grid page's blocks that the Now view draws under its sentence and numbers, in the page's own order. */
export async function GridNowParts({ g, d }: { g: GridConfig; d: GridData }) {
  const reviewer = !(await internalRequest());   // session 13096: the queue's storage kind
  const md = DOCS.grids[g.slug] ?? "";
  const parts = md.split(/\n(?=## )/).slice(1); // the five sections
  const first = parts[0] ?? "", rest = parts.slice(1).join("\n");
  return (
    <div data-grid-parts="now">
      {g.slug === "ercot" ? <AskErcotLink context={{ view: "/grid/ercot", title: "Your grid: ERCOT", settings: { grid: "ERCOT" } }} /> : null}
      {g.iso === "CAISO" ? <CaisoBreakNote kind="carbon" /> : null}
      {/* session 13090 (LA35): the lead listed the headings below it; word for word in a Fold */}
      <div className="mb-4"><Note label={`About ${g.iso}'s blocks`} mark="lead">
        Who runs this grid, where its power comes from, what it costs, how clean it is, what is being built and what makes it different. Numbers come
        from the warehouse&apos;s tables, each with its source; the text is written for this page and cites its sources. Times are {g.tz_label} unless marked UTC.
        {" "}How it trades power with its neighbors: <Link href={gridHref(g.slug, "gravity")}>the exchange</Link> and <Link href={gridHref(g.slug, "network")}>the grid network</Link>.
      </Note></div>

      {/* session 13090 (LA32): "Right now" stood over the daily table's newest hour, older than the headline's: "Today so far" */}
      <Section title="Today so far: demand" aside={<Chip tier="source" />}><RightNow g={g} d={d} /></Section>
      <Section title="Who runs this grid" aside={<Chip tier="written" />}>
        <Written md={first.replace(/^## [^\n]*\n/, "")} slug={g.slug} />
      </Section>
      {/* chain 800, hostile read G1, Samuel's word of 4 December 2026: batteries are out of the review, so a reviewer's
          browser is not drawn this section; session 12213: nor is it in the page's payload (components/grid/InternalOnly.tsx) */}
      <InternalOnly><Section title="Batteries" aside={<><Chip tier="derived" /></>}><Batteries g={g} d={d} /></Section></InternalOnly>
      <Section title="What it costs" aside={<Chip tier="derived" />}>
        <Cost g={g} d={d} />
        {/* session 37: the cost-of-power model (PJM's prices are internal, so it has no PJM row) */}
        <p className="mt-2 max-w-3xl text-sm">
          {g.slug === "pjm" ? "PJM's prices are internal, so the " : "What a large load pays for energy here, load-weighted by month and by hour of day: the "}
          <Link href="/cost-of-power">cost of power</Link>{g.slug === "pjm" ? " model has no PJM row." : "."}
        </p>
      </Section>
      {/* session 58: California reliability v1, CAISO only */}
      {g.slug === "caiso" ? <Section id="reliability" title="Reliability" aside={<Chip tier="derived" />}><Reliability /></Section> : null}
      <Section title="What is being built" aside={<Chip tier="derived" />}><Building g={g} d={d} reviewer={reviewer} /></Section>
      <Section title="In the news" aside={<Chip tier="model_extracted" />}><News g={g} d={d} /></Section>

      <Section title={`About ${g.iso}`} aside={<Chip tier="written" />}>
        <Written md={rest} slug={g.slug} />
      </Section>
      {Object.keys(d.errors).length ? (
        <p className="text-xs text-muted">Reads that failed: {Object.entries(d.errors).map(([k, v]) => `${k}: ${v}`).join("; ")}</p>
      ) : null}
    </div>
  );
}

/** Session 237: a grid page's "Where the power comes from", drawn by the Mix view. */
export async function GridMixParts({ g, d }: { g: GridConfig; d: GridData }) {
  const reviewer = !(await internalRequest());   // session 13090 (LA15 to LA17)
  return <Section title="Where the power comes from" aside={<Chip tier="source" />}><Power g={g} d={d} reviewer={reviewer} /></Section>;
}

/** Session 237: a grid page's "How clean", drawn by the Clean view. */
export async function GridCleanParts({ g, d }: { g: GridConfig; d: GridData }) {
  const reviewer = !(await internalRequest());   // session 13090 (LA19)
  return (
    <>
      {g.iso === "CAISO" ? <CaisoBreakNote kind="carbon" /> : null}
      <Section title="How clean" aside={<Chip tier="derived" />}><Clean g={g} d={d} reviewer={reviewer} /></Section>
    </>
  );
}
