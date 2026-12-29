// Energy Research Warehouse (ERW) site, chain 1010, item BAT-01: under the battery tab's headline, the model's battery
// beside Texas's real fleet over the same months (lib/battery/realfleet.ts). The owner's sentence: "Real batteries
// earned far less. From February to July 2026 this battery would have earned USD 31.19 per kW; Texas's whole fleet,
// which holds 1.83 hours on average, earned 7.17." Every figure of the pair is added up from the months of the page
// file; the months are the ones the fleet's table holds whole. The second line says what the fleet's figure is and
// is not, as the awards page does. No hook: a test draws it without a build.
import type { ReactNode } from "react";
import { FLEET_HOURS, type RealFleet as Pair } from "@/lib/battery/realfleet";

const two = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

export function RealFleet({ pair, more }: { pair: Pair; more?: ReactNode }) {
  return (
    <div className="mt-3 max-w-3xl" data-real-fleet={pair.months.join(",")}>
      <p className="text-sm">
        {pair.less ? <>Real batteries earned {pair.less}. </> : null}{pair.when} this battery would have earned USD <span data-real-fleet-model={pair.model}>{two(pair.model)}</span> per
        kW; Texas&apos;s whole fleet, which holds {FLEET_HOURS.hours} hours on average, earned <span data-real-fleet-fleet={pair.fleet}>{two(pair.fleet)}</span>.
      </p>
      <p className="mt-1 text-xs text-muted" data-real-fleet-note="1">
        The fleet&apos;s figure is per kW of its power: its day-ahead awards plus what it did in real time at the hub average&apos;s price, from ERCOT&apos;s 60-day
        disclosures (ERW table {pair.table}), over the months that table holds whole. Contracts outside the market are in neither figure. The
        fleet&apos;s hours are for the end of 2025 (<a href={FLEET_HOURS.url} rel="noopener">{FLEET_HOURS.source}</a>).{more ? <> {more}</> : null}
      </p>
    </div>
  );
}
