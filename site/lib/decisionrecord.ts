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
  usdOver?: string;       // this option's own span for its dollars, where it differs from the record's (row FW29)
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
  // session 15005 (the laptop's rows FW14 and FW15): the span of each figure, drawn beside it ("over the life, 20
  // years"; "over the twelve months"), and, for a record whose options share one dispatch, the words that say the tons
  // could not differ (in place of "0 t", and the record left out of the tons in the count)
  usdOver?: string;
  tOver?: string;
  tSame?: string;
  // the laptop's row FW27 (a): a second counting of both options' tons, with the words that name it, so the citation
  // line carries both where the page shows both (worked record 1: the charge left at a day's end counted)
  tAlt?: { a: number; b: number; words: string };
  // chain 840, session 15802: the same tons at the marginal rate (EPA AVERT, 2023 fleet), beside the average figures,
  // which are unchanged; the count stays at the average rate. Null with its why where the marginal rate is not held.
  tm?: { a: number | null; b: number | null; aWhy?: string; bWhy?: string; words: string };
};

export const STORE = "erw.decisions.v1";
export const METHOD = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/decision_record.md";

/** B less A, or null when either is not held. */
export const difference = (a: number | null, b: number | null): number | null => (a === null || b === null ? null : b - a);

/** One kept entry has a record's shape: an id, a question, both options as objects and a list of tables (the laptop's
 * row FW26: an entry with an id and no option threw in the count and took the page down). */
const isObj = (v: unknown): v is Record<string, unknown> => !!v && typeof v === "object" && !Array.isArray(v);
export function wellShaped(r: unknown): r is DecisionRecord {
  return isObj(r) && typeof r.id === "string" && typeof r.question === "string" && isObj(r.a) && isObj(r.b) && Array.isArray(r.tables);
}

/** The records kept in this browser, newest first; an unreadable store, or an entry of another shape, reads as none. */
export function readStore(raw: string | null): DecisionRecord[] {
  if (!raw) return [];
  try {
    const v = JSON.parse(raw) as unknown;
    return Array.isArray(v) ? v.filter(wellShaped) : [];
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
/** chain 840 (row BW7): what a record says, its id and the time it was made left out, so a second press with nothing
 * changed is seen as the same record. */
export const sameAs = (r: DecisionRecord) => JSON.stringify([r.question, r.period, r.a, r.b, r.tm ?? null, r.tSame ?? null, r.tables.map((t) => t.table)]);
export function addRecord(r: DecisionRecord): boolean {
  const key = sameAs(r);
  return saveRecords([r, ...loadRecords().filter((x) => x.id !== r.id && sameAs(x) !== key)]);
}

/** chain 840 (row BW6): B less A of the two figures as printed (whole dollars, whole tons), so the three figures on the
 * page add up as a reader checks them. */
export const printedDifference = (a: number | null, b: number | null): number | null => (a === null || b === null ? null : Math.round(b) - Math.round(a));

/** chain 840 (row BW2): which way a record's tons run, read from its own words: tons avoided (a battery, a generator) or
 * tons emitted (a load, a plant). */
export const tWay = (tWords: string): "avoid" | "emit" => (/avoid|displac/i.test(tWords) ? "avoid" : "emit");
/** "B avoids 2,790 t more", "B emits 415,005 t less", "B and A the same"; null when not held. */
export function wayWords(d: number | null, tWords: string): string | null {
  if (d === null) return null;
  const n = Math.abs(Math.round(d));
  if (n === 0) return "B and A the same";
  return `B ${tWay(tWords) === "avoid" ? "avoids" : "emits"} ${n.toLocaleString("en-US")} t CO2 ${d > 0 ? "more" : "less"}`;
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
  // chain 840 (rows BW4, BW6): the differences of the figures as printed, the dollars signed as the page signs them, and
  // a record with one dispatch says "the same CO2" inside the sentence, not its own sentence with a capital and a stop
  const du = printedDifference(r.a.usd, r.b.usd), dt = printedDifference(r.a.t, r.b.t);
  const alt = r.tAlt ? printedDifference(r.tAlt.a, r.tAlt.b) : null;
  const signed = (v: number) => `USD ${v > 0 ? "+" : v < 0 ? "-" : ""}${Math.abs(Math.round(v)).toLocaleString("en-US")}`;
  const dtw = (r.tSame ? "the same CO2 (the same dispatch in A and B)" : dt === null ? "t CO2 not held" : tWords(dt))
    + (alt === null || !r.tAlt ? "" : `, or ${tWords(alt)} ${r.tAlt.words}`)
    + (r.tSame || dt === null ? "" : ` (${wayWords(dt, r.tWords)}${alt === null || !r.tAlt ? "" : ", at the first counting"})`);
  // FW27 (b): a span is said once: the record's span is left out where its words already hold it
  const once = (over: string | undefined, words: string) => (!over || words.includes(over.split(";")[0].trim()) ? "" : over);
  const uo = once(r.usdOver, r.usdWords), to = once(r.tOver, r.tWords);
  const tmd = r.tm ? printedDifference(r.tm.a, r.tm.b) : null;
  const tmw = r.tm ? ` At the marginal rate (${r.tm.words}): A ${r.tm.a === null ? "not held" : tWords(r.tm.a)}, B ${r.tm.b === null ? "not held" : tWords(r.tm.b)}, B less A ${r.tSame ? "the same dispatch" : tmd === null ? "not held" : tWords(tmd)}.` : "";
  return `ERW decision record "${r.question}" ${side(r.a)}; ${side(r.b)}; B less A: ${du === null ? "USD not held" : signed(du)}; ${dtw}.${tmw} `
    + `${r.period}; ${uo ? `dollars ${uo}, ` : ""}${r.usdWords}; ${to ? `tons ${to}, ` : ""}${r.tWords}. Modeled under the record's assumptions, at average carbon rates. Tables: ${r.tables.map((t) => t.table).join(", ")}. `
    + `Made ${r.made.slice(0, 16).replace("T", " ")} UTC. Method: ${METHOD}`;
}

export type Count = { records: number; mw: number; shared: number; tByRecord: { id: string; question: string; t: number; way: string }[]; tSame: number };
/** The page's count (session 15005, the laptop's row FW11): records; the MW of each record's project, option A's, summed
 * (not both options, which counted every project twice); and B less A in tons record by record, never summed, since a
 * battery's tons avoided and a load's tons caused are two different things. A record whose options share one dispatch
 * (tSame) has no tons difference to show and is counted apart. Modeled; never savings. */
export function countOf(rs: DecisionRecord[]): Count {
  // the laptop's row FW23 (d): a project that two records share (the same place and MW as option A, as worked records 2
  // and 4 share one 300 MW load) is counted once; shared says how many records repeated one
  let mw = 0, same = 0, shared = 0;
  const by: Count["tByRecord"] = [];
  const seen = new Set<string>();
  for (const r of rs) {
    const key = `${r.a.place}|${r.a.mw}`;
    if (seen.has(key)) shared++;
    else { seen.add(key); mw += r.a.mw || 0; }
    if (r.tSame) { same++; continue; }
    const d = printedDifference(r.a.t, r.b.t);
    if (d !== null) by.push({ id: r.id, question: r.question, t: d, way: wayWords(d, r.tWords) ?? "" });
  }
  return { records: rs.length, mw, shared, tByRecord: by, tSame: same };
}
