// Energy Research Warehouse (ERW), chain 835 (10 December 2026): the posts of 10 December, six chart types in the frame
// of src/Post.tsx (header "ERW Research" at 72, 64; the serif title at 126; the rule at H - 196 with the source under
// it), with Samuel's rules of December: 10 seconds; motion from the first frame; header and title on screen from frame 0;
// no subtitle; the legend row at the bottom, the unit in grey first, spaced evenly between the x axis and the rule;
// the chart starts right under the title; very few labels; the source fades in at the end.
// Every printed figure is a display string written by docs/research/motion/posts/2026-12-10/scripts/build_specs.py
// from the data files; marks are drawn from the unrounded values, on scales that start at zero.
// New file: nothing in Post.tsx, Root.tsx or any other existing file changes. Entry: src/posts1210-index.ts.
import React from "react";
import "@fontsource/source-serif-4/600.css";
import "@fontsource/ibm-plex-sans/400.css";
import "@fontsource/ibm-plex-mono/500.css";
import { AbsoluteFill, continueRender, delayRender, Easing, interpolate, interpolateColors, useCurrentFrame } from "remotion";

const SERIF = '"Source Serif 4"';
const SANS = '"IBM Plex Sans"';
const MONO = '"IBM Plex Mono"';
const P = { fog: "#F7F3EA", rule: "#E3DED1", captions: "#6B675F", ink: "#2E2D29", cardinal: "#8C1515", mark: "#9A958B", fill: "#E3DED1", pale: "#EFE9DC" };
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const E = Easing.out(Easing.cubic);
const EIO = Easing.inOut(Easing.cubic);
const ramp = (f: number, a: number, b: number, easing = E) => interpolate(f, [a, b], [0, 1], { ...cl, easing });
const HALO = `0 0 3px ${P.fog}, 0 0 3px ${P.fog}, 0 0 6px ${P.fog}, 0 0 6px ${P.fog}`;
const L = 72, R = 1008, W = 936;
// timing at 30 fps, 300 frames: marks move from frame 0 (they start a little before it, so the first frame already shows
// the chart taking shape); the structure is complete by frame 30; labels by frame 200; the source fades in at 228 to 242.
const SRC0 = 228;

if (typeof document !== "undefined") {
  const h = delayRender("posts1210 fonts");
  Promise.all(['600 64px "Source Serif 4"', '400 24px "IBM Plex Sans"', '500 24px "IBM Plex Mono"'].map((x) => document.fonts.load(x))).then(() => continueRender(h));
}

export type LegendItem = { label: string; kind: "box" | "dot" | "ring" | "line" | "dash" | "scale"; tone: "cardinal" | "mark" | "fill" | "ink" };
export type Base10 = {
  id: string; type: string; width: number; height: number; frames: number; title: string; titleLines: number; source: string;
  unit: string; legend: LegendItem[]; post?: string; option?: string;
  safeTop?: number; safeBottom?: number;                    // Instagram Reels: the layout kept clear of the app's own buttons
};

// the layout every chart shares: the chart's top right under the title, the x axis, the legend and the rule
export const layout = (s: Base10) => {
  const off = s.safeTop ?? 0, H = s.height, ruleY = H - 196 - (s.safeBottom ?? 0);
  const titleTop = 126 + off, chartTop = titleTop + s.titleLines * 68.2 + 34;
  const gap = 32, legendH = 30, labelH = 46;                // x-axis labels, then gap, legend, gap, rule
  const axisY = ruleY - gap - legendH - gap - labelH;
  const legendY = axisY + labelH + gap;
  return { off, H, ruleY, titleTop, chartTop, axisY, legendY, legendH };
};

const tone = (t: LegendItem["tone"]) => (t === "cardinal" ? P.cardinal : t === "mark" ? P.mark : t === "fill" ? P.fill : P.ink);
const Key: React.FC<{ it: LegendItem }> = ({ it }) => {
  const c = tone(it.tone);
  if (it.kind === "scale") {
    // a shading scale: "low|high", the bar from the palest to the darkest shade the chart uses
    const [lo, hi] = it.label.split("|");
    return (
      <span style={{ display: "flex", alignItems: "center", gap: 10, whiteSpace: "nowrap" }}>
        <span style={num(21, P.ink)}>{lo}</span>
        <span style={{ width: 150, height: 20, background: `linear-gradient(90deg, ${P.pale}, #5E5A52)`, display: "inline-block" }} />
        <span style={num(21, P.ink)}>{hi}</span>
      </span>
    );
  }
  const sw = it.kind === "box" ? <span style={{ width: 22, height: 22, background: c, display: "inline-block" }} />
    : it.kind === "dot" ? <span style={{ width: 20, height: 20, borderRadius: 10, background: c, display: "inline-block" }} />
    : it.kind === "ring" ? <span style={{ width: 20, height: 20, borderRadius: 10, border: `4px solid ${c}`, boxSizing: "border-box", display: "inline-block" }} />
    : it.kind === "line" ? <span style={{ width: 34, height: 5, background: c, display: "inline-block", borderRadius: 2 }} />
    : <span style={{ width: 34, height: 0, borderTop: `3px dashed ${c}`, display: "inline-block" }} />;
  return <span style={{ display: "flex", alignItems: "center", gap: 10, whiteSpace: "nowrap" }}>{sw}{it.label}</span>;
};

// The frame of Post.tsx with the header and title shown from frame 0, the legend row, and the source at the end.
export const Shell10: React.FC<{ spec: Base10; children: React.ReactNode }> = ({ spec, children }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const src = interpolate(f, [SRC0, SRC0 + 14], [0, 1], { ...cl, easing: E });
  return (
    <AbsoluteFill style={{ backgroundColor: P.fog, fontFamily: SANS, color: P.ink }}>
      <div style={{ position: "absolute", left: L, top: 64 + g.off, display: "flex", alignItems: "baseline", gap: 10, lineHeight: 1 }}>
        <span style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 34, color: P.cardinal }}>ERW</span>
        {/* lifted 2.5 px: the lowercase pulls the word's visual center below the capitals of ERW (as in Post.tsx) */}
        <span style={{ fontFamily: SANS, fontWeight: 400, fontSize: 32.5, color: P.ink, position: "relative", top: -2.5 }}>Research</span>
      </div>
      <div data-check="title" style={{ position: "absolute", left: L, right: L, top: g.titleTop, fontFamily: SERIF, fontWeight: 600, fontSize: 62, lineHeight: 1.1 }}>{spec.title}</div>
      {children}
      <div data-check="legend" style={{ position: "absolute", left: L, right: L, top: g.legendY, height: g.legendH, display: "flex", alignItems: "center", gap: 34, fontSize: 23, color: P.ink }}>
        <span style={{ color: P.captions, whiteSpace: "nowrap" }}>{spec.unit}</span>
        {spec.legend.map((it) => <Key key={it.label} it={it} />)}
      </div>
      <div style={{ position: "absolute", left: L, right: L, top: g.ruleY, height: 2, background: P.rule, opacity: src }} />
      <div data-check="source" style={{ position: "absolute", left: L, right: L, top: g.ruleY + 30, fontSize: 21, lineHeight: 1.42, color: P.captions, opacity: src, transform: `translateY(${(1 - src) * 12}px)` }}>{spec.source}</div>
    </AbsoluteFill>
  );
};

