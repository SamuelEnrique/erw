// Chain 820, session 15005 (part A item 5): the CO2 of a MW of solar or wind on the generator tab, at its grid's average
// carbon intensity in each hour it produced, read from data/seller/carbon.json (warehouse/derived/generator_carbon.py).
// Drawn in the internal view only (app/cost-of-power/seller/page.tsx hands it to SellerScenarios there alone). The output
// of a MW is the model's own (its balancing authority's fleet over its nameplate, merchant_revenue.py), so the tons are
// the same for scenarios A and B, which differ in money only. Average, not marginal: the CO2 the grid's average MWh
// carried in the hours the plant produced, not the CO2 its output displaces. Method: docs/methods/battery_carbon.md,
// "The generator tab".
import file from "@/data/seller/carbon.json";

export type SellerCarbon = {
  /** metric tons per MW of nameplate over the twelve months, the days left out not counted */
  tPerMw: number; kgPerMwh: number | null; mwhPerMw: number; mwhCarbon: number;
  first: string; last: string; days: number; daysOut: string[];
  table: string; entity: string; built: string; retrieved: string;
};

type Case = { months?: string[]; mwh_per_mw?: number; mwh_per_mw_carbon?: number; t_per_mw?: number; kg_per_mwh?: number | null; days_out_list?: string[]; days?: number; why?: string };
type File = { built: string; intensity: { table: string; entities: Record<string, string>; retrieved: string }; cases: Record<string, Record<string, Case>> };

// chain 840, session 15802: the same output at EPA AVERT's marginal rate for the hour of day and month (2023 fleet), read
// from data/seller/carbon_marginal.json (warehouse/derived/generator_carbon_marginal.py): the same hours and days as the
// average row, with EPA's own published annual rate for the resource's shape beside it for a check.
import marginalFile from "@/data/seller/carbon_marginal.json";

export type SellerCarbonMarginal = SellerCarbon & { epaKgPerMwh: number | null; epaTPerMw: number | null; epaVariable: string; epaTable: string };
type MCase = Case & { epa_rate_kg_per_mwh?: number | null; epa_rate_t_per_mw?: number | null; epa_rate_variable?: string };
type MFile = { built: string; intensity: { table: string; entities: Record<string, string>; retrieved: string; published: { table: string } }; cases: Record<string, Record<string, MCase>> };

/** The marginal case of a grid and an asset; null where the file holds none. */
export function sellerCarbonMarginal(grid: string, asset: string): SellerCarbonMarginal | null {
  const f = marginalFile as unknown as MFile;
  const c = f.cases[grid]?.[asset];
  if (!c || c.t_per_mw === undefined || !c.months?.length) return null;
  const r = f.intensity.retrieved;
  return {
    tPerMw: c.t_per_mw, kgPerMwh: c.kg_per_mwh ?? null, mwhPerMw: c.mwh_per_mw ?? 0, mwhCarbon: c.mwh_per_mw_carbon ?? 0,
    first: c.months[0], last: c.months[c.months.length - 1], days: c.days ?? 0, daysOut: c.days_out_list ?? [],
    table: f.intensity.table, entity: f.intensity.entities[grid] ?? "", built: f.built,
    retrieved: /^\d{8}T/.test(r) ? `${r.slice(0, 4)}-${r.slice(4, 6)}-${r.slice(6, 8)}` : r.slice(0, 10),
    epaKgPerMwh: c.epa_rate_kg_per_mwh ?? null, epaTPerMw: c.epa_rate_t_per_mw ?? null, epaVariable: c.epa_rate_variable ?? "", epaTable: f.intensity.published.table,
  };
}

/** The case of a grid and an asset; null where the file holds none (another grid, a battery or a peaker, no twelve months). */
export function sellerCarbon(grid: string, asset: string): SellerCarbon | null {
  const f = file as unknown as File;
  const c = f.cases[grid]?.[asset];
  if (!c || c.t_per_mw === undefined || !c.months?.length) return null;
  const r = f.intensity.retrieved;
  return {
    tPerMw: c.t_per_mw, kgPerMwh: c.kg_per_mwh ?? null, mwhPerMw: c.mwh_per_mw ?? 0, mwhCarbon: c.mwh_per_mw_carbon ?? 0,
    first: c.months[0], last: c.months[c.months.length - 1], days: c.days ?? 0, daysOut: c.days_out_list ?? [],
    table: f.intensity.table, entity: f.intensity.entities[grid] ?? "", built: f.built,
    retrieved: /^\d{8}T/.test(r) ? `${r.slice(0, 4)}-${r.slice(4, 6)}-${r.slice(6, 8)}` : r.slice(0, 10),
  };
}
