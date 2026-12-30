// Chain 985 (sessions 33031 to 33036): the shapes of data/design985/next.json.
/** percent errors of ours, the operator's and yesterday repeated: the last two years, by month and by clock hour */
export type Score = Record<string, { two: (number | null)[]; months: string[]; month: (number | null)[][]; hour: (number | null)[][] }>;
/** by grid: its trade with each neighbour by hour, MW; positive = the grid sends it out */
export type NetW = Record<string, { grid: string; with: Record<string, (number | null)[]> }>;
/** hub, name, grid, mean day-ahead price by month, and by month and hour */
export type Bill = [string, string, string, number[], number[][]];
/** by queue and entry year: entered, running, withdrawn */
export type Built = Record<string, Record<string, [number, number, number]>>;
export const GRID: Record<string, string> = { CISO: "California", ERCO: "Texas", SWPP: "The Plains", MISO: "The Midwest", PJM: "The Mid-Atlantic", NYIS: "New York", ISNE: "New England" };
export const NEAR: Record<string, string> = { AZPS: "Arizona", BANC: "Sacramento", BPAT: "Bonneville", CEN: "Mexico", IID: "Imperial Valley", LDWP: "Los Angeles", NEVP: "Nevada", PACW: "Oregon", SRP: "Phoenix", TIDC: "Turlock", WALC: "Lower Colorado", HQT: "Quebec", NBSO: "New Brunswick", AECI: "Missouri co-ops", IESO: "Ontario", LGEE: "Kentucky", MHEB: "Manitoba", SIKE: "S. Illinois", SOCO: "Southern Co.", SPA: "Ozark dams", TVA: "Tennessee", CPLE: "E. Carolinas", CPLW: "Asheville", DUK: "Duke", BHBA: "Black Hills", EPE: "El Paso", PNM: "New Mexico", PSCO: "Colorado", SPC: "Saskatchewan", ...GRID };
export const QUEUE: Record<string, string> = { ercot: "Texas", caiso: "California", spp: "The Plains", miso: "The Midwest", pjm: "The Mid-Atlantic", nyiso: "New York", isone: "New England", west: "The rest of the West", southeast: "The Southeast" };
/** hour i of the week that starts at `from` (UTC), said in Eastern standard time */
export const when = (from: string, i: number) => { const d = new Date(Date.parse(from) + (i - 5) * 3600000), h = d.getUTCHours(); return { day: ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][d.getUTCDay()], date: `${d.getUTCDate()} December`, hour: h === 0 ? "midnight" : h === 12 ? "noon" : h < 12 ? `${h} a.m.` : `${h - 12} p.m.` }; };
export const gw = (v: number) => (Math.abs(v) >= 9950 ? Math.round(Math.abs(v) / 1000).toString() : (Math.abs(v) / 1000).toFixed(1));
export const lower = (n: string) => n.replace(/^The /, "the ");
