"use client";
// Chain 1017 (session 49600): the first screen's picture. The week's exchanges of power between EIA's regions, playing by themselves,
// seen from close by the region the fact is about. Only that region's own ties move: each is a band as wide as the power crossing in
// that hour, with dashes running the way the power runs, ending on the region; the region itself glows with what is coming in, and
// the figure beside it says how much. Every other tie of the country is a faint still line. The line the player runs along is the
// same figure through the week, amber up to the hour showing. The motion is CSS (a dashed stroke whose offset a keyframe moves; widths
// and the glow ease from one hour to the next); the script only tells the picture which hour it is, 140 ms an hour, and stops when the
// picture is off the screen. With reduced motion asked for, the week's average stands still until the reader presses Play.
import { useCallback, useEffect, useMemo, useRef, useState, useSyncExternalStore } from "react";

export type WireLink = { a: string; b: string; abroad: boolean; from: number[]; to: number[]; mw: (number | null)[] };
export type WireRegion = { id: string; name: string; x: number; y: number; ground: string };
export type WireData = { outline: string; states: string; regions: WireRegion[]; links: WireLink[]; hours: string[]; home: string; homeName: string };

const W = 975, HOUR_MS = 140;
/** The camera: a window of the map 520 units wide (the whole is 975), set so that the fact's region stands four fifths of the way across
 *  and not quite half way down. The browser keeps the window's top right corner in place and cuts what a narrower screen cannot show. */
const BOX_W = 520, BOX_H = 230, AT_X = 0.8, AT_Y = 0.46;
const DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const NY = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", timeZoneName: "longOffset" });
/** EIA's hour, told on New York's clock, summer or winter, in three pieces (a phone shows the first and the last): "Tue", "22 Dec,", "6pm". */
function clock(iso: string): [string, string, string] {
  const t = new Date(iso), off = Number(/GMT([+-]\d\d)/.exec(NY.formatToParts(t).find((p) => p.type === "timeZoneName")!.value)?.[1] ?? -5), d = new Date(t.getTime() + off * 3600e3), h = d.getUTCHours();
  return [DAYS[d.getUTCDay()], `${d.getUTCDate()} ${MON[d.getUTCMonth()]},`, `${h % 12 === 0 ? 12 : h % 12}${h < 12 ? "am" : "pm"}`];
}

/** A pair's arc: a quadratic curve bowed to one side, and further out where it would pass close by a third region (as ../front/Lead.tsx bows it). */
function arcOf(l: WireLink, others: [number, number][]): string {
  const [x0, y0] = l.from, [x1, y1] = l.to, dx = x1 - x0, dy = y1 - y0, side = dx >= 0 ? 1 : -1;
  const near = (b: number) => Math.min(...others.filter(([x, y]) => Math.hypot(x - x0, y - y0) > 1 && Math.hypot(x - x1, y - y1) > 1).flatMap(([x, y]) => [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8].map((s) => { const u = 1 - s; return Math.hypot(u * u * x0 + 2 * u * s * ((x0 + x1) / 2 + side * dy * b) + s * s * x1 - x, u * u * y0 + 2 * u * s * ((y0 + y1) / 2 - side * dx * b) + s * s * y1 - y); })));
  const tries = [0.2, 0.34, -0.2, -0.34, 0.48], bow = l.abroad ? 0.06 : tries.find((b) => near(b) > 34) ?? tries.reduce((m, b) => (near(b) > near(m) ? b : m));
  const cx = (x0 + x1) / 2 + side * dy * bow, cy = (y0 + y1) / 2 - side * dx * bow;
  return `M${x0},${y0}Q${cx.toFixed(1)},${cy.toFixed(1)} ${x1},${y1}`;
}
/** A tie's width in the map's units, from the megawatts crossing: the region's own ties swell and thin in plain sight (100 MW is a
 *  thread, 3,000 MW a band six times as wide); the others stay hairlines. */
const lineW = (mw: number, own: boolean) => (own ? 0.55 + (Math.abs(mw) / 1000) * 1.05 : 0.35 + (Math.abs(mw) / 1000) * 0.12);
const MINUS = String.fromCharCode(0x2212);
const whole = (v: number) => `${v < 0 ? MINUS : ""}${Math.abs(Math.round(v)).toLocaleString("en-US")}`;

const REDUCE = "(prefers-reduced-motion: reduce)";
const watch = (changed: () => void) => { const q = matchMedia(REDUCE); q.addEventListener("change", changed); return () => q.removeEventListener("change", changed); };

