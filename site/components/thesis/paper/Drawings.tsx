"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44000): the drawings of a composed report page, one function a drawing, each
// made for the one thing it says. Values come in from lib/thesis/paper.ts (the report's own tables); a value printed on a
// drawing is the cell as the report writes it. Each is drawn for the width it measures; under 640 px the drawing is another
// one, not the same one smaller. No legend box: a thing is named beside itself.
import { useState, type KeyboardEvent, type PointerEvent } from "react";
import { useWidth } from "@/components/svgchart";
import type { Point } from "@/lib/thesis/paper";

const INK = "var(--ink)", RED = "var(--cardinal)", FOG = "var(--fog)", TEAL = "var(--teal)", PLUM = "var(--plum)", POPPY = "var(--poppy)", GREY = "var(--grey)", HAIR = "var(--hair)", QUIET = "var(--quiet)";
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
const owner = (p: string) => (/^CP2/.test(p) ? TEAL : /^Rio Grande/.test(p) ? PLUM : /^Port Arthur/.test(p) ? POPPY : /^Corpus/.test(p) ? RED : INK);
type Words = { running: string; runningNote: string; starting: string; startingNote: string; lost: string; lostNote: string };
export function Fleet({ running, starting, due, words }: { running: number; starting: number; due: { year: number; project: string; v: number }[]; words: Words }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const today = running + starting, years = [2027, 2028, 2029, 2030, 2031], small = W < 760;
  const f = (v: number) => v.toFixed(2);
  if (small) {
    const L = 0, R = 6, S = (W - L - R) / 39.2, row = 38;
    let at = today, y = 0;
    const rows = due.map((d) => { const from = at; at += d.v; return { ...d, from }; });
    const items: React.ReactNode[] = [];
    items.push(<g key="t"><text x={0} y={13} className="b">Today</text>
      <rect x={0} y={20} width={running * S} height={26} fill={INK} /><rect x={running * S + 1} y={20} width={starting * S - 1} height={26} fill={GREY} />
      <text x={0} y={63}>{words.running} <tspan className="n g">{f(running)}</tspan></text><text x={running * S + 1} y={63}>{words.starting} <tspan className="n g">{f(starting)}</tspan></text></g>);
    y = 98;
    let last = 0;
    for (const d of rows) {
      const head = d.year !== last; last = d.year;
      if (head) { items.push(<g key={`y${d.year}`}><line x1={0} x2={W} y1={y - 14} y2={y - 14} stroke={HAIR} /><text x={0} y={y + 4} className="b">{d.year}</text></g>); }
      const x = d.from * S, w = d.v * S, label = short(d.project);
      items.push(<g key={d.project}><line x1={x} x2={x} y1={y - (head ? 14 : 24)} y2={y - 6} stroke={HAIR} />
        <rect x={x} y={y - 6} width={Math.max(3, w)} height={13} fill={owner(d.project)} />
        <text x={x - 7} y={y + 5} textAnchor="end">{label} <tspan className="n">{f(d.v)}</tspan></text></g>);
      y += 24;
      if (rows[rows.indexOf(d) + 1]?.year !== d.year) y += 10;
    }
    y += 4;
    items.push(<g key="lost"><line x1={0} x2={W} y1={y - 14} y2={y - 14} stroke={INK} /><text x={0} y={y + 6} className="b">{words.lost}: over 10</text>
      <rect x={0} y={y + 14} width={10 * S} height={18} fill="none" stroke={RED} strokeWidth="1.5" strokeDasharray="4 3" /><text x={10 * S + 8} y={y + 28} className="g">{words.lostNote}</text></g>);
    return <div ref={box}><svg width={W} height={y + row} role="img" aria-label="Capacity running, starting and being built, by project and year">{items}</svg></div>;
  }
  const H = Math.max(560, Math.min(680, W * 0.78)), T = 20, B = 30, S = (H - T - B) / 38.2, Y = (v: number) => H - B - v * S;
  const fleet = 146, lostW = 122, x0 = 30, step = (W - x0 - fleet - lostW) / years.length, bw = 44, first = x0 + fleet + step - bw;
  let base = today;
  const cols = years.map((year, k) => {
    const mine = due.filter((d) => d.year === year), from = base;
    const blocks = mine.map((d) => { const b = { ...d, y1: base, y2: base + d.v }; base += d.v; return b; });
    const ys = apart(blocks.map((b) => (Y(b.y1) + Y(b.y2)) / 2), 17, 0, Y(from) - 9);
    return { year, x: first + step * k, from, to: base, blocks, ys };
  });
  const lx = W - 70, lost = wrap(words.lost, 13), note = wrap(words.lostNote, 14), top = Y(10) - 12 - (lost.length + note.length - 1) * 16;
  return (
    <div ref={box}>
      <svg width={W} height={H} role="img" aria-label="Capacity running, starting and being built, by project and year">
        {[10, 20, 30].map((t) => <g key={t}><line x1={x0} x2={W} y1={Y(t)} y2={Y(t)} stroke={HAIR} /><text x={x0 - 8} y={Y(t) + 4} textAnchor="end" className="n g">{t}</text></g>)}
        <rect x={x0} y={Y(running)} width={fleet} height={running * S} fill={INK} />
        <rect x={x0} y={Y(today)} width={fleet} height={starting * S - 1.5} fill={GREY} />
        <text x={x0 + 12} y={Y(running) + 25} className="b" style={{ fill: "#fff" }}>{words.running}</text>
        <text x={x0 + 12} y={Y(running) + 54} className="n" style={{ fill: "#fff", fontSize: 28 }}>{f(running)}</text>
        {wrap(words.runningNote, 18).map((l, i) => <text key={l} x={x0 + 12} y={Y(running) + 76 + i * 16} style={{ fill: "#fff" }}>{l}</text>)}
        <text x={x0 + 12} y={Y(today) + 21} className="b" style={{ fill: "#fff" }}>{words.starting}</text>
        <text x={x0 + 12} y={Y(today) + 42} className="n" style={{ fill: "#fff", fontSize: 18 }}>{f(starting)}</text>
        {wrap(words.startingNote, 20).map((l, i) => <text key={l} x={x0 + 12} y={Y(today) + 60 + i * 15} style={{ fill: "#fff", fontSize: 12 }}>{l}</text>)}
        <text x={x0} y={H - 9} className="b">Today</text>
        {cols.map((c, k) => (
          <g key={c.year}>
            <line x1={k ? cols[k - 1].x + bw : x0 + fleet} x2={c.x} y1={Y(c.from)} y2={Y(c.from)} stroke={INK} />
            <rect x={c.x} y={Y(c.from)} width={bw} height={c.from * S} fill={FOG} />
            {c.blocks.map((b, i) => <g key={b.project}>
              <rect x={c.x} y={Y(b.y2)} width={bw} height={Math.max(2, b.v * S - 1.5)} fill={owner(b.project)} />
              {k === cols.length - 1 ? <>{[short(b.project).replace(/ phase \d$/, ""), `${/phase \d$/.exec(short(b.project))?.[0] ?? ""} `].map((q, j) => (j && !q.trim() ? null : <text key={j} x={c.x + bw + 9} y={Y(b.y2) + (i ? 9 : 14) + j * 16}>{q}{j || !/phase/.test(short(b.project)) ? <tspan className="n g"> {f(b.v)}</tspan> : null}</text>))}</>
              : c.blocks.length === 2 && (c.to - c.from) * S < 34 ? (i ? <text x={c.x - 11} y={(Y(c.from) + Y(c.to)) / 2 + 3} textAnchor="end" style={{ paintOrder: "stroke", stroke: "#fff", strokeWidth: 4 }}>{[...c.blocks].reverse().map((q, j) => <tspan key={q.project}>{j ? ", " : ""}{short(q.project)} <tspan className="n g">{f(q.v)}</tspan></tspan>)}</text> : null)
              : <><path d={`M${c.x - 2},${(Y(b.y1) + Y(b.y2)) / 2}L${c.x - 8},${c.ys[i]}`} stroke={QUIET} fill="none" />
              <text x={c.x - 11} y={c.ys[i] + 4.5} textAnchor="end" style={{ paintOrder: "stroke", stroke: "#fff", strokeWidth: 4 }}>{short(b.project)} <tspan className="n g">{f(b.v)}</tspan></text></>}
            </g>)}
            <text x={c.x + bw / 2} y={H - 9} textAnchor="middle" className="b">{c.year}</text>
          </g>
        ))}
        <line x1={x0} x2={lx - 26} y1={H - B} y2={H - B} stroke={INK} />
        <line x1={lx} x2={W} y1={H - B} y2={H - B} stroke={INK} />
        <rect x={lx + 1} y={Y(10)} width={68} height={10 * S} fill="#fff" stroke={RED} strokeWidth="1.6" strokeDasharray="5 3.5" />
        <text x={lx + 35} y={Y(5) - 4} textAnchor="middle" style={{ fill: RED }}>over</text><text x={lx + 35} y={Y(5) + 20} textAnchor="middle" className="n" style={{ fill: RED, fontSize: 28 }}>10</text>
        {[...lost, ...note].map((l, i) => <text key={l + i} x={W} textAnchor="end" y={top + i * 16} className={i < lost.length ? "b" : "g"} style={{ paintOrder: "stroke", stroke: "#fff", strokeWidth: 4, ...(i < lost.length ? { fill: RED } : { fontSize: 12 }) }}>{l}</text>)}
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
  const H = W < 560 ? 320 : 380, T = 30, B = W < 560 ? 44 : 26, n = exports.length, slot = W / n, bw = slot * 0.62, Y = (v: number) => T + (H - T - B) * (1 - v / 18.4);
  const step = (p: Point[]) => p.map((q, i) => `${i ? "L" : "M"}${slot * i},${Y(q.v!)}L${slot * (i + 1)},${Y(q.v!)}`).join("");
  const small = W < 560;
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label="US LNG exports by year, against the capacity of the trains">
      {exports.map((q, i) => <g key={q.x}><rect x={slot * i + (slot - bw) / 2} y={Y(q.v!)} width={bw} height={Y(0) - Y(q.v!)} fill={RED} />
        <text x={slot * i + slot / 2} y={small ? H - 7 : Y(0) - 9} textAnchor="middle" className="n" style={{ fill: small ? INK : "#fff", fontSize: small ? 12 : 13 }}>{q.say}</text>
        <text x={slot * i + slot / 2} y={small ? H - 25 : H - 7} textAnchor="middle" className="g">{small ? `’${q.x.slice(2, 4)}` : q.x.slice(0, 4)}</text></g>)}
      <path d={step(running)} fill="none" stroke={INK} strokeWidth="2.5" />
      <path d={step(withStarting).replace(/^/, "")} fill="none" stroke={INK} strokeWidth="1.5" strokeDasharray="4 3" />
      <line x1={0} x2={W} y1={Y(0)} y2={Y(0)} stroke={INK} />
      <text x={slot * 3 - 9} y={Y(running[3].v!) + 5} textAnchor="end" className="b">{small ? "Capacity running" : "Capacity of the trains listed as running"}</text>
      <text x={slot * 5 - 8} y={Y(withStarting[6].v!) - 2} textAnchor="end">{small ? "with trains starting up" : "the same, with the trains starting up"}</text>
      <path d={`M${slot * 5 - 4},${Y(withStarting[6].v!) - 6}L${slot * 6 + 6},${Y(withStarting[6].v!) - 6}`} stroke={QUIET} fill="none" />
    </svg></div>
  );
}

