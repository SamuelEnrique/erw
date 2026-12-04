// Energy Research Warehouse (ERW) site, session 12600 (chain 810): the rules of Research's one finding a day, shared
// by the server and the browser. Nothing here holds a finding: the findings are data/findings/daily/, read on the
// server only (lib/daily.ts), so one the owner has not approved never travels to a reader's browser.
//
// How a day turns over: the page itself chooses the day's finding by the date, from the approved list. No scheduled
// job and no machine is needed for the page to move to the next day. The day is Pacific time, where the owner and the
// reviewers are; the browser chooses again when it opens the page, so a page built yesterday still shows today's.
import type { Finding } from "@/components/research/motion/types";

/** The day in Pacific time, as YYYY-MM-DD. */
export function todayPacific(now: Date = new Date()): string {
  const p = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Los_Angeles", year: "numeric", month: "2-digit", day: "2-digit" }).formatToParts(now);
  const get = (t: string) => p.find((x) => x.type === t)?.value ?? "";
  return `${get("year")}-${get("month")}-${get("day")}`;
}

/** Newest first. */
export const byNewest = (list: Finding[]) => [...list].sort((a, b) => (a.date < b.date ? 1 : a.date > b.date ? -1 : 0));

/** The finding a day shows: the one of that day, or else the newest before it (shown with its own date, so a day with
 *  none approved never shows an empty frame). Null only when nothing is dated that day or before. */
export function pickDay(list: Finding[], today: string): Finding | null {
  return byNewest(list).find((f) => f.date <= today) ?? null;
}

/** The findings of the days before the one shown, newest first. */
export function daysBefore(list: Finding[], shown: Finding | null): Finding[] {
  return shown ? byNewest(list).filter((f) => f.date < shown.date) : [];
}

/** "4 December 2026" */
export function dayWords(d: string): string {
  return new Date(`${d}T00:00:00Z`).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
}

/** When the warehouse took the finding's table from its publisher, beside the day the ERW read it (session 12603, window
 *  3's hostile read R9: "Read 4 December 2026" alone gave the ERW's own read, not the publisher's data). A finding on two
 *  tables holds the earlier of their days. "taken from the publisher on 24 October 2026" */
export function takenWords(f: Pick<Finding, "retrieved" | "table">): string {
  return `taken from the publisher on ${dayWords(f.retrieved)}${f.table.length > 1 ? " (the earliest of its tables)" : ""}`;
}

const cell = (v: string | number | null) => {
  const s = v === null ? "" : String(v);
  return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
};

/** A finding's data as a CSV, with the lines that say where every number came from. */
export function csvOf(f: Finding): string {
  const head = [
    `# ERW Research: ${f.title}`,
    `# ${f.source}`,
    `# Publisher: ${f.publisher}. ERW table${f.table.length > 1 ? "s" : ""}: ${f.table.join(", ")}.`,
    `# Taken from the publisher by ${f.retrieved}; read from the warehouse ${f.read}.`,
  ];
  return [...head, f.csv.columns.map(cell).join(","), ...f.csv.rows.map((r) => r.map(cell).join(","))].join("\n") + "\n";
}

/** A finding about a battery or storage is not shown to a reviewer (the owner's ruling of 4 December 2026). */
export const BATTERY = /batter|storage/i;

/** Words that claim more than a figure: a finding's title and sentence state what was measured and never that a change
 *  is significant, proven or a trend (finding 1 of docs/reviews/analysis-model-audit-2026-11-26.md: the hunt's five
 *  tests are not a test against chance, so no word on the page leans on them). */
export const CLAIMS = /\b(significan\w*|statistical\w*|proves?|proven|trend\w*|robust|confirm\w*|surg\w*|soar\w*|plung\w*|collaps\w*|skyrocket\w*|record|unprecedented)\b/i;
