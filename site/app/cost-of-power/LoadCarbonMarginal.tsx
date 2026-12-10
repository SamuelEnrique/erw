// Energy Research Warehouse (ERW) site, chain 840 (part D): the marginal row of the large-load page's "How clean"
// answer, for site A and, where the reader gave one, site B. Kept on its branch until the freeze of the reviewer pages
// ends (20 December 2026); then LoadAnswers.tsx draws it under the average figure (docs/methods/avert_marginal.md, "The
// large-load page", gives the two lines to add). The average figure stays first and unchanged; which leads is Samuel's
// ruling. Nothing here is computed from a model's words; the rate is EPA's, the energy the page's own.
import { l12Marginal, marginalWords } from "@/lib/loadcarbonmarginal";
import type { MonthEnergy } from "@/lib/datacenter/answers";

type Site = { grid: string; place: string; flat: MonthEnergy[]; counted: string[] };

export function LoadCarbonMarginal({ a, b, l12, way, mw }: { a: Site; b?: Site | null; l12: string[]; way: string; mw: number }) {
  const line = (s: Site) => marginalWords(l12Marginal(s.grid, s.flat, l12, new Set(s.counted)), way, mw);
  return (
    <p className="mt-1 text-sm" data-answer-marginal={a.grid}>
      {line(a)}.
      {b ? <span data-answer-b-marginal={b.grid}> Scenario B&apos;s site, {b.place}: {line(b)}.</span> : null}
      <span className="block text-xs text-muted">Modeled. AVERT models fossil units only, so an hour with curtailed wind or solar at the margin still gets a fossil rate.</span>
    </p>
  );
}
