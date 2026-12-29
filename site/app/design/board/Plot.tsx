"use client";
// Chain 1001 (session 43700): a price's line over time, read with a finger, a mouse or the arrow keys. The opening's chart and an opened price's history are both this.
import { useMemo, useState, type KeyboardEvent, type PointerEvent } from "react";
import { DAY, say } from "./words";

const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], W = 1000, H = 300;
export type Line = { name: string; fill: string; u: string; pts: [day: number, v: number][]; dash?: boolean };   // dash (pass 7): a second line set against the subject, told from the first by its stroke
const at = (d: number) => new Date(d * DAY);
const words = (d: number, f: string) => { const x = at(d); return f === "M" || f === "Q" ? `${MON[x.getUTCMonth()]} ${x.getUTCFullYear()}` : `${x.getUTCDate()} ${MON[x.getUTCMonth()]} ${x.getUTCFullYear()}`; };
/** Whole, round steps: about four of them between the lowest and the highest. */
function steps(lo: number, hi: number) {
  const raw = (hi - lo) / 4, p = 10 ** Math.floor(Math.log10(raw || 1)), k = [1, 2, 2.5, 5, 10].find((x) => x * p >= raw)! * p, out: number[] = [];
  for (let v = Math.ceil(lo / k) * k; v <= hi + k * 1e-6; v += k) out.push(Math.abs(v) < k / 1e6 ? 0 : v);
  return out;
}
/** The point of a line nearest a day. */
function near(d: number, q: [number, number][]) {
  let i = 0, j = q.length - 1;
  while (j - i > 1) { const k = (i + j) >> 1; if (q[k][0] <= d) i = k; else j = k; }
  return Math.abs(q[j][0] - d) < Math.abs(q[i][0] - d) ? j : i;
}

