// Session 12202 (chain 800, part E): the start page's words and counts (app/start/page.tsx). No battery, no price board
// and no other tool than the six doors is named here (Samuel's ruling of 4 December 2026).

/** Samuel's one-line description of the ERW, 16 November 2026, word for word. */
export const ERW_SENTENCE = "The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools.";

// session 12211 (hostile read P10): the reviewer link's end and caps, for REVIEW_LIMITS below
// session 14100 (Samuel's ruling B1 of 6 December 2026): a reviewer cannot start a Thesis run, so the line no longer
// names Thesis runs, and thesisRuns (lib/thesis/runwords.ts) is no longer read here
import { ASK_QUESTIONS_PER_TOKEN_DAY, EXPIRES } from "@/lib/reviewer";
// session 14000 (review page question 13, its default): Ask's daily count per address, as the server reads it
import { readLimits } from "@/lib/chat/limits";

/** The count of Thesis runs over the whole review, or null while only the day's count holds. Null: migration 041 is not
 *  applied (Samuel's question 4 on docs/reviews/scv-2026-12-04.md, default no). Applying it is the moment to set this to
 *  the server's runCap() (lib/thesis/access.ts; THESIS_RUNS_PER_TOKEN unless REVIEWER_THESIS_RUNS says otherwise): the Run
 *  box switches by itself, from the database's answer, and this line must say the same. */
export const THESIS_REVIEW_CAP: number | null = null;

export type Door = { id: string; href: string; title: string; line: string; steps: [string, string, string] };

/** Session 14100 (Samuel's ruling B1 of 6 December 2026): the Thesis door's steps while a reviewer's showcase holds no
 * finished report (showcaseFor(true) empty): no step sends the reader to a report the page does not show. */
export const THESIS_STEPS_NONE: [string, string, string] = ["Read how a run builds a report, in order.", "Read what each tab of a report holds.", "See the form a run starts from; live runs are off here."];

/** The six doors as /start draws them: the Thesis door's steps follow the reviewer's showcase. */
export function doorsFor(reports: number): Door[] {
  return DOORS.map((d) => (d.id === "thesis" && reports === 0 ? { ...d, steps: THESIS_STEPS_NONE } : d));
}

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
    // session 13030 (first-visit S4): the door's own word for who pays, not "a large load"
    line: "What a datacenter pays for power, grid by grid.",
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
    // session 14100 (ruling B1): a reviewer reads the finished reports; live runs are off for this preview
    steps: ["Open one of the finished reports.", "Read it tab by tab, with its charts and References.", "See the form a run starts from; live runs are off here."],
  },
  {
    id: "about", href: "/about", title: "About the ERW",
    line: "What the warehouse holds, where each figure comes from, and its terms.",
    steps: ["Read what the ERW is.", "Under How data gets in, open Every table and source.", "Under Tables, pick a table and read its source report."],
  },
];

/** Hostile read P10 (4 December 2026): the reviewer's limits in one line under the doors, read from lib/reviewer.ts,
 * never typed: the link's last day (EXPIRES, a UTC moment) and the caps lib/reviewercap.ts counts a day. Session 13070
 * (laptop audit LA5): Thesis Builder's part is thesisRuns(), the words of the Run box's own line, from the same constant. */
/** Session 14000 (review page question 13, its default; the first-visit read's K17): the number of questions a day Ask
 * answers a reviewer, as the server counts it. Two daily counts hold at once in app/api/ask/route.ts: the address's
 * (lib/chat/limits.ts readLimits, per_visitor_per_day: 15 in lib/chat/limits.json unless the server's
 * ASK_PER_VISITOR_PER_DAY says otherwise) and the link's (lib/reviewercap.ts, ASK_QUESTIONS_PER_TOKEN_DAY: 20). The
 * smaller binds; until this session the line said the link's 20 while the server stopped a reviewer at 15. When the
 * ceilings cannot be read the server answers no question at all, and the line keeps the link's count. */
export function askReviewDay(env: Record<string, string | undefined> = process.env): number {
  const perAddress = readLimits(env)?.per_visitor_per_day;
  return perAddress === undefined ? ASK_QUESTIONS_PER_TOKEN_DAY : Math.min(perAddress, ASK_QUESTIONS_PER_TOKEN_DAY);
}

export const REVIEW_LIMITS = `Your review link works until the end of ${new Date(EXPIRES).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" })} (UTC). With it, Ask answers up to ${askReviewDay()} questions a day.`;
