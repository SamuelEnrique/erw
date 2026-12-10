// Energy Research Warehouse (ERW) site, chain 820, session 15003 (part B): the decision record.
//
// A decision record states a question, two options (place, MW and assumptions), and for each the dollars and the tons of
// CO2 of a stated period, their difference, and every table read with its publisher, license and the time it was read.
// Records are modeled under the stated assumptions; the carbon is at a balancing authority's average rate, not its
// marginal one; a difference is never called a saving, and no record says which option is better.
//
// A record a reader makes (the battery tab's "Record this comparison") is kept in that browser alone, under STORE, and
// never sent anywhere. The worked records come from site/data/decisions/worked.json (lib/decisionworked.ts).
// Method: docs/methods/decision_record.md. Nothing here reads the server, so the battery tab's client may import it.

export type TableRead = { table: string; publishers: string; license: string; status?: string; retrieved: string };
export type Option = {
  label: string;          // "A" or "B" with a short name
  place: string;          // a grid and a node, zone or hub
  mw: number;
  assumptions: string[];  // each one line, as stated
  usd: number | null;     // USD over the record's period; null with usdWhy
  usdWhy?: string;
  t: number | null;       // t CO2 over the record's period; null with tWhy
  tWhy?: string;
  rows?: [string, string][];  // further figures, each a label and its words (a wait, an NPV, a price per MWh)
};
export type DecisionRecord = {
  id: string;
  made: string;           // ISO time the record was made
  from: "worked" | "battery";
  question: string;
  period: string;         // the months the dollars and tons cover
  usdWords: string;       // what the dollars are
  tWords: string;         // what the tons are
  a: Option;
  b: Option;
  tables: TableRead[];
  page?: string;          // the address the record was made from, internal view
};

export const STORE = "erw.decisions.v1";
export const METHOD = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/decision_record.md";

/** B less A, or null when either is not held. */
export const difference = (a: number | null, b: number | null): number | null => (a === null || b === null ? null : b - a);

/** The records kept in this browser, newest first; an unreadable store reads as none. */
export function readStore(raw: string | null): DecisionRecord[] {
  if (!raw) return [];
  try {
    const v = JSON.parse(raw) as unknown;
    return Array.isArray(v) ? (v.filter((r) => r && typeof r === "object" && typeof (r as DecisionRecord).id === "string") as DecisionRecord[]) : [];
  } catch {
    return [];
  }
}
export function loadRecords(): DecisionRecord[] {
  if (typeof window === "undefined") return [];
  try { return readStore(window.localStorage.getItem(STORE)); } catch { return []; }
}
export function saveRecords(rs: DecisionRecord[]): boolean {
  try { window.localStorage.setItem(STORE, JSON.stringify(rs)); return true; } catch { return false; }
}
export function addRecord(r: DecisionRecord): boolean {
  return saveRecords([r, ...loadRecords().filter((x) => x.id !== r.id)]);
}
export function removeRecord(id: string): boolean {
  return saveRecords(loadRecords().filter((x) => x.id !== id));
}
export const newId = (made: string) => `r${made.replace(/[^0-9]/g, "").slice(0, 14)}${Math.floor(Math.random() * 1e6).toString(36)}`;

const usdWords = (v: number) => `USD ${Math.round(v).toLocaleString("en-US")}`;
const tWords = (v: number) => `${v.toLocaleString("en-US", { maximumFractionDigits: 0 })} t CO2`;

/** One line to paste into a note: the question, both options' figures and the difference, the period, the tables and
 * when the record was made. Modeled; average carbon rates. */
export function citation(r: DecisionRecord): string {
  const side = (o: Option) => `${o.label} (${o.place}, ${o.mw.toLocaleString("en-US")} MW): ${o.usd === null ? "USD not held" : usdWords(o.usd)}, ${o.t === null ? "t CO2 not held" : tWords(o.t)}`;
  const du = difference(r.a.usd, r.b.usd), dt = difference(r.a.t, r.b.t);
  return `ERW decision record "${r.question}" ${side(r.a)}; ${side(r.b)}; B less A: ${du === null ? "USD not held" : usdWords(du)}, ${dt === null ? "t CO2 not held" : tWords(dt)}. `
    + `${r.period}; ${r.usdWords}; ${r.tWords}. Modeled under the record's assumptions, at average carbon rates. Tables: ${r.tables.map((t) => t.table).join(", ")}. `
    + `Made ${r.made.slice(0, 16).replace("T", " ")} UTC. Method: ${METHOD}`;
}

export type Count = { records: number; mw: number; tDifference: number; tHeld: number };
/** The page's count: records, the MW of both options of every record, and the tons between the options summed (the size
 * of each difference, whichever way it runs, over the records where both tons are held). Modeled; never savings. */
export function countOf(rs: DecisionRecord[]): Count {
  let mw = 0, t = 0, held = 0;
  for (const r of rs) {
    mw += (r.a.mw || 0) + (r.b.mw || 0);
    const d = difference(r.a.t, r.b.t);
    if (d !== null) { t += Math.abs(d); held++; }
  }
  return { records: rs.length, mw, tDifference: t, tHeld: held };
}
