// Energy Research Warehouse (ERW) site, session 12600 (chain 810): the motion frame's chart parts that run along a
// time axis or down a list: columns, a line, an area, ranked bars, small multiples, a ribbon between two lines, a
// slope between two years, and stairs on a base. Each is a function of the finding's own figures, the frame's size in
// real pixels and t, the share of the ten seconds that has passed (0 the first instant, 1 the last frame). A mark that
// carries a figure carries it in data-tip too, which the frame shows under the pointer once the chart has finished.
// Colours are the frame's classes (app/research/motion.css); no colour is written here.
import type { Area, Bars, Columns, Line, Multiples, Ribbon, Slope, Stairs } from "./types";
import { clamp01, fmt, part, sizes, textW, tickDecimals, ticks } from "./draw";

export type P<C> = { c: C; t: number; w: number; h: number; uid: string };

/** Which of n labels along an axis are written when every one does not fit: the last, and every k-th before it. */
function every(n: number, slot: number, widest: number): (i: number) => boolean {
  const k = Math.max(1, Math.ceil((widest + 8) / slot));
  return (i) => (n - 1 - i) % k === 0;
}

export function ColumnsChart({ c, t, w, h }: P<Columns>) {
  const z = sizes(w);
  const n = c.points.length;
  const top = z.num + 12, bottom = z.label + 10, H = h - top - bottom;
  const max = Math.max(...c.points.map((p) => p.value));
  const slot = w / n, bw = Math.min(slot * 0.72, 120);
  const mark = c.mark ?? c.points[n - 1].label;
  const allFit = Math.max(...c.points.map((p) => textW(fmt(p.value, c.fmt), z.num, true))) <= slot - 4;
  const shown = every(n, slot, Math.max(...c.points.map((p) => textW(p.label, z.label))));
  return (
    <g>
      {c.points.map((p, i) => {
        const g = part(t, i, n);
        const bh = (p.value / max) * H * g, x = i * slot + (slot - bw) / 2, y = top + H - bh;
        const on = p.label === mark;
        return (
          <g key={p.label} data-tip={`${p.label}: ${fmt(p.value, c.fmt)}`}>
            <rect x={i * slot} y={0} width={slot} height={h} className="mo-hit" />
            <rect x={x} y={y} width={bw} height={bh} className={on ? "mo-f-card" : "mo-f-mark"} />
            {allFit || i === 0 || i === n - 1 || on ? (
              <text x={Math.min(Math.max(x + bw / 2, textW(fmt(p.value, c.fmt), z.num, true) / 2), w - textW(fmt(p.value, c.fmt), z.num, true) / 2)} y={y - 7} textAnchor="middle" fontSize={z.num} className={`mo-n ${on ? "mo-f-card" : "mo-f-ink"}`} opacity={clamp01(g * 3 - 2)}>{fmt(p.value, c.fmt)}</text>
            ) : null}
            {shown(i) ? <text x={x + bw / 2} y={h - 3} textAnchor="middle" fontSize={z.label} className="mo-t mo-f-cap">{p.label}</text> : null}
          </g>
        );
      })}
      <line x1={0} x2={w} y1={top + H} y2={top + H} className="mo-s-ink" strokeWidth={1} />
    </g>
  );
}

