"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44000): the drawings of a composed report page, one function a drawing, each
// made for the one thing it says. Values come in from lib/thesis/paper.ts (the report's own tables); a value printed on a
// drawing is the cell as the report writes it. Each is drawn for the width it measures; under 640 px the drawing is another
// one, not the same one smaller. No legend box: a thing is named beside itself.
import { useState, type KeyboardEvent, type PointerEvent, type ReactNode } from "react";
import { useWidth } from "@/components/svgchart";
import type { Point } from "@/lib/thesis/paper";

const INK = "var(--ink)", RED = "var(--cardinal)", FOG = "var(--fog)", GREY = "var(--grey)", HAIR = "var(--hair)", QUIET = "var(--quiet)", PALE = "var(--pale)";
const wide = (s: string, size = 13) => s.length * size * 0.54;
/** y positions pushed apart so that no two names touch, in order from the top */
function apart(ys: number[], gap: number, lo: number, hi: number): number[] {
  const o = ys.map((y, i) => ({ y, i })).sort((a, b) => a.y - b.y);
  for (let k = 0; k < o.length; k += 1) o[k].y = Math.max(o[k].y, k ? o[k - 1].y + gap : lo);
  for (let k = o.length - 1; k >= 0; k -= 1) o[k].y = Math.min(o[k].y, k < o.length - 1 ? o[k + 1].y - gap : hi);
  const out: number[] = []; for (const q of o) out[q.i] = q.y; return out;
}

/* ---------------------------------------------------------------- the fleet and what is being built */
const short = (p: string) => p.replace(/ Midscale Trains? .*/, "").replace(/ Trains? (\d)( and (\d))?$/, (_, a, __, b) => ` ${a}${b ? ` and ${b}` : ""}`).replace(" Phase ", " phase ").replace(/^Delfin FLNG 1$/, "Delfin").replace(/^Louisiana LNG phase 1$/, "Louisiana LNG");
type Words = { whole: string; after: string; rise: { v: number; say: string }; top: string; afterShort: string; running: string; runningNote: string; starting: string; startingNote: string; lost: string; lostNote: string };
/** in a drawing too, figures in the figures' face and words in the text's */
const Mixed = ({ s }: { s: string }) => <>{s.split(/(\d[\d.,]*%?)/).map((q, i) => <tspan key={i} className={i % 2 ? "n" : undefined}>{q}</tspan>)}</>;
const HALO = { paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 } as const;
/** The fleet as a stair: today's bar, then each year's plants standing on what came before. What the Strait took stands beside
 * today on the same scale. On a phone the stair lies on its side. */
