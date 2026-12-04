// Session 12202 (chain 800, part E): the start page's words and counts (app/start/page.tsx). No battery, no price board
// and no other tool than the six doors is named here (Samuel's ruling of 4 December 2026).
import { licenseByGrid, licenseByRow, licenseNeeded } from "@/lib/license";

/** Samuel's one-line description of the ERW, 16 November 2026, word for word. */
export const ERW_SENTENCE = "The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools.";

// session 12211 (hostile read P10): the reviewer link's end and caps, for REVIEW_LIMITS below
import { ASK_QUESTIONS_PER_TOKEN_DAY, EXPIRES, THESIS_RUNS_PER_TOKEN } from "@/lib/reviewer";

export type Door = { id: string; href: string; title: string; line: string; steps: [string, string, string] };

/** The six doors, each a title, one line and three short steps, each step tried by hand on a local build before it
 * was written (docs/reviews/scv-2026-12-04.md, "The start page"). */
export const DOORS: Door[] = [
  {
    id: "grid", href: "/grid", title: "The Grid",
    line: "The US grid hour by hour: what each grid burns, trades and emits.",
    steps: ["Under Grid, choose ERCOT.", "Open the Network tab, pick a day since 2019 and press Play.", "Click a grid on the network to see who supplies it."],
  },
  {
    id: "datacenters", href: "/cost-of-power", title: "Datacenters",
    line: "What a large load pays for power, grid by grid.",
    steps: ["Choose a grid, type a size in MW and press Show.", "Under How it runs, try Flexible and press Show again.", "Open All grids, then Sort and filter; choose Sort by and press Show."],
  },
  {
    id: "ask", href: "/ask", title: "Ask",
    line: "Ask the warehouse a question; every answer names its tables.",
    steps: ["Under Your question, type a question about US power or gas and press Ask.", "Read the answer and the figures in it.", "Under Table, open a table it cites."],
  },
  {
    id: "research", href: "/research", title: "Research",
    line: "Findings drawn from the tables, each with its chart and its data.",
    steps: ["Under Findings library, choose a card in the Card index.", "Read its chart and the figures under it.", "Under Downloads, take its data (CSV), Python or Stata do-file; a file not held says so."],
  },
  {
    id: "thesis", href: "/thesis", title: "Thesis Builder",
    line: "A market report on an energy niche, built from cited sources.",
    steps: ["Under Niche, name one product for one customer.", "Press Run; a run takes some minutes.", "Read the report, tab by tab, and its References."],
  },
  {
    id: "about", href: "/about", title: "About the ERW",
    line: "What the warehouse holds, where each figure comes from, and its terms.",
    steps: ["Read what the ERW is.", "Under How data gets in, open Every table and source.", "Under Tables, pick a table and read its source report."],
  },
];

/** Hostile read P10 (4 December 2026): the reviewer's limits in one line under the doors, read from lib/reviewer.ts,
 * never typed: the link's last day (EXPIRES, a UTC moment) and the caps lib/reviewercap.ts counts a day. */
export const REVIEW_LIMITS = `Your review link works until the end of ${new Date(EXPIRES).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" })} (UTC). With it, Ask answers up to ${ASK_QUESTIONS_PER_TOKEN_DAY} questions a day and Thesis Builder starts up to ${THESIS_RUNS_PER_TOKEN} runs a day.`;

type CatalogueLike = { table_name: string; n_rows: number | null; last_run: string | null };

/** Tables, their rows and the newest refresh, from the live catalogue's public rows, counted as /about counts them
 * (lib/about.ts `open`, chain 805): a table held whole as "license needed" is left out; one held only for some grids or
 * rows shows its other rows, so it counts. Brand read B9 (4 December 2026): /start said 114 tables where /about said 107. */
export function startCounts(all: CatalogueLike[]): { tables: number; rows: number; newest: string | null } {
  const rows = all.filter((r) => !licenseNeeded(r.table_name) || licenseByGrid(r.table_name) || licenseByRow(r.table_name));
  let total = 0;
  let newest: string | null = null;
  for (const r of rows) {
    total += Number(r.n_rows ?? 0);
    if (r.last_run && (newest === null || r.last_run > newest)) newest = r.last_run;
  }
  return { tables: rows.length, rows: total, newest };
}

type SourceLike = { publisher: string; report: string };

/** The publishers of the source registry, each counted once: a publisher written with its short name in brackets in one
 * row ("California ISO (CAISO)") and without it in another ("CAISO", "California ISO") is one; the ERW's own derived
 * sources and the news stories are not counted. */
export function publisherCount(sources: SourceLike[]): number {
  const rows = sources.filter((s) => !s.report.startsWith("news stories") && !/^Energy Research Warehouse/i.test(s.publisher.trim()));
  const short = new Map<string, string>();
  const parts = (p: string) => {
    const m = /^(.*?)\s*\(([^()]+)\)\s*$/.exec(p.trim());
    return m ? { name: m[1].trim(), abbr: m[2].trim() } : { name: p.trim(), abbr: null };
  };
  for (const s of rows) {
    const { name, abbr } = parts(s.publisher);
    if (abbr) short.set(name.toLowerCase(), abbr.toLowerCase());
  }
  const keys = new Set<string>();
  for (const s of rows) {
    const { name, abbr } = parts(s.publisher);
    const k = (abbr ?? short.get(name.toLowerCase()) ?? name).toLowerCase();
    if (k) keys.add(k);
  }
  return keys.size;
}