/* ---------------------------------------------------------------- price: the dock against the world, the gap shaded */
export function Gap({ dock, home, europe, asia, gapWord }: { dock: Point[]; home: Point[]; europe: Point[]; asia: Point[]; gapWord: string }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const [at, setAt] = useState<number | null>(null);
  const small = W < 640, H = small ? 380 : 470, T = 14, B = 28, R = small ? 90 : 168, L = 30, n = europe.length;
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
        {europe.map((q, i) => (small && i % 2 ? null : <text key={q.x} x={X(i)} y={H - 7} textAnchor="middle" className={i === at ? "b" : "g"}>{q.x.slice(0, 3)}</text>))}
        {at !== null ? <line x1={X(at)} x2={X(at)} y1={T} y2={H - B} stroke={INK} /> : null}
        {S.slice().reverse().map((s) => <path key={s.name} d={line(s.p)} fill="none" stroke={s.c} strokeWidth={s.w} strokeLinejoin="round" />)}
        {/* the gap, measured on the last month that has both */}
        <line x1={X(last)} x2={X(last)} y1={Y(europe[last].v!) + 5} y2={Y(dock[last].v!) - 5} stroke={INK} />
        <text x={X(last) - (small ? 5 : 9)} y={small ? Y(11.6) : (Y(europe[last].v!) + Y(dock[last].v!)) / 2 - 3} textAnchor="end" className="s" style={{ fontSize: small ? 13.5 : 19, fontWeight: 640 }}>{gapWord}</text>
        <text x={X(last) - (small ? 5 : 9)} y={small ? Y(11.6) + 17 : (Y(europe[last].v!) + Y(dock[last].v!)) / 2 + 17} textAnchor="end" className="n">{europe[last].say} against {dock[last].say}</text>
        <circle cx={X(1)} cy={Y(europe[1].v!)} r="4" fill={RED} /><text x={X(1) + (small ? 3 : 0)} y={Y(europe[1].v!) + (small ? -14 : 24)} textAnchor={small ? "end" : "middle"} className="n" style={{ fill: RED }}>{europe[1].say}</text>
        {S.map((s, k) => { const i = ends[k], q = s.p[i], x = k === 2 ? X(i) + 10 : W - R + 10, y = k === 2 ? Y(q.v!) + 5 : want[k] + 4.5; return <g key={s.name}><circle cx={X(i)} cy={Y(q.v!)} r={s.w > 2 ? 4 : 2.5} fill={s.c} />
          <text x={x} y={y} className={s.w > 2 ? "b" : ""} style={{ fill: s.c === QUIET ? GREY : s.c }}>{s.name} <tspan className="n" style={{ fontWeight: 400 }}>{q.say}</tspan></text></g>; })}
      </svg>
      {at !== null ? <div className="read" style={{ top: 4, left: X(at) + 200 > W ? X(at) - 206 : X(at) + 14, width: 192 }}><p style={{ fontWeight: 600 }}>{europe[at].x}</p>{S.map((s) => (s.p[at].v === null ? null : <p key={s.name}><span>{s.name.replace(", at the dock", "")}</span><span className="fig">{s.p[at].say}</span></p>))}</div> : null}
    </div>
  );
}