export function Fleet({ running, starting, due, words, lead, foot, caption, source }: { source?: ReactNode; lead?: ReactNode; foot?: ReactNode; caption?: ReactNode; running: number; starting: number; due: { year: number; project: string; v: number }[]; words: Words }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const today = running + starting, years = [2027, 2028, 2029, 2030, 2031], small = W < 620, f = (v: number) => v.toFixed(2);
  const say = `Bcf/d. ${words.running} ${f(running)}; ${words.starting} ${f(starting)}; ${due.map((q) => `${q.year}: ${short(q.project)} ${f(q.v)}`).join("; ")}. ${words.top}. ${words.lost} ${words.lostNote}.`;
  const withSlots = (drawing: ReactNode) => <><div ref={box}>{lead ? <div className="lead-slot">{lead}</div> : null}{caption ? <div className="cap-slot">{caption}</div> : null}{drawing}</div>{source}{foot ? <div className="foot-slot">{foot}</div> : null}</>;
  if (W >= 1000) {
    // the stair at full width: the words stand in the two corners it leaves empty (news.css .lead-slot, .foot-slot)
    const S = 14, top = 78, base = top + 41 * S, Y = (v: number) => base - v * S, bw = 100, first = Math.round(W * 0.484), step = (W - bw - first) / 4, tw = 120, sx = Math.round(W * 0.172);
    let at = today;
    const cols = years.map((year, i) => { const from = at, of = due.filter((q) => q.year === year).map((q) => { const b = { ...q, y1: at, y2: at + q.v }; at += q.v; return b; }); return { year, x: first + step * i, from, to: at, of }; });
    const late = cols.slice(1).reduce((a, q) => a + q.to - q.from, 0), all = at - today;
    return (
      <div ref={box} className="stair">
        {lead ? <div className="lead-slot">{lead}</div> : null}{caption ? <div className="cap-slot">{caption}</div> : null}
        <div style={{ position: "relative" }}><svg width={W} height={base + 26} role="img" aria-label={say}>
          <rect x={0} y={Y(running)} width={tw} height={running * S} fill={INK} /><rect x={0} y={Y(today)} width={tw} height={starting * S - 1.5} fill={GREY} />
          <g style={{ fill: "#fff" }}><text x={10} y={Y(today) + 22} className="b" style={{ fill: "#fff" }}>{words.starting}</text><text x={10} y={Y(today) + 41} className="n" style={{ fill: "#fff", fontSize: 16 }}>{f(starting)}</text>
            <text x={10} y={Y(running) + 22} className="b" style={{ fill: "#fff" }}>{words.running}</text><text x={10} y={Y(running) + 41} className="n" style={{ fill: "#fff", fontSize: 16 }}>{f(running)}</text>{wrap(words.runningNote, 16).map((l, i) => <text key={l} x={10} y={Y(running) + 60 + i * 16} style={{ fill: "#fff" }}>{l}</text>)}</g>
          <text x={0} y={base + 19} className="b">Today</text>
          <line x1={0} x2={W} y1={Y(today)} y2={Y(today)} stroke={INK} strokeWidth="1.5" />
          <text x={tw + 12} y={Y(today) + 26} className="n" style={{ fontSize: 28 }}>{f(today)}</text>{wrap(words.whole, 34).map((l, i) => <text key={l} x={tw + 12} y={Y(today) + 45 + i * 16}>{l}</text>)}
          <rect x={sx} y={Y(today + 10)} width={bw} height={10 * S} fill={PALE} /><text x={sx + bw + 12} y={Y(today + 10) + 13} className="b">{words.lost}</text>{wrap(words.lostNote, 17).map((l, i) => <text key={l} x={sx + bw + 12} y={Y(today + 10) + 30 + i * 16}>{l}</text>)}
          {cols.map((q, i) => { const end = i === 4, y0 = Y(q.from); return (
            <g key={q.year}>
              {i ? <line x1={cols[i - 1].x + bw} x2={q.x} y1={y0} y2={y0} stroke={INK} /> : null}
              {q.of.map((b) => <rect key={b.project} x={q.x} y={Y(b.y2)} width={bw} height={Math.max(2, b.v * S - 1.5)} fill={RED} />)}
              <text x={q.x} y={Y(q.to) - 9} className="b" style={{ fontSize: 15 }}>{q.year}<tspan className="n" dx="8" style={{ fontSize: 18, fontWeight: 400, fill: RED }}>{f(q.to - q.from)}</tspan></text>
              {q.of.slice().reverse().map((b, m) => { const y = i ? y0 + 17 + 17 * m : apart(q.of.map((c) => (Y(c.y1) + Y(c.y2)) / 2 + 4.5), 17, 0, y0 - 6)[q.of.length - 1 - m]; return <text key={b.project} x={i ? (end ? q.x + bw : q.x) : q.x - 12} y={y} textAnchor={!i || end ? "end" : "start"}>{end ? short(b.project).replace(" phase ", " ") : short(b.project)} <tspan dx="5" className="n">{f(b.v)}</tspan></text>; })}
            </g>); })}
          <text x={W} y={Y(at) - 34} textAnchor="end" className="b">{words.top}</text>
          <path d={`M${cols[1].x},${Y(today) - 46}v7H${W}v-7`} fill="none" stroke={INK} /><text x={cols[1].x} y={Y(today) - 20} ><tspan className="n" style={{ fontSize: 18, fill: RED }}>{f(late)}</tspan><tspan dx="8">{words.after}, {Math.round((100 * late) / all)}% of what is being built</tspan></text>
          <rect x={first + 0.8} y={Y(today) + 20} width={bw - 1.6} height={words.rise.v * S} fill="#fff" stroke={RED} strokeWidth="1.6" /><text x={first + bw + 12} y={Y(today) + 35}>{words.rise.say}</text>
          <line x1={0} x2={tw} y1={base} y2={base} stroke={INK} />
        </svg>
        {foot ? <div className="foot-slot" style={{ left: Math.round((W + 40) / 4), top: Y(today) + 74 }}>{foot}</div> : null}</div>{source}
      </div>
    );
  }
  if (small) {
    const S = W / 40.4, items: React.ReactNode[] = [], ticks = [10, 20, 30, 40];
    let at = today, y = 118, last = 0;
    const rows = due.map((q) => { const from = at; at += q.v; return { ...q, from }; }), sum = (year: number) => due.filter((q) => q.year === year).reduce((a, q) => a + q.v, 0), late = due.filter((q) => q.year > 2027).reduce((a, q) => a + q.v, 0);
    items.push(<g key="t"><text x={0} y={33} className="b">Today</text>
      <rect x={0} y={41} width={running * S} height={26} fill={INK} /><rect x={running * S + 1} y={41} width={starting * S - 1} height={26} fill={GREY} />
      <text x={0} y={84} style={HALO}>{words.running} <tspan dx="5" className="n">{f(running)}</tspan></text><text x={running * S + 1} y={84} style={HALO}>{words.starting} <tspan dx="5" className="n">{f(starting)}</tspan></text></g>);
    rows.forEach((q, i) => {
      const head = q.year !== last; last = q.year;
      const x = q.from * S;
      items.push(<g key={q.project}><line x1={x + 0.5} x2={x + 0.5} y1={i ? y - (rows[i - 1].year !== q.year ? 27 : 17) : 92} y2={y + 7} stroke={INK} />{head ? <><line x1={0} x2={W} y1={y - 14} y2={y - 14} stroke={HAIR} /><text x={0} y={y + 5} className="b">{q.year}</text><text x={0} y={y + 22} className="n" style={{ fill: RED }}>{f(sum(q.year))}</text></> : null}
        <rect x={x} y={y - 6} width={Math.max(3, q.v * S)} height={13} fill={RED} />
        <text x={x - 8} y={y + 5} textAnchor="end" style={HALO}>{short(q.project)} <tspan dx="5" className="n">{f(q.v)}</tspan></text></g>);
      y += rows[i + 1]?.year !== q.year ? 34 : 24;
    });
    items.push(<g key="lost"><text x={at * S} y={y - 2} textAnchor="end" className="b">{words.top}</text><text x={at * S} y={y + 17} textAnchor="end"><tspan className="n" style={{ fill: RED }}>{f(late)}</tspan>, or {Math.round((100 * late) / (at - today))}%, {words.afterShort}</text><line x1={0} x2={W} y1={y + 8 + 20} y2={y + 8 + 20} stroke={INK} />
      <text x={0} y={y + 48} className="b">{words.lost}</text><rect x={0} y={y + 55} width={10 * S} height={20} fill={PALE} />{wrap(words.lostNote, 34).map((l, i) => <text key={l} x={10 * S + 8} y={y + 65 + i * 16}>{l}</text>)}
      <text x={0} y={y + 102} className="b">Next year</text><rect x={0.8} y={y + 110} width={words.rise.v * S} height={18} fill="#fff" stroke={RED} strokeWidth="1.6" /><text x={words.rise.v * S + 9} y={y + 124}>{words.rise.say}</text></g>);
    return withSlots(<svg width={W} height={y + 132} role="img" aria-label={say}>{ticks.map((q) => <g key={q}><line x1={q * S} x2={q * S} y1={17} y2={y - 14} stroke={HAIR} /><text x={q * S} y={11} textAnchor={q === 40 ? "end" : "middle"} className="n g">{q}</text></g>)}{items}</svg>);
  }
  const H = Math.max(500, Math.min(560, W * 0.68)), T = 12, B = 30, S = (H - T - B) / 41, Y = (v: number) => H - B - v * S;
  const bw = Math.min(58, W * 0.07), x0 = 30, lostX = x0 + bw + 138, first = lostX + bw + 62, step = (W - first - bw) / (years.length - 1);
  let base = today;
  const cols = years.map((year, i) => {
    const from = base, blocks = due.filter((q) => q.year === year).map((q) => { const b = { ...q, y1: base, y2: base + q.v }; base += q.v; return b; });
    return { year, x: first + step * i, from, to: base, blocks, side: i === 3 ? "under" : i % 2 ? "right" : "left", ys: i === 3 ? blocks.map((_, m) => Y(from) + 16 + 17 * (blocks.length - 1 - m)) : apart(blocks.map((b) => (Y(b.y1) + Y(b.y2)) / 2), 17, i % 2 ? Y(base) + 10 : 0, i % 2 ? H : Y(from) - 11) };
  });
  const note = wrap(words.lostNote, 18), top = Y(10) - 12 - note.length * 16;
  return withSlots(
      <svg width={W} height={H} role="img" aria-label={say}>
        {[10, 20, 30, 40].map((q) => <g key={q}><line x1={x0} x2={W} y1={Y(q)} y2={Y(q)} stroke={HAIR} /><text x={x0 - 8} y={Y(q) + 4} textAnchor="end" className="n g">{q}</text></g>)}
        <rect x={x0} y={Y(running)} width={bw} height={running * S} fill={INK} /><rect x={x0} y={Y(today)} width={bw} height={starting * S - 1.5} fill={GREY} />
        <text x={x0 + bw + 10} y={Y(running) + 13} className="b" style={HALO}>{words.running}</text><text x={x0 + bw + 10} y={Y(running) + 39} className="n" style={{ fontSize: 25, ...HALO }}>{f(running)}</text>
        {wrap(words.runningNote, 18).map((l, i) => <text key={l} x={x0 + bw + 10} y={Y(running) + 58 + i * 16} style={HALO}>{l}</text>)}
        <text x={x0 + bw + 10} y={Y(today) + 17} className="b" style={HALO}>{words.starting} <tspan dx="5" className="n">{f(starting)}</tspan></text>
        {wrap(words.startingNote, 21).map((l, i) => <text key={l} x={x0 + bw + 10} y={Y(today) + 34 + i * 16} style={HALO}>{l}</text>)}
        <text x={x0} y={H - 9} className="b">Today</text>
        <rect x={lostX + 1} y={Y(10)} width={bw - 2} height={10 * S} fill="#fff" stroke={INK} strokeWidth="1.6" strokeDasharray="5 3.5" />
        <text x={lostX} y={top + 8} className="b" style={HALO}>{words.lost}</text>{note.map((l, i) => <text key={l} x={lostX} y={top + 24 + i * 16} style={HALO}>{l}</text>)}
        {cols.map((q, i) => (
          <g key={q.year}>
            <line x1={i ? cols[i - 1].x + bw : x0 + bw} x2={q.x} y1={Y(q.from)} y2={Y(q.from)} stroke={INK} />
            {q.blocks.map((b, m) => <g key={b.project}>
              <rect x={q.x} y={Y(b.y2)} width={bw} height={Math.max(2, b.v * S - 1.5)} fill={RED} />
              {q.side === "under" ? null : <path d={q.side === "right" ? `M${q.x + bw + 2},${(Y(b.y1) + Y(b.y2)) / 2}L${q.x + bw + 8},${q.ys[m]}` : `M${q.x - 2},${(Y(b.y1) + Y(b.y2)) / 2}L${q.x - 8},${q.ys[m]}`} stroke={QUIET} fill="none" />}
              <text x={q.side === "under" ? q.x : q.side === "right" ? q.x + bw + 11 : q.x - 11} y={q.ys[m] + 4.5} textAnchor={q.side === "left" ? "end" : "start"} style={HALO}>{short(b.project)} <tspan dx="5" className="n">{f(b.v)}</tspan></text>
            </g>)}
            <text x={q.x + bw / 2} y={H - 9} textAnchor="middle" className="b">{q.year}</text>
          </g>))}
        <text x={W} y={Y(cols[cols.length - 1].to) - 9} textAnchor="end" className="b" style={HALO}>{words.top}</text>
        <line x1={x0} x2={W} y1={H - B} y2={H - B} stroke={INK} />
      </svg>
  );
}
function wrap(s: string, n: number): string[] {
  const out: string[] = [];
  for (const w of s.split(" ")) { const l = out[out.length - 1]; if (l !== undefined && l.length + 1 + w.length <= n) out[out.length - 1] = `${l} ${w}`; else out.push(w); }
  return out;
}

