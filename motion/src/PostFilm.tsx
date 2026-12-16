// Energy Research Warehouse (ERW), chain 850 (10 December 2026): the post film, mended.
// The films of 10 December (src/Posts1210.tsx on wip/c835-posts) drew their chart in the first second and stood still
// for nine. Here the motion is the data: time passes across the chart at the pace of the film, and the figure on the
// chart counts with it. The grammar, checked on the rendered file by scripts/check_post_film.py:
//   frame 0        header, title (the finding, in plain words), axes and the first stretch of data already on screen
//   0 to 7.0 s     the head crosses the chart at a constant speed; the ticker shows the date and value under the head
//   7.0 to 7.7 s   the last value's words settle beside the last point
//   8.0 to 8.5 s   the source appears
//   8.5 to 10 s    hold (1.5 s)
// Words a stranger understands are on the chart itself: the ticker says what the number is, in the reader's unit.
// The chart fills the frame: the area under the line is tinted, and no band of the frame is left blank.
// Chain 920 (15 December 2026): two additions, marked "chain 920": grey tiles for states with no figure, and bars that
// start above zero (barYMin). Nothing else changes.
// New file: nothing in Post.tsx, Root.tsx or any other existing file changes. Entry: src/postfilm-index.ts.
import React from "react";
import "@fontsource/source-serif-4/600.css";
import "@fontsource/ibm-plex-sans/400.css";
import "@fontsource/ibm-plex-sans/500.css";
import "@fontsource/ibm-plex-mono/500.css";
import { AbsoluteFill, continueRender, delayRender, Easing, interpolate, useCurrentFrame } from "remotion";

const SERIF = '"Source Serif 4"';
const SANS = '"IBM Plex Sans"';
const MONO = '"IBM Plex Mono"';
const P = { fog: "#F7F3EA", rule: "#E3DED1", captions: "#6B675F", ink: "#2E2D29", cardinal: "#8C1515", mark: "#9A958B" };
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const OUT = Easing.out(Easing.cubic);
const HALO = `0 0 4px ${P.fog}, 0 0 4px ${P.fog}, 0 0 8px ${P.fog}, 0 0 8px ${P.fog}`;

// timing at 30 fps, 300 frames
const HEAD_END = 210;      // the head reaches the last point at 7.0 s
const START = 0.035;       // the share of the span already drawn at frame 0
const END0 = 208, END1 = 230;   // the last value's words
const SRC0 = 240, SRC1 = 254;   // the source

if (typeof document !== "undefined") {
  const h = delayRender("post film fonts");
  Promise.all(['600 64px "Source Serif 4"', '400 24px "IBM Plex Sans"', '500 24px "IBM Plex Sans"', '500 24px "IBM Plex Mono"']
    .map((x) => document.fonts.load(x))).then(() => continueRender(h));
}

type Tick = { v: number; label: string };
type Tone = "cardinal" | "mark" | "ink";
export type Note = { i: number; series: number; text: string[]; anchor?: "left" | "right" | "center"; dx?: number; dy?: number; tone?: Tone; at?: "point" | "plot"; px?: number; py?: number; panel?: "gap"; size?: number };
// two: each panel is one series over its own stretch of time, drawn between its own two frames
export type PanelSpec = {
  words: string; x: string[]; values: number[]; xTicks: { i: number; label: string; anchor?: "left" | "right" | "center" }[];
  from: number; to: number; start?: number; readout?: boolean; refLabel?: string; refAt?: number; notes?: Note[];
  yMin?: number; yMax?: number; yTicks?: Tick[];
};
export type FilmSpec = {
  id: string; kind: "run" | "bars" | "two" | "tiles"; width: number; height: number; frames: number;
  // tiles: a map of the states as a grid of tiles, filled in the order given (lowest value first), one at a constant pace
  lead?: number;   // bars: this many of the last rows rise first
  tiles?: { code: string; name: string; col: number; row: number; value: number; display: string }[];
  missing?: { code: string; col: number; row: number }[];   // chain 920: states with no figure, grey from frame 0, never in the fill order
  cols?: number; rowsN?: number; tileMax?: number; summary?: { display: string; name: string }; legend?: { fall: string; rise: string }; fallScale?: boolean;
  panels?: PanelSpec[]; split?: number; tickerIn?: boolean;
  title: string; titleLines: number; source: string;
  safeTop?: number; safeBottom?: number; scale?: number; tickerScale?: number;      // Reels: clear of the app's own controls; larger type
  // run: one or two series over time
  x?: string[];                                               // the date said under the head, one a point
  xTicks?: { i: number; label: string }[];
  yMax?: number; yTicks?: Tick[];
  runYMin?: number;                                           // run: the value at the axis line (default 0), for a shape read near its top (chain 865)
  noBand?: boolean;                                           // run: no band between two series that cross; each line has its own light area down to the axis (chain 865)
  series?: { name: string; tone: Tone; values: number[]; nameI?: number; nameV?: number }[];   // nameI: name the series beside this point, not its first; nameV: at its start, but at this value (chain 920)
  ticker?: { prefix: string; decimals: number; suffix: string; words: string; series: number; diff?: boolean; clock?: boolean };   // clock: the large figure is the x label under the head (a time of day), not a value
  ref?: { v: number; label: string };
  gapPanel?: { split: number; yMax: number; yTicks: Tick[]; words: string };   // Reels: the gap alone, under the prices
  notes?: Note[];
  endWords?: string[]; endAt?: { px: number; py: number };
  // bars: one bar a row, in order
  rows?: { label: string; value: number; display: string; tone?: Tone; tick?: boolean; name?: string }[];
  barYMin?: number;                                           // bars: the value at the axis line (default 0), chain 920
  holdI?: number;                                             // run: once the head reaches the end, the figure names this point, not the last (chain 920: hours of the day)
  holdRow?: number;                                           // bars: once the sweep ends, the figure names this row, not the last (chain 920: hours of the day, whose last row is not the point)
  barWords?: string;
};

