"use client";
// Chain 1017 (session 49600): the first screen's picture. The week's exchanges of power between EIA's regions, playing by themselves,
// seen from close by the region the fact is about. Only that region's own ties are drawn: each a track as wide as the power crossing
// in that hour, points of light running along it the way the power runs (sparse and slow in a quiet hour, quick in a full one), each
// landing on the region at its own place. The region is inked from those places, as a printer would: fine hatching spreads from
// where each tie lands as far as the power it is carrying reaches (10 map units and 22 more for every thousand megawatts), its edge drawn as a compass
// would draw it, each tie's lines running the way that tie arrives, so where two reach the ink is crossed and dense. A quiet hour leaves the region
// nearly bare and a full one covers it. The figure beside it says how much. Along the foot of the picture lies the same figure through the whole week, as a curve the hour
// travels along, amber as far as the hour showing, with the hour written at the travelling line.
// The motion is CSS (dashed strokes whose offset a keyframe moves; widths, light and the travelling line ease from one hour to the
// next); the script only tells the picture which hour it is, 110 ms an hour, resting at the week's fullest hour and at its end (the week in about twenty seconds; the figure and the hour are written every third hour, so that they can be read), and stops when the picture is off the screen. With
// reduced motion asked for, the week's average stands still until the reader presses Play.
import { useCallback, useEffect, useMemo, useRef, useState, useSyncExternalStore, type CSSProperties } from "react";

export type WireLink = { a: string; b: string; abroad: boolean; from: number[]; to: number[]; mw: (number | null)[] };
export type WireRegion = { id: string; name: string; x: number; y: number; ground: string };
export type WireData = { outline: string; states: string; regions: WireRegion[]; links: WireLink[]; hours: string[]; home: string; homeName: string };

const W = 975, HOUR_MS = 110;
/** The figure and the hour are written every third hour; the player rests this many hours' time before it starts, at the week's fullest
 *  hour and at its end. */
const WRITE_EVERY = 3, REST_START = 7, REST_PEAK = 7, REST_END = 10;
/** The camera: a window of the map 440 units wide (the whole is 975), set so that the fact's region stands four fifths of the way across
 *  and two fifths of the way down, its northern edge and the tie from the north running off the top. The browser keeps the window's top
 *  right corner in place and cuts what a narrower screen cannot show. */
const BOX_W = 440, BOX_H = 195, AT_X = 0.8, AT_Y = 0.4;
/** How far short of the region's middle a tie lands, as a share of its length: each tie its own landing place. */
const LAND = 0.13;
const DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const NY = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", timeZoneName: "longOffset" });
/** EIA's hour, told on New York's clock, summer or winter, in three pieces (a phone shows the first and the last): "Tue", "22 Dec,", "6pm". */
function clock(iso: string): [string, string, string] {
  const t = new Date(iso), off = Number(/GMT([+-]\d\d)/.exec(NY.formatToParts(t).find((p) => p.type === "timeZoneName")!.value)?.[1] ?? -5), d = new Date(t.getTime() + off * 3600e3), h = d.getUTCHours();
  return [DAYS[d.getUTCDay()], `${d.getUTCDate()} ${MON[d.getUTCMonth()]},`, `${h % 12 === 0 ? 12 : h % 12}${h < 12 ? "am" : "pm"}`];
}

type P = [number, number];
const mix = (a: P, b: P, t: number): P => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
/** A pair's arc: a quadratic curve bowed to one side, and further out where it would pass close by a third region (as ../front/Lead.tsx
 *  bows it), then cut short of the fact's region, whichever end that is, so the tie lands at a place of its own. */
