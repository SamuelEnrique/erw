// Chain 985 (session 33005): what the two Datacenters directions read from data/design985/datacenter.json.
export type Year = { year: number; mean: number; held: number; months: number; of: number; over100: number };
export type Dc = { grid: string; place: string; name: string; from: string; to: string; held: number; mean: number; years: Year[]; off: number[]; dearest: number[]; top: number; table: string[] };
export const PLACES: { id: "ercot" | "caiso" | "spp"; say: string; long: string }[] = [
  { id: "ercot", say: "North Texas", long: "ERCOT's North load zone" }, { id: "caiso", say: "Southern California", long: "CAISO's SP15 hub" }, { id: "spp", say: "the northern Plains", long: "SPP's North hub" },
];
const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const ym = (s: string) => `${MON[Number(s.slice(5, 7)) - 1]} ${s.slice(0, 4)}`;
export const usd = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
export const mil = (v: number) => (v >= 1e9 ? `${usd(v / 1e9)} billion` : `${usd(v / 1e6)} million`);
/** a size typed by a reader: between 1 and 5,000 MW, or null while it is not one */
export const size = (s: string) => { const v = Number(s.replace(/,/g, "")); return s.trim() !== "" && Number.isFinite(v) && v >= 1 && v <= 5000 ? v : null; };
