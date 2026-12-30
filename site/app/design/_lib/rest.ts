// Chain 985 (sessions 33056 to 33060): the shapes of the last pages' figures (docs/state/c985/tools/design_rest_data.py) and a few words for days and hours.
export type Hour = [number, number, number, number, number, number];   // hour, used, predicted, lowest, highest, an alert hour (1)
export type Alert = { day: string; cut: number; lo: number; hi: number; temp: number; from: number; to: number; h: Hour[] };
export type Flex = { pool: { pooled_reduction_mw: number; oos_rmse_mw: number; oos_days: number }; days: Alert[]; held: [string, number, number][] };
export type Cond = { first: string; last: string; recent: (string | number | null)[][]; peaks: [string, number | null, number][] };
export type Place = { run: number[]; plan: number[]; mw: number; mwh: number | null; planned: number; units: number };
export type Region = { day: [number, number, number, number]; low: [number, number, number, number]; all: number };
export type Storm = { id: string; title: string; start: string; end: string; t0: string; n: number; regions: Record<string, Region> };
export type Storms = { names: Record<string, string>; events: Storm[]; elliott: { t0: string; n: number; pct: Record<string, (number | null)[]>; mw: Record<string, (number | null)[]>; usual: Record<string, (number | null)[]> } };
export const nf = (v: number) => Math.round(v).toLocaleString("en-US");
const M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], W = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
/** "2026-12-18" as "18 December", with its year when asked */
export const dayOf = (s: string, year = false) => `${Number(s.slice(8, 10))} ${M[Number(s.slice(5, 7)) - 1]}${year ? ` ${s.slice(0, 4)}` : ""}`;
export const monthOf = (s: string) => `${M[Number(s.slice(5, 7)) - 1]} ${s.slice(0, 4)}`;
export const clock = (h: number) => (h % 24 === 0 ? "midnight" : h % 24 === 12 ? "noon" : `${h % 12} ${h % 24 < 12 ? "a.m." : "p.m."}`);
/** the hour that begins `i` hours after `t0`, on a clock `off` hours from UTC */
export const hourOf = (t0: string, i: number, off: number) => { const d = new Date(Date.parse(t0) + (i + off) * 3600_000); return { week: W[d.getUTCDay()], day: `${d.getUTCDate()} ${M[d.getUTCMonth()]}`, h: d.getUTCHours() }; };
export const STATE: Record<string, string> = { AL: "Alabama", AK: "Alaska", AZ: "Arizona", AR: "Arkansas", CA: "California", CO: "Colorado", CT: "Connecticut", DE: "Delaware", DC: "Washington, D.C.", FL: "Florida", GA: "Georgia", HI: "Hawaii", ID: "Idaho", IL: "Illinois", IN: "Indiana", IA: "Iowa", KS: "Kansas", KY: "Kentucky", LA: "Louisiana", ME: "Maine", MD: "Maryland", MA: "Massachusetts", MI: "Michigan", MN: "Minnesota", MS: "Mississippi", MO: "Missouri", MT: "Montana", NE: "Nebraska", NV: "Nevada", NH: "New Hampshire", NJ: "New Jersey", NM: "New Mexico", NY: "New York", NC: "North Carolina", ND: "North Dakota", OH: "Ohio", OK: "Oklahoma", OR: "Oregon", PA: "Pennsylvania", PR: "Puerto Rico", RI: "Rhode Island", SC: "South Carolina", SD: "South Dakota", TN: "Tennessee", TX: "Texas", UT: "Utah", VT: "Vermont", VA: "Virginia", WA: "Washington", WV: "West Virginia", WI: "Wisconsin", WY: "Wyoming" };
