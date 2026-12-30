"use client";
// Chain 1001 (session 43500): the grid page's map, taken from the front page's (../front/Lead.tsx), with two things more: it tells the page its hour and takes one
// from it (bus), and a region chosen on it is chosen for the whole page (onPick). The week's exchanges between EIA's regions as moving dots on an ink panel, and the
// Lower 48's demand under them as the line a reader drags to move the hour. The arcs, the regions and the words are SVG and HTML, drawn once
// an hour; the dots alone are a canvas, drawn every frame. With reduced motion asked for nothing moves until the reader moves it.
import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState, type KeyboardEvent, type MouseEvent, type PointerEvent } from "react";
import { useAlong } from "../front/Features";
import type { Link, Region } from "../front/facts";

const W = 975, TOP = -14, H = 632, HOUR_MS = 420, GAP = 15, SPEED = 30;   // the map's own units; 0.42 s an hour; dots 15 units apart, 30 units a second
const DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const gw = (mw: number) => (Math.abs(mw) / 1000).toFixed(1);
const NY = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", timeZoneName: "longOffset" });
/** EIA's hour, told on New York's clock, summer or winter. */
export function clock(iso: string) {
  const t = new Date(iso), off = Number(/GMT([+-]\d\d)/.exec(NY.formatToParts(t).find((p) => p.type === "timeZoneName")!.value)?.[1] ?? -5), d = new Date(t.getTime() + off * 3600e3), h = d.getUTCHours();
  return { day: `${DAYS[d.getUTCDay()]} ${d.getUTCDate()} ${MON[d.getUTCMonth()]}`, hour: `${h % 12 === 0 ? 12 : h % 12} ${h < 12 ? "am" : "pm"}`, h };
}
// where a region's name stands beside its mark: the side with room
const SIDE: Record<string, "l" | "r" | "t" | "b"> = { CAL: "b", NW: "t", SW: "b", TEX: "b", CENT: "l", MIDW: "t", TEN: "l", SE: "b", FLA: "r", CAR: "r", MIDA: "r", NY: "t", NE: "r" };

type Arc = { d: string; pts: Float32Array; len: number };
/** A pair's arc: a quadratic curve bowed to one side, and points along it at equal steps for the dots to ride. */
function arcOf(l: Link, others: [number, number][]): Arc {
  const [x0, y0] = l.from, [x1, y1] = l.to, dx = x1 - x0, dy = y1 - y0, side = dx >= 0 ? 1 : -1;
  // a line that would pass close by a third region bows further out, or to the other side, until it is clear of it
  const near = (b: number) => Math.min(...others.filter(([x, y]) => Math.hypot(x - x0, y - y0) > 1 && Math.hypot(x - x1, y - y1) > 1).flatMap(([x, y]) => [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8].map((s) => { const u = 1 - s; return Math.hypot(u * u * x0 + 2 * u * s * ((x0 + x1) / 2 + side * dy * b) + s * s * x1 - x, u * u * y0 + 2 * u * s * ((y0 + y1) / 2 - side * dx * b) + s * s * y1 - y); })));
  const tries = [0.2, 0.34, -0.2, -0.34, 0.48], bow = l.abroad ? 0.06 : tries.find((b) => near(b) > 34) ?? tries.reduce((m, b) => (near(b) > near(m) ? b : m));
  const cx = (x0 + x1) / 2 + side * dy * bow, cy = (y0 + y1) / 2 - side * dx * bow, N = 64;
  const raw: [number, number][] = Array.from({ length: N + 1 }, (_, i) => { const t = i / N, u = 1 - t; return [u * u * x0 + 2 * u * t * cx + t * t * x1, u * u * y0 + 2 * u * t * cy + t * t * y1]; });
  const at = [0]; for (let i = 1; i <= N; i += 1) at.push(at[i - 1] + Math.hypot(raw[i][0] - raw[i - 1][0], raw[i][1] - raw[i - 1][1]));
  const len = at[N], n = Math.ceil(len) + 1, pts = new Float32Array(2 * n);
  for (let k = 0, i = 1; k < n; k += 1) { const s = Math.min(len, k); while (i < N && at[i] < s) i += 1; const f = (s - at[i - 1]) / (at[i] - at[i - 1] || 1); pts[2 * k] = raw[i - 1][0] + f * (raw[i][0] - raw[i - 1][0]); pts[2 * k + 1] = raw[i - 1][1] + f * (raw[i][1] - raw[i - 1][1]); }
  return { d: `M${x0},${y0}Q${cx.toFixed(1)},${cy.toFixed(1)} ${x1},${y1}`, pts, len };
}
type On = { r: string } | { l: number } | null;
const touches = (l: Link, id: string) => l.a === id || l.b === id;
const width = (mw: number) => 0.6 + (Math.abs(mw) / 1000) * 1.9;

