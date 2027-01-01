// Chain 1017 (session 49600): a card's one picture, drawn from its finding's own figures. The marks are an SVG that stretches to its
// plate (strokes keep their width); the few figures beside them are HTML, so no letter is ever stretched. Colours come from the plate:
// --pm the marks, --ph the one that matters, --pd the quiet ones. On the front page a picture draws itself as it comes up the screen
// (home.css, tied to the scroll); a picture with no time under it still keeps an empty line there, so a row's sentences start level.
import type { Chart, Fmt, Point } from "@/components/research/motion/types";
import { say, type Pic } from "./pic";

const W = 100, H = 60, TOP = 6, BOT = 57;
const f2 = (v: number) => v.toFixed(2);

function Ends({ a, b }: { a: [string, string]; b: [string, string] }) {
  return <p className="hp-ends"><span>{a[0]} <b>{a[1]}</b></span><span>{b[0]} <b>{b[1]}</b></span></p>;
}
/** A figure beside the plot, at the height of the mark it belongs to: to the left of the plot's first point or to the right of its last. */
function Tag({ side, y, children }: { side: "l" | "r"; y: number; children: React.ReactNode }) {
  return <b className={`p-tag p-tag-${side}`} style={{ top: `${(y / H) * 100}%` }}>{children}</b>;
}
/** The two ends of the plot's time, under it. */
function Axis({ a, b }: { a: string; b: string }) {
  return <p className="hp-axis"><span>{a}</span><span>{b}</span></p>;
}
const Svg = ({ children }: { children: React.ReactNode }) => <svg viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="none" aria-hidden="true" focusable="false">{children}</svg>;

/** Points over time: a line, an area under it, columns or stairs. */
function Series({ kind, points, fmt, zero }: { kind: "line" | "area" | "columns" | "stairs"; points: Point[]; fmt: Fmt; zero?: boolean }) {
  const v = points.map((p) => p.value), n = v.length, hi = Math.max(...v), floor = kind === "line" && !zero ? Math.min(...v) - (hi - Math.min(...v)) * 0.12 : Math.min(0, ...v);
  const y = (q: number) => BOT - ((q - floor) / (hi - floor || 1)) * (BOT - TOP), x = (i: number) => (n === 1 ? W / 2 : (i / (n - 1)) * W);
  const last = points[n - 1], first = points[0];
  let marks: React.ReactNode;
  if (kind === "columns") { const band = W / n; marks = v.map((q, i) => <rect key={i} x={f2(i * band + band * 0.14)} width={f2(band * 0.72)} y={f2(y(q))} height={f2(BOT - y(q))} className={i === n - 1 ? "p-hot" : "p-fill"} />); }
  else if (kind === "stairs") { const band = W / n, d = v.map((q, i) => `${i ? "V" : `M0,${f2(y(q))}V`}${f2(y(q))}H${f2((i + 1) * band)}`).join(""); marks = <><path d={`${d}V${BOT}H0Z`} className="p-wash" /><path d={d} className="p-line p-draw" pathLength={1} /></>; }
  else { const d = v.map((q, i) => `${i ? "L" : "M"}${f2(x(i))},${f2(y(q))}`).join(""); marks = <>{(kind === "area" || zero) && <path d={`${d}V${BOT}H0Z`} className="p-wash" />}<path d={d} className="p-line p-draw" pathLength={1} /></>; }
  return (
    <>
      <div className="hp-plot hp-gut"><Svg><line x1="0" x2={W} y1={BOT} y2={BOT} className="p-base" />{marks}</Svg>{kind !== "columns" && kind !== "stairs" && <i className="p-dot" style={{ left: "100%", top: `${(y(last.value) / H) * 100}%` }} />}
        <Tag side="l" y={y(first.value)}>{say(first.value, fmt)}</Tag><Tag side="r" y={y(last.value)}>{say(last.value, fmt)}</Tag>
        {/* a line measured from zero says so at its foot: the air under it is part of the figure, not an empty box */}
        {zero && kind === "line" && floor === 0 && y(first.value) < BOT * 0.7 && <Tag side="l" y={BOT}>0</Tag>}</div>
      <Axis a={first.label} b={last.label} />
    </>
  );
}

/** Ranked bars: the first four rows, each a rule as long as its figure with the figure at its tip, the marked one in the plate's
 *  strong colour. */
function Bars({ c }: { c: Extract<Chart, { type: "bars" }> }) {
  const rows = c.rows.slice(0, 4), top = Math.max(...rows.map((r) => r.value));
  return <ol className="hp-bars">{rows.map((r) => <li key={r.label} className={r.label === c.mark ? "b-hot" : undefined}><span>{r.label}</span><i style={{ "--w": (r.value / top).toFixed(4) } as React.CSSProperties}><i /><b>{say(r.value, c.fmt)}</b></i></li>)}</ol>;
}