const Txt: React.FC<{ x: number; y: number; anchor?: "left" | "right" | "center"; v?: "top" | "middle" | "bottom"; style?: React.CSSProperties; children: React.ReactNode; o?: number }> = ({ x, y, anchor = "left", v = "top", style, children, o = 1 }) => {
  const tx = anchor === "left" ? "0" : anchor === "right" ? "-100%" : "-50%";
  const ty = v === "top" ? "0" : v === "bottom" ? "-100%" : "-50%";
  return <div style={{ position: "absolute", left: x, top: y, transform: `translate(${tx}, ${ty})`, whiteSpace: "nowrap", opacity: o, ...style }}>{children}</div>;
};
const num = (size: number, color: string = P.ink): React.CSSProperties => ({ fontFamily: MONO, fontWeight: 500, fontSize: size, color, fontVariantNumeric: "tabular-nums" });
type Tick = { v: number; label: string };

const YAxis: React.FC<{ ticks: Tick[]; Y: (v: number) => number; x0: number; x1: number; o: number }> = ({ ticks, Y, x0, x1, o }) => (
  <>
    <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={1080} height={10}>
      {ticks.map((t) => <line key={t.v} x1={x0} x2={x1} y1={Y(t.v)} y2={Y(t.v)} stroke={t.v === 0 ? P.ink : P.rule} strokeWidth={2} opacity={o} />)}
    </svg>
    {ticks.map((t) => <Txt key={t.v} x={x0 - 14} y={Y(t.v)} anchor="right" v="middle" o={o} style={num(19, P.captions)}>{t.label}</Txt>)}
  </>
);

// ---- 1. slope: two series across a few periods, from zero; first and last values labelled ---------------------------------
type SlopeSpec = Base10 & {
  periods: string[]; yMax: number; yTicks: Tick[];
  series: { name: string; tone: "cardinal" | "mark"; values: number[]; first: string; last: string; change: string }[];
};
export const Slope: React.FC<{ spec: SlopeSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const x0 = L + 70, x1 = R - 210, n = spec.periods.length;
  const X = (i: number) => x0 + 40 + (i / (n - 1)) * (x1 - x0 - 80);
  const top = g.chartTop + 16;
  const Y = (v: number) => g.axisY - (v / spec.yMax) * (g.axisY - top);
  const prog = ramp(f, -8, 34, EIO);                         // the lines draw left to right in the first second
  const head = X(0) + (X(n - 1) - X(0)) * prog;
  const [a, b] = spec.series;
  const lastGap = Math.abs(Y(a.values[n - 1]) - Y(b.values[n - 1]));
  return (
    <Shell10 spec={spec}>
      <YAxis ticks={spec.yTicks} Y={Y} x0={x0} x1={x1 + 190} o={1} />
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={1080} height={spec.height}>
        <defs><clipPath id={`c-${spec.id}`}><rect x={0} y={0} width={head + 12} height={spec.height} /></clipPath></defs>
        {[b, a].map((s) => {
          const c = tone(s.tone);
          const d = s.values.map((v, i) => `${i ? "L" : "M"}${X(i)},${Y(v)}`).join(" ");
          return (
            <g key={s.name} clipPath={`url(#c-${spec.id})`}>
              <path d={d} fill="none" stroke={c} strokeWidth={s.tone === "cardinal" ? 7 : 5} strokeLinejoin="round" strokeLinecap="round" />
              {s.values.map((v, i) => <circle key={i} cx={X(i)} cy={Y(v)} r={s.tone === "cardinal" ? 10 : 8} fill={c} stroke={P.fog} strokeWidth={3} />)}
            </g>
          );
        })}
      </svg>
      {spec.periods.map((p, i) => <Txt key={p} x={X(i)} y={g.axisY + 12} anchor="center" style={{ fontSize: 26 }}>{p}</Txt>)}
      {/* first values: the upper series above its dot, the lower one below */}
      <Txt x={X(0) - 18} y={Y(a.values[0]) - 16} anchor="left" v="bottom" o={ramp(f, 30, 44)} style={{ ...num(28, P.cardinal), textShadow: HALO }}>{a.first}</Txt>
      <Txt x={X(0) - 18} y={Y(b.values[0]) + 16} anchor="left" v="top" o={ramp(f, 30, 44)} style={{ ...num(28, P.ink), textShadow: HALO }}>{b.first}</Txt>
      {/* last values and the change, to the right of the last dots */}
      {[a, b].map((s, k) => {
        const yy = Y(s.values[n - 1]) + (lastGap < 70 ? (k === 0 ? -24 : 24) : 0);
        const c = s.tone === "cardinal" ? P.cardinal : P.ink;
        return (
          <Txt key={s.name} x={X(n - 1) + 24} y={yy} anchor="left" v="middle" o={ramp(f, 60 + k * 24, 76 + k * 24)} style={{ display: "flex", alignItems: "baseline", gap: 12 }}>
            <span style={num(34, c)}>{s.last}</span>
            <span style={num(24, s.tone === "cardinal" ? P.cardinal : P.captions)}>{s.change}</span>
          </Txt>
        );
      })}
    </Shell10>
  );
};

