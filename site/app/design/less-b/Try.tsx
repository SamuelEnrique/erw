"use client";
// Chain 985 (session 33051), Problem sets direction B: one question on the screen, a moment to think, then the answer in red; the next follows.
import { useRef, useState } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Choose, Note, Say, useRun } from "../_lib/stage";
import { val, type Lesson } from "../_lib/final";

export function Try({ sets, edition }: { sets: Lesson[]; edition: string }) {
  const [k, setK] = useState(2), s = sets[k], N = 60, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8000), think = run.at < 36, left = Math.max(0, 1 - run.x / 36), steps = Math.max(0, Math.min(s.steps.length, Math.ceil((run.at - 40) / 6))), go = (d: number) => { setK((k + d + sets.length) % sets.length); run.restart(); };
  return (
    <div ref={box}>
      <p className="m-0 text-sm text-muted">From &ldquo;{s.title}&rdquo;</p>
      <div className="mt-2 min-h-[330px] sm:min-h-[136px]"><Say wide={66}>{s.q}</Say></div>
      <div aria-hidden="true" className="mt-4" style={{ height: 6, background: "#E8E0D0" }}><span className="block h-full bg-ink" style={{ width: `${100 * left}%` }} /></div>
      <div className="min-h-[300px] pt-5 sm:min-h-[196px]" aria-live="off">{think ? <div className="flex flex-wrap items-center gap-x-6 gap-y-3"><p className="m-0 text-base">Think of a number first.</p><button type="button" onClick={() => run.to(N)} className="min-h-[44px] border border-ink bg-white px-5 text-sm font-semibold text-ink">Show me the answer</button></div>
        : <><p className="m-0 font-serif font-semibold leading-snug" style={{ fontSize: "clamp(20px, 2.1vw, 26px)", maxWidth: "none" }}>{s.answer.map((p, i) => <span key={i} className={typeof p === "string" ? undefined : "whitespace-nowrap tabular-nums text-accent"}>{val(p)}</span>)}</p>
          <ol className="m-0 mt-4 list-none border-t border-rule p-0">{s.steps.slice(0, steps).map((x, i) => <li key={i} className="border-b border-rule py-1.5 text-sm leading-snug">{x.map(val).join("")}</li>)}</ol>{run.at >= N && s.why && <p className="m-0 mt-3 text-base" style={{ maxWidth: "88ch" }}><strong>Why it matters.</strong> {s.why}</p>}</>}</div>
      <div className="mt-4 flex flex-wrap items-center gap-x-4 gap-y-3 border-t border-ink pt-4"><Choose label="Set" value={String(k)} onPick={(q) => { setK(Number(q)); run.restart(); }} of={sets.map((l, i) => [String(i), l.title] as const)} /><button type="button" onClick={() => go(1)} className="min-h-[44px] px-5 text-sm font-semibold" style={{ background: "var(--color-accent)", color: "#FFFFFF", border: "none" }}>Another question</button><button type="button" onClick={() => run.toggle()} disabled={run.calm} className="min-h-[44px] border border-muted bg-white px-4 text-sm">{run.calm ? "Still" : run.running ? "Pause" : run.ended ? "Again" : "Play"}</button>
        <SiteLink href={`/learn/problems/${s.slug}`} className="link-body flex min-h-[44px] items-center text-sm">The other {s.n - 1} questions of this set</SiteLink><SiteLink href={`/learn/problems/${s.slug}/${edition}/teacher`} className="link-body flex min-h-[44px] items-center text-sm">The teacher&apos;s copy</SiteLink></div>
      <Note>One question of each set, with the figures of 21 November 2026, the day the newest printable copy was frozen. The live sets move as the tables do. Every figure is one the site holds, with its table named on the set&apos;s own page.</Note>
    </div>
  );
}