/* ---------------------------------------------------------------- volume: columns, and the capacity as a step over them */
export function Volume({ exports, running, withStarting }: { exports: Point[]; running: Point[]; withStarting: Point[] }) {
  const [box, W] = useWidth<HTMLDivElement>(800);
  const H = W < 560 ? 320 : 380, T = 34, B = W < 560 ? 44 : 26, n = exports.length, M = W < 560 ? 46 : 118, slot = (W - M) / n, bw = slot * 0.62, Y = (v: number) => T + (H - T - B) * (1 - v / 18.6);
  const step = (p: Point[]) => p.map((q, i) => `${i ? "L" : "M"}${slot * i},${Y(q.v!)}L${slot * (i + 1)},${Y(q.v!)}`).join("");
  const small = W < 560;
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`Bcf/d. Exports: ${exports.map((q) => `${q.x} ${q.say}`).join("; ")}. Capacity of the trains running: ${running.map((q) => `${q.x.slice(0, 4)} ${q.say}`).join("; ")}. With those starting up: ${withStarting.slice(-3).map((q) => q.say).join("; ")}.`}>
      {exports.map((q, i) => <g key={q.x}><rect x={slot * i + (slot - bw) / 2} y={Y(q.v!)} width={bw} height={Y(0) - Y(q.v!)} fill={i > n - 3 ? RED : "#CDC7BB"} />
        <text x={slot * i + slot / 2} y={H - 7} textAnchor="middle" className="g">{small ? `’${q.x.slice(2, 4)}` : q.x.slice(0, 4)}</text></g>)}
      <path d={step(running)} fill="none" stroke={INK} strokeWidth="2.5" />
      <path d={step(withStarting)} fill="none" stroke={INK} strokeWidth="1.5" strokeDasharray="4 3" />
      {exports.map((q, i) => (i > n - 3 ? <g key={q.x} stroke="#fff">{[running, withStarting].map((p, k) => (p[i].v! < q.v! ? <line key={k} x1={slot * i + (slot - bw) / 2} x2={slot * i + (slot + bw) / 2} y1={Y(p[i].v!)} y2={Y(p[i].v!)} strokeWidth={k ? 1.5 : 2.5} strokeDasharray={k ? "4 3" : undefined} /> : null))}</g> : null))}
      <line x1={0} x2={W} y1={Y(0)} y2={Y(0)} stroke={INK} />
      {exports.map((q, i) => { if (small) return <text key={q.x} x={slot * (i + 0.5)} y={H - 26} textAnchor="middle" className="n" style={{ fontSize: 12 }}>{q.v!.toFixed(1)}</text>; const top = Y(q.v!), cross = [running, withStarting].map((p) => Y(p[i].v!)).filter((y) => y > top + 2 && y < top + 30); return <text key={q.x} x={slot * (i + 0.5)} y={(cross.length ? Math.max(...cross) : top) + 19} textAnchor="middle" className="n" style={{ fontSize: small ? 12 : 14, fill: i > n - 3 ? "#fff" : INK }}>{q.say}</text>; })}
      {[{ p: withStarting, a: "with trains", b: "starting up" }, { p: running, a: "baseload", b: "running" }].map(({ p, a, b }, k) => { const y = Y(p[n - 1].v!) + (k ? 9 : 1); return <g key={a}><text x={slot * n + 6} y={y} className="n" style={{ fontSize: small ? 12.5 : 15 }}>{p[n - 1].say.split(" ")[0]}</text>{small ? null : <><text x={slot * n + 6} y={y + 16}>{a}</text><text x={slot * n + 6} y={y + 31}>{b}</text></>}</g>; })}
      {small ? <><path d={`M0,8h18`} stroke={INK} strokeWidth="2.5" /><text x={24} y={12}>Baseload running</text><path d="M150,8h18" stroke={INK} strokeWidth="1.5" strokeDasharray="4 3" /><text x={174} y={12}>With trains starting up</text></> : <text x={0} y={12} className="b"><tspan>The lines are baseload capacity; a plant can run above it</tspan></text>}
    </svg></div>
  );
}