const tone = (t: Tone | undefined) => (t === "cardinal" ? P.cardinal : t === "ink" ? P.ink : P.mark);
const num = (size: number, color: string = P.ink): React.CSSProperties => ({ fontFamily: MONO, fontWeight: 500, fontSize: size, color, fontVariantNumeric: "tabular-nums" });
const Txt: React.FC<{ x: number; y: number; anchor?: "left" | "right" | "center"; v?: "top" | "middle" | "bottom"; style?: React.CSSProperties; children: React.ReactNode; o?: number }> = ({ x, y, anchor = "left", v = "top", style, children, o = 1 }) => {
  const tx = anchor === "left" ? "0" : anchor === "right" ? "-100%" : "-50%";
  const ty = v === "top" ? "0" : v === "bottom" ? "-100%" : "-50%";
  return <div style={{ position: "absolute", left: x, top: y, transform: `translate(${tx}, ${ty})`, whiteSpace: "nowrap", opacity: o, ...style }}>{children}</div>;
};

// the layout both kinds share
const layout = (s: FilmSpec) => {
  const K = s.scale ?? 1, off = s.safeTop ?? 0, H = s.height, bottom = H - (s.safeBottom ?? 0);
  const L = 64, R = 1080 - 64;
  const headerY = 44 + off;
  const titleSize = 54 * K, titleTop = headerY + 50 * K;
  const titleEnd = titleTop + s.titleLines * titleSize * 1.12;
  const tickerTop = titleEnd + 20 * K, tickerH = 112 * K * (s.tickerScale ?? 1);
  const plotTop = s.tickerIn ? tickerTop - 6 * K : tickerTop + tickerH + 18 * K;   // tickerIn: the figure stands inside the plot's free corner
  const srcSize = 19 * K, srcTop = bottom - 30 - 2 * srcSize * 1.4;
  const ruleY = srcTop - 16 * K;
  const labelH = 44 * K;
  const axisY = ruleY - 14 * K - labelH;
  return { K, L, R, H, headerY, titleSize, titleTop, tickerTop, tickerH, plotTop, axisY, labelH, ruleY, srcTop, srcSize };
};

const Shell: React.FC<{ spec: FilmSpec; children: React.ReactNode }> = ({ spec, children }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const src = interpolate(f, [SRC0, SRC1], [0, 1], { ...cl, easing: OUT });
  return (
    <AbsoluteFill style={{ backgroundColor: P.fog, fontFamily: SANS, color: P.ink }}>
      <div style={{ position: "absolute", left: g.L, top: g.headerY, display: "flex", alignItems: "baseline", gap: 10, lineHeight: 1 }}>
        <span style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 32 * g.K, color: P.cardinal }}>ERW</span>
        <span style={{ fontFamily: SANS, fontWeight: 400, fontSize: 30.5 * g.K, color: P.ink, position: "relative", top: -2.5 }}>Research</span>
      </div>
      <div data-check="title" style={{ position: "absolute", left: g.L, right: g.L - 8, top: g.titleTop, fontFamily: SERIF, fontWeight: 600, fontSize: g.titleSize, lineHeight: 1.12 }}>{spec.title}</div>
      {children}
      <div style={{ position: "absolute", left: g.L, right: g.L, top: g.ruleY, height: 2, background: P.rule }} />
      <div data-check="source" style={{ position: "absolute", left: g.L, right: g.L, top: g.srcTop, fontSize: g.srcSize, lineHeight: 1.4, color: P.captions, opacity: src }}>{spec.source}</div>
    </AbsoluteFill>
  );
};

const fmt = (v: number, d: number) => v.toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
// a signed figure with its prefix: "+$" and -0.08 read "-$0.08", never "+$-0.08"
const signed = (prefix: string, v: number, d: number) => (v < 0 && prefix.startsWith("+") ? "-" + prefix.slice(1) + fmt(-v, d) : prefix + fmt(v, d));

