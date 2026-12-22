"use client";
// Chain 985 (session 33003), Research direction B: the first years of a finding draw themselves and stop; the reader says
// where the line ends; the real years then draw to the real answer. Left alone, it answers by itself after a few seconds.
import { useRef, useState } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { say, type Run } from "../_lib/finding";

export type Card = Run & { id: string; q: string; short: string; title: string; sentence: string; source: string; day: string };
const DRAW = 2200, WAIT = 3000, REST = 2400;          // milliseconds: the years given, the wait for a guess, the years revealed
const W = 760, H = 300, L = 8, R = 120, T = 14, B = 4;

export function Guess({ cards }: { cards: Card[] }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null);
  const [at, setAt] = useState(0), [t, setT] = useState(0), [guess, setGuess] = useState<number | null>(null), [shown, setShown] = useState(false);
  const c = cards[at], n = c.values.length, cut = Math.max(2, Math.ceil(n * 0.42)) - 1;
  const top = Math.max(...c.values), max = top * 1.3, step = 10 ** -c.fmt.decimals;
  const mark = guess ?? c.values[cut];                                 // no guess yet: "if nothing changed"
  const waiting = guess !== null && !shown;                            // a hand is on it: wait for the button
  const end = DRAW + WAIT + REST, now = calm ? (shown ? end : DRAW) : t;
  useFrames(!calm && t < end && !(waiting && t >= DRAW), box, (dt) => setT((x) => Math.min(end, x + dt)));
  const seen = now <= DRAW ? (now / DRAW) * cut : now <= DRAW + WAIT ? cut : cut + ((now - DRAW - WAIT) / REST) * (n - 1 - cut);
  const done = now >= end, open = now > DRAW + WAIT;
  const x = (i: number) => L + (i / (n - 1)) * (W - L - R), y = (v: number) => H - B - (Math.max(0, v) / max) * (H - B - T);
  const whole = Math.floor(seen), part = seen - whole;
  const pts = c.values.slice(0, whole + 1).map((v, i) => [x(i), y(v)]);
  if (part > 0 && whole < n - 1) pts.push([x(seen), y(c.values[whole] + part * (c.values[whole + 1] - c.values[whole]))]);
  const head = pts[pts.length - 1], given = pts.slice(0, cut + 1), rest = pts.slice(cut);
  const path = (p: number[][]) => p.map(([a, b], i) => `${i ? "L" : "M"}${a.toFixed(1)} ${b.toFixed(1)}`).join("");
  const go = (i: number) => { setAt(i); setT(0); setGuess(null); setShown(false); };
  const show = () => { setShown(true); setT(Math.max(t, DRAW + WAIT + 1)); };
  const pc = (v: number) => `${(100 * v) / W}%`;
  const last = c.values[n - 1], off = mark - last;
  return (
    <div className="grid gap-x-12 gap-y-6 lg:grid-cols-[minmax(0,1fr)_300px]" ref={box}>
      <section className="min-w-0" aria-label="Guess where the line ends">
        <h2 className="m-0 max-w-[42ch] font-serif font-semibold leading-tight" style={{ fontSize: "clamp(24px, 2.6vw, 32px)" }}>{c.q}</h2>
        <div className="relative mt-4">
          <svg viewBox={`0 0 ${W} ${H}`} className="block w-full" role="img" aria-label={done ? c.sentence : `${c.title}. The years to ${c.labels[cut]} are drawn; the rest are hidden until you guess.`}>
            <rect x={x(cut)} y={T} width={x(n - 1) - x(cut)} height={H - B - T} fill="var(--color-paper)" />
            <line x1={L} x2={W - R} y1={H - B} y2={H - B} stroke="var(--color-ink)" />
            <path d={path(given)} fill="none" stroke="var(--color-ink)" strokeWidth="3" strokeLinejoin="round" />
            {now >= DRAW ? <><line x1={x(cut)} y1={y(c.values[cut])} x2={x(n - 1)} y2={y(mark)} stroke="var(--color-muted)" strokeWidth="2" strokeDasharray="5 5" /><circle cx={x(n - 1)} cy={y(mark)} r="6" fill="#fff" stroke="var(--color-muted)" strokeWidth="2" /></> : null}
            {open ? <path d={path(rest)} fill="none" stroke="var(--color-accent)" strokeWidth="4" strokeLinejoin="round" /> : null}
            {head ? <circle cx={head[0]} cy={head[1]} r="6" fill={open ? "var(--color-accent)" : "var(--color-ink)"} /> : null}
          </svg>
          {/* the words are the page's own type, not the drawing's: a phone shrinks a drawing's words with it */}
          {done ? <span aria-hidden="true" className="absolute text-sm font-semibold tabular-nums text-accent" style={{ left: `calc(${pc(x(n - 1))} + 10px)`, top: `${(100 * y(last)) / H}%`, transform: "translateY(-50%)" }}>{say(last, c.fmt)}</span> : null}
          <div aria-hidden="true" className="relative h-5 text-xs text-muted">{[0, cut, n - 1].map((i) => <span key={i} className="absolute" style={{ left: pc(x(i)), transform: i ? "translateX(-50%)" : undefined }}>{c.labels[i]}</span>)}</div>
        </div>
        <div className="mt-3 grid items-end gap-x-6 gap-y-3 sm:grid-cols-[minmax(0,1fr)_auto]">
          <label className="block text-sm font-semibold">{guess === null ? "Slide to your guess" : "Your guess"}: <span className="font-mono tabular-nums">{guess === null ? (open ? "none given" : "none yet") : say(guess, c.fmt)}</span>
            <input type="range" min="0" max={max} step={step} value={mark} disabled={open} aria-valuetext={say(mark, c.fmt)} onChange={(e) => setGuess(Number(e.target.value))} className="mt-1 block h-[44px] w-full" style={{ accentColor: "var(--color-accent)" }} />
          </label>
          <button type="button" onClick={done ? () => go(at) : show} disabled={open && !done} className="min-h-[44px] min-w-[136px] border border-ink bg-white px-4 text-sm font-semibold disabled:border-muted disabled:text-muted">{done ? "Guess again" : "Show the answer"}</button>
        </div>
        <div className="mt-4 min-h-[112px] border-t border-ink pt-3 sm:min-h-[92px]" aria-live="polite">
          {done ? <>
            <p className="m-0 max-w-[68ch] text-base font-semibold">{c.sentence}</p>
            <p className="m-0 mt-1 text-sm">{guess === null ? `Had it stayed where it was in ${c.labels[cut]}, it would be ${say(mark, c.fmt)}.` : Math.abs(off) <= last * 0.05 ? `You said ${say(guess, c.fmt)}. Within five percent. Do you do this for a living?` : `You said ${say(guess, c.fmt)}: ${off > 0 ? "too high" : "too low"}, by ${say(Math.abs(off), c.fmt)}.`}</p>
          </> : <p className="m-0 text-sm text-muted">{waiting ? "Take your time. The line will not move until you ask it to." : "No guess? Fine. It answers by itself in a moment."}</p>}
        </div>
        <p className="m-0 mt-2 max-w-[68ch] text-xs text-muted">{c.source}</p>
      </section>
      <nav aria-label="Questions">
        <h2 className="m-0 text-sm font-semibold">{cards.length} lines to guess</h2>
        <ul className="m-0 mt-2 list-none border-t border-ink p-0">
          {cards.map((x, i) => <li key={x.id} className="border-b border-rule"><button type="button" aria-pressed={i === at} onClick={() => go(i)} className={`min-h-[44px] w-full py-2 text-left text-sm hover:text-accent ${i === at ? "font-semibold text-accent" : "text-ink"}`}>{x.short}</button></li>)}
        </ul>
      </nav>
    </div>
  );
}
