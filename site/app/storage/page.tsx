import type { Metadata } from "next";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { InlineBars, InlineSpark } from "@/components/InlineSpark";
import { LineChart, type Line } from "@/components/LineChart";
import { NoData } from "@/components/NoData";
import { Num } from "@/components/Num";
import { Brand } from "@/components/Brand";
import { Tabs } from "@/components/tool/Tabs";
import { ChartFrame, HeadlineNumber, HeadlineRow, SourceLine, ToolHeader, ToolPage, ToolSection } from "@/components/tool/ToolPage";
import { TableDownloads } from "@/components/tool/TableDownloads";
import { DecisionsBlock } from "@/components/tool/DecisionsBlock";
import { STORAGE_DECISIONS } from "@/lib/decisions";
import { daysAgo, series, storageUnits, type SeriesRow, type StorageUnit } from "@/lib/data";
import { amount, count, day, shown } from "@/lib/format";
import { BUILT_NOT_RUNNING, BUILT_NOT_RUNNING_TITLE, DISCHARGED_TITLE, inventory, notHeld, unknownChargingWords, type UnknownCharging } from "@/lib/storagefleet"; // session 7542: the read of 16 November 2026
import unknownChargingJson from "@/data/storage_unknown_charging.json"; // chain 1010 (AST-11)
import { attempt } from "@/lib/supabase";
import { one, tabOf } from "@/lib/tabs";
import { TIER_LABEL, TIER_TITLE } from "@/lib/tiers";
import { BuildoutView } from "./buildout/view";
import { OwnersView } from "./owners/view";

// Session 31 (Part B3): battery storage. The fleet from storage_capacity (EIA-860M battery units, derived), the daily
// cycle from storage_daily_cycle (derived), and the hourly charge and discharge from eia930_all_storage (EIA-930,
// source). Sums of storage_capacity's rows are the only arithmetic on the page, each checked by check-values.mjs.
// Session 34: CAISO reports no battery series to EIA-930; its row of the daily cycle and its line in the charts come from
// CAISO's own data (caiso_battery_storage, Today's Outlook), labeled as CAISO's with their own tier chip and citation.
// Session 67: the page is live under the release gate, so it wears the shared tool header, type and source line
// (components/tool/ToolPage.tsx), and its most important number (the operating fleet) and chart (the last 24 hours,
// the daily cycle as it happened) come first. No data change and no new section: every number and check key is as it was.
export const metadata: Metadata = { title: "Storage" };
export const revalidate = 3600;