function Slope({ c }: { c: Extract<Chart, { type: "slope" }> }) {
  const all = c.rows.flatMap((r) => [r.a, r.b]), lo = Math.min(...all), hi = Math.max(...all), y = (q: number) => BOT - ((q - lo) / (hi - lo || 1)) * (BOT - TOP);
  const hot = c.rows.find((r) => r.label === c.mark) ?? c.rows[0];
  // each line's name at its end, set apart where the ends crowd (shown only where the plot is tall and has the room: home.css)
  const GAP = (BOT - TOP) * 0.047, ends = [...c.rows].sort((p, q) => y(p.b) - y(q.b));
  // pushed down from the top and pushed up from the foot, then the two halved: each name as near its own line's end as its neighbours allow
  const down = ends.reduce<number[]>((out, r) => [...out, Math.max(y(r.b), out.length ? out[out.length - 1] + GAP : -Infinity)], []);
  const up = ends.reduceRight<number[]>((out, r) => [Math.min(y(r.b), out.length ? out[0] - GAP : Infinity), ...out], []);
  const names = ends.map((r, i) => ({ label: r.label, end: y(r.b), at: (down[i] + up[i]) / 2 }));
  return (
    <>
      <div className="hp-plot hp-gut"><Svg>{c.rows.filter((r) => r !== hot).map((r) => <line key={r.label} x1="0" x2={W} y1={f2(y(r.a))} y2={f2(y(r.b))} className="p-thin" />)}<line x1="0" x2={W} y1={f2(y(hot.a))} y2={f2(y(hot.b))} className="p-line p-hotline" /></Svg><i className="p-dot" style={{ left: "0%", top: `${(y(hot.a) / H) * 100}%` }} /><i className="p-dot" style={{ left: "100%", top: `${(y(hot.b) / H) * 100}%` }} />
        <Tag side="l" y={y(hot.a)}>{say(hot.a, c.fmt)}</Tag><Tag side="r" y={y(hot.b)}>{say(hot.b, c.fmt)}</Tag>
        <svg className="p-leads" viewBox={`0 0 10 ${H}`} preserveAspectRatio="none" aria-hidden="true" focusable="false">{names.filter((m) => m.label !== hot.label).map((m) => <line key={m.label} x1="0" x2="10" y1={f2(m.end)} y2={f2(m.at)} />)}</svg>
        {names.map((m) => <b key={m.label} className={`p-name${m.label === hot.label ? " p-name-hot" : ""}`} style={{ top: `${(m.at / H) * 100}%` }}>{m.label}</b>)}</div>
      <Axis a={c.left} b={c.right} />
    </>
  );
}

function Ribbon({ c }: { c: Extract<Chart, { type: "ribbon" }> }) {
  const n = c.x.length, hi = Math.max(...c.upper.values, ...c.lower.values), y = (q: number) => BOT - (q / (hi || 1)) * (BOT - TOP), x = (i: number) => (i / (n - 1)) * W;
  const up = c.upper.values.map((q, i) => `${i ? "L" : "M"}${f2(x(i))},${f2(y(q))}`).join(""), down = c.lower.values.map((q, i) => `${i ? "L" : "M"}${f2(x(i))},${f2(y(q))}`).join("");
  const back = [...c.lower.values].map((q, i) => `L${f2(x(i))},${f2(y(q))}`).reverse().join("");
  const gap = (i: number) => c.upper.values[i] - c.lower.values[i];
  return (
    <>
      <div className="hp-plot hp-gut"><Svg><line x1="0" x2={W} y1={BOT} y2={BOT} className="p-base" /><path d={`${up}${back}Z`} className="p-gap" /><path d={down} className="p-second" /><path d={up} className="p-line p-draw" pathLength={1} /></Svg>
        <Tag side="l" y={y((c.upper.values[0] + c.lower.values[0]) / 2)}>{say(gap(0), c.fmt)}</Tag><Tag side="r" y={y((c.upper.values[n - 1] + c.lower.values[n - 1]) / 2)}>{say(gap(n - 1), c.fmt)}</Tag></div>
      <Axis a={c.x[0]} b={c.x[n - 1]} />
    </>
  );
}

