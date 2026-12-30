"use client";
// Chain 985 (session 33051), Problem sets direction A: ten sets, each a title, a line and three doors; the first question of the set in hand is worked line by line.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { val, type Lesson } from "../_lib/final";

const PER = 5;
export function Teach({ sets, edition }: { sets: Lesson[]; edition: string }) {
  const N = sets.length * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9600), k = Math.min(sets.length - 1, Math.floor(run.at / PER)), s = sets[k], step = run.at >= N ? PER : run.at % PER, q = sets.reduce((a, b) => a + b.n, 0), lines = s.steps.slice(0, 3);
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{run.at >= N ? <><span className="tabular-nums text-accent">{q} questions</span> in {sets.length} sets, all on real figures. Each comes with its answers.</> : <>{s.title}: <span className="whitespace-nowrap text-accent">{s.n} questions, {s.minutes} minutes</span>.</>}</Say></div>
      <div className="mt-3 grid items-start gap-x-12 gap-y-6 border-t border-ink pt-4 lg:grid-cols-[minmax(0,1fr)_400px]">
        <ol className="order-2 m-0 list-none p-0 lg:order-1">{sets.map((l, i) => <li key={l.slug} className="grid grid-cols-1 items-center gap-x-5 border-b border-rule py-2 sm:grid-cols-[minmax(0,1fr)_auto]" style={{ boxShadow: i === k ? "inset 4px 0 0 var(--color-accent)" : undefined, paddingLeft: 14 }}><div><p className="m-0 text-base font-semibold leading-snug">{l.title}</p><p className="m-0 text-xs text-muted">{l.n} questions, about {l.minutes} minutes</p></div>
          <div className="flex flex-wrap gap-x-4 text-sm">{([["Open it", `/learn/problems/${l.slug}`, "with today's figures"], ["Students", `/learn/problems/${l.slug}/${edition}`, "students' copy, to print"], ["Teacher", `/learn/problems/${l.slug}/${edition}/teacher`, "teacher's copy, with the answers"]] as const).map(([w, h, a]) => <SiteLink key={w} href={h} className="link-body flex min-h-[36px] items-center"><span aria-hidden="true">{w}</span><span className="sr-only">{w}: {l.title}, {a}</span></SiteLink>)}</div></li>)}</ol>
        <div className="order-1 p-5 lg:order-2" style={{ background: "#F9F6F0", minHeight: 420 }}><p className="m-0 text-sm text-muted">A question of &ldquo;{s.title}&rdquo;</p><p className="m-0 mt-2 text-lg font-semibold leading-snug">{s.q}</p>
          <ol className="m-0 mt-3 list-none border-t border-rule p-0">{lines.map((x, i) => step > i && <li key={i} className="border-b border-rule py-2 text-sm leading-snug">{x.map(val).join("")}</li>)}</ol>{step > lines.length && <p className="m-0 mt-3 text-base leading-snug"><strong className="text-accent">Answer.</strong> {s.answer.map(val).join("")}</p>}</div></div>
      <Slide run={run} now={s.title}><span className="inline-block w-[84px]">Set <strong className="tabular-nums">{k + 1}</strong> of {sets.length}</span></Slide>
      <Note>For an undergraduate class. &ldquo;Open it&rdquo; is the set with today&apos;s figures, so its answers move. The students&apos; and the teacher&apos;s copies are frozen on 21 November 2026, so a class and its key agree. Every figure is one the site holds, with its table named.</Note>
    </div>
  );
}
