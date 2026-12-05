// Energy Research Warehouse (ERW) site, session 12600 (chain 810): the motion frame's chart parts that fill a plane or
// stand on a zero line: proportional blocks, a heat map, a stacked share over time, a hundred squares, bars either
// side of zero, and dots on a scale. As charts-a.tsx: each a function of the finding's own figures, the frame's size
// and t; a mark's figure is in its data-tip; colours are the frame's classes (app/research/motion.css).
import type { Blocks, Diverging, Dots, Grid100, Heat, Stack } from "./types";
import type { P } from "./charts-a";
import { clamp01, fmt, part, sizes, squarify, textW } from "./draw";

export function BlocksChart({ c, t, w, h }: P<Blocks>) {
  const z = sizes(w);
  const rows = [...c.rows].sort((a, b) => b.value - a.value);
  const cells = squarify(rows.map((r) => r.value), 0, 0, w, h);
  return (
    <g>
      {cells.map((cell) => {
        const r = rows[cell.i], g = part(t, cell.i, rows.length), on = r.label === c.mark;
        const bw = Math.max(0, cell.w - 3), bh = Math.max(0, cell.h - 3);
        const val = fmt(r.value, c.fmt);
        const longest = Math.max(...r.label.split(" ").map((s) => s.length));
        const fs = Math.max(12, Math.min(bw * bh > 40000 ? z.num + 6 : z.label, (bw - 16) / (0.56 * Math.max(longest, val.length * 1.1))));
        const lines = r.label.split(" ").reduce<string[]>((acc, word) => {
          const last = acc[acc.length - 1];
          if (last !== undefined && textW(`${last} ${word}`, fs) <= bw - 16) acc[acc.length - 1] = `${last} ${word}`; else acc.push(word);
          return acc;
        }, []);
        const fits = bh >= fs * (lines.length + 1) * 1.2 + 10 && bw >= textW(val, fs, true) + 14;
        const one = !fits && bh >= fs * 1.3 && bw >= textW(`${r.label} ${val}`, fs) + 20;
        const ink = on ? "mo-f-fog" : "mo-f-ink";
        return (
          <g key={r.label} data-tip={`${r.label}: ${val}`} opacity={g} transform={`translate(${cell.x + 1.5 + (1 - g) * 6} ${cell.y + 1.5 + (1 - g) * 6})`}>
            <rect width={bw} height={bh} className={on ? "mo-f-card" : "mo-f-rule"} />
            {fits ? (
              <>
                {lines.map((s, i) => <text key={i} x={10} y={8 + fs * (1 + i * 1.15)} fontSize={fs} className={`mo-t ${ink}`} fontWeight={on ? 600 : 400}>{s}</text>)}
                <text x={10} y={12 + fs * (1 + lines.length * 1.15)} fontSize={fs} className={`mo-n ${ink}`}>{val}</text>
              </>
            ) : one ? (
              <text x={8} y={bh / 2 + fs * 0.35} fontSize={fs} className={`mo-t ${ink}`}>{r.label} <tspan className="mo-n">{val}</tspan></text>
            ) : null}
          </g>
        );
      })}
    </g>
  );
}

