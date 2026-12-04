// Energy Research Warehouse (ERW) site, session 12600 (chain 810): what a finding in the motion layout is drawn from.
// One finding a day on /research: the frame of the posts (motion/src/Post.tsx, approved 17 November 2026: the header
// "ERW Research", a plain title, the chart, then the source line), drawn in the page and not as a video. The chart
// type varies from finding to finding; the frame does not (the owner's rule of 26 November 2026).
// No number is typed in a component: every figure is in the finding's own file (data/findings/daily/findings.json),
// written by docs/reviews/scv-2026-12-04/research-queue/build_queue.py from a warehouse table.

/** How a chart writes a figure: 49.7 with prefix "$" and suffix "B" is "$49.7B". */
export type Fmt = { decimals: number; prefix?: string; suffix?: string };

export type Point = { label: string; value: number };

export type Columns = { type: "columns"; fmt: Fmt; points: Point[]; mark?: string };
export type Line = { type: "line"; fmt: Fmt; points: Point[]; zero?: boolean };
export type Area = { type: "area"; fmt: Fmt; points: Point[]; max?: number };
export type Bars = { type: "bars"; fmt: Fmt; rows: Point[]; mark?: string };
export type Multiples = { type: "multiples"; fmt: Fmt; x: string[]; panels: { name: string; values: (number | null)[] }[]; mark?: string; zero?: boolean };
export type Ribbon = { type: "ribbon"; fmt: Fmt; x: string[]; upper: { name: string; values: number[] }; lower: { name: string; values: number[] }; gap: string };
export type Slope = { type: "slope"; fmt: Fmt; left: string; right: string; rows: { label: string; a: number; b: number }[]; mark?: string };
export type Blocks = { type: "blocks"; fmt: Fmt; rows: Point[]; mark?: string };
export type Heat = { type: "heat"; fmt: Fmt; rows: string[]; cols: string[]; values: (number | null)[][]; ticks: { at: number; label: string }[]; low: number; high: number };
export type Stack = { type: "stack"; fmt: Fmt; x: string[]; series: { name: string; values: number[] }[]; mark?: string };
export type Grid100 = { type: "grid100"; fmt: Fmt; steps: Point[]; of: string };
export type Diverging = { type: "diverging"; fmt: Fmt; rows: Point[]; right: string; left: string };
export type Dots = { type: "dots"; fmt: Fmt; rows: { label: string; value: number; note?: string }[]; mark?: string; from?: number };
export type Stairs = { type: "stairs"; fmt: Fmt; points: Point[]; base: string };

export type Chart = Columns | Line | Area | Bars | Multiples | Ribbon | Slope | Blocks | Heat | Stack | Grid100 | Diverging | Dots | Stairs;
export type ChartType = Chart["type"];

/** A film that already exists for a finding the owner posted: offered beside the chart, never in its place. */
export type Film = { src: string; poster?: string; shape: string; posted: string };

export type Finding = {
  id: string;
  date: string;              // the day it is the day's finding, YYYY-MM-DD
  approved: boolean;         // only the owner sets this (docs/reviews/scv-2026-12-04/research-queue.md)
  posted?: string;           // the day the owner posted it himself, when he did
  topic: string;             // one of the system's parts: power prices, demand, generation mix, ...
  title: string;             // plain and descriptive, at most two lines in the frame
  chart: Chart;
  source: string;            // begins "Source:"
  sentence: string;          // the figure in one sentence
  table: string[];           // the warehouse table or tables it was computed from
  publisher: string;
  retrieved: string;         // the day the warehouse last took the table from its publisher, YYYY-MM-DD
  read: string;              // the day the table was read from the warehouse, YYYY-MM-DD
  csv: { name: string; columns: string[]; rows: (string | number | null)[][] };
  films?: Film[];
};
