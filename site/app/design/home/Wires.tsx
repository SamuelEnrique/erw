"use client";
// Chain 1017 (session 49600): the first screen's picture. The week's exchanges of power between EIA's regions, playing by themselves,
// seen from close by the region the fact is about. Only that region's own ties are drawn: each a track as wide as the power crossing
// in that hour, points of light running along it the way the power runs (sparse and slow in a quiet hour, quick in a full one), each
// landing on the region at its own place, and named where it sets out. The region is inked as a printer inks a tone: fine hatching
// over the whole of it, its lines as heavy as the part of the region's demand that came in over its ties in that hour, so the inked
// part of its ground is that share (over the whole week, the fact's own). No part of the region is marked out: the tone says how
// much, never where. The map is the whole country's, turned until north stands upright at the region.
// Along the foot of the picture lies what was coming in through the whole week, as a curve the hour
// travels along, amber as far as the hour showing, with the hour and its megawatts written at the travelling line.
// The motion is CSS (dashed strokes whose offset a keyframe moves; widths, light and the travelling line ease from one hour to the
// next); the script only tells the picture which hour it is, 110 ms an hour, resting at the week's fullest and emptiest hours and at its end (the week in about twenty seconds; the figure and the hour are written every third hour, so that they can be read), and stops when the picture is off the screen. With
// reduced motion asked for, the week's average stands still until the reader presses Play.
import { useCallback, useEffect, useMemo, useRef, useState, useSyncExternalStore, type CSSProperties } from "react";

export type WireLink = { a: string; b: string; aName: string; bName: string; abroad: boolean; from: number[]; to: number[]; mw: (number | null)[] };
export type WireRegion = { id: string; name: string; x: number; y: number; ground: string };
export type WireData = { outline: string; states: string; regions: WireRegion[]; links: WireLink[]; hours: string[]; home: string; homeName: string; demand: (number | null)[] };

const W = 975, HOUR_MS = 110;
/** The figure and the hour are written every third hour; the player rests this many hours' time before it starts, at the week's fullest
 *  and emptiest hours and at its end. */
const WRITE_EVERY = 3, REST_START = 7, REST_PEAK = 7, REST_END = 10;
/** The camera. The map is the whole country's on one cone (the Albers the site's maps use: every meridian runs to one point far above
 *  the map, 1,389 units over its top edge at this size), so north leans at its edges: fifteen degrees in New England. The picture is
 *  turned about the fact's region until north there stands upright, as a map of that region alone would be drawn. The window is then
 *  cut to the region and the places its ties set out from: they fill the top FILL of its height, with room over them for a name and
 *  beside them for the margin. The browser keeps the window's top right corner in place and cuts what a narrower screen cannot show. */
const APEX_Y = -1389, BOX_RATIO = 1.95, FILL = 0.72, ROOM_TOP = 18, ROOM_SIDE = 15;
/** The hatching's lines lie this far apart, in the map's units: a line as wide as a share of it inks that share of the ground. */
const PITCH = 2.2;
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
/** A tie's band, in the map's units, as wide as the megawatts crossing: 100 MW is a thread, 2,000 MW a band ten times as wide. */
const trackW = (mw: number) => 0.35 + (Math.abs(mw) / 1000) * 1.6;
/** The points of light on it: a little narrower than the track, never lost on a thread. */
const pointW = (mw: number) => 0.7 + (Math.abs(mw) / 1000) * 0.5;
const MINUS = String.fromCharCode(0x2212);
const whole = (v: number) => `${v < 0 ? MINUS : ""}${Math.abs(Math.round(v)).toLocaleString("en-US")}`;

/** A region's outline as rings of points (its path holds only M, L and Z). */
const ringsOf = (d: string): P[][] => d.split("M").filter(Boolean).map((s) => [...s.matchAll(/(-?[\d.]+),(-?[\d.]+)/g)].map((m): P => [Number(m[1]), Number(m[2])])).filter((r) => r.length > 2);

const REDUCE = "(prefers-reduced-motion: reduce)";
const watch = (changed: () => void) => { const q = matchMedia(REDUCE); q.addEventListener("change", changed); return () => q.removeEventListener("change", changed); };