export function HeatChart({ c, t, w, h, uid }: P<Heat>) {
  const z = sizes(w);
  const left = Math.max(...c.rows.map((s) => textW(s, z.label))) + 10;
  const top = z.label + 16, bottom = z.label + 10;
  const pw = w - left, ph = h - top - bottom;
  const cw = pw / c.cols.length, ch = ph / c.rows.length;
  const tone = (v: number) => clamp01((v - c.low) / (c.high - c.low || 1));
  const ramp = [0, 0.25, 0.5, 0.75, 1];
  const sw = z.small ? 14 : 22, rampW = sw * ramp.length;
  const hiText = fmt(c.high, c.fmt), loText = fmt(c.low, c.fmt);
  const rampX = w - textW(hiText, z.label, true) - 8 - rampW;
  return (
    <g>
      <defs>
        <clipPath id={`${uid}-heat`}><rect x={left} y={top} width={pw * clamp01(t)} height={ph} /></clipPath>
      </defs>
      <text x={rampX - 8} y={z.label} textAnchor="end" fontSize={z.label} className="mo-n mo-f-cap">{loText}</text>
      {ramp.map((a, i) => <rect key={a} x={rampX + i * sw} y={2} width={sw} height={z.label} className="mo-f-card" fillOpacity={0.06 + 0.94 * a} />)}
      <text x={rampX + rampW + 8} y={z.label} fontSize={z.label} className="mo-n mo-f-cap">{hiText}</text>
      {c.rows.map((s, r) => <text key={s} x={left - 8} y={top + r * ch + ch / 2 + z.label * 0.35} textAnchor="end" fontSize={z.label} className="mo-t mo-f-cap">{s}</text>)}
      <g clipPath={`url(#${uid}-heat)`}>
        {c.values.map((row, r) => row.map((v, k) => (v === null ? null : (
          <rect key={`${r}-${k}`} x={left + k * cw} y={top + r * ch} width={cw + 0.4} height={ch - 1} className="mo-f-card" fillOpacity={0.06 + 0.94 * tone(v)} data-tip={`${c.rows[r]}, ${c.cols[k]}: ${fmt(v, c.fmt)}`} />
        ))))}
      </g>
      {c.ticks.map((k) => <text key={k.label} x={left + (k.at + 0.5) * cw} y={h - 3} textAnchor="middle" fontSize={z.label} className="mo-t mo-f-cap">{k.label}</text>)}
    </g>
  );
}

export function StackChart({ c, t, w, h, uid }: P<Stack>) {
  const z = sizes(w);
  const n = c.x.length, k = c.series.length;
  const totals = c.x.map((_, i) => c.series.reduce((a, s) => a + s.values[i], 0));
  const share = (s: number, i: number) => (100 * c.series[s].values[i]) / (totals[i] || 1);
  const last = c.series.map((_, s) => share(s, n - 1));
  const right = Math.max(...c.series.map((s, i) => textW(`${s.name} ${fmt(last[i], c.fmt)}`, z.label))) + 14;
  const top = 6, bottom = z.label + 10, pw = w - right, ph = h - top - bottom;
  const X = (i: number) => (i / (n - 1)) * pw;
  const Y = (v: number) => top + ph * (1 - v / 100);
  // each series' band: from the sum of those under it to that sum plus its own share
  const under = c.x.map(() => 0);
  const bandsOf = c.series.map((_, s) => {
    const lo = [...under];
    c.x.forEach((__, i) => { under[i] += share(s, i); });
    return { lo, hi: [...under] };
  });
  const greys = [0.95, 0.7, 0.5, 0.36, 0.26, 0.18, 0.12];
  let gi = 0;
  const mids = bandsOf.map((b) => Y((b.lo[n - 1] + b.hi[n - 1]) / 2));
  // labels at the right, kept apart, in the order of the bands from the foot up
  const ys = [...mids];
  for (let s = 1; s < k; s++) ys[s] = Math.min(ys[s], ys[s - 1] - (z.label + 2));
  const shownX = Math.max(1, Math.ceil((textW(c.x[0], z.label) * 1.5 + 10) / (pw / (n - 1))));
  return (
    <g>
      <defs>
        <clipPath id={`${uid}-stack`}><rect x={0} y={0} width={pw * clamp01(t)} height={h} /></clipPath>
      </defs>
      <g clipPath={`url(#${uid}-stack)`}>
        {bandsOf.map((b, s) => {
          const on = c.series[s].name === c.mark;
          const pts = `${b.hi.map((v, i) => `${X(i)},${Y(v)}`).join(" ")} ${[...b.lo].map((v, i) => `${X(i)},${Y(v)}`).reverse().join(" ")}`;
          return <polygon key={c.series[s].name} points={pts} className={`${on ? "mo-f-card" : "mo-f-mark"} mo-s-fog`} strokeWidth={1} fillOpacity={on ? 1 : greys[gi++ % greys.length]} />;
        })}
      </g>
      <line x1={0} x2={pw} y1={Y(0)} y2={Y(0)} className="mo-s-ink" strokeWidth={1} />
      <g opacity={clamp01(t * 8 - 7)}>
        {c.series.map((s, i) => (
          <text key={s.name} x={pw + 8} y={ys[i] + z.label * 0.35} fontSize={z.label} className={`mo-t ${s.name === c.mark ? "mo-f-card" : "mo-f-ink"}`} fontWeight={s.name === c.mark ? 600 : 400}>
            {s.name} <tspan className="mo-n">{fmt(last[i], c.fmt)}</tspan>
          </text>
        ))}
      </g>
      {c.x.map((s, i) => ((n - 1 - i) % shownX === 0 ? <text key={s} x={X(i)} y={h - 3} textAnchor={i === n - 1 ? "end" : i === 0 ? "start" : "middle"} fontSize={z.label} className="mo-t mo-f-cap">{s}</text> : null))}
      {c.x.map((s, i) => (
        <rect key={s} x={X(i) - pw / (n - 1) / 2} y={0} width={pw / (n - 1)} height={h} className="mo-hit"
          data-tip={`${s}: ${c.series.map((q, j) => `${q.name} ${fmt(share(j, i), c.fmt)}`).join("; ")}`} />
      ))}
    </g>
  );
}

