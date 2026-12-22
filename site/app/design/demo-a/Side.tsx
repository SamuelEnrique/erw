"use client";
// Chain 985 (session 33063), Demos direction A: the three side by side, a question over each and its answer under it in words a phone can show.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Slide, useRun } from "../_lib/stage";
import type { DemoData } from "../_lib/last";
import { pieces } from "./demos";

const PER = 33;
export function Side({ demos }: { demos: DemoData }) {
  const P = pieces(demos), N = 3 * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9600), k = Math.min(2, Math.floor(run.at / PER)), at = (i: number) => (run.at >= N ? 1 : Math.min(1, Math.max(0, (run.x - i * PER) / PER)));
  return (
    <div ref={box}>
      <div className="grid gap-x-10 gap-y-10 lg:grid-cols-3">{P.map((p, i) => <section key={p.id} aria-labelledby={`q-${p.id}`} className="flex flex-col"><h2 id={`q-${p.id}`} className="m-0 text-xl" style={{ color: i === k ? "var(--color-accent)" : "var(--color-ink)" }}>{p.ask}</h2><div className="mt-3">{p.draw(at(i), 350, 250)}</div><p className="m-0 mt-3 min-h-[92px] text-base font-semibold leading-snug" style={{ visibility: at(i) > 0.7 ? "visible" : "hidden" }}>{p.answer}</p><p className="m-0 mt-2 flex-1 text-xs text-muted">{p.note}</p><SiteLink href={p.href} className="link-body mt-1 flex min-h-[44px] items-center text-base">{p.go}</SiteLink></section>)}</div>
      <Slide run={run} now={P[k].ask}><span className="inline-block w-[80px]">Demo <strong className="tabular-nums">{k + 1}</strong> of 3</span></Slide>
      <Note>Drawn from the same figures as the tools, not filmed, so the words stay sharp at any size. EIA, Form EIA-930; ERCOT.</Note>
    </div>
  );
}
