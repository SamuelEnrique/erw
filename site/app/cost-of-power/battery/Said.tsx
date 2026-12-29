// Energy Research Warehouse (ERW) site, chain 1010, items BAT-11 and BAT-13: two things the battery tab says in the
// note under its income table, where it already says that reserves are assumed never called. What the model assumes is
// the model's own (lib/battery/finance.ts, MODEL); what Texas's real batteries did is ERCOT's telemetry, read from
// data/battery_fleet_telemetry.json (lib/battery/telemetry.ts). No figure is typed in this file.
//
// Not said here, because the figures did not reproduce from the tables (the owner's list of chain 1010): the share of
// the time the real batteries were out of service, and what calling regulation is worth on the page's twelve months.
import { MODEL } from "@/lib/battery/finance";
import { fleetReturned, regulationCalled } from "@/lib/battery/telemetry";

const SOURCE = "https://www.ercot.com/mp/data-products/data-product-details?id=NP3-965-ER";

/** BAT-13: right after "reserves ... are assumed never called". ERCOT only: the telemetry is ERCOT's. */
export function RegulationCalled({ grid, more }: { grid: string; more?: React.ReactNode }) {
  const r = grid === "ercot" ? regulationCalled() : null;
  if (!r) return null;
  return (
    <span data-said="regulation-called" data-raw-up={r.up} data-raw-down={r.down}> For regulation that is not so: ERCOT&apos;s batteries moved about {r.pct} percent of an award in each hour.
      {" "}<a href={SOURCE} rel="noopener">ERCOT&apos;s telemetry of its storage resources</a>, {r.months}.{more ? <> {more}.</> : null}</span>
  );
}

/** BAT-11: what the model's battery is, and for ERCOT what the real fleet returned of the energy it took in. */
export function AlwaysAvailable({ grid }: { grid: string }) {
  const f = grid === "ercot" ? fleetReturned() : null;
  return (
    <span data-said="always-available"> The battery is always available and returns {MODEL.rte} percent of what it takes in.
      {f ? <span data-said="fleet-returned" data-raw={f.raw}> Texas&apos;s real batteries returned {f.pct} percent of what they took in from {f.months}.</span> : null}</span>
  );
}