export function Grid100Chart({ c, t, w, h }: P<Grid100>) {
  const z = sizes(w);
  const n = c.steps.length;
  const side = z.small ? Math.min(w, h - z.big - z.label * 2 - 28) : Math.min(h, w * 0.5);
  const cell = side / 10, gx = 0, gy = z.small ? 0 : (h - side) / 2;
  const at = Math.min(n - 1, Math.floor(clamp01(t) * (n - 1) + 1e-9));
  const first = Math.round(c.steps[0].value), now = Math.round(c.steps[at].value);
  const tx = z.small ? 0 : side + 40, ty = z.small ? side + z.big + 14 : h / 2;
  return (
    <g data-tip={`${c.steps[n - 1].label}: ${fmt(c.steps[n - 1].value, c.fmt)}; ${c.steps[0].label}: ${fmt(c.steps[0].value, c.fmt)}`}>
      <rect x={0} y={0} width={w} height={h} className="mo-hit" />
      {Array.from({ length: 100 }, (_, i) => {
        const col = i % 10, row = 9 - Math.floor(i / 10);   // filled from the foot up, left to right
        const lit = i < now, was = i < first;
        return <rect key={i} x={gx + col * cell + 1.5} y={gy + row * cell + 1.5} width={cell - 3} height={cell - 3} className={lit ? "mo-f-card" : "mo-f-rule"} fillOpacity={lit && !was ? 1 : lit ? 0.55 : 1} />;
      })}
      {/* the one figure the grid is drawn for: the site sets chart text to 12 px (app/tokens.css, .brand-a svg[role="img"]
          text), which made it read as a label; an inline 20 px, on the brand's scale, wins over that rule for this one */}
      <text x={tx} y={ty} fontSize={z.big * 1.6} style={{ fontSize: 20 }} className="mo-n mo-f-card">{fmt(c.steps[at].value, c.fmt)}</text>
      <text x={tx} y={ty + z.label * 1.9} fontSize={z.num} className="mo-t mo-f-ink">{`${c.steps[at].label}, ${c.of}`}</text>
      <text x={tx} y={ty + z.label * 1.9 + z.num * 1.6} fontSize={z.label} className="mo-t mo-f-cap">{`${c.steps[0].label}: `}<tspan className="mo-n">{fmt(c.steps[0].value, c.fmt)}</tspan>{" (the lighter squares)"}</text>
    </g>
  );
}

