// Chain 985 (sessions 33022 to 33024): the shapes of data/design985/money.json.
/** month, mean price, days of prices */
export type Month = [string, number, number];
export type Award = { m: string; fleet: number; model: number; parts: number[]; mw: number; usd: number; n: number };
/** technology, state, then the jobs of 100 MW: construction on site, supply chain, induced; operations the same three */
export type Jobs = Record<string, Record<string, number[]>>;
export const FULL = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const monthOf = (m: string) => `${FULL[Number(m.slice(5, 7)) - 1]} ${m.slice(0, 4)}`;
export const TECH: Record<string, string> = { land_based_wind: "Wind", utility_pv: "Solar", natural_gas: "Gas", geothermal: "Geothermal", coal: "Coal", biopower: "Wood and waste", csp_trough: "Solar heat" };
export const PLACES: [string, string][] = [["tx", "Texas"], ["ca", "California"], ["ny", "New York"], ["fl", "Florida"], ["ia", "Iowa"], ["oh", "Ohio"], ["va", "Virginia"], ["wy", "Wyoming"], ["us", "The whole country"]];
