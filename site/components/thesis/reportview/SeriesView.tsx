"use client";
// Energy Research Warehouse (ERW) site, chain 985 (session 33065): the report's series, drawn from its own tables. A name, a unit or
// a value on the drawing is a cell of the table under it; the card shows each cell as the report writes it ("11.42 on 1
// October"), and an empty cell is a gap in the line, never a zero. A pointer, a finger or the arrow keys move the reading.
import { useState, type KeyboardEvent, type PointerEvent } from "react";
import { bounds, num, ticksOf, useWidth } from "@/components/svgchart";

export type Drawn = { name: string; color: string; dash?: string; width?: number; kind?: "column" | "line" | "step"; values: (number | null)[]; says: string[] };
export type SeriesProps = { id: string; title: string; unit: string; x: string[]; ticks: string[]; series: Drawn[]; stacked?: boolean; gapBefore?: number; gapName?: string; room?: number; height?: number; total?: { name: string; says: string[] } };

export function SeriesView({ id, title, unit, x, ticks, series, stacked = false, gapBefore, gapName, room, height = 320, total }: SeriesProps) {
  const [box, W] = useWidth<HTMLDivElement>(1088);
  const [at, setAt] = useState<number | null>(null);
  const small = W < 640, n = x.length, L = 44, T = 26, B = 26;
  const names = Math.max(...series.map((s) => s.name.length));
  const R = small ? 8 : Math.min(310, (room ?? names) * 6.3 + 22);      // `room`: the letters of the drawing above, so that the two share their years
  const sum = (i: number) => series.reduce((a, s) => a + Math.max(0, s.values[i] ?? 0), 0);
  const b = bounds(stacked ? x.map((_, i) => sum(i)).concat(0) : series.flatMap((s) => s.values.filter((v): v is number => v !== null)).concat(0));
  const Y = (v: number) => T + (height - T - B) * (1 - (v - b.lo) / (b.hi - b.lo));
  const extra = gapBefore === undefined ? 0 : 0.6, slot = (W - L - R) / (n + extra);
  const X = (i: number) => L + slot * (i + 0.5 + (gapBefore !== undefined && i >= gapBefore ? extra : 0));
  const bw = Math.min(56, slot * 0.66);

  // the names at the right, each beside its line's last value (or its part of the last column), pushed apart where they would touch
  const ends = series.map((s, k) => {
    let i = n - 1; while (i > 0 && s.values[i] === null) i -= 1;
    const under = stacked ? series.slice(0, k).reduce((a, q) => a + (q.values[n - 1] ?? 0), 0) : 0;
    const y = stacked ? Y(under + (s.values[n - 1] ?? 0) / 2) : Y(s.values[i] ?? 0);
    return { k, y, from: stacked ? X(n - 1) + bw / 2 : X(i) + (s.kind === "column" ? bw / 2 : s.kind === "step" ? slot / 2 : 4), at: y };
  }).sort((p, q) => p.y - q.y);
  for (let i = 1; i < ends.length; i += 1) ends[i].at = Math.max(ends[i].at, ends[i - 1].at + 16);
  const over = (ends[ends.length - 1]?.at ?? 0) - (height - B); if (over > 0) for (let i = ends.length - 1, y = height - B; i >= 0; i -= 1, y -= 16) ends[i].at = Math.min(ends[i].at, y);

  const place = (e: PointerEvent) => { const r = e.currentTarget.getBoundingClientRect(), px = e.clientX - r.left; let best = 0; for (let i = 1; i < n; i += 1) if (Math.abs(X(i) - px) < Math.abs(X(best) - px)) best = i; setAt(best); };
  const keys = (e: KeyboardEvent) => {
    const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (step) { e.preventDefault(); setAt((v) => (v === null ? (step > 0 ? 0 : n - 1) : Math.min(n - 1, Math.max(0, v + step)))); } else if (e.key === "Escape") setAt(null);
  };
  const every = Math.ceil((small ? 40 : 58) / slot);
  const path = (s: Drawn) => {
    let d = "", on = false;
    s.values.forEach((v, i) => {
      if (v === null) { on = false; return; }
      if (s.kind === "step") { d += `${on ? "L" : "M"}${(X(i) - slot / 2).toFixed(1)},${Y(v).toFixed(1)}L${(X(i) + slot / 2).toFixed(1)},${Y(v).toFixed(1)}`; } else d += `${on ? "L" : "M"}${X(i).toFixed(1)},${Y(v).toFixed(1)}`;
      on = true;
    });
    return d;
  };
  const cardW = 292, left = at === null ? 0 : X(at) + 16 + cardW > W ? Math.max(0, X(at) - 16 - cardW) : X(at) + 16;
  const listed = stacked ? [...series].reverse() : series;
  const key = (s: Drawn) => <svg width="18" height="10" aria-hidden="true" className="inline-block shrink-0">{(s.kind ?? "line") === "column" || stacked ? <rect x="3" width="12" height="10" fill={s.color} /> : <line x1="0" x2="18" y1="5" y2="5" stroke={s.color} strokeWidth={s.width ?? 2} strokeDasharray={s.dash} />}</svg>;
  return (
    <figure className="m-0" data-chart-width={W} data-report-chart={id}>
      <figcaption className="mb-2 text-sm font-medium">{title}<span className="font-normal text-muted">, {unit}</span></figcaption>
      {small ? (                                              /* on a phone the names above the drawing carry the values, so that no card covers the lines */
        <div className="mb-2 text-xs" {...(at === null ? {} : { "data-chart-card": "1" })} aria-live="polite">
          <p className="m-0 min-h-[18px] font-semibold">{at === null ? "" : x[at]}</p>
          <ul className="m-0 mt-1 grid list-none grid-cols-2 gap-x-6 gap-y-1 p-0">{[...listed.map((s) => ({ s, name: s.name, says: s.says })), ...(total ? [{ s: null, ...total }] : [])].map((r) => <li key={r.name} className="flex min-h-[20px] items-start gap-1.5"><span className="mt-1 w-[18px] shrink-0">{r.s ? key(r.s) : null}</span><span className="min-w-0 flex-1 text-muted">{r.name}</span>{at !== null && r.says[at] ? <span className="shrink-0 text-right font-mono">{r.says[at]}</span> : null}</li>)}</ul>
        </div>
      ) : null}
      <div ref={box} className="relative touch-pan-y" tabIndex={0} role="group" aria-label={`${title}, ${unit}. The arrow keys read the values; the table below holds them all.`}
        onKeyDown={keys} onBlur={() => setAt(null)} onPointerMove={(e) => { if (e.pointerType !== "touch") place(e); }} onPointerDown={place} onPointerLeave={(e) => { if (e.pointerType !== "touch") setAt(null); }}>
        <svg width={W} height={height} viewBox={`0 0 ${W} ${height}`} aria-hidden="true" className="block">
          {ticksOf(b).map((t) => <g key={t}><line x1={L} x2={W - R} y1={Y(t)} y2={Y(t)} stroke={t === 0 ? "var(--color-ink)" : "var(--color-rule)"} /><text x={L - 8} y={Y(t) + 4} textAnchor="end" fontSize="12" fill="var(--color-muted)">{num(t)}</text></g>)}
          {x.map((_, i) => ((i % every === 0 || (i === n - 1 && i % every >= every / 2)) ? <text key={i} x={X(i)} y={height - 6} textAnchor="middle" fontSize="12" fill={i === at ? "var(--color-ink)" : "var(--color-muted)"}>{ticks[i]}</text> : null))}
          {gapBefore !== undefined && gapName ? <text x={(X(gapBefore) + X(n - 1)) / 2} y={T - 10} textAnchor="middle" fontSize="12" fill="var(--color-muted)">{gapName}</text> : null}
          {at !== null ? <rect x={X(at) - slot / 2} y={T} width={slot} height={height - T - B} fill="var(--color-paper)" /> : null}
          {at !== null && !stacked && series.some((s) => s.kind !== "column") ? <line x1={X(at)} x2={X(at)} y1={T} y2={height - B} stroke="var(--color-muted)" /> : null}
          {series.map((s, k) => {
            if (stacked) return s.values.map((v, i) => { if (!v) return null; const u = series.slice(0, k).reduce((a, q) => a + (q.values[i] ?? 0), 0), h = Y(u) - Y(u + v); return <rect key={`${k}|${i}`} x={X(i) - bw / 2} y={Y(u + v)} width={bw} height={Math.max(0.5, h - (h > 4 ? 2 : 0))} fill={s.color} />; });
            if (s.kind === "column") return s.values.map((v, i) => (v === null ? null : <rect key={`${k}|${i}`} x={X(i) - bw / 2} y={Y(v)} width={bw} height={Y(0) - Y(v)} fill={s.color} />));
            return <g key={k}><path d={path(s)} fill="none" stroke={s.color} strokeWidth={s.width ?? 2} strokeDasharray={s.dash} strokeLinejoin="round" />{s.values.map((v, i) => (v !== null && s.kind !== "step" && (i === at || (s.values[i - 1] ?? null) === null && (s.values[i + 1] ?? null) === null) ? <circle key={i} cx={X(i)} cy={Y(v)} r="4.5" fill={s.color} stroke="#FFFFFF" strokeWidth="2" /> : null))}</g>;
          })}
          {small || series.length === 1 ? null : ends.map((e) => { const s = series[e.k], x0 = W - R + 12; return <g key={e.k}><path d={`M${e.from.toFixed(1)},${e.y.toFixed(1)}L${x0 - 4},${e.at.toFixed(1)}`} stroke="var(--color-rule)" fill="none" /><text x={x0} y={e.at + 4} fontSize="12" fill="var(--color-ink)">{s.name}</text></g>; })}
        </svg>
        {at !== null && !small ? (
          <div className="pointer-events-none absolute top-2 z-10 border border-rule bg-white px-3 py-2 text-xs shadow-sm" style={{ left, width: Math.min(cardW, W) }} data-chart-card="1" aria-live="polite">
            <p className="m-0 mb-1 font-semibold">{x[at]}</p>
            {[...listed.map((s) => ({ s, name: s.name, say: s.says[at] })), ...(total ? [{ s: null, name: total.name, say: total.says[at] }] : [])].filter((r) => r.say).map((r) => (
              <p key={r.name} className="m-0 flex items-center gap-2 py-px"><span className="w-[18px] shrink-0">{r.s ? key(r.s) : null}</span><span className="min-w-0 flex-1 text-muted">{r.name}</span><span className="shrink-0 text-right font-mono text-sm">{r.say}</span></p>
            ))}
          </div>
        ) : null}
      </div>
    </figure>
  );
}