export function Wires({ data, weekWords }: { data: WireData; weekWords: string }) {
  const { regions, links, hours, home, homeName } = data, n = hours.length;
  const arcs = useMemo(() => links.map((l) => arcOf(l, regions.map((r) => [r.x, r.y]))), [links, regions]);
  const mean = useMemo(() => links.map((l) => { const v = l.mw.filter((q): q is number => q !== null); return v.reduce((a, q) => a + q, 0) / (v.length || 1); }), [links]);
  const own = useMemo(() => links.map((l) => l.a === home || l.b === home), [links, home]);
  /** What came into the fact's region in each hour, less what went out: the sum over its own ties (a tie's megawatts run from a to b). */
  const net = useMemo(() => hours.map((_, k) => links.reduce((sum, l) => sum + (l.b === home ? l.mw[k] ?? 0 : l.a === home ? -(l.mw[k] ?? 0) : 0), 0)), [hours, links, home]);
  const netMean = useMemo(() => net.reduce((a, v) => a + v, 0) / (n || 1), [net, n]);
  const lo = Math.min(...net), hi = Math.max(...net);
  /** How brightly the region is lit: dim at the week's least, full at its most. */
  const glow = useCallback((v: number) => (0.42 + 0.58 * Math.max(0, Math.min(1, (v - lo) / (hi - lo || 1)))).toFixed(3), [lo, hi]);
  const reduced = useSyncExternalStore(watch, () => matchMedia(REDUCE).matches, () => false);
  const [choice, setChoice] = useState<boolean | null>(null), playing = choice ?? !reduced;   // until the reader chooses, it plays unless less motion is asked for
  const hour = useRef(-1), root = useRef<HTMLElement>(null), lineEls = useRef<(SVGPathElement | null)[]>([]), dotEls = useRef<(SVGPathElement | null)[]>([]);
  const clockEl = useRef<HTMLSpanElement>(null), headEl = useRef<HTMLElement>(null), rangeEl = useRef<HTMLInputElement>(null), mwEl = useRef<SVGTextElement>(null), wayEl = useRef<SVGTextElement>(null);
  const homeEl = useRef<SVGPathElement>(null), doneEl = useRef<HTMLDivElement>(null);

  /** Draw hour k of the week, or its average (-1). */
  const show = useCallback((k: number) => {
    hour.current = k;
    links.forEach((l, i) => {
      const v = k < 0 ? mean[i] : l.mw[k] ?? 0, none = Math.abs(v) < 40, a = lineEls.current[i], d = dotEls.current[i], w = lineW(v, own[i]).toFixed(2);
      if (a) { a.style.strokeWidth = w; a.style.opacity = none ? "0" : ""; }
      if (d) { d.style.strokeWidth = w; d.style.opacity = none ? "0" : ""; d.style.animationDirection = v >= 0 ? "normal" : "reverse"; }
    });
    const parts: [string, string, string] = k < 0 ? [weekWords, "", ""] : clock(hours[k]), words = parts.filter(Boolean).join(" ");
    const kids = clockEl.current?.children, coming = k < 0 ? netMean : net[k], along = k < 0 ? 100 : (k / (n - 1)) * 100;
    if (kids) parts.forEach((p, i) => { kids[i].textContent = p; });
    if (mwEl.current) mwEl.current.textContent = whole(Math.abs(coming));
    if (wayEl.current) wayEl.current.textContent = coming >= 0 ? "MW in" : "MW out";
    if (homeEl.current) homeEl.current.style.fillOpacity = glow(coming);
    if (doneEl.current) doneEl.current.style.clipPath = `inset(0 ${(100 - along).toFixed(2)}% 0 0)`;
    if (headEl.current) { headEl.current.style.transform = `translateX(${k < 0 ? 0 : along}%)`; headEl.current.style.opacity = k < 0 ? "0" : "1"; }
    if (rangeEl.current) { rangeEl.current.value = String(Math.max(0, k)); rangeEl.current.setAttribute("aria-valuetext", `${words}, ${whole(Math.abs(coming))} megawatts ${coming >= 0 ? "coming in" : "going out"}`); }
  }, [links, mean, own, net, netMean, hours, n, weekWords, glow]);

  useEffect(() => {
    const el = root.current; if (!playing || !el) return;
    let seen = true;
    const io = new IntersectionObserver((e) => { seen = e[0].isIntersecting; el.dataset.seen = String(seen); });
    io.observe(el);
    const id = setInterval(() => { if (seen && !document.hidden) show((hour.current + 1) % n); }, HOUR_MS);
    return () => { clearInterval(id); io.disconnect(); };
  }, [playing, n, show]);

  // the line the player runs along: what was coming into the region, hour by hour, drawn between the week's own least and most,
  // with its zero as a hairline when the week crosses it
  const yOf = (v: number) => 35 - ((v - lo) / (hi - lo || 1)) * 31;
  const line = useMemo(() => net.map((v, i) => `${i ? "L" : "M"}${((i / (n - 1)) * 1000).toFixed(1)},${yOf(v).toFixed(1)}`).join(""), [net, n, lo, hi]);   // eslint-disable-line react-hooks/exhaustive-deps
  const at = regions.find((r) => r.id === home), hx = at?.x ?? W / 2, hy = at?.y ?? 300, east = hx > W / 2;
  const x0 = Math.round(hx - AT_X * BOX_W), y0 = Math.round(hy - AT_Y * BOX_H);

  return (
    <figure ref={root} className="hm" data-playing={playing} data-asked={choice === true ? "1" : undefined}>
      <div className="hm-plane">
        <svg viewBox={`${x0} ${y0} ${BOX_W} ${BOX_H}`} preserveAspectRatio="xMaxYMin slice" role="img" aria-label={`Map of the power crossing into ${homeName} from its neighbours, ${weekWords}.`}>
          {regions.map((r) => (r.id === home ? <path key={r.id} ref={homeEl} d={r.ground} fillRule="evenodd" className="hm-ground hm-home" style={{ fillOpacity: glow(netMean) }} /> : <path key={r.id} d={r.ground} fillRule="evenodd" className="hm-ground" />))}
          <path d={data.states} className="hm-states" /><path d={data.outline} className="hm-outline" />
          {links.map((l, i) => <path key={`a${l.a}${l.b}`} ref={(el) => { lineEls.current[i] = el; }} d={arcs[i]} className={own[i] ? "hm-line hm-story" : "hm-line"} style={{ strokeWidth: lineW(mean[i], own[i]).toFixed(2), opacity: Math.abs(mean[i]) < 40 ? 0 : undefined }} />)}
          {links.map((l, i) => own[i] && <path key={`d${l.a}${l.b}`} ref={(el) => { dotEls.current[i] = el; }} d={arcs[i]} className="hm-dots hm-story" style={{ strokeWidth: lineW(mean[i], true).toFixed(2), opacity: Math.abs(mean[i]) < 40 ? 0 : undefined, animationDirection: mean[i] >= 0 ? "normal" : "reverse" }} />)}
          {at && (
            <>
              <circle className="hm-ring" cx={at.x} cy={at.y} r="3.400" /><circle className="hm-node" cx={at.x} cy={at.y} r="1.700" />
              <g className="hm-tag" transform={`translate(${at.x + (east ? 30 : -92)} ${at.y + 6})`}>
                <text className="hm-name">{homeName}</text>
                <text ref={mwEl} className="hm-now" x="27" y="12.500" textAnchor="end" suppressHydrationWarning>{whole(Math.abs(netMean))}</text>
                <text ref={wayEl} className="hm-unit" x="29" y="12.500" suppressHydrationWarning>{netMean >= 0 ? "MW in" : "MW out"}</text>
              </g>
            </>
          )}
        </svg>
      </div>
      <figcaption className="hm-bar">
        <button type="button" className="hm-play" aria-label={playing ? "Pause the week" : "Play the week"} onClick={() => { if (playing) setChoice(false); else { if (hour.current < 0 || hour.current >= n - 1) show(0); setChoice(true); } }}>
          <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true">{playing ? <path d="M5 3h3.500v14H5zM11.500 3H15v14h-3.500z" /> : <path d="M5 2.500 17 10 5 17.500z" />}</svg>
        </button>
        <p className="hm-clock"><span ref={clockEl} suppressHydrationWarning><span>{weekWords}</span> <span className="hm-date" /> <span /></span> <abbr title="Eastern time, the clock EIA's hours are told on">ET</abbr></p>
        <div className="hm-track">
          <svg viewBox="0 0 1000 40" preserveAspectRatio="none" aria-hidden="true">{lo < 0 && hi > 0 && <line x1="0" x2="1000" y1={yOf(0)} y2={yOf(0)} />}<path d={`${line}V40H0Z`} className="hm-under" /><path d={line} /></svg>
          <div ref={doneEl} className="hm-done" aria-hidden="true"><svg viewBox="0 0 1000 40" preserveAspectRatio="none"><path d={line} /></svg></div>
          <i ref={headEl} className="hm-head" aria-hidden="true" />
          <input ref={rangeEl} type="range" min={0} max={n - 1} step={1} defaultValue={0} aria-label="Hour of the week" onInput={(e) => { setChoice(false); show(Number(e.currentTarget.value)); }} />
        </div>
      </figcaption>
    </figure>
  );
}
