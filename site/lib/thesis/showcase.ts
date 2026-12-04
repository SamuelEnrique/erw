// Energy Research Warehouse (ERW) site, chain 805 (session 12404): Thesis Builder (/thesis), the finished reports a
// reviewer is shown. Each was run on 4 December 2026 against the warehouse's tables and read end to end (every figure
// beside its cited source, every chart a real series; docs/reviews/scv-2026-12-04/window2.md). No run that carries
// PitchBook figures and no battery niche is listed. The minutes are the run's own, on this machine (a run started from
// the page waits about a minute and a half more for the GitHub job to start), and the dollars the run's model spend, as
// the run recorded them in thesis_runs. Geothermal subsurface mapping, the third niche chain 805 named, is not listed:
// both its runs set a neighbouring measure beside a trend, and a report that fails twice is not shown (chain 805, A3).
// Part D (session 12406) adds solar monitoring software. Two more reports read correct and are not listed, since the
// showcase is meant to show charts and no trend of theirs has a real series: methane leak detection at its second run
// (20261204T102924Z-4f1f02; the first set vented and flared gas beside satellite-detected methane, and called flat a
// production that rose) and dynamic line rating sensors (20261204T102428Z-4ca49e). Session 12407 adds nuclear life
// extension at its third run (20261204T122522Z-fdd20e): the first set its text's capacity factors beside a chart's
// neighbouring values, the second was stopped before it finished; the third's 260 drawn values equal their tables.
// And gas turbine supply (20261204T122831Z-9ff98f): 40 drawn values equal their tables. Both were written before the
// writer was told the house style (run.py HOUSE), so their own sentences may say "data center" and "$600/kW".
// Session 12410 (window 3's hostile read T1 and T4): R3, solar monitoring software, is off the showcase (its Capital
// tab gives public SolarEdge a Series C from a report mill), and so is R2, interconnection software (it cites
// PitchBook as a public page and takes its market size from a report mill). Each comes back only by a new run
// read end to end once the builder refuses both (warehouse/thesis/build.py BLOCKED).
export type Showcase = { run_id: string; niche: string; minutes: number; usd: number; drawn: number; sources: number };

export const SHOWCASE: Showcase[] = [
  { run_id: "20261204T100301Z-02cf36", niche: "Datacenter grid access and time to power", minutes: 2.3, usd: 0.32, drawn: 3, sources: 34 },
  { run_id: "20261204T122522Z-fdd20e", niche: "Life extension and uprate services for existing US nuclear plants", minutes: 2.0, usd: 0.31, drawn: 2, sources: 25 },
  { run_id: "20261204T122831Z-9ff98f", niche: "Gas turbine supply and services for new US power plants", minutes: 1.9, usd: 0.31, drawn: 2, sources: 26 },
];

export const isShowcase = (runId: string) => SHOWCASE.some((s) => s.run_id === runId);
