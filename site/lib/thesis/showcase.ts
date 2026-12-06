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
// Session 12410, Samuel's word of 4 December 13:00 PST ("A report that cannot be made right in the hour leaves the
// showcase"): R1, datacenter grid access (T2, T5, T9, T13, T15), R4, nuclear life extension (T5, T6, T7) and R5, gas
// turbine supply (T5, T7, T9), are off as well; each needs a new run on a builder mended for its faults, read end to
// end before it is listed again. With the list empty the page shows no cards (Cards returns nothing).
// Session 13501 (the long run of 5 December 2026, Samuel's word: two more reports for the venture investors, report
// mills and pitchbook.com blocked, every funding row checked against the company's status, no projection drawn as
// data). Run on this machine against the warehouse's tables with the builder of wip/c805-thesis5 (48 hosts blocked, a
// mill's newswire release dropped, the SEC list read beside --in-dir, the Capital roles named). Each was run twice, the
// first not shown: transmission and interconnection software (first 20261205T100508Z-849333 cited a market-report
// release and a "best software" list, and titled a rising series as falling) and nuclear restarts and new reactors
// (first 20261205T101244Z-bf71f3 named the Department of Energy as the company and the recipient as its investor, and
// drew one trend). The second runs read end to end: every drawn value equals its table (3 and 4 charts), no Capital
// row gives a listed company a venture round (runs/c805t/funding_audit.md), no projected year drawn.
// Session 14000 (look B; Samuel's word of 5 December 17:47 PST): transmission and interconnection software is off a
// reviewer's showcase and stays in the internal view (internalOnly). A reviewer's list is showcaseFor("reviewer"), and a
// reviewer may no longer open that run by its address either: isShowcase reads the same list for the viewer's kind.
export type Showcase = { run_id: string; niche: string; minutes: number; usd: number; drawn: number; sources: number; internalOnly?: true };

export const SHOWCASE: Showcase[] = [
  { run_id: "20261205T100847Z-aaea5a", niche: "Transmission and interconnection software", minutes: 2.3, usd: 0.36, drawn: 3, sources: 29, internalOnly: true },
  { run_id: "20261205T101610Z-de9e8d", niche: "Nuclear restarts and new reactors", minutes: 2.7, usd: 0.37, drawn: 4, sources: 24 },
];

export type ShowcaseViewer = "internal" | "reviewer";

/** The finished reports this kind of reader is shown: the internal view every one, a reviewer none marked internalOnly. */
export const showcaseFor = (kind: ShowcaseViewer): Showcase[] => (kind === "internal" ? SHOWCASE : SHOWCASE.filter((s) => !s.internalOnly));

export const isShowcase = (runId: string, kind: ShowcaseViewer) => showcaseFor(kind).some((s) => s.run_id === runId);

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

/** Session 13501 (first-visit read FT21): the UTC day a run was started, read from its id (20261205T100508Z-849333 gives
 * "5 December 2026"), so that no card carries a typed date. "" for an id not of that form. */
export function showcaseDay(runId: string): string {
  const m = /^(\d{4})(\d{2})(\d{2})T\d{6}Z-[0-9a-f]{6}$/.exec(runId);
  if (!m) return "";
  const month = MONTHS[Number(m[2]) - 1];
  return month ? `${Number(m[3])} ${month} ${m[1]}` : "";
}
