// Chain 820, session 15004 (part C): Texas by zone and hour, the internal view only (page.tsx draws it only when the
// request holds the internal cookie). From data/curtailment/ercot_zones.json (warehouse/derived/ercot_sced_curtailment.py):
// ERCOT's 60-day SCED disclosure, each wind and solar resource's High Sustained Limit against the Base Point SCED
// dispatched it to, by the zones of ERCOT's CDR report. The ERW's estimate, not a curtailment figure of ERCOT's, and not
// the system-wide "output below HSL" above it (a different report and a different measure). Method:
// docs/methods/ercot_sced_curtailment.md.
import { ToolSection, ToolTable } from "@/components/tool/ToolPage";

export type ZonesFile = {
  built: string; table: string; days: number; first: string; last: string; left_out: string[]; placed: Record<string, number>;
  vars: string[]; zones: string[]; months: string[]; clock: string;
  by_month: Record<string, Record<string, Record<string, number[]>>>;  // zone, fuel, month: [hsl, base point, below dispatch, below output] MWh
  by_hour_mw: Record<string, (number | null)[]>;
};

const FUELS = ["wind", "solar"] as const;
const n0 = (v: number) => Math.round(v).toLocaleString("en-US");
const pct = (a: number, b: number) => (b > 0 ? ((100 * a) / b).toFixed(1) : "none");
const zoneName = (z: string) => (z === "not placed" ? "Not placed" : z === "ALL" ? "All of ERCOT" : z.charAt(0) + z.slice(1).toLowerCase());
const monthName = (m: string) => new Date(`${m}-01T00:00:00Z`).toLocaleString("en-US", { month: "short", year: "numeric", timeZone: "UTC" });
const cap = (x: string) => x.charAt(0).toUpperCase() + x.slice(1);

function sums(f: ZonesFile, z: string, fuel: string): number[] {
  const m = f.by_month[z]?.[fuel] ?? {};
  return Object.values(m).reduce((s, v) => s.map((x, i) => x + v[i]), [0, 0, 0, 0]);
}

export function TexasZones({ file: f }: { file: ZonesFile }) {
  const zones = [...f.zones, "ALL"];
  return (
    <ToolSection title="Texas by zone and hour (internal view)" id="texas-zones">
      <div data-texas-zones={f.days}>
        <p className="mb-2 max-w-3xl text-sm">
          Each wind and solar resource, every SCED run: how far the output SCED dispatched it to (its Base Point) fell below the High Sustained Limit it reported, from
          ERCOT&apos;s 60-day SCED disclosure. {f.days} operating days, {f.first} to {f.last}; the zones are those of ERCOT&apos;s Capacity, Demand and Reserves report.
          The ERW&apos;s estimate, not a curtailment figure of ERCOT&apos;s, and a different measure from the system-wide figure above. No published figure covers
          these months, so this stays internal.
        </p>
        <ToolTable caption={`Dispatched below the limit by zone, ${f.first} to ${f.last}, MWh`}
          head={["Zone", ...FUELS.map((x) => `${cap(x)}: limit`), ...FUELS.map((x) => `${cap(x)}: below it`), ...FUELS.map((x) => `${cap(x)}: percent`)]}
          rows={zones.map((z) => {
            const s = FUELS.map((x) => sums(f, z, x));
            return { key: z, highlight: z === "ALL", cells: [zoneName(z), ...s.map((v) => (v[0] ? n0(v[0]) : "none")), ...s.map((v) => (v[0] ? n0(v[2]) : "none")), ...s.map((v) => pct(v[2], v[0]))] };
          })} />
        <ToolTable caption="All of ERCOT by month: wind and solar dispatched below the limit, MWh, and as a percent of the limit"
          head={["Month", "Wind below", "Wind percent", "Solar below", "Solar percent"]}
          rows={f.months.map((m) => {
            const w = f.by_month.ALL?.wind?.[m], s = f.by_month.ALL?.solar?.[m];
            return { key: m, cells: [monthName(m), w ? n0(w[2]) : "none", w ? pct(w[2], w[0]) : "none", s ? n0(s[2]) : "none", s ? pct(s[2], s[0]) : "none"] };
          })} />
        <ToolTable caption={`By hour of the day: the mean MW of wind and solar dispatched below the limit, by zone (${f.clock})`}
          head={["Hour", ...f.zones.map(zoneName)]}
          rows={Array.from({ length: 24 }, (_, h) => ({
            key: String(h),
            cells: [`${String(h).padStart(2, "0")}:00`, ...f.zones.map((z) => { const v = f.by_hour_mw[z]?.[h]; return v === null || v === undefined ? "none" : n0(v); })],
          }))} />
        <p className="mt-2 text-xs text-muted">
          Resources placed: {f.placed.unit ?? 0} by unit code, {f.placed.station ?? 0} by station, {f.placed.none ?? 0} not placed (never guessed). Days left out:{" "}
          {f.left_out.length ? f.left_out.join("; ") : "none"}. Table <span className="font-mono">{f.table}</span>, built {f.built}. Method: docs/methods/ercot_sced_curtailment.md.
        </p>
      </div>
    </ToolSection>
  );
}
