"use client";
// Chain 985 (session 33001), home direction A, "The exchange": power crossing between EIA's regions, one dot for every
// 250 MWh, an hour at a time. The motion is the data: a line sends as many dots in an hour as the megawatt-hours EIA
// reports for it, and in the direction they went. Nothing moves that is not a flow.
import { useCallback, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { useCalm, useFrames } from "../_lib/clock";

type Region = { id: string; name: string; x: number; y: number };
type Link = { a: string; b: string; mw: (number | null)[]; abroad: boolean; from: number[]; to: number[] };
type Props = { head: ReactNode; map: { outline: string; states: string }; regions: Region[]; hours: string[]; demand: (number | null)[]; links: Link[]; source: ReactNode };

const DOT = 250;                 // MWh a dot stands for
const HOUR = 1100, TRANSIT = 1900;   // milliseconds an hour is shown, and a dot takes to cross
const BOX = { x: -8, y: -34, w: 984, h: 652 };
const n0 = (v: number) => Math.round(v).toLocaleString("en-US");
/** where a region's name stands against its square, and the shorter name a phone draws */
const LABEL: Record<string, { short: string; phone?: string; side: Side; small?: Side }> = {
  CAL: { short: "California", phone: "Calif.", side: "b" }, NW: { short: "Northwest", side: "l", small: "r" }, SW: { short: "Southwest", side: "b" }, TEX: { short: "Texas", side: "l" }, CENT: { short: "Central", side: "r", small: "l" },
  MIDW: { short: "Midwest", side: "l" }, TEN: { short: "Tennessee", phone: "Tenn.", side: "l" }, SE: { short: "Southeast", side: "l" }, FLA: { short: "Florida", side: "l" }, CAR: { short: "Carolinas", side: "r" },
  MIDA: { short: "Mid-Atlantic", phone: "Mid-Atl.", side: "r" }, NY: { short: "New York", phone: "N.Y.", side: "l" }, NE: { short: "New England", phone: "N. Eng.", side: "r", small: "b" },
};
type Side = "l" | "r" | "t" | "b";
const PLACE: Record<Side, string> = { t: "bottom-full left-1/2 -translate-x-1/2 pb-0.5", b: "top-full left-1/2 -translate-x-1/2 pt-0.5", l: "right-full top-1/2 -translate-y-1/2 pr-0.5", r: "left-full top-1/2 -translate-y-1/2 pl-0.5" };
const words = (id: string) => (id === "CAN" ? "Canada" : id === "MEX" ? "Mexico" : null);

/** a line's path, a shallow arc, always bowed the same way for the same pair */
function curve(l: Link) {
  const [x0, y0] = l.from, [x1, y1] = l.to, dx = x1 - x0, dy = y1 - y0;
  return { x0, y0, x1, y1, cx: (x0 + x1) / 2 - dy * 0.13, cy: (y0 + y1) / 2 + dx * 0.13 };
}
const at = (c: ReturnType<typeof curve>, t: number) => { const u = 1 - t; return [u * u * c.x0 + 2 * u * t * c.cx + t * t * c.x1, u * u * c.y0 + 2 * u * t * c.cy + t * t * c.y1]; };

export function Exchange({ head, map, regions, hours, demand, links, source }: Props) {
  const calm = useCalm();
  const [h, setH] = useState(hours.length - 24);
  const [play, setPlay] = useState(true);
  const [pick, setPick] = useState("");
  const [over, setOver] = useState("");
  const box = useRef<HTMLDivElement>(null), canvas = useRef<HTMLCanvasElement>(null);
  const curves = useMemo(() => links.map(curve), [links]);
  const name = useCallback((id: string) => words(id) ?? regions.find((r) => r.id === id)?.name ?? id, [regions]);
  const running = play && !calm;
  const focus = over || pick;

  // the hour's figures
  const inner = links.filter((l) => !l.abroad);
  const total = inner.reduce((a, l) => a + Math.abs(l.mw[h] ?? 0), 0);
  const busiest = inner.reduce((m, l) => (Math.abs(l.mw[h] ?? 0) > Math.abs(m.mw[h] ?? 0) ? l : m), inner[0]);
  const ranked = [...inner].sort((x, y) => Math.abs(y.mw[h] ?? 0) - Math.abs(x.mw[h] ?? 0));
  const net = (id: string) => links.reduce((a, l) => a + (l.a === id ? l.mw[h] ?? 0 : l.b === id ? -(l.mw[h] ?? 0) : 0), 0);
  const [bf, bt] = (busiest.mw[h] ?? 0) >= 0 ? [busiest.a, busiest.b] : [busiest.b, busiest.a];
  const totals = useMemo(() => hours.map((_, i) => links.filter((l) => !l.abroad).reduce((a, l) => a + Math.abs(l.mw[i] ?? 0), 0)), [hours, links]);
  const most = Math.max(...totals);
  const mine = focus ? links.filter((l) => l.a === focus || l.b === focus).map((l) => ({ other: l.a === focus ? l.b : l.a, out: l.a === focus ? l.mw[h] ?? 0 : -(l.mw[h] ?? 0) })).sort((x, y) => Math.abs(y.out) - Math.abs(x.out)) : [];

  // the dots
  const S = useRef({ clock: 0, into: 0, owed: links.map(() => 0), dots: [] as { l: number; dir: 1 | -1; born: number }[], warm: false });
  const draw = useCallback((hour: number, focused: string) => {
    const c = canvas.current, g = c?.getContext("2d");
    if (!c || !g) return;
    const dpr = Math.min(2, window.devicePixelRatio || 1), W = c.clientWidth, H = c.clientHeight;
    if (c.width !== Math.round(W * dpr)) { c.width = Math.round(W * dpr); c.height = Math.round(H * dpr); }
    const k = (W * dpr) / BOX.w, s = S.current, r = Math.max(1.75, W / 330) * dpr;
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.clearRect(0, 0, c.width, c.height);
    const top = links.reduce((m, l, i) => (!l.abroad && Math.abs(l.mw[hour] ?? 0) > Math.abs(links[m].mw[hour] ?? 0) ? i : m), links.findIndex((l) => !l.abroad));
    const dot = (l: number, dir: number, t: number) => {
      const [x, y] = at(curves[l], dir > 0 ? t : 1 - t), lk = links[l];
      const lit = focused ? lk.a === focused || lk.b === focused : l === top;
      g.fillStyle = lit ? "#8C1515" : "#2E2D29";
      g.globalAlpha = focused && !lit ? 0.16 : 1;
      g.beginPath(); g.arc((x - BOX.x) * k, (y - BOX.y) * k, r, 0, 7); g.fill();
    };
    if (calm) links.forEach((lk, l) => { const mw = lk.mw[hour] ?? 0, n = Math.round(Math.abs(mw) / DOT); for (let i = 0; i < n; i += 1) dot(l, Math.sign(mw), 0.12 + (0.76 * (i + 0.5)) / n); });
    else for (const d of s.dots) dot(d.l, d.dir, (s.clock - d.born) / TRANSIT);
    g.globalAlpha = 1;
  }, [links, curves, calm]);

  const send = useCallback((dt: number, hour: number) => {
    const s = S.current;
    s.clock += dt;
    links.forEach((l, i) => {
      const mw = l.mw[hour] ?? 0;
      s.owed[i] += (Math.abs(mw) / DOT) * (dt / HOUR);
      while (s.owed[i] >= 1) { s.owed[i] -= 1; s.dots.push({ l: i, dir: mw >= 0 ? 1 : -1, born: s.clock }); }
    });
    s.dots = s.dots.filter((d) => s.clock - d.born < TRANSIT);
  }, [links]);

  useFrames(running, box, (dt) => {
    const s = S.current;
    send(dt, h);
    s.into += dt;
    if (s.into >= HOUR) { s.into -= HOUR; setH((v) => (v + 1) % hours.length); }
    draw(h, focus);
  });
  // the first picture is a grid already at work; and a still picture is drawn again when the reader changes something
  useEffect(() => {
    if (!S.current.warm) { S.current.warm = true; for (let i = 0; i < TRANSIT / 16; i += 1) send(16, h); }
    draw(h, focus);
  }, [draw, send, h, focus]);
  useEffect(() => { const again = () => draw(h, focus); window.addEventListener("resize", again); return () => window.removeEventListener("resize", again); }, [draw, h, focus]);

  const step = (d: number) => { setPlay(false); setH((v) => (v + d + hours.length) % hours.length); };
  const when = `${hours[h].slice(0, 10)} ${hours[h].slice(11, 16)} UTC`;
  const btn = "min-h-[44px] min-w-[44px] border border-muted bg-white px-3 text-sm";
  const slide = (e: { currentTarget: HTMLElement; clientX: number }) => { const r = e.currentTarget.getBoundingClientRect(); setH(Math.min(hours.length - 1, Math.max(0, Math.floor((hours.length * (e.clientX - r.left)) / r.width)))); };
  return (
    <div className="grid gap-x-12 gap-y-6 lg:grid-cols-[336px_minmax(0,1fr)] lg:grid-rows-[auto_1fr]" ref={box}>
      <div>{head}</div>
      <div className="order-3 lg:order-none lg:col-start-1 lg:row-start-2">
        <section className="flex flex-col gap-4 bg-paper p-5" aria-label="Choose a region and an hour" style={{ border: 0 }}>
          <label className="flex flex-col gap-1.5 text-[13px] font-semibold">Follow a region
            <select value={pick} onChange={(e) => setPick(e.target.value)} className="min-h-[44px] w-full border bg-white px-2.5 text-[15px] font-normal" style={{ fontFamily: "var(--font-sans)" }}>
              <option value="">All thirteen regions</option>
              {[...regions].sort((a, b) => a.name.localeCompare(b.name)).map((r) => <option key={r.id} value={r.id}>{r.name}</option>)}
            </select>
          </label>
          <div className="flex gap-2" role="group" aria-label="The hour">
            <button type="button" className={btn} onClick={() => step(-1)} aria-label="−1 h, one hour back">&minus;1 h</button>
            <button type="button" className={`${btn} flex-1`} onClick={() => setPlay((v) => !v)} aria-pressed={undefined}>{running ? "Pause" : "Play"}</button>
            <button type="button" className={btn} onClick={() => step(1)} aria-label="+1 h, one hour on">+1 h</button>
          </div>
          <div className="min-h-[150px] text-sm" aria-live={running ? "off" : "polite"} data-readout="1">
            {focus ? (
              <>
                <p className="m-0 font-semibold">{name(focus)} {net(focus) >= 0 ? "sent out" : "took in"} {n0(Math.abs(net(focus)))} MW, net</p>
                <ul className="m-0 mt-1 list-none p-0">
                  {mine.slice(0, 4).map((m) => <li key={m.other} className="flex justify-between gap-3"><span>{m.out >= 0 ? "to" : "from"} {name(m.other)}</span><span className="font-mono">{n0(Math.abs(m.out))}</span></li>)}
                </ul>
              </>
            ) : (
              <>
                <p className="m-0 font-semibold">The busiest lines, MW</p>
                <ul className="m-0 mt-1 list-none p-0">
                  {ranked.slice(0, 5).map((l, i) => <li key={`${l.a}-${l.b}`} className={`flex justify-between gap-3 ${i ? "" : "text-accent"}`}><span>{(l.mw[h] ?? 0) >= 0 ? `${name(l.a)} to ${name(l.b)}` : `${name(l.b)} to ${name(l.a)}`}</span><span className="font-mono">{n0(Math.abs(l.mw[h] ?? 0))}</span></li>)}
                </ul>
              </>
            )}
          </div>
          <p className="m-0 border-t border-rule pt-3 text-xs text-muted">One dot is {DOT} MWh crossing a region line in the hour. A solid square sent out more than it took in; a hollow one took in more.</p>
        </section>
      </div>

      <div className="flex min-w-0 flex-col lg:col-start-2 lg:row-span-2 lg:row-start-1">
        <div className="flex flex-wrap items-end gap-x-10 gap-y-3">
          <p className="m-0">
            <span className="mb-1 block text-xs text-muted">Crossing between US regions, the hour from <span className="tabular-nums">{when}</span></span>
            <span className="inline-block min-w-[5.1ch] font-serif text-[44px] font-semibold leading-none text-accent sm:text-[64px]">{n0(total)}</span>
            <span className="ml-2 font-serif text-[20px] font-semibold sm:text-[24px]">MW</span>
          </p>
          <dl className="m-0 flex flex-wrap gap-x-9 gap-y-2">
            <div><dt className="text-xs text-muted">Of what the Lower 48 used</dt><dd className="m-0 font-mono text-[20px]">{demand[h] ? ((100 * total) / demand[h]!).toFixed(1) : "not held"}<span className="ml-1 font-sans text-xs text-muted">percent</span></dd></div>
            <div><dt className="text-xs text-muted">Busiest line, {name(bf)} to {name(bt)}</dt><dd className="m-0 font-mono text-[20px]">{n0(Math.abs(busiest.mw[h] ?? 0))}<span className="ml-1 font-sans text-xs text-muted">MW</span></dd></div>
          </dl>
        </div>

        <figure className="m-0 mt-1">
          <div className="relative w-full" style={{ aspectRatio: `${BOX.w} / ${BOX.h}` }}>
            <svg viewBox={`${BOX.x} ${BOX.y} ${BOX.w} ${BOX.h}`} className="absolute inset-0 h-full w-full" role="img" aria-label={`Power crossing between the thirteen EIA regions in the hour from ${when}: ${n0(total)} MW, the most from ${name(bf)} to ${name(bt)}`}>
              <path d={map.states} fill="none" stroke="var(--color-rule)" strokeWidth="0.9" />
              <path d={map.outline} fill="none" stroke="var(--chart-light)" strokeWidth="1.1" />
              {curves.map((c, i) => <path key={i} d={`M${c.x0},${c.y0}Q${c.cx},${c.cy} ${c.x1},${c.y1}`} fill="none" stroke="var(--chart-light)" strokeWidth="1" strokeDasharray={links[i].abroad ? "2 4" : undefined} opacity={focus && links[i].a !== focus && links[i].b !== focus ? 0.35 : 0.9} />)}
            </svg>
            <canvas ref={canvas} className="pointer-events-none absolute inset-0 h-full w-full" aria-hidden="true" />
            {regions.map((r) => {
              const L = LABEL[r.id], out = net(r.id) >= 0, on = focus === r.id;
              const tone = `absolute whitespace-nowrap text-xs ${on ? "font-semibold text-accent" : "font-medium text-ink"}`, halo = { textShadow: "0 0 3px #fff, 0 0 3px #fff, 0 0 3px #fff, 0 0 3px #fff" };
              return (
                <button key={r.id} type="button" data-bar="1" aria-pressed={pick === r.id} aria-label={`Follow ${r.name}`} onClick={() => setPick((v) => (v === r.id ? "" : r.id))}
                  onPointerEnter={(e) => { if (e.pointerType === "mouse") setOver(r.id); }} onPointerLeave={() => setOver("")}
                  className="absolute flex h-6 w-6 -translate-x-1/2 -translate-y-1/2 items-center justify-center bg-transparent p-0"
                  style={{ left: `${((r.x - BOX.x) / BOX.w) * 100}%`, top: `${((r.y - BOX.y) / BOX.h) * 100}%` }}>
                  <span className={`block h-[11px] w-[11px] border-2 ${on ? "border-accent" : "border-ink"} ${out ? (on ? "bg-accent" : "bg-ink") : "bg-white"}`} />
                  <span className={`${tone} ${PLACE[L.side]} hidden sm:block`} style={halo}>{L.short}</span>
                  <span className={`${tone} ${PLACE[L.small ?? L.side]} sm:hidden`} style={halo}>{L.phone ?? L.short}</span>
                </button>
              );
            })}
          </div>
          {/* the week, an hour a bar: press or slide along it to go to an hour; the keyboard has the two hour buttons */}
          <div className="mt-2 flex h-11 cursor-pointer touch-pan-y items-end gap-px border-b border-ink" aria-hidden="true" data-week="1"
            onPointerDown={(e) => { setPlay(false); slide(e); }} onPointerMove={(e) => { if (e.buttons) slide(e); }}>
            {totals.map((v, i) => <span key={hours[i]} className={`block min-w-0 flex-1 ${i === h ? "bg-accent" : "bg-muted/45"}`} style={{ height: `${(82 * v) / most}%` }} />)}
          </div>
          <div className="flex justify-between text-xs text-muted"><span>{hours[0].slice(0, 10)}</span><span>{hours[hours.length - 1].slice(0, 10)}</span></div>
          <figcaption className="mt-2 max-w-[68ch] text-xs text-muted"><p className="m-0">{source}</p></figcaption>
        </figure>
      </div>
    </div>
  );
}
