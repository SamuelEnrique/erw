// Energy Research Warehouse (ERW) site, session 49501 (chain 1016, 1 January 2027; Samuel's review of 30 December 2026: a reader reaches a
// source by clicking its citation). What one citation card says, worked out on the server from the records the site already holds:
// the publisher and report of a table (data/table_citations.json), its license (data/table_verdicts.json and lib/license.ts) and the time
// the page's own file was read, which the page hands over. components/kit/Cited.tsx draws it. Nothing here asks the database for anything.
// A client file must not import this module (the two records are 616 tables long): it takes a Citation as a prop.
import citations from "@/data/table_citations.json";
import verdicts from "@/data/table_verdicts.json";
import { gridName, licenseHeldGrid, licenseNeeded, licensePublishers } from "@/lib/license";

/** One table of a card. csv: "yes" a file on this site, "held" the license does not let it be handed on, "no" not on this site yet. */
export type CitedTable = { name: string; source: string; license: string; csv: "yes" | "held" | "no" };
/** what: what the mark stands beside, in a few words ("the week's flows"). read: UTC time the page's file was read from the tables.
 *  method: a slug of docs/methods. held: the grids a reader would expect here whose license we lack; drawn on the page, never in the card alone. */
export type Citation = { what: string; read: string; readWords: string; method: string; part?: string; tables: CitedTable[]; held: string[]; note?: string };

const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
/** "30 December 2026, 12:03 UTC"; a day alone when no hour was recorded. */
export function readWords(iso: string): string {
  const m = /^(\d{4})-(\d{2})-(\d{2})(?:T(\d{2}):(\d{2})(?::\d{2}(?:\.\d+)?)?Z)?$/.exec(iso);
  if (!m) throw new Error(`citation: "${iso}" is not a UTC time`);
  return `${Number(m[3])} ${MON[Number(m[2]) - 1]} ${m[1]}${m[4] ? `, ${m[4]}:${m[5]} UTC` : ""}`;
}
/** "A", "A and B", "A, B and C" */
export const listed = (a: string[]) => (a.length < 2 ? a.join("") : `${a.slice(0, -1).join(", ")} and ${a[a.length - 1]}`);
/** A grid whose prices may not be shown today. PJM's were never public (docs/licenses.md), so it stands in no status file. */
export const shut = (grid: string, now: Date = new Date()) => grid === "pjm" || licenseHeldGrid(grid, now);

/** A table's publisher and report. A table of several grids names every one of them: with `grids`, the publishers of those alone. */
export function sourceOf(table: string, grids?: string[]): string {
  const whole = (citations as Record<string, string>)[table];
  if (!whole) throw new Error(`citation: no source is recorded for the table ${table} (site/data/table_citations.json)`);
  const plain = whole.replace(/\s*\[[^\]]*\]/g, "").trim();
  if (!grids) return plain;
  const names = grids.map(gridName), cut = plain.search(/\.\s/), who = (cut < 0 ? plain : plain.slice(0, cut)).split("; ").filter((p) => names.some((n) => p.includes(`(${n})`)));
  if (who.length !== names.length) throw new Error(`citation: ${table} does not name each of ${names.join(", ")}: ${plain.slice(0, 200)}`);
  return `${who.join("; ")}.`;
}

/** The license in words: public, or whose permission is missing. */
export function licenseOf(table: string, grids?: string[], now: Date = new Date()): string {
  const v = (verdicts as unknown as Record<string, [string, string]>)[table];
  if (!v) throw new Error(`citation: no license verdict is recorded for the table ${table} (site/data/table_verdicts.json)`);
  if (!licenseNeeded(table, now)) return v[0] === "public" ? "public" : v[0];
  return `${grids ? `public for ${listed(grids.map(gridName))}; ` : ""}license needed for ${listed(licensePublishers(table))}`;
}

/** tables: the names, or [name, the grids this figure takes from it]. csv: those of them that /api/download answers (the live set,
 *  warehouse/supabase/live_set.yaml; tests/test_session49501_kit.py holds the two together). asked: every grid a reader would look for
 *  here, by its prefix; those we may not show come out in `held`. */
export function citation(c: { what: string; read: string; method: string; part?: string; tables: (string | [string, string[]])[]; csv?: string[]; asked?: string[]; note?: string }, now: Date = new Date()): Citation {
  const names = c.tables.map((t) => (typeof t === "string" ? t : t[0]));
  for (const t of c.csv ?? []) if (!names.includes(t)) throw new Error(`citation: ${t} has a file but is no table of "${c.what}"`);
  return { what: c.what, read: c.read, readWords: readWords(c.read), method: c.method, part: c.part, note: c.note, held: (c.asked ?? []).filter((g) => shut(g, now)).map(gridName),
    tables: c.tables.map((t) => { const [name, grids] = typeof t === "string" ? [t, undefined] : t;
      return { name, source: sourceOf(name, grids), license: licenseOf(name, grids, now), csv: licenseNeeded(name, now) ? "held" : (c.csv ?? []).includes(name) ? "yes" : "no" }; }) };
}
