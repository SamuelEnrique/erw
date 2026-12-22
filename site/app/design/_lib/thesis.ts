// Chain 985 (session 33002): what the three Thesis Builder directions share. The figures are data/design985/thesis.json's
// (docs/state/c985/tools/design_thesis_data.py): real series, whole, and the builder's own narrowing of its catalog, run
// with no model. Each sentence below is written here from the series' own values; none is quoted from a report.
export type Niche = {
  id: string; niche: string; words: string[]; hits: number[]; kept: number[]; shares: number; rank: number; picked: number;
  titles: { title: string; table: string; span: string }[]; table: string; entity: string; variable: string; from: string; to: string; unit: string; value: number[];
};
export type Catalog = { series: number; tables: number; bands: (string | number)[][] };

const MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const monthAt = (n: Niche, i: number) => { const k = Number(n.from.slice(5, 7)) - 1 + i, y = Number(n.from.slice(0, 4)) + Math.floor(k / 12); return `${y}-${String((k % 12) + 1).padStart(2, "0")}`; };
export const words = (ym: string) => `${MONTH[Number(ym.slice(5, 7)) - 1]} ${ym.slice(0, 4)}`;
export const n0 = (v: number) => Math.round(v).toLocaleString("en-US");

/** What each series measures, after the method notes generation_mix and curtailment. */
export const SAYS: Record<string, { who: string; did: string; of: string; what: string; source: string; method: string }> = {
  solar: { who: "US solar plants", did: "made", of: "", what: "US net generation from solar, utility scale", source: "EIA, Electric Power Operational Data", method: "generation_mix" },
  nuclear: { who: "US reactors", did: "made", of: "", what: "US net generation from nuclear", source: "EIA, Electric Power Operational Data", method: "generation_mix" },
  wind: { who: "US wind farms", did: "made", of: "", what: "US net generation from wind", source: "EIA, Electric Power Operational Data", method: "generation_mix" },
  wires: { who: "California's grid operator", did: "cut", of: " of solar", what: "Solar output cut on CAISO, for local congestion or oversupply", source: "CAISO, its curtailment reports", method: "curtailment" },
};

/** MWh as the reader says it: TWh from a million up, GWh under that. One unit a series, set by its largest month. */
export function scale(n: Niche) {
  const big = Math.max(...n.value) >= 1e6, by = big ? 1e6 : 1e3;
  return { by, unit: big ? "TWh" : "GWh", say: (v: number) => (v / by).toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 }) };
}

export function readings(n: Niche) {
  const v = n.value, last = v.length - 1, peak = v.indexOf(Math.max(...v)), change = 100 * (v[last] / v[last - 12] - 1);
  const year = v.slice(-12).reduce((a, x) => a + x, 0);
  return { last, peak, change, year, more: change >= 0 ? "more" : "less" };
}