export function Wires({ data, weekWords }: { data: WireData; weekWords: string }) {
  const { regions, links, hours, home, homeName, demand } = data, n = hours.length, at = regions.find((r) => r.id === home);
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
  /** The part of the region's demand that came in over its ties: hour by hour, and over the whole week (the fact's own share). */
  const share = useMemo(() => net.map((v, k) => (demand[k] ? v / (demand[k] as number) : 0)), [net, demand]);
  const shareMean = useMemo(() => net.reduce((a, v) => a + v, 0) / (demand.reduce<number>((a, v) => a + (v ?? 0), 0) || 1), [net, demand]);
  /** The way the power travels into the region: its ties' headings where they land, each weighed by what it brought in over the week.
   *  The hatching's lines run that way. */
  const heading = useMemo(() => {
    const sum = arcs.reduce<P>((s, a, i) => { const into = Math.max(0, ties[i].b === home ? mean[i] : -mean[i]), rad = (a.turn * Math.PI) / 180; return [s[0] + Math.cos(rad) * into, s[1] + Math.sin(rad) * into]; }, [0, 0]);
    return Math.hypot(sum[0], sum[1]) > 1 ? (Math.atan2(sum[1], sum[0]) * 180) / Math.PI : 90;
  }, [arcs, ties, mean, home]);
  /** How heavy the hatching's lines are in hour k (or over the week, -1): the share of demand that came in, of the lines' pitch. */
  const inkOf = useCallback((k: number) => `${(Math.max(0, Math.min(0.9, k < 0 ? shareMean : share[k])) * PITCH).toFixed(3)}px`, [share, shareMean]);
  /** The point where a tie lands, larger the nearer the tie is to its own fullest hour. */
  const nodeOf = useCallback((v: number, i: number) => `${(1 + 0.7 * Math.min(1, Math.abs(v) / top[i])).toFixed(2)}px`, [top]);
  const reduced = useSyncExternalStore(watch, () => matchMedia(REDUCE).matches, () => false);
  const [choice, setChoice] = useState<boolean | null>(null), playing = choice ?? !reduced;   // until the reader chooses, it plays unless less motion is asked for
  const hour = useRef(-1), root = useRef<HTMLElement>(null), lineEls = useRef<(SVGPathElement | null)[]>([]), slowEls = useRef<(SVGPathElement | null)[]>([]), fastEls = useRef<(SVGPathElement | null)[]>([]);
  const clockEl = useRef<HTMLSpanElement>(null), headEl = useRef<HTMLDivElement>(null), rangeEl = useRef<HTMLInputElement>(null), mwEl = useRef<HTMLElement>(null), wayEl = useRef<HTMLSpanElement>(null);
  const inkEl = useRef<SVGLineElement>(null), nodeEls = useRef<(SVGCircleElement | null)[]>([]), doneEl = useRef<HTMLDivElement>(null);

  /** Draw hour k of the week, or its average (-1); the figure and the hour are written only when asked (the player asks every third hour). */
  const show = useCallback((k: number, write = true) => {
    hour.current = k;
    ties.forEach((l, i) => {
      const v = k < 0 ? mean[i] : l.mw[k] ?? 0, none = Math.abs(v) < 40, full = Math.min(1, Math.abs(v) / top[i]), way = v >= 0 ? "normal" : "reverse";
      const a = lineEls.current[i], s = slowEls.current[i], f = fastEls.current[i];
      if (a) { a.style.strokeWidth = trackW(v).toFixed(2); a.style.opacity = none ? "0" : ""; }
      if (s) { s.style.strokeWidth = pointW(v).toFixed(2); s.style.opacity = none ? "0" : (1 - full * 0.85).toFixed(2); s.style.animationDirection = way; }
      if (f) { f.style.strokeWidth = pointW(v).toFixed(2); f.style.opacity = none ? "0" : (full * full).toFixed(2); f.style.animationDirection = way; }
      const node = nodeEls.current[i];
      if (node) node.style.setProperty("r", nodeOf(v, i));
    });
    const mean3: [string, string, string] = [weekWords.replace(/\s\S+$/, ""), /\S+$/.exec(weekWords)?.[0] ?? "", ""];
    const parts = k < 0 ? mean3 : clock(hours[k]), words = parts.filter(Boolean).join(" ");
    const kids = clockEl.current?.children, coming = k < 0 ? netMean : net[k], along = k < 0 ? 0 : (k / (n - 1)) * 100;
    if (write) {
      if (kids) parts.forEach((p, i) => { kids[i].textContent = p; });
      if (mwEl.current) mwEl.current.textContent = whole(Math.abs(coming));
      if (wayEl.current) wayEl.current.textContent = coming >= 0 ? "MW in" : "MW out";
      rangeEl.current?.setAttribute("aria-valuetext", `${words}, ${whole(Math.abs(coming))} megawatts ${coming >= 0 ? "coming in" : "going out"}`);
    }
    if (inkEl.current) inkEl.current.style.strokeWidth = inkOf(k);
    if (doneEl.current) doneEl.current.style.clipPath = `inset(0 ${(k < 0 ? 100 : 100 - along).toFixed(2)}% 0 0)`;
    if (headEl.current) { headEl.current.style.transform = `translateX(${along}cqw)`; headEl.current.style.setProperty("--along", String(along)); headEl.current.dataset.at = k < 0 ? "week" : along > 80 ? "late" : "early"; }
    if (rangeEl.current) rangeEl.current.value = String(Math.max(0, k));
  }, [ties, mean, top, net, netMean, hours, n, weekWords, nodeOf, inkOf]);

  useEffect(() => {
    const el = root.current; if (!playing || !el) return;
    let seen = true;
    const io = new IntersectionObserver((e) => { seen = e[0].isIntersecting; el.dataset.seen = String(seen); });
    io.observe(el);
    const peak = net.indexOf(Math.max(...net)), trough = net.indexOf(Math.min(...net));
    let rest = hour.current < 0 ? REST_START : 0;   // the first start waits for the fact's number to land
    const id = setInterval(() => {
      if (!seen || document.hidden) return;
      if (rest > 0) { rest--; return; }
      const k = (hour.current + 1) % n, stop = k === peak || k === trough || k === n - 1;
      show(k, stop || k % WRITE_EVERY === 0);
      if (stop) rest = k === n - 1 ? REST_END : REST_PEAK;
    }, HOUR_MS);
    return () => { clearInterval(id); io.disconnect(); };
  }, [playing, n, show, net]);

  // the week's curve: what was coming into the region, hour by hour, drawn between the week's own least and most
  const yOf = (v: number) => 94 - level(v) * 66;
  const line = useMemo(() => net.map((v, i) => `${i ? "L" : "M"}${((i / (n - 1)) * 1000).toFixed(1)},${yOf(v).toFixed(1)}`).join(""), [net, n, lo, hi]);   // eslint-disable-line react-hooks/exhaustive-deps
  const Curve = <svg viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true"><path d={`${line}V100H0Z`} className="hm-under" /><path d={line} className="hm-curve" /></svg>;
  const hx = at?.x ?? W / 2, hy = at?.y ?? 300, tilt = (Math.atan2(hx - W / 2, hy - APEX_Y) * 180) / Math.PI;
  /** A place on the map where it stands once the picture is turned upright about the region. */
  const turned = (p: P): P => { const r = (tilt * Math.PI) / 180, dx = p[0] - hx, dy = p[1] - hy; return [hx + dx * Math.cos(r) - dy * Math.sin(r), hy + dx * Math.sin(r) + dy * Math.cos(r)]; };
  const shown = [...(at ? ringsOf(at.ground).flat() : [[hx, hy] as P]), ...arcs.map((a) => a.from)].map(turned);
  const y0 = Math.min(...shown.map((p) => p[1])) - ROOM_TOP, BOX_H = (Math.max(...shown.map((p) => p[1])) - y0) / FILL, BOX_W = BOX_H * BOX_RATIO, x0 = Math.max(...shown.map((p) => p[0])) + ROOM_SIDE - BOX_W;
  const week3: [string, string] = [weekWords.replace(/\s\S+$/, ""), /\S+$/.exec(weekWords)?.[0] ?? ""];

  return (
    <figure ref={root} className="hm" data-playing={playing} data-asked={choice === true ? "1" : undefined}>
      <div className="hm-plane">
        <svg viewBox={`${x0.toFixed(1)} ${y0.toFixed(1)} ${BOX_W.toFixed(1)} ${BOX_H.toFixed(1)}`} preserveAspectRatio="xMaxYMin slice" role="img" aria-label={`Map of the power crossing into ${homeName} from its neighbours, ${weekWords}.`}>
          <defs>
            {/* the hatching: lines that run the way the power travels, as heavy as the share of demand that came in */}
            <pattern id="hm-hatch" patternUnits="userSpaceOnUse" width={PITCH} height={PITCH} patternTransform={`rotate(${heading.toFixed(1)})`}><line ref={inkEl} x1="0" y1={PITCH / 2} x2={PITCH} y2={PITCH / 2} className="hm-ink" style={{ strokeWidth: inkOf(-1) }} /></pattern>
            {/* the states' borders are drawn from another file than the regions' grounds, and the two do not meet along a coast: near the
                fact's region's own edge they are left out, so that it has one outline */}
            {at && <mask id="hm-far" maskUnits="userSpaceOnUse" x="0" y="0" width={W} height="620"><rect width={W} height="620" fill="#fff" /><path d={at.ground} fill="none" stroke="#000" strokeWidth="3.400" strokeLinejoin="round" /></mask>}
          </defs>
          <g transform={`rotate(${tilt.toFixed(2)} ${hx} ${hy})`}>
            {regions.map((r) => (r.id === home ? null : <path key={r.id} d={r.ground} fillRule="evenodd" className="hm-ground" />))}
            {at && <path d={at.ground} fillRule="evenodd" className="hm-ground hm-home" />}
            {at && <path d={at.ground} fillRule="evenodd" className="hm-inked" fill="url(#hm-hatch)" />}
            <path d={data.states} className="hm-states" mask={at ? "url(#hm-far)" : undefined} />
            {at && <path d={at.ground} className="hm-coast" />}
            {ties.map((l, i) => <path key={`a${l.a}${l.b}`} ref={(el) => { lineEls.current[i] = el; }} d={arcs[i].d} className="hm-line" style={{ strokeWidth: trackW(mean[i]).toFixed(2), opacity: Math.abs(mean[i]) < 40 ? 0 : undefined }} />)}
            {ties.map((l, i) => { const full = Math.min(1, Math.abs(mean[i]) / top[i]), none = Math.abs(mean[i]) < 40, way = mean[i] >= 0 ? "normal" : "reverse"; return (
              <g key={`d${l.a}${l.b}`}>
                <path ref={(el) => { slowEls.current[i] = el; }} d={arcs[i].d} className="hm-dots hm-slow" style={{ strokeWidth: pointW(mean[i]).toFixed(2), opacity: none ? 0 : Number((1 - full * 0.85).toFixed(2)), animationDirection: way }} />
                <path ref={(el) => { fastEls.current[i] = el; }} d={arcs[i].d} className="hm-dots hm-fast" style={{ strokeWidth: pointW(mean[i]).toFixed(2), opacity: none ? 0 : Number((full * full).toFixed(2)), animationDirection: way }} />
              </g>
            ); })}
            {arcs.map((a, i) => <circle key={`f${i}`} className="hm-from" cx={a.from[0].toFixed(1)} cy={a.from[1].toFixed(1)} r="1.300" />)}
            {arcs.map((a, i) => <circle key={`n${i}`} ref={(el) => { nodeEls.current[i] = el; }} className="hm-node" cx={a.land[0].toFixed(1)} cy={a.land[1].toFixed(1)} style={{ r: nodeOf(mean[i], i) } as CSSProperties} />)}
          </g>
          {/* each tie's neighbour, named where the tie sets out (outside the turned picture, so the names stand level) */}
          {arcs.map((a, i) => { const p = turned(a.from), left = p[0] < hx; return <text key={`t${i}`} className="hm-tie" x={(p[0] + (left ? -3.4 : 3.4)).toFixed(1)} y={(p[1] + 1.35).toFixed(1)} textAnchor={left ? "end" : "start"}>{ties[i].b === home ? ties[i].aName : ties[i].bName}</text>; })}
        </svg>
      </div>
      <figcaption className="hm-week">
        <div className="hm-track">
          {Curve}
          <div ref={doneEl} className="hm-done" aria-hidden="true" style={{ clipPath: "inset(0 100% 0 0)" }}>{Curve}</div>
          {/* a tick at each midnight, Eastern time: the week's seven days */}
          {hours.map((h, k) => (k > 0 && clock(h)[2] === "12am" ? <i key={k} className="hm-day" style={{ left: `${((k / (n - 1)) * 100).toFixed(2)}%` }} /> : null))}
          {/* the week's most, written at its own place on the curve: its scale (the least is read at the travelling line, which rests there) */}
          {[net.indexOf(hi)].map((k, j) => <b key={j} className={`hm-ext hm-ext-${j ? "lo" : "hi"}`} style={{ left: `${((k / (n - 1)) * 100).toFixed(2)}%`, top: `${yOf(net[k]).toFixed(1)}%` }}><span className="hp-sr">{j ? "The week's least: " : "The week's most: "}</span>{whole(net[k])}<span className="hp-sr"> megawatts</span></b>)}
          <div ref={headEl} className="hm-head" data-at="week" style={{ "--along": 0 } as CSSProperties}>
            <p className="hm-clock">
              <span className="hm-mw"><b ref={mwEl} suppressHydrationWarning>{whole(Math.abs(netMean))}</b> <span ref={wayEl} suppressHydrationWarning>{netMean >= 0 ? "MW in" : "MW out"}</span></span>
              <span className="hm-when"><span ref={clockEl} suppressHydrationWarning><span>{week3[0]}</span> <span className="hm-date">{week3[1]}</span> <span /></span> <abbr title="Eastern time, the clock EIA's hours are told on">ET</abbr></span>
            </p>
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
