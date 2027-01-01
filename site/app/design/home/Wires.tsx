"use client";
// Chain 1017 (session 49600): the first screen's picture. The week's exchanges of power between EIA's regions, playing by themselves:
// each line's thickness is the power crossing in that hour, and its dots run the way the power runs. The motion is CSS (the dots are a
// dashed stroke whose offset a keyframe moves; a line's width eases from one hour to the next); the script only tells each line which
// hour it is, 140 ms an hour, and stops when the picture is off the screen. With reduced motion asked for, the week's average stands
// still until the reader presses Play.
import { useCallback, useEffect, useMemo, useRef, useState, useSyncExternalStore } from "react";

export type WireLink = { a: string; b: string; abroad: boolean; from: number[]; to: number[]; mw: (number | null)[] };
export type WireRegion = { id: string; name: string; x: number; y: number; ground: string };
export type WireData = { outline: string; states: string; regions: WireRegion[]; links: WireLink[]; hours: string[]; demand: number[]; home: string; homeName: string };

const W = 975, TOP = -14, H = 632, HOUR_MS = 140;
const DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const NY = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", timeZoneName: "longOffset" });
/** EIA's hour, told on New York's clock, summer or winter, in three pieces (a phone shows the first and the last): "Tue", "22 Dec,", "6 pm". */
function clock(iso: string): [string, string, string] {
  const t = new Date(iso), off = Number(/GMT([+-]\d\d)/.exec(NY.formatToParts(t).find((p) => p.type === "timeZoneName")!.value)?.[1] ?? -5), d = new Date(t.getTime() + off * 3600e3), h = d.getUTCHours();
  return [DAYS[d.getUTCDay()], `${d.getUTCDate()} ${MON[d.getUTCMonth()]},`, `${h % 12 === 0 ? 12 : h % 12} ${h < 12 ? "am" : "pm"}`];
}

/** A pair's arc: a quadratic curve bowed to one side, and further out where it would pass close by a third region (as ../front/Lead.tsx bows it). */
function arcOf(l: WireLink, others: [number, number][]): string {
  const [x0, y0] = l.from, [x1, y1] = l.to, dx = x1 - x0, dy = y1 - y0, side = dx >= 0 ? 1 : -1;
  const near = (b: number) => Math.min(...others.filter(([x, y]) => Math.hypot(x - x0, y - y0) > 1 && Math.hypot(x - x1, y - y1) > 1).flatMap(([x, y]) => [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8].map((s) => { const u = 1 - s; return Math.hypot(u * u * x0 + 2 * u * s * ((x0 + x1) / 2 + side * dy * b) + s * s * x1 - x, u * u * y0 + 2 * u * s * ((y0 + y1) / 2 - side * dx * b) + s * s * y1 - y); })));
  const tries = [0.2, 0.34, -0.2, -0.34, 0.48], bow = l.abroad ? 0.06 : tries.find((b) => near(b) > 34) ?? tries.reduce((m, b) => (near(b) > near(m) ? b : m));
  const cx = (x0 + x1) / 2 + side * dy * bow, cy = (y0 + y1) / 2 - side * dx * bow;
  return `M${x0},${y0}Q${cx.toFixed(1)},${cy.toFixed(1)} ${x1},${y1}`;
}
const lineW = (mw: number) => 0.6 + (Math.abs(mw) / 1000) * 1.7, dotW = (mw: number) => 2 * (0.9 + Math.sqrt(Math.abs(mw) / 1000) * 1.15);

const REDUCE = "(prefers-reduced-motion: reduce)";
const watch = (changed: () => void) => { const q = matchMedia(REDUCE); q.addEventListener("change", changed); return () => q.removeEventListener("change", changed); };