// ---- run: time passes across the chart ------------------------------------------------------------------------------------
const Run: React.FC<{ spec: FilmSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const series = spec.series!, xs = spec.x!, n = xs.length, tk = spec.ticker!;
  const x0 = g.L, x1 = g.R;
  const top = g.plotTop + 8;
  const X = (i: number) => x0 + (i / (n - 1)) * (x1 - x0);
  // Reels: the tall frame holds a second panel under the prices, the gap alone, on its own scale
  const gp = spec.gapPanel;
  const base = gp ? top + (g.axisY - top) * gp.split : g.axisY;       // the price panel's zero line
  const gTop = gp ? base + 104 * g.K : 0;
  const y0 = spec.runYMin ?? 0;
  const Y = (v: number) => base - ((v - y0) / (spec.yMax! - y0)) * (base - top);
  const zeroY = y0 < 0 ? Y(0) : base;   // a series' tint runs to zero, not to an axis set below zero (chain 920: france_run's reader took the tint under zero for values)
  const Yg = (v: number) => g.axisY - (v / (gp ? gp.yMax : 1)) * (g.axisY - gTop);
  // the head: a constant speed from frame 0 to HEAD_END (steady pacing: no easing)
  const p = interpolate(f, [0, HEAD_END], [START, 1], cl);
  const pos = p * (n - 1), i0 = Math.min(n - 2, Math.floor(pos)), t = pos - i0;
  const at = (vals: number[]) => vals[i0] + (vals[i0 + 1] - vals[i0]) * t;
  const headX = X(pos);
  const lead = series[tk.series];
  const dateI = spec.holdI !== undefined && f >= HEAD_END ? spec.holdI : Math.min(n - 1, Math.round(pos));
  // the figure is the value of the week named beside it, never a value between two weeks (the line's head may lie between them)
  const shown = tk.diff ? series[0].values[dateI] - series[1].values[dateI] : lead.values[dateI];
  const done = f >= HEAD_END;
  const endO = interpolate(f, [END0, END1], [0, 1], { ...cl, easing: OUT });
  const path = (vals: number[], Yf: (v: number) => number = Y) => {
    let d = "";
    for (let i = 0; i <= i0; i++) d += `${i ? "L" : "M"}${X(i).toFixed(1)},${Yf(vals[i]).toFixed(1)} `;
    d += `L${headX.toFixed(1)},${Yf(at(vals)).toFixed(1)}`;
    return d;
  };
  const gapVals = gp ? series[0].values.map((v, i) => v - series[1].values[i]) : [];
  const band = (a: number[], b: number[] | null) => {
    // the tinted area: between two series, or between one series and zero
    let d = path(a);
    if (b) { d += ` L${headX.toFixed(1)},${Y(at(b)).toFixed(1)}`; for (let i = i0; i >= 0; i--) d += ` L${X(i).toFixed(1)},${Y(b[i]).toFixed(1)}`; }
    else d += ` L${headX.toFixed(1)},${zeroY} L${X(0).toFixed(1)},${zeroY}`;
    return d + " Z";
  };
  const two = series.length > 1;
  const TS = spec.tickerScale ?? 1;
  return (
    <Shell spec={spec}>
      {/* the ticker: what the number is, in words, with the date under the head; it counts as the head moves */}
      <div style={{ position: "absolute", left: g.L, top: g.tickerTop, height: g.tickerH, right: g.L, display: "flex", alignItems: "center", gap: 26 * g.K }}>
        <span style={{ ...num(96 * g.K * TS, P.cardinal), lineHeight: 1, letterSpacing: -2 }}>{tk.clock ? xs[dateI] : <>{tk.prefix}{fmt(shown, tk.decimals)}{tk.suffix}</>}</span>
        <span style={{ display: "flex", flexDirection: "column", gap: 4 }}>
          <span style={{ fontSize: 30 * g.K * TS, fontWeight: 500, lineHeight: 1.15, color: P.ink, whiteSpace: "pre-line" }}>{tk.words}</span>
          {tk.clock ? null : <span style={{ ...num(27 * g.K * TS, P.captions), lineHeight: 1.2 }}>{xs[dateI]}</span>}
        </span>
      </div>
      {/* axes, on screen from frame 0 */}
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={1080} height={spec.height}>
        {spec.yTicks!.map((k) => <line key={k.v} x1={x0} x2={x1} y1={Y(k.v)} y2={Y(k.v)} stroke={k.v === 0 ? P.ink : P.rule} strokeWidth={2} />)}
        {spec.ref ? <line x1={x0} x2={x1} y1={Y(spec.ref.v)} y2={Y(spec.ref.v)} stroke={P.ink} strokeWidth={2.5} strokeDasharray="10 8" /> : null}
        {two && !spec.noBand ? <path d={band(series[0].values, series[1].values)} fill={P.cardinal} opacity={0.26} /> : null}
        {spec.noBand ? series.map((s) => <path key={`a${s.name}`} d={band(s.values, null)} fill={tone(s.tone)} opacity={0.14} />)
          : two ? <path d={band(series[1].values, null)} fill={P.mark} opacity={0.5} /> : <path d={band(series[0].values, null)} fill={P.cardinal} opacity={0.26} />}
        {[...series].reverse().map((s) => (
          <path key={s.name} d={path(s.values)} fill="none" stroke={tone(s.tone)} strokeWidth={(s.tone === "cardinal" ? 6 : 5) * g.K} strokeLinejoin="round" strokeLinecap="butt" />
        ))}
        {series.map((s) => <circle key={s.name} cx={headX} cy={Y(at(s.values))} r={(s.tone === "cardinal" ? 11 : 9) * g.K} fill={tone(s.tone)} stroke={P.fog} strokeWidth={3} />)}
        {gp ? (
          <>
            {gp.yTicks.map((k) => <line key={`g${k.v}`} x1={x0} x2={x1} y1={Yg(k.v)} y2={Yg(k.v)} stroke={k.v === 0 ? P.ink : P.rule} strokeWidth={2} />)}
            <path d={`${path(gapVals, Yg)} L${headX.toFixed(1)},${g.axisY} L${X(0).toFixed(1)},${g.axisY} Z`} fill={P.cardinal} opacity={0.34} />
            <path d={path(gapVals, Yg)} fill="none" stroke={P.cardinal} strokeWidth={6 * g.K} strokeLinejoin="round" strokeLinecap="butt" />
            <circle cx={headX} cy={Yg(at(gapVals))} r={11 * g.K} fill={P.cardinal} stroke={P.fog} strokeWidth={3} />
          </>
        ) : null}
      </svg>
      {gp ? gp.yTicks.map((k) => <Txt key={`gl${k.v}`} x={x0 + 4} y={Yg(k.v) - 5} anchor="left" v="bottom" style={{ ...num(22 * g.K, P.captions), textShadow: HALO }}>{k.label}</Txt>) : null}
      {gp ? <Txt x={x0} y={base + 34 * g.K} style={{ fontSize: 30 * g.K, fontWeight: 500, color: P.ink }}>{gp.words}</Txt> : null}
      {spec.yTicks!.map((k) => <Txt key={k.v} x={x0 + 4} y={Y(k.v) - 5} anchor="left" v="bottom" style={{ ...num(22 * g.K, P.captions), textShadow: HALO }}>{k.label}</Txt>)}
      {spec.xTicks!.map((k) => <Txt key={k.i} x={X(k.i)} y={g.axisY + 12 * g.K} anchor="center" style={{ fontSize: 23 * g.K, color: P.captions }}>{k.label}</Txt>)}
      {spec.ref ? <Txt x={x0 + 14} y={Y(spec.ref.v) - 8} v="bottom" style={{ fontSize: 24 * g.K, color: P.ink, textShadow: HALO }}>{spec.ref.label}</Txt> : null}
      {/* each series named where it begins, from frame 0 */}
      {two ? series.map((s, k) => (
        <Txt key={s.name} x={s.nameI != null ? X(s.nameI) : x0 + 84 * g.K} y={Y(s.nameV ?? s.values[s.nameI ?? 0]) + (k === 0 ? -34 : 30) * g.K} anchor={s.nameI != null ? "right" : "left"} v={k === 0 ? "bottom" : "top"}
          style={{ fontSize: 27 * g.K, fontWeight: 500, color: tone(s.tone === "mark" ? "ink" : s.tone) }}>{s.name}</Txt>
      )) : null}
      {/* the points that tell the story, named when the head has passed them */}
      {(spec.notes ?? []).map((nt, k) => {
        const o = interpolate(pos, [nt.i - 0.5, nt.i + (n - 1) * 0.03], [0, 1], cl);
        const px = nt.at === "plot" ? x0 + (nt.px ?? 0) * (x1 - x0) : X(nt.i) + (nt.dx ?? 0);
        const py = nt.panel === "gap" ? gTop + (nt.py ?? 0) * (g.axisY - gTop) : nt.at === "plot" ? top + (nt.py ?? 0) * (base - top) : Y(series[nt.series].values[nt.i]) + (nt.dy ?? -18);
        return (
          <Txt key={k} x={px} y={py} anchor={nt.anchor ?? "center"} v="bottom" o={o}
            style={{ fontSize: 25 * g.K, lineHeight: 1.22, color: tone(nt.tone ?? "ink"), textAlign: nt.anchor === "right" ? "right" : nt.anchor === "left" ? "left" : "center", textShadow: HALO, whiteSpace: "pre" }}>
            {nt.text.join("\n")}
          </Txt>
        );
      })}
      {done && spec.endWords ? (
        <Txt x={x0 + (spec.endAt?.px ?? 0.98) * (x1 - x0)} y={top + (spec.endAt?.py ?? 0.5) * (base - top)} anchor="right" v="top" o={endO}
          style={{ fontSize: 28 * g.K, fontWeight: 500, lineHeight: 1.25, color: P.ink, textAlign: "right", whiteSpace: "pre" }}>
          {spec.endWords.join("\n")}
        </Txt>
      ) : null}
    </Shell>
  );
};