// ---- 2. strip: one dot a state on a change axis, two rows, the combined figure as a bar mark ---------------------------
type StripSpec = Base10 & {
  xMin: number; xMax: number; xTicks: Tick[];
  rows: { name: string; tone: "cardinal" | "mark"; combined: number; combinedText: string; dots: { id: string; value: number; label?: string }[] }[];
};
function swarm(vals: number[], X: (v: number) => number, r: number): number[] {
  // deterministic beeswarm: each dot at the smallest vertical offset (0, +1, -1, +2, ...) where it touches no placed dot
  const order = vals.map((v, i) => [v, i] as [number, number]).sort((p, q) => p[0] - q[0]);
  const placed: { x: number; y: number }[] = [];
  const out = new Array(vals.length).fill(0);
  for (const [v, i] of order) {
    const x = X(v);
    for (let k = 0; k < 40; k++) {
      const lvl = k === 0 ? 0 : (k % 2 ? 1 : -1) * Math.ceil(k / 2);
      const y = lvl * (2 * r + 2);
      if (placed.every((p) => (p.x - x) ** 2 + (p.y - y) ** 2 >= (2 * r + 1.5) ** 2)) { placed.push({ x, y }); out[i] = y; break; }
    }
  }
  return out;
}
export const Strip: React.FC<{ spec: StripSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const x0 = L + 230, x1 = R - 30;
  const X = (v: number) => x0 + ((v - spec.xMin) / (spec.xMax - spec.xMin)) * (x1 - x0);
  const n = spec.rows.length, band = (g.axisY - g.chartTop) / n;
  const r = 11;
  return (
    <Shell10 spec={spec}>
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={1080} height={spec.height}>
        {spec.xTicks.map((t) => <line key={t.v} x1={X(t.v)} x2={X(t.v)} y1={g.chartTop} y2={g.axisY} stroke={t.v === 0 ? P.ink : P.rule} strokeWidth={2} />)}
        <line x1={x0} x2={x1} y1={g.axisY} y2={g.axisY} stroke={P.ink} strokeWidth={2} />
      </svg>
      {spec.xTicks.map((t) => <Txt key={t.v} x={X(t.v)} y={g.axisY + 12} anchor="center" style={num(22, P.ink)}>{t.label}</Txt>)}
      {spec.rows.map((row, k) => {
        const cy = g.chartTop + band * (k + 0.5);
        const c = tone(row.tone);
        const offs = swarm(row.dots.map((d) => d.value), X, r);
        const bar = ramp(f, 34 + k * 14, 70 + k * 14);
        return (
          <React.Fragment key={row.name}>
            <Txt x={L} y={cy} anchor="left" v="middle" style={{ fontFamily: row.tone === "cardinal" ? SERIF : SANS, fontWeight: row.tone === "cardinal" ? 600 : 400, fontSize: 30, color: row.tone === "cardinal" ? P.cardinal : P.ink, lineHeight: 1.1, whiteSpace: "normal", width: 200 }}>{row.name}</Txt>
            {row.dots.map((d, i) => {
              // dots arrive from zero to their place in the first second
              const t = ramp(f, -6 + (i % 12) * 1.5, 22 + (i % 12) * 1.5);
              const x = X(0) + (X(d.value) - X(0)) * t;
              return <div key={d.id} style={{ position: "absolute", left: x - r, top: cy + offs[i] * t - r, width: 2 * r, height: 2 * r, borderRadius: r, background: c, opacity: 0.55 + 0.45 * t * (row.tone === "cardinal" ? 1 : 0.6), border: `2px solid ${P.fog}` }} />;
            })}
            {/* the combined figure: a tall bar mark across the row, then its number */}
            <div style={{ position: "absolute", left: X(row.combined) - 3, top: cy - (band * 0.36) * bar, width: 6, height: band * 0.72 * bar, background: row.tone === "cardinal" ? P.cardinal : P.ink, borderRadius: 2 }} />
            <Txt x={X(row.combined)} y={cy - band * 0.36 - 8} anchor="center" v="bottom" o={ramp(f, 62 + k * 14, 78 + k * 14)} style={{ ...num(32, row.tone === "cardinal" ? P.cardinal : P.ink), textShadow: HALO }}>{row.combinedText}</Txt>
            {row.dots.filter((d) => d.label).map((d) => {
              const i = row.dots.indexOf(d);
              return <Txt key={`l${d.id}`} x={X(d.value)} y={cy + offs[i] + r + 8} anchor="center" o={ramp(f, 110, 126)} style={{ fontSize: 20, color: P.captions, textShadow: HALO }}>{d.label}</Txt>;
            })}
          </React.Fragment>
        );
      })}
    </Shell10>
  );
};

// ---- 3. columns by year, from zero; a few values labelled; the last one cardinal --------------------------------------------
type Col10Spec = Base10 & { rows: { label: string; value: number; display?: string; showLabel?: boolean }[]; yMax: number; highlight: number; zeroText?: string };
export const Columns10: React.FC<{ spec: Col10Spec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const top = g.chartTop + 50, span = g.axisY - top;
  const n = spec.rows.length, slot = W / n, cw = slot * 0.66;
  return (
    <Shell10 spec={spec}>
      <div style={{ position: "absolute", left: L, top: g.axisY, width: W, height: 2, background: P.ink }} />
      {spec.rows.map((r, i) => {
        const st = -10 + i * 2.2, gr = ramp(f, st, st + 26);   // all columns rise within the first second, left to right
        const hl = i === spec.highlight;
        const h = (r.value / spec.yMax) * span * gr, cx = L + slot * (i + 0.5);
        const hFull = (r.value / spec.yMax) * span;
        return (
          <React.Fragment key={r.label}>
            <div style={{ position: "absolute", left: cx - cw / 2, top: g.axisY - h, width: cw, height: h, background: hl ? P.cardinal : P.mark }} />
            {r.showLabel && r.display && (
              <Txt x={cx} y={g.axisY - hFull - 10} anchor="center" v="bottom" o={ramp(f, 40 + i * 4, 56 + i * 4)} style={{ ...num(r.value === 0 ? 40 : 27, hl ? P.cardinal : P.ink), textShadow: HALO }}>{r.display}</Txt>
            )}
            {(i % 2 === 0 || hl) && <Txt x={cx} y={g.axisY + 12} anchor="center" style={{ fontSize: 23, color: hl ? P.cardinal : P.ink }}>{r.label}</Txt>}
          </React.Fragment>
        );
      })}
      {spec.zeroText && (() => {
        const cx = L + slot * (spec.highlight + 0.5);
        return <Txt x={cx + cw / 2} y={g.axisY - 116} anchor="right" v="bottom" o={ramp(f, 120, 136)} style={{ fontSize: 24, color: P.cardinal, textAlign: "right", lineHeight: 1.2, textShadow: HALO }}>{spec.zeroText}</Txt>;
      })()}
    </Shell10>
  );
};

