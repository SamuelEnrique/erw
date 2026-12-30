"use client";
// Chain 820 (session 12801, the personal laptop): the look parts (docs/reviews/scv-2026-12-04/look-parts.md).
// YearBars: one bar a year. Every bar ink; exactly one in cardinal, the highlighted series (the last full year unless the
// page names another); a year short of twelve months hatched and named in words on its bar ("2026, to date"). Each
// value written above its bar in mono. No legend box, no frame, no grid: the figures are written, so no scale is drawn,
// only the zero line in ink. A year far above the rest (more than twice the next highest, as Texas's 2021) is broken
// and written, as the battery page's 2021 is (docs/brand.md, section 6): its bar stops at the top of the scale with a
// white break across it, its figure written whole. One optional short note, placed where no bar or figure reaches; where no such place
// exists it is written under the chart. The source line under it. Hover or the arrow keys show a year's card (fog, a
// rule-colored edge); a table of the same figures is there for a screen reader. Plain SVG; colors are tokens.
import { useState, type KeyboardEvent, type ReactNode } from "react";

export type YearBar = {
  /** the year as written under its bar ("2024") */
  year: string;
  /** the figure, null where the warehouse does not hold it */
  value: number | null;
  /** months held of twelve; a year with fewer is incomplete */
  months?: number;
  /** an incomplete year, whatever months says */
  partial?: boolean;
};

export type YearBarsProps = {
  /** unique on the page: names the hatch pattern */
  id: string;
  bars: YearBar[];
  /** the unit, in the card and the table ("USD/MWh") */
  unit: string;
  /** the chart's name for a screen reader and the table's caption */
  label: string;
  /** a title line above the chart, sentence case ("Market energy by year, USD/MWh") */
  title?: string;
  /** the year drawn in cardinal; the last full year with a figure by default */
  highlight?: string;
  /** one short note, at most 60 characters, placed where no bar reaches */
  note?: string;
  /** the source line under the chart */
  source?: ReactNode;
  /** how a figure is written; two decimals by default */
  fmt?: (v: number) => string;
  /** break a year far above the rest (true by default) */
  breaks?: boolean;
  /** the words on an incomplete year's bar */
  partialWords?: (b: YearBar) => string;
  /** chain 800, session 13130 (laptop audit LA68): the words on an incomplete year's bar by year, for a server page,
   *  which cannot hand a function to this client part; a year not named takes partialWords */
  partialSays?: Record<string, string>;
};

export const W = 760, H = 280, PAD_X = 8, TOP = 26, BOTTOM = 30, CHAR = 6.6, NOTE_MAX = 60, BREAK_RATIO = 2;
const two = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
export const isPartial = (b: YearBar) => b.partial === true || (b.months !== undefined && b.months < 12);
export const toDate = (b: YearBar) => `${b.year}, to date`;

/** The year drawn in cardinal: the one named, if it has a figure and is full; else the last full year with a figure. */
export function highlighted(bars: YearBar[], named?: string): number {
  const ok = (b: YearBar) => b.value !== null && !isPartial(b);
  const k = named === undefined ? -1 : bars.findIndex((b) => b.year === named && ok(b));
  if (k >= 0) return k;
  for (let i = bars.length - 1; i >= 0; i -= 1) if (ok(bars[i])) return i;
  return -1;
}

export type Geometry = {
  y: (v: number) => number; gw: number; bw: number; x0: (i: number) => number;
  /** the top of the scale when a year is broken, else null; a bar above it stops there */
  cap: number | null;
  /** for each bar, the highest point a mark of it reaches (its figure's top, or its words' when they stand above) */
  reach: number[];
  /** an incomplete year's words: across its bar, up it, or above its figure on one line or two; x is the middle */
  words: { kind: "across" | "up" | "above"; x: number; y: number; lines: string[] }[];
};

/** Two lines of words at their last comma, else their last space: "2026, to date" is "2026," and "to date". */
export function twoLines(t: string): string[] {
  const k = t.lastIndexOf(", ") >= 0 ? t.lastIndexOf(", ") + 1 : t.lastIndexOf(" ");
  return k > 0 ? [t.slice(0, k).trim(), t.slice(k).trim()] : [t];
}

/** The top of the scale when one year stands far above the rest: 1.25 times the next highest; else null. */
export function capOf(vals: number[]): number | null {
  const up = vals.filter((v) => v > 0).sort((a, b) => b - a);
  if (up.length < 3 || up[0] <= BREAK_RATIO * up[1]) return null;
  return up[1] * 1.25;
}

