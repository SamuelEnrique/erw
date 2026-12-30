"use client";
// Chain 985 (session 33003), Ask direction B: nine subjects on one line of years. A year hand sweeps from 1986 to now; each
// subject's bar grows from the first day its table holds. Pressing a subject puts its ready question in the box.
import { useRef, useState } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { QuestionBox } from "../_lib/askparts";

export type Subject = { name: string; table: string; from: string; to: string; rows: number; ready: string | null };
const SWEEP = 7600;
const yr = (d: string) => Number(d.slice(0, 4)) + (Number(d.slice(5, 7)) - 1) / 12 + (Number(d.slice(8, 10)) - 1) / 365;

export function Reach({ subjects }: { subjects: Subject[] }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null);
  const [t, setT] = useState(0), [play, setPlay] = useState(true), [at, setAt] = useState(() => subjects.findIndex((s) => s.table === "interconnection_durations_summary"));
  const running = play && !calm && t < SWEEP;
  useFrames(running, box, (dt) => setT((x) => Math.min(SWEEP, x + dt)));
  const A = 1986, Z = Math.max(...subjects.map((s) => yr(s.to))), hand = A + (Z - A) * (calm ? 1 : t / SWEEP);
  const pc = (y: number) => `${(100 * (y - A)) / (Z - A)}%`, year = Math.floor(hand), open = subjects.filter((s) => yr(s.from) <= hand && Number(s.to.slice(0, 4)) >= year).length, s = subjects[at];
  return (
    <div className="flex flex-col gap-6" ref={box}>
      <QuestionBox wide value={s.ready ?? ""} />
      <section aria-label="How far back each subject goes">
        <div className="flex flex-wrap items-end justify-between gap-x-10 gap-y-2">
          <p className="m-0 font-serif text-[22px] font-semibold leading-tight sm:text-[28px]">Ask about <span className="tabular-nums text-accent">{year}</span> and {open === 1 ? "one subject answers" : `${open} of these ${subjects.length} answer`}.</p>
          <button type="button" disabled={calm} onClick={() => { if (t >= SWEEP) { setT(0); setPlay(true); } else setPlay((x) => !x); }} className="min-h-[44px] min-w-[96px] border border-muted bg-white px-4 text-sm">{calm ? "All years" : running ? "Pause" : t >= SWEEP ? "Again" : "Play"}</button>
        </div>
        <ul className="m-0 mt-3 list-none border-t border-ink p-0">
          {subjects.map((x, i) => {
            const a = yr(x.from), b = Math.min(yr(x.to), hand), on = i === at;
            return (
              <li key={x.table} className="border-b border-rule">
                <button type="button" aria-pressed={on} onClick={() => setAt(i)} className="grid min-h-[44px] w-full items-center gap-x-6 gap-y-1 py-2 text-left sm:grid-cols-[180px_minmax(0,1fr)_150px]">
                  <span className={`text-sm ${on ? "font-semibold text-accent" : "text-ink"}`}>{x.name}</span>
                  <span className="relative block h-[14px] bg-paper">{b > a ? <span className="absolute inset-y-0 block" style={{ left: pc(a), width: `max(3px, ${(100 * (b - a)) / (Z - A)}%)`, background: on ? "var(--color-accent)" : "var(--color-ink)" }} /> : null}<span className="absolute inset-y-[-3px] block w-px bg-accent" style={{ left: pc(hand) }} /></span>
                  <span className="font-mono text-xs text-muted sm:text-right">{x.from.slice(0, 7)} to {x.to.slice(0, 7)}</span>
                </button>
              </li>
            );
          })}
        </ul>
        <p className="m-0 mt-3 max-w-[72ch] text-xs text-muted"><strong className="text-ink">{s.name}:</strong> table {s.table}, {s.rows.toLocaleString("en-US")} rows, {s.from} to {s.to}. {s.ready ? "Its ready question is in the box." : "No ready question yet: write your own."} Spans from ERW&apos;s own list of what it holds; a place inside a table can start later.</p>
      </section>
    </div>
  );
}
