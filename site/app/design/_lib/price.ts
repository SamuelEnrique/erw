// Chain 985 (sessions 33017 to 33019): the shapes of data/design985/price.json.
/** one hub of one day: real time every quarter hour (96), day-ahead every hour (24), USD/MWh, on the hub's own clock */
export type Hub = [number[], number[]];
export type Day = { day: string; hubs: Hub[] };
export type Rug = { days: (number | null)[][]; dearer: string };
/** entity, name, average, percent of hours below zero, percent above 200, mean day's swing, hours held, hours in the window */
export type Place = [string, string, number, number, number, number, number, number];
export type Cheap = { end_month: string; year: Place[]; month: Place[] };
export const GRID: Record<string, string> = { ercot: "ERCOT", caiso: "CAISO", spp: "SPP" };
export const usd = (v: number, d = 2) => `${v < 0 ? "-" : ""}$${(Math.round(Math.abs(v) * 10 ** d) / 10 ** d).toFixed(d)}`;
export const mean = (v: readonly number[]) => v.reduce((s, x) => s + x, 0) / v.length;