// ---- 4. area by year, from zero: the grey area falls, the last segment and point cardinal --------------------------------
type Area10Spec = Base10 & { points: { year: number; value: number; display?: string; showLabel?: boolean; below?: boolean }[]; yMax: number; yTicks: Tick[]; xTicks: number[]; lastText?: string };
export const Area10: React.FC<{ spec: Area10Spec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const x0 = L + 64, x1 = R - 36;
  const top = g.chartTop + 40;
  const ys = spec.points.map((p) => p.year), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const X = (yr: number) => x0 + ((yr - y0) / (y1 - y0)) * (x1 - x0);
  const Y = (v: number) => g.axisY - (v / spec.yMax) * (g.axisY - top);
  const prog = ramp(f, -8, 36, EIO);
  const head = x0 + (x1 - x0) * prog;
  const pts = spec.points;
  const d = pts.map((p, i) => `${i ? "L" : "M"}${X(p.year)},${Y(p.value)}`).join(" ");
  const n = pts.length;
  const lastSeg = `M${X(pts[n - 2].year)},${Y(pts[n - 2].value)} L${X(pts[n - 1].year)},${Y(pts[n - 1].value)}`;
  const last = pts[n - 1];
  return (
    <Shell10 spec={spec}>
      <YAxis ticks={spec.yTicks} Y={Y} x0={x0} x1={x1} o={1} />
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={1080} height={spec.height}>
        <defs><clipPath id={`a-${spec.id}`}><rect x={0} y={0} width={head + 14} height={spec.height} /></clipPath></defs>
        <g clipPath={`url(#a-${spec.id})`}>
          <path d={`${d} L${X(y1)},${Y(0)} L${X(y0)},${Y(0)} Z`} fill={P.fill} />
          <path d={d} fill="none" stroke={P.mark} strokeWidth={5} strokeLinejoin="round" strokeLinecap="round" />
          <path d={lastSeg} fill="none" stroke={P.cardinal} strokeWidth={7} strokeLinecap="round" />
          {pts.filter((p) => p.showLabel || p === last).map((p) => <circle key={p.year} cx={X(p.year)} cy={Y(p.value)} r={p === last ? 12 : 8} fill={p === last ? P.cardinal : P.mark} stroke={P.fog} strokeWidth={p === last ? 4 : 2} />)}
        </g>
      </svg>
      {spec.xTicks.map((yr) => <Txt key={yr} x={X(yr)} y={g.axisY + 12} anchor="center" style={{ fontSize: 24, color: yr === last.year ? P.cardinal : P.ink }}>{String(yr)}</Txt>)}
      {pts.filter((p) => p.showLabel && p.display && p !== last).map((p) => (
        <Txt key={p.year} x={X(p.year)} y={Y(p.value) + (p.below ? 18 : -18)} anchor="center" v={p.below ? "top" : "bottom"} o={Math.max(interpolate(head - X(p.year), [0, 20], [0, 1], cl) * ramp(f, 30, 44), 0)} style={{ ...num(27), textShadow: HALO }}>{p.display}</Txt>
      ))}
      {last.display && <Txt x={X(last.year) + 16} y={Y(last.value) - 30} anchor="left" v="bottom" o={ramp(f, 46, 60)} style={{ ...num(40, P.cardinal), textShadow: HALO }}>{last.display}</Txt>}
      {spec.lastText && <Txt x={X(last.year) + 10} y={Y(last.value) - 76} anchor="right" v="bottom" o={ramp(f, 120, 136)} style={{ fontSize: 24, color: P.cardinal, textAlign: "right", lineHeight: 1.2, textShadow: HALO }}>{spec.lastText}</Txt>}
    </Shell10>
  );
};

// ---- 5. one month by day: a line from zero, a dashed reference level, one day marked ---------------------------------------
type DaySpec = Base10 & { days: number[]; yMax: number; yTicks: Tick[]; xTicks: { i: number; label: string }[]; ref: { value: number; text: string; at?: number }; mark: { i: number; text: string; sub: string } };
export const DayLine: React.FC<{ spec: DaySpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const x0 = L + 64, x1 = R - 24, n = spec.days.length;
  const top = g.chartTop + 30;
  const X = (i: number) => x0 + (i / (n - 1)) * (x1 - x0);
  const Y = (v: number) => g.axisY - (v / spec.yMax) * (g.axisY - top);
  const prog = ramp(f, -8, 38, EIO);
  const head = x0 + (x1 - x0) * prog;
  const d = spec.days.map((v, i) => `${i ? "L" : "M"}${X(i).toFixed(2)},${Y(v).toFixed(2)}`).join(" ");
  const m = spec.mark;
  const refO = ramp(f, 40, 56);
  return (
    <Shell10 spec={spec}>
      <YAxis ticks={spec.yTicks} Y={Y} x0={x0} x1={x1} o={1} />
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={1080} height={spec.height}>
        <defs><clipPath id={`d-${spec.id}`}><rect x={0} y={0} width={head + 10} height={spec.height} /></clipPath></defs>
        <line x1={x0} x2={x1} y1={Y(spec.ref.value)} y2={Y(spec.ref.value)} stroke={P.ink} strokeWidth={3} strokeDasharray="12 9" opacity={refO} />
        <path d={d} fill="none" stroke={P.mark} strokeWidth={5} strokeLinejoin="round" clipPath={`url(#d-${spec.id})`} />
        <circle cx={X(m.i)} cy={Y(spec.days[m.i])} r={13} fill={P.cardinal} stroke={P.fog} strokeWidth={4} opacity={head >= X(m.i) ? 1 : 0} />
      </svg>
      <Txt x={X(spec.ref.at ?? 0)} y={Y(spec.ref.value) - 12} anchor="center" v="bottom" o={refO} style={{ ...num(24, P.ink), textShadow: HALO }}>{spec.ref.text}</Txt>
      <Txt x={X(m.i)} y={Y(spec.days[m.i]) + 24} anchor="center" v="top" o={ramp(f, 54, 70)} style={{ textAlign: "center", lineHeight: 1.15, textShadow: HALO }}>
        <div style={num(36, P.cardinal)}>{m.text}</div>
        <div style={{ fontSize: 24, color: P.cardinal, marginTop: 4 }}>{m.sub}</div>
      </Txt>
      {spec.xTicks.map((t) => <Txt key={t.i} x={X(t.i)} y={g.axisY + 12} anchor="center" style={{ fontSize: 24, color: t.i === m.i ? P.cardinal : P.ink }}>{t.label}</Txt>)}
    </Shell10>
  );
};

