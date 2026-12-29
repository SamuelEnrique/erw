// Chain 1010 (LIB-15): what stands beside California's CO2 rate of demand.
//
// The ERW's rate of demand is EIA's CO2 consumed over EIA's demand (carbon_intensity_hourly, intensity_demand). EIA's
// own rate, in its workbook, is the same CO2 over "consumed electricity", the sum of generation by source plus imports
// less exports. EIA's demand for California counts the power the grid's batteries draw to charge
// (docs/methods/demand_growth.md), so the two rates differ there. data/caiso_demand_rate.json
// (warehouse/derived/caiso_demand_rate.py) holds both for the newest year of the ERW's table, over the same hours,
// from the ERW's table and a saved copy of EIA's workbook. Nothing is computed here and no figure, year or day is
// typed: this reads the file and words it.
import rateJson from "@/data/caiso_demand_rate.json";

export type RateMonth = { month: string; hours: number; erw_kg_per_mwh: number; eia_kg_per_mwh: number; eia_more_pct: number };
export type RateFile = {
  built: string; entity: string; year: number; first_hour: string; last_hour: string; hours: number;
  erw_kg_per_mwh: number; eia_kg_per_mwh: number; eia_more_pct: number; months: RateMonth[];
  workbook_every_hour: { last_hour: string; hours: number; eia_more_pct: number };
  workbook: { url: string; retrieved_at?: string; last_modified?: string };
};
export const CAISO_DEMAND_RATE = rateJson as unknown as RateFile;
/** Where EIA says how it counts (the page the repository cites for Form EIA-930's method). */
export const EIA_METHOD_URL = "https://www.eia.gov/electricity/gridmonitor/about";

const day = (t: string) => new Date(t).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
const monthName = (m: string) => new Date(`${m}-15T12:00:00Z`).toLocaleDateString("en-GB", { month: "long", timeZone: "UTC" });
const n1 = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
const gap = (v: number) => (v < 0 ? `${n1(-v)} percent less` : `${n1(v)} percent more`);

/** The sentence beside California's CO2 rate of demand and what its hover says. */
export function caisoDemandRateWords(f: RateFile = CAISO_DEMAND_RATE): { words: string; why: string; year: number } {
  const lead = "ERW divides by EIA's demand, which in California counts the power batteries draw to charge.";
  const more = Math.round(f.eia_more_pct);
  const second = more >= 1 ? `EIA divides by electricity consumed and gets about ${more} percent more in ${f.year}.`
    : more <= -1 ? `EIA divides by electricity consumed and gets about ${-more} percent less in ${f.year}.`
      : `EIA divides by electricity consumed and gets about the same in ${f.year}.`;
  const lo = f.months.reduce((a, b) => (b.eia_more_pct < a.eia_more_pct ? b : a));
  const hi = f.months.reduce((a, b) => (b.eia_more_pct > a.eia_more_pct ? b : a));
  const read = f.workbook.retrieved_at ? `, as read on ${day(f.workbook.retrieved_at)}` : "";
  const why =
    `Over the ${f.hours.toLocaleString("en-US")} hours of ${f.year} the ERW's table holds, to ${day(f.last_hour)}: ${n1(f.erw_kg_per_mwh)} kg CO2 per MWh of EIA's demand, and ` +
    `${n1(f.eia_kg_per_mwh)} per MWh of what EIA's own workbook for California calls consumed electricity (generation by source plus imports less exports)${read}. ` +
    `The same CO2 on both sides, the hours weighted by their energy. By the month EIA's stands from ${gap(lo.eia_more_pct)} (${monthName(lo.month)}) to ${gap(hi.eia_more_pct)} (${monthName(hi.month)}).`;
  return { words: `${lead} ${second}`, why, year: f.year };
}