/* ---------------------------------------------------------------- price: the dock against the world, the gap shaded */
export type Leg = { name: string; unit: string; where: ReactNode; cells: [string, string][]; read: ReactNode };
/** The two figures of the gap in the rows they were read from: their month stands under the chart's own, and one red line runs from
 * the gap to both. On a phone the lines on where each was read stand under the rows, so that nothing crosses the red line. */
function Trace({ legs, X, last, W, small }: { legs: Leg[]; X: (i: number) => number; last: number; W: number; small: boolean }) {
  const at = X(last), step = small ? 56 : X(1) - X(0), w = step - 3;
  return (
    <div className="redline">
      {legs.map((g, k) => { const n = g.cells.length; return (
        <div key={g.name} className="trace-leg" style={{ minHeight: small ? 148 : 122 }}>
          <span className="trace-line" style={{ left: at - 1, top: 0, height: small ? 77 : 36 }} />{k < legs.length - 1 ? <span className="trace-line" style={{ left: at - 1, top: small ? 125 : 84, bottom: 0 }} /> : null}
          <div className="trace-what" style={{ width: small ? at - 14 : at - step * n - 24 }}><b>{g.name}</b><span className="note">{g.unit}</span>{small ? null : <span className="trace-where">{g.where}</span>}</div>
          <table style={{ left: at - step * (n - 0.5), top: small ? 78 : 37, width: step * n }}><caption className="sr">{g.name}, {g.unit}</caption><thead><tr>{g.cells.map(([m]) => <th key={m} scope="col" style={{ width: step }}>{m.slice(0, 3)}</th>)}</tr></thead><tbody><tr>{g.cells.map(([m, v]) => <td key={m} className="fig">{v}</td>)}</tr></tbody></table>
          <span className="trace-ring" style={{ left: at - w / 2 - 1.5, top: small ? 77 : 36, width: w + 3 }} />
          <p className="trace-read" style={{ left: at + step / 2 + 10, top: small ? 80 : 39, width: W - at - step / 2 - 10 }}>{g.read}</p>
        </div>); })}
      {small ? <div className="trace-list">{legs.map((g) => <div key={g.name}>{g.where}</div>)}</div> : null}
    </div>
  );
}
export function Gap({ dock, home, europe, asia, gapWord, closes, after, legs, events = [] }: { after?: string; legs?: Leg[]; events?: { at: number; day: string; say: string }[]; dock: Point[]; home: Point[]; europe: Point[]; asia: Point[]; gapWord: string; closes: string }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const [at, setAt] = useState<number | null>(null);
  const small = W < 640, B = 28 + (events.length ? (small ? 22 : 78) : 0), H = (small ? 352 : 442) + B, T = 14, R = small ? 108 : 176, L = 30, n = europe.length;
  const X = (i: number) => L + 8 + ((W - L - R - 8) * i) / (n - 1), Y = (v: number) => T + (H - T - B) * (1 - v / 31);
  const line = (p: Point[]) => p.map((q, i) => (q.v === null ? "" : `${i && p[i - 1].v !== null ? "L" : "M"}${X(i).toFixed(1)},${Y(q.v).toFixed(1)}`)).join("");
  const last = dock.reduce((a, q, i) => (q.v === null ? a : i), 0), from = 2;
  const area = `${europe.slice(from, last + 1).map((q, i) => `${i ? "L" : "M"}${X(i + from)},${Y(q.v!)}`).join("")}${dock.slice(from, last + 1).map((_, i, a) => { const k = last - i; return `L${X(k)},${Y(dock[k].v!)}`; }).join("")}Z`;
  const S = [{ p: europe, c: RED, w: 3.2, name: "Europe" }, { p: asia, c: QUIET, w: 1.6, name: "Asia" }, { p: dock, c: INK, w: 3.2, name: small ? "Sabine Pass" : "Sabine Pass, at the dock" }, { p: home, c: QUIET, w: 1.6, name: "Henry Hub" }];
  const ends = S.map((s) => { let i = n - 1; while (s.p[i].v === null) i -= 1; return i; });
  const want = apart(S.map((s, k) => Y(s.p[ends[k]].v!)), 18, T, H - B);
  const place = (e: PointerEvent) => { const r = e.currentTarget.getBoundingClientRect(), px = e.clientX - r.left; setAt(Math.max(0, Math.min(n - 1, Math.round(((px - L - 8) / (W - L - R - 8)) * (n - 1))))); };
  const keys = (e: KeyboardEvent) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); setAt((v) => Math.max(0, Math.min(n - 1, (v ?? (d > 0 ? -1 : n)) + d))); } else if (e.key === "Escape") setAt(null); };
  const mid = small ? (Y(europe[last].v!) + Y(dock[last].v!)) / 2 : Y(dock[last].v!) - 52;
  return (
    <div ref={box} style={{ position: "relative", touchAction: "pan-y" }} tabIndex={0} role="group" aria-label="Prices by month. The arrow keys read each month's values." onPointerMove={place} onPointerDown={place} onPointerLeave={(e) => { if (e.pointerType !== "touch") setAt(null); }} onKeyDown={keys} onBlur={() => setAt(null)}>
      <svg width={W} height={H} aria-hidden="true">
        {[0, 10, 20, 30].map((t) => <g key={t}><line x1={L} x2={W - R} y1={Y(t)} y2={Y(t)} stroke={t ? HAIR : INK} /><text x={L - 7} y={Y(t) + 4} textAnchor="end" className="n g">{t}</text></g>)}
        <path d={area} fill={FOG} />
        <line x1={X(1.5)} x2={X(1.5)} y1={T} y2={H - B} stroke={INK} strokeDasharray="2 3" /><text x={X(1.5) + 7} y={T + 9} className="b" style={HALO}>{small ? closes.replace("the Strait of ", "") : closes}</text>
        {europe.map((q, i) => (small && i % 2 ? null : <text key={q.x} x={X(i)} y={H - B + 21} textAnchor="middle" className={i === at ? "b" : "g"}>{q.x.slice(0, 3)}</text>))}
        {at !== null ? <line x1={X(at)} x2={X(at)} y1={T} y2={H - B} stroke={INK} /> : null}
        {S.slice().reverse().map((s) => <path key={s.name} d={line(s.p)} fill="none" stroke={s.c} strokeWidth={s.w} strokeLinejoin="round" />)}
        {events.map((q, i) => { const px = X(q.at); return <g key={q.day}><path d={`M${px},${H - B - 7}V${H - B + 7}M${px},${H - B + 26}v7`} stroke={INK} />{small ? <text x={px} y={H - 3} textAnchor="middle" className="n b">{i + 1}</text> : <><text x={px} y={H - B + 48} textAnchor="middle" className="b" style={HALO}>{q.day}</text>{wrap(q.say, 17).map((l, m) => <text key={l} x={px} y={H - B + 64 + m * 15} textAnchor="middle" style={{ fontSize: 12.5 }}>{l}</text>)}</>}</g>; })}
        {legs ? null : <><circle cx={X(1)} cy={Y(europe[1].v!)} r="4" fill={RED} /><text x={X(1) - (small ? 2 : 4)} y={Y(europe[1].v!) - (small ? 20 : 24)} textAnchor="middle" className="n" style={{ ...HALO, fill: RED }}>{europe[1].say}</text></>}
        {/* the gap, measured on the last month that has both */}
        <line x1={X(last)} x2={X(last)} y1={Y(europe[last].v!)} y2={Y(dock[last].v!) - 5} stroke={RED} strokeWidth="2" /><circle cx={X(last)} cy={Y(europe[last].v!)} r="4" fill={RED} />{legs ? <path d={`M${X(last)},${Y(dock[last].v!) + 5}V${H - B + 6}M${X(last)},${H - B + 27}V${H}`} stroke={RED} strokeWidth="2" /> : null}{small && after ? null : <text x={X(last) + 8} y={Y(europe[last].v!) + 17} className="n" style={{ fill: RED }}>{europe[last].say}</text>}
        <text x={X(last) + (small ? 7 : -9)} y={mid - (small ? 26 : 46)} textAnchor={small ? "start" : "end"} className="s" style={{ fontSize: small ? 13.5 : 18, fontWeight: 640 }}>{gapWord}</text>
        <text x={X(last) + (small ? 7 : -9)} y={mid + (small ? 1 : 2)} textAnchor={small ? "start" : "end"} className="n" style={{ fontSize: small ? 25 : 46, letterSpacing: "-0.05em", fill: RED }}>{(europe[last].v! - dock[last].v!).toFixed(2)}</text>
        <text x={X(last) + (small ? 7 : -9)} y={mid + (small ? 19 : 23)} textAnchor={small ? "start" : "end"} ><Mixed s={`${europe[last].say} less ${dock[last].say}`} /></text>
        {S.map((s, k) => { const i = ends[k], q = s.p[i], x = k === 2 ? X(i) + 10 : W - R + 10, y = k === 2 ? Y(q.v!) + 5 : want[k] + 4.5; return <g key={s.name}><circle cx={X(i)} cy={Y(q.v!)} r={s.w > 2 ? 4 : 2.5} fill={s.c} />
          <text x={x} y={y} className={s.w > 2 ? "b" : ""} style={{ fill: s.c === QUIET ? GREY : s.c }}>{s.name} <tspan className="n" style={{ fontWeight: 400 }}>{q.say}</tspan></text></g>; })}
        {after ? wrap(after, small ? 13 : 22).map((l, m) => <text key={l} x={W - R + 10} y={want[0] + 21 + m * 15.5} style={{ fontSize: 12.5, fill: RED }}>{l}</text>) : null}
      </svg>
      {legs ? <Trace legs={legs} X={X} last={last} W={W} small={small} /> : null}
      {small && events.length ? <ol className="events">{events.map((q) => <li key={q.day}><b>{q.day}.</b> {q.say}</li>)}</ol> : null}
      <div role="status" className={at === null ? "sr" : "read"} style={at === null ? undefined : { top: 34, left: X(at) + 200 > W ? X(at) - 206 : X(at) + 14, width: 192 }}>{at === null ? null : <><p style={{ fontWeight: 600 }}>{europe[at].x}</p>{S.map((s) => (s.p[at].v === null ? null : <p key={s.name}><span>{s.name.replace(", at the dock", "")}</span><span className="fig">{s.p[at].say}</span></p>))}</>}</div>
      <div className="sr"><table><caption>Prices by month</caption><thead><tr><th scope="col">Month</th>{S.map((s) => <th key={s.name} scope="col">{s.name}</th>)}</tr></thead><tbody>{europe.map((q, i) => <tr key={q.x}><th scope="row">{q.x}</th>{S.map((s) => <td key={s.name}>{s.p[i].v === null ? "not published" : s.p[i].say}</td>)}</tr>)}</tbody></table></div>
    </div>
  );
}