/** The frame of a chart over time: its scale's light rules and their figures at the left, the years under it. */
function axes(w: number, h: number, lo: number, hi: number, labels: string[], f: { decimals: number; prefix?: string; suffix?: string }, right: number) {
  const z = sizes(w);
  const ts = ticks(lo, hi, z.small ? 3 : 4);
  const d = Math.max(tickDecimals(ts), 0);
  const tickText = (v: number) => fmt(v, { ...f, decimals: d });
  const left = Math.max(...ts.map((v) => textW(tickText(v), z.label))) + 10;
  const top = z.num + 10, bottom = z.label + 10;
  const pw = w - left - right, ph = h - top - bottom;
  const y0 = ts[0], y1 = ts[ts.length - 1];
  const X = (i: number) => left + (labels.length === 1 ? pw / 2 : (i / (labels.length - 1)) * pw);
  const Y = (v: number) => top + ph - ((v - y0) / (y1 - y0 || 1)) * ph;
  const shown = every(labels.length, pw / Math.max(1, labels.length - 1), Math.max(...labels.map((s) => textW(s, z.label))));
  const node = (
    <g>
      {ts.map((v) => (
        <g key={v}>
          <line x1={left} x2={left + pw} y1={Y(v)} y2={Y(v)} className={v === 0 ? "mo-s-ink" : "mo-s-rule"} strokeWidth={1} />
          <text x={left - 8} y={Y(v) + z.label * 0.35} textAnchor="end" fontSize={z.label} className="mo-t mo-f-cap">{tickText(v)}</text>
        </g>
      ))}
      {labels.map((s, i) => (shown(i) ? <text key={s} x={X(i)} y={h - 3} textAnchor="middle" fontSize={z.label} className="mo-t mo-f-cap">{s}</text> : null))}
    </g>
  );
  return { z, left, top, pw, ph, X, Y, node, y0 };
}

/** Invisible bands, one a point, that carry each point's figure for the pointer. */
function bands(labels: string[], X: (i: number) => number, h: number, tip: (i: number) => string) {
  const half = labels.length > 1 ? (X(1) - X(0)) / 2 : 20;
  return labels.map((s, i) => <rect key={s} x={X(i) - half} y={0} width={half * 2} height={h} className="mo-hit" data-tip={tip(i)} />);
}

/** The point a line has reached at t, between the two of its points it lies between. */
function head(n: number, t: number) {
  const f = clamp01(t) * (n - 1), i = Math.min(n - 2, Math.floor(f));
  return { i: Math.max(0, i), k: n > 1 ? f - Math.max(0, i) : 0, passed: Math.min(n - 1, Math.floor(f + 1e-9)) };
}

export function LineChart({ c, t, w, h }: P<Line>) {
  const n = c.points.length, vals = c.points.map((p) => p.value);
  const lastText = fmt(vals[n - 1], c.fmt);
  const a = axes(w, h, c.zero === false ? Math.min(...vals) : Math.min(0, ...vals), Math.max(...vals), c.points.map((p) => p.label), c.fmt, textW(lastText, sizes(w).num, true) + 14);
  const pts = c.points.map((p, i) => [a.X(i), a.Y(p.value)] as const);
  const hd = head(n, t);
  const hx = n > 1 ? pts[hd.i][0] + (pts[hd.i + 1][0] - pts[hd.i][0]) * hd.k : pts[0][0];
  const hy = n > 1 ? pts[hd.i][1] + (pts[hd.i + 1][1] - pts[hd.i][1]) * hd.k : pts[0][1];
  const done = [...pts.slice(0, hd.i + 1), [hx, hy] as const];
  const at = c.points[hd.passed];
  return (
    <g>
      {a.node}
      <polyline points={done.map((p) => p.join(",")).join(" ")} fill="none" className="mo-s-card" strokeWidth={a.z.small ? 2 : 2.5} strokeLinejoin="round" />
      <circle cx={pts[0][0]} cy={pts[0][1]} r={a.z.small ? 3 : 4} className="mo-f-card" />
      <text x={pts[0][0] + 4} y={pts[0][1] - 10} fontSize={a.z.num} className="mo-n mo-f-ink mo-halo">{fmt(vals[0], c.fmt)}</text>
      <circle cx={hx} cy={hy} r={a.z.small ? 3.5 : 5} className="mo-f-card" />
      <text x={hx + 9} y={hy + a.z.num * 0.35} fontSize={a.z.num} className="mo-n mo-f-card">{t >= 1 ? lastText : fmt(at.value, c.fmt)}</text>
      {bands(c.points.map((p) => p.label), a.X, h, (i) => `${c.points[i].label}: ${fmt(c.points[i].value, c.fmt)}`)}
    </g>
  );
}

