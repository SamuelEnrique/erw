// Energy Research Warehouse (ERW) site, chain 805 (session 12404): Thesis Builder (/thesis), the finished reports a
// reviewer is shown. Each was run on 4 December 2026 against the warehouse's tables and read end to end (every figure
// beside its cited source, every chart a real series; docs/reviews/scv-2026-12-04/window2.md). No run that carries
// PitchBook figures and no battery niche is listed. The minutes are from the press of Run to the finished report and the
// dollars the run's model spend, as the run recorded them.
export type Showcase = { run_id: string; niche: string; minutes: number; usd: number; drawn: number; sources: number };

export const SHOWCASE: Showcase[] = [];

export const isShowcase = (runId: string) => SHOWCASE.some((s) => s.run_id === runId);