/* ---------------------------------------------------------------- the terminals, one small drawing each, all on one scale */
export function Terminals({ of }: { of: { name: string; years: Point[]; rise: Point }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240);
  const per = W < 560 ? 2 : W < 1000 ? 4 : 7, gap = 26, w = (W - gap * (per - 1)) / per, H = 150, top = Math.max(...of.flatMap((t) => t.years.map((y) => y.v ?? 0)));
  return (
    <div ref={box} style={{ display: "grid", gridTemplateColumns: `repeat(${per}, minmax(0, 1fr))`, gap: `26px ${gap}px` }}>
      {of.map((t) => { const big = (t.rise.v ?? 0) > 200, slot = w / t.years.length, c = big ? RED : QUIET; return (
        <div key={t.name} style={{ borderTop: `1px solid ${HAIR}`, paddingTop: 8, display: "flex", flexDirection: "column" }}>
          <p style={{ fontWeight: 600, fontSize: 14, lineHeight: 1.25, minHeight: 36 }}>{t.name}</p>
          <p className="fig" style={{ fontSize: 22, lineHeight: 1.3, letterSpacing: "-0.04em", color: big ? RED : INK }}>{(t.rise.v ?? 0) > 0 ? "+" : ""}{t.rise.say.replace("-", "−")}</p>
          <svg width={w} height={H} role="img" aria-label={`${t.name}, Bcf a year from 2019 to 2025`} style={{ marginTop: 8 }}>
            {t.years.map((y, i) => (y.v === null ? null : <rect key={y.x} x={slot * i + 1} width={slot - 3} y={(H - 34) * (1 - y.v / top) + 14} height={Math.max(1, (H - 34) * (y.v / top))} fill={c} />))}
            <line x1={0} x2={w} y1={H - 20} y2={H - 20} stroke={INK} />
            {(() => { const i = t.years.length - 1, y = t.years[i]; return <text x={w} y={(H - 34) * (1 - (y.v ?? 0) / top) + 9} textAnchor="end" className="n" style={{ fontSize: 12 }}>{y.say}</text>; })()}
            <text x={0} y={H - 5} className="g" style={{ fontSize: 12 }}>{t.years[0].x}</text><text x={w} y={H - 5} textAnchor="end" className="g" style={{ fontSize: 12 }}>{t.years[t.years.length - 1].x}</text>
          </svg>
        </div>); })}
    </div>
  );
}