export function AreaChart({ c, t, w, h }: P<Area>) {
  const n = c.points.length, vals = c.points.map((p) => p.value);
  const lastText = fmt(vals[n - 1], c.fmt);
  const a = axes(w, h, 0, c.max ?? Math.max(...vals), c.points.map((p) => p.label), c.fmt, textW(lastText, sizes(w).num, true) + 14);
  const base = a.Y(0);
  const pts = c.points.map((p, i) => [a.X(i), a.Y(p.value)] as const);
  const hd = head(n, t);
  const hx = pts[hd.i][0] + (pts[Math.min(n - 1, hd.i + 1)][0] - pts[hd.i][0]) * hd.k;
  const hy = pts[hd.i][1] + (pts[Math.min(n - 1, hd.i + 1)][1] - pts[hd.i][1]) * hd.k;
  const done = [...pts.slice(0, hd.i + 1), [hx, hy] as const];
  const at = c.points[hd.passed];
  return (
    <g>
      {a.node}
      <polygon points={`${pts[0][0]},${base} ${done.map((p) => p.join(",")).join(" ")} ${hx},${base}`} className="mo-f-card" />
      <text x={pts[0][0] + 4} y={Math.min(pts[0][1], base - 4) - 8} fontSize={a.z.num} className="mo-n mo-f-ink">{fmt(vals[0], c.fmt)}</text>
      <text x={hx + 9} y={hy + a.z.num * 0.35} fontSize={a.z.num} className="mo-n mo-f-card">{t >= 1 ? lastText : fmt(at.value, c.fmt)}</text>
      {bands(c.points.map((p) => p.label), a.X, h, (i) => `${c.points[i].label}: ${fmt(c.points[i].value, c.fmt)}`)}
    </g>
  );
}

export function BarsChart({ c, t, w, h }: P<Bars>) {
  const z = sizes(w);
  const n = c.rows.length;
  const labelW = Math.min(w * 0.44, Math.max(...c.rows.map((r) => textW(r.label, z.label))) + 12);
  const numW = Math.max(...c.rows.map((r) => textW(fmt(r.value, c.fmt), z.num, true))) + 10;
  const bw = w - labelW - numW, rh = Math.min(h / n, 64), bh = Math.min(rh * 0.5, 26);
  const max = Math.max(...c.rows.map((r) => r.value));
  const y0 = (h - rh * n) / 2;
  return (
    <g>
      {c.rows.map((r, i) => {
        const g = part(t, i, n), y = y0 + i * rh, on = r.label === c.mark;
        return (
          <g key={r.label} data-tip={`${r.label}: ${fmt(r.value, c.fmt)}`}>
            <rect x={0} y={y} width={w} height={rh} className="mo-hit" />
            <text x={0} y={y + rh / 2 + z.label * 0.35} fontSize={z.label} className="mo-t mo-f-ink">{r.label}</text>
            <rect x={labelW} y={y + (rh - bh) / 2} width={bw} height={bh} className="mo-f-rule" />
            <rect x={labelW} y={y + (rh - bh) / 2} width={(r.value / max) * bw * g} height={bh} className={on ? "mo-f-card" : "mo-f-mark"} />
            <text x={w} y={y + rh / 2 + z.num * 0.35} textAnchor="end" fontSize={z.num} className={`mo-n ${on ? "mo-f-card" : "mo-f-ink"}`} opacity={clamp01(g * 3 - 2)}>{fmt(r.value, c.fmt)}</text>
          </g>
        );
      })}
    </g>
  );
}

