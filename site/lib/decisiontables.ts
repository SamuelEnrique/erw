// Energy Research Warehouse (ERW) site, chain 820, session 15003 (part B): the tables a decision record reads, each
// with its publisher, license and the time it was read, from site/data/decisions/worked.json (written by
// warehouse/derived/decision_records.py from warehouse/metadata/license_tables.csv, coverage.csv and license_status.csv,
// and each table's own header). A small file, so the battery tab's server page can name the tables of a record made
// there without the worked records' price files.
import "server-only";
import worked from "@/data/decisions/worked.json";
import type { TableRead } from "@/lib/decisionrecord";

type Facts = { publishers: string; license: string; status: string; retrieved: string };
const TABLES = (worked as unknown as { tables: Record<string, Facts> }).tables;

// chain 840 (row BW9): a stamp followed by the file it was read from ("20261008T012402Z (site/data/...)") is written in the
// form of the other rows, without the path
const stamp = (s: string) => (/^\d{8}T\d{6}Z(\s|$)/.test(s) ? `${s.slice(0, 4)}-${s.slice(4, 6)}-${s.slice(6, 8)} ${s.slice(9, 11)}:${s.slice(11, 13)} UTC` : s);
// chain 840 (row BW9): the registry's "internal" said in words: the table is held, not released as public, until Samuel
// rules (warehouse/metadata/held_public_known.csv, large_load_statements; docs/reviews/held-public-2026-11-30.md)
const licenseOf = (l: string) => (l === "internal" ? "internal: held, not released as public (a ruling stands open)" : l);

/** Each table named, with its facts; a table the file does not hold says so. */
export function tableReads(names: string[]): TableRead[] {
  return names.map((t) => {
    const f = TABLES[t];
    return f ? { table: t, publishers: f.publishers, license: licenseOf(f.license), status: f.status, retrieved: stamp(f.retrieved) } : { table: t, publishers: "not registered", license: "not registered", retrieved: "not read" };
  });
}

/** The tables a record made on the battery tab reads: the battery model's monthly table (its own header names the price
 * tables beneath it) and the hourly carbon intensity. */
export const batteryTables = () => tableReads(["battery_stack_monthly", "carbon_intensity_hourly"]);
