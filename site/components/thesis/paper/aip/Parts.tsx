// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): the chart parts the AI power thesis shares between its pages. All are plain
// HTML drawn on the server: a bar's length is its value on one scale (data-scale and data-bar, measured by
// docs/state/c1002/tools/paper_check.mjs), and a phone gets the same rows with the name over the track. The marks are the file's own
// (its legends): ink, red, grey and pale are filled; line and red-line are outlines; dash is a dashed outline; ink-line is striped; ring,
// red-ring and dot are points. The law of color stands at the head of news.css.
import type { CSSProperties, ReactNode } from "react";
import { T } from "../Rows";
import "./aip.css";

export type Mark = "ink" | "red" | "grey" | "pale" | "line" | "red-line" | "dash" | "firm" | "ink-line" | "ring" | "red-ring" | "dot";
const POINT = new Set<string>(["ring", "red-ring", "dot"]);
export const n = (v: number, d?: number) => `${v < 0 ? String.fromCharCode(8722) : ""}${Math.abs(v).toLocaleString("en-US", d === undefined ? { maximumFractionDigits: 4 } : { minimumFractionDigits: d, maximumFractionDigits: d })}`;
/** "25 to 50", or one figure where both ends are the same */
export const span = (lo: number, hi: number, d?: number) => (lo === hi ? n(lo, d) : `${n(lo, d)} to ${n(hi, d)}`);
/** The line of sources under a drawing. */
export const Src = ({ s }: { s: string }) => <T keep s={s} />;
/** The id of a company's own row on the page Companies: PaperShell opens that page for any address that begins with co-. */
export const slug = (name: string) => `co-${name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "")}`;
export const Co = ({ name }: { name: string }) => <a href={`#${slug(name)}`}>{name}</a>;
/** A square, ring or outline beside words, the same as in the legend. */
export const Swatch = ({ c }: { c: string }) => <i className="sw" data-c={c} aria-hidden="true" />;

/** One lane of a row: a bar from lo to hi, or a point where the mark is a point or both ends are one value. `from0` draws a value as
 * a bar from zero. `say` is the figure printed past its end; `tick` a second mark on the bar (a median). `open` leaves the far end off. */
export type Lane = { lo: number; hi: number; c: string; say?: ReactNode; tick?: number; open?: boolean; name?: string; /** print the figure before the bar */ before?: boolean };
export type Row = { name: ReactNode; note?: ReactNode; lanes: Lane[]; lead?: boolean; id?: string; side?: ReactNode };
export type Axis = { lo: number; hi: number; ticks: { v: number; say: ReactNode; /** shorter words for a phone; "" for none */ sm?: string }[]; /** a rule through every row, with its words over it */ mark?: Rule | Rule[] };
export type Rule = { v: number; say: ReactNode; red?: boolean };
/** Ticks at these values, each printed as a number. */
export const at = (vs: number[], unit = "") => vs.map((v) => ({ v, say: `${n(v)}${unit}` }));

/** Rows of ranges, bars or points on one scale. `room` is the space kept at the right for the last figure, `names` the width of the first
 * column, `groups` puts a ruled heading before a row (index of the first row of each group). */
export function Ranges({ id, rows, axis, room = 96, names = 300, groups, h = 14, side }: { id: string; rows: Row[]; axis: Axis; room?: number; names?: number; groups?: { at: number; say: ReactNode; end?: ReactNode }[]; h?: number; side?: number }) {
  const w = axis.hi - axis.lo, x = (v: number) => (100 * (v - axis.lo)) / w, rules = axis.mark ? [axis.mark].flat() : [], /* a rule's words stand on a line of their own, over the axis's numbers */ many = rules.some((m) => m.say !== "");
  const lines = axis.ticks.map((t) => <u key={String(t.v)} style={{ left: `${x(t.v)}%` }} data-zero={t.v === 0 && axis.lo < 0 ? 1 : undefined} />);
  return (
    <div className="rng" data-scale={id} style={{ "--names": `${names}px`, "--room": `${room}px`, "--side": side ? `${side}px` : undefined } as CSSProperties} data-side={side ? 1 : undefined}>
      <div className="rng-row rng-axis" aria-hidden="true"><span /><div className="rng-track"><div className="rng-in" style={many ? { height: 28 + 19 * rules.length } : undefined}>{axis.ticks.map((t) => <span key={String(t.v)} className="rng-tick" style={{ left: `${x(t.v)}%` }} data-first={x(t.v) < 2 ? 1 : undefined}>{t.sm === undefined ? t.say : <><span className="far">{t.say}</span><span className="near">{t.sm}</span></>}</span>)}{rules.map((m, i) => <span key={m.v} className="rng-mark-say" data-red={m.red ? 1 : undefined} data-left={x(m.v) > 60 ? 1 : undefined} style={{ ...(x(m.v) > 60 ? { right: `${100 - x(m.v)}%` } : { left: `${x(m.v)}%` }), ...(many ? { bottom: 26 + 19 * i } : {}) }}>{m.say}</span>)}</div></div>{side ? <span /> : null}</div>
      {rows.map((r, i) => { const g = groups?.find((q) => q.at === i); return (
        <div key={i} className="rng-of">
          {g ? <p className="rng-group"><b>{g.say}</b>{g.end ? <span>{g.end}</span> : null}</p> : null}
          <div className="rng-row" data-lead={r.lead ? 1 : undefined} id={r.id}>
            <p className="rng-name"><b>{r.name}</b>{r.note ? <span className="note">{r.note}</span> : null}</p>
            <div className="rng-track"><div className="rng-in">{lines}{rules.map((m) => <u key={m.v} className="rng-mark" data-red={m.red ? 1 : undefined} style={{ left: `${x(m.v)}%` }} />)}
              {r.lanes.map((q, k) => { const point = POINT.has(q.c) || q.lo === q.hi, a = x(q.lo), b = x(q.hi); return (
                <div key={k} className="rng-lane" style={{ height: h + 8 }}>
                  {point ? <i className="rng-pt" data-c={q.c} style={{ left: `${a}%` }} /> : <i className="rng-bar" data-c={q.c} data-bar={Math.round((q.hi - q.lo) * 1e6) / 1e6} data-open={q.open ? 1 : undefined} style={{ left: `${a}%`, width: `${b - a}%`, height: h }} />}
                  {q.tick === undefined ? null : <i className="rng-in-tick" style={{ left: `${x(q.tick)}%`, height: h + 6 }} />}
                  {q.say === undefined ? null : <span className="rng-say" data-before={q.before ? 1 : undefined} style={q.before ? { right: `calc(${100 - a}% + 8px)` } : { left: `calc(${b}% + ${point ? 12 : 8}px)` }}>{q.name ? <span className="rng-lane-name">{q.name}</span> : null}<span className="fig">{q.say}</span></span>}
                </div>); })}
            </div></div>
            {side ? <p className="rng-side">{r.side}</p> : null}
          </div>
        </div>); })}
    </div>
  );
}

