// Energy Research Warehouse (ERW) site, chain 840 (part D): the large-load page's carbon at EPA AVERT's marginal rate,
// beside the monthly average figure of site/lib/datacenter/answers.ts l12Carbon (frozen until the end of 20 December
// 2026, so this file is kept on its branch and wired in after the freeze; docs/methods/avert_marginal.md says how).
//
// Only a load that draws the same power in every hour ("flat") is computed: its marginal rate in a month is the mean of
// the month's hours at AVERT's rate for the hour's month and local standard hour (site/data/load_carbon_marginal.json,
// warehouse/derived/load_carbon_marginal.py). A load that stops at peaks or runs in other hours has a marginal rate that
// depends on which hours it runs, and is not computed here. Only ERCOT and CAISO are held; any other grid gets no rate
// (none is borrowed from a neighbour). The months counted are those the average figure counts, so the two rows cover the
// same months. Modeled; never called a saving.
import data from "@/data/load_carbon_marginal.json";
import type { MonthEnergy } from "@/lib/datacenter/answers";

type GridRates = { entity: string; standard_utc: number; months: Record<string, number> };
type File = { built: string; table: string; retrieved: string; publisher: string; grids: Record<string, GridRates> };
export const FILE = data as unknown as File;

export type Marginal =
  | { ok: true; kgPerMwh: number; tonnesPerMw: number; months: number; of: number; entity: string; left: string[] }
  | { ok: false; why: string };

/** A flat load's carbon over the page's twelve months at AVERT's marginal rate: each month's energy per MW times the
 * month's marginal rate, over the months the average figure counted (`counted`, the months of the twelve whose average
 * intensity is held) that the file also holds; the tonnes a year apply that rate to the year's whole energy, as the
 * average figure's tonnes do. */
export function l12Marginal(grid: string, flat: MonthEnergy[], l12: string[], counted: Set<string>, f: File = FILE): Marginal {
  const g = f.grids[grid];
  if (!g) return { ok: false, why: "not held: AVERT's hourly marginal rate is derived for Texas (ERCOT) and California (CAISO) only" };
  let kg = 0, energy = 0, all = 0, n = 0;
  const left: string[] = [];
  for (const m of l12) {
    const row = flat.find((r) => r.m === m);
    if (!row) continue;
    all += row.energy;
    if (!counted.has(m)) continue;              // the average figure leaves this month out; so does this one
    const v = g.months[m];
    if (v === undefined) { left.push(m); continue; }
    kg += row.energy * v; energy += row.energy; n++;
  }
  if (energy <= 0) return { ok: false, why: "not held: no month of the twelve has both rates" };
  const rate = kg / energy;
  return { ok: true, kgPerMwh: rate, tonnesPerMw: (rate * all) / 1000, months: n, of: l12.length, entity: g.entity, left };
}

/** The words of the row, for a site: the figure, or why there is none. `way` is the way the page shows; only "flat" is
 * computed. */
export function marginalWords(m: Marginal, way: string, mw: number): string {
  if (way !== "flat") return "At the marginal rate: not computed for a load that does not draw the same power in every hour (its rate depends on which hours it runs)";
  if (!m.ok) return `At the marginal rate: ${m.why}`;
  const kg = m.kgPerMwh.toLocaleString("en-US", { maximumFractionDigits: 0 });
  const t = Math.round(m.tonnesPerMw * mw).toLocaleString("en-US");
  return `At EPA AVERT's marginal rate (2023 fleet, the hour's month and local standard hour, ${m.entity}): ${kg} kg of CO2 per MWh over the same ${m.months} of ${m.of} months, ${t} t a year for ${mw.toLocaleString("en-US")} MW`;
}