export function MultiplesChart({ c, t, w, h }: P<Multiples>) {
  const z = sizes(w);
  const k = c.panels.length, cols = z.small ? Math.min(2, k) : Math.min(4, k), rows = Math.ceil(k / cols);
  const gap = z.small ? 14 : 28, pw = (w - gap * (cols - 1)) / cols, ph = (h - gap * (rows - 1)) / rows;
  const all = c.panels.flatMap((p) => p.values).filter((v): v is number => v !== null);
  const lo = c.zero === false ? Math.min(...all) : Math.min(0, ...all), hi = Math.max(...all);
  const n = c.x.length, top = z.label + z.num + 12, bottom = z.label + 8;
  return (
    <g>
      {c.panels.map((p, pi) => {
        const ox = (pi % cols) * (pw + gap), oy = Math.floor(pi / cols) * (ph + gap);
        const X = (i: number) => ox + (i / (n - 1)) * pw;
        const Y = (v: number) => oy + top + (ph - top - bottom) * (1 - (v - lo) / (hi - lo || 1));
        const on = p.name === c.mark;
        const held = p.values.map((v, i) => (v === null ? null : ([X(i), Y(v), v] as const))).filter((q): q is readonly [number, number, number] => q !== null);
        const reach = ox + pw * clamp01(t);
        const done = held.filter((q) => q[0] <= reach + 0.01);
        const first = held[0], last = held[held.length - 1];
        return (
          <g key={p.name}>
            <text x={ox} y={oy + z.label} fontSize={z.label} className={`mo-t ${on ? "mo-f-card" : "mo-f-ink"}`} fontWeight={on ? 600 : 400}>{p.name}</text>
            <line x1={ox} x2={ox + pw} y1={Y(lo)} y2={Y(lo)} className="mo-s-rule" strokeWidth={1} />
            {lo < 100 && hi > 100 && c.fmt.suffix === "%" ? <line x1={ox} x2={ox + pw} y1={Y(100)} y2={Y(100)} className="mo-s-rule" strokeWidth={1} strokeDasharray="3 3" /> : null}
            <polyline points={done.map((q) => `${q[0]},${q[1]}`).join(" ")} fill="none" className={on ? "mo-s-card" : "mo-s-cap"} strokeWidth={on ? 2.5 : 1.75} strokeLinejoin="round" />
            {first ? <text x={first[0]} y={first[1] - 9} fontSize={z.label} className="mo-n mo-f-ink mo-halo">{fmt(first[2], c.fmt)}</text> : null}
            {last ? <text x={last[0]} y={last[1] - 9} textAnchor="end" fontSize={z.label} className={`mo-n mo-halo ${on ? "mo-f-card" : "mo-f-ink"}`} opacity={clamp01(t * 8 - 7)}>{fmt(last[2], c.fmt)}</text> : null}
            <text x={ox} y={oy + ph - 1} fontSize={z.label} className="mo-t mo-f-cap">{c.x[0]}</text>
            <text x={ox + pw} y={oy + ph - 1} textAnchor="end" fontSize={z.label} className="mo-t mo-f-cap">{c.x[n - 1]}</text>
            {c.x.map((s, i) => (p.values[i] === null ? null : <rect key={s} x={X(i) - pw / (n - 1) / 2} y={oy} width={pw / (n - 1)} height={ph} className="mo-hit" data-tip={`${p.name}, ${s}: ${fmt(p.values[i] as number, c.fmt)}`} />))}
          </g>
        );
      })}
    </g>
  );
}

export function RibbonChart({ c, t, w, h }: P<Ribbon>) {
  const z0 = sizes(w);
  const n = c.x.length;
  const right = Math.max(textW(c.upper.name, z0.label), textW(c.lower.name, z0.label)) + 12;
  const a = axes(w, h, 0, Math.max(...c.upper.values, ...c.lower.values), c.x, c.fmt, right);
  const hd = head(n, t);
  const at = (vals: number[]) => {
    const j = Math.min(n - 1, hd.i + 1);
    return [a.X(hd.i) + (a.X(j) - a.X(hd.i)) * hd.k, a.Y(vals[hd.i]) + (a.Y(vals[j]) - a.Y(vals[hd.i])) * hd.k] as const;
  };
  const up = [...c.upper.values.slice(0, hd.i + 1).map((v, i) => [a.X(i), a.Y(v)] as const), at(c.upper.values)];
  const lowPts = [...c.lower.values.slice(0, hd.i + 1).map((v, i) => [a.X(i), a.Y(v)] as const), at(c.lower.values)];
  const str = (ps: (readonly [number, number])[]) => ps.map((p) => p.join(",")).join(" ");
  const gapAt = (i: number) => c.upper.values[i] - c.lower.values[i];
  const uy = up[up.length - 1][1], ly = lowPts[lowPts.length - 1][1], ex = up[up.length - 1][0];
  const apart = Math.abs(uy - ly) < z0.label + 2 ? (z0.label + 2 - Math.abs(uy - ly)) / 2 : 0;
  return (
    <g>
      {a.node}
      <polygon points={`${str(up)} ${str([...lowPts].reverse())}`} className="mo-f-card" />
      <polyline points={str(up)} fill="none" className="mo-s-ink" strokeWidth={1.75} strokeLinejoin="round" />
      <polyline points={str(lowPts)} fill="none" className="mo-s-cap" strokeWidth={1.75} strokeLinejoin="round" />
      <text x={ex + 8} y={Math.min(uy, ly) - apart + z0.label * 0.35} fontSize={z0.label} className="mo-t mo-f-ink">{uy <= ly ? c.upper.name : c.lower.name}</text>
      <text x={ex + 8} y={Math.max(uy, ly) + apart + z0.label * 0.35} fontSize={z0.label} className="mo-t mo-f-cap">{uy <= ly ? c.lower.name : c.upper.name}</text>
      <text x={a.left + 6} y={a.top - 2} fontSize={z0.num} className="mo-n mo-f-card">{`${c.gap} ${c.x[hd.passed]}: ${fmt(gapAt(hd.passed), c.fmt)}`}</text>
      {bands(c.x, a.X, h, (i) => `${c.x[i]}: ${c.upper.name} ${fmt(c.upper.values[i], c.fmt)}; ${c.lower.name} ${fmt(c.lower.values[i], c.fmt)}; ${c.gap} ${fmt(gapAt(i), c.fmt)}`)}
    </g>
  );
}