/** Rows whose bar is made of parts, laid end to end from zero: what is sold and what is left, payments and a fee. `mark` is a rule through all. */
export function Stacks({ id, rows, top, room = 96, names = 300, h = 18, mark, side }: { id: string; top: number; room?: number; names?: number; h?: number; side?: number; mark?: { v: number; say: ReactNode }; rows: { name: ReactNode; note?: ReactNode; parts: { v: number; c: string; say?: ReactNode }[]; say?: ReactNode; side?: ReactNode; lead?: boolean; id?: string }[] }) {
  return (
    <div className="rng" data-scale={id} data-side={side ? 1 : undefined} style={{ "--names": `${names}px`, "--room": `${room}px`, "--side": side ? `${side}px` : undefined } as CSSProperties}>
      {mark ? <div className="rng-row rng-axis" aria-hidden="true"><span /><div className="rng-track"><div className="rng-in"><span className="rng-mark-say" data-left={mark.v / top > 0.6 ? 1 : undefined} style={mark.v / top > 0.6 ? { right: `${100 - (100 * mark.v) / top}%` } : { left: `${(100 * mark.v) / top}%` }}>{mark.say}</span></div></div>{side ? <span /> : null}</div> : null}
      {rows.map((r, i) => { const all = r.parts.reduce((a, q) => a + q.v, 0); return (
        <div key={i} className="rng-row" data-lead={r.lead ? 1 : undefined} id={r.id}>
          <p className="rng-name"><b>{r.name}</b>{r.note ? <span className="note">{r.note}</span> : null}</p>
          <div className="rng-track"><div className="rng-in">{mark ? <u className="rng-mark" style={{ left: `${(100 * mark.v) / top}%` }} /> : null}
            <div className="rng-lane rng-ends" style={{ height: h + 8 }}>{r.parts.filter((q) => q.v > 0).map((q, k) => <i key={k} className="rng-part" data-c={q.c} data-bar={q.v} style={{ width: `${(100 * q.v) / top}%`, height: h }}>{q.say ? <span className="rng-inside">{q.say}</span> : null}</i>)}
              {r.say === undefined ? null : <span className="rng-say" style={{ left: `calc(${(100 * all) / top}% + 8px)` }}><span className="fig">{r.say}</span></span>}</div>
          </div></div>
          {side ? <p className="rng-side">{r.side}</p> : null}
        </div>); })}
    </div>
  );
}

/** One mark a thing: squares in a row, in the order given. */
export const Squares = ({ of, label, size = 22 }: { of: { n: number; c: string }[]; label: string; size?: number }) => <p className="sqs" role="img" aria-label={label} style={{ "--sq": `${size}px` } as CSSProperties}>{of.flatMap((q, i) => Array.from({ length: q.n }, (_, k) => <i key={`${i}-${k}`} data-c={q.c} />))}</p>;

/** A figure in a table drawn as a short bar beside it, on one scale for the column. */
export const Mini = ({ v, top, c = "ink", say, wide = 90 }: { v: number; top: number; c?: string; say?: string; wide?: number }) => <span className="mini"><span className="fig">{say ?? n(v)}</span><i data-c={c} style={{ width: `max(1px, calc(var(--mini, ${wide}px) * ${v / top}))` }} /></span>;

/** A year and a month as a number of months since January 2025, for a drawing whose axis is time: "2026-08" or "2026-08-03". */
export const month = (s: string, end = false) => { const [y, m, d] = s.split("-").map(Number), days = new Date(Date.UTC(y, m, 0)).getUTCDate(); return (y - 2025) * 12 + (m - 1) + (d ? (d - (end ? 0 : 1)) / days : end ? 1 : 0); };
