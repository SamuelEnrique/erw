"use client";
// Chain 985 (session 33003), Research direction A: the finding's sentence, its chart drawing itself from its own figures (the
// site's own Stage), and every other day beside it with the two figures it turns on. The list does the filter's work.
import { useRef, useState } from "react";
import { Stage } from "@/components/research/motion/Stage";
import type { Finding } from "@/components/research/motion/types";
import { dayWords } from "@/lib/dailyrules";
import { pair } from "../_lib/finding";

export function Fortnight({ all }: { all: Finding[] }) {
  const [at, setAt] = useState(0), top = useRef<HTMLDivElement>(null);
  const f = all[at];
  if (!f) return <p className="m-0">No finding is approved yet.</p>;
  const pick = (i: number) => { setAt(i); if (window.innerWidth < 1024) top.current?.scrollIntoView({ block: "start" }); };
  const p = pair(f);
  return (
    <div className="grid gap-x-12 gap-y-10 lg:grid-cols-[minmax(0,1fr)_380px]">
      <div className="min-w-0 scroll-mt-4" ref={top}>
        <p className="m-0 text-sm text-muted">{at === 0 ? "The newest finding, " : "The finding of "}{dayWords(f.date)}: {f.topic}</p>
        <h2 className="m-0 mt-2 max-w-[40ch] font-serif font-semibold leading-tight" style={{ fontSize: "clamp(24px, 2.6vw, 32px)" }} aria-live="polite">{f.sentence}</h2>
        {p ? (
          <dl className="m-0 mt-5 flex flex-wrap gap-x-12 gap-y-3 border-t border-ink pt-3">
            <div><dt className="text-xs text-muted">{p.at}</dt><dd className="m-0 font-serif text-[32px] font-semibold leading-none tabular-nums">{p.a}</dd></div>
            <div><dt className="text-xs text-muted">{p.bt}</dt><dd className="m-0 font-serif text-[32px] font-semibold leading-none tabular-nums text-accent">{p.b}</dd></div>
          </dl>
        ) : null}
        <div className="mt-5"><Stage key={f.id} f={f} /></div>
      </div>
      <nav aria-label="Every finding" className="min-w-0">
        <h2 className="m-0 font-serif text-[22px] font-semibold leading-tight">All {all.length}, newest first</h2>
        <ul className="m-0 mt-3 list-none border-t border-ink p-0">
          {all.map((x, i) => {
            const q = pair(x), on = i === at;
            return (
              <li key={x.id} className="border-b border-rule">
                <button type="button" aria-pressed={on} onClick={() => pick(i)} className={`grid min-h-[44px] w-full grid-cols-[minmax(0,1fr)_auto] gap-x-4 py-2.5 text-left text-sm leading-snug hover:text-accent ${on ? "text-accent" : "text-ink"}`}>
                  <span className={on ? "font-semibold" : ""}>{x.title}</span>
                  <span className="text-right font-mono text-xs leading-snug tabular-nums">{q ? <>{q.a}<br />{q.b}</> : null}</span>
                </button>
              </li>
            );
          })}
        </ul>
        <p className="m-0 mt-2 text-xs text-muted">The two figures are the ones each finding turns on: its first and last year, or the largest and the place it names.</p>
      </nav>
    </div>
  );
}