// a region's name on a phone, where the east is crowded
const SHORT: Record<string, string> = { NE: "New Eng.", NY: "N.Y.", MIDA: "Mid-Atl.", CAR: "Carolinas", TEN: "Tenn." };
/** An arrowhead halfway along an arc, pointing the way the power runs. */
function headOf(a: Arc, v: number) {
  const k = Math.floor(a.len / 2), p = a.pts, turn = (Math.atan2(p[2 * k + 9] - p[2 * k - 7], p[2 * k + 8] - p[2 * k - 8]) * 180) / Math.PI + (v < 0 ? 180 : 0), s = 0.62 + Math.min(1, Math.sqrt(Math.abs(v) / 5000)) * 0.9;
  return `translate(${p[2 * k].toFixed(1)} ${p[2 * k + 1].toFixed(1)}) rotate(${turn.toFixed(1)}) scale(${s.toFixed(2)})`;
}
const dots = (color: string) => <svg viewBox="0 0 22 6" width="22" height="6" aria-hidden="true"><path d="M3 3h.01M11 3h.01M19 3h.01" stroke={color} strokeWidth="4.500" strokeLinecap="round" /></svg>;
const KEY_MW = [1000, 3000, 5000];
/** A net flow's circle, by area; one smallest size, so that a region in balance can still be seen and pointed at. */
const disc = (mw: number) => Math.max(3, Math.sqrt(Math.abs(mw) / 1000) * 5.8);