// ---- bars: one bar a row, raised in order at a constant pace -----------------------------------------------------------------
const Bars: React.FC<{ spec: FilmSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const rows = spec.rows!, n = rows.length, tk = spec.ticker!;
  const inside = !!spec.tickerIn;                       // tall frames: the plot runs edge to edge and holds the figure and the axis words
  const x0 = inside ? g.L : g.L + 64 * g.K, x1 = inside ? g.R : g.R - 8;
  const top = g.plotTop + 8;
  const slot = (x1 - x0) / n, bw = slot * (inside ? 0.84 : 0.78);
  const b0 = spec.barYMin ?? 0;
  const Y = (v: number) => g.axisY - ((v - b0) / (spec.yMax! - b0)) * (g.axisY - top);
  // the sweep: bar k rises during its own slot of time; a constant pace across the film
  // lead: the newest rows rise first (the point, by 2.5 s), then the earlier rows fill in from the left under a figure that has settled
  const lead = spec.lead ?? 0, LEAD_END = 75;
  const posL = interpolate(f, [0, LEAD_END], [0.3, lead], cl);
  const pos = lead ? interpolate(f, [LEAD_END, HEAD_END], [0, n - lead], cl) : interpolate(f, [0, HEAD_END], [0.6, n], cl);
  const rise = (k: number) => (lead && k >= n - lead ? Math.max(0, Math.min(1, posL - (k - (n - lead)))) : Math.max(0, Math.min(1, pos - k)));
  const cur0 = lead ? (f < LEAD_END ? Math.min(n - 1, n - lead + Math.floor(posL)) : n - 1) : Math.min(n - 1, Math.floor(pos));
  const cur = spec.holdRow !== undefined && f >= HEAD_END ? spec.holdRow : cur0;
  const shown = rows[cur].value;                        // the figure is the row's own value, never a count on the way to it: the bar's height is what moves
  const endO = interpolate(f, [END0, END1], [0, 1], { ...cl, easing: OUT });
  // the figure, its words and the row it belongs to: above the plot, or (tall frames) in the plot's free upper left corner
  const tickerBlock = (
    <div style={inside
      ? { position: "absolute", left: x0 + 60 * g.K, top: top + 4 * g.K, display: "flex", flexDirection: "column", alignItems: "flex-start", gap: 12 * g.K, textShadow: HALO }
      : { position: "absolute", left: g.L, top: g.tickerTop, height: g.tickerH, right: g.L, display: "flex", alignItems: "center", gap: 26 * g.K }}>
      <span style={{ ...num((inside ? 112 : 96) * g.K, rows[cur].tone === "cardinal" ? P.cardinal : P.ink), lineHeight: 1, letterSpacing: -2 }}>{tk.prefix}{fmt(shown, tk.decimals)}{tk.suffix}</span>
      <span style={{ display: "flex", flexDirection: "column", gap: 4 }}>
        <span style={{ fontSize: (inside ? 33 : 30) * g.K, fontWeight: 500, lineHeight: 1.15, color: P.ink, whiteSpace: "pre-line" }}>{tk.words}</span>
        <span style={{ ...num((inside ? 30 : 27) * g.K, P.captions), lineHeight: 1.2 }}>{rows[cur].name ?? rows[cur].label}</span>
      </span>
    </div>
  );
  return (
    <Shell spec={spec}>
      {spec.tickerIn ? null : tickerBlock}
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={1080} height={spec.height}>
        {spec.yTicks!.map((k) => <line key={k.v} x1={x0} x2={x1} y1={Y(k.v)} y2={Y(k.v)} stroke={k.v === 0 ? P.ink : P.rule} strokeWidth={2} />)}
        {rows.map((r, k) => {
          const h = (g.axisY - Y(r.value)) * rise(k);
          return h > 0 ? <rect key={k} x={x0 + k * slot + (slot - bw) / 2} y={g.axisY - h} width={bw} height={h} fill={tone(r.tone ?? "mark")} /> : null;
        })}
        {spec.ref ? <line x1={x0} x2={x1} y1={Y(spec.ref.v)} y2={Y(spec.ref.v)} stroke={P.ink} strokeWidth={2.5} strokeDasharray="10 8" /> : null}
      </svg>
      {inside
        ? spec.yTicks!.filter((k) => k.v !== 0).map((k) => <Txt key={k.v} x={x0 + 4} y={Y(k.v) - 5} anchor="left" v="bottom" style={{ ...num(22 * g.K, P.captions), textShadow: HALO }}>{k.label}</Txt>)
        : spec.yTicks!.map((k) => <Txt key={k.v} x={x0 - 14} y={Y(k.v)} anchor="right" v="middle" style={num(21 * g.K, P.captions)}>{k.label}</Txt>)}
      {spec.tickerIn ? tickerBlock : null}
      {rows.map((r, k) => (
        <Txt key={`d${k}`} x={x0 + k * slot + slot / 2} y={Y(r.value) - 6} anchor="center" v="bottom" o={Math.max(0, Math.min(1, (rise(k) - 0.7) / 0.3))}
          style={{ ...num(21 * g.K, r.tone === "cardinal" ? P.cardinal : P.captions), fontWeight: 500 }}>{r.display}</Txt>
      ))}
      {rows.map((r, k) => (r.tick ? <Txt key={k} x={x0 + k * slot + slot / 2} y={g.axisY + 12 * g.K} anchor="center" style={{ fontSize: 23 * g.K, color: r.tone === "cardinal" ? P.cardinal : P.captions }}>{r.label}</Txt> : null))}
      {spec.ref ? <Txt x={x0 + 14} y={Y(spec.ref.v) - 8} v="bottom" style={{ fontSize: 24 * g.K, color: P.ink, textShadow: HALO }}>{spec.ref.label}</Txt> : null}
      {(spec.notes ?? []).map((nt, k) => {
        // capped at the sweep's end (pos runs to n): a note on the last row came only part way in (chain 920, 12:24)
        const o = interpolate(pos, [Math.min(nt.i + 0.6, n - 1), Math.min(nt.i + 1.6, n)], [0, 1], cl);
        return (
          <Txt key={k} x={x0 + nt.i * slot + slot / 2 + (nt.dx ?? 0)} y={Y(rows[nt.i].value) + (nt.dy ?? -12)} anchor={nt.anchor ?? "center"} v="bottom" o={o}
            style={{ fontSize: 25 * g.K, lineHeight: 1.22, color: tone(nt.tone ?? "ink"), textAlign: nt.anchor === "right" ? "right" : nt.anchor === "left" ? "left" : "center", textShadow: HALO, whiteSpace: "pre" }}>
            {nt.text.join("\n")}
          </Txt>
        );
      })}
      {spec.endWords ? (
        <Txt x={x1 - slot - 10} y={Y(rows[n - 1].value) + 6} anchor="right" v="top" o={endO}
          style={{ fontSize: 27 * g.K, fontWeight: 500, lineHeight: 1.22, color: P.cardinal, textAlign: "right", textShadow: HALO, whiteSpace: "pre" }}>
          {spec.endWords.join("\n")}
        </Txt>
      ) : null}
    </Shell>
  );
};