/* ---------------------------------------------------------------- the terminals, one small drawing each, all on one scale */
export function Terminals({ of }: { of: { name: string; years: Point[]; nine: [Point, Point]; rise: Point }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const per = W < 560 ? 2 : W < 1000 ? 4 : 7, gap = 26, w = (W - gap * (per - 1)) / per, H = per === 2 ? 118 : 150, top = Math.max(...of.flatMap((t) => t.years.map((y) => y.v ?? 0)));
  return (
    <div ref={box} style={{ display: "grid", gridTemplateColumns: `repeat(${per}, minmax(0, 1fr))`, gap: `26px ${gap}px` }}>
      {of.map((t) => { const last = t.nine[1].v!, slot = (w - 8) / (t.years.length + 2), big = (t.rise.v ?? 0) > 200, col = (v: number, x: number, fill: string, k: string) => <rect key={k} x={x + 1} width={slot - 2.5} y={(H - 34) * (1 - v / top) + 14} height={Math.max(1, (H - 34) * (v / top))} fill={fill} />; return (
        <div key={t.name} style={{ borderTop: `1px solid ${HAIR}`, paddingTop: 8 }}>
          <p style={{ fontWeight: 600, fontSize: 14, lineHeight: 1.25 }}>{t.name.length > 24 ? "Three others" : t.name}</p><p style={{ fontSize: 13 }}><span className="fig" style={{ color: big ? RED : undefined }}>{t.rise.v! > 0 ? "+" : ""}{t.rise.say.replace("-", String.fromCharCode(0x2212))}</span></p>
          <svg width={w} height={H} role="img" aria-label={`${t.name}, Bcf a year: ${t.years.map((y) => `${y.x} ${y.say}`).join("; ")}. January to September: ${t.nine[0].say} in 2025, ${t.nine[1].say} in 2026`}>
            {t.years.map((y, i) => (y.v === null ? null : col(y.v, slot * i, QUIET, y.x)))}{col(t.nine[0].v!, slot * t.years.length + 8, QUIET, "a")}{col(t.nine[1].v!, slot * (t.years.length + 1) + 8, big ? RED : INK, "b")}
            <text x={w} y={(H - 34) * (1 - Math.max(last, t.nine[0].v!) / top) + 9} textAnchor="end" className="n" style={{ fontSize: 12.5, fill: big ? RED : INK }}>{Math.round(last).toLocaleString("en-US")}</text><line x1={0} x2={slot * t.years.length} y1={H - 20} y2={H - 20} stroke={INK} /><line x1={slot * t.years.length + 8} x2={w} y1={H - 20} y2={H - 20} stroke={INK} />
            <text x={0} y={H - 5} className="g" style={{ fontSize: 12 }}>2019 to 2025</text><text x={w} y={H - 5} textAnchor="end" className="g" style={{ fontSize: 12 }}>Jan to Sep</text>
          </svg>
        </div>); })}
    </div>
  );
}

/* ---------------------------------------------------------------- Qatar's cargoes a day, against the day before the war */
export function Loadings({ rows, before }: { rows: { name: string; days?: number; n?: number; v?: number; say: string }[]; before: { v: number; say: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(560);
  const H = 250, T = 26, B = 44, slot = W / rows.length, Y = (v: number) => T + (H - T - B) * (1 - v / 3.05);
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`${before.say}. ${rows.map((r) => `${r.name}: ${r.say}`).join("; ")}`}>
      {rows.map((r, i) => { const v = r.v ?? r.n! / r.days!; return <g key={r.name}>
        <rect x={slot * i + slot * 0.19} width={slot * 0.62} y={Y(v)} height={Y(0) - Y(v)} fill={r.v ? "#fff" : QUIET} stroke={RED} strokeWidth={r.v ? 1.6 : 0} />
        <text x={slot * (i + 0.5)} y={Y(v) - 7} textAnchor="middle" className="n" style={HALO}>{r.v ? <Mixed s="about 2" /> : v.toFixed(1)}</text><text x={slot * (i + 0.5)} y={H - 25} textAnchor="middle" className="b">{r.name}</text><text x={slot * (i + 0.5)} y={H - 8} textAnchor="middle" className="g">{r.say}</text></g>; })}
      <line x1={0} x2={W} y1={Y(before.v)} y2={Y(before.v)} stroke={INK} strokeWidth="2" /><text x={0} y={Y(before.v) - 8} className="b">{before.say}</text>
      <line x1={0} x2={W} y1={Y(0)} y2={Y(0)} stroke={INK} />
    </svg></div>
  );
}

/* ---------------------------------------------------------------- one year's rise, cut by terminal, the fall beside it */
export function Rise({ of }: { of: { name: string; rise: Point }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const up = of.filter((t) => t.rise.v! > 0).sort((a, b) => b.rise.v! - a.rise.v!), down = of.filter((t) => t.rise.v! < 0), all = up.reduce((a, t) => a + t.rise.v!, 0), small = W < 760;
  const cut = 2, S = W / all;
  let x = 0;
  const parts = up.map((t, i) => { const w = t.rise.v! * S, at = x; x += w; return { ...t, i, at, w }; });
  const rest = parts.slice(cut), fell = down.map((t) => `${t.name} fell ${t.rise.say.replace("-", "")}`).join("; ");
  const others = `The rest rose ${rest.reduce((a, p) => a + p.rise.v!, 0).toFixed(1)}`;
  return (
    <div ref={box}>
      <svg width={W} height={small ? 66 : 108} role="img" aria-label={of.map((t) => `${t.name} ${t.rise.say}`).join("; ")}>
        {parts.map((p) => <g key={p.name}><rect x={p.at} width={Math.max(1, p.w - 1.5)} y={0} height={small ? 48 : 64} fill={p.i < 2 ? RED : QUIET} />
          {p.i < cut && p.w > 70 ? <><text x={p.at + (small ? 6 : 10)} y={small ? 20 : 25} className="b" style={{ fill: p.i < 2 ? "#fff" : INK }}>{p.name}</text><text x={p.at + (small ? 6 : 10)} y={small ? 39 : 49} className="n" style={{ fill: p.i < 2 ? "#fff" : INK, fontSize: small ? 16 : 20 }}>{p.rise.say}</text></> : null}</g>)}
        {down.map((t) => <rect key={t.name} x={x + t.rise.v! * S} width={-t.rise.v! * S - 1.5} y={small ? 52 : 68} height={small ? 9 : 11} fill="#fff" stroke={INK} strokeWidth="1.4" />)}
        {small ? null : <text x={W} y={98} textAnchor="end">{others}; {fell}</text>}
      </svg>
      {small ? <p style={{ fontSize: 13, lineHeight: 1.45 }}>{others}; {fell}</p> : null}
    </div>
  );
}

/* ---------------------------------------------------------------- the share of US gas */
export function Share({ of }: { of: Point[] }) {
  const [box, W] = useWidth<HTMLDivElement>(560);
  const H = 250, T = 26, B = 26, n = of.length, slot = W / n, top = 16.5, Y = (v: number) => T + (H - T - B) * (1 - v / top);
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`LNG exports as a share of US dry gas production: ${of.map((q) => `${q.x} ${q.say}`).join("; ")}`}>
      {of.map((q, i) => { const end = i === 0 || i === n - 1; return <g key={q.x}><rect x={slot * i + slot * 0.19} width={slot * 0.62} y={Y(q.v!)} height={Y(0) - Y(q.v!)} fill={i === n - 1 ? RED : QUIET} />
        <text x={slot * (i + 0.5)} y={Y(q.v!) - 7} textAnchor="middle" className="n" style={{ fontWeight: end ? 500 : 400 }}>{q.say.split(",")[0]}</text>
        <text x={slot * (i + 0.5)} y={H - 7} textAnchor="middle" className="g">{W < 420 ? `’${q.x.slice(2, 4)}` : q.x.slice(0, 4)}</text></g>; })}
      <line x1={0} x2={W} y1={Y(0)} y2={Y(0)} stroke={INK} />
    </svg></div>
  );
}

