// Chain 985 (sessions 33061 to 33064): the shapes of data/design985/last.json (docs/state/c985/tools/design_last_data.py).
export type Part = string | [number, string];
export type Sheet = { edition: string; title: string; slug: string; questions: { id: string; tables: string[]; q: string; answer: Part[]; why: string }[] };
export type Mix = Record<string, { from: string; to: string; twh: number; share: Record<string, number> }>;
export type DemoData = { battery: Record<string, { from: string; to: string; usd: number }>; net: { from: string; mw: number[] }; off: { step: number; from: string; to: string; grids: Record<string, number[]> } };
/** a figure of a worked answer as the sheet prints it */
export const figure = ([v, u]: [number, string]) => { const n = Math.abs(v) >= 1000 ? Math.round(v).toLocaleString("en-US") : v.toLocaleString("en-US", { maximumFractionDigits: Math.abs(v) < 1 ? 2 : 1 }); return u === "%" ? `${n} percent` : `${n} ${u.replace("CO2/MWh", "CO2 a MWh")}`; };
/** the figures of an answer, in the order it says them */
export const figs = (a: Part[]) => a.filter((p): p is [number, string] => typeof p !== "string");
export const SOURCE: [string, string, string][] = [["natural_gas", "gas", "#A89B88"], ["coal", "coal", "#2E2D29"], ["nuclear", "nuclear", "#6B5E7A"], ["hydro", "water", "#4F7C8A"], ["wind", "wind", "#8FB0A4"], ["solar", "sun", "#D9A441"], ["other", "other", "#E3DACA"]];
