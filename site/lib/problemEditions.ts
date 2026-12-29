// Session 293 (Samuel's ruling 8a of 14 October 2026): the dated editions of the problem sets. Each edition is every
// set as lib/problems.ts built it on its date, frozen in data/problem_editions/<date>.json by
// scripts/build-problem-edition.mjs, with each question's rows in public/problems/<date>/<slug>-<id>.csv. The live sets
// move as the tables update; an edition does not, so a class can answer what its teacher prepared.
import fs from "node:fs";
import path from "node:path";
import type { Part, ProblemSet, Question } from "@/lib/problems";

// session 3650: an edition built before that session holds no one-line computation and no worked example
export type EditionQuestion = Omit<Question, "line"> & { line?: Part[]; rows: number; csv: string };
export type EditionSet = Omit<ProblemSet, "questions" | "example"> & { example?: Question | null; questions: EditionQuestion[] };
export type Edition = { date: string; built_at: string; note: string; sets: EditionSet[] };

const DIR = () => path.join(process.cwd(), "data", "problem_editions");

/** The editions held, newest first. */
export function editions(): string[] {
  return (JSON.parse(fs.readFileSync(path.join(DIR(), "index.json"), "utf-8")) as { editions: string[] }).editions;
}
/** Chain 1010 (TEA-18): the day an edition was replaced by a newer one (the day of the next edition), or null for the
 *  newest. The marks are in index.json beside the list (scripts/build-problem-edition.mjs writes them); a replaced
 *  edition stays listed and its pages stay, each saying so. */
export function replacedOn(date: string): string | null {
  const marks = (JSON.parse(fs.readFileSync(path.join(DIR(), "index.json"), "utf-8")) as { replaced?: Record<string, string> }).replaced ?? {};
  const d = marks[date];
  return typeof d === "string" && /^\d{4}-\d{2}-\d{2}$/.test(d) ? d : null;
}
/** Session 30083: a figure of a held grid's own market (isone:, miso:, nyiso:, pjm:) that an edition froze before the hold is
 *  drawn as the words, never the number; the file keeps what was built. EIA's figures of those grids (eia930:) are public and stay. */
const HELD_FIGURE = /\|(?:isone|miso|nyiso|pjm):/i;
const HELD_KEY = /"k":"[^"]*\|(?:isone|miso|nyiso|pjm):/i;
function withoutHeld<T>(x: T): T {
  if (Array.isArray(x)) return x.map(withoutHeld) as T;
  if (!x || typeof x !== "object") return x;
  if ("k" in x && "v" in x && HELD_FIGURE.test(String(x.k))) return "license needed" as T;
  return Object.fromEntries(Object.entries(x).map(([k, v]) => [k, withoutHeld(v)])) as T;
}
export function edition(date: string): Edition | null {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || !editions().includes(date)) return null;
  const e = JSON.parse(fs.readFileSync(path.join(DIR(), `${date}.json`), "utf-8")) as Edition;
  // session 30084: nor is the file of such a question offered: its rows hold the figures (site/proxy.ts keeps it shut)
  for (const s of e.sets) for (const q of s.questions) if (HELD_KEY.test(JSON.stringify(q))) q.csv = "";
  return withoutHeld(e);
}
/** Session 8901: whether an edition holds a set. A set added after the edition was built (the four of the whole country,
 *  after the edition of 15 October 2026) has no copy in it, so no page links to one. */
export function editionHolds(slug: string, date: string): boolean {
  return !!edition(date)?.sets.some((s) => s.slug === slug);
}
export const editionPath =(slug: string, date: string) => `/learn/problems/${slug}/${date}`;
export const teacherPath = (slug: string, date: string) => `/learn/problems/${slug}/${date}/teacher`;
/** Chain 1010 (TEA-17): the questions of an edition whose data file still holds the answer. An edition's students' copy
 *  shows no answer, but each question comes with a file of the rows it needs, and for a figure the page computes by a
 *  rule or a model (a bill's lines, a severance tax, a plant's revenue, the network's flows) the file's row IS that
 *  figure, under its check key. A question counts when its file has a row with no entity whose name is the key of a
 *  figure of its answer. Not counted: a figure read from a page file (pf|...: an input, as a table's row is), and the
 *  assumed round trip of the game's battery, which the question states and does not ask for. Returns the titles of
 *  the sets in which every question counts, and how many other questions do; null when a file cannot be read. */
const ASSUMED = new Set(["battery|round_trip_pct"]);
export function answersInFiles(date: string): { whole: string[]; others: number; ids: string[] } | null {
  const e = edition(date);
  if (!e) return null;
  try {
    const whole: string[] = [], ids: string[] = [];
    let others = 0;
    for (const s of e.sets) {
      const held = s.questions.filter((q) => {
        if (!/^\/problems\/\d{4}-\d{2}-\d{2}\/[a-z0-9-]+\.csv$/.test(q.csv)) return false;
        const keys = q.answer.flatMap((p) => (typeof p === "string" ? [] : [p.k])).filter((k) => !k.startsWith("pf|") && !k.startsWith("calc|") && !ASSUMED.has(k));
        if (!keys.length) return false;
        const lines = fs.readFileSync(path.join(process.cwd(), "public", ...q.csv.split("/").filter(Boolean)), "utf-8").split(/\r?\n/).filter((ln) => !ln.startsWith("#"));
        return keys.some((k) => lines.some((ln) => ln.includes(`,,${k},`) || ln.includes(`,,"${k}",`)));
      });
      ids.push(...held.map((q) => `${s.slug}-${q.id}`));
      if (held.length && held.length === s.questions.length) whole.push(s.title); else others += held.length;
    }
    return { whole, others, ids };
  } catch { return null; }
}
/** "four" for 4: a count in a sentence, in words up to twelve. */
export const countWord = (n: number) => ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"][n] ?? String(n);
/** "15 October 2026" for 2026-10-15. */
export const longDate = (d: string) => new Date(`${d}T12:00:00Z`).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
