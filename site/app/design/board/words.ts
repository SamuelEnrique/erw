// Chain 1001 (session 43700): how the price board writes a price, a change and a day. Nothing here holds a figure.
export type Move = [pct: number | null, change: number, from: string];
export type Row = { id: string; g: string; l: string; a: string; u: string; f: "D" | "W" | "M" | "Q"; s: number; t: string; v: number; b: number; w?: Move; m?: Move; y?: Move; lo?: number; hi?: number; av?: number; fx?: string; tg?: Record<string, string>; sp?: [string, number[], number[]]; on?: [day: string, v: number, week: number | null, year: number | null] };
export type Open = Omit<Row, "id" | "sp" | "tg" | "on" | "lo" | "hi" | "av"> & { nw?: [string, number][] };
export const DAY = 86_400_000;
const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const dayOf = (t: string) => Date.parse(`${t.slice(0, 10)}T00:00:00Z`) / DAY;
/** "22 December", or "September" of a monthly price; the year only when it is not the board's own. */
export function when(t: string, f: string, built: string, short = false) {
  const [y, m, d] = t.split("-").map(Number), mon = short ? MON[m - 1].slice(0, 3) : MON[m - 1], yr = y === Number(built.slice(0, 4)) ? "" : ` ${y}`;
  return f === "M" || f === "Q" ? `${mon}${yr}` : `${d} ${mon}${yr}`;
}
/** Past these many days a price is old for its kind, and the page says so by its date. */
export const old = (r: { t: string; f: string }, built: string) => dayOf(built) - dayOf(r.t) > ({ D: 10, W: 24, M: 215, Q: 215 } as Record<string, number>)[r.f];
const UNIT: Record<string, string> = { "USD/MWh": "a megawatt-hour", "USD/bbl": "a barrel", "USD/gal": "a gallon", "USD/MMBtu": "a million Btu", "USD/Mcf": "a thousand cubic feet", "USD/lb": "a pound", "USD/t": "a metric ton", "USD/short ton": "a short ton", "USD/t CO2e": "a metric ton of CO2", "USD/MW-hour": "a megawatt for an hour", percent: "a year", "MMBtu/MWh": "million Btu a megawatt-hour", Bcf: "billion cubic feet", MMcf: "billion cubic feet", MW: "megawatts", cents: "a kilowatt-hour" };
export const unitOf = (r: { g: string; u: string }) => (r.g === "retailpower" ? "cents" : r.u);
export const unitWords = (u: string) => (UNIT[u] ?? u).replace(/^a /, "a\u00a0");
/** A retail power price is written in cents a kilowatt-hour, as a bill is, and a flow of gas in billions of cubic feet: the same figure, its point moved. */
export const scale = (u: string) => (u === "cents" ? 0.1 : u === "MMcf" ? 0.001 : 1);
export function say(x: number, u: string) {
  const v = x * scale(u), a = Math.abs(v), sign = v < 0 ? "\u2212" : "";
  if (u === "percent") return `${v.toFixed(2)}%`;
  if (u === "cents") return `${sign}${a.toFixed(1)}\u00a2`;
  if (u === "Bcf" || u === "MW") return `${sign}${Math.round(a).toLocaleString("en-US")}`;
  if (u === "MMcf" || u === "MMBtu/MWh") return `${sign}${a.toFixed(1)}`;
  const d = a >= 1000 ? 0 : 2;
  return `${sign}$${a.toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d })}`;
}
/** A change: percent where the price it is counted from is above zero; a rate's change is in points. */
export function move(m: Move | undefined, u: string) {
  if (!m) return "";
  if (u === "percent") return `${m[1] < 0 ? "\u2212" : "+"}${Math.abs(m[1]).toFixed(2)}`;
  if (m[0] === null) return "";
  const p = Math.abs(m[0]), s = p >= 99.95 ? Math.round(p).toLocaleString("en-US") : p.toFixed(1);   // pass 8: one rule, a tenth of a percent, so that +9.0% does not stand beside +21%
  return `${p < 0.05 ? "" : m[0] < 0 ? "\u2212" : "+"}${s}%`;
}
/** A price that is itself a difference (a spread, a margin, a gap): percent of a figure near zero says nothing, so its change is told in dollars. */
export const isGap = (r: { l: string }) => /\b(less|minus|crack|against)\b/i.test(r.l);
export const step = (m: Move | undefined, u: string) => (m ? `${m[1] < 0 ? "\u2212" : "+"}${say(Math.abs(m[1]), u)}` : "");