function Diverging({ c }: { c: Extract<Chart, { type: "diverging" }> }) {
  const rows = [...c.rows].sort((a, b) => b.value - a.value), far = Math.max(...rows.map((r) => Math.abs(r.value))), band = (BOT - TOP) / rows.length;
  const top = rows[0], low = rows[rows.length - 1];
  return (
    <>
      <div className="hp-plot"><Svg><line x1={W / 2} x2={W / 2} y1={TOP - 2} y2={BOT + 1} className="p-base" />{rows.map((r, i) => { const w = (Math.abs(r.value) / far) * (W / 2); const hot = r === top || r === low, h = band * (hot ? 0.68 : 0.2); return <rect key={r.label} x={f2(r.value >= 0 ? W / 2 : W / 2 - w)} width={f2(w)} y={f2(TOP + i * band + (band - h) / 2)} height={f2(h)} className={hot ? "p-hot" : "p-fill"} />; })}</Svg>
        {/* every bar is named at the axis, on the side its bar does not run to; the two that matter carry their figures, written as the
            sentence writes them (which way a bar runs is the sign) */}
        {rows.map((r, i) => (r === top || r === low ? null : <span key={r.label} className={`p-row p-row-${r.value >= 0 ? "l" : "r"}`} style={{ top: `${((TOP + (i + 0.5) * band) / H) * 100}%` }}>{r.label}</span>))}
        <span className="p-side p-side-l" style={{ top: `${((TOP + band * 0.5) / H) * 100}%` }}>{top.label} <b>{say(Math.abs(top.value), c.fmt)}</b></span>
        <span className="p-side p-side-r" style={{ top: `${((TOP + (rows.length - 0.5) * band) / H) * 100}%` }}>{low.label} <b>{say(Math.abs(low.value), c.fmt)}</b></span></div>
      <p className="hp-axis" aria-hidden="true" />
    </>
  );
}

/** A hundred squares: the share now in the strong colour, of which the share at the start is outlined. */
function Grid100({ c }: { c: Extract<Chart, { type: "grid100" }> }) {
  const first = c.steps[0], last = c.steps[c.steps.length - 1], now = Math.round(last.value), then = Math.round(first.value);
  return (
    <>
      <div className="hp-plot hp-hundred" aria-hidden="true">{Array.from({ length: 100 }, (_, i) => <i key={i} className={i < Math.min(now, then) ? "g-both" : i < now ? "g-now" : i < then ? "g-then" : undefined} />)}</div>
      <Ends a={[first.label, say(first.value, c.fmt)]} b={[last.label, say(last.value, c.fmt)]} />
    </>
  );
}

function Stack({ c }: { c: Extract<Chart, { type: "stack" }> }) {
  const n = c.x.length, x = (i: number) => (i / (n - 1)) * W, total = c.x.map((_, i) => c.series.reduce((a, s) => a + s.values[i], 0));
  const order = [...c.series].sort((a, b) => Number(b.name === c.mark) - Number(a.name === c.mark)), under = c.x.map(() => 0);
  const layers = order.map((s) => {
    const lo = [...under], hi = s.values.map((q, i) => (under[i] += q));
    const y = (q: number, i: number) => BOT - (q / (total[i] || 1)) * (BOT - TOP);
    return { name: s.name, d: `${hi.map((q, i) => `${i ? "L" : "M"}${f2(x(i))},${f2(y(q, i))}`).join("")}${lo.map((q, i) => `L${f2(x(i))},${f2(y(q, i))}`).reverse().join("")}Z` };
  });
  const hot = c.series.find((s) => s.name === c.mark) ?? c.series[0];
  return (
    <>
      <div className="hp-plot hp-gut"><Svg>{layers.map((l, i) => <path key={l.name} d={l.d} className={l.name === hot.name ? "p-hot" : `p-layer p-l${i % 4}`} />)}</Svg>
        <Tag side="l" y={BOT - (hot.values[0] / (total[0] || 1)) * (BOT - TOP)}>{say(hot.values[0], c.fmt)}</Tag><Tag side="r" y={BOT - (hot.values[n - 1] / (total[n - 1] || 1)) * (BOT - TOP)}>{say(hot.values[n - 1], c.fmt)}</Tag></div>
      <Axis a={c.x[0]} b={c.x[n - 1]} />
    </>
  );
}

export function Picture({ pic }: { pic: Pic }) {
  switch (pic.type) {
    case "line": return <Series kind="line" points={pic.points} fmt={pic.fmt} zero={pic.zero} />;
    case "area": return <Series kind="area" points={pic.points} fmt={pic.fmt} />;
    case "columns": return <Series kind="columns" points={pic.points} fmt={pic.fmt} />;
    case "stairs": return <Series kind="stairs" points={pic.points} fmt={pic.fmt} />;
    case "bars": return <Bars c={pic} />;
    case "slope": return <Slope c={pic} />;
    case "ribbon": return <Ribbon c={pic} />;
    case "diverging": return <Diverging c={pic} />;
    case "grid100": return <Grid100 c={pic} />;
    case "stack": return <Stack c={pic} />;
    default: return null;
  }
}