export function geometry(bars: YearBar[], fmt: (v: number) => string, partialWords: (b: YearBar) => string, breaks = true): Geometry {
  const vals = bars.map((b) => b.value).filter((v): v is number => v !== null);
  const cap = breaks ? capOf(vals) : null;
  const hi = cap ?? (Math.max(0, ...vals) || 1), lo = Math.min(0, ...vals);
  const y = (v: number) => TOP + 18 + ((hi - v) / (hi - lo || 1)) * (H - TOP - 18 - BOTTOM);
  const gw = (W - 2 * PAD_X) / Math.max(1, bars.length);
  const bw = Math.min(64, gw * 0.62);
  const x0 = (i: number) => PAD_X + i * gw + (gw - bw) / 2;
  const reach: number[] = [], words: Geometry["words"] = [];
  bars.forEach((b, i) => {
    if (b.value === null) { reach.push(y(0) - 18); words.push({ kind: "above", x: 0, y: 0, lines: [] }); return; }
    const top = y(Math.min(cap ?? Infinity, Math.max(0, b.value))), base = y(Math.min(0, b.value));
    let r = top - 6 - 12;  // the figure's top, 12 px text standing 6 over the bar
    const said = partialWords(b), cx = x0(i) + bw / 2, tw = said.length * CHAR;
    // a middle that keeps words of a given width inside the drawing
    const inside = (w: number) => Math.min(Math.max(cx, PAD_X + w / 2), W - PAD_X - w / 2);
    if (isPartial(b)) {
      if (bw >= tw + 8 && base - top >= 22) words.push({ kind: "across", x: cx, y: (top + base) / 2 + 4, lines: [said] });
      else if (base - top >= tw + 12) words.push({ kind: "up", x: cx + 4, y: (top + base) / 2, lines: [said] });
      else if (tw <= gw - 4) { words.push({ kind: "above", x: inside(tw), y: top - 6 - 14, lines: [said] }); r -= 14; }
      else {
        // wider than its column: two lines above the figure, so it neither runs over a neighbour's figure nor off the edge
        const lines = twoLines(said), w = Math.max(...lines.map((l) => l.length * CHAR));
        words.push({ kind: "above", x: inside(w), y: top - 6 - 14 - 13 * (lines.length - 1), lines });
        r -= 14 + 13 * (lines.length - 1);
      }
    } else words.push({ kind: "above", x: 0, y: 0, lines: [] });
    reach.push(r);
  });
  return { y, gw, bw, x0, cap, reach, words };
}

/** Where the note goes: the left edge of the first span, from the left, where a line of the note clears every bar's
 *  marks under it by 6 px; null when no span is wide enough (the note is then written under the chart). */
export function notePlace(note: string, g: Geometry, n: number): number | null {
  if (note.length > NOTE_MAX) return null;
  const nw = note.length * CHAR, bottom = TOP + 2;  // the note's line runs from TOP - 12 to TOP + 2
  for (let x = PAD_X; x + nw <= W - PAD_X; x += 4) {
    let clear = true;
    for (let i = 0; i < n && clear; i += 1) {
      const a = PAD_X + i * g.gw, b = a + g.gw;  // a bar's whole column, its figure included
      if (b > x && a < x + nw && g.reach[i] < bottom + 6) clear = false;
    }
    if (clear) return x;
  }
  return null;
}

