"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44000): the drawings of a composed report page, one function a drawing, each
// made for the one thing it says. Values come in from lib/thesis/paper.ts (the report's own tables); a value printed on a
// drawing is the cell as the report writes it. Each is drawn for the width it measures; under 640 px the drawing is another
// one, not the same one smaller. No legend box: a thing is named beside itself.
import { useState, type KeyboardEvent, type PointerEvent } from "react";
import { useWidth } from "@/components/svgchart";
import type { Point } from "@/lib/thesis/paper";

const INK = "var(--ink)", RED = "var(--cardinal)", FOG = "var(--fog)", GREY = "var(--grey)", HAIR = "var(--hair)", QUIET = "var(--quiet)";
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
type Words = { top: string; running: string; runningNote: string; starting: string; startingNote: string; lost: string; lostNote: string };
const HALO = { paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 } as const;
/** The fleet as a stair: today's bar, then each year's plants standing on what came before. What the Strait took stands beside
 * today on the same scale. On a phone the stair lies on its side. */
export function Fleet({ running, starting, due, words }: { running: number; starting: number; due: { year: number; project: string; v: number }[]; words: Words }) {
  const [box, W] = useWidth<HTMLDivElement>(812);
  const today = running + starting, years = [2027, 2028, 2029, 2030, 2031], small = W < 620, f = (v: number) => v.toFixed(2);
  const say = `Bcf/d. ${words.running} ${f(running)}; ${words.starting} ${f(starting)}; ${due.map((q) => `${q.year}: ${short(q.project)} ${f(q.v)}`).join("; ")}. ${words.top}. ${words.lost} ${words.lostNote}.`;
  if (small) {
    const S = W / 40.4, items: React.ReactNode[] = [], ticks = [10, 20, 30, 40];
    let at = today, y = 118, last = 0;
    const rows = due.map((q) => { const from = at; at += q.v; return { ...q, from }; });
    items.push(<g key="t"><text x={0} y={33} className="b">Today</text>
      <rect x={0} y={41} width={running * S} height={26} fill={INK} /><rect x={running * S + 1} y={41} width={starting * S - 1} height={26} fill={GREY} />
      <text x={0} y={84}>{words.running} <tspan dx="5" className="n">{f(running)}</tspan></text><text x={running * S + 1} y={84}>{words.starting} <tspan dx="5" className="n">{f(starting)}</tspan></text></g>);
    rows.forEach((q, i) => {
      const head = q.year !== last; last = q.year;
      const x = q.from * S;
      items.push(<g key={q.project}>{head ? <><line x1={0} x2={W} y1={y - 14} y2={y - 14} stroke={HAIR} /><text x={0} y={y + 5} className="b">{q.year}</text></> : null}
        <rect x={x} y={y - 6} width={Math.max(3, q.v * S)} height={13} fill={RED} />
        <text x={x - 8} y={y + 5} textAnchor="end" style={HALO}>{short(q.project)} <tspan dx="5" className="n">{f(q.v)}</tspan></text></g>);
      y += rows[i + 1]?.year !== q.year ? 34 : 24;
    });
    items.push(<g key="lost"><text x={at * S} y={y - 2} textAnchor="end" className="b">{words.top}</text><line x1={0} x2={W} y1={y + 8} y2={y + 8} stroke={INK} />
      <text x={0} y={y + 28} className="b">{words.lost}</text><rect x={0.8} y={y + 36} width={10 * S} height={18} fill="none" stroke={INK} strokeWidth="1.5" strokeDasharray="4 3" /><text x={10 * S + 8} y={y + 50}>{words.lostNote}</text></g>);
    return <div ref={box}><svg width={W} height={y + 58} role="img" aria-label={say}>{ticks.map((q) => <g key={q}><line x1={q * S} x2={q * S} y1={17} y2={y - 14} stroke={HAIR} /><text x={q * S} y={11} textAnchor={q === 40 ? "end" : "middle"} className="n g">{q}</text></g>)}{items}</svg></div>;
  }
  const H = Math.max(500, Math.min(560, W * 0.68)), T = 12, B = 30, S = (H - T - B) / 41, Y = (v: number) => H - B - v * S;
  const bw = Math.min(58, W * 0.07), x0 = 30, lostX = x0 + bw + 138, first = lostX + bw + 62, step = (W - first - bw) / (years.length - 1);
  let base = today;
  const cols = years.map((year, i) => {
    const from = base, blocks = due.filter((q) => q.year === year).map((q) => { const b = { ...q, y1: base, y2: base + q.v }; base += q.v; return b; });
    return { year, x: first + step * i, from, to: base, blocks, side: i === 3 ? "under" : i % 2 ? "right" : "left", ys: i === 3 ? blocks.map((_, m) => Y(from) + 16 + 17 * (blocks.length - 1 - m)) : apart(blocks.map((b) => (Y(b.y1) + Y(b.y2)) / 2), 17, i % 2 ? Y(base) + 10 : 0, i % 2 ? H : Y(from) - 11) };
  });
  const note = wrap(words.lostNote, 18), top = Y(10) - 12 - note.length * 16;
  return (
    <div ref={box}>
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
    </div>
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
  const H = W < 560 ? 320 : 380, T = 30, B = W < 560 ? 44 : 26, n = exports.length, slot = W / n, bw = slot * 0.62, Y = (v: number) => T + (H - T - B) * (1 - v / 18.6);
  const step = (p: Point[]) => p.map((q, i) => `${i ? "L" : "M"}${slot * i},${Y(q.v!)}L${slot * (i + 1)},${Y(q.v!)}`).join("");
  const small = W < 560;
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`Bcf/d. Exports: ${exports.map((q) => `${q.x} ${q.say}`).join("; ")}. Capacity of the trains running: ${running.map((q) => `${q.x.slice(0, 4)} ${q.say}`).join("; ")}. With those starting up: ${withStarting.slice(-3).map((q) => q.say).join("; ")}.`}>
      {exports.map((q, i) => <g key={q.x}><rect x={slot * i + (slot - bw) / 2} y={Y(q.v!)} width={bw} height={Y(0) - Y(q.v!)} fill={i > n - 3 ? RED : "#CDC7BB"} />
        <text x={slot * i + slot / 2} y={small ? H - 7 : Y(0) - 9} textAnchor="middle" className="n" style={{ fill: small || i < n - 2 ? INK : "#fff", fontSize: small ? 12 : 13 }}>{q.say}</text>
        <text x={slot * i + slot / 2} y={small ? H - 25 : H - 7} textAnchor="middle" className="g">{small ? `’${q.x.slice(2, 4)}` : q.x.slice(0, 4)}</text></g>)}
      <path d={step(running)} fill="none" stroke="#fff" strokeWidth="5" /><path d={step(withStarting)} fill="none" stroke="#fff" strokeWidth="4" />
      <path d={step(running)} fill="none" stroke={INK} strokeWidth="2.5" />
      {running.map((q, i) => (i && q.v !== running[i - 1].v ? <text key={q.x} x={slot * i + 4} y={Y(q.v!) - 7} className="n" style={HALO}>{q.say.split(" ")[0]}</text> : null))}
      {withStarting.map((q, i) => (i > 4 && !(small && i === n - 1) && q.v !== withStarting[i - 1].v ? <text key={q.x} x={i === n - 1 ? slot * (i + 0.5) : slot * (i + 1) - 4} y={i === n - 1 ? Y(q.v!) + 17 : Y(q.v!) - 7} textAnchor={i === n - 1 ? "middle" : "end"} className="n" style={i === n - 1 ? { fill: "#fff" } : HALO}>{q.say.split(" ")[0]}</text> : null))}
      <path d={step(withStarting).replace(/^/, "")} fill="none" stroke={INK} strokeWidth="1.5" strokeDasharray="4 3" />
      <line x1={0} x2={W} y1={Y(0)} y2={Y(0)} stroke={INK} />
      <text x={slot * 3 - 9} y={Y(running[3].v!) - 12} textAnchor="end" className="b" style={HALO}>{small ? "Capacity running" : "Capacity of the trains listed as running"}</text>
      <text x={slot * 5 - 8} y={Y(withStarting[6].v!) - 2} textAnchor="end" style={HALO}>{small ? "with trains starting up" : "the same, with the trains starting up"}</text>
      <path d={`M${slot * 5 - 4},${Y(withStarting[6].v!) - 6}L${slot * 6 + 6},${Y(withStarting[6].v!) - 6}`} stroke={QUIET} fill="none" />
    </svg></div>
  );
}