/** Where the eastern lines' figures stand, clear of the names and of each other, on the map's own scale. */
/** A figure that stands clear of its line has a short rule to it: from x, y to x, y. */
const RULE: Record<string, [number, number, number, number]> = { "CAR-SE": [788, 414, 752, 399], "CAR-MIDA": [867, 311, 808, 311] };
const BESIDE: Record<string, [number, number]> = { "MIDW-TEN": [638, 254], "MIDA-NY": [826, 218], "MIDA-MIDW": [676, 192], "CAR-SE": [792, 420], "CAR-MIDA": [872, 316], "CAN-MIDW": [588, 130], "NW-SW": [256, 232] };
export type Bus = { set: (h: number) => void; rest: () => void; play: () => void };
export function Chart({ join, onHour, onPick, picked, outline, states, regions, links, hours, demand, start, first, home, title, story, other, doubt, two, listed, apart }: { join: (b: Bus) => void; onHour: (h: number | null, playing: boolean) => void; onPick: (id: string) => void; picked: string; apart: string | null; other: string | null; doubt: string[]; two: Record<string, string>; listed: string[]; story: string | null; outline: string; states: string; regions: Region[]; links: Link[]; hours: string[]; demand: number[]; start: number; first: [string, string]; home: string; title: string }) {
  const n = hours.length;
  const [h, setH] = useState(start), [playing, setPlaying] = useState(false), [on, setOnState] = useState<On>(null);
  const swipe = useAlong(), lit = useRef<On>(null), finger = useRef(false), wired = useRef(0), rest = useRef(false), [resting, setResting] = useState(false); const redraw = useRef<() => void>(() => {}), rouse = useRef<() => void>(() => {});
  const setOn = useCallback((o: On) => { lit.current = o; setOnState(o); redraw.current(); }, []);
  const pos = useRef(start), play = useRef(false), canvas = useRef<HTMLCanvasElement>(null), head = useRef<SVGGElement>(null), track = useRef<HTMLDivElement>(null), drag = useRef(false);
  const arcs = useMemo(() => links.map((l) => arcOf(l, regions.map((r) => [r.x, r.y]))), [links, regions]);
  const lead0 = story ? home : first[0], lead1 = story ?? first[1], isFirst = useCallback((l: Link) => touches(l, lead0) && touches(l, lead1), [lead0, lead1]), isNext = useCallback((l: Link) => other !== null && touches(l, home) && touches(l, other), [home, other]);   // in poppy: the line the story is about, or the week's largest

  const homeY = regions.find((r) => r.id === home)?.y ?? 0;

  // ---- the week's average, which the map opens on: what the story beside it is about. Play starts the hours
  const [avg, setAvg] = useState(true), whole = useRef(true);
  const mean = useMemo(() => links.map((l) => { const v = l.mw.filter((q): q is number => q !== null); return v.reduce((a, q) => a + q, 0) / v.length; }), [links]);
  const mid = (v: (number | null)[]) => { const q = v.filter((x): x is number => x !== null); return q.reduce((a, x) => a + x, 0) / (q.length || 1); };
  const flow = (i: number) => (avg ? mean[i] : links[i].mw[h] ?? 0), net = (r: Region) => (avg ? mid(r.net) : r.net[h]), using = avg ? mid(demand) : demand[h];

  // ---- the demand line's own drawing, 1000 by 100
  const lo = Math.floor(Math.min(...demand) / 50000) * 50000, hi = Math.ceil(Math.max(...demand) / 50000) * 50000;
  const X = useCallback((i: number) => (i / (n - 1)) * 1000, [n]), Y = useCallback((v: number) => 100 - ((v - lo) / (hi - lo)) * 100, [lo, hi]);
  const levels: number[] = []; for (let v = lo + 50000; v < hi; v += 50000) levels.push(v / 1000);
  const level = (v: number) => Y(v * 1000);
  const line = useMemo(() => demand.map((v, i) => `${i ? "L" : "M"}${X(i).toFixed(1)},${Y(v).toFixed(1)}`).join(""), [demand, X, Y]);
  const midnights = useMemo(() => hours.map((t, i) => ({ i, c: clock(t) })).filter((x) => x.c.h === 0), [hours]);

  const place = useCallback((p: number) => { pos.current = p; head.current?.setAttribute("transform", `translate(${X(p)} 0)`); setH(Math.min(n - 1, Math.round(p))); }, [X, n]);
  const stop = useCallback(() => { play.current = false; setPlaying(false); }, []);
  const go = useCallback(() => { if (!(finger.current && lit.current && "r" in lit.current)) setOn(null); play.current = true; setPlaying(true); rest.current = false; setResting(false); if (whole.current) { whole.current = false; setAvg(false); place(0); } if (pos.current >= n - 1.5) pos.current = 0; rouse.current(); }, [setOn, n, place]);   // a region a finger chose is followed through the week

  const back = useCallback(() => { const at = document.activeElement; if (at?.classList.contains("f-avg")) (at.nextElementSibling as HTMLElement | null)?.focus({ preventScroll: true }); stop(); setOn(null); whole.current = true; setAvg(true); rouse.current(); }, [stop, setOn]);   // the week's average again

  // ---- the dots, and the hour while it plays
  useEffect(() => {
    const c = canvas.current; if (!c) return;
    const g = c.getContext("2d"); if (!g) return;
    const still = matchMedia("(prefers-reduced-motion: reduce)");
    const phase = arcs.map((_, i) => (i * 7.3) % GAP); let last = 0, frame = 0, seen = true;
    const size = () => { const b = c.getBoundingClientRect(), k = Math.min(2, devicePixelRatio || 1); c.width = Math.round(b.width * k); c.height = Math.round(b.height * k); };
    const draw = (now: number) => {
      const dt = last ? Math.min(80, now - last) : 0; last = now;
      if (play.current) { let p = pos.current + dt / HOUR_MS; if (p >= n - 1) { p = n - 1; back(); } place(p); }
      const s = c.width / W, i0 = Math.floor(pos.current), i1 = Math.min(n - 1, i0 + 1), f = pos.current - i0, small = c.getBoundingClientRect().width < 560 ? 1.7 : 1;
      g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.setTransform(s, 0, 0, s, 0, -TOP * s);
      links.forEach((l, i) => {
        const v = whole.current ? mean[i] : (l.mw[i0] ?? 0) * (1 - f) + (l.mw[i1] ?? 0) * f, m = Math.abs(v); if (m < 40) return;
        const a = arcs[i], r = (0.9 + Math.sqrt(m / 1000) * 1.15) * small, gap = GAP * small, dir = v > 0 ? 1 : -1;
        if (play.current || (whole.current && !rest.current && !still.matches)) phase[i] = (phase[i] + (dir * SPEED * dt) / 1000 + gap) % gap;
        g.fillStyle = isFirst(l) ? "#F39A1F" : isNext(l) ? "#EC6A5A" : l.abroad ? "#6FB1C9" : "#F7F3EA";
        const o = lit.current; g.globalAlpha = !o || ("r" in o ? touches(l, o.r) : o.l === i) ? 1 : 0.16;
        g.beginPath();
        for (let q = phase[i]; q < a.len; q += gap) { const k = 2 * Math.floor(q), edge = Math.min(1, Math.min(q, a.len - q) / 14), rr = r * (0.35 + 0.65 * edge); g.moveTo(a.pts[k] + rr, a.pts[k + 1]); g.arc(a.pts[k], a.pts[k + 1], rr, 0, 6.2832); }
        g.fill(); g.globalAlpha = 1;
      });
    };
    // with less motion asked for, nothing moves by itself; a reader who presses Play has asked for it
    const live = () => play.current || (whole.current && !rest.current && !still.matches);   // an hour that stands is drawn once
    const loop = (now: number) => { draw(now); cancelAnimationFrame(frame); if (live()) frame = requestAnimationFrame(loop); };
    const wake = () => { cancelAnimationFrame(frame); last = 0; if (seen && live()) frame = requestAnimationFrame(loop); else draw(performance.now()); };
    size();
    const ro = new ResizeObserver(() => { size(); draw(performance.now()); }), io = new IntersectionObserver((e) => { seen = e[0].isIntersecting; wake(); });
    ro.observe(c); io.observe(c); still.addEventListener("change", wake); wake();
    redraw.current = () => draw(performance.now()); rouse.current = wake;
    return () => { cancelAnimationFrame(frame); ro.disconnect(); io.disconnect(); still.removeEventListener("change", wake); redraw.current = () => {}; rouse.current = () => {}; };
  }, [arcs, links, mean, n, place, back, isFirst, isNext]);

  // the ranked list beside the map lights its own lines: under the mouse, under the keyboard, and with a click or a finger for good
  useEffect(() => {
    const list = document.querySelector(".f-rank"); if (!list) return;
    const of = (e: Event) => { const b = (e.target as Element).closest?.("[data-pair]"); const i = b ? links.findIndex((l) => `${l.a}-${l.b}` === b.getAttribute("data-pair")) : -1; return i < 0 ? null : { l: i }; };
    let pinned = false, still = 0;   // a click holds the line until the reader goes elsewhere
    const show = (e: Event) => { if ((e as globalThis.PointerEvent).pointerType !== "touch" && performance.now() > still) { const o = of(e); if (o) { pinned = false; setOn(o); } } }, hide = () => { if (!pinned) setOn(null); }, leave = () => { pinned = false; if (performance.now() - wired.current > 700) setOn(null); };   // a tap on a line also takes the focus from the list: the line keeps its note
    const press = (e: Event) => { const o = of(e); if (!o) return; stop(); setOn(o); pinned = true;
      const m = canvas.current!.getBoundingClientRect(); const l = links[o.l], ends = [l.from[1], l.to[1]].map((y) => m.top + ((y - TOP) / H) * m.height); if (Math.min(...ends) < 20 || Math.max(...ends) > innerHeight - 20) { const over = canvas.current!.parentElement!; still = performance.now() + 900; over.style.pointerEvents = "none"; setTimeout(() => { over.style.pointerEvents = ""; }, 900);   // the page moves under a still mouse: that is no new choice
        canvas.current!.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" }); } };
    list.addEventListener("pointerover", show); list.addEventListener("focusin", show); list.addEventListener("pointerleave", hide); list.addEventListener("focusout", leave); list.addEventListener("click", press);
    return () => { list.removeEventListener("pointerover", show); list.removeEventListener("focusin", show); list.removeEventListener("pointerleave", hide); list.removeEventListener("focusout", leave); list.removeEventListener("click", press); };
  }, [links, setOn, stop]);

  // a note opened by a finger closes with a tap anywhere else (a scroll ends in pointercancel, so it leaves the note), and any note with Escape
  useEffect(() => {
    const off = (e: globalThis.PointerEvent) => { if (lit.current && e.pointerType === "touch" && !(e.target as Element).closest?.(".f-hit, .m-field, .m-hit, .t-tap, .f-track, .f-play, [data-pair]")) setOn(null); }, esc = (e: globalThis.KeyboardEvent) => { if (e.key === "Escape" && lit.current) setOn(null); };
    document.addEventListener("pointerup", off); document.addEventListener("keydown", esc);
    return () => { document.removeEventListener("pointerup", off); document.removeEventListener("keydown", esc); };
  }, [setOn]);

  const set = (p: number) => { stop(); whole.current = false; setAvg(false); place(Math.max(0, Math.min(n - 1, p))); redraw.current(); };
  useEffect(() => { join({ set, rest: back, play: () => (play.current ? stop() : go()) }); });
  useEffect(() => { onHour(avg ? null : h, playing); }, [avg, h, playing, onHour]);
  const at = (e: PointerEvent<HTMLDivElement>) => { const b = track.current!.getBoundingClientRect(); set(Math.round(((e.clientX - b.left) / b.width) * (n - 1))); };
  const keys = (e: KeyboardEvent) => {
    if (e.altKey || e.ctrlKey || e.metaKey) return;   // the browser's own keys stay the browser's
    if ((e.target as HTMLElement).closest(".k-rest")) return;   // that button goes when an hour is chosen
    const slider = (e.target as HTMLElement).getAttribute("role") === "slider";
    const step: Record<string, number> = { ArrowRight: 1, ArrowLeft: -1, ...(slider ? { ArrowUp: 1, ArrowDown: -1, PageUp: 24, PageDown: -24 } : {}) };
    if (e.key in step) { e.preventDefault(); set(avg ? (step[e.key] > 0 ? 0 : n - 1) : h + step[e.key]); } else if (slider && e.key === "Home") { e.preventDefault(); set(0); } else if (slider && e.key === "End") { e.preventDefault(); set(n - 1); }
  };

  // ---- what the pointer, the finger or the keyboard is on
  const name = (id: string) => regions.find((r) => r.id === id)?.name ?? (id === "CAN" ? "Canada" : "Mexico");
  /** Who a region trades with, largest first: what it sends and what it takes, each at least 100 megawatts. */
  const trade = (id: string) => { const all = links.flatMap((l, i) => { if (!touches(l, id)) return []; const v = flow(i) * (l.a === id ? 1 : -1); return Math.abs(v) < 50 ? [] : [{ who: name(l.a === id ? l.b : l.a), v }]; }).sort((p, q) => Math.abs(q.v) - Math.abs(p.v)), list = (s: typeof all) => s.slice(0, 3).map((q) => `${q.who.replace(/ /g, "\u00a0")}\u00a0${gw(q.v)}`).join(", "); const out = all.filter((q) => q.v > 0), into = all.filter((q) => q.v < 0), r1 = (v: number) => Math.round(v / 100) / 10, off = out.length < 4 && into.length < 4 && Math.abs(all.reduce((a, q) => a + r1(q.v), 0) - r1(net(regions.find((q) => q.id === id)!))) > 0.05; return [out.length ? `To ${list(out)}` : "", into.length ? `From ${list(into)}` : ""].filter(Boolean).map((t, i, a) => (off && i === a.length - 1 ? `${t}, rounded` : t)); };
  const tell = (on: On) => {
    if (!on) return null;
    if ("r" in on) {
      const r = regions.find((q) => q.id === on.r)!, held = r.demand.flatMap((q, i) => (q === null ? [] : [i])), d = avg ? (held.length ? mid(r.demand) : null) : r.demand[h], v = net(r);   // the net is over every hour, as the flows are; a share of its use is given only where that use is held for every hour
      return { x: r.x, y: r.y, head: r.name, lines: [d === null ? "Use missing for this hour" : `${gw(d)} GW in use${avg ? " on average" : ""}`, Math.abs(v) < 50 ? "Sends out what it takes in" : `${v >= 0 ? "Sends out" : "Takes in"} ${gw(v)} GW net${avg ? "" : " this hour"}${v < 0 && d && (!avg || held.length === n) && Math.abs(v) / d >= 0.005 ? `, ${Math.round((100 * Math.abs(v)) / d)}% of its use` : ""}`, ...(avg && d !== null && held.length < n ? [`Average use leaves out ${n - held.length} of ${n} hours`] : [])] };
    }
    const l = links[on.l], v = flow(on.l), a = arcs[on.l], k = 2 * Math.floor(a.len / 2), most = l.mw.reduce<number>((m, q) => Math.max(m, (q ?? 0) * (v >= 0 ? 1 : -1)), 0);   // the most that way: a line that turns has another figure for the other
    return { x: a.pts[k], y: a.pts[k + 1], head: v >= 0 ? `${name(l.a)} to ${name(l.b)}` : `${name(l.b)} to ${name(l.a)}`, lines: [`${Math.abs(Math.round(v)).toLocaleString("en-US")} MW ${avg ? "on average" : "this hour"}`, `${Math.round(most).toLocaleString("en-US")} MW at the week\u2019s most`] };
  };
  /** Where a flow's figure is written: beside its line, on the outer side. */
  const wordAt = (l: Link, i: number): [number, number] => { const a = arcs[i], under = a.pts[2 * Math.floor(a.len / 2) + 1] > homeY, k = 2 * Math.floor(a.len * (under ? (l.a === home ? 0.68 : 0.32) : 0.5)); return [a.pts[k] - (under ? 34 : 18) - (l.a === "CAL" && l.b === "NW" ? 16 : 0), a.pts[k + 1] + (under ? 38 : -26)]; };
  const note = tell(on), idle = tell({ r: first.includes(home) ? home : first[0] })!;   // with nothing touched, a phone's row reads the lead's own region
  // the note stands where it covers the least of the names and figures drawn on the map, measured as they stand; it moves only when it speaks of something else
  const tip = useRef<HTMLParagraphElement>(null), told = useRef("");
  useLayoutEffect(() => {
    const el = tip.current, what = note ? JSON.stringify(on) + avg : ""; if (!el || !note) { told.current = ""; return; }
    if (told.current === what) return; told.current = what;
    const room = el.parentElement!, B = room.getBoundingClientRect(), w = el.offsetWidth, t = el.offsetHeight, x = B.left + (note.x / W) * B.width, y = B.top + ((note.y - TOP) / H) * B.height;
    const drawn = [...room.querySelectorAll(".f-name, .m-say, .m-land, .m-key text, .m-gives, .m-takes, .m-even")].map((q) => { const b = q.getBoundingClientRect(); return { left: b.left, right: b.right, top: b.top, bottom: b.bottom, much: /m-(gives|takes|even)/.test(q.getAttribute("class") ?? "") ? 1 : 60 }; }).filter((q) => q.right > q.left);
    links.forEach((l, i) => { if (Math.abs(flow(i)) < 40 || !(on && ("r" in on ? touches(l, on.r) : on.l === i))) return; for (let k = 0; k < arcs[i].len; k += 4) { const px = B.left + (arcs[i].pts[2 * k] / W) * B.width, py = B.top + ((arcs[i].pts[2 * k + 1] - TOP) / H) * B.height; drawn.push({ left: px, right: px + 1, top: py, bottom: py + 1, much: 0.5 }); } });   // then the lines it speaks of, which weigh less than any name
    if (on && "r" in on) { const g = room.querySelector<SVGGeometryElement>(`[data-g="${on.r}"]`), b = g?.getBBox(); if (g && b) for (let gx = b.x; gx < b.x + b.width; gx += 16) for (let gy = b.y; gy < b.y + b.height; gy += 16) if (g.isPointInFill(new DOMPoint(gx, gy))) { const px = B.left + (gx / W) * B.width, py = B.top + ((gy - TOP) / H) * B.height; drawn.push({ left: px, right: px + 8, top: py, bottom: py + 10, much: 0.04 }); } }   // and the ground it describes, least of all
    const places: number[][] = []; for (let p = -w - 300; p <= 300; p += 6) for (let q = -t - 260; q <= 260; q += 6) { const d = Math.hypot(Math.max(0, p, -p - w), Math.max(0, q, -q - t)); if (d >= 16) places.push([p, q, d]); }   // never on the point itself
    const cost = ([p, q, d]: number[]) => { const l = x + p, u = y + q, out = Math.max(0, B.left - l) + Math.max(0, l + w - B.right) + Math.max(0, B.top - u) + Math.max(0, u + t - B.bottom);
      return out * 400 + d + drawn.reduce((m, r) => m + r.much * Math.max(0, Math.min(l + w, r.right + 4) - Math.max(l, r.left - 4)) * Math.max(0, Math.min(u + t, r.bottom + 3) - Math.max(u, r.top - 3)), 0); };
    const best = places.reduce((m, p) => (cost(p) < cost(m) ? p : m));
    el.style.setProperty("--tx", `${Math.round(best[0])}px`); el.style.setProperty("--ty", `${Math.round(best[1])}px`);
  });
  // a finger's first tap reads the region, its second closes the note, whose link opens the page; a mouse has read it already
  const open = (id: string) => (e: MouseEvent) => { if (performance.now() - wired.current < 700) { e.preventDefault(); return; }   // a phone aims a tap on a line at the nearest link: the line keeps it
    e.preventDefault(); if (finger.current && e.detail !== 0) { stop(); setOn(on && "r" in on && on.r === id ? null : { r: id }); } else onPick(id); };
  const c = clock(hours[h]);
  return (
    <figure className="f-lead-fig" aria-labelledby="lead-title" onKeyDown={keys} onPointerDownCapture={(e) => { finger.current = e.pointerType === "touch"; }}>
      <figcaption className="f-lead-top">
        <h2 id="lead-title">{title}<sup><a href="#note-3" aria-label="Note 3">3</a></sup></h2>
        <div><p className="f-now" aria-live="off">{avg ? "The week\u2019s average" : <><span>{c.day},</span> <span>{c.hour} Eastern</span></>}</p>
        {!avg && <button type="button" className="f-avg" onClick={(e) => { (e.currentTarget.nextElementSibling as HTMLElement | null)?.focus({ preventScroll: true }); back(); }}><span>Average</span></button>}
        <button type="button" className="f-play" onClick={() => (playing ? stop() : go())} aria-label={playing ? "Pause the week" : "Play the week"}>
          <svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true">{playing ? <path d="M5 3h3.5v14H5zM11.500 3H15v14h-3.500z" /> : <path d="M5 2.500 17 10 5 17.500z" />}</svg><span>{playing ? "Pause" : avg ? "Play the week" : "Play"}</span>
        </button></div>
      </figcaption>
      <div className="f-map">
        <svg viewBox={`0 ${TOP} ${W} ${H}`} role="img" aria-label={`Map of EIA's ${regions.length} regions of the Lower 48 and the power crossing between them, ${avg ? "the week's average" : `${c.day}, ${c.hour} Eastern`}`}>
          {regions.map((r) => <path key={r.id} d={r.ground} fillRule="evenodd" className={`m-ground${on && "r" in on && on.r === r.id ? " g-on" : r.id === picked ? " g-story" : ""}`} />)}<path d={states} className="m-states" />{regions.map((r) => <path key={r.id} d={r.ground} fillRule="evenodd" className="m-edge" />)}<path d={outline} className="m-outline" />
          {links.map((l, i) => { const v = flow(i); return Math.abs(v) < 40 ? null : <path key={`${l.a}${l.b}`} d={arcs[i].d} className={isFirst(l) ? "m-arc m-first" : isNext(l) ? "m-arc m-next" : l.abroad ? "m-arc m-abroad" : "m-arc"} style={{ strokeWidth: width(v), opacity: !on || ("r" in on ? touches(l, on.r) : on.l === i) ? 1 : 0.3 }} />; })}
        </svg>
        <canvas ref={canvas} aria-hidden="true" />
        <svg viewBox={`0 ${TOP} ${W} ${H}`} aria-hidden="true" className="f-marks" onPointerLeave={(e) => { if (e.pointerType !== "touch") setOn(null); }}>
          {regions.map((r) => <path key={r.id} d={r.ground} fillRule="evenodd" data-g={r.id} className="m-field" onPointerEnter={(e) => { if (e.pointerType !== "touch") setOn({ r: r.id }); }} onPointerLeave={(e) => { if (e.pointerType !== "touch") setOn(null); }} onClick={() => { if (performance.now() - wired.current < 700) return; if (finger.current) { stop(); setOn(on && "r" in on && on.r === r.id ? null : { r: r.id }); } else onPick(r.id); }} />)}
          {links.map((l, i) => <path key={i} d={arcs[i].d} className="m-hit" data-l={`${l.a}-${l.b}`} onPointerEnter={(e) => { if (e.pointerType !== "touch") setOn({ l: i }); }} onPointerLeave={(e) => { if (e.pointerType !== "touch") setOn(null); }} onPointerUp={(e) => { if (e.pointerType === "touch") { wired.current = performance.now(); stop(); setOn({ l: i }); } }} />)}
          {links.map((l, i) => { const v = flow(i); return Math.abs(v) < 40 ? null : <path key={`h${i}`} d="M-6,-6.500 7,0 -6,6.500z" transform={headOf(arcs[i], v)} className={isFirst(l) ? "m-head h-first" : isNext(l) ? "m-head h-next" : l.abroad ? "m-head h-abroad" : "m-head"} style={{ opacity: !on || ("r" in on ? touches(l, on.r) : on.l === i) ? 1 : 0.2 }} />; })}
          {links.map((l, i) => { const v = flow(i), top = isFirst(l), [x, y] = wordAt(l, i); return !top && (l.abroad || !(touches(l, home) || (story && touches(l, story))) || Math.abs(v) < 500) ? null : <text key={`s${i}`} x={x} y={y} textAnchor="end" className={top ? (story ? "m-say" : "m-say m-sole") : touches(l, home) ? `m-say m-also${isNext(l) ? " m-red" : ""}` : "m-say m-also m-past"} style={{ opacity: !on || ("r" in on ? touches(l, on.r) : on.l === i) ? 1 : 0 }}>{gw(v)} GW</text>; })}
          {links.filter((l) => l.abroad && ["CAN-MIDW", "MEX-TEX"].includes(`${l.a}-${l.b}`)).map((l) => { const p = l.a === "CAN" || l.a === "MEX" ? l.from : l.to, id = l.a === "CAN" || l.b === "CAN" ? "CAN" : "MEX", south = id === "MEX"; return ["CAN-MIDW", "CAN-NW", "CAN-CENT", "CAN-NY", "CAN-NE", "MEX-TEX"].includes(`${l.a}-${l.b}`) ? <text key={`${l.a}${l.b}`} x={p[0] + (south ? -8 : l.b === "NY" ? -12 : l.b === "NE" ? -6 : 10)} y={p[1] + (south ? 16 : l.b === "NY" ? -6 : l.b === "NE" ? -4 : 4)} textAnchor={south || l.b === "NY" || l.b === "NE" ? "end" : "start"} className="m-land">{name(id)}</text> : null; })}
          {links.map((l, i) => { const at = BESIDE[`${l.a}-${l.b}`], v = flow(i); const rule = RULE[`${l.a}-${l.b}`], opacity = !on || ("r" in on ? touches(l, on.r) : on.l === i) ? 1 : 0; return !at || isFirst(l) || touches(l, home) || (story && touches(l, story)) || !(l.abroad || listed.includes(`${l.a}-${l.b}`)) || Math.abs(v) < 500 ? null : <g key={`e${i}`} className="m-east" style={{ opacity }}>{rule && <line x1={rule[0]} y1={rule[1]} x2={rule[2]} y2={rule[3]} />}<text x={at[0]} y={at[1]} className={l.abroad ? "m-say m-also m-east m-sky" : "m-say m-also m-east"}>{avg && two[`${l.a}-${l.b}`] ? two[`${l.a}-${l.b}`] : `${gw(v)} GW`}{doubt.includes(`${l.a}-${l.b}`) && "\u2020"}</text></g>; })}
          <g className="m-key" transform="translate(0 470)">
            {story && <><rect x="0" y="-42" width="16" height="12" className="k-ground" /><text x="24" y="-31">EIA&rsquo;s {name(story)}</text></>}
            <text y="0">Gigawatts crossing</text>
            {KEY_MW.map((v, i) => <g key={v} transform={`translate(${i * 58} 20)`}><line x1="0" x2="40" style={{ strokeWidth: width(v) }} /><line x1="4" x2="38" className="k-dots" style={{ strokeWidth: 1.6 + v / 1800 }} /><text x="20" y="23">{v / 1000}</text></g>)}
            <text y="78">Gigawatts net, in or out</text>
            {KEY_MW.map((v, i) => { const rad = disc(v); return <circle key={v} cx={20 + i * 58} cy="102" r={rad - 0.75} />; })}
            {KEY_MW.map((v, i) => <text key={v} x={20 + i * 58} y="136" className="k-n">{v / 1000}</text>)}
          </g>
          {regions.map((r) => { const v = net(r), rad = disc(v); return <circle key={r.id} cx={r.x} cy={r.y} r={v <= -50 ? rad - 1.2 : rad} className={Math.abs(v) < 50 ? "m-even" : v >= 0 ? "m-gives" : "m-takes"} />; })}
        </svg>
        {regions.map((r) => { const rad = disc(net(r)); return <a key={r.id} href="#region" onClick={open(r.id)} onPointerEnter={(e) => { if (e.pointerType !== "touch") setOn({ r: r.id }); }} onPointerLeave={(e) => { if (e.pointerType !== "touch") setOn(null); }} onFocus={(e) => { if (e.currentTarget.matches(":focus-visible")) setOn({ r: r.id }); }} onBlur={() => { const o = lit.current; if (!finger.current && o && "r" in o && o.r === r.id) setOn(null); }} aria-label={`${r.name}: ${tell({ r: r.id })!.lines.join(", ")}. Show its week below`} className="f-hit" style={{ left: `${(100 * r.x) / W}%`, top: `${(100 * (r.y - TOP)) / H}%` }}><span data-r={r.id} className={`f-name f-${SIDE[r.id]}`} style={{ ["--r" as string]: `${(100 * rad) / W}cqw` }}>{SHORT[r.id] ? <><em>{r.name}</em><i>{SHORT[r.id]}</i></> : r.name}</span></a>; })}
        {!note && <p className="f-hint"><b>{idle.head}</b>{[...idle.lines, ...trade(first.includes(home) ? home : first[0])].map((t) => <span key={t}>{t}{apart && / GW net/.test(t) && <sup><a href="#note-1" aria-label="Note 1">1</a></sup>}</span>)}<em>Tap any region</em><a className="t-tap" href="#region" onClick={(e) => { e.preventDefault(); onPick(home); }}>See its week</a></p>}
        {note && <p className="f-tip" ref={tip} style={{ ["--x" as string]: `${(100 * note.x) / W}%`, ["--y" as string]: `${(100 * (note.y - TOP)) / H}%` }}><b aria-hidden="true">{note.head}</b>{note.lines.filter((t) => !/^Average use leaves out/.test(t)).map((t) => <span key={t} aria-hidden="true">{t}</span>)}{on && "r" in on && trade(on.r).map((t) => <span key={t} className="t-more" aria-hidden="true">{t}</span>)}{note.lines.filter((t) => /^Average use leaves out/.test(t)).map((t) => <span key={t} aria-hidden="true">{t}</span>)}{on && "r" in on && <em><span className="t-click" aria-hidden="true">Click for its week</span><a className="t-tap" tabIndex={-1} aria-label={`See the week of ${note.head}`} href="#region" onClick={(e) => { e.preventDefault(); onPick(on.r); }}>See its week</a></em>}</p>}
      </div>
      <p className="sr-only" role="status">{note ? (playing ? note.head : `${note.head}: ${note.lines.join(", ")}`) : ""}</p>
      <ul className="sr-only" aria-label={avg ? "Every exchange, the week's average" : "Every exchange, this hour"}>{playing ? null : links.map((l, i) => { const v = flow(i); return <li key={i}>{v >= 0 ? `${name(l.a)} to ${name(l.b)}` : `${name(l.b)} to ${name(l.a)}`}, {gw(v)} gigawatts</li>; })}</ul>
      <ul className="f-key">
        <li><i className="k-gives" /><span>Sends more than it takes</span></li>
        <li><i className="k-takes" /><span>Takes more than it sends</span></li>
        {regions.some((r) => Math.abs(net(r)) < 50) && <li><i className="k-even" />In balance</li>}
        <li className="k-line">{dots("#F39A1F")}{story ? `${name(story)} and ${name(home)}` : "Largest exchange"}</li>
        {other && <li className="k-line">{dots("#EC6A5A")}{name(other)} and {name(home)}</li>}
        <li className={other ? "k-line k-land" : "k-line"}>{dots("#6FB1C9")}Canada and Mexico</li>
        {avg && <li className="k-few"><span>Smaller flows unnumbered{doubt.length > 0 && <>; &dagger; the two sides&rsquo; own figures<sup><a href="#note-2" aria-label="Note 2">2</a></sup></>}</span></li>}
        {avg && <li className="k-list"><b>The largest flows, GW{doubt.length > 0 && <small>&dagger; by each side</small>}</b>{[...links].map((l, i) => ({ l, v: flow(i) })).sort((p, q) => Math.abs(q.v) - Math.abs(p.v)).slice(0, 5).map(({ l, v }) => <span key={`${l.a}${l.b}`}>{v >= 0 ? `${name(l.a)} to ${name(l.b)}` : `${name(l.b)} to ${name(l.a)}`}<i>{two[`${l.a}-${l.b}`] || gw(v)}{doubt.includes(`${l.a}-${l.b}`) && <>&dagger;</>}</i></span>)}</li>}
        <li className="k-tap">Tap any region</li>
        {avg && <li className="k-rest"><button type="button" onClick={() => { rest.current = !rest.current; setResting(rest.current); rouse.current(); }}>{resting ? "Start motion" : "Pause motion"}</button></li>}
        <li className="k-small">Thicker lines carry more, up to {gw(Math.max(...links.map((_, i) => Math.abs(flow(i)))))} GW. Bigger circles send or take more, net.{story && ` The lighter area is EIA\u2019s ${name(story)}.`}</li>
      </ul>
      <div className="f-scrub">
        <div className="f-demand">
          <p>{avg && <i className="d-dash" aria-hidden="true" />}<b>{Math.round(using / 1000)}&nbsp;GW</b> in use{avg ? " on average" : ""} across the Lower&nbsp;48{avg && <em>Eastern&nbsp;time{lo > 0 && `; scale starts at ${lo / 1000}\u00a0GW`}</em>}</p>
          <div ref={track} className="f-track" role="slider" tabIndex={0} aria-label="Hour of the week" aria-valuemin={0} aria-valuemax={n - 1} aria-valuenow={h} aria-valuetext={avg ? `The week's average: ${Math.round(using / 1000)} gigawatts in use` : `${c.day}, ${c.hour} Eastern: ${Math.round(demand[h] / 1000)} gigawatts in use`}
            onFocus={(e) => { if (e.currentTarget.matches(":focus-visible")) stop(); }}
            onPointerDown={(e) => { swipe.down(e); drag.current = true; e.currentTarget.setPointerCapture(e.pointerId); if (e.pointerType !== "touch") at(e); }} onPointerMove={(e) => { if (drag.current && swipe.along(e)) at(e); }} onPointerUp={(e) => { if (drag.current && e.pointerType === "touch") at(e); drag.current = false; }} onPointerCancel={() => { drag.current = false; }}>
            <svg viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true">
              {midnights.map((m) => <line key={m.i} x1={X(m.i)} x2={X(m.i)} y1="0" y2="100" className="d-day" />)}
              <line x1="0" x2="1000" y1="100" y2="100" className="d-level" />{levels.map((v) => <line key={v} x1="0" x2="1000" y1={level(v)} y2={level(v)} className="d-level" />)}
              <path d={line} className="d-line" />
              <g ref={head} transform={`translate(${X(start)} 0)`} style={{ opacity: avg ? 0 : 1 }}><line y1="-4" y2="104" className="d-head" /></g>
            </svg>
            {avg && <b className="d-knob" aria-hidden="true"><svg viewBox="0 0 22 22" width="22" height="22"><circle cx="11" cy="11" r="10" /><path d="M8.500 7 4.500 11l4 4zM13.500 7l4 4-4 4z" /></svg><span className="d-ask">Drag<em> for any hour</em></span></b>}
            {avg && <i className="d-mean" aria-hidden="true" style={{ top: `calc((100% - 20px) * ${Y(using) / 100})` }} />}
            {levels.map((v, i) => <i key={v} className={i === Math.floor(levels.length / 2) ? "d-say" : "d-say d-more"} style={{ top: `calc((100% - 20px) * ${level(v) / 100})` }}>{v} GW</i>)}
            <i className="d-say" style={{ top: "calc(100% - 20px)" }}>{lo / 1000} GW</i>
            {[Math.max(...demand), Math.min(...demand)].map((v, i) => { const k = demand.indexOf(v); return <i key={i} aria-hidden="true" className={i ? "d-end d-low" : "d-end"} style={{ left: `${X(k) / 10}%`, top: `calc((100% - 20px) * ${Y(v) / 100})` }}>{i ? "low" : "high"} {Math.round(v / 1000)}</i>; })}
            {midnights[0]?.i > 3 && <span className="d-stub">{clock(hours[0]).day.slice(0, 3)}</span>}{midnights.slice(0, 7).map((m) => <span key={m.i} style={{ left: `${X(m.i) / 10}%` }}>{m.c.day.slice(0, 3)}<em> {m.c.day.slice(4)}</em></span>)}
          </div>
        </div>
      </div>
    </figure>
  );
}