/* ---------------------------------------------------------------- the cost of a tonne: a dot or a range a project */
export function Cost({ of }: { of: { name: string; ranges: { lo: number; hi: number; note: string }[] }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(800);
  const small = W < 520, L = small ? 0 : 222, R = 16, lo = 880, hi = 1700, line = 23;
  const X = (v: number) => L + ((W - L - R) * (v - lo)) / (hi - lo), f = (v: number) => v.toLocaleString("en-US");
  let y0 = 34;
  const rows = [...of].sort((a, b) => a.ranges[0].lo - b.ranges[0].lo).map((p) => { const y = y0; y0 += p.ranges.length * line + (small ? 28 : 13); return { ...p, y }; }), H = y0;
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`USD per tonne of yearly capacity: ${of.map((p) => `${p.name} ${p.ranges.map((g) => `${g.lo === g.hi ? g.lo : `${g.lo} to ${g.hi}`} ${g.note}`).join(", ")}`).join("; ")}`}>
      {[1000, 1200, 1400, 1600].map((t) => <g key={t}><line x1={X(t)} x2={X(t)} y1={20} y2={H - 6} stroke={HAIR} /><text x={X(t)} y={12} textAnchor="middle" className="n g">{f(t)}</text></g>)}
      {rows.map((p) => <g key={p.name}>
        <line x1={0} x2={W} y1={p.y - 6} y2={p.y - 6} stroke={HAIR} />
        <text x={0} y={p.y + 13} className="b" style={{ paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 }}>{p.name}</text>
        {p.ranges.map((g, k) => {
          const y = p.y + (small ? 28 : 9) + k * line, one = g.hi === g.lo, x1 = X(g.lo), x2 = X(g.hi), say = `${one ? f(g.lo) : `${f(g.lo)} to ${f(g.hi)}`}${g.note ? ` ${g.note}` : ""}`, room = x2 + 12 + say.length * 7.6 < W;
          return <g key={k}>{one ? <circle cx={x1} cy={y} r="5.5" fill={k ? "#fff" : INK} stroke={INK} strokeWidth="1.6" /> : <rect x={x1} y={y - 5.5} width={x2 - x1} height="11" fill={k ? "#fff" : INK} stroke={INK} strokeWidth="1.6" />}
            <text x={room ? x2 + 12 : x1 - 10} y={y + 4.5} textAnchor={room ? "start" : "end"} className="n" style={{ fontSize: 12.5, paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 }}><Mixed s={say} /></text></g>; })}
      </g>)}
    </svg></div>
  );
}