/** Labels down one side, moved apart where two would meet, each kept as near its own height as the others allow. */
function spread(ys: number[], gap: number, lo: number, hi: number): number[] {
  const order = ys.map((y, i) => [y, i] as const).sort((p, q) => p[0] - q[0]);
  const out = new Array<number>(ys.length);
  let prev = lo - gap;
  for (const [y, i] of order) { const v = Math.max(y, prev + gap); out[i] = v; prev = v; }
  // the lowest label past the foot: move it up to the foot, and each above it only as far as it must
  let next = hi + gap;
  for (const [, i] of [...order].reverse()) { const v = Math.min(out[i], next - gap); out[i] = v; next = v; }
  return out;
}

export function SlopeChart({ c, t, w, h }: P<Slope>) {
  const z = sizes(w);
  const nameW = Math.max(...c.rows.map((r) => textW(r.label, z.label))) + 8;
  const numW = Math.max(...c.rows.flatMap((r) => [textW(fmt(r.a, c.fmt), z.label, true), textW(fmt(r.b, c.fmt), z.label, true)])) + 8;
  const left = nameW + numW, right = numW + (z.small ? 0 : nameW);
  const top = z.label + 12, bottom = 8;
  const all = c.rows.flatMap((r) => [r.a, r.b]), lo = Math.min(0, ...all), hi = Math.max(...all);
  const Y = (v: number) => top + (h - top - bottom) * (1 - (v - lo) / (hi - lo || 1));
  const xl = left, xr = w - right, g = clamp01(t);
  const ya = spread(c.rows.map((r) => Y(r.a)), z.label + 3, top, h - bottom);
  const yb = spread(c.rows.map((r) => Y(r.b)), z.label + 3, top, h - bottom);
  return (
    <g>
      <text x={xl} y={z.label} textAnchor="middle" fontSize={z.label} className="mo-t mo-f-cap">{c.left}</text>
      <text x={xr} y={z.label} textAnchor="middle" fontSize={z.label} className="mo-t mo-f-cap">{c.right}</text>
      <line x1={xl} x2={xl} y1={top} y2={h - bottom} className="mo-s-rule" strokeWidth={1} />
      <line x1={xr} x2={xr} y1={top} y2={h - bottom} className="mo-s-rule" strokeWidth={1} />
      {c.rows.map((r, i) => {
        const on = r.label === c.mark, cls = on ? "mo-f-card" : "mo-f-ink";
        return (
          <g key={r.label} data-tip={`${r.label}: ${c.left} ${fmt(r.a, c.fmt)}; ${c.right} ${fmt(r.b, c.fmt)}`}>
            <line x1={xl} y1={Y(r.a)} x2={xl + (xr - xl) * g} y2={Y(r.a) + (Y(r.b) - Y(r.a)) * g} className={on ? "mo-s-card" : "mo-s-cap"} strokeWidth={on ? 3 : 1.5} />
            <line x1={xl} y1={Y(r.a)} x2={xr} y2={Y(r.b)} className="mo-hit-line" strokeWidth={14} />
            <circle cx={xl} cy={Y(r.a)} r={on ? 4 : 3} className={on ? "mo-f-card" : "mo-f-cap"} />
            <text x={xl - 8} y={ya[i] + z.label * 0.35} textAnchor="end" fontSize={z.label} className={`mo-n ${cls}`}>{fmt(r.a, c.fmt)}</text>
            <text x={xl - 8 - numW} y={ya[i] + z.label * 0.35} textAnchor="end" fontSize={z.label} className={`mo-t ${cls}`} fontWeight={on ? 600 : 400}>{r.label}</text>
            <g opacity={clamp01(t * 8 - 7)}>
              <circle cx={xr} cy={Y(r.b)} r={on ? 4 : 3} className={on ? "mo-f-card" : "mo-f-cap"} />
              <text x={xr + 8} y={yb[i] + z.label * 0.35} fontSize={z.label} className={`mo-n ${cls}`}>{fmt(r.b, c.fmt)}</text>
              {z.small ? null : <text x={xr + 8 + numW} y={yb[i] + z.label * 0.35} fontSize={z.label} className={`mo-t ${cls}`} fontWeight={on ? 600 : 400}>{r.label}</text>}
            </g>
          </g>
        );
      })}
    </g>
  );
}

