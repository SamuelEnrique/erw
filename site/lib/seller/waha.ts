// Energy Research Warehouse (ERW) site, chain 1010, item GEN-04. The generator tab prices a gas peaker's fuel at Henry
// Hub wherever the plant stands. A gas plant in West Texas buys at Waha, where gas is cheaper, so at the West hub and
// the West load zone the page's margin over fuel is too low. The page says so there and shows what the same rule
// gives for a whole year with gas a stated gap below Henry Hub in every hour.
//
// ERW holds no Waha price: it is a licensed index. So the gap is not measured here. It is the one the owner's list
// for this chain names (USD 2.389 per MMBtu, Henry Hub's 2025 mean of 3.539 less a Waha average of 1.15), and until a
// publisher's page for that average is named the page states the gap as an "if" and does not print the average.
// When `average`, `source` and `url` below are filled from a publisher's page, the page prints the average with its
// link and takes the gap from it and Henry Hub's own mean.
//
// Both figures of the sentence are worked out when the page is drawn, from the hourly prices and Henry Hub the page
// already holds (lib/merchant.ts, peakerOver: the page's own rule). Nothing is drawn where the year is not held whole
// or where the gap would take gas below zero in an hour.
import { peakerOver, type SnapIso } from "@/lib/merchant";

/** Where a gas plant buys at Waha: ERCOT's West hub and West load zone. */
export const WAHA_PLACES: Record<string, string[]> = { ercot: ["HB_WEST", "LZ_WEST"] };

export type Waha = { year: string; gap: number; average: number | null; source: string | null; url: string | null };
export const WAHA: Waha = {
  year: "2025",
  /** USD per MMBtu off Henry Hub in every hour (the owner's list, chain 1010, GEN-04) */
  gap: 2.389,
  /** Waha's own average for the year with its publisher and link: not held, so not printed */
  average: null, source: null, url: null,
};

export type GasLower = {
  year: string;
  /** USD per MMBtu taken off Henry Hub in every hour, and Henry Hub's mean over the year's priced hours */
  gap: number; henry: number;
  /** the margin over fuel for the year, USD per kW: with gas at Henry Hub (the page's own) and with gas the gap lower */
  asIs: number; lower: number;
  /** hours run in each case */
  hoursAsIs: number; hoursLower: number;
  /** whether the gap comes from a publisher's Waha average (printed with its link) */
  sourced: boolean;
};

/**
 * The peaker's year at the place whose hourly prices `s` holds, by the page's own rule, with gas at Henry Hub and with
 * gas `w.gap` lower in every hour (or Henry Hub's mean less `w.average`, when a publisher's average is held). Null when
 * the snapshot does not hold all twelve months of the year, or when the lowered gas would fall below zero.
 */
export function gasLower(s: SnapIso, hr: number, vom: number, w: Waha = WAHA): GasLower | null {
  const months = Array.from({ length: 12 }, (_, k) => s.months[`${w.year}-${String(k + 1).padStart(2, "0")}`]);
  if (months.some((m) => !m)) return null;
  let sum = 0, n = 0;
  for (const m of months) for (let i = m.i0; i < m.i1; i++) {
    const p = s.price[i], g = s.hh[i];
    if (p === null || p === undefined || g === null || g === undefined) continue;
    sum += g; n++;
  }
  if (!n) return null;
  const henry = sum / n;
  const sourced = w.average !== null && Boolean(w.url);
  const gap = sourced ? henry - w.average! : w.gap;
  if (!(gap > 0)) return null;
  const cheaper: SnapIso = { ...s, hh: s.hh.map((g) => (g === null || g === undefined ? g : g - gap)) };
  let asIs = 0, lower = 0, hoursAsIs = 0, hoursLower = 0;
  for (const m of months) {
    for (let i = m.i0; i < m.i1; i++) { const g = cheaper.hh[i]; if (g !== null && g !== undefined && g < 0) return null; }
    const a = peakerOver(s, m.i0, m.i1, hr, vom), b = peakerOver(cheaper, m.i0, m.i1, hr, vom);
    asIs += a.revenue; lower += b.revenue; hoursAsIs += a.energy; hoursLower += b.energy;
  }
  return { year: w.year, gap, henry, asIs: asIs / 1000, lower: lower / 1000, hoursAsIs, hoursLower, sourced };
}
