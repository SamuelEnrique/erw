// Chain 1010 (ECO-02): what the energy mix's average day says beside California's chart about natural gas.
//
// The view draws California from EIA's file (Form EIA-930) for every month before the join but the months of the hydro
// gap. From CAISO_REBUILT_FROM to the join EIA's natural gas for California also held geothermal and biomass plants and
// battery charging (docs/methods/eia930_caiso_break.md), so gas reads too high in those periods; before that, gas's
// share of EIA's total stands some points above its share of CAISO's own supply. data/mix_caiso_own.json
// (warehouse/derived/mix_caiso_own_shares.py) holds gas's share on CAISO's own supply for each year of the page's own
// file, over the months that file holds. Nothing is computed here and no figure or day is typed: this chooses and
// words. The chart and the table keep EIA's figures; reading CAISO's own supply there is for the owner to rule on.
import ownJson from "@/data/mix_caiso_own.json";
import { CAISO_REBUILT_FROM, caisoLastEiaDay, caisoRebuiltDay } from "@/lib/caisoJoin";

export type OwnYear = {
  months: number; first_month: string; last_month: string; named: string; hours: number; hours_in_months: number;
  page_side: string; page_natural_gas_share_pct: number; natural_gas_share_pct: number;
};
export type OwnFile = { built: string; page_file_built: string; years: Record<string, OwnYear> };
export const CAISO_OWN = ownJson as unknown as OwnFile;

const n1 = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
/** The Pacific month the span starts in, "2023-12". */
const spanMonth = () => new Date(Date.parse(CAISO_REBUILT_FROM)).toLocaleDateString("en-CA", { year: "numeric", month: "2-digit", timeZone: "America/Los_Angeles" }).slice(0, 7);

/** The sentence for one period of California's (a year "2025" or a month "2024-06") whose side is `side` and whose share
 *  of natural gas on the page is `here`, or null where there is nothing to say: a period on CAISO's own data, a period
 *  of two sources, or one the file does not hold.
 *    counted  the period lies in the span: EIA's gas held other plants and charging, with gas's share on CAISO's own
 *             supply for each whole period of the span the file holds
 *    total    a year on EIA's file before the span: the two shares side by side, and no cause claimed */
export function caisoGasWords(period: string, side: string | undefined, here: number | undefined, own: OwnFile = CAISO_OWN): { kind: "counted" | "total"; words: string } | null {
  if (side !== "eia930") return null;
  const from = spanMonth();
  const first = period.length === 7 ? period : `${period}-01`;
  if (first >= from) {
    const ys = Object.values(own.years).filter((r) => r.page_side === "eia930" && r.first_month >= from);
    if (!ys.length) return null;
    const list = ys.map((r, i) => `${i ? (i === ys.length - 1 ? " and " : ", ") : ""}${n1(r.natural_gas_share_pct)} percent ${i ? "" : "of generation "}in ${r.named}`).join("");
    return { kind: "counted", words: `California's natural gas reads too high here from ${caisoRebuiltDay()} to ${caisoLastEiaDay()}, because EIA's file counted geothermal and biomass plants and battery charging as gas. On CAISO's own supply gas made ${list}.` };
  }
  const r = period.length === 4 ? own.years[period] : undefined;
  if (!r || r.page_side !== "eia930" || here === undefined) return null;
  const tail = r.last_month >= from ? ` From ${caisoRebuiltDay()} EIA's file also counted geothermal and biomass plants and battery charging as gas.` : "";
  return { kind: "total", words: `In ${r.named} natural gas is ${n1(here)} percent of generation here, on EIA's file. On CAISO's own supply gas made ${n1(r.natural_gas_share_pct)} percent.${tail}` };
}