const METHOD = "/data/methods/storage";
const BAS = [
  { code: "us48", entity: "eia930:US48", label: "US Lower 48", tz: "Eastern", color: "ink" },
  { code: "erco", entity: "eia930:ERCO", label: "ERCOT", tz: "Central", color: "accent" },
  { code: "isne", entity: "eia930:ISNE", label: "ISO-NE", tz: "Eastern", color: "var(--color-fuel-gas)" },
  { code: "miso", entity: "eia930:MISO", label: "MISO", tz: "EST", color: "var(--color-fuel-hydro)" },
  { code: "swpp", entity: "eia930:SWPP", label: "SPP", tz: "Central", color: "var(--color-fuel-coal)" },
];
// session 34: CAISO's own data, not EIA-930's
const CAISO = { code: "ciso", entity: "caiso:ISO", label: "CAISO", tz: "Pacific", color: "var(--color-fuel-solar)" };
const ISOS = ["CAISO", "ERCOT", "ISO-NE", "MISO", "NYISO", "PJM", "SPP"];
// Session 10212 (docs/reviews/storage-model-audit-2026-11-26.md, finding 1): EIA-930's Lower 48 battery series adds the
// authorities that report a battery series, so it leaves out CAISO, NYISO and PJM, a third of the operating fleet's MW;
// over the 30 days to 4 November 2026 CAISO's own output alone was 88 percent of it. The row and the line keep EIA's name.
const LOWER48_WORDS = "The Lower 48 row is EIA-930's national total, which leaves out CAISO, NYISO and PJM: their batteries report no series to EIA-930, so it is not the whole country's battery output, and CAISO's own row in this table is not in it.";
const LOWER48_LINE = "US Lower 48 (EIA-930, without CAISO, NYISO and PJM)";
// Session 10212 (docs/reviews/storage-model-audit-2026-11-26.md, finding 2): the daily cycle's EIA-930 rows are written
// only for a local day that ended at least 48 hours before the area's newest hour (warehouse/derived/storage_daily_cycle.py,
// SETTLE_HOURS, session 7050), so the newest complete days are held back; CAISO's rows have no such wait. The hourly
// charts draw those newest hours as EIA first posted them.
const SETTLE_WORDS = "The EIA-930 rows show a day only once it ended at least 48 hours before EIA's newest hour, because EIA posts its newest hours early and fills them in later: the newest one or two complete days wait. CAISO's row has no such wait, so its day can be newer.";
const NEWEST_WORDS = " These are EIA's newest hours, which it may still revise; the daily cycle below waits 48 hours for them.";
// Session 10212 (docs/reviews/storage-model-audit-2026-11-26.md, finding 3): ISO-NE's and SPP's EIA-930 battery series
// never go below zero (in the year to 4 November 2026: 0 of 8,832 and of 6,528 hours; SPP's are zero in 2,949), so their
// lines carry no charging; docs/methods/eia930_all_storage.md says so, the page did not.
const NO_CHARGE_WORDS = " ISO-NE's and SPP's lines never go below zero: they report no charging to EIA-930, so a zero hour there is not an idle battery.";
// Session 10212 (docs/reviews/storage-model-audit-2026-11-26.md, finding 6): what two of the fleet's cells hold. Operating
// is EIA-860M's operating sheet, statuses OP, SB, OS and OA (September 2026: 22 units, 508.0 MW on standby or out of
// service); Retired is eia860m_retired_generators, the inventory's year and the year before (8 units, 338.5 MW, against
// 50 units and 524.3 MW in EIA's full list of August 2026).
const FLEET_STATUS_WORDS = "Operating is EIA's operating inventory, which also counts units on standby and units out of service (EIA's codes SB, OS and OA). Retired holds only the units retired in the inventory's year and the year before, not every battery ever retired.";
const BUILD = ["under_construction", "planned"];
// chain 1010 (AST-11): the charging the Lower 48 row lacks, from the site's own file of EIA's column (lib/storagefleet.ts)
const UNKNOWN_CHARGING = unknownChargingWords(unknownChargingJson as unknown as UnknownCharging);

function Tier({ tier }: { tier: "derived" | "source" }) {
  return (
    <span title={TIER_TITLE[tier]} className="ml-1 rounded border border-rule px-1 align-middle font-sans text-[10px] uppercase tracking-wide text-muted">
      {TIER_LABEL[tier]}
    </span>
  );
}

const mw = (units: StorageUnit[]) => units.reduce((a, u) => a + (u.capacity_mw ?? 0), 0);
const mwText = amount; // session 30057: whole from 100 MW up (lib/format.ts)

/** A sum of storage_capacity MW, with the check key check-values.mjs recomputes. */
function MW({ units, check }: { units: StorageUnit[]; check: string }) {
  const v = Math.round(mw(units) * 10) / 10;
  return <Num check={`storage|${check}`} raw={v}>{mwText(v)}</Num>;
}

const hasMwh = (u: StorageUnit) => u.mwh !== null && u.mwh !== "";

/** Session 34: a sum of storage_capacity's energy capacity (MWh), where EIA gives it, with its check key. */
function MWh({ units, check }: { units: StorageUnit[]; check: string }) {
  const v = Math.round(units.filter(hasMwh).reduce((a, u) => a + Number(u.mwh), 0) * 10) / 10;
  return <Num check={`storage|${check}`} raw={v}>{mwText(v)}</Num>;
}

