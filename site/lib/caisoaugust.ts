// Energy Research Warehouse (ERW) site, chain 1010 (TEA-03): one sentence on California's outages of August 2020,
// composed from site/data/caiso_aug2020_net.json (warehouse/derived/caiso_aug2020_net.py builds it from California
// ISO's hourly demand, EIA-930, and its own hourly solar and wind output). Nothing is typed here but the words. Pure:
// no file read, no request.
import raw from "@/data/caiso_aug2020_net.json";

export type AugustDay = { peak_demand_mw: number; peak_demand_hour_local: number; peak_net_mw: number; peak_net_hour_local: number };
export type August2020 = { outage_days: string[]; days: Record<string, AugustDay> };

export const AUGUST_2020 = raw as unknown as August2020;

const nth = (iso: string) => `${Number(iso.slice(8, 10))}th`;

/** Which day had the higher demand and which the higher demand less wind and solar: the first outage day against the day of the highest demand. */
export function august2020Words(a: August2020 = AUGUST_2020): string {
  const first = a.outage_days[0], second = a.outage_days[1];
  const top = Object.keys(a.days).reduce((x, y) => (a.days[y].peak_demand_mw > a.days[x].peak_demand_mw ? y : x));
  const other = top === first ? Object.keys(a.days).filter((d) => d !== first).reduce((x, y) => (a.days[y].peak_demand_mw > a.days[x].peak_demand_mw ? y : x)) : first;
  const net = a.days[top].peak_net_mw > a.days[other].peak_net_mw ? top : other;
  const outages = `The outages of ${Number(first.slice(8, 10))} and ${Number(second.slice(8, 10))} August came as the sun set.`;
  return net === top
    ? `${outages} The ${nth(top)} had the higher demand and the higher demand less wind and solar.`
    : `${outages} The ${nth(top)} had the higher demand, and the ${nth(net)} the higher demand less wind and solar.`;
}
