// Chain 1017 (session 49600): what a card's picture is drawn from, and which chart types this page can draw. No imports beyond
// types, so the picker (facts.ts) and the drawing (Picture.tsx) read one list.
import type { Chart, Fmt } from "@/components/research/motion/types";

/** A card's picture: a finding's own chart, as data/findings/daily/findings.json holds it. The day's chart arrives as a line. */
export type Pic = Chart;

/** The chart types Picture.tsx draws. A finding of another type is not shown as a card until its picture is written. */
export const DRAWN: ReadonlySet<Chart["type"]> = new Set(["line", "area", "columns", "stairs", "bars", "slope", "ribbon", "diverging", "grid100", "stack"]);

/** A figure as its finding writes it: 49.7 with prefix "$" and suffix "B" is "$49.7B". */
export const say = (v: number, f: Fmt) => `${f.prefix ?? ""}${v.toLocaleString("en-US", { minimumFractionDigits: f.decimals, maximumFractionDigits: f.decimals })}${f.suffix ?? ""}`;

/** A card's size and its plate, by its place: the day's chart is the large one, on ink; the findings take two middles and five smalls. */
export const SIZE = ["l", "m", "s", "s", "m", "s", "s", "s"], TONE = ["ink", "fog", "paper", "cardinal", "fog", "paper", "fog", "paper"];

/** What a source card says: who published it, the warehouse tables it was computed from, and the day it was read. */
export type SourceInfo = { name: string; tables: string[]; read: string; note?: string };