function Fleet({ units }: { units: StorageUnit[] }) {
  const by = (s: string) => units.filter((u) => u.status === s);
  const cells = [
    ["Operating", "operating"],
    ["Under construction", "under_construction"],
    ["Planned", "planned"],
    ["Retired", "retired"],
  ];
  return (
    <div className="grid grid-cols-2 gap-px border border-rule bg-rule sm:grid-cols-4">
      {cells.map(([label, s]) => (
        <div key={s} className="bg-panel p-3">
          <div className="text-xs text-muted">{label}</div>
          <div className="text-2xl tabular-nums">
            <MW units={by(s)} check={`mw|${s}`} /> <span className="text-sm text-muted">MW</span>
          </div>
          <div className="text-xs text-muted">
            <Num check={`storage|n|${s}`} raw={by(s).length}>{count(by(s).length)}</Num> units
          </div>
          <div className="mt-1 text-xs text-muted tabular-nums">
            {by(s).some(hasMwh) ? (
              <>
                <span className="text-ink"><MWh units={by(s)} check={`mwh|${s}`} /></span> MWh (
                <Num check={`storage|n_mwh|${s}`} raw={by(s).filter(hasMwh).length}>{count(by(s).filter(hasMwh).length)}</Num> units)
              </>
            ) : (
              <>MWh: EIA-860M gives none</>
            )}
          </div>
        </div>
      ))}
    </div>
  );
}