// ---- two: the point first, then the long record under it ---------------------------------------------------------------------
// The picture of a "now" finding reaches its point only when the line reaches today. Here the first panel holds the last
// stretch alone and is drawn first (the point by 3.5 s); the second panel then draws the whole record at a constant speed
// (gentle motion: the eye already has the point and watches how unusual it is). Both panels are on screen from frame 0.
const Two: React.FC<{ spec: FilmSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const panels = spec.panels!, tk = spec.ticker!;
  const x0 = g.L, x1 = g.R;
  const top = g.plotTop + 8;
  const wordsH = 48 * g.K;                                            // each panel's own line of words, above it
  const base1 = top + (g.axisY - top) * (spec.split ?? 0.5) - g.labelH;
  const tops = [top + wordsH, base1 + g.labelH + 26 * g.K + wordsH];
  const bases = [base1, g.axisY];
  const TS = spec.tickerScale ?? 1;
  const st = panels.map((p, k) => {
    const n = p.values.length;
    const pos = interpolate(f, [p.from, p.to], [(p.start ?? 0) * (n - 1), n - 1], cl);
    const i0 = Math.min(n - 2, Math.floor(pos)), t = pos - i0;
    const v = p.values[i0] + (p.values[i0 + 1] - p.values[i0]) * t;
    const X = (i: number) => x0 + (i / (n - 1)) * (x1 - x0);
    const lo = p.yMin ?? 0, hi = p.yMax ?? spec.yMax!;                // a panel may hold values below zero
    const Y = (val: number) => bases[k] - ((val - lo) / (hi - lo)) * (bases[k] - tops[k]);
    let d = "";
    for (let i = 0; i <= i0; i++) d += `${i ? "L" : "M"}${X(i).toFixed(1)},${Y(p.values[i]).toFixed(1)} `;
    d += `L${X(pos).toFixed(1)},${Y(v).toFixed(1)}`;
    const dateI = Math.min(n - 1, Math.round(pos));
    return { n, pos, v, said: p.values[dateI], X, Y, d, hx: X(pos), ticks: p.yTicks ?? spec.yTicks!, zero: Y(Math.max(0, lo)), dateI, started: f >= p.from };   // said: the value of the week named, for every figure in words
  });
  const lead = st[tk.series];
  return (
    <Shell spec={spec}>
      <div style={{ position: "absolute", left: g.L, top: g.tickerTop, height: g.tickerH, right: g.L, display: "flex", alignItems: "center", gap: 26 * g.K }}>
        <span style={{ ...num(96 * g.K * TS, P.cardinal), lineHeight: 1, letterSpacing: -2 }}>{signed(tk.prefix, lead.said, tk.decimals)}{tk.suffix}</span>
        <span style={{ display: "flex", flexDirection: "column", gap: 4 }}>
          <span style={{ fontSize: 30 * g.K * TS, fontWeight: 500, lineHeight: 1.15, color: P.ink, whiteSpace: "pre-line" }}>{tk.words}</span>
          <span style={{ ...num(27 * g.K * TS, P.captions), lineHeight: 1.2 }}>{panels[tk.series].x[lead.dateI]}</span>
        </span>
      </div>
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={1080} height={spec.height}>
        {panels.map((p, k) => (
          <g key={k}>
            {st[k].ticks.map((y) => <line key={y.v} x1={x0} x2={x1} y1={st[k].Y(y.v)} y2={st[k].Y(y.v)} stroke={y.v === 0 ? P.ink : P.rule} strokeWidth={2} />)}
            <path d={`${st[k].d} L${st[k].hx.toFixed(1)},${st[k].zero.toFixed(1)} L${x0},${st[k].zero.toFixed(1)} Z`} fill={P.cardinal} opacity={0.3} />
            {spec.ref ? <line x1={x0} x2={x1} y1={st[k].Y(spec.ref.v)} y2={st[k].Y(spec.ref.v)} stroke={P.ink} strokeWidth={2.5} strokeDasharray="10 8" /> : null}
            <path d={st[k].d} fill="none" stroke={P.cardinal} strokeWidth={(k === 0 ? 6 : 4) * g.K} strokeLinejoin="round" strokeLinecap="butt" />
            <circle cx={st[k].hx} cy={st[k].Y(st[k].v)} r={(k === 0 ? 11 : 9) * g.K} fill={P.cardinal} stroke={P.fog} strokeWidth={3} />
          </g>
        ))}
      </svg>
      {panels.map((p, k) => (
        <React.Fragment key={k}>
          <Txt x={x0} y={tops[k] - wordsH + 4 * g.K} style={{ fontSize: 30 * g.K, fontWeight: 500, color: P.ink }}>{p.words}</Txt>
          {p.readout ? (
            <Txt x={x1} y={tops[k] - wordsH + 6 * g.K} anchor="right" o={st[k].started ? 1 : 0} style={num(26 * g.K, P.captions)}>
              {p.x[st[k].dateI]}: {signed(tk.prefix, st[k].said, tk.decimals)}
            </Txt>
          ) : null}
          {st[k].ticks.map((y) => <Txt key={y.v} x={x0 + 4} y={st[k].Y(y.v) - 5} anchor="left" v="bottom" style={{ ...num(22 * g.K, P.captions), textShadow: HALO }}>{y.label}</Txt>)}
          {p.xTicks.map((x) => <Txt key={x.i} x={st[k].X(x.i)} y={bases[k] + 12 * g.K} anchor={x.anchor ?? "center"} style={{ fontSize: 23 * g.K, color: P.captions }}>{x.label}</Txt>)}
          {spec.ref && p.refLabel ? <Txt x={x0 + (p.refAt ?? 0.1) * (x1 - x0)} y={st[k].Y(spec.ref.v) - 7} v="bottom" style={{ fontSize: 24 * g.K, color: P.ink, textShadow: HALO }}>{p.refLabel}</Txt> : null}
          {(p.notes ?? []).map((nt, j) => {
            const o = interpolate(st[k].pos, [nt.i - 0.5, nt.i + (st[k].n - 1) * 0.03], [0, 1], cl) * (st[k].started ? 1 : 0);
            const px = nt.at === "plot" ? x0 + (nt.px ?? 0) * (x1 - x0) : st[k].X(nt.i) + (nt.dx ?? 0);
            const py = nt.at === "plot" ? tops[k] + (nt.py ?? 0) * (bases[k] - tops[k]) : st[k].Y(p.values[nt.i]) + (nt.dy ?? -18);
            return (
              <Txt key={j} x={px} y={py} anchor={nt.anchor ?? "center"} v="bottom" o={o}
                style={{ fontSize: 25 * g.K * (nt.size ?? 1), fontWeight: nt.size ? 500 : 400, lineHeight: 1.22, color: tone(nt.tone ?? "ink"), textAlign: nt.anchor === "right" ? "right" : nt.anchor === "left" ? "left" : "center", textShadow: HALO, whiteSpace: "pre" }}>
                {nt.text.join("\n")}
              </Txt>
            );
          })}
        </React.Fragment>
      ))}
    </Shell>
  );
};