export function YearBars({ id, bars, unit, label, title, highlight, note, source, fmt = two, breaks = true, partialWords: wordsOf = toDate, partialSays }: YearBarsProps) {
  const [on, setOn] = useState<number | null>(null);
  const partialWords = (b: YearBar) => partialSays?.[b.year] ?? wordsOf(b);
  const g = geometry(bars, fmt, partialWords, breaks);
  const hk = highlighted(bars, highlight);
  const nx = note ? notePlace(note, g, bars.length) : null;
  const hatch = `${id}-hatch`;
  const cardWords = (b: YearBar) => (b.value === null ? "not held" : `${fmt(b.value)} ${unit}`);
  // a year not held claims no months (session 12815: it said "12 months held")
  const held = (b: YearBar) => (b.value === null ? "" : isPartial(b) ? `${b.months ?? "some"} of 12 months held` : "12 months held");
  const key = (e: KeyboardEvent<HTMLDivElement>) => {
    const last = bars.length - 1;
    const next = e.key === "ArrowRight" ? Math.min(last, (on ?? -1) + 1) : e.key === "ArrowLeft" ? Math.max(0, (on ?? bars.length) - 1)
      : e.key === "Home" ? 0 : e.key === "End" ? last : e.key === "Escape" ? null : undefined;
    if (next === undefined) return;
    e.preventDefault();
    setOn(next);
  };
  return (
    <figure data-look="year-bars" className="m-0">
      {title ? <figcaption className="mb-2 text-sm font-medium text-ink">{title}</figcaption> : null}
      <div data-bars-hover="1" className="relative" role="group" tabIndex={0} aria-label={`${label}. Arrow keys read each year.`} onKeyDown={key} onMouseLeave={() => setOn(null)} onBlur={() => setOn(null)}>
        <svg viewBox={`0 0 ${W} ${H}`} className="w-full" role="img" data-time-axis="bare" aria-label={label}>
          <defs>
            <pattern id={hatch} width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <rect width="6" height="6" style={{ fill: "var(--color-surface)" }} />
              <rect width="2.4" height="6" style={{ fill: "var(--color-ink)" }} />
            </pattern>
          </defs>
          {bars.map((b, i) => {
            const x = g.x0(i), cx = x + g.bw / 2, w = g.words[i];
            if (b.value === null) {
              return (
                <g key={b.year} data-year={b.year} data-bar="none">
                  <text x={cx} y={g.y(0) - 6} textAnchor="middle" style={{ fill: "var(--color-muted)" }}>not held</text>
                  <text x={cx} y={H - BOTTOM + 18} textAnchor="middle" style={{ fill: "var(--color-ink)" }}>{b.year}</text>
                </g>
              );
            }
            const top = g.y(Math.min(g.cap ?? Infinity, Math.max(0, b.value))), base = g.y(Math.min(0, b.value));
            const part = isPartial(b), hl = i === hk, broken = g.cap !== null && b.value > g.cap;
            const bar = part ? "hatched" : hl ? "highlight" : "ink";
            return (
              <g key={b.year} data-year={b.year} data-bar={bar} data-broken={broken ? "1" : undefined}>
                <rect x={x} y={top} width={g.bw} height={Math.max(0.5, base - top)} stroke="none"
                  fill={part ? `url(#${hatch})` : undefined} style={part ? { stroke: "var(--color-ink)", strokeWidth: 1 } : { fill: hl ? "var(--color-accent)" : "var(--color-ink)" }} />
                {broken ? <path data-break="1" d={`M${x - 2} ${top + 22} L${x + g.bw + 2} ${top + 14} M${x - 2} ${top + 28} L${x + g.bw + 2} ${top + 20}`} style={{ stroke: "var(--color-surface)", strokeWidth: 3, fill: "none" }} /> : null}
                <text data-value="1" x={cx} y={top - 6} textAnchor="middle" style={{ fill: hl ? "var(--color-accent)" : "var(--color-ink)", fontFamily: "var(--font-mono)" }}>{fmt(b.value)}</text>
                {part ? (
                  <text data-partial-words="1" x={w.x} y={w.y} textAnchor="middle" transform={w.kind === "up" ? `rotate(-90 ${w.x} ${w.y})` : undefined}
                    style={{ fill: "var(--color-ink)", stroke: "var(--color-surface)", strokeWidth: w.kind === "above" ? 0 : 4, paintOrder: "stroke" }}>
                    {w.lines.length > 1 ? w.lines.map((l, k) => <tspan key={k} x={w.x} dy={k ? 13 : 0}>{l}</tspan>) : partialWords(b)}
                  </text>
                ) : null}
                <text x={cx} y={H - BOTTOM + 18} textAnchor="middle" style={{ fill: "var(--color-ink)" }}>{b.year}</text>
              </g>
            );
          })}
          <line x1={PAD_X} x2={W - PAD_X} y1={g.y(0)} y2={g.y(0)} style={{ stroke: "var(--color-ink)" }} strokeWidth={1} />
          {note && nx !== null ? <text data-note="chart" x={nx} y={TOP} style={{ fill: "var(--color-muted)" }}>{note}</text> : null}
          {bars.map((b, i) => (
            <rect key={`hit-${b.year}`} data-hit="1" x={PAD_X + i * g.gw} y={0} width={g.gw} height={H} fill="transparent" onMouseEnter={() => setOn(i)} onClick={() => setOn(i)} />
          ))}
        </svg>
        {on !== null && bars[on] ? (
          <div data-card="1" className="pointer-events-none absolute top-0 z-10 border border-rule bg-paper px-3 py-2 text-sm"
            style={{ left: `${((g.x0(on) + g.bw / 2) / W) * 100}%`, transform: on > bars.length / 2 ? "translateX(-100%)" : undefined }}>
            <div className="text-xs text-ink">{bars[on].year}</div>
            <div className="font-mono text-ink">{cardWords(bars[on])}</div>
            {held(bars[on]) ? <div className="text-xs text-muted">{held(bars[on])}</div> : null}
          </div>
        ) : null}
        <p className="sr-only" aria-live="polite">{on !== null && bars[on] ? [`${bars[on].year}: ${cardWords(bars[on])}`, held(bars[on])].filter(Boolean).join(", ") : ""}</p>
      </div>
      {note && nx === null ? <p data-note="below" className="mb-0 mt-1 max-w-[68ch] text-xs text-muted">{note}</p> : null}
      <table className="sr-only" data-sr-table="1">
        <caption>{label}</caption>
        <thead><tr><th scope="col">Year</th><th scope="col">{unit}</th><th scope="col">Months held</th></tr></thead>
        <tbody>
          {bars.map((b) => (
            <tr key={b.year}><th scope="row">{b.year}</th><td>{b.value === null ? "not held" : fmt(b.value)}</td><td>{b.value === null ? "not held" : isPartial(b) ? (b.months ?? "some") : 12}</td></tr>
          ))}
        </tbody>
      </table>
      {source ? <p data-source="1" className="mb-0 mt-2 max-w-[68ch] text-xs text-muted">{source}</p> : null}
    </figure>
  );
}
