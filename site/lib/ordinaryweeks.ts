// Chain 1010 (ECO-09): how many of EIA's thirteen regions stand 5 percent or more from the two years before in an
// ordinary two weeks, where no event is.
//
// The index of events counts the regions an event "reached": those whose demand over the window stood REACHED_PCT
// percent or more from the baseline (lib/countryfiles.ts). The count means little alone, for demand moves that far
// from the two years before in ordinary weeks too. This file works the same count out for every ordinary stretch of 14
// days, from the regions' own files of daily demand (data/regions/demand/<region>.json, the data machine's, read as
// the event files are: readRegionFile). Nothing is typed: the page prints what these files give.
//
// The rule, kept the same as the event files' as far as days allow:
//   - the baseline of a day is the mean of the same weekday 364 and 728 days earlier (eight of the nine event files);
//   - a region is measured in a stretch when at least nine tenths of its days are held with both baseline days
//     (HOURS_ENOUGH, the event files' rule for a region with few hours), and its sums run over those days;
//   - a stretch is ordinary when neither its days nor their baseline days touch one of the nine event windows;
//   - every run of 14 days is a stretch, from the first day with both baselines to the last day held.
import { HOURS_ENOUGH, REACHED_PCT, REGION_CODES, readRegionFile, regionsDir } from "@/lib/countryfiles";
import { WINDOWS } from "@/lib/eventstudy";

type DemandFile = { daily?: { days?: string[]; demand_mwh?: (number | null)[] } };
export type Ordinary = {
  days: number; offsets: number[]; regions: number;
  /** how many ordinary stretches there are, and the first and last day one starts on */
  stretches: number; first: string; last: string;
  /** counts[k]: the stretches in which k regions stood REACHED_PCT percent or more from the baseline */
  counts: number[];
  median: number; mean: number;
};

const DAY = 86_400_000;
const dayNo = (d: string) => Math.round(Date.parse(`${d}T00:00:00Z`) / DAY);
const iso = (n: number) => new Date(n * DAY).toISOString().slice(0, 10);
const OFFSETS = [364, 728];
// worked out once for a folder of files and a length: the index draws nine cards from the one answer
const cache = new Map<string, Ordinary | null>();

/** The count for every ordinary stretch of `days` days, or null while a region's demand file is not on the site. */
export function ordinaryStretches(days = 14): Ordinary | null {
  const key = `${regionsDir()}|${days}`;
  if (!cache.has(key)) cache.set(key, workOut(days));
  return cache.get(key) ?? null;
}

function workOut(days: number): Ordinary | null {
  const series: Map<number, number>[] = [];
  for (const code of REGION_CODES) {
    const f = readRegionFile<DemandFile>(`demand/${code.toLowerCase()}.json`);
    const d = f?.daily;
    if (!d?.days || !d.demand_mwh) return null;
    const m = new Map<number, number>();
    d.days.forEach((x, i) => { const v = d.demand_mwh![i]; if (typeof v === "number" && Number.isFinite(v)) m.set(dayNo(x), v); });
    if (!m.size) return null;
    series.push(m);
  }
  const events = new Set<number>();
  for (const [a, b] of Object.values(WINDOWS)) for (let x = dayNo(a); x <= dayNo(b); x++) events.add(x);
  const firstHeld = Math.min(...series.map((m) => Math.min(...m.keys())));
  const lastHeld = Math.max(...series.map((m) => Math.max(...m.keys())));
  const counts = new Array<number>(REGION_CODES.length + 1).fill(0);
  const hits: number[] = [];
  let first = 0, last = 0;
  for (let start = firstHeld + Math.max(...OFFSETS); start + days - 1 <= lastHeld; start++) {
    let touches = false;
    for (let i = 0; i < days && !touches; i++) touches = events.has(start + i) || OFFSETS.some((o) => events.has(start + i - o));
    if (touches) continue;
    let hit = 0;
    for (const m of series) {
      let n = 0, a = 0, b = 0;
      for (let i = 0; i < days; i++) {
        const x = start + i, own = m.get(x), base = OFFSETS.map((o) => m.get(x - o));
        if (own === undefined || base.some((v) => v === undefined)) continue;
        n++; a += own; b += (base as number[]).reduce((s, v) => s + v, 0) / OFFSETS.length;
      }
      if (n < HOURS_ENOUGH * days || b === 0) continue;
      if (Math.abs((100 * (a - b)) / b) >= REACHED_PCT) hit++;
    }
    counts[hit]++;
    hits.push(hit);
    if (!first) first = start;
    last = start;
  }
  if (!hits.length) return null;
  const sorted = [...hits].sort((x, y) => x - y), mid = sorted.length >> 1;
  return {
    days, offsets: OFFSETS, regions: REGION_CODES.length, stretches: hits.length, first: iso(first), last: iso(last), counts,
    median: sorted.length % 2 ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2,
    mean: hits.reduce((s, v) => s + v, 0) / hits.length,
  };
}

/** The share of the ordinary stretches, in percent, in which `n` or more regions stood that far from the baseline. */
export function ordinaryShareAtLeast(o: Ordinary, n: number): number {
  return (100 * o.counts.slice(Math.max(0, n)).reduce((s, v) => s + v, 0)) / o.stretches;
}
