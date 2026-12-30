// Chain 985 (session 33008): what the two price board directions read from data/design985/board.json.
export type Move = { t: string; v: number; ch: number; pct: number | null };
export type Row = { id: string; name: string; where: string; unit: string; freq: string; last: { t: string; v: number }; moves: Record<string, Move | null>; range: { lo: number; hi: number; n: number; pos: number }; days: string[]; v: number[]; source: string };
const M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const day = (iso: string) => `${Number(iso.slice(8, 10))} ${M[Number(iso.slice(5, 7)) - 1]}`;
export const shift = (iso: string, d: number) => new Date(Date.parse(`${iso}T00:00:00Z`) + d * 86400000).toISOString().slice(0, 10);
export const gap = (a: string, b: string) => Math.round((Date.parse(`${b.slice(0, 10)}T00:00:00Z`) - Date.parse(`${a.slice(0, 10)}T00:00:00Z`)) / 86400000);
/** the place in `days` of the last value on or before `iso`, or -1 */
export const upTo = (r: Row, iso: string) => { let k = -1; for (let i = 0; i < r.days.length && r.days[i] <= iso; i += 1) k = i; return k; };
export const show = (v: number, unit: string) => (unit === "Bcf" ? Math.round(v).toLocaleString("en-US") : v.toLocaleString("en-US", { minimumFractionDigits: unit === "USD/gal" ? 3 : 2, maximumFractionDigits: unit === "USD/gal" ? 3 : 2 }));
/** how late a row is on the day the board was built, or null while its feed is on time */
export const late = (r: Row, built: string) => { const g = gap(r.last.t, built); return g > (r.freq === "W" ? 18 : 10) ? g : null; };
export const NUM = ["None", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen"];
