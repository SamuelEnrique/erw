// Energy Research Warehouse (ERW) site, session 7542 (chain 304, part C: /storage read as a lender's analyst reads it,
// docs/reviews/storage-read-2026-11-16.md). Pure helpers of the fleet tab (app/storage/page.tsx): a page file may export
// only what Next.js allows, so they live here, where a test can import them.

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

/** The read's row 2: the EIA-860M inventory the fleet's rows are of, as "September 2026" (the newest vintage among
 *  them), so the fleet tab names its month as the build-out and owners tabs do; "" when no row carries one. */
export function inventory(units: { vintage?: string | null }[]): string {
  const v = units.map((u) => u.vintage ?? "").filter((s) => /^\d{4}-\d{2}$/.test(s)).sort().at(-1);
  return v ? `${MONTHS[Number(v.slice(5, 7)) - 1]} ${v.slice(0, 4)}` : "";
}

/** The read's row 6: the days between a sparkline's first and last that the table does not hold, for its hover
 *  ("; not held: 2026-11-04 to 2026-11-08"); "" when none is missing. A day is the row's date (its local day). */
export function notHeld(rows: { ts_utc: string }[]): string {
  if (rows.length < 2) return "";
  const have = new Set(rows.map((r) => r.ts_utc.slice(0, 10)));
  const runs: [string, string][] = [];
  const d = new Date(`${rows[0].ts_utc.slice(0, 10)}T00:00:00Z`);
  const end = rows[rows.length - 1].ts_utc.slice(0, 10);
  for (; d.toISOString().slice(0, 10) < end; d.setUTCDate(d.getUTCDate() + 1)) {
    const s = d.toISOString().slice(0, 10);
    if (have.has(s)) continue;
    const last = runs.at(-1);
    const prev = new Date(d.getTime() - 86_400_000).toISOString().slice(0, 10);
    if (last && last[1] === prev) last[1] = s;
    else runs.push([s, s]);
  }
  return runs.length ? `; not held: ${runs.map(([a, b]) => (a === b ? a : `${a} to ${b}`)).join(", ")}` : "";
}

/** Chain 1010 (AST-11): the charging the Lower 48 row lacks. One balancing authority files its batteries' charging with
 *  EIA-930 in the column of unknown energy storage and not in the battery column, which EIA's national battery total
 *  adds alone (data/storage_unknown_charging.json, written by warehouse/derived/storage_unknown_charging.py from EIA's
 *  six-month file). The sentence and its hover are made from that file; null when the file no longer says what the
 *  sentence says: the unknown column must be below zero only, the battery column never below it, and the day's figure
 *  at least half a thousand MWh (it is printed to the nearest thousand). No figure is typed here. */
export type UnknownCharging = {
  authority: { code: string; name: string }; month: string; first_day: string; last_day: string; days: number; retrieved_at: string;
  unknown_energy_storage: { mwh_above_zero: number; mwh_below_zero: number; mwh_a_day: number }; battery_storage: { mwh_above_zero: number; mwh_below_zero: number };
};
export function unknownChargingWords(f: UnknownCharging): { words: string; title: string } | null {
  const u = f.unknown_energy_storage, b = f.battery_storage;
  if (!u || !b || !(u.mwh_below_zero < 0) || u.mwh_above_zero !== 0 || b.mwh_below_zero !== 0 || !(u.mwh_a_day >= 500) || !/^\d{4}-\d{2}$/.test(f.month)) return null;
  const n = (v: number) => v.toLocaleString("en-US");
  const month = `${MONTHS[Number(f.month.slice(5, 7)) - 1]} ${f.month.slice(0, 4)}`;
  return {
    words: `Part of the charging is missing from the Lower 48 row. ${f.authority.name} files its batteries' charging with EIA as unknown energy storage, about ${n(Math.round(u.mwh_a_day / 1000) * 1000)} MWh a day in ${month}.`,
    title: `EIA-930's column "Net Generation (MW) from Unknown Energy Storage" for ${f.authority.name} (${f.authority.code}): ${n(u.mwh_a_day)} MWh a day below zero and nothing above it, the mean of the ${f.days} whole local days from ${f.first_day} to ${f.last_day}. Its battery column held nothing below zero in those days, and the Lower 48 row adds the battery column only. Read from EIA's six-month file as retrieved on ${f.retrieved_at.slice(0, 10)}.`,
  };
}

/** Chain 1010 (AST-12): EIA-860M's status of a unit that is built and not yet running, and EIA's own words for it. */
export const BUILT_NOT_RUNNING = "TS";
export const BUILT_NOT_RUNNING_TITLE = "EIA-860M's status TS: construction complete, but not yet in commercial operation. The year is the one EIA lists for the unit's planned operation, and a unit that misses it moves to a later bar in a later inventory.";

/** Chain 1010 (AST-13): the units whose energy EIA lists far below their owner's account, held as EIA lists them
 *  (data/storage_mwh_as_published.json, written by warehouse/derived/storage_mwh_as_published.py from
 *  storage_capacity; the fault is in the register). What the build-out's fold says of each: its name, its MW and
 *  MWh as held, and the owner's MWh with its address where a release prints one. Null with no unit. */
export type MwhAsPublished = { fault: string; units: { name: string; mw: number; eia_mwh: number; hours: number; owner_mwh: number | null; owner_url: string | null }[] };
export function mwhAsPublished(f: MwhAsPublished): { fault: string; under2: boolean; units: { name: string; held: string; owner: string | null; url: string | null }[] } | null {
  const n = (v: number) => v.toLocaleString("en-US", { maximumFractionDigits: 1 });
  const units = (f.units ?? []).filter((u) => u.mw > 0 && u.eia_mwh >= 0);
  if (!units.length) return null;
  return {
    fault: f.fault, under2: units.every((u) => u.hours < 2),
    units: units.map((u) => ({ name: u.name, held: `${n(u.mw)} MW, ${n(u.eia_mwh)} MWh`, owner: u.owner_mwh && u.owner_url ? `${n(u.owner_mwh)} MWh` : null, url: u.owner_mwh ? u.owner_url : null })),
  };
}

/** The read's row 7: what the daily cycle's discharge counts, and the other count of ERCOT's on the site. */
export const DISCHARGED_TITLE = "The day's battery output above zero, added hour by hour: each grid's battery net generation as reported to EIA-930 (CAISO: its own Today's Outlook). It is the fleet's net output, so a battery charging while another discharges cancels within the hour, where the grid reports charging: ISO-NE and SPP report none (their series never go below zero), so theirs is the output above zero as reported, and their charged MWh is 0 because nothing below zero is reported. For ERCOT, the page What Texas's batteries were awarded day-ahead (/cost-of-power/battery/awards) adds each resource's own discharge from ERCOT's files, which is not netted and so stands above this count for the same month.";
