"use client";
// Chain 985 (session 33063), Demos direction B: one question at a time, across the page, then its answer; the three are chapters.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Slide, useRun } from "../_lib/stage";
import type { DemoData } from "../_lib/last";
import { pieces } from "../demo-a/demos";

const PER = 33;
export function One({ demos }: { demos: DemoData }) {
  const P = pieces(demos), N = 3 * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9600), k = Math.min(2, Math.floor(run.at / PER)), u = run.at >= N ? 1 : (run.x - k * PER) / PER, p = P[k];
  return (
    <div ref={box}>
      <div className="grid items-center gap-x-14 gap-y-4 lg:grid-cols-[minmax(0,2fr)_minmax(0,3fr)]">
        <div className="lg:min-h-[330px]"><p className="m-0 text-sm text-muted">{p.title}</p>
          <h2 className="m-0 mt-2 leading-tight" style={{ fontSize: "clamp(28px, 3.6vw, 46px)" }}>{p.ask}</h2>
          <p className="m-0 mt-4 min-h-[104px] font-serif text-xl font-semibold leading-snug" style={{ visibility: u > 0.66 ? "visible" : "hidden" }}>{p.answer}</p>
          <div className="mt-3 flex"><SiteLink href={p.href} className="flex min-h-[48px] items-center no-underline"><span className="flex min-h-[48px] items-center px-6 text-base font-semibold" style={{ background: "var(--color-accent)", color: "#FFFFFF" }}>{p.go}</span></SiteLink></div></div>
        <div><div className="sm:hidden">{p.draw(u, 350, 230)}</div><div className="hidden sm:block">{p.draw(u, 640, 340)}</div></div>
      </div>
      <div className="mt-4 grid grid-cols-3 gap-x-2 sm:gap-x-5">{P.map((x, i) => <button key={x.id} type="button" aria-pressed={i === k} onClick={() => run.to(i * PER + PER - 1)} className="min-h-[64px] bg-white px-0 pt-2 text-left text-sm leading-tight" style={{ fontWeight: i === k ? 700 : 400, color: i === k ? "var(--color-accent)" : "var(--color-ink)" }}><span aria-hidden="true" className="mb-2 block h-[4px]" style={{ background: "#E3DACA" }}><span className="block h-full" style={{ width: `${Math.min(1, Math.max(0, run.at >= N ? 1 : (run.x - i * PER) / PER)) * 100}%`, background: "var(--color-accent)" }} /></span>{x.ask}</button>)}</div>
      <Slide run={run} now={p.ask}><span className="inline-block w-[80px]">Demo <strong className="tabular-nums">{k + 1}</strong> of 3</span></Slide>
      <Note>{p.note} Drawn from the same figures as the tools, not filmed. EIA, Form EIA-930; ERCOT.</Note>
    </div>
  );
}
