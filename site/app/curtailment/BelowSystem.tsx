// Chain 870, session 17080 (Samuel's part A of 11 December 2026): curtailment below the system level, by place and hour,
// for CAISO and SPP. From data/curtailment/below_system.json (warehouse/derived/curtailment_below_system.py). Neither
// operator publishes curtailment by zone, node or county: CAISO's nearest is its reason (local: congestion on a part of the
// grid; system: an oversupply of the whole), SPP's its balancing authority areas. CAISO's block is drawn because its total
// matches CAISO's own report to the megawatt hour (the check line says which); SPP's only in the internal view
// (page.tsx), because its total is not yet matched to a published figure.
import { ToolSection, ToolTable } from "@/components/tool/ToolPage";

type Check = { first: string; last: string; local?: number; system?: number; total?: number; source: string; url: string; matches: boolean;
  table_local?: number; table_system?: number; table_total?: number; years?: Record<string, { monitor_mw: number; table_mw: number | null; hours_held: number; hours_in_year: number }> };
export type BelowFile = {
  built: string;
  caiso: { table: string; clock: string; place: string; months: string[]; days_held: number; by_month: Record<string, Record<string, number>>; by_hour_mwh: Record<string, (number | null)[]>; check: Check };
  spp: { table: string; clock: string; place: string; months: string[]; hours_held: Record<string, number>; by_month_mwh: Record<string, Record<string, number | null>>; by_hour_mwh: Record<string, (number | null)[]>; check: Check };
};

const n0 = (v: number | null | undefined) => (v === null || v === undefined ? "not held" : Math.round(v).toLocaleString("en-US"));
const monthName = (m: string) => new Date(`${m}-01T00:00:00Z`).toLocaleString("en-US", { month: "short", year: "numeric", timeZone: "UTC" });
const hh = (h: number) => `${String(h).padStart(2, "0")}:00`;
const sum = (xs: number[]) => xs.reduce((a, b) => a + b, 0);
const pct = (a: number, b: number) => (b > 0 ? ((100 * a) / b).toFixed(1) : "none");

export function CaliforniaBelow({ file }: { file: BelowFile }) {
  const c = file.caiso;
  const loc = sum(c.months.map((m) => c.by_month[m]?.local ?? 0)), sys = sum(c.months.map((m) => c.by_month[m]?.system ?? 0));
  const k = c.check;
  return (
    <ToolSection title="Below the system: local and system curtailment" id="below-system">
      <div data-below-system="caiso">
        <p className="mb-2 max-w-3xl text-sm">
          {c.place} Over the twelve months {monthName(c.months[0])} to {monthName(c.months.at(-1)!)}, <span data-n="caiso-local-share">{pct(loc, loc + sys)}</span> percent
          of the wind and solar output CAISO curtailed was local. By hour of the day in {c.clock}: the mean MWh curtailed in that hour over the {c.days_held} days held.
        </p>
        <p className="mb-3 max-w-3xl text-sm" data-check={k.matches ? "matches" : "differs"}>
          Checked: from {k.first} to {k.last} the table gives local {n0(k.table_local)} MWh and system {n0(k.table_system)} MWh, {n0(k.table_total)} in all;
          CAISO&apos;s own report gives {n0(k.local)}, {n0(k.system)} and {n0(k.total)} (<a className="underline" href={k.url}>{k.source}</a>).{" "}
          {k.matches ? "They agree to the megawatt hour." : "They do not agree, so read these figures with care."}
        </p>
        <ToolTable caption={`CAISO curtailment by month and reason, MWh (${c.table})`} head={["Month", "Local", "System", "Local share, percent"]}
          rows={c.months.map((m) => ({ key: m, cells: [monthName(m), n0(c.by_month[m]?.local), n0(c.by_month[m]?.system), pct(c.by_month[m]?.local ?? 0, (c.by_month[m]?.local ?? 0) + (c.by_month[m]?.system ?? 0))] }))} />
        <div className="mt-4">
          <ToolTable caption={`CAISO curtailment by hour of the day, mean MWh a day (${c.clock})`} head={["Hour", "Local", "System"]}
            rows={Array.from({ length: 24 }, (_, h) => ({ key: String(h), cells: [hh(h), n0(c.by_hour_mwh.local[h]), n0(c.by_hour_mwh.system[h])] }))} />
        </div>
      </div>
    </ToolSection>
  );
}

export function SppBelow({ file }: { file: BelowFile }) {
  const s = file.spp;
  const baas = Object.keys(s.by_month_mwh);
  const years = Object.entries(s.check.years ?? {});
  return (
    <ToolSection title="SPP by balancing authority and hour (internal view)" id="spp-below-system">
      <div data-below-system="spp">
        <p className="mb-2 max-w-3xl text-sm">
          {s.place} From SPP&apos;s VER curtailment files, five-minute intervals summed to the hour ({s.table}). By hour of the day in {s.clock}: the mean MWh curtailed in
          that hour over the days held.
        </p>
        <p className="mb-3 max-w-3xl text-sm" data-check={s.check.matches ? "matches" : "differs"}>
          Not yet matched to a published figure, so this stays internal. SPP&apos;s market monitor gives the average curtailed each hour as{" "}
          {years.map(([y, v], i) => <span key={y}>{i ? "; " : ""}{n0(v.monitor_mw)} MW in {y} (this table, redispatch and manual, balancing authority SPP: {v.table_mw === null ? `${n0(v.hours_held)} of ${n0(v.hours_in_year)} hours held` : `${n0(v.table_mw)} MW`})</span>)}
          {" "}(<a className="underline" href={s.check.url}>{s.check.source}</a>).
        </p>
        <ToolTable caption={`SPP curtailment by month and balancing authority area, MWh (${s.table})`} head={["Month", ...baas]}
          rows={s.months.map((m) => ({ key: m, cells: [monthName(m), ...baas.map((b) => n0(s.by_month_mwh[b]?.[m]))] }))} />
        <div className="mt-4">
          <ToolTable caption={`SPP curtailment by hour of the day, mean MWh a day (${s.clock})`} head={["Hour", ...baas]}
            rows={Array.from({ length: 24 }, (_, h) => ({ key: String(h), cells: [hh(h), ...baas.map((b) => n0(s.by_hour_mwh[b]?.[h]))] }))} />
        </div>
      </div>
    </ToolSection>
  );
}
