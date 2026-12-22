// Chain 985 (sessions 33037 to 33042): the shapes of data/design985/more.json.
/** battery MW still running, by the end of each year; planned: year, MW, of it under construction */
export type Store = { years: string[]; us: number[]; planned: [string, number, number][]; mwh: number; states: Record<string, number[]>; names: Record<string, string>; vintage: string };
/** by grid: MW, owners, the largest twelve, and the share of the first n owners in percent */
export type Own = Record<string, { mw: number; n: number; top: [string, number][]; run: number[] }>;
/** owner, active MW, by kind, MW by status, active MW by entry year, states; and by state: name, active MW, entries, percent of people outside the grids */
export type Outq = { owners: [string, number, Record<string, number>, Record<string, number>, Record<string, number>, string[]][]; states: Record<string, [string, number, number, number, boolean, number]>; total: number; n: number };
/** company, stage, MW, filed, what it says, what to mind, grid, address */
export type Load = [string, string, number, string, string, string, string, string];
export type Ind = { years: string[]; fuel: Record<string, number[]>; made: [string, number, number | null][] };
/** id, who published, value and unit as printed, Wh, what it measures, of what, date, page, address */
export type Ai = [string, string, number, string, number, string, string, string, string, string];
export const WHO: Record<string, string> = { BPA: "Bonneville Power", PacifiCorp: "PacifiCorp", APS: "Arizona Public Service", NVE: "NV Energy", SOCO: "Southern Company", LADWP: "Los Angeles Water and Power", Duke: "Duke Energy", PSCo: "Public Service of Colorado", TVA: "Tennessee Valley Authority", FPL: "Florida Power & Light", TSGT: "Tri-State", PNM: "Public Service of New Mexico" };
export const HAS: Record<string, string> = { us: "The country", ercot: "Texas", caiso: "California", outside_isos: "Outside the seven grids", miso: "The Midwest", spp: "The Plains", isone: "New England", nyiso: "New York", pjm: "The Mid-Atlantic" };
export const n0 = (v: number) => Math.round(v).toLocaleString("en-US");
export const g1 = (mw: number) => (mw >= 9950 ? n0(mw / 1000) : (mw / 1000).toFixed(1));
