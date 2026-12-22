// Chain 985 (sessions 33012 to 33014): the shapes of data/design985/who.json and map.json.
export type Policy = { built: string; records: number; all_records: number; first: string; ahead: [string, string, string, string, string, string][]; months: string[]; lanes: string[]; cells: Record<string, Record<string, number>>; last: Record<string, [string, string, string, string][]> };
export type Firms = { built: string; listed: number; runs: number; mw: number; half: number; top: [string, number][]; cards: [string, string, string, string[], number, number, number, number, number][] };
/** a mark: x, y, technology, 1 when it is not open yet, year, MW */
export type Mark = [number, number, number, number, number, number];
export type Plants = { vintage: string; techs: string[]; tally: { units: number; mw: number }[]; notDrawn: { units: number; mw: number }; marks: Mark[]; coming: [string, string, number][] };
const D = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const addDays = (iso: string, n: number) => { const d = new Date(`${iso}T00:00:00Z`); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
export const sayDay = (iso: string) => { const d = new Date(`${iso}T00:00:00Z`); return `${D[d.getUTCDay()]} ${d.getUTCDate()} ${M[d.getUTCMonth()]}`; };