/* ---------------------------------------------------------------- price: the dock against the world, the gap shaded */
export function Gap({ dock, home, europe, asia, gapWord, closes }: { dock: Point[]; home: Point[]; europe: Point[]; asia: Point[]; gapWord: string; closes: string }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const [at, setAt] = useState<number | null>(null);
  const small = W < 640, H = small ? 380 : 470, T = 14, B = 28, R = small ? 108 : 176, L = 30, n = europe.length;
  const X = (i: number) => L + 8 + ((W - L - R - 8) * i) / (n - 1), Y = (v: number) => T + (H - T - B) * (1 - v / 31);
  const line = (p: Point[]) => p.map((q, i) => (q.v === null ? "" : `${i && p[i - 1].v !== null ? "L" : "M"}${X(i).toFixed(1)},${Y(q.v).toFixed(1)}`)).join("");
  const last = dock.reduce((a, q, i) => (q.v === null ? a : i), 0), from = 2;
  const area = `${europe.slice(from, last + 1).map((q, i) => `${i ? "L" : "M"}${X(i + from)},${Y(q.v!)}`).join("")}${dock.slice(from, last + 1).map((_, i, a) => { const k = last - i; return `L${X(k)},${Y(dock[k].v!)}`; }).join("")}Z`;
  const S = [{ p: europe, c: RED, w: 3.2, name: "Europe" }, { p: asia, c: QUIET, w: 1.6, name: "Asia" }, { p: dock, c: INK, w: 3.2, name: small ? "Sabine Pass" : "Sabine Pass, at the dock" }, { p: home, c: QUIET, w: 1.6, name: "Henry Hub" }];
  const ends = S.map((s) => { let i = n - 1; while (s.p[i].v === null) i -= 1; return i; });
  const want = apart(S.map((s, k) => Y(s.p[ends[k]].v!)), 18, T, H - B);
  const place = (e: PointerEvent) => { const r = e.currentTarget.getBoundingClientRect(), px = e.clientX - r.left; setAt(Math.max(0, Math.min(n - 1, Math.round(((px - L - 8) / (W - L - R - 8)) * (n - 1))))); };
  const keys = (e: KeyboardEvent) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); setAt((v) => Math.max(0, Math.min(n - 1, (v ?? (d > 0 ? -1 : n)) + d))); } else if (e.key === "Escape") setAt(null); };
  return (
    <div ref={box} style={{ position: "relative", touchAction: "pan-y" }} tabIndex={0} role="group" aria-label="Prices by month. The arrow keys read each month's values." onPointerMove={place} onPointerDown={place} onPointerLeave={(e) => { if (e.pointerType !== "touch") setAt(null); }} onKeyDown={keys} onBlur={() => setAt(null)}>
      <svg width={W} height={H} aria-hidden="true">
        {[0, 10, 20, 30].map((t) => <g key={t}><line x1={L} x2={W - R} y1={Y(t)} y2={Y(t)} stroke={t ? HAIR : INK} /><text x={L - 7} y={Y(t) + 4} textAnchor="end" className="n g">{t}</text></g>)}
        <path d={area} fill={FOG} />
        <line x1={X(1.5)} x2={X(1.5)} y1={T} y2={H - B} stroke={INK} strokeDasharray="2 3" /><text x={X(1.5) + 7} y={T + 9} className="b" style={HALO}>{closes}</text>
        {europe.map((q, i) => (small && i % 2 ? null : <text key={q.x} x={X(i)} y={H - 7} textAnchor="middle" className={i === at ? "b" : "g"}>{q.x.slice(0, 3)}</text>))}
        {at !== null ? <line x1={X(at)} x2={X(at)} y1={T} y2={H - B} stroke={INK} /> : null}
        {S.slice().reverse().map((s) => <path key={s.name} d={line(s.p)} fill="none" stroke={s.c} strokeWidth={s.w} strokeLinejoin="round" />)}
        {/* the gap, measured on the last month that has both */}
        <line x1={X(last)} x2={X(last)} y1={Y(europe[last].v!) + 5} y2={Y(dock[last].v!) - 5} stroke={INK} />
        <text x={X(last) + (small ? 7 : -9)} y={(Y(europe[last].v!) + Y(dock[last].v!)) / 2 - 3} textAnchor={small ? "start" : "end"} className="s" style={{ fontSize: small ? 13.5 : 19, fontWeight: 640 }}>{gapWord}</text>
        <text x={X(last) + (small ? 7 : -9)} y={(Y(europe[last].v!) + Y(dock[last].v!)) / 2 + 17} textAnchor={small ? "start" : "end"} className="n">{europe[last].say} against {dock[last].say}</text>
        <circle cx={X(1)} cy={Y(europe[1].v!)} r="4" fill={RED} /><text x={X(1) - 4} y={Y(europe[1].v!) - 14} textAnchor="end" className="n" style={{ fill: RED, ...HALO }}>{europe[1].say}</text>
        {S.map((s, k) => { const i = ends[k], q = s.p[i], x = k === 2 ? X(i) + 10 : W - R + 10, y = k === 2 ? Y(q.v!) + 5 : want[k] + 4.5; return <g key={s.name}><circle cx={X(i)} cy={Y(q.v!)} r={s.w > 2 ? 4 : 2.5} fill={s.c} />
          <text x={x} y={y} className={s.w > 2 ? "b" : ""} style={{ fill: s.c === QUIET ? GREY : s.c }}>{s.name} <tspan className="n" style={{ fontWeight: 400 }}>{q.say}</tspan></text></g>; })}
      </svg>
      {at !== null ? <div className="read" role="status" style={{ top: 34, left: X(at) + 200 > W ? X(at) - 206 : X(at) + 14, width: 192 }}><p style={{ fontWeight: 600 }}>{europe[at].x}</p>{S.map((s) => (s.p[at].v === null ? null : <p key={s.name}><span>{s.name.replace(", at the dock", "")}</span><span className="fig">{s.p[at].say}</span></p>))}</div> : null}
    </div>
  );
}

