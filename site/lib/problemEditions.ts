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
/** "15 October 2026" for 2026-10-15. */
export const longDate = (d: string) => new Date(`${d}T12:00:00Z`).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