function arcOf(l: WireLink, others: P[], home: string): { d: string; land: P; from: P; turn: number } {
  const [x0, y0] = l.from, [x1, y1] = l.to, dx = x1 - x0, dy = y1 - y0, side = dx >= 0 ? 1 : -1;
  const near = (b: number) => Math.min(...others.filter(([x, y]) => Math.hypot(x - x0, y - y0) > 1 && Math.hypot(x - x1, y - y1) > 1).flatMap(([x, y]) => [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8].map((s) => { const u = 1 - s; return Math.hypot(u * u * x0 + 2 * u * s * ((x0 + x1) / 2 + side * dy * b) + s * s * x1 - x, u * u * y0 + 2 * u * s * ((y0 + y1) / 2 - side * dx * b) + s * s * y1 - y); })));
  const tries = [0.2, 0.34, -0.2, -0.34, 0.48], bow = l.abroad ? 0.06 : tries.find((b) => near(b) > 34) ?? tries.reduce((m, b) => (near(b) > near(m) ? b : m));
  let p0: P = [x0, y0], c: P = [(x0 + x1) / 2 + side * dy * bow, (y0 + y1) / 2 - side * dx * bow], p1: P = [x1, y1];
  if (l.b === home) { const t = 1 - LAND, q = mix(p0, c, t); p1 = mix(q, mix(c, p1, t), t); c = q; }
  else if (l.a === home) { const t = LAND, q = mix(c, p1, t); p0 = mix(mix(p0, c, t), q, t); c = q; }
  const f = (p: P) => `${p[0].toFixed(1)},${p[1].toFixed(1)}`;
  // the way the tie is heading where it lands, in degrees: its hatching runs that way
  const land = l.b === home ? p1 : p0;
  return { d: `M${f(p0)}Q${f(c)} ${f(p1)}`, land, from: l.b === home ? p0 : p1, turn: (Math.atan2(land[1] - c[1], land[0] - c[0]) * 180) / Math.PI };
}
/** A tie's track, in the map's units, from the megawatts crossing: 100 MW is a thread and 3,000 MW a band eight times as wide. */
const trackW = (mw: number) => 0.3 + (Math.abs(mw) / 1000) * 0.9;
/** The points of light on it: a little narrower than the track, never lost on a thread. */
const pointW = (mw: number) => 0.7 + (Math.abs(mw) / 1000) * 0.55;
const MINUS = String.fromCharCode(0x2212);
const whole = (v: number) => `${v < 0 ? MINUS : ""}${Math.abs(Math.round(v)).toLocaleString("en-US")}`;

const REDUCE = "(prefers-reduced-motion: reduce)";
const watch = (changed: () => void) => { const q = matchMedia(REDUCE); q.addEventListener("change", changed); return () => q.removeEventListener("change", changed); };

