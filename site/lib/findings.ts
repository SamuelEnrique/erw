// Energy Research Warehouse (ERW) site, session 170: Automated Analysis findings. The cards are JSON files the engine
// wrote (warehouse/analysis/findings/run_finding.py) into data/findings/, read here at build; the downloads sit in
// public/findings/. The catalogue (data/findings/catalogue.json) says what a person may ask for on /research.
import fs from "node:fs";
import path from "node:path";
import type { ChartSpec } from "./findingchart";

export type Callout = { label: string; before: { period: string; text: string }; after: { period: string; text: string }; unit: string };
export type EffectRow = { measure: string; coef_per_gw: number; se: number; p: number; n: number; r2: number };
export type Card = {
  id: string; card_id: string; title: string; kind: "visual" | "econometric"; subtitle: string;
  params: Record<string, string | number>; inputs_words: Record<string, string>;
  chart: ChartSpec; callouts: Callout[]; why: string; footnote: string; numbers: Record<string, number | string | null>;
  effect_table?: { columns: string[]; rows: EffectRow[]; in_words: string };
  placeholders?: { grid: string; words: string; text: string }[];
  source_line: string; tables: string[]; computed_at: string; method: string;
  downloads: { csv: string; python: string; stata: string }; csv_sha256: string;
  // session 181: a scanner draft (no paragraph, no downloads until a full card is written), a refused request (the
  // card says what is missing and draws nothing), and a second chart (the impact study's pre-period)
  draft?: boolean; refusal?: string; more_charts?: { title: string; spec: ChartSpec }[];
  rows?: Record<string, string | number | null>[]; csv_name?: string; do_file?: string; csv_header?: string[];
  scanner?: { version: string; rule: string; date: string; flag_id: string; strength: number; full_card?: { finding: string; params: Record<string, string | number> } | null };
  // session 233: a draft of the weekly hunt (warehouse/analysis/findings/hunt.py): the pattern, the region, the three
  // tests, the caption computed for LinkedIn and the names of its files (fetched one at a time at /internal/findings/file)
  hunt?: { pattern: string; module: string; region: string; region_words: string; why: string; caption: string; files: string[];
    tests: { name: string; passed: boolean; words: string }[] };
  // session 316: the publisher's own figure beside a scanner record of an EIA table (warehouse/analysis/findings/publisher_figure.py)
  publisher?: { source: string; period: string; value: number; unit: string; eia_value: number; eia_unit: string; url: string; read_at: string; ours: number | null; same: boolean };
  // session 361 (the data machine) wrote it, session 355 shows it: the round's claims with each claim's Benjamini-Hochberg
  // q-value (a library card: a q-value a claim of its own; a hunt draft: its trend's), Newey-West errors beside the card's
  // HC1, and a hunt draft's shape (one step against a straight line). Beside the card's figures, never one of them.
  statistics?: CardStatistics;
};
export type CardStatistics = {
  session?: number;
  // chain 795: a deep hunt's draft counts the whole hunt; not_held says why the count is not held, q_not_held why its q-value is not
  round?: { name?: string; not_held?: string; q_not_held?: string; families?: number; claims_tested: number | null; claims_passing: number | null; alpha?: number; method?: string; caveat?: string; claims_of_this_card?: number;
    q_bh?: Record<string, number> | number | null; p_trend?: number | null };
  newey_west?: { rows: { spec: string; label: string; numbers_key: string; coef: number; se_hc1: number; p_hc1: number; se_nw: number; p_nw: number; nw_lag: number; n: number }[]; rule?: string; words?: string };
  shape?: { step_better: boolean; break_year: number | string; before: number; after: number; words: string } | null;
};
export type CatalogueInput = { label: string; default: string | number; choices: (string | number)[]; words: Record<string, string> };
export type CatalogueEntry = { id: string; title: string; kind: string; tables: string[]; inputs: Record<string, CatalogueInput> };

const DIR = path.join(process.cwd(), "data", "findings");
export const METHOD = "/data/methods/automated_analysis_findings";
export const ORDER = ["batteries_lunch", "gas_sets_price", "queue_divorce", "peak_hour_moved", "who_rescues_whom", "negative_prices_west", "batteries_curtailment"]; // session 174: four more

ORDER.push("impact_study"); // session 181: impact of X on Y

/** Every card file, the default cards first in the engine's order, then the cards with chosen inputs. */
export function loadCards(): Card[] {
  if (!fs.existsSync(DIR)) return [];
  const cards = fs.readdirSync(DIR)
    .filter((f) => f.endsWith(".json") && f !== "catalogue.json")
    .map((f) => JSON.parse(fs.readFileSync(path.join(DIR, f), "utf8")) as Card);
  const rank = (c: Card) => (ORDER.indexOf(c.id) + 1 || 99) + (c.card_id === c.id ? 0 : 0.5);
  return cards.sort((a, b) => rank(a) - rank(b) || a.card_id.localeCompare(b.card_id));
}

export function loadCard(cardId: string): Card | null {
  const f = path.join(DIR, `${cardId}.json`);
  if (!/^[a-z0-9_.-]+$/i.test(cardId) || !fs.existsSync(f)) return null;
  return JSON.parse(fs.readFileSync(f, "utf8")) as Card;
}

export function loadCatalogue(): CatalogueEntry[] {
  const f = path.join(DIR, "catalogue.json");
  return fs.existsSync(f) ? (JSON.parse(fs.readFileSync(f, "utf8")) as CatalogueEntry[]) : [];
}

/** The ISO week (YYYY-Www, UTC) the next Sunday Roundup is written for: the week that holds today, Monday to Sunday. */
export function roundupWeek(now = new Date()): string {
  const d = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate()));
  const day = d.getUTCDay() || 7;
  d.setUTCDate(d.getUTCDate() + 4 - day);
  const y0 = new Date(Date.UTC(d.getUTCFullYear(), 0, 1));
  const w = Math.ceil(((d.getTime() - y0.getTime()) / 86400000 + 1) / 7);
  return `${d.getUTCFullYear()}-W${String(w).padStart(2, "0")}`;
}

/** A card's chosen inputs in human words: "ERCOT North Hub, from 2019", not "HB_NORTH". */
export function inputWords(card: Card): string {
  return Object.values(card.inputs_words).join(", ");
}

export { PARAM_WORDS, paramWords } from "./findingwords";

// Session 182: three cards more. The two five-grid cards take the place of the single-grid cards they supersede in the
// list, the hourly curtailment card stands beside the daily one, and a superseded card moves to the end of the list:
// it stays drawn and reachable at its own address (nothing a page shows is dropped). Added lines only.
export const SUPERSEDED: Record<string, string> = { batteries_lunch: "batteries_lunch_grids", peak_hour_moved: "peak_hour_grids" };
for (const [oldId, newId] of Object.entries(SUPERSEDED)) ORDER.splice(ORDER.indexOf(oldId), 1, newId);
ORDER.splice(ORDER.indexOf("batteries_curtailment") + 1, 0, "batteries_curtailment_hourly");
ORDER.push(...Object.keys(SUPERSEDED));
