// Chain 985 (sessions 33025 to 33030): the shapes of data/design985/where.json.
/** a year's shares, percent: coal, gas, nuclear, hydro, wind, solar, other; then the total, TWh */
export type States = Record<string, { name: string; years: Record<string, number[]> }>;
/** by the last month of twelve: homes, businesses, factories, all; TWh */
export type Sales = Record<string, Record<string, (number | null)[]>>;
/** id, name, grid, then hours below zero and hours held, [month][hour] */
export type Spare = [string, string, string, number[][], number[][]];
/** id, name, grid, [month, mean price, mean congestion], by year [mean price, mean congestion, hours] */
export type Jam = [string, string, string, [string, number | null, number | null][], Record<string, [number, number, number]>];
export type Line = [string, string, string, number, number, number];
/** by region: the carbon-free share by month and clock hour, of November 2019, and of November 2026, percent */
export type Clean = Record<string, { name: string; months: Record<string, number[]>; then: number | null; now: number | null }>;
export type Trade = [string, string, number, number][];
export const FUELS: [string, string][] = [["Coal", "#2E2D29"], ["Gas", "#A39C8D"], ["Nuclear", "#6B5E7A"], ["Water", "#3F6C86"], ["Wind", "#7FA88B"], ["Solar", "#D9A441"], ["Oil and other", "#8C1515"]];
export const REGION: Record<string, string> = { CAL: "California", CAN: "Canada", CAR: "The Carolinas", CENT: "The Plains", FLA: "Florida", MEX: "Mexico", MIDA: "The Mid-Atlantic", MIDW: "The Midwest", NE: "New England", NW: "The Northwest", NY: "New York", SE: "The Southeast", SW: "The Southwest", TEN: "Tennessee", TEX: "Texas" };
export const FULL = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
/** the states as tiles: row, column */
export const TILE: Record<string, [number, number]> = { ak: [0, 0], me: [0, 10], vt: [1, 9], nh: [1, 10], wa: [2, 0], id: [2, 1], mt: [2, 2], nd: [2, 3], mn: [2, 4], il: [2, 5], wi: [2, 6], mi: [2, 7], ny: [2, 8], ri: [2, 9], ma: [2, 10], or: [3, 0], nv: [3, 1], wy: [3, 2], sd: [3, 3], ia: [3, 4], in: [3, 5], oh: [3, 6], pa: [3, 7], nj: [3, 8], ct: [3, 9], ca: [4, 0], ut: [4, 1], co: [4, 2], ne: [4, 3], mo: [4, 4], ky: [4, 5], wv: [4, 6], va: [4, 7], md: [4, 8], de: [4, 9], az: [5, 1], nm: [5, 2], ks: [5, 3], ar: [5, 4], tn: [5, 5], nc: [5, 6], sc: [5, 7], dc: [5, 8], ok: [6, 3], la: [6, 4], ms: [6, 5], al: [6, 6], ga: [6, 7], hi: [7, 0], tx: [7, 3], fl: [7, 8] };
