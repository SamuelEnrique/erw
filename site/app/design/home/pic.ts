// Chain 1017 (session 49600): what a card's picture is drawn from, and which chart types this page can draw. No imports beyond
// types, so the picker (facts.ts) and the drawing (Picture.tsx) read one list.
import type { Chart, Fmt } from "@/components/research/motion/types";

/** A card's picture: a finding's own chart, as data/findings/daily/findings.json holds it. The day's chart arrives as a line. */
export type Pic = Chart;

/** The chart types Picture.tsx draws. A finding of another type is not shown as a card until its picture is written. */
export const DRAWN: ReadonlySet<Chart["type"]> = new Set(["line", "area", "columns", "stairs", "bars", "slope", "ribbon", "diverging", "grid100", "stack"]);

/** A figure as its finding writes it: 49.7 with prefix "$" and suffix "B" is "$49.7B". */
export const say = (v: number, f: Fmt) => `${f.prefix ?? ""}${v.toLocaleString("en-US", { minimumFractionDigits: f.decimals, maximumFractionDigits: f.decimals })}${f.suffix ?? ""}`;

/** A card's form. The day's chart, first, is "lead": its sentence beside a wide picture. After it the form follows the picture:
 *  "n" leads with one large figure (a slope's end), "b" sets ranked bars beside the sentence, "s" is a picture over a sentence. */
export type Form = "lead" | "n" | "b" | "s";
export const formOf = (pic: Pic, i: number): Form => (i === 0 ? "lead" : pic.type === "slope" ? "n" : pic.type === "bars" ? "b" : "s");
/** The columns of twelve the second and third cards take: bars want seven and a large figure five; two alike share evenly. */
export const spanOf = (a: Form | undefined, b: Form | undefined): [number, number] => (a === "b" && b === "n" ? [7, 5] : a === "n" && b === "b" ? [5, 7] : [6, 6]);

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
