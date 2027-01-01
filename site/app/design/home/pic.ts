// Chain 1017 (session 49600): what a card's picture is drawn from, and which chart types this page can draw. No imports beyond
// types, so the picker (facts.ts) and the drawing (Picture.tsx) read one list.
import type { Chart, Fmt } from "@/components/research/motion/types";

/** A card's picture: a finding's own chart, as data/findings/daily/findings.json holds it. The day's chart arrives as a line. */
export type Pic = Chart;

/** The chart types Picture.tsx draws. A finding of another type is not shown as a card until its picture is written. */
export const DRAWN: ReadonlySet<Chart["type"]> = new Set(["line", "area", "columns", "stairs", "bars", "slope", "ribbon", "diverging", "grid100", "stack"]);

/** A figure as its finding writes it: 49.7 with prefix "$" and suffix "B" is "$49.7B". */
export const say = (v: number, f: Fmt) => `${f.prefix ?? ""}${v.toLocaleString("en-US", { minimumFractionDigits: f.decimals, maximumFractionDigits: f.decimals })}${f.suffix ?? ""}`;

/** A card's form. The day's chart is "lead": a wide picture, its last value large, over its sentence. After it the form follows the
 *  picture: a slope is "n", led by the one figure it ends on; ranked bars are "b", set under their sentence as a table under its
 *  headline; anything else is "s", a picture over a sentence. */
export type Form = "lead" | "n" | "b" | "s";
export const formOf = (pic: Pic, dayChart: boolean): Form => (dayChart ? "lead" : pic.type === "slope" ? "n" : pic.type === "bars" ? "b" : "s");

/** The one figure a picture is about: the value its strong mark stands on, as the picture writes it ("73%") and as digits alone
 *  ("73"), which is how the card finds the same figure in its sentence. Nothing is computed that the picture does not already show. */
export function figureOf(pic: Pic): { said: string; digits: string } | null {
  let v: number | undefined;
  switch (pic.type) {
    case "line": case "area": case "columns": case "stairs": v = pic.points[pic.points.length - 1]?.value; break;
    case "bars": v = (pic.rows.find((r) => r.label === pic.mark) ?? pic.rows[0])?.value; break;
    case "slope": v = (pic.rows.find((r) => r.label === pic.mark) ?? pic.rows[0])?.b; break;
    case "ribbon": v = pic.upper.values[pic.x.length - 1] - pic.lower.values[pic.x.length - 1]; break;
    case "diverging": v = Math.max(...pic.rows.map((r) => r.value)); break;
    case "grid100": v = pic.steps[pic.steps.length - 1]?.value; break;
    case "stack": v = (pic.series.find((s) => s.name === pic.mark) ?? pic.series[0])?.values[pic.x.length - 1]; break;
    default: return null;
  }
  if (typeof v !== "number" || !Number.isFinite(v)) return null;
  return { said: say(v, pic.fmt), digits: say(v, { decimals: pic.fmt.decimals }) };
}

/** What a source card says: who published it, the warehouse tables it was computed from, and the day it was read. */
export type SourceInfo = { name: string; tables: string[]; read: string; note?: string };

const NBSP = String.fromCharCode(0xa0);
/** Pairs a line may not break inside: "USD 6.29", "14 to 20 December", "362 kg". The same words, joined by spaces that do not break. */
export const tied = (s: string) => s.replace(/\b(USD) (?=\d)/g, `$1${NBSP}`).replace(/(\d) to (\d+) (?=[A-Z])/g, `$1${NBSP}to${NBSP}$2${NBSP}`).replace(/(\d) (?=[A-Z][a-z]+\b[,.]?( |$))/g, `$1${NBSP}`).replace(/(\d) (?=(kg|MW|percent)\b)/g, `$1${NBSP}`);
