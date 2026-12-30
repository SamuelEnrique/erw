"use client";
// Chain 985 (session 33002), Thesis Builder direction A, "The line comes first": a niche is picked and the real series a
// trend about it could rest on draws itself, a month at a time. The large figure is the value of the month just drawn.
import { useEffect, useRef, useState, type ReactNode } from "react";
import { SiteLink as Link } from "@/components/SiteLink";
import { useCalm, useFrames } from "../_lib/clock";
import { SAYS, monthAt, readings, scale, words, type Niche } from "../_lib/thesis";
import { AskBox } from "../_lib/thesisparts";

const DRAW = 7000, H = 300, TOP = 14, FOOT = 24, LEFT = 38;
const nice = (m: number) => { const p = 10 ** Math.floor(Math.log10(m)); return [1, 2, 2.5, 5, 10].map((k) => k * p).find((k) => k * 4 >= m) ?? 10 * p; };

export function LineFirst({ head, niches }: { head: ReactNode; niches: Niche[] }) {
  const calm = useCalm();
  const [at, setAt] = useState(0), [m, setM] = useState(0), [play, setPlay] = useState(true), [w, setW] = useState(736), [look, setLook] = useState<number | null>(null);
  const box = useRef<HTMLDivElement>(null), fig = useRef<HTMLDivElement>(null), t = useRef(0);
  const n = niches[at], S = SAYS[n.id], u = scale(n), R = readings(n), N = n.value.length;
  const shown = calm ? N - 1 : Math.min(m, N - 1), done = shown === N - 1, here = look ?? shown;
  useEffect(() => { const el = fig.current; if (!el) return; const o = new ResizeObserver(([e]) => setW(Math.round(e.contentRect.width))); o.observe(el); return () => o.disconnect(); }, []);
  const running = play && !calm && !done;
  useFrames(running, box, (dt) => { t.current += dt; setM(Math.min(N - 1, Math.floor((N * t.current) / DRAW))); });
  const again = () => { t.current = 0; setM(0); setPlay(true); setLook(null); };

  const step = nice(Math.max(...n.value) / u.by), max = Math.max(...n.value) / u.by * 1.04;
  const x = (i: number) => LEFT + ((w - LEFT - 6) * i) / (N - 1), y = (v: number) => TOP + (H - TOP - FOOT) * (1 - v / u.by / max);
  const y0 = Number(n.from.slice(0, 4)), y1 = Number(n.to.slice(0, 4)), every = w < 480 ? 10 : 5;
  const years = Array.from({ length: y1 - y0 + 1 }, (_, i) => y0 + i).filter((k) => k % every === 0).map((k) => ({ k, i: (k - y0) * 12 - (Number(n.from.slice(5, 7)) - 1) })).filter((k) => k.i >= 0);
  return (
    <div className="grid gap-x-12 gap-y-8 lg:grid-cols-[336px_minmax(0,1fr)]" ref={box}>
      <div className="flex min-w-0 flex-col gap-6">{head}<div className="hidden lg:block"><AskBox niches={niches} at={at} pick={(i) => { setAt(i); again(); }} /></div></div>
      <section aria-label="A series a trend could rest on" className="min-w-0">
        <p className="m-0 text-xs text-muted">{S.what}, {words(monthAt(n, here))}</p>
        <p className="m-0 mt-1"><span className="font-serif text-[64px] font-semibold leading-none tabular-nums text-accent sm:text-[72px]" data-figure="1">{u.say(n.value[here])}</span><span className="ml-2 font-serif text-2xl font-semibold">{u.unit}</span></p>
        <dl className="m-0 mt-3 flex flex-wrap gap-x-10 gap-y-3">
          {[["Newest month, against a year earlier", `${R.change >= 0 ? "+" : "−"}${Math.abs(R.change).toFixed(1)}`, "percent"], [`Most in a month, ${words(monthAt(n, R.peak))}`, u.say(n.value[R.peak]), u.unit]].map(([k, v, un]) => (
            <div key={k}><dt className="text-xs text-muted">{k}</dt><dd className="m-0 font-mono text-xl">{v} <span className="font-sans text-xs text-muted">{un}</span></dd></div>
          ))}
        </dl>
        <figure className="m-0 mt-5">
          <div ref={fig} className="relative w-full cursor-crosshair touch-pan-y" tabIndex={0} role="img" aria-label={`${S.what}, monthly, ${n.from} to ${n.to}: ${u.say(n.value[N - 1])} ${u.unit} in the newest month. The left and right arrow keys read a month.`}
            onPointerMove={(e) => { const r = e.currentTarget.getBoundingClientRect(), i = Math.round(((e.clientX - r.left - LEFT) / (w - LEFT - 6)) * (N - 1)); setLook(i >= 0 && i <= shown ? i : null); }} onPointerLeave={() => setLook(null)} onBlur={() => setLook(null)}
            onKeyDown={(e) => { const d = e.key === "ArrowLeft" ? -1 : e.key === "ArrowRight" ? 1 : 0; if (d) { e.preventDefault(); setLook(Math.min(shown, Math.max(0, here + d))); } }}>
            <svg width="100%" height={H} viewBox={`0 0 ${w} ${H}`} aria-hidden="true" className="block">
              {Array.from({ length: Math.floor(max / step) + 1 }, (_, i) => i * step).map((v) => (
                <g key={v}><line x1={LEFT} x2={w} y1={y(v * u.by)} y2={y(v * u.by)} stroke={v ? "var(--color-rule)" : "var(--color-ink)"} /><text x={LEFT - 8} y={y(v * u.by) + 4} textAnchor="end" fontSize="12" fill="var(--color-muted)">{v.toLocaleString("en-US")}</text></g>
              ))}
              {years.map((k) => <text key={k.k} x={x(k.i)} y={H - 6} textAnchor="middle" fontSize="12" fill="var(--color-muted)">{k.k}</text>)}
              <polyline fill="none" stroke="var(--color-accent)" strokeWidth="2" strokeLinejoin="round" points={n.value.slice(0, shown + 1).map((v, i) => `${x(i).toFixed(1)},${y(v).toFixed(1)}`).join(" ")} />
              <line x1={x(here)} x2={x(here)} y1={y(n.value[here])} y2={H - FOOT} stroke="var(--color-muted)" strokeDasharray="2 3" />
              <rect x={x(here) - 4} y={y(n.value[here]) - 4} width="8" height="8" fill="var(--color-accent)" />
            </svg>
          </div>
          <figcaption className="mt-2 flex flex-wrap items-start justify-between gap-x-8 gap-y-3">
            <p className="m-0 max-w-[68ch] text-xs text-muted">{u.unit} a month, {n.from} to {n.to}. Source: {S.source}; table {n.table}. <Link href={`/data/methods/${S.method}`}>Method note</Link><br />A series a trend on this niche could rest on, picked by hand for this page. It is not taken from a report.</p>
            <button type="button" onClick={done ? again : () => setPlay((v) => !v)} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{done ? "Draw it again" : running ? "Pause" : "Play"}</button>
          </figcaption>
        </figure>
      </section>
      <div className="lg:hidden"><AskBox name="Ask for a report, on a narrow screen" niches={niches} at={at} pick={(i) => { setAt(i); again(); }} /></div>
    </div>
  );
}
