// Session 12202 (chain 800, part E): the start page's words and counts (app/start/page.tsx). No battery, no price board
// and no other tool than the six doors is named here (Samuel's ruling of 4 December 2026).

/** Samuel's one-line description of the ERW, 16 November 2026, word for word. */
export const ERW_SENTENCE = "The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools.";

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
    steps: ["Choose a grid, type a size in MW and press Show.", "Under How it runs, try Flexible and press Show again.", "Open All grids, then Sort and filter, and sort by a column."],
  },
  {
    id: "ask", href: "/ask", title: "Ask",
    line: "Ask the warehouse a question; every answer names its tables.",
    steps: ["Type a question about US power or gas.", "Read the answer and the figures in it.", "Open a table it cites."],
  },
  {
    id: "research", href: "/research", title: "Research",
    line: "Findings drawn from the tables, each with its chart and its data.",
    steps: ["Open the newest finding.", "Read its chart and its one-line finding.", "Download its data (CSV), or the Python or Stata file that rebuilds it."],
  },
  {
    id: "thesis", href: "/thesis", title: "Thesis Builder",
    line: "A market report on an energy niche, built from cited sources.",
    steps: ["Under Niche, name one product for one customer.", "Press Run; a run takes some minutes.", "Read the report, tab by tab, and its sources."],
  },
  {
    id: "about", href: "/about", title: "About the ERW",
    line: "What the warehouse holds, where each figure comes from, and its terms.",
    steps: ["Read what the ERW is.", "Open Data and methods.", "Pick a table and read its source."],
  },
];
