// Chain 985 (sessions 33050 to 33055): the shapes of data/design985/askrows.json, final.json and tables.json.
export type Told = { id: string; q: string; a: string; asked: string; refusal: boolean; table?: string; start?: string; end?: string; figure?: string; now?: number; how?: string; step?: string; rows?: [string, number][] };
export type Val = string | { v: number; u: string };
export type Lesson = { slug: string; title: string; line: string; minutes: number; n: number; q: string; answer: Val[]; steps: Val[][]; why: string };
export type TourStop = { href: string; title: string; seconds: number; line: string; fig?: string; says?: string };
/** publisher, and by license: how many sources and the first two by name */
export type Who = [string, [string, number, string[]][]];
export type Sources = { n: number; by: Record<string, number>; who: Who[] };
/** table, what a row is, subject, first year, last year, rows */
export type Table = [string, string, string, string, string, number];
export const n0 = (v: number) => Math.round(v).toLocaleString("en-US");
export const val = (p: Val) => (typeof p === "string" ? p : `${Math.abs(p.v) >= 1000 ? n0(p.v) : Number(p.v.toFixed(2))}${p.u.trim() ? (p.u === "%" ? " percent" : ` ${p.u.trim()}`) : ""}`);
const BIG = new Set("us eia eia930 caiso ercot spp noaa epa doe ferc lng ppa dam rtm hsl ba da rt uk eu nrc co2 ghg afdc usgs bls bea faa aer aeso cfe ieso ons nve cftc sec phmsa wti rin eqr lmp lcoe pv mw".split(" "));
/** a table's name as words, its short names in capitals */
export const plain = (t: string) => { const w = t.split("_").map((x) => (BIG.has(x) ? x.toUpperCase() : x)); w[0] = w[0][0].toUpperCase() + w[0].slice(1); return w.join(" "); };
/** What each of ERCOT's stored questions is called for short, and its figure in a sentence. */
export const TOLD: Record<string, { short: string; unit: string; line: string }> = {
  "s302:q01": { short: "The peak price in 2024", unit: "USD a MWh", line: "In 2024, power in the busy hours cost" },
  "s302:q02": { short: "The price in July 2025", unit: "USD a MWh", line: "In July 2025, Texas power cost" },
  "s302:q04": { short: "Scarcity in South Texas in 2023", unit: "intervals", line: "In 2023, the South hub ran short in" },
  "s302:q05": { short: "Carbon in January 2025", unit: "kg of CO2", line: "In January 2025, a MWh used in Texas carried" },
  "s302:q27": { short: "The price in July 2027", unit: "", line: "" },
};
