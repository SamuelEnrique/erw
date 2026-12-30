"use client";
// Chain 985 (session 33002), Thesis Builder direction B, "The sieve": every series of the builder's catalog is one square,
// in the catalog's own order. A niche is picked; the series that share no word with it fade as the catalog is read, and the
// eighty a run is offered are left. The counts are the builder's own rule run on its own catalog (warehouse/thesis/series.py).
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { SAYS, monthAt, n0, readings, scale, words, type Catalog, type Niche } from "../_lib/thesis";

const READ = 4200, KEEP = 2200;          // milliseconds: the catalog read once, then the eighty picked out
type Props = { catalog: Catalog; niches: Niche[] };

export function Sieve({ catalog, niches }: Props) {
  const calm = useCalm();
  const [at, setAt] = useState(() => Math.max(0, niches.findIndex((x) => x.id === "wires"))), [ms, setMs] = useState(0), [play, setPlay] = useState(true), [w, setW] = useState(1120);
  const box = useRef<HTMLDivElement>(null), wrap = useRef<HTMLDivElement>(null), canvas = useRef<HTMLCanvasElement>(null), t = useRef(0);
  const n = niches[at], N = catalog.series, now = calm ? READ + KEEP : ms, done = now >= READ + KEEP;
  const hits = useMemo(() => new Set(n.hits), [n]), rank = useMemo(() => new Map(n.kept.map((k, i) => [k, i])), [n]);
  useEffect(() => { const el = wrap.current; if (!el) return; const o = new ResizeObserver(([e]) => setW(Math.floor(e.contentRect.width))); o.observe(el); return () => o.disconnect(); }, []);
  const running = play && !calm && !done;
  useFrames(running, box, (dt) => { t.current = Math.min(READ + KEEP, t.current + dt); setMs(t.current); });
  const again = () => { t.current = 0; setMs(0); setPlay(true); };

  // the cell is the largest whole number of pixels that keeps the field near 260 px deep on a desk, 400 on a phone
  const cell = w >= 700 ? 4 : 3, cols = Math.max(1, Math.floor(w / cell)), rows = Math.ceil(N / cols);
  const read = Math.min(N, Math.floor((N * now) / READ)), keep = now <= READ ? 0 : Math.min(n.kept.length, Math.ceil((n.kept.length * (now - READ)) / KEEP));
  const paint = useCallback(() => {
    const c = canvas.current, g = c?.getContext("2d");
    if (!c || !g) return;
    const d = Math.min(2, window.devicePixelRatio || 1);
    c.width = cols * cell * d; c.height = rows * cell * d; g.scale(d, d); g.clearRect(0, 0, cols * cell, rows * cell);
    const s = cell - 1;
    for (let i = 0; i < N; i += 1) {
      const hit = hits.has(i);
      g.fillStyle = i >= read ? "#8F8A80" : hit ? "#2E2D29" : "#E7E1D4";
      g.fillRect((i % cols) * cell, Math.floor(i / cols) * cell, s, s);
    }
    // the eighty, each drawn larger than its cell so that it can be found; the drawn series last, with a ring
    for (const [i, r] of rank) if (r < keep) { const x = (i % cols) * cell, y = Math.floor(i / cols) * cell; g.fillStyle = "#8C1515"; g.fillRect(x - 1, y - 1, s + 2, s + 2); }
  }, [N, cell, cols, rows, read, keep, hits, rank]);
  useEffect(() => { paint(); }, [paint]);

  const left = now < READ ? N - read + n.hits.filter((i) => i < read).length : done ? n.kept.length : n.hits.length;
  const S = SAYS[n.id], u = scale(n), R = readings(n);
  return (
    <div className="flex flex-col gap-6" ref={box}>
      <div className="bg-paper p-5">
        <label htmlFor="pick" className="block text-sm font-semibold">My niche is</label>
        <select id="pick" value={at} onChange={(e) => { setAt(Number(e.target.value)); again(); }} className="mt-1.5 min-h-[48px] w-full border bg-white px-3 text-[16px] sm:text-lg" style={{ fontFamily: "var(--font-sans)" }}>
          {niches.map((x, i) => <option key={x.id} value={i}>{x.niche}</option>)}
        </select>
      </div>
      <div>
        <p className="m-0 font-serif text-[64px] font-semibold leading-none tabular-nums text-accent sm:text-[72px]" data-left="1">{n0(left)}</p>
        <p className="m-0 mt-2 max-w-[68ch] text-base" style={{ minHeight: "3em" }} aria-live={running ? "off" : "polite"}>
          {now < READ ? <>series still standing, of {n0(N)} in {catalog.tables} tables. One that shares no word with the niche steps aside.</>
            : !done ? <>series share a word with the niche. The builder ranks them: the niche&apos;s own words first, then US tables.</>
            : <>are offered to the report, out of {n0(n.hits.length)} that share a word with the niche. The rest of the {n0(N)} stay in the warehouse, unread.</>}
        </p>
      </div>
      <figure className="m-0">
        <div ref={wrap} className="w-full"><canvas ref={canvas} role="img" aria-label={`${n0(N)} squares, one a series of the catalog. ${n.hits.length} share a word with the niche; ${n.kept.length} are offered to the report.`} style={{ width: cols * cell, height: rows * cell }} className="block" /></div>
        <figcaption className="mt-3 flex flex-wrap items-start justify-between gap-x-8 gap-y-3 text-xs text-muted">
          <div className="max-w-[68ch]">
            <p className="m-0 flex flex-wrap gap-x-4 gap-y-1 text-ink">
              {[["#8F8A80", "Not read yet"], ["#E7E1D4", "No word in common"], ["#2E2D29", "Shares a word"], ["#8C1515", "Offered to the report"]].map(([c, k]) => <span key={k} className="inline-flex items-center gap-1.5"><span className="block h-3 w-3" style={{ background: c }} />{k}</span>)}
            </p>
            <p className="m-0 mt-1.5">One square a series, in the catalog&apos;s own order. Words matched: {n.words.join(", ")}. A run also asks a small model for up to twelve words more; none was asked for this page{n.id === "wires" ? ", which uses the words the method note gives for this niche" : ""}. Source: the builder&apos;s own catalog, 2026-12-04.</p>
          </div>
          <button type="button" onClick={done || calm ? again : () => setPlay((v) => !v)} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm text-ink">{done || calm ? "Read it again" : running ? "Pause" : "Play"}</button>
        </figcaption>
      </figure>

      <div className="grid gap-x-12 gap-y-8 border-t border-rule pt-6 lg:grid-cols-[minmax(0,1fr)_336px]">
        <section aria-labelledby="first" className="min-w-0">
          <h2 id="first" className="m-0 font-serif text-[22px] font-semibold leading-tight">The first eight of the eighty</h2>
          <ol className="m-0 mt-3 list-none border-t border-ink p-0">
            {n.titles.slice(0, 8).map((x, i) => (
              <li key={`${x.table}${x.title}${i}`} className="grid grid-cols-[28px_minmax(0,1fr)] gap-x-2 border-b border-rule py-2 sm:grid-cols-[28px_minmax(0,1fr)_190px]">
                <span className="font-mono text-sm text-muted">{i + 1}</span><span className="text-sm [overflow-wrap:anywhere]">{x.title}</span><span className="col-start-2 text-xs tabular-nums text-muted sm:col-start-3 sm:text-right">{x.span.replace(/-01(?= |$)/g, "")}</span>
              </li>
            ))}
          </ol>
          <p className="m-0 mt-2 max-w-[68ch] text-xs text-muted">Named as the catalog names them. A writer picks the few that measure a trend; most of the eighty go home without one.</p>
        </section>
        <section aria-labelledby="one" className="min-w-0">
          <h2 id="one" className="m-0 font-serif text-[22px] font-semibold leading-tight">One of them, read</h2>
          <p className="m-0 mt-3 border-t border-ink pt-3 text-sm">{S.who} {S.did} <strong>{u.say(n.value[R.last])} {u.unit}</strong>{S.of} in {words(monthAt(n, R.last))}, {Math.abs(R.change).toFixed(1)} percent {R.more} than a year earlier.</p>
          <svg viewBox="0 0 336 96" className="mt-3 block w-full" role="img" aria-label={`${S.what}, monthly, ${n.from} to ${n.to}`}>
            <line x1="0" x2="336" y1="95" y2="95" stroke="var(--color-ink)" /><polyline fill="none" stroke="var(--color-accent)" strokeWidth="1.5" points={n.value.map((v, i) => `${((336 * i) / (n.value.length - 1)).toFixed(1)},${(95 - (90 * v) / Math.max(...n.value)).toFixed(1)}`).join(" ")} />
          </svg>
          <p className="m-0 mt-2 text-xs text-muted">Rank {n.rank} of the eighty. {n.from} to {n.to}, from zero. Source: {S.source}; table {n.table}.</p>
        </section>
      </div>
    </div>
  );
}
