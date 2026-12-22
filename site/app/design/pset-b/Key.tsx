"use client";
// Chain 985 (session 33061), a problem set, direction B: the sheet and its key side by side, and a class of 45 minutes going by: each answer appears when its time is up.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { figure, type Part, type Sheet } from "../_lib/last";

const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], plainDates = (t: string) => t.replace(/(\d{4})-(\d\d)-(\d\d)/g, (_, y, m, d) => `${Number(d)} ${MON[Number(m) - 1]} ${y}`);
const MIN = 45, say = (a: Part[]) => a.map((p, i) => typeof p === "string" ? <span key={i}>{plainDates(p)}</span> : <strong key={i} className="tabular-nums">{figure(p)}</strong>);
export function Key({ sheet }: { sheet: Sheet }) {
  const Q = sheet.questions, per = MIN / Q.length, box = useRef<HTMLDivElement>(null), run = useRun(box, MIN, 9400), m = run.at, k = Math.min(Q.length - 1, Math.floor(m / per)), done = Math.floor(run.x / per + 1e-9), end = m >= MIN;
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{end ? <>Time. <span className="text-accent">Five answers,</span> and every one can be looked up.</> : <>Minute {m} of {MIN}: <span className="text-accent">question {k + 1}</span>.</>}</Say></div>
      <div className="mt-3 flex h-[14px] gap-[2px]" aria-hidden="true">{Q.map((q, i) => <span key={q.id} className="relative block flex-1" style={{ background: "#E3DACA" }}><span className="absolute inset-y-0 left-0 block" style={{ width: `${Math.min(1, Math.max(0, run.x / per - i)) * 100}%`, background: i === k && !end ? "#8C1515" : "#2E2D29" }} /></span>)}</div>
      <div className="mt-4 hidden gap-x-10 border-b border-ink pb-1 text-sm font-semibold lg:grid lg:grid-cols-2"><span>The student&apos;s sheet</span><span>The teacher&apos;s copy</span></div>
      <ol className="m-0 list-none p-0">{Q.map((q, i) => <li key={q.id} className="grid gap-x-10 gap-y-2 border-b border-rule py-3 lg:grid-cols-2" style={{ minHeight: 92 }}>
        <p className="m-0 text-base leading-snug" style={{ fontWeight: i === k && !end ? 600 : 400 }}>{i + 1}. {plainDates(q.q)}</p>
        <div style={{ minHeight: 48 }}>{i < done ? <p className="m-0 text-base leading-snug">{say(q.answer)}</p> : <div aria-label="The answer is not shown yet" role="img"><span className="mt-5 block border-b border-dashed border-muted" /><span className="mt-6 block border-b border-dashed border-muted" /></div>}</div></li>)}</ol>
      <div className="mt-3 flex flex-wrap gap-x-8 gap-y-1"><SiteLink href={`/learn/problems/${sheet.slug}`} className="link-body flex min-h-[44px] items-center text-base">Print the sheet</SiteLink><SiteLink href={`/learn/problems/${sheet.slug}?teacher=1`} className="link-body flex min-h-[44px] items-center text-base">Print the teacher&apos;s copy</SiteLink></div>
      <Slide run={run} now={`minute ${m}`}><span className="inline-block w-[96px]">Minute <strong className="tabular-nums">{m}</strong></span></Slide>
      <Note>&ldquo;{sheet.title}&rdquo;, the edition of 21 November 2026. The nine minutes a question are an even share of the 45 the teacher&apos;s note gives. ERCOT is the Texas grid, CAISO the Californian. EIA, Form EIA-930; California ISO; the ERW&apos;s carbon intensity.</Note>
    </div>
  );
}