// ---- 6. a month as a calendar: one square a day, shaded by value, one day cardinal -----------------------------------------
type CalSpec = Base10 & { firstWeekday: number; days: number[]; lo: number; hi: number; mark: { i: number; text: string }; weekdays: string[]; scaleLo: string; scaleHi: string };
export const Calendar: React.FC<{ spec: CalSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const rows = Math.ceil((spec.firstWeekday + spec.days.length) / 7);
  const headH = 40, availH = g.axisY + 46 - g.chartTop - headH, gapPx = 10;
  // cells as wide as the frame allows and as tall as the space down to the x-axis line allows (at most 1.6 times their width)
  const cw = (W - 6 * gapPx) / 7, ch = Math.min(1.6 * cw, (availH - (rows - 1) * gapPx) / rows);
  const gridW = 7 * cw + 6 * gapPx, gridH = rows * ch + (rows - 1) * gapPx, gx = L, gy = g.axisY + 46 - gridH;
  const hy = gy - headH + 4;
  const shade = (v: number) => interpolateColors(Math.max(0, Math.min(1, (v - spec.lo) / (spec.hi - spec.lo))), [0, 1], [P.pale, "#5E5A52"]);
  const m = spec.mark;
  const markOn = ramp(f, 36, 50);
  return (
    <Shell10 spec={spec}>
      {spec.weekdays.map((w, k) => <Txt key={k} x={gx + k * (cw + gapPx) + cw / 2} y={hy} anchor="center" style={{ fontSize: 22, color: P.captions }}>{w}</Txt>)}
      {spec.days.map((v, i) => {
        const p = spec.firstWeekday + i, c = p % 7, r = Math.floor(p / 7);
        const t = ramp(f, -8 + i * 1.1, 10 + i * 1.1);       // the days fill in order within the first second
        const isM = i === m.i;
        const bg = isM ? interpolateColors(markOn, [0, 1], [shade(v), P.cardinal]) : shade(v);
        const light = (v - spec.lo) / (spec.hi - spec.lo) < 0.55;
        return (
          <div key={i} style={{ position: "absolute", left: gx + c * (cw + gapPx), top: gy + r * (ch + gapPx), width: cw, height: ch, background: bg, opacity: t, transform: `scale(${0.9 + 0.1 * t})` }}>
            <div style={{ position: "absolute", left: 10, top: 7, fontSize: 21, color: isM && markOn > 0.5 ? P.fog : light ? P.ink : P.fog }}>{i + 1}</div>
          </div>
        );
      })}
      {(() => {
        const p = spec.firstWeekday + m.i, c = p % 7, r = Math.floor(p / 7);
        const cx = gx + c * (cw + gapPx) + cw / 2, cy = gy + r * (ch + gapPx) + ch / 2;
        return <Txt x={cx} y={cy + 12} anchor="center" v="middle" o={ramp(f, 50, 64)} style={{ ...num(Math.min(32, ch * 0.3), P.fog) }}>{m.text}</Txt>;
      })()}
    </Shell10>
  );
};

// ---- 7. steps (a waterfall): the first year's level from zero, each year's change as a floating step, the last level
// with the part added since the first year in cardinal -------------------------------------------------------------------
type StepsSpec = Base10 & { levels: { label: string; value: number }[]; yMax: number; yTicks: Tick[]; firstText: string; lastText: string; addText: string };
export const Steps10: React.FC<{ spec: StepsSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const x0 = L + 84, top = g.chartTop + 50;
  const Y = (v: number) => g.axisY - (v / spec.yMax) * (g.axisY - top);
  const lv = spec.levels, n = lv.length;
  const cols = n + 1, slot = (R - x0) / cols, cw = slot * 0.62;             // the first level, n - 1 steps, the last level
  const cx = (i: number) => x0 + slot * (i + 0.5);
  const first = lv[0].value, last = lv[n - 1].value;
  const grow = (i: number) => ramp(f, -8 + i * 3, 16 + i * 3);              // left to right within the first second
  return (
    <Shell10 spec={spec}>
      <YAxis ticks={spec.yTicks} Y={Y} x0={x0} x1={R} o={1} />
      {/* the first level, from zero */}
      <div style={{ position: "absolute", left: cx(0) - cw / 2, top: Y(first * grow(0)), width: cw, height: g.axisY - Y(first * grow(0)), background: P.mark }} />
      {lv.slice(1).map((l, k) => {
        const prev = lv[k].value, d = l.value - prev, t = grow(k + 1);
        const a = Math.min(prev, prev + d * t), b = Math.max(prev, prev + d * t);
        return (
          <React.Fragment key={l.label}>
            <div style={{ position: "absolute", left: cx(k + 1) - cw / 2, top: Y(b), width: cw, height: Math.max(2, Y(a) - Y(b)), background: P.mark, opacity: t > 0 ? 1 : 0 }} />
            <div style={{ position: "absolute", left: cx(k) + cw / 2, top: Y(prev) - 1, width: slot - cw, height: 2, background: P.mark, opacity: t }} />
          </React.Fragment>
        );
      })}
      {/* the last level: the first year's level in grey, the part added since in cardinal */}
      {(() => {
        const t = grow(n), i = n;
        return (
          <>
            <div style={{ position: "absolute", left: cx(i) - cw / 2, top: Y(first), width: cw, height: (g.axisY - Y(first)) * t, background: P.mark, transformOrigin: "bottom" }} />
            <div style={{ position: "absolute", left: cx(i) - cw / 2, top: Y(first + (last - first) * t), width: cw, height: Y(first) - Y(first + (last - first) * t), background: P.cardinal }} />
            <div style={{ position: "absolute", left: cx(i - 1) + cw / 2, top: Y(last) - 1, width: slot - cw, height: 2, background: P.mark, opacity: t }} />
          </>
        );
      })()}
      <Txt x={cx(0)} y={Y(first) - 12} anchor="center" v="bottom" o={ramp(f, 34, 48)} style={{ ...num(26), textShadow: HALO }}>{spec.firstText}</Txt>
      <Txt x={cx(n)} y={Y(last) - 12} anchor="center" v="bottom" o={ramp(f, 46, 60)} style={{ ...num(30, P.cardinal), textShadow: HALO }}>{spec.lastText}</Txt>
      <Txt x={cx(n) - cw / 2 - 12} y={(Y(first) + Y(last)) / 2} anchor="right" v="middle" o={ramp(f, 70, 86)} style={{ ...num(30, P.cardinal), textShadow: HALO }}>{spec.addText}</Txt>
      {/* labels: the first level's year, each step's year short and grey, the last level's year in cardinal */}
      {[...lv.map((l) => l.label), lv[n - 1].label].map((lab, i) => (
        <Txt key={i} x={cx(i)} y={g.axisY + 12} anchor="center"
          style={{ fontSize: 23, color: i === n ? P.cardinal : i === 0 ? P.ink : P.captions }}>{i === 0 || i === n ? lab : `’${lab.slice(2)}`}</Txt>
      ))}
    </Shell10>
  );
};