export function DivergingChart({ c, t, w, h }: P<Diverging>) {
  const z = sizes(w);
  const n = c.rows.length;
  const labelW = Math.min(w * 0.4, Math.max(...c.rows.map((r) => textW(r.label, z.label))) + 12);
  const numW = Math.max(...c.rows.map((r) => textW(fmt(r.value, c.fmt), z.label, true))) + 8;
  const top = z.label + 10;
  const lo = Math.min(0, ...c.rows.map((r) => r.value)), hi = Math.max(0, ...c.rows.map((r) => r.value));
  const px = labelW + (lo < 0 ? numW : 0), pw = w - px - (hi > 0 ? numW : 0);
  const X = (v: number) => px + ((v - lo) / (hi - lo || 1)) * pw;
  const rh = Math.min((h - top) / n, 44), bh = Math.min(rh * 0.56, 22);
  return (
    <g>
      {lo < 0 ? <text x={X(0) - 8} y={z.label} textAnchor="end" fontSize={z.label} className="mo-t mo-f-cap">{c.left}</text> : null}
      {hi > 0 ? <text x={X(0) + 8} y={z.label} fontSize={z.label} className="mo-t mo-f-cap">{c.right}</text> : null}
      {c.rows.map((r, i) => {
        const g = part(t, i, n), y = top + i * rh, x0 = X(0), x1 = X(r.value * g), neg = r.value < 0;
        return (
          <g key={r.label} data-tip={`${r.label}: ${fmt(r.value, c.fmt)}`}>
            <rect x={0} y={y} width={w} height={rh} className="mo-hit" />
            <text x={0} y={y + rh / 2 + z.label * 0.35} fontSize={z.label} className="mo-t mo-f-ink">{r.label}</text>
            <rect x={Math.min(x0, x1)} y={y + (rh - bh) / 2} width={Math.abs(x1 - x0)} height={bh} className={neg ? "mo-f-card" : "mo-f-mark"} />
            <text x={neg ? x1 - 6 : x1 + 6} y={y + rh / 2 + z.label * 0.35} textAnchor={neg ? "end" : "start"} fontSize={z.label} className={`mo-n ${neg ? "mo-f-card" : "mo-f-ink"}`} opacity={clamp01(g * 3 - 2)}>{fmt(r.value, c.fmt)}</text>
          </g>
        );
      })}
      <line x1={X(0)} x2={X(0)} y1={top} y2={top + rh * n} className="mo-s-ink" strokeWidth={1} />
    </g>
  );
}

export function DotsChart({ c, t, w, h }: P<Dots>) {
  const z = sizes(w);
  const n = c.rows.length;
  const labelW = Math.min(w * 0.5, Math.max(...c.rows.map((r) => textW(r.label, z.label))) + 12);
  const numW = Math.max(...c.rows.map((r) => textW(fmt(r.value, c.fmt), z.num, true))) + 14;
  const lo = c.from ?? 0, hi = Math.max(...c.rows.map((r) => r.value));
  const pw = w - labelW - numW;
  const X = (v: number) => labelW + ((v - lo) / (hi - lo || 1)) * pw;
  const rh = Math.min(h / n, 48), y0 = (h - rh * n) / 2;
  return (
    <g>
      {c.rows.map((r, i) => {
        const g = part(t, i, n), y = y0 + i * rh + rh / 2, on = r.label === c.mark, x = X(lo + (r.value - lo) * g);
        return (
          <g key={`${r.label}-${i}`} data-tip={`${r.label}${r.note ? ` (${r.note})` : ""}: ${fmt(r.value, c.fmt)}`}>
            <rect x={0} y={y - rh / 2} width={w} height={rh} className="mo-hit" />
            <text x={0} y={y + z.label * 0.35} fontSize={z.label} className={`mo-t ${on ? "mo-f-card" : "mo-f-ink"}`} fontWeight={on ? 600 : 400}>{r.label}</text>
            <line x1={labelW} x2={labelW + pw} y1={y} y2={y} className="mo-s-rule" strokeWidth={1} />
            <line x1={labelW} x2={x} y1={y} y2={y} className={on ? "mo-s-card" : "mo-s-cap"} strokeWidth={on ? 2.5 : 1.5} />
            <circle cx={x} cy={y} r={z.small ? 5 : 6.5} className={on ? "mo-f-card" : "mo-f-ink"} />
            <text x={x + 12} y={y + z.num * 0.35} fontSize={z.num} className={`mo-n ${on ? "mo-f-card" : "mo-f-ink"}`} opacity={clamp01(g * 3 - 2)}>{fmt(r.value, c.fmt)}</text>
          </g>
        );
      })}
    </g>
  );
}