/* ---------------------------------------------------------------- what the money cost: a dot a rate, by borrower */
export function Rates({ of: rows, above }: { of: { name: string; of: { lo: number; hi: number; say: string }[] }[]; above?: { name: string; v: number } }) {
  const two = (s: string) => s.replace(/(\.\d\d)0\b/g, "$1"), of = [...rows, ...(above ? [{ name: above.name, of: [{ lo: above.v, hi: above.v, say: above.v.toFixed(2) }] }] : [])];
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const small = W < 700, L = small ? 8 : 330, R = 12, lo = 5, hi = above?.v ?? 7.25, line = small ? 50 : 34, H = 26 + of.length * line, X = (v: number) => L + ((W - L - R) * (v - lo)) / (hi - lo);
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`Percent a year: ${of.map((p) => `${p.name} ${p.of.map((g) => two(g.say)).join(", ")}`).join("; ")}`}>
      {Array.from({ length: Math.floor(hi - lo) + 1 }, (_, i) => lo + i).map((t) => <g key={t}><line x1={X(t)} x2={X(t)} y1={18} y2={H} stroke={HAIR} /><text x={X(t)} y={11} textAnchor="middle" className="n g">{t}</text></g>)}
      {of.map((p, i) => { const y = 26 + i * line, cy = y + (small ? 33 : line / 2), one = Boolean(above) && i === of.length - 1, end = Math.max(...p.of.map((g) => g.hi)), c = one ? RED : INK; return <g key={p.name}>
        <line x1={0} x2={W} y1={y} y2={y} stroke={HAIR} /><text x={0} y={small ? y + 17 : cy + 4.5} className="b" style={{ ...HALO, fill: c }}>{p.name.replace(/'/g, String.fromCharCode(0x2019))}</text>
        {p.of.map((g) => <g key={g.say}>{g.hi > g.lo ? <line x1={X(g.lo)} x2={X(g.hi)} y1={cy} y2={cy} stroke={INK} strokeWidth="3" /> : null}{[g.lo, g.hi].map((v, q) => (q && g.hi === g.lo ? null : <circle key={q} cx={X(v)} cy={cy} r={one ? 6.5 : 5} fill={c} />))}</g>)}
        <text x={one ? X(end) - 13 : X(end) + 12} y={cy + 4.5} textAnchor={one ? "end" : "start"} className="n" style={{ ...HALO, fill: c, fontSize: one ? 18 : undefined }}>{p.of.map((g) => two(g.say)).join(", ")}</text></g>; })}
    </svg></div>
  );
}