// ---- 8. squares: two squares, nested at the bottom left, their areas in exact proportion to the two values --------------
type SquaresSpec = Base10 & { a: { label: string; value: number; text: string }; b: { label: string; value: number; text: string }; changeText: string };
export const Squares10: React.FC<{ spec: SquaresSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const availH = g.axisY + 46 - g.chartTop;
  // a tall frame (Reels): the squares take the full width and the change sits above them, so nothing is left empty
  const tall = availH > W * 0.72 + 140;
  const side = tall ? Math.min(W, availH - 130) : Math.min(735, availH);   // 735: room for the change at 64 px to the right
  const sb = side, sa = side * Math.sqrt(spec.a.value / spec.b.value);          // area in proportion: side by the square root
  const x = L, yb = g.axisY + 46 - sb;
  const tb = ramp(f, -8, 24, EIO), ta = ramp(f, -12, 14, EIO);
  const curB = sa + (sb - sa) * tb;                                              // the larger square grows out of the smaller
  return (
    <Shell10 spec={spec}>
      <div style={{ position: "absolute", left: x, top: g.axisY + 46 - curB, width: curB, height: curB, background: P.cardinal }} />
      <div style={{ position: "absolute", left: x, top: g.axisY + 46 - sa * ta, width: sa * ta, height: sa * ta, background: P.mark }} />
      <Txt x={x + 18} y={g.axisY + 46 - sa + 16} o={ramp(f, 30, 44)} style={{ color: P.fog, lineHeight: 1.15 }}>
        <div style={{ fontSize: 26 }}>{spec.a.label}</div>
        <div style={num(36, P.fog)}>{spec.a.text}</div>
      </Txt>
      {/* the larger square's label on one line in its top band, which is (sb - sa) high */}
      <Txt x={x + 18} y={yb + (sb - sa) / 2} v="middle" o={ramp(f, 40, 54)} style={{ color: P.fog, display: "flex", alignItems: "baseline", gap: 14 }}>
        <span style={{ fontSize: 26 }}>{spec.b.label}</span>
        <span style={num(36, P.fog)}>{spec.b.text}</span>
      </Txt>
      {tall
        ? <Txt x={x} y={yb - 22} anchor="left" v="bottom" o={ramp(f, 66, 82)} style={{ ...num(96, P.cardinal) }}>{spec.changeText}</Txt>
        : <Txt x={x + sb + 34} y={yb + sb / 2} anchor="left" v="middle" o={ramp(f, 66, 82)} style={{ ...num(64, P.cardinal) }}>{spec.changeText}</Txt>}
    </Shell10>
  );
};

// ---- 9. changes: one column a week, the change from the week before, up or down from a zero line; a run in cardinal with
// a bracket over it -----------------------------------------------------------------------------------------------------
type ChangesSpec = Base10 & { weeks: { week: string; value: number; hi: boolean }[]; yMin: number; yMax: number; yTicks: Tick[]; xLabels: { i: number; text: string }[]; runText: string; runSub: string };
export const Changes10: React.FC<{ spec: ChangesSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const x0 = L + 66, top = g.chartTop + 10;
  const Y = (v: number) => g.axisY - ((v - spec.yMin) / (spec.yMax - spec.yMin)) * (g.axisY - top);
  const n = spec.weeks.length, slot = (R - x0) / n, bw = slot * 0.68;
  const cx = (i: number) => x0 + slot * (i + 0.5);
  const hi = spec.weeks.map((w, i) => (w.hi ? i : -1)).filter((i) => i >= 0);
  const a = hi[0], b = hi[hi.length - 1];
  const bx0 = cx(a) - bw / 2, bx1 = cx(b) + bw / 2;
  const bracketY = Y(spec.yMax * 0.62);                      // above every column of the run, and clear of the earlier ones' labels
  const tb = ramp(f, 40, 58);
  return (
    <Shell10 spec={spec}>
      <YAxis ticks={spec.yTicks} Y={Y} x0={x0} x1={R} o={1} />
      {spec.weeks.map((w, i) => {
        const t = ramp(f, -10 + i * 0.8, 12 + i * 0.8);         // left to right, all standing by frame 34
        const v = w.value * t, y0 = Y(0), y1 = Y(v);
        return <div key={w.week} style={{ position: "absolute", left: cx(i) - bw / 2, top: Math.min(y0, y1), width: bw, height: Math.max(1, Math.abs(y1 - y0)), background: w.hi ? P.cardinal : P.mark }} />;
      })}
      {/* the bracket over the run: a line with its two ends turned down, the words above it */}
      <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={1080} height={10}>
        <polyline points={`${bx0},${bracketY + 16} ${bx0},${bracketY} ${bx0 + (bx1 - bx0) * tb},${bracketY}`} fill="none" stroke={P.cardinal} strokeWidth={3} opacity={tb > 0.01 ? 1 : 0} />
        <line x1={bx1} x2={bx1} y1={bracketY} y2={bracketY + 16} stroke={P.cardinal} strokeWidth={3} opacity={tb >= 0.99 ? 1 : 0} />
      </svg>
      <Txt x={bx1} y={bracketY - 14} anchor="right" v="bottom" o={ramp(f, 52, 68)} style={{ color: P.cardinal, lineHeight: 1.2, textAlign: "right" }}>
        <div style={{ fontSize: 30 }}>{spec.runText}</div>
        <div style={num(34, P.cardinal)}>{spec.runSub}</div>
      </Txt>
      {spec.xLabels.map((l) => <Txt key={l.i} x={cx(l.i) - bw / 2} y={g.axisY + 12} style={{ fontSize: 23, color: P.captions }}>{l.text}</Txt>)}
    </Shell10>
  );
};

// ---- 10. drop: one column a series on a price axis from zero, three marks each (a year ago as a ring, an earlier date as
// a grey dot, the latest as a cardinal dot) and an arrow from the earlier date down to the latest --------------------------
type DropSpec = Base10 & { cols: { label: string; ago: number; sep: number; now: number; agoText: string; sepText: string; nowText: string; dropText: string }[]; yMax: number; yTicks: Tick[] };
export const Drop10: React.FC<{ spec: DropSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const x0 = L + 60, top = g.chartTop + 14;
  const Y = (v: number) => g.axisY - (v / spec.yMax) * (g.axisY - top);
  const k = spec.cols.length, slot = (R - x0) / k;
  const cx = (i: number) => x0 + slot * (i + 0.36);
  const r = 13;
  return (
    <Shell10 spec={spec}>
      <YAxis ticks={spec.yTicks} Y={Y} x0={x0} x1={R} o={1} />
      {spec.cols.map((c, i) => {
        const x = cx(i);
        const ta = ramp(f, -10 + i * 5, 8 + i * 5);              // the ring and the grey dot settle into place
        const tv = ramp(f, 2 + i * 5, 30 + i * 5, EIO);          // then the arrow runs down to the latest price
        const yS = Y(c.sep), yN = Y(c.now), yA = Y(c.ago);
        const yHead = yS + (yN - yS) * tv;
        return (
          <React.Fragment key={c.label}>
            <div style={{ position: "absolute", left: x - r, top: yA - r, width: 2 * r, height: 2 * r, borderRadius: r, border: `5px solid ${P.mark}`, boxSizing: "border-box", background: P.fog, opacity: ta, transform: `scale(${0.4 + 0.6 * ta})` }} />
            <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={1080} height={10}>
              <line x1={x} x2={x} y1={yS} y2={Math.max(yS, yHead - 14)} stroke={P.cardinal} strokeWidth={6} opacity={tv > 0.02 ? 1 : 0} />
              <polygon points={`${x - 13},${yHead - 20} ${x + 13},${yHead - 20} ${x},${yHead - 2}`} fill={P.cardinal} opacity={tv > 0.02 && tv < 0.98 ? 1 : 0} />
            </svg>
            <div style={{ position: "absolute", left: x - r, top: yS - r, width: 2 * r, height: 2 * r, borderRadius: r, background: P.mark, opacity: ta, transform: `scale(${0.4 + 0.6 * ta})` }} />
            <div style={{ position: "absolute", left: x - r - 2, top: yN - r - 2, width: 2 * r + 4, height: 2 * r + 4, borderRadius: r + 2, background: P.cardinal, opacity: tv >= 0.98 ? 1 : 0 }} />
            <Txt x={x + 30} y={yS} v="middle" o={ramp(f, 36 + i * 8, 50 + i * 8)} style={num(28, P.captions)}>{c.sepText}</Txt>
            <Txt x={x + 30} y={yN} v="middle" o={ramp(f, 44 + i * 8, 58 + i * 8)} style={num(36, P.cardinal)}>{c.nowText}</Txt>
            <Txt x={x - 26} y={yA} anchor="right" v="middle" o={ramp(f, 60 + i * 8, 74 + i * 8)} style={num(24, P.captions)}>{c.agoText}</Txt>
            <Txt x={x - 26} y={(yS + yN) / 2} anchor="right" v="middle" o={ramp(f, 72 + i * 8, 88 + i * 8)} style={{ ...num(28, P.cardinal), textShadow: HALO }}>{c.dropText}</Txt>
            <Txt x={x} y={g.axisY + 12} anchor="center" style={{ fontSize: 24, color: P.ink }}>{c.label}</Txt>
          </React.Fragment>
        );
      })}
    </Shell10>
  );
};