/** pct: each line as its change from one day, `zero` (its own first day where none is given), so that prices in different units stand on one scale. */
export function Plot({ lines, f = "D", pct = false, band, label, zero, rest, ends = false, marks, pins, solo = false }: { solo?: boolean; pins?: [line: number, day: number, words: string][]; lines: Line[]; f?: string; pct?: boolean; band?: [number, number]; label: string; zero?: number; rest?: number; ends?: boolean; marks?: number[] }) {
  const [on, setOn] = useState<number | null>(null);
  const p = useMemo(() => {
    const val = lines.map((l) => l.pts.map(([d, v]) => [d, pct ? 100 * (v / l.pts[zero === undefined ? 0 : near(zero, l.pts)][1] - 1) : v] as [number, number])), all = val.flat();
    let lo = Infinity, hi = -Infinity, x0 = Infinity, x1 = -Infinity;
    for (const [d, v] of all) { lo = Math.min(lo, v); hi = Math.max(hi, v); x0 = Math.min(x0, d); x1 = Math.max(x1, d); }
    if (hi === lo) { hi += 1; lo -= 1; }
    const pad = (hi - lo) * 0.06; if (lo > 0 && lo < (hi - lo) * 0.6) lo = 0; else lo -= pad; hi += pad;
    const X = (d: number) => (W * (d - x0)) / (x1 - x0 || 1), Y = (v: number) => (H * (hi - v)) / (hi - lo), span = x1 - x0, hole = ({ D: 12, W: 24, M: 62, Q: 130 } as Record<string, number>)[f];
    const path = val.map((q) => q.map(([d, v], i) => `${i && d - q[i - 1][0] <= hole ? "L" : "M"}${X(d).toFixed(1)},${Y(v).toFixed(1)}`).join(""));
    const y0 = at(x0).getUTCFullYear(), y1 = at(x1).getUTCFullYear(), ticks: [number, string][] = [];
    if (span > 1100) { const k = [1, 2, 5, 10].find((s) => (y1 - y0) / s <= 9)!; for (let y = Math.ceil((y0 + 0.01) / k) * k; y <= y1; y += k) ticks.push([Date.UTC(y, 0, 1) / DAY, String(y)]); }
    else if (span > 700) for (let y = y0 + 1; y <= y1; y += 1) ticks.push([Date.UTC(y, 0, 1) / DAY, String(y)]);   // pass 8: two years and more are marked by the year alone, so that the phone's marks do not run together
    else { const k = span > 250 ? 2 : 1; for (let m = at(x0).getUTCMonth() + 1; Date.UTC(y0, m, 1) / DAY <= x1; m += 1) { const d = Date.UTC(y0, m, 1) / DAY, mo = at(d).getUTCMonth(); if (mo % k === 0) ticks.push([d, mo === 0 ? String(at(d).getUTCFullYear()) : MON[mo]]); } }
    return { val, X, Y, x0, x1, path, ticks: ticks.filter(([d]) => X(d) > 18 && X(d) < W - 18), grid: steps(lo, hi).filter((v) => Y(v) > 6), zero: lo < 0 && hi > 0 };
  }, [lines, pct, f, zero]);
  const base = lines[0].pts;
  const go = (e: PointerEvent<HTMLElement>) => { const b = e.currentTarget.getBoundingClientRect(); setOn(near(p.x0 + ((e.clientX - b.left) / b.width) * (p.x1 - p.x0), base)); };
  const keys = (e: KeyboardEvent) => { const s = ({ ArrowRight: 1, ArrowLeft: -1, PageUp: 20, PageDown: -20 } as Record<string, number>)[e.key]; if (s) { e.preventDefault(); setOn(Math.max(0, Math.min(base.length - 1, (on ?? base.length) + s))); } };
  const i = Math.min(on ?? (rest === undefined ? base.length - 1 : near(rest, base)), base.length - 1), d = base[i][0];
  // solo (pass 8): a small chart of one line, the others drawn behind it only to give it a scale and something to stand against; they are not named or read
  const tag = (solo ? lines.slice(0, 1) : lines).map((l, k) => { const j = k ? near(d, l.pts) : i; return { l, v: l.pts[j][1], c: p.val[k][j][1], y: p.Y(p.val[k][j][1]) }; });
  // names at the lines' ends are pushed apart until each has room
  const room = [...tag].sort((a, b) => a.y - b.y).map((q) => ({ q, y: q.y })); for (let k = 1; k < room.length; k += 1) if (room[k].y - room[k - 1].y < 76) { const m = (room[k].y + room[k - 1].y) / 2; room[k - 1].y = Math.max(18, m - 38); room[k].y = room[k - 1].y + 76; }
  // pass 7: with three names the pairs above can undo each other, so every name is then held 76 below the one over it, and the column is lifted if it runs off the foot
  for (let k = 1; k < room.length; k += 1) room[k].y = Math.max(room[k].y, room[k - 1].y + 76);
  for (let k = room.length - 1, foot = H - 22; k >= 0 && room.length > 2; k -= 1, foot -= 76) room[k].y = Math.min(room[k].y, foot);
  const pc = (v: number) => `${v <= -0.5 ? "\u2212" : v >= 0.5 ? "+" : ""}${Math.abs(Math.round(v))}%`;
  return (
    <div className="q-plot" data-pct={pct || ends || undefined}>
      <div className="q-pic" role="slider" tabIndex={0} aria-label={label} aria-valuemin={0} aria-valuemax={base.length - 1} aria-valuenow={i} aria-valuetext={`${words(d, f)}: ${tag.map((q) => `${q.l.name} ${say(q.v, q.l.u)}`).join(", ")}`}
        onKeyDown={keys} onPointerMove={go} onPointerDown={go} onPointerLeave={(e) => { if (e.pointerType !== "touch") setOn(null); }} onBlur={() => setOn(null)}>
        <svg viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="none" aria-hidden="true">
          {band && <rect x={p.X(band[0])} width={p.X(band[1]) - p.X(band[0])} y="0" height={H} className="q-band" />}
          {p.grid.map((v) => <line key={v} x1="0" x2={W} y1={p.Y(v)} y2={p.Y(v)} className={v === 0 && p.zero ? "q-zero" : "q-grid"} />)}
          {p.path.map((s, k) => [s, k] as const).sort((a, b) => (solo ? b[1] - a[1] : 0)).map(([s, k]) => <path key={k} d={s} className={solo && k ? "q-back" : undefined} style={{ stroke: lines[k].fill, strokeDasharray: lines[k].dash ? "5 4" : undefined }} />)}
          {on !== null && <line x1={p.X(d)} x2={p.X(d)} y1="0" y2={H} className="q-at" />}
        </svg>
        {p.grid.map((v, k) => <i key={v} style={{ top: `${p.Y(v) / 3}%` }}>{pct ? (v === 0 ? "0" : `${v > 0 ? "+" : "\u2212"}${Math.abs(v)}${k === p.grid.length - 1 ? "%" : ""}`) : p.grid.every((g) => Number.isInteger(g)) ? say(v, lines[0].u).replace(/\.00$/, "") : say(v, lines[0].u)}</i>)}
        {(marks ? marks.map((x) => [x, words(x, "D").replace(/ \d{4}$/, "")] as [number, string]) : p.ticks).map(([x, w]) => <span key={x} style={{ left: `${p.X(x) / 10}%` }}>{w}</span>)}
        {on !== null && (pct || ends) && <em style={{ left: `${Math.max(8, Math.min(92, p.X(d) / 10))}%` }}>{words(d, f)}</em>}
        {pins?.map(([k, x, w]) => { const j = near(x, lines[k].pts), q = p.val[k][j]; return <s key={w} style={{ left: `${p.X(q[0]) / 10}%`, top: `${p.Y(q[1]) / 3}%`, color: lines[k].fill }}><q>{w}</q></s>; })}
        {tag.map((q) => <u key={q.l.name} style={{ left: `${p.X(d) / 10}%`, top: `${q.y / 3}%`, background: q.l.fill }} />)}
      </div>
      {(pct || ends) && <ul className="q-ends" aria-hidden="true">{room.map(({ q, y }) => <li key={q.l.name} className={q.l.dash ? "is-dash" : undefined} style={{ top: `${y / 3}%`, color: q.l.fill }}><b>{q.l.name}</b><span>{say(q.v, q.l.u)}</span>{pct && <small>{pc(q.c)}</small>}</li>)}</ul>}
      <p className="q-say" aria-hidden="true"><b>{words(d, f)}</b>{!pct && <span>{say(tag[0].v, lines[0].u)}</span>}</p>
    </div>
  );
}