function ByIso({ units }: { units: StorageUnit[] }) {
  const rows = [...ISOS.map((i) => ({ label: i, key: i, u: units.filter((x) => x.iso === i) })),
    { label: "Outside the seven ISOs", key: "none", u: units.filter((x) => !x.iso) }];
  return (
    <div className="overflow-x-auto">
      <table className="w-full min-w-[460px] text-sm tabular-nums">
        <thead>
          <tr className="border-b border-rule text-left text-[11px] text-muted">
            <th className="py-0.5 font-normal">ISO (the unit&apos;s balancing authority)</th>
            <th className="pr-2 text-right font-normal">Operating MW</th>
            <th className="pr-2 text-right font-normal">Under construction MW</th>
            <th className="pr-2 text-right font-normal">Planned MW</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((r) => (
            <tr key={r.key} className="border-b border-rule">
              <td className="py-0.5 pr-2">{r.label}</td>
              {["operating", "under_construction", "planned"].map((s) => (
                <td key={s} className="pr-2 text-right">
                  <MW units={r.u.filter((x) => x.status === s)} check={`iso_mw|${r.key}|${s}`} />
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

function ByState({ units }: { units: StorageUnit[] }) {
  const states = Array.from(new Set(units.map((u) => u.state ?? "").filter(Boolean)));
  const op = (s: string) => mw(units.filter((u) => u.state === s && u.status === "operating"));
  const top = states.sort((a, b) => op(b) - op(a) || a.localeCompare(b)).slice(0, 15);
  return (
    <div className="overflow-x-auto">
      <table className="w-full min-w-[420px] text-sm tabular-nums">
        <thead>
          <tr className="border-b border-rule text-left text-[11px] text-muted">
            <th className="py-0.5 font-normal">State (the 15 with the most operating MW)</th>
            <th className="pr-2 text-right font-normal">Operating MW</th>
            <th className="pr-2 text-right font-normal">Under construction and planned MW</th>
          </tr>
        </thead>
        <tbody>
          {top.map((s) => (
            <tr key={s} className="border-b border-rule">
              <td className="py-0.5 pr-2">{s}</td>
              <td className="pr-2 text-right"><MW units={units.filter((u) => u.state === s && u.status === "operating")} check={`state_mw|${s}|operating`} /></td>
              <td className="pr-2 text-right"><MW units={units.filter((u) => u.state === s && BUILD.includes(u.status ?? ""))} check={`state_mw|${s}|build`} /></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

function ByYear({ units }: { units: StorageUnit[] }) {
  const future = units.filter((u) => BUILD.includes(u.status ?? "") && u.planned_year);
  const years = Array.from(new Set(future.map((u) => u.planned_year!))).sort();
  // chain 1010 (AST-12): of the first year's bar, the units EIA lists as built and not yet running
  const first = years[0];
  const built = first ? future.filter((u) => u.planned_year === first && u.eia_status === BUILT_NOT_RUNNING) : [];
  return (
    <>
      <div className="max-w-md">
        <InlineBars values={years.map((y) => ({ k: y, v: mw(future.filter((u) => u.planned_year === y)) }))}
          label="Planned battery additions by planned year, MW (under construction and planned)" height={80} />
      </div>
      <div className="mt-1 flex flex-wrap gap-x-4 text-sm tabular-nums">
        {years.map((y) => (
          <span key={y}>
            {y}: <MW units={future.filter((u) => u.planned_year === y)} check={`year_mw|${y}`} /> MW
          </span>
        ))}
      </div>
      <p className="mt-2 max-w-3xl text-sm" data-dates-slip="1">
        These dates slip.{built.length ? <> EIA lists <MW units={built} check={`year_ts_mw|${first}`} /> MW of the {first} bar as <span title={BUILT_NOT_RUNNING_TITLE} className="cursor-help border-b border-dotted border-muted">built and not yet running</span>.</> : null}
      </p>
    </>
  );
}

/** The tag beside CAISO's rows and line: its data is CAISO's own, not EIA-930's. */
function CaisoTag() {
  return (
    <span className="ml-1 whitespace-nowrap text-[11px] text-muted">
      CAISO&apos;s data<Tier tier="derived" />
    </span>
  );
}

/** Hourly means of CAISO's 5-minute Total batteries (MW), by UTC hour, for the charts. */
function caisoHourly(rows: SeriesRow[]) {
  const by = new Map<number, { s: number; n: number }>();
  for (const r of rows) {
    const h = Math.floor(new Date(r.ts_utc).getTime() / 3_600_000) * 3_600;
    const a = by.get(h) ?? { s: 0, n: 0 };
    a.s += r.value;
    a.n += 1;
    by.set(h, a);
  }
  return Array.from(by.entries()).filter(([, a]) => a.n === 12).sort((a, b) => a[0] - b[0]).map(([t, a]) => ({ t, v: a.s / a.n }));
}

function Cycle({ rows }: { rows: SeriesRow[] }) {
  const T = "storage_daily_cycle";
  const get = (e: string, v: string) => rows.filter((r) => r.entity === e && r.variable === v).sort((a, b) => a.ts_utc.localeCompare(b.ts_utc));
  const N = (r?: SeriesRow, whole = false) =>
    r ? <Num check={`series|${T}|${r.entity}|${r.variable}|${r.ts_utc}`} raw={r.value}>{whole ? String(r.value) : shown(r.value)}</Num> : <span className="text-muted">none</span>;
  // Session 126: the charged MWh of each row's displayed day. A row that charged nothing has no ratio, and neither has
  // the Lower 48: EIA's national total adds grids that report discharging and no charging. The grids named under the
  // table are read from these rows, EIA's only (CAISO's row is CAISO's own data).
  const chargedOf = (entity: string) => {
    const last = get(entity, "mwh_discharged").at(-1);
    return last ? get(entity, "mwh_charged").find((r) => r.ts_utc === last.ts_utc) : undefined;
  };
  const noCharge = BAS.filter((b) => b.code !== "us48" && chargedOf(b.entity)?.value === 0).map((b) => b.label);
  const named = noCharge.length === 0 ? "none" : noCharge.length === 1 ? noCharge[0] : `${noCharge.slice(0, -1).join(", ")} and ${noCharge[noCharge.length - 1]}`;
  return (
    <div className="overflow-x-auto">
      <table className="w-full min-w-[640px] text-sm tabular-nums">
        <thead>
          <tr className="border-b border-rule text-left text-[11px] text-muted">
            <th className="py-0.5 font-normal" data-day-head="1">Balancing authority, newest local day shown</th>
            <th className="pr-2 text-right font-normal" title={DISCHARGED_TITLE} data-discharged-title="1">Discharged MWh</th>
            <th className="pr-2 text-right font-normal">Charged MWh</th>
            <th className="pr-2 text-right font-normal">Out over in</th>
            <th className="pr-2 text-right font-normal">Peak discharge hour</th>
            <th className="pr-2 text-right font-normal">Peak charge hour</th>
            <th className="font-normal">Discharged, last 30 days</th>
          </tr>
        </thead>
        <tbody>
          {[...BAS, CAISO].map((b) => {
            const dis = get(b.entity, "mwh_discharged");
            const last = dis.at(-1);
            const at = (v: string) => (last ? get(b.entity, v).find((r) => r.ts_utc === last.ts_utc) : undefined);
            return (
              <tr key={b.code} className="border-b border-rule">
                <td className="py-0.5 pr-2">
                  {b.label}{b.code === "ciso" ? <CaisoTag /> : null} <span className="text-[11px] text-muted">{last ? day(last.ts_utc) : ""} ({b.tz})</span>
                </td>
                <td className="pr-2 text-right">{N(last)}</td>
                <td className="pr-2 text-right">{N(at("mwh_charged"))}</td>
                <td className="pr-2 text-right">{b.code === "us48" || at("mwh_charged")?.value === 0 ? <span data-no-ratio={b.code}>-</span> : N(at("round_trip_ratio"))}</td>
                <td className="pr-2 text-right">{N(at("peak_discharge_hour"), true)}{at("peak_discharge_hour") ? ":00" : ""}</td>
                <td className="pr-2 text-right">{N(at("peak_charge_hour"), true)}{at("peak_charge_hour") ? ":00" : ""}</td>
                <td>
                  <InlineSpark values={dis.slice(-30).map((r) => ({ t: r.ts_utc, v: r.value }))} label={`${b.label} battery MWh discharged per day, the last 30 days held${notHeld(dis.slice(-30))}`} />
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
      <p className="mt-1 text-[11px] text-muted" data-lower48-note="1">{LOWER48_WORDS}</p>
      <p className="mt-1 text-[11px] text-muted" data-no-ratio-note="1">
        The Lower 48 row has no ratio: some balancing authorities report battery discharging to EIA and no charging ({named} on this day), so the national total is not a balanced account. Read each grid&apos;s own row.
      </p>
      {UNKNOWN_CHARGING ? <p className="mt-1 text-[11px] text-muted" data-lower48-charging="1" title={UNKNOWN_CHARGING.title}>{UNKNOWN_CHARGING.words}</p> : null}
      <p className="mt-1 text-[11px] text-muted">
        From EIA-930&apos;s hourly battery net generation (positive discharging, negative charging), complete local days only;
        CAISO&apos;s row from CAISO&apos;s own 5-minute Total batteries, averaged to hours, complete Pacific days.
        Out over in is the day&apos;s energy discharged over energy charged as reported, not a measured efficiency: charge
        carried across midnight moves it. Hours are local, the hour&apos;s start.
      </p>
      <p className="mt-1 text-[11px] text-muted" data-settle-note="1">{SETTLE_WORDS}</p>
    </div>
  );
}

// Session 239: one page, three tabs (lib/tabs.ts): the fleet (what this page drew, below), the build-out and the owners
// (what /storage/buildout and /storage/owners drew; each redirects to its tab). The tab is in the address, ?tab=.
export default async function Storage({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const sp = one(await searchParams);
  const tab = tabOf("/storage", sp.tab);
  return (
    <Brand>
      <ToolPage>
        <div data-storage={tab}>
          <Tabs page="/storage" active={tab} />
          {tab === "buildout" ? <BuildoutView sp={sp} /> : tab === "owners" ? <OwnersView sp={sp} /> : <FleetView />}
          <DecisionsBlock id="7018-storage" title="Decisions on this page (each with its default and its source on hover)" items={STORAGE_DECISIONS} />
          {/* session 330: each tab's tables, as CSV with a Python and a Stata reader (session 328's shared line) */}
          <TableDownloads tables={tab === "buildout" ? ["storage_buildout_monthly"] : tab === "owners" ? ["storage_owners_monthly"]
            : ["storage_capacity", "storage_daily_cycle", "eia930_all_storage", "caiso_battery_storage"]} />
        </div>
      </ToolPage>
    </Brand>
  );
}

/** The first tab: the fleet and what it does each hour (what /storage drew before session 239). */
async function FleetView() {
  const since30 = daysAgo(31);
  const [units, cycle, hourly, caiso] = await Promise.all([
    attempt(storageUnits),
    attempt(() => series("storage_daily_cycle", { since: daysAgo(45) })),
    attempt(() => series("eia930_all_storage", { variable: "net_generation_battery_mw", since: since30 })),
    attempt(() => series("caiso_battery_storage", { variable: "batteries_mw", since: since30 })),
  ]);
  const caisoPoints = caiso.ok ? caisoHourly(caiso.data) : [];
  const lines = (from: number): Line[] =>
    hourly.ok
      ? [
          ...BAS.filter((b) => b.code !== "us48").map((b) => ({
            label: b.label,
            gap: 3_600, // session 7542: hours EIA has not published are a break in the line, not a straight line across
            color: b.color,
            points: hourly.data.filter((r) => r.entity === b.entity && new Date(r.ts_utc).getTime() >= from)
              .map((r) => ({ t: new Date(r.ts_utc).getTime() / 1000, v: r.value })),
          })),
          ...(caisoPoints.length
            ? [{ label: "CAISO (CAISO's data)", color: CAISO.color, gap: 3_600, points: caisoPoints.filter((p) => p.t * 1000 >= from && p.t * 1000 <= newest) }]
            : []),
        ]
      : [];
  const newest = hourly.ok && hourly.data.length ? Math.max(...hourly.data.map((r) => new Date(r.ts_utc).getTime())) : 0;
  const us48 = hourly.ok ? hourly.data.filter((r) => r.entity === "eia930:US48") : [];
  const operating = units.ok ? units.data.filter((u) => u.status === "operating") : [];
  const last24 = (
    <>
      {hourly.ok && newest ? (
        <LineChart lines={lines(newest - 23 * 3_600_000)} unit="MW" height={240} ariaLabel="Battery net generation by ISO, the last 24 hours EIA has published" />
      ) : (
        <NoData what="the last 24 hours" reason={hourly.ok ? "no rows" : hourly.reason} />
      )}
    </>
  );
  const H2 = "mb-2 border-b border-rule pb-1 font-serif text-xl text-accent";
  return (
    <>
      <ToolHeader title="Battery storage"
        lead={<>The US battery fleet from EIA&apos;s monthly generator inventory, and how the batteries charge and discharge each hour from EIA-930. <Link href={METHOD}>Method</Link>. What a battery earns doing it is on <Link href="/cost-of-power/battery">What a battery earns</Link>. How much has been built, and of what duration, is on <Link href="/storage?tab=buildout">the build-out</Link>; who reports each plant is on <Link href="/storage?tab=owners">the owners</Link>.</>} />

      {units.ok ? (
        <HeadlineRow>
          <HeadlineNumber label="Batteries operating in the US" value={<MW units={operating} check="mw|operating" />} unit="MW"
            note={<><Num check="storage|n|operating" raw={operating.length}>{count(operating.length)}</Num> units in EIA&apos;s monthly generator inventory (EIA-860M){inventory(operating) ? ` of ${inventory(operating)}` : ""}, nameplate power.</>} />
        </HeadlineRow>
      ) : null}

      <ChartFrame title="The last 24 hours, by grid, MW"
        note={<>EIA-930 net generation of battery storage: above zero the batteries are discharging, below zero charging.{NO_CHARGE_WORDS} UTC hours{newest ? `, the 24 hours to ${new Date(newest).toISOString().slice(0, 16).replace("T", " ")} UTC, the newest EIA has published for every hour of its day` : ""}.{NEWEST_WORDS} The CAISO line is CAISO&apos;s own data (Today&apos;s Outlook, Total batteries), not EIA-930&apos;s. NYISO and PJM report no battery series.</>}>
        {last24}
      </ChartFrame>

      <ToolSection title="The fleet" note={`Nameplate MW of every battery unit (prime mover BA) in EIA-860M, by EIA's status, and its Nameplate Energy Capacity (MWh) where EIA gives it: for operating and retired units, not for planned ones (EIA's Planned sheet has no such column). MWh is never estimated from MW. ${FLEET_STATUS_WORDS}`}>
        {units.ok ? <Fleet units={units.data} /> : <NoData what="the fleet" reason={units.reason} />}
      </ToolSection>

      <div className="grid gap-8 lg:grid-cols-2">
        <section className="mb-10 min-w-0" aria-label="By ISO">
          <h2 className={H2}>By ISO<Tier tier="derived" /></h2>
          {units.ok ? <ByIso units={units.data} /> : <NoData what="the fleet by ISO" reason={units.reason} />}
          <p className="mt-2 text-xs text-muted">The ISO is the unit&apos;s balancing authority when it is one of the seven.</p>
        </section>
        <section className="mb-10 min-w-0" aria-label="By state">
          <h2 className={H2}>By state<Tier tier="derived" /></h2>
          {units.ok ? <ByState units={units.data} /> : <NoData what="the fleet by state" reason={units.reason} />}
        </section>
      </div>

      <ToolSection title="Planned additions by year" note="Units under construction or planned, by the year of EIA's planned operation date.">
        {units.ok ? <ByYear units={units.data} /> : <NoData what="planned additions" reason={units.reason} />}
      </ToolSection>

      <ToolSection title="The daily cycle" note="Derived from eia930_all_storage; CAISO's row from caiso_battery_storage, CAISO's own data, because CAISO reports no battery series in EIA-930. NYISO and PJM report none in either.">
        {cycle.ok && cycle.data.length ? <Cycle rows={cycle.data} /> : <NoData what="the daily cycle" reason={cycle.ok ? "storage_daily_cycle returned no rows" : cycle.reason} />}
      </ToolSection>

      <ToolSection title="Hour by hour, the last 30 days" note={`EIA-930 net generation of battery storage, MW: above zero discharging, below zero charging.${NO_CHARGE_WORDS} UTC hours. The CAISO line is CAISO's own data, not EIA-930's: Today's Outlook Total batteries (hybrid plants' batteries included), 5-minute values averaged to UTC hours. The Lower 48 line is EIA-930's national total, which leaves out CAISO, NYISO and PJM.`}>
        {hourly.ok && newest ? (
          <>
            <LineChart lines={lines(newest - 30 * 86_400_000)} unit="MW" height={240} ariaLabel="Battery net generation by ISO, hourly, last 30 days" />
            <LineChart lines={[{ label: LOWER48_LINE, color: "ink", gap: 3_600, points: us48.map((r) => ({ t: new Date(r.ts_utc).getTime() / 1000, v: r.value })) }]}
              unit="MW" height={180} ariaLabel={`${LOWER48_LINE} battery net generation, hourly, last 30 days`} />
          </>
        ) : (
          <NoData what="the hourly series" reason={hourly.ok ? "eia930_all_storage returned no rows in the last 30 days" : hourly.reason} />
        )}
      </ToolSection>

      <SourceLine tables={["storage_capacity", "storage_daily_cycle", "eia930_all_storage", "caiso_battery_storage"]}
        note="The fleet: EIA-860M, derived by the ERW. The daily cycle: derived from EIA-930 and CAISO's Today's Outlook. The hourly series: EIA-930 and CAISO, as published." />
    </>
  );
}
