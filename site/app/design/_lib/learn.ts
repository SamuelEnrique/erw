// Chain 985 (sessions 33043 to 33048): the shapes of data/design985/learn.json.
export type Hub = { first: string; last: string; da: (number | null)[]; rt: (number | null)[] };
/** by grid and heat rate (6.5, 7, 8): percent of hours below a gas plant's fuel cost, by year */
export type Gas = { years: string[]; computed: string; of: Record<string, Record<string, (number | null)[]>> };
/** by place: the load-weighted real-time price of September 2026, USD a MWh */
export type Whole = Record<string, number>;
export type Fleet = Record<string, { name: string; parent: string; mw: number; plants: number; planned: number; states: string[]; fuel: Record<string, number>; years: Record<string, number> }>;
/** by state: records, by month, by body, and the newest: date, body, kind, title, address */
export type Pol = Record<string, { n: number; month: Record<string, number>; body: Record<string, number>; new: [string, string, string, string, string][] }>;
/** id, title, publisher, first day, last day, status, resolution, what the ERW does, tables */
export type Fault = [string, string, string, string, string, string, string, string, number];
export const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const dayOf = (d: string) => `${Number(d.slice(8, 10))} ${MON[Number(d.slice(5, 7)) - 1]}`;
export const plus = (d: string, n: number) => new Date(Date.parse(`${d}T00:00:00Z`) + n * 86400000).toISOString().slice(0, 10);
export const usd = (v: number) => `${v < 0 ? "-" : ""}$${Math.abs(v).toFixed(2)}`;
export const CO: Record<string, string> = { "Florida Power & Light Co": "Florida Power & Light", "Tennessee Valley Authority": "Tennessee Valley Authority", "Duke Energy Carolinas, LLC": "Duke Energy Carolinas", "Constellation Nuclear": "Constellation Nuclear", "Georgia Power Co": "Georgia Power", "Virginia Electric & Power Co": "Dominion Energy Virginia", "Alabama Power Co": "Alabama Power", "U S Bureau of Reclamation": "Bureau of Reclamation", "Duke Energy Progress - (NC)": "Duke Energy Progress", "RWE Americas, LLC": "RWE Americas" };
export const BURN: [string, string, string][] = [["gas", "Gas", "#A39C8D"], ["coal", "Coal", "#2E2D29"], ["nuclear", "Nuclear", "#6F5F8D"], ["hydro", "Water", "#33658A"], ["wind", "Wind", "#7FA48C"], ["solar", "Solar", "#D9A441"], ["storage", "Batteries", "#8C1515"], ["oil", "Oil", "#8A6A3B"], ["other", "Other", "#D8CFBF"]];
export const BODY: Record<string, string> = { FERC: "Federal Energy Regulatory Commission", NRC: "Nuclear Regulatory Commission", DOE: "Department of Energy", EPA: "Environmental Protection Agency", BLM: "Bureau of Land Management", CPUC: "California Public Utilities Commission", BOEM: "Bureau of Ocean Energy Management", OSMRE: "Office of Surface Mining" };
