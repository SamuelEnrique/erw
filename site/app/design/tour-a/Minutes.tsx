"use client";
// Chain 985 (session 33052), Tour direction A: the ten minutes as one line, a piece a stop, as wide as its time; a mark walks it and the page says where it is.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import type { TourStop } from "../_lib/final";

export function Minutes({ tour }: { tour: TourStop[] }) {
  const all = tour.reduce((s, t) => s + t.seconds, 0), N = Math.round(all / 5), box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9600), sec = Math.min(all, run.at * 5), from = tour.map((_, i) => tour.slice(0, i).reduce((s, t) => s + t.seconds, 0)), done = run.at >= N, k = done ? 0 : from.reduce((a, s, i) => (sec >= s ? i : a), 0), t = tour[k], clock = (s: number) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`, place = (100 * (run.calm || run.ended ? sec : Math.min(all, run.x * 5))) / all;
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{done ? <>{tour.length} stops in <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(all / 60)} minutes</span>. The first is &ldquo;{tour[0].title}&rdquo;.</> : <>At {clock(sec)} you are at <span className="text-accent">{t.title}</span>.</>}</Say></div>
      <div className="mt-2 flex flex-wrap items-center gap-x-5 gap-y-2"><SiteLink href="/tour/1" className="flex min-h-[48px] items-center px-6 text-base font-semibold no-underline"><span className="flex min-h-[48px] items-center px-6" style={{ background: "var(--color-accent)", color: "#FFFFFF", margin: "0 -24px" }}>Start the tour</span></SiteLink><span className="text-sm text-muted">Leave when you like. Every stop is a page of its own.</span></div>
      <div className="relative mt-6 flex" style={{ height: 40, gap: 2 }} role="img" aria-label={tour.map((x) => `${x.title}, ${x.seconds} seconds`).join("; ")}>{tour.map((x, i) => <span key={x.href} className="block h-full" style={{ flex: `${x.seconds} 0 0`, background: i === k ? "var(--color-accent)" : from[i] < sec || done ? "var(--color-ink)" : "#E3DACA" }} />)}<span aria-hidden="true" className="absolute block" style={{ left: `calc(${place}% - 1px)`, top: -6, bottom: -6, width: 3, background: "var(--color-ink)", outline: "2px solid #FFFFFF" }} /></div>
      <div aria-hidden="true" className="mt-2 flex justify-between text-xs tabular-nums"><span>0:00</span><span>{clock(Math.round(all / 120) * 60)}</span><span>{clock(all)}</span></div>
      <p className="m-0 mt-2 min-h-[144px] text-base sm:min-h-[48px]" style={{ maxWidth: "92ch" }}>{t.line}</p>
      <ol className="m-0 mt-3 grid list-none grid-cols-1 gap-x-10 border-t border-ink p-0 sm:grid-cols-2">{tour.map((x, i) => <li key={x.href} className="flex items-center gap-3 border-b border-rule text-sm" style={{ minHeight: 38 }}><span className="w-[22px] text-right font-mono tabular-nums text-muted">{i + 1}</span><SiteLink href={`/tour/${i + 1}`} className="link-body flex min-h-[36px] flex-1 items-center" ><span style={{ fontWeight: i === k ? 700 : 400 }}>{x.title}</span></SiteLink><span className="font-mono tabular-nums text-muted">{clock(x.seconds)}</span></li>)}</ol>
      <Slide run={run} now={`${clock(sec)}, ${t.title}`}><strong className="inline-block w-[56px] tabular-nums">{clock(sec)}</strong></Slide>
      <Note>The times are what we think a first look takes, not a measure of readers. The stops and their order are those of today&apos;s tour.</Note>
    </div>
  );
}