// ---- tiles: every state on screen from frame 0, filled from the lowest value to the highest ------------------------------------
const BLUE = "#3C6E9E";    // docs/brand.md, the third colour of a chart, here the states that fell
const Tiles: React.FC<{ spec: FilmSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const g = layout(spec);
  const tiles = spec.tiles!, n = tiles.length, tk = spec.ticker!;
  const cols = spec.cols!, rowsN = spec.rowsN!;
  const x0 = g.L, x1 = g.R;
  const top = g.tickerTop - 4 * g.K, bottom = g.axisY + g.labelH - 6 * g.K;
  const w = (x1 - x0) / cols, h = (bottom - top) / rowsN;
  const gridTop = top;
  const tall = h > w * 1.3;                           // a tall frame has tall tiles and larger words
  const pos = interpolate(f, [0, HEAD_END], [0.6, n], cl);
  const cur = Math.min(n - 1, Math.floor(pos));
  const done = interpolate(f, [END0, END1], [0, 1], { ...cl, easing: OUT });
  const shown = f >= END0 && spec.summary ? spec.summary : { display: tiles[cur].display, name: tiles[cur].name };
  // a fall is one solid blue, unless the spec asks for falls graded by size as rises are (fallScale, chain 920 Part R)
  const fill = (v: number) => (v < 0 ? (spec.fallScale ? (() => { const a = 0.14 + 0.86 * Math.pow(Math.min(1, -v / spec.tileMax!), 0.85); return { bg: BLUE, a, fg: a > 0.5 ? "#FFFFFF" : P.ink }; })() : { bg: BLUE, a: 1, fg: "#FFFFFF" }) : (() => { const a = 0.14 + 0.86 * Math.pow(Math.min(1, v / spec.tileMax!), 0.85); return { bg: P.cardinal, a, fg: a > 0.5 ? "#FFFFFF" : P.ink }; })());
  const numColor = f >= END0 && spec.summary ? P.cardinal : tiles[cur].value < 0 ? BLUE : P.cardinal;
  // the figure and its words stand in the map's empty upper band (the grid's first two rows hold four states)
  const bandLeft = x0 + w * 1 + 14 * g.K, bandTop = gridTop - (gridTop - top) + 2 * g.K;
  return (
    <Shell spec={spec}>
      <div style={{ position: "absolute", left: bandLeft, top: bandTop, width: w * 8 - 28 * g.K, display: "flex", flexDirection: "column", gap: (tall ? 12 : 8) * g.K }}>
        <div style={{ display: "flex", alignItems: "baseline", columnGap: 22 * g.K, rowGap: 8 * g.K, flexWrap: "wrap" }}>
          <span style={{ ...num((tall ? 112 : 92) * g.K, numColor), lineHeight: 1, letterSpacing: -2 }}>{shown.display}</span>
          <span style={{ fontSize: 34 * g.K, fontWeight: 500, color: P.ink, lineHeight: 1.1, ...(tall ? { flexBasis: "100%" } : {}) }}>{shown.name}</span>
        </div>
        <div style={{ fontSize: (tall ? 24 : 23) * g.K, lineHeight: 1.25, color: P.ink, whiteSpace: "pre" }}>{tk.words}</div>
      </div>
      {tiles.map((t, k) => {
        const o = Math.max(0, Math.min(1, pos - k));
        const c = fill(t.value);
        const left = x0 + t.col * w, topY = gridTop + t.row * h;
        return (
          <div key={t.code} style={{ position: "absolute", left: left + 3, top: topY + 3, width: w - 6, height: h - 6, boxSizing: "border-box", border: `2px solid ${P.rule}`, background: P.fog }}>
            <div style={{ position: "absolute", inset: -2, background: c.bg, opacity: o * c.a }} />
            <div style={{ position: "absolute", left: 8 * g.K, top: (tall ? 10 : 6) * g.K, fontSize: (tall ? 31 : 25) * g.K, fontWeight: 500, lineHeight: 1, color: o > 0.5 ? c.fg : P.captions }}>{t.code}</div>
            <div style={{ position: "absolute", left: (tall ? 6 : 8) * g.K, bottom: (tall ? 12 : 7) * g.K, ...num((tall ? 16.5 : 18.5) * g.K, c.fg), lineHeight: 1, opacity: o }}>{t.display}</div>
          </div>
        );
      })}
      {(spec.missing ?? []).map((t) => (
        <div key={t.code} style={{ position: "absolute", left: x0 + t.col * w + 3, top: gridTop + t.row * h + 3, width: w - 6, height: h - 6, boxSizing: "border-box", border: `2px dashed ${P.mark}`, background: P.rule }}>
          <div style={{ position: "absolute", left: 8 * g.K, top: (tall ? 10 : 6) * g.K, fontSize: (tall ? 31 : 25) * g.K, fontWeight: 500, lineHeight: 1, color: P.captions }}>{t.code}</div>
        </div>
      ))}
      {spec.legend && spec.legend.fall ? (
        <div style={{ position: "absolute", left: x0 + 6, top: gridTop + 5 * h + 10 * g.K, width: w - 10, fontSize: 19 * g.K, lineHeight: 1.2, color: P.ink }}>
          <div style={{ width: spec.fallScale ? w - 20 : 26 * g.K, height: (spec.fallScale ? 22 : 26) * g.K, background: spec.fallScale ? "linear-gradient(90deg, rgba(60,110,158,1), rgba(60,110,158,0.14))" : BLUE, marginBottom: 6 * g.K }} />
          {spec.legend.fall}
        </div>
      ) : null}
      {spec.legend ? (
        <div style={{ position: "absolute", left: x0 + 9 * w + 8, top: gridTop + 6 * h + 10 * g.K, width: 2 * w - 12, fontSize: 19 * g.K, lineHeight: 1.2, color: P.ink }}>
          <div style={{ width: 2 * w - 20, height: 22 * g.K, background: `linear-gradient(90deg, rgba(140,21,21,0.14), rgba(140,21,21,1))`, marginBottom: 6 * g.K }} />
          {spec.legend.rise}
        </div>
      ) : null}
      {spec.endWords ? (
        <Txt x={x0 + 9 * w + 8} y={gridTop + 5 * h + 12 * g.K} o={done} style={{ fontSize: 21 * g.K, fontWeight: 500, lineHeight: 1.22, color: P.ink, whiteSpace: "pre" }}>{spec.endWords.join("\n")}</Txt>
      ) : null}
    </Shell>
  );
};

export const PostFilm: React.FC<{ spec: FilmSpec }> = ({ spec }) => (spec.kind === "bars" ? <Bars spec={spec} /> : spec.kind === "two" ? <Two spec={spec} /> : spec.kind === "tiles" ? <Tiles spec={spec} /> : <Run spec={spec} />);