export function StairsChart({ c, t, w, h }: P<Stairs>) {
  const z = sizes(w);
  const n = c.points.length;
  const top = z.num + 12, bottom = z.label + 10, H = h - top - bottom;
  const max = Math.max(...c.points.map((p) => p.value)), base = c.points[0].value;
  const slot = w / n, bw = slot + 0.5;
  const shown = every(n, slot, Math.max(...c.points.map((p) => textW(p.label, z.label))));
  const baseY = top + H - (base / max) * H;
  return (
    <g>
      {c.points.map((p, i) => {
        const g = part(t, i, n);
        const added = Math.max(0, p.value - base), below = Math.min(p.value, base);
        const yb = top + H - (below / max) * H, ah = (added / max) * H * g;
        return (
          <g key={p.label} data-tip={`${p.label}: ${fmt(p.value, c.fmt)}`}>
            <rect x={i * slot} y={0} width={slot} height={h} className="mo-hit" />
            <rect x={i * slot} y={yb} width={bw} height={(below / max) * H} className="mo-f-mark" opacity={0.35 + 0.65 * clamp01(g * 2)} />
            <rect x={i * slot} y={yb - ah} width={bw} height={ah} className="mo-f-card" />
            {shown(i) ? <text x={i * slot + slot / 2} y={h - 3} textAnchor="middle" fontSize={z.label} className="mo-t mo-f-cap">{p.label}</text> : null}
          </g>
        );
      })}
      <line x1={0} x2={w} y1={top + H} y2={top + H} className="mo-s-ink" strokeWidth={1} />
      {/* a series that rises from its base keeps the label inside the base band; one that falls from it (the base its
          highest step) has no band past the first step, so the label stands above the first step, as the last one does */}
      {c.points.some((p) => p.value < base)
        ? <text x={4} y={baseY - 7} fontSize={z.num} className="mo-n mo-f-cap">{`${c.base}: ${fmt(base, c.fmt)}`}</text>
        : <text x={8} y={baseY + z.num + 6} fontSize={z.num} className="mo-n mo-f-fog">{`${c.base}: ${fmt(base, c.fmt)}`}</text>}
      <text x={w - 4} y={top + H - (c.points[n - 1].value / max) * H - 7} textAnchor="end" fontSize={z.num} className="mo-n mo-f-card" opacity={clamp01(t * 8 - 7)}>{`${c.points[n - 1].label}: ${fmt(c.points[n - 1].value, c.fmt)}`}</text>
    </g>
  );
}