/* ---------------------------------------------------------------- twenty years of fees against the cost, on one scale */
export function Years({ cost, fee, n, words }: { cost: number; fee: number; n: number; words: { cost: string; fees: string; cross: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const small = W < 700, S = W / (fee * n), h = small ? 34 : 46, y1 = 24, y2 = y1 + h + 40, x = cost * S, note = wrap(words.cross, small ? 26 : 60), half = Math.ceil(cost / fee);
  return (
    <div ref={box}><svg width={W} height={y2 + h + 30 + note.length * 17 + 14} role="img" aria-label={`USD billion. ${words.cost} ${cost}. ${words.fees} ${n} years of ${fee.toFixed(1)}, ${(fee * n).toFixed(0)} in all. ${words.cross}`}>
      <text x={0} y={y1 - 9} className="b">{words.cost}</text><rect x={0} y={y1} width={x} height={h} fill={INK} /><text x={x - 10} y={y1 + h / 2 + 8} textAnchor="end" className="n" style={{ fontSize: small ? 20 : 26, fill: "#fff" }}>{cost.toLocaleString("en-US")}</text>
      {Array.from({ length: n }, (_, i) => <g key={i}><rect x={i * fee * S + (i < half ? 0 : 0.8)} y={y2 + (i < half ? 0 : 0.8)} width={fee * S - (i < half ? 2 : 3.6)} height={h - (i < half ? 0 : 1.6)} fill={i < half ? RED : "#fff"} stroke={RED} strokeWidth={i < half ? 0 : 1.4} />
        {!small || [0, 4, 9, 14, 19].includes(i) ? <text x={(i + 0.5) * fee * S - 1} y={y2 + h + 17} textAnchor="middle" className="n g" style={{ fontSize: 12 }}>{i + 1}</text> : null}</g>)}
      {small ? null : <text x={(fee * S - 2) / 2} y={y2 + h / 2 + 5} textAnchor="middle" className="n" style={{ fill: "#fff", fontSize: 14 }}>{fee > 100 ? fee : fee.toFixed(1)}</text>}
      <line x1={x} x2={x} y1={y1 + h} y2={y2 + h} stroke={INK} strokeWidth="1.5" />
      <text x={0} y={y2 - 9} className="b" style={HALO}>{small && fee < 100 ? `${words.fees.replace(/^What the/, "The")} ${fee.toFixed(1)} a year` : words.fees}</text>
      {note.map((l, i) => <text key={l} x={small ? Math.max(x, 190) : x} textAnchor={small ? "end" : "start"} y={y2 + h + 40 + i * 17}>{l}</text>)}
    </svg></div>
  );
}

/* ---------------------------------------------------------------- the fee: two bars, then one company's year as a wall and a needle */
export function Wall({ rows }: { rows: { name: string; lo: number; hi: number; says: string; thin?: boolean }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(716);
  const small = W < 520, T = 30, B = small ? 74 : 58, H = small ? 330 : 350, Y = (v: number) => T + (H - T - B) * (1 - v / 22.5), bw = small ? 56 : 96, gap = small ? 18 : 40, x3 = 2 * (bw + gap), whole = W - x3 - 2, one = Math.max(3, whole / 100), wall = whole - one;
  const [rg, ch, sold, left] = rows, say = (r: { lo: number; hi: number }) => (r.lo === r.hi ? r.lo.toFixed(2) : `${r.lo.toFixed(2)} to ${r.hi.toFixed(2)}`);
  const under = (s: string, x: number, m: number) => wrap(s, m).map((l, i) => <text key={l} x={x} y={H - B + 18 + i * 16}>{l}</text>);
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={rows.map((r) => `${r.name}: ${say(r)}`).join("; ")}>
      {[rg, ch].map((r, i) => <g key={r.name}><rect x={i * (bw + gap)} y={Y(r.lo)} width={bw} height={Y(0) - Y(r.lo)} fill={INK} />{r.hi > r.lo ? <rect x={i * (bw + gap) + 0.8} y={Y(r.hi)} width={bw - 1.6} height={Y(r.lo) - Y(r.hi)} fill="#fff" stroke={INK} strokeWidth="1.5" /> : null}
        <text x={i * (bw + gap)} y={Y(r.hi) - 8} className="n">{small && i ? <><tspan x={bw + gap} dy="-15">2.50 to</tspan><tspan x={bw + gap} dy="15">3.00</tspan></> : say(r)}</text>{under(small && i ? "Cheniere, unsold" : r.name, i * (bw + gap), small ? 10 : 18)}</g>)}
      <rect x={x3} y={Y(sold.lo)} width={wall - 2} height={Y(0) - Y(sold.lo)} fill={INK} /><text x={x3} y={Y(sold.lo) - 8} className="n">{say(sold)}</text>{under(sold.name, x3, small ? 26 : 52)}
      <rect x={x3 + wall} y={Y(left.lo)} width={one} height={Y(0) - Y(left.lo)} fill={RED} /><rect x={x3 + wall} y={Y(left.hi)} width={one} height={Y(left.lo) - Y(left.hi)} fill="#fff" stroke={RED} />
      <text x={x3 + wall - 10} y={Y(left.lo) + 6} textAnchor="end" className="n" style={{ fill: RED, fontSize: small ? 15 : 22 }}>{say(left)}</text>{wrap(left.name, small ? 20 : 30).map((l, i) => <text key={l} x={x3 + wall - 10} y={Y(left.lo) + 25 + i * 16} textAnchor="end">{l}</text>)}
      <line x1={0} x2={W} y1={Y(0)} y2={Y(0)} stroke={INK} />
    </svg></div>
  );
}
