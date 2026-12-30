// Chain 985 (sessions 33009 to 33011): what the Storage, Curtailment and Queues directions read from data/design985/infra.json.
const M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const MONTHS = M;
export const ym = (s: string) => `${M[Number(s.slice(5, 7)) - 1]} ${s.slice(0, 4)}`;
export const n0 = (v: number) => Math.round(v).toLocaleString("en-US");
export const hour = (h: number) => (h === 0 ? "midnight" : h === 12 ? "noon" : `${h % 12} ${h < 12 ? "a.m." : "p.m."}`);
export type Fleet = { months: string[]; grids: { id: string; name: string; mw: (number | null)[]; mwh: (number | null)[] }[] };
export type Waste = { years: Record<string, { months: number; days: number; solar: number[]; wind: number[] }>; share: Record<string, Record<string, [number, number, number]>> };
export type Queue = { vintage: string; past: [number, number]; min: [number, number]; techs: string[]; not_comparable: Record<string, string>; views: Record<string, { years: Record<string, number[]>; on: Record<string, [number | null, number]>; past: Record<string, number | null> }> };
export const GRIDS = [["us", "the whole US"], ["caiso", "California"], ["ercot", "Texas"], ["pjm", "PJM"], ["miso", "MISO"], ["spp", "SPP"], ["nyiso", "New York"], ["isone", "New England"], ["west", "The rest of the West"], ["southeast", "The Southeast"]] as const;
export const TECHS = [["all", "any kind of plant"], ["solar", "solar"], ["solar_battery", "solar with a battery"], ["battery", "batteries"], ["wind", "wind"], ["gas", "gas"]] as const;