// ---- 11. tide: a day by hour, one smooth curve around a zero line, filled cardinal above it and grey below; the highest and
// the lowest hour labelled -------------------------------------------------------------------------------------------------
type TideSpec = Base10 & { values: number[]; yMin: number; yMax: number; yTicks: Tick[]; xLabels: { h: number; text: string }[]; hiAt: number; hiText: string; hiSub: string; loAt: number; loText: string; loSub: string };
export const Tide24: React.FC<{ spec: TideSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const x0 = L + 84, top = g.chartTop + 10;
  const Y = (v: number) => g.axisY - ((v - spec.yMin) / (spec.yMax - spec.yMin)) * (g.axisY - top);
  const n = spec.values.length, X = (h: number) => x0 + ((h + 0.5) / n) * (R - x0);   // each hour's value at its middle
  const pts = spec.values.map((v, h) => [X(h), Y(v)] as const);
  // straight segments between the hourly points (a smoothed curve would rise above the highest hour), flat at both ends
  const d = `M ${x0} ${pts[0][1]} ` + pts.map(([x, y]) => `L ${x} ${y}`).join(" ") + ` L ${R} ${pts[n - 1][1]}`;
  const y0 = Y(0);
  const area = `${d} L ${R} ${y0} L ${x0} ${y0} Z`;
  const rev = ramp(f, -10, 30, EIO);                                   // the day sweeps in from midnight to midnight
  const clipW = (R - x0) * rev;
  const [hx, hy] = pts[spec.hiAt], [lx, ly] = pts[spec.loAt];
  return (
    <Shell10 spec={spec}>
      <YAxis ticks={spec.yTicks} Y={Y} x0={x0} x1={R} o={1} />
      <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={1080} height={10}>
        <defs>
          <clipPath id="tide-sweep"><rect x={x0} y={0} width={clipW} height={4000} /></clipPath>
          <clipPath id="tide-up"><rect x={0} y={0} width={1080} height={y0} /></clipPath>
          <clipPath id="tide-down"><rect x={0} y={y0} width={1080} height={4000} /></clipPath>
        </defs>
        <g clipPath="url(#tide-sweep)">
          <path d={area} fill={P.cardinal} clipPath="url(#tide-up)" opacity={0.9} />
          <path d={area} fill={P.mark} clipPath="url(#tide-down)" opacity={0.75} />
          <path d={d} fill="none" stroke={P.ink} strokeWidth={2.5} opacity={0.55} />
        </g>
        <line x1={x0} x2={R} y1={y0} y2={y0} stroke={P.ink} strokeWidth={2} />
      </svg>
      <Txt x={hx - 26} y={hy + 6} anchor="right" v="top" o={ramp(f, 34, 48)} style={{ color: P.cardinal, lineHeight: 1.15, textAlign: "right" }}>
        <div style={num(36, P.cardinal)}>{spec.hiText}</div>
        <div style={{ fontSize: 24 }}>{spec.hiSub}</div>
      </Txt>
      <Txt x={lx} y={ly + 22} anchor="center" o={ramp(f, 48, 62)} style={{ color: P.ink, lineHeight: 1.15, textAlign: "center" }}>
        <div style={num(34, P.ink)}>{spec.loText}</div>
        <div style={{ fontSize: 24, color: P.captions }}>{spec.loSub}</div>
      </Txt>
      {spec.xLabels.map((l) => <Txt key={l.h} x={x0 + (l.h / n) * (R - x0)} y={g.axisY + 12} anchor={l.h === 0 ? "left" : "center"} style={{ fontSize: 23, color: P.captions }}>{l.text}</Txt>)}
    </Shell10>
  );
};

// ---- 12. hbars: a few horizontal bars from a common left edge, the value at each bar's end inside it -------------------
type HBarsSpec = Base10 & { bars: { label: string; value: number; text: string; hi: boolean }[]; xMax: number; xTicks: Tick[] };
export const HBars10: React.FC<{ spec: HBarsSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const x0 = L + 96, top = g.chartTop + 6, bottom = g.axisY;
  const X = (v: number) => x0 + (v / spec.xMax) * (R - x0);
  const k = spec.bars.length, slot = (bottom - top) / k, bh = Math.min(170, slot * 0.66);
  return (
    <Shell10 spec={spec}>
      <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={1080} height={10}>
        {spec.xTicks.map((t) => <line key={t.v} x1={X(t.v)} x2={X(t.v)} y1={top} y2={bottom} stroke={t.v === 0 ? P.ink : P.rule} strokeWidth={2} />)}
      </svg>
      {spec.xTicks.map((t) => <Txt key={t.v} x={X(t.v)} y={bottom + 12} anchor={t.v === 0 ? "left" : t.v === spec.xMax ? "right" : "center"} style={num(19, P.captions)}>{t.label}</Txt>)}
      {spec.bars.map((b, i) => {
        const t = ramp(f, -10 + i * 6, 18 + i * 6, EIO);                // top to bottom, all grown by frame 30
        const yc = top + slot * (i + 0.5), w = (X(b.value) - x0) * t;
        return (
          <React.Fragment key={b.label}>
            <div style={{ position: "absolute", left: x0, top: yc - bh / 2, width: w, height: bh, background: b.hi ? P.cardinal : P.mark }} />
            <Txt x={x0 - 18} y={yc} anchor="right" v="middle" style={{ fontSize: 30, color: b.hi ? P.cardinal : P.ink }}>{b.label}</Txt>
            <Txt x={x0 + w - 18} y={yc} anchor="right" v="middle" o={ramp(f, 30 + i * 8, 44 + i * 8)} style={num(b.hi ? 46 : 38, P.fog)}>{b.text}</Txt>
          </React.Fragment>
        );
      })}
    </Shell10>
  );
};

