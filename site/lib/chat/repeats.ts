// Energy Research Warehouse (ERW) site, chain 805, session 13522 (5 December 2026): a publisher's placeholders in an hourly
// series. EIA's hourly generation for two balancing authorities began, on 4 December 2026, to copy each hour of the day
// before for every fuel (window 1's review question 17). A read whose newest hours do that says so, so that an answer never
// states such values as measured. Pure: no fetch, no clock. Twin: warehouse/chat/repeats.py, the same rule and words.
//
// The rule: walking back from the newest hour the rows hold, an hour repeats when every value read at it (every entity and
// variable) equals its value 24 hours earlier; the run ends at the first hour that does not, or at a gap in the hours. A run
// of at least MIN_HOURS (12) consecutive hours in which some value moves (a flat series repeats by nature) is the
// publisher's repeat: no whole day is needed, and a newest partial day counts the same (EIA's MISO and SPP rows repeated
// for 22 hours from 4 December 2026 05:00 and 06:00 UTC, window 1's read of the API).

export const MIN_HOURS = 12;
const HOUR = 3_600_000;

export type RepeatRow = { t: string | null; v: number | null; entity?: string; variable?: string };
export type Repeats = { from: string; hours: number; note: string };

export function repeatsNote(from: string, hours: number): string {
  return `the publisher's values from ${from} repeat the same hour of the day before for every value read (${hours} hours): likely placeholders, not measurements; say so and do not state them as measured`;
}

/** The newest run of hours that repeat the day before at every value read; null when there is none of MIN_HOURS hours. */
export function publisherRepeats(rows: RepeatRow[]): Repeats | null {
  const at = new Map<number, Map<string, number>>();
  for (const r of rows) {
    if (r.t === null || r.v === null || !Number.isFinite(r.v)) continue;
    const ms = Date.parse(r.t);
    if (!Number.isFinite(ms)) continue;
    const key = `${r.entity ?? ""}|${r.variable ?? ""}`;
    let m = at.get(ms);
    if (!m) at.set(ms, (m = new Map()));
    m.set(key, r.v);
  }
  const hours = Array.from(at.keys()).sort((a, b) => b - a);
  let run = 0, first = NaN, prev = NaN, moves = false;
  const seen = new Map<string, number>();
  for (const h of hours) {
    if (run > 0 && prev - h !== HOUR) break;
    const now = at.get(h)!, before = at.get(h - 24 * HOUR);
    if (!before) break;
    let same = now.size > 0;
    for (const [k, v] of now) if (before.get(k) !== v) { same = false; break; }
    if (!same) break;
    for (const [k, v] of now) { const s = seen.get(k); if (s !== undefined && s !== v) moves = true; seen.set(k, v); }
    run += 1; first = h; prev = h;
  }
  if (run < MIN_HOURS || !moves) return null;
  const from = new Date(first).toISOString().replace(".000Z", "Z");
  return { from, hours: run, note: repeatsNote(from, run) };
}