/* ---------------------------------------------------------------- Qatar's cargoes, one ship a cargo */
export function Ships({ of }: { of: { month: string; n: number }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(560);
  const s = W < 420 ? 27 : 33, per = Math.floor(W / s);
  let y = 0;
  return (
    <div ref={box}><svg width={W} height={of.reduce((a, m) => a + Math.ceil(m.n / per) * 17 + 46, 0) - 14} role="img" aria-label={of.map((m) => `${m.month}: ${m.n} cargoes`).join("; ")}>
      {of.map((m) => { const at = y; y += Math.ceil(m.n / per) * 17 + 46; return <g key={m.month} transform={`translate(0,${at})`}>
        <text x={0} y={16}><tspan className="n" style={{ fontSize: 20 }}>{m.n}</tspan><tspan dx="9">{m.month}</tspan></text>
        {Array.from({ length: m.n }, (_, i) => <path key={i} transform={`translate(${(i % per) * s},${28 + Math.floor(i / per) * 17})`} fill={RED}
          d="M0 7.5H25.5L23 12H3.2ZM4.2 6.5a2.6 2.6 0 0 1 5.2 0ZM10.2 6.5a2.6 2.6 0 0 1 5.2 0ZM16.2 6.5V1.5H20.6V6.5Z" />)}
      </g>; })}
    </svg></div>
  );
}

/* ---------------------------------------------------------------- the share of US gas */
export function Share({ of }: { of: Point[] }) {
  const [box, W] = useWidth<HTMLDivElement>(560);
  const H = 250, T = 26, B = 26, n = of.length, slot = W / n, top = 16.5, Y = (v: number) => T + (H - T - B) * (1 - v / top);
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label="LNG exports as a share of US dry gas production, by year">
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
    <div ref={box}><svg width={W} height={H} role="img" aria-label="Cost of a tonne of yearly capacity, by project">
      {[1000, 1200, 1400, 1600].map((t) => <g key={t}><line x1={X(t)} x2={X(t)} y1={20} y2={H - 6} stroke={HAIR} /><text x={X(t)} y={12} textAnchor="middle" className="n g">{f(t)}</text></g>)}
      {rows.map((p) => <g key={p.name}>
        <line x1={0} x2={W} y1={p.y - 6} y2={p.y - 6} stroke={HAIR} />
        <text x={0} y={p.y + 13} className="b" style={{ paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 }}>{p.name}</text>
        {p.ranges.map((g, k) => {
          const y = p.y + (small ? 28 : 9) + k * line, one = g.hi === g.lo, x1 = X(g.lo), x2 = X(g.hi), say = `${one ? f(g.lo) : `${f(g.lo)} to ${f(g.hi)}`}${g.note ? ` ${g.note}` : ""}`, room = x2 + 12 + say.length * 7.6 < W;
          return <g key={k}>{one ? <circle cx={x1} cy={y} r="5.5" fill={k ? "#fff" : RED} stroke={RED} strokeWidth="1.6" /> : <rect x={x1} y={y - 5.5} width={x2 - x1} height="11" fill={k ? "#fff" : RED} stroke={RED} strokeWidth="1.6" />}
            <text x={room ? x2 + 12 : x1 - 10} y={y + 4.5} textAnchor={room ? "start" : "end"} className="n" style={{ fontSize: 12.5, paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 }}>{say}</text></g>; })}
      </g>)}
    </svg></div>
  );
}
