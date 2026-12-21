// Energy Research Warehouse (ERW) site, session 30010 (chain 970): the shapes of data/datacenter/utility_filings.json and
// the words of the block that draws it (app/datacenters/UtilityFilings.tsx). No import, so tests read it alone.
export type Stage = "asked" | "in study" | "under agreement" | "in service";
export type FilingLine = {
  id: string; grid: string; company: string; state: string | null; stage: Stage; mw: number; filed: string; url: string;
  says: string; caution: string | null; unsure: string | null; one: boolean;
};
export type FilingsFile = {
  filed_from: string; filed_to: string; lines: FilingLine[]; parts: FilingLine[]; one_customer: string[]; several: string[]; not_signed: string[];
  rows: number; rows_not_sure: number; none_named: number;
};
export type RuleName = { id: string; utility: string; state: string; name: string; status: string; url: string };

export const STAGE_HEADS: Record<Stage, string> = { asked: "Asked for", "in study": "Being studied", "under agreement": "Signed", "in service": "On now" };
export const FILING_GRIDS: [string, string][] = [
  ["ercot", "ERCOT"], ["caiso", "CAISO"], ["spp", "SPP"], ["miso", "MISO"], ["pjm", "PJM"], ["nyiso", "NYISO"], ["isone", "ISO New England"],
  ["elsewhere", "Outside the seven grid markets"], ["across", "Across several grids"],
];
/** The words that name a filing's company in the rules file, for the companies of the gigawatt list; a company not here has no rule held. */
const IN_RULES: Record<string, string> = { "DTE Electric": "DTE Electric", "Kentucky Power": "Kentucky Power", "Consumers Energy": "Consumers Energy", NIPSCO: "Northern Indiana Public Service" };

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
/** "2026-11-05" as "November 2026". */
export const dayMonth = (iso: string) => `${MONTHS[Number(iso.slice(5, 7)) - 1]} ${iso.slice(0, 4)}`;

/** The large-load rules held for a line's company in its state. */
export function rulesOf(l: FilingLine, rules: RuleName[]): RuleName[] {
  const words = IN_RULES[l.company];
  const held = words ? rules.filter((r) => r.utility.includes(words) && (!l.state || r.state.split(", ").includes(l.state))) : [];
  // a special contract is one customer's: it stands beside that customer's figure only
  const customer = l.says.split(",")[0];
  return held.filter((r) => !r.name.startsWith("Special contract") || r.name.includes(customer));
}
/** A rule's name without its docket and parts: up to its first bracket or comma. */
export const shortRule = (name: string) => name.split(/ \(|, /)[0];