export function Wires({ data, weekWords }: { data: WireData; weekWords: string }) {
  const { regions, links, hours, home, homeName } = data, n = hours.length;
  /** The fact's region's own ties, which are all the picture draws. */
  const ties = useMemo(() => links.filter((l) => l.a === home || l.b === home), [links, home]);
  const arcs = useMemo(() => ties.map((l) => arcOf(l, regions.map((r): P => [r.x, r.y]), home)), [ties, regions, home]);
  const mean = useMemo(() => ties.map((l) => { const v = l.mw.filter((q): q is number => q !== null); return v.reduce((a, q) => a + q, 0) / (v.length || 1); }), [ties]);
  const top = useMemo(() => ties.map((l) => Math.max(1, ...l.mw.map((q) => Math.abs(q ?? 0)))), [ties]);
  /** What came into the fact's region in each hour, less what went out: the sum over its own ties (a tie's megawatts run from a to b). */
  const net = useMemo(() => hours.map((_, k) => ties.reduce((sum, l) => sum + (l.b === home ? l.mw[k] ?? 0 : -(l.mw[k] ?? 0)), 0)), [hours, ties, home]);
  const netMean = useMemo(() => net.reduce((a, v) => a + v, 0) / (n || 1), [net, n]);
  const lo = Math.min(...net), hi = Math.max(...net);
  /** Where an hour's figure stands between the week's least (0) and most (1). */
  const level = useCallback((v: number) => Math.max(0, Math.min(1, (v - lo) / (hi - lo || 1))), [lo, hi]);
  /** How far a tie's ink reaches into the region from its landing place, in the map's units: nothing when it carries nothing in. */
  const reachOf = useCallback((v: number, i: number) => { const into = ties[i].b === home ? v : -v; return `${(into <= 0 ? 0 : 10 + (into / 1000) * 22).toFixed(1)}px`; }, [ties, home]);
  /** The point where a tie lands, larger the nearer the tie is to its own fullest hour. */
  const nodeOf = useCallback((v: number, i: number) => `${(1 + 0.7 * Math.min(1, Math.abs(v) / top[i])).toFixed(2)}px`, [top]);
  const reduced = useSyncExternalStore(watch, () => matchMedia(REDUCE).matches, () => false);
  const [choice, setChoice] = useState<boolean | null>(null), playing = choice ?? !reduced;   // until the reader chooses, it plays unless less motion is asked for
  const hour = useRef(-1), root = useRef<HTMLElement>(null), lineEls = useRef<(SVGPathElement | null)[]>([]), slowEls = useRef<(SVGPathElement | null)[]>([]), fastEls = useRef<(SVGPathElement | null)[]>([]);
  const clockEl = useRef<HTMLSpanElement>(null), headEl = useRef<HTMLDivElement>(null), rangeEl = useRef<HTMLInputElement>(null), mwEl = useRef<SVGTextElement>(null), wayEl = useRef<SVGTextElement>(null);
  const homeEl = useRef<SVGPathElement>(null), lightEls = useRef<(SVGCircleElement | null)[]>([]), nodeEls = useRef<(SVGCircleElement | null)[]>([]), doneEl = useRef<HTMLDivElement>(null);

  /** Draw hour k of the week, or its average (-1); the figure and the hour are written only when asked (the player asks every third hour). */
  const show = useCallback((k: number, write = true) => {
    hour.current = k;
    ties.forEach((l, i) => {
      const v = k < 0 ? mean[i] : l.mw[k] ?? 0, none = Math.abs(v) < 40, full = Math.min(1, Math.abs(v) / top[i]), way = v >= 0 ? "normal" : "reverse";
      const a = lineEls.current[i], s = slowEls.current[i], f = fastEls.current[i];
      if (a) { a.style.strokeWidth = trackW(v).toFixed(2); a.style.opacity = none ? "0" : ""; }
      if (s) { s.style.strokeWidth = pointW(v).toFixed(2); s.style.opacity = none ? "0" : (1 - full * 0.85).toFixed(2); s.style.animationDirection = way; }
      if (f) { f.style.strokeWidth = pointW(v).toFixed(2); f.style.opacity = none ? "0" : (full * full).toFixed(2); f.style.animationDirection = way; }
      const light = lightEls.current[i];
      if (light) light.style.setProperty("r", reachOf(v, i));
      const node = nodeEls.current[i];
      if (node) node.style.setProperty("r", nodeOf(v, i));
    });
    const mean3: [string, string, string] = [weekWords.replace(/\s\S+$/, ""), /\S+$/.exec(weekWords)?.[0] ?? "", ""];
    const parts = k < 0 ? mean3 : clock(hours[k]), words = parts.filter(Boolean).join(" ");
    const kids = clockEl.current?.children, coming = k < 0 ? netMean : net[k], along = k < 0 ? 0 : (k / (n - 1)) * 100, lit = level(coming);
    if (write) {
      if (kids) parts.forEach((p, i) => { kids[i].textContent = p; });
      if (mwEl.current) mwEl.current.textContent = whole(Math.abs(coming));
      if (wayEl.current) wayEl.current.textContent = coming >= 0 ? "MW in" : "MW out";
    }
    if (homeEl.current) { homeEl.current.style.fillOpacity = (0.1 + 0.2 * lit).toFixed(3); homeEl.current.style.strokeOpacity = (0.3 + 0.7 * lit).toFixed(3); }
    if (doneEl.current) doneEl.current.style.clipPath = `inset(0 ${(k < 0 ? 100 : 100 - along).toFixed(2)}% 0 0)`;
    if (headEl.current) { headEl.current.style.transform = `translateX(${along}cqw)`; headEl.current.dataset.at = k < 0 ? "week" : along > 80 ? "late" : "early"; }
    if (rangeEl.current) { rangeEl.current.value = String(Math.max(0, k)); rangeEl.current.setAttribute("aria-valuetext", `${words}, ${whole(Math.abs(coming))} megawatts ${coming >= 0 ? "coming in" : "going out"}`); }
  }, [ties, mean, top, net, netMean, hours, n, weekWords, level, reachOf, nodeOf]);

  useEffect(() => {
    const el = root.current; if (!playing || !el) return;
    let seen = true;
    const io = new IntersectionObserver((e) => { seen = e[0].isIntersecting; el.dataset.seen = String(seen); });
    io.observe(el);
    const peak = net.indexOf(Math.max(...net));
    let rest = hour.current < 0 ? REST_START : 0;   // the first start waits for the fact's number to land
    const id = setInterval(() => {
      if (!seen || document.hidden) return;
      if (rest > 0) { rest--; return; }
      const k = (hour.current + 1) % n, stop = k === peak || k === n - 1;
      show(k, stop || k % WRITE_EVERY === 0);
      if (stop) rest = k === peak ? REST_PEAK : REST_END;
    }, HOUR_MS);
    return () => { clearInterval(id); io.disconnect(); };
  }, [playing, n, show, net]);

  // the week's curve: what was coming into the region, hour by hour, drawn between the week's own least and most
  const yOf = (v: number) => 94 - level(v) * 66;
  const line = useMemo(() => net.map((v, i) => `${i ? "L" : "M"}${((i / (n - 1)) * 1000).toFixed(1)},${yOf(v).toFixed(1)}`).join(""), [net, n, lo, hi]);   // eslint-disable-line react-hooks/exhaustive-deps
  const Curve = <svg viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true"><path d={`${line}V100H0Z`} className="hm-under" /><path d={line} className="hm-curve" /></svg>;
  const at = regions.find((r) => r.id === home), hx = at?.x ?? W / 2, hy = at?.y ?? 300, east = hx > W / 2;
  const x0 = Math.round(hx - AT_X * BOX_W), y0 = Math.round(hy - AT_Y * BOX_H);
  const lit0 = level(netMean), week3: [string, string] = [weekWords.replace(/\s\S+$/, ""), /\S+$/.exec(weekWords)?.[0] ?? ""];

  return (
    <figure ref={root} className="hm" data-playing={playing} data-asked={choice === true ? "1" : undefined}>
      <div className="hm-plane">
        <svg viewBox={`${x0} ${y0} ${BOX_W} ${BOX_H}`} preserveAspectRatio="xMaxYMin slice" role="img" aria-label={`Map of the power crossing into ${homeName} from its neighbours, ${weekWords}.`}>
          <defs>
            {arcs.map((a, i) => { const turn = a.turn - 90 + (i > 0 && Math.abs(((((a.turn - arcs[0].turn) % 180) + 180) % 180) - 90) > 65 ? 60 : 0); return <pattern key={i} id={`hm-hatch-${i}`} patternUnits="userSpaceOnUse" width="1.150" height="1.150" patternTransform={`rotate(${turn.toFixed(1)})`}><line x1="0" y1="0" x2="0" y2="1.150" className="hm-ink" /></pattern>; })}
            {at && <clipPath id="hm-home-clip"><path d={at.ground} clipRule="evenodd" /></clipPath>}
          </defs>
          {regions.map((r) => (r.id === home ? null : <path key={r.id} d={r.ground} fillRule="evenodd" className="hm-ground" />))}
          {at && <path ref={homeEl} d={at.ground} fillRule="evenodd" className="hm-ground hm-home" style={{ fillOpacity: (0.1 + 0.2 * lit0).toFixed(3), strokeOpacity: (0.3 + 0.7 * lit0).toFixed(3) }} />}
          {at && <g clipPath="url(#hm-home-clip)">{arcs.map((a, i) => <circle key={`l${i}`} ref={(el) => { lightEls.current[i] = el; }} cx={a.land[0].toFixed(1)} cy={a.land[1].toFixed(1)} className="hm-reach" fill={`url(#hm-hatch-${i})`} style={{ r: reachOf(mean[i], i) } as CSSProperties} />)}</g>}
          <path d={data.states} className="hm-states" /><path d={data.outline} className="hm-outline" />
          {ties.map((l, i) => <path key={`a${l.a}${l.b}`} ref={(el) => { lineEls.current[i] = el; }} d={arcs[i].d} className="hm-line" style={{ strokeWidth: trackW(mean[i]).toFixed(2), opacity: Math.abs(mean[i]) < 40 ? 0 : undefined }} />)}
          {ties.map((l, i) => { const full = Math.min(1, Math.abs(mean[i]) / top[i]), none = Math.abs(mean[i]) < 40, way = mean[i] >= 0 ? "normal" : "reverse"; return (
            <g key={`d${l.a}${l.b}`}>
              <path ref={(el) => { slowEls.current[i] = el; }} d={arcs[i].d} className="hm-dots hm-slow" style={{ strokeWidth: pointW(mean[i]).toFixed(2), opacity: none ? 0 : Number((1 - full * 0.85).toFixed(2)), animationDirection: way }} />
              <path ref={(el) => { fastEls.current[i] = el; }} d={arcs[i].d} className="hm-dots hm-fast" style={{ strokeWidth: pointW(mean[i]).toFixed(2), opacity: none ? 0 : Number((full * full).toFixed(2)), animationDirection: way }} />
            </g>
          ); })}
          {arcs.map((a, i) => <circle key={`f${i}`} className="hm-from" cx={a.from[0].toFixed(1)} cy={a.from[1].toFixed(1)} r="1.300" />)}
          {arcs.map((a, i) => <circle key={`n${i}`} ref={(el) => { nodeEls.current[i] = el; }} className="hm-node" cx={a.land[0].toFixed(1)} cy={a.land[1].toFixed(1)} style={{ r: nodeOf(mean[i], i) } as CSSProperties} />)}
          {at && (
            <g className="hm-tag" transform={`translate(${at.x + (east ? 30 : -92)} ${at.y + 6})`}>
              <text ref={mwEl} className="hm-now" x="30" y="13.500" textAnchor="end" suppressHydrationWarning>{whole(Math.abs(netMean))}</text>
              <text ref={wayEl} className="hm-unit" x="32" y="13.500" suppressHydrationWarning>{netMean >= 0 ? "MW in" : "MW out"}</text>
            </g>
          )}
        </svg>
      </div>
      <figcaption className="hm-week">
        <div className="hm-track">
          {Curve}
          <div ref={doneEl} className="hm-done" aria-hidden="true" style={{ clipPath: "inset(0 100% 0 0)" }}>{Curve}</div>
          {/* the week's most and least, written at their own places on the curve: its scale */}
          {[net.indexOf(hi), net.indexOf(lo)].map((k, j) => <b key={j} className={`hm-ext hm-ext-${j ? "lo" : "hi"}`} style={{ left: `${((k / (n - 1)) * 100).toFixed(2)}%`, top: `${yOf(net[k]).toFixed(1)}%` }}>{whole(net[k])}</b>)}
          <div ref={headEl} className="hm-head" data-at="week">
            <p className="hm-clock"><span ref={clockEl} suppressHydrationWarning><span>{week3[0]}</span> <span className="hm-date">{week3[1]}</span> <span /></span> <abbr title="Eastern time, the clock EIA's hours are told on">ET</abbr></p>
          </div>
          <input ref={rangeEl} type="range" min={0} max={n - 1} step={1} defaultValue={0} aria-label="Hour of the week" onInput={(e) => { setChoice(false); show(Number(e.currentTarget.value)); }} />
        </div>
        <button type="button" className="hm-play" aria-label={playing ? "Pause the week" : "Play the week"} onClick={() => { if (playing) setChoice(false); else { if (hour.current < 0 || hour.current >= n - 1) show(0); setChoice(true); } }}>
          <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true">{playing ? <path d="M5 3h3.500v14H5zM11.500 3H15v14h-3.500z" /> : <path d="M5 2.500 17 10 5 17.500z" />}</svg>
        </button>
      </figcaption>
    </figure>
  );
}