/* ---------------------------------------------------------------- the terminals, one small drawing each, all on one scale */
export function Terminals({ of }: { of: { name: string; years: Point[]; rise: Point }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const per = W < 560 ? 2 : W < 1000 ? 4 : 7, gap = 26, w = (W - gap * (per - 1)) / per, H = per === 2 ? 118 : 150, top = Math.max(...of.flatMap((t) => t.years.map((y) => y.v ?? 0)));
  return (
    <div ref={box} style={{ display: "grid", gridTemplateColumns: `repeat(${per}, minmax(0, 1fr))`, gap: `26px ${gap}px` }}>
      {of.map((t) => { const big = (t.rise.v ?? 0) > 200, slot = w / t.years.length, c = big ? RED : QUIET; return (
        <div key={t.name} style={{ borderTop: `1px solid ${HAIR}`, paddingTop: 8, display: "flex", flexDirection: "column" }}>
          <p style={{ fontWeight: 600, fontSize: 14, lineHeight: 1.25, minHeight: per === 2 ? 0 : 36 }}>{t.name}</p><p style={{ fontSize: 13 }}><span className="fig">{t.years[t.years.length - 1].say}</span> in 2025</p>
          <svg width={w} height={H} role="img" aria-label={`${t.name}, Bcf a year: ${t.years.map((y) => `${y.x} ${y.say}`).join("; ")}`}>
            {t.years.map((y, i) => (y.v === null ? null : <rect key={y.x} x={slot * i + 1} width={slot - 3} y={(H - 34) * (1 - y.v / top) + 14} height={Math.max(1, (H - 34) * (y.v / top))} fill={c} />))}
            <line x1={0} x2={w} y1={H - 20} y2={H - 20} stroke={INK} />
            <text x={0} y={H - 5} className="g" style={{ fontSize: 12 }}>{t.years[0].x}</text><text x={w} y={H - 5} textAnchor="end" className="g" style={{ fontSize: 12 }}>{t.years[t.years.length - 1].x}</text>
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
        <rect x={slot * i + slot * 0.19} width={slot * 0.62} y={Y(v)} height={Y(0) - Y(v)} fill={r.v ? "#fff" : RED} stroke={RED} strokeWidth={r.v ? 1.6 : 0} />
        <text x={slot * (i + 0.5)} y={H - 25} textAnchor="middle" className="b">{r.name}</text><text x={slot * (i + 0.5)} y={H - 8} textAnchor="middle" className="g">{r.say}</text></g>; })}
      <line x1={0} x2={W} y1={Y(before.v)} y2={Y(before.v)} stroke={INK} strokeWidth="2" /><text x={0} y={Y(before.v) - 8} className="b">{before.say}</text>
      <line x1={0} x2={W} y1={Y(0)} y2={Y(0)} stroke={INK} />
    </svg></div>
  );
}

/* ---------------------------------------------------------------- one year's rise, cut by terminal, the fall beside it */
export function Rise({ of }: { of: { name: string; rise: Point }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const up = of.filter((t) => t.rise.v! > 0).sort((a, b) => b.rise.v! - a.rise.v!), down = of.filter((t) => t.rise.v! < 0), all = up.reduce((a, t) => a + t.rise.v!, 0), small = W < 760;
  const cut = 2, S = (W - 6) / (all - down.reduce((a, t) => a + t.rise.v!, 0));
  let x = 0;
  const parts = up.map((t, i) => { const w = t.rise.v! * S, at = x; x += w; return { ...t, i, at, w }; });
  const rest = parts.slice(cut), fell = down.map((t) => `${t.name} fell ${t.rise.say.replace("-", "")}`).join("; ");
  return (
    <div ref={box}>
      <svg width={W} height={small ? 74 : 92} role="img" aria-label={of.map((t) => `${t.name} ${t.rise.say}`).join("; ")}>
        {parts.map((p) => <g key={p.name}><rect x={p.at} width={Math.max(1, p.w - 1.5)} y={0} height={small ? 48 : 64} fill={p.i < 2 ? RED : QUIET} />
          {p.i < cut && p.w > 70 ? <><text x={p.at + (small ? 6 : 10)} y={small ? 20 : 25} className="b" style={{ fill: p.i < 2 ? "#fff" : INK }}>{p.name}</text><text x={p.at + (small ? 6 : 10)} y={small ? 39 : 49} className="n" style={{ fill: p.i < 2 ? "#fff" : INK, fontSize: small ? 16 : 20 }}>{p.rise.say}</text></> : null}</g>)}
        {down.map((t) => <rect key={t.name} x={x + 5} width={-t.rise.v! * S} y={0.8} height={small ? 46.4 : 62.4} fill="#fff" stroke={INK} strokeWidth="1.6" />)}
        {small ? null : <text x={W} y={84} textAnchor="end">{rest.map((p) => `${p.name} ${p.rise.say}`).join("; ")}; {fell}</text>}
      </svg>
      {small ? <p style={{ fontSize: 13, lineHeight: 1.45 }}>{parts.filter((p) => p.i >= cut || p.w <= 70).map((p) => `${p.name} ${p.rise.say}`).join("; ")}; {fell}</p> : null}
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
  const small = W < 520, L = small ? 0 : 196, R = 16, lo = 880, hi = 1700, line = 23;
  const X = (v: number) => L + ((W - L - R) * (v - lo)) / (hi - lo), f = (v: number) => v.toLocaleString("en-US");
  let y0 = 34;
  const rows = of.map((p) => { const y = y0; y0 += p.ranges.length * line + (small ? 28 : 13); return { ...p, y }; }), H = y0;
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`USD per tonne of yearly capacity: ${of.map((p) => `${p.name} ${p.ranges.map((g) => `${g.lo === g.hi ? g.lo : `${g.lo} to ${g.hi}`} ${g.note}`).join(", ")}`).join("; ")}`}>
      {[1000, 1200, 1400, 1600].map((t) => <g key={t}><line x1={X(t)} x2={X(t)} y1={20} y2={H - 6} stroke={HAIR} /><text x={X(t)} y={12} textAnchor="middle" className="n g">{f(t)}</text></g>)}
      {rows.map((p) => <g key={p.name}>
        <line x1={0} x2={W} y1={p.y - 6} y2={p.y - 6} stroke={HAIR} />
        <text x={0} y={p.y + 13} className="b" style={{ paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 }}>{p.name}</text>
        {p.ranges.map((g, k) => {
          const y = p.y + (small ? 28 : 9) + k * line, one = g.hi === g.lo, x1 = X(g.lo), x2 = X(g.hi), say = `${one ? f(g.lo) : `${f(g.lo)} to ${f(g.hi)}`}${g.note ? ` ${g.note}` : ""}`, room = x2 + 12 + say.length * 7.6 < W;
          return <g key={k}>{one ? <circle cx={x1} cy={y} r="5.5" fill={k ? "#fff" : INK} stroke={INK} strokeWidth="1.6" /> : <rect x={x1} y={y - 5.5} width={x2 - x1} height="11" fill={k ? "#fff" : INK} stroke={INK} strokeWidth="1.6" />}
            <text x={room ? x2 + 12 : x1 - 10} y={y + 4.5} textAnchor={room ? "start" : "end"} className="n" style={{ fontSize: 12.5, paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 }}>{say}</text></g>; })}
      </g>)}
    </svg></div>
  );
}

/* ---------------------------------------------------------------- what the money cost: a dot a rate, by borrower */
export function Rates({ of }: { of: { name: string; of: { lo: number; hi: number; say: string }[] }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const small = W < 700, L = small ? 0 : 330, R = 24, lo = 5, hi = 7.25, line = small ? 52 : 34, H = 26 + of.length * line, X = (v: number) => L + ((W - L - R) * (v - lo)) / (hi - lo);
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`Percent a year: ${of.map((p) => `${p.name} ${p.of.map((g) => g.say).join(", ")}`).join("; ")}`}>
      {[5, 5.5, 6, 6.5, 7].map((t) => <g key={t}><line x1={X(t)} x2={X(t)} y1={18} y2={H} stroke={HAIR} /><text x={X(t)} y={11} textAnchor={t === 5 && small ? "start" : "middle"} className="n g">{t.toFixed(1)}</text></g>)}
      {of.map((p, i) => { const y = 26 + i * line, cy = y + (small ? 32 : line / 2); return <g key={p.name}>
        <line x1={0} x2={W} y1={y} y2={y} stroke={HAIR} /><text x={0} y={small ? y + 17 : cy + 4.5} className="b" style={HALO}>{p.name}</text>
        {p.of.map((g, m) => { const next = p.of[m + 1], tight = next && X(next.lo) - X(g.hi) < 76; return <g key={g.say}>{g.hi > g.lo ? <line x1={X(g.lo)} x2={X(g.hi)} y1={cy} y2={cy} stroke={INK} strokeWidth="3" /> : null}{[g.lo, g.hi].map((v, q) => (q && g.hi === g.lo ? null : <circle key={q} cx={X(v)} cy={cy} r="5" fill={INK} />))}
          <text x={small && g.hi > g.lo ? (X(g.lo) + X(g.hi)) / 2 : tight ? X(g.lo) - 10 : X(g.hi) + 10} y={small && g.hi > g.lo ? cy + 17 : cy + 4.5} textAnchor={small && g.hi > g.lo ? "middle" : tight ? "end" : "start"} className="n" style={HALO}>{g.say}</text></g>; })}</g>; })}
    </svg></div>
  );
}