// ---- 13. lollipop: one stem and dot a month from zero, a dashed cut between two months with its words, the months after
// the cut in cardinal with one total over them ----------------------------------------------------------------------------
type LollipopSpec = Base10 & { months: { label: string; value: number; hi: boolean }[]; yMax: number; yTicks: Tick[]; cutAfter: number; cutText: string; cutSub: string; groupText: string; groupSub: string };
export const Lollipop10: React.FC<{ spec: LollipopSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const x0 = L + 70, top = g.chartTop + 120;                        // room above the stems for the cut's words
  const Y = (v: number) => g.axisY - (v / spec.yMax) * (g.axisY - top);
  const n = spec.months.length, slot = (R - x0) / n, cx = (i: number) => x0 + slot * (i + 0.5);
  const xc = x0 + slot * (spec.cutAfter + 1);
  const hiIdx = spec.months.map((m, i) => (m.hi ? i : -1)).filter((i) => i >= 0);
  const gx = (cx(hiIdx[0]) + cx(hiIdx[hiIdx.length - 1])) / 2;
  const tc = ramp(f, 26, 40);
  return (
    <Shell10 spec={spec}>
      <YAxis ticks={spec.yTicks} Y={Y} x0={x0} x1={R} o={1} />
      <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={1080} height={10}>
        {spec.months.map((m, i) => {
          const t = ramp(f, -10 + i * 1.6, 12 + i * 1.6);             // left to right, all standing by frame 30
          return <line key={m.label} x1={cx(i)} x2={cx(i)} y1={Y(0)} y2={Y(m.value * t)} stroke={m.hi ? P.cardinal : P.mark} strokeWidth={5} />;
        })}
        <line x1={xc} x2={xc} y1={g.chartTop + 8} y2={Y(0)} stroke={P.ink} strokeWidth={2.5} strokeDasharray="9 8" opacity={tc} />
      </svg>
      {spec.months.map((m, i) => {
        const t = ramp(f, -10 + i * 1.6, 12 + i * 1.6);
        return <div key={m.label} style={{ position: "absolute", left: cx(i) - 14, top: Y(m.value * t) - 14, width: 28, height: 28, borderRadius: 14, background: m.hi ? P.cardinal : P.mark, opacity: t > 0.02 ? 1 : 0 }} />;
      })}
      <Txt x={xc - 16} y={g.chartTop + 8} anchor="right" o={tc} style={{ textAlign: "right", lineHeight: 1.2 }}>
        <div style={{ fontSize: 27, color: P.ink }}>{spec.cutText}</div>
        <div style={{ fontSize: 22, color: P.captions }}>{spec.cutSub}</div>
      </Txt>
      <Txt x={gx} y={g.chartTop + 8} anchor="center" o={ramp(f, 50, 66)} style={{ textAlign: "center", lineHeight: 1.15, color: P.cardinal }}>
        <div style={num(40, P.cardinal)}>{spec.groupText}</div>
        <div style={{ fontSize: 24 }}>{spec.groupSub}</div>
      </Txt>
      {spec.months.map((m, i) => (i % 2 === 0 || i === n - 1 ? <Txt key={m.label} x={cx(i)} y={g.axisY + 12} anchor="center" style={{ fontSize: 23, color: P.captions }}>{m.label}</Txt> : null))}
    </Shell10>
  );
};

// ---- 14. waffle: a grid of equal squares, one square a fixed amount, filled in reading order: the first part grey, the
// second cardinal; one large share under the grid -------------------------------------------------------------------------
type WaffleSpec = Base10 & { nBefore: number; nAfter: number; bigText: string; bigSub: string };
export const Waffle10: React.FC<{ spec: WaffleSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const N = spec.nBefore + spec.nAfter, gap = 5;
  const availW = W, availH = g.axisY + 46 - g.chartTop - 130;      // room under the grid for the share
  let best = { c: 10, s: 0 };
  for (let c = 8; c <= 30; c++) {
    const r = Math.ceil(N / c), s = Math.min(availW / c, availH / r);
    if (s > best.s) best = { c, s };
  }
  const { c } = best, s = best.s, rowsN = Math.ceil(N / c);
  const gridH = rowsN * s, y0 = g.chartTop;
  return (
    <Shell10 spec={spec}>
      {Array.from({ length: N }, (_, i) => {
        const t = ramp(f, -10 + (i / N) * 34, -4 + (i / N) * 34);      // the squares fill in reading order by frame 30
        const col = i % c, row = Math.floor(i / c);
        return <div key={i} style={{ position: "absolute", left: L + col * s, top: y0 + row * s, width: s - gap, height: s - gap, background: i < spec.nBefore ? P.mark : P.cardinal, opacity: t, transform: `scale(${0.5 + 0.5 * t})` }} />;
      })}
      <Txt x={L} y={y0 + gridH + 24} o={ramp(f, 44, 60)} style={{ display: "flex", alignItems: "baseline", gap: 18, color: P.cardinal }}>
        <span style={num(72, P.cardinal)}>{spec.bigText}</span>
        <span style={{ fontSize: 27, whiteSpace: "normal", width: W - 200, color: P.ink, lineHeight: 1.2 }}>{spec.bigSub}</span>
      </Txt>
    </Shell10>
  );
};

export const POSTS1210_TYPES = ["slope", "strip", "columns10", "area10", "dayline", "calendar", "steps10", "squares10", "changes10", "drop10", "tide24", "hbars10", "lollipop10", "waffle10"];
export const Posts1210: React.FC<{ spec: any }> = ({ spec }) => {
  switch (spec.type) {
    case "lollipop10": return <Lollipop10 spec={spec} />;
    case "waffle10": return <Waffle10 spec={spec} />;
    case "tide24": return <Tide24 spec={spec} />;
    case "hbars10": return <HBars10 spec={spec} />;
    case "changes10": return <Changes10 spec={spec} />;
    case "drop10": return <Drop10 spec={spec} />;
    case "steps10": return <Steps10 spec={spec} />;
    case "squares10": return <Squares10 spec={spec} />;
    case "slope": return <Slope spec={spec} />;
    case "strip": return <Strip spec={spec} />;
    case "columns10": return <Columns10 spec={spec} />;
    case "area10": return <Area10 spec={spec} />;
    case "dayline": return <DayLine spec={spec} />;
    case "calendar": return <Calendar spec={spec} />;
    default: throw new Error(`unknown type ${spec.type}`);
  }
};