export function Wires({ data, weekWords }: { data: WireData; weekWords: string }) {
  const { regions, links, hours, demand, home, homeName } = data, n = hours.length;
  const arcs = useMemo(() => links.map((l) => arcOf(l, regions.map((r) => [r.x, r.y]))), [links, regions]);
  const mean = useMemo(() => links.map((l) => { const v = l.mw.filter((q): q is number => q !== null); return v.reduce((a, q) => a + q, 0) / (v.length || 1); }), [links]);
  const reduced = useSyncExternalStore(watch, () => matchMedia(REDUCE).matches, () => false);
  const [choice, setChoice] = useState<boolean | null>(null), playing = choice ?? !reduced;   // until the reader chooses, it plays unless less motion is asked for
  const hour = useRef(-1), root = useRef<HTMLElement>(null), lineEls = useRef<(SVGPathElement | null)[]>([]), dotEls = useRef<(SVGPathElement | null)[]>([]);
  const clockEl = useRef<HTMLSpanElement>(null), headEl = useRef<HTMLElement>(null), rangeEl = useRef<HTMLInputElement>(null);

  /** Draw hour k of the week, or its average (-1). */
  const show = useCallback((k: number) => {
    hour.current = k;
    links.forEach((l, i) => {
      const v = k < 0 ? mean[i] : l.mw[k] ?? 0, none = Math.abs(v) < 40, a = lineEls.current[i], d = dotEls.current[i];
      if (a) { a.style.strokeWidth = lineW(v).toFixed(2); a.style.opacity = none ? "0" : ""; }
      if (d) { d.style.strokeWidth = dotW(v).toFixed(2); d.style.opacity = none ? "0" : ""; d.style.animationDirection = v >= 0 ? "normal" : "reverse"; }
    });
    const parts: [string, string, string] = k < 0 ? [weekWords, "", ""] : clock(hours[k]), words = parts.filter(Boolean).join(" ");
    const kids = clockEl.current?.children;
    if (kids) parts.forEach((p, i) => { kids[i].textContent = p; });
    if (headEl.current) { headEl.current.style.transform = `translateX(${k < 0 ? 0 : (k / (n - 1)) * 100}%)`; headEl.current.style.opacity = k < 0 ? "0" : "1"; }
    if (rangeEl.current) { rangeEl.current.value = String(Math.max(0, k)); rangeEl.current.setAttribute("aria-valuetext", words); }
  }, [links, mean, hours, n, weekWords]);

  useEffect(() => {
    const el = root.current; if (!playing || !el) return;
    let seen = true;
    const io = new IntersectionObserver((e) => { seen = e[0].isIntersecting; el.dataset.seen = String(seen); });
    io.observe(el);
    const id = setInterval(() => { if (seen && !document.hidden) show((hour.current + 1) % n); }, HOUR_MS);
    return () => { clearInterval(id); io.disconnect(); };
  }, [playing, n, show]);

  // the demand line under the map: the Lower 48's use, hour by hour, and the place in the week
  const lo = Math.min(...demand), hi = Math.max(...demand);
  const line = useMemo(() => demand.map((v, i) => `${i ? "L" : "M"}${((i / (n - 1)) * 1000).toFixed(1)},${(36 - ((v - lo) / (hi - lo || 1)) * 32).toFixed(1)}`).join(""), [demand, n, lo, hi]);
  const touches = (l: WireLink) => l.a === home || l.b === home;
  const at = regions.find((r) => r.id === home);

  return (
    <figure ref={root} className="hm" data-playing={playing} data-asked={choice === true ? "1" : undefined}>
      <div className="hm-plane">
        <svg viewBox={`0 ${TOP} ${W} ${H}`} role="img" aria-label={`Map of the power crossing between the regions of the Lower 48, ${weekWords}. ${homeName} is marked.`}>
          {regions.map((r) => <path key={r.id} d={r.ground} fillRule="evenodd" className={r.id === home ? "hm-ground hm-home" : "hm-ground"} />)}
          <path d={data.states} className="hm-states" /><path d={data.outline} className="hm-outline" />
          {links.map((l, i) => <path key={`a${l.a}${l.b}`} ref={(el) => { lineEls.current[i] = el; }} d={arcs[i]} className={touches(l) ? "hm-line hm-story" : l.abroad ? "hm-line hm-abroad" : "hm-line"} style={{ strokeWidth: lineW(mean[i]).toFixed(2), opacity: Math.abs(mean[i]) < 40 ? 0 : undefined }} />)}
          {links.map((l, i) => <path key={`d${l.a}${l.b}`} ref={(el) => { dotEls.current[i] = el; }} d={arcs[i]} className={touches(l) ? "hm-dots hm-story" : l.abroad ? "hm-dots hm-abroad" : "hm-dots"} style={{ strokeWidth: dotW(mean[i]).toFixed(2), opacity: Math.abs(mean[i]) < 40 ? 0 : undefined, animationDirection: mean[i] >= 0 ? "normal" : "reverse" }} />)}
          {at && <><circle cx={at.x} cy={at.y} r="7" className="hm-pin" /><text x={at.x - 14} y={at.y + 34} textAnchor="end" className="hm-name">{homeName}</text></>}
        </svg>
      </div>
      <figcaption className="hm-bar">
        <button type="button" className="hm-play" onClick={() => { if (playing) setChoice(false); else { if (hour.current < 0 || hour.current >= n - 1) show(0); setChoice(true); } }}>
          <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true">{playing ? <path d="M5 3h3.500v14H5zM11.500 3H15v14h-3.500z" /> : <path d="M5 2.500 17 10 5 17.500z" />}</svg>
          <span>{playing ? "Pause" : "Play"}</span>
        </button>
        <p className="hm-clock"><span ref={clockEl} suppressHydrationWarning><span>{weekWords}</span> <span className="hm-date" /> <span /></span> <abbr title="Eastern time, the clock EIA's hours are told on">ET</abbr></p>
        <div className="hm-track">
          <svg viewBox="0 0 1000 40" preserveAspectRatio="none" aria-hidden="true"><path d={line} /></svg>
          <i ref={headEl} className="hm-head" aria-hidden="true" />
          <input ref={rangeEl} type="range" min={0} max={n - 1} step={1} defaultValue={0} aria-label="Hour of the week" onInput={(e) => { setChoice(false); show(Number(e.currentTarget.value)); }} />
        </div>
      </figcaption>
    </figure>
  );
}
