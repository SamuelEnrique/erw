"use client";
// Chain 985 (session 33052), Tour direction B: the tour as fourteen figures, one a stop; each is large, says what it is in one sentence, and opens its page.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Slide, useRun } from "../_lib/stage";
import type { TourStop } from "../_lib/final";

const PER = 6;
export function Figures({ tour }: { tour: TourStop[] }) {
  const S = tour.map((t, i) => ({ ...t, n: i + 1 })).filter((t) => t.fig), N = S.length * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9700), k = Math.min(S.length - 1, Math.floor(run.at / PER)), t = S[k], minutes = Math.round(tour.reduce((s, x) => s + x.seconds, 0) / 60);
  return (
    <div ref={box}>
      <div className="border-t border-ink pt-5" style={{ minHeight: 236 }}>
        <p className="m-0 text-sm text-muted">Stop {t.n} of {tour.length}: <strong className="text-ink">{t.title}</strong></p>
        <p className="m-0 mt-2 font-serif font-semibold tabular-nums text-accent" style={{ fontSize: "clamp(40px, 7.4vw, 96px)", lineHeight: 1.04, maxWidth: "none" }}>{t.fig}</p>
        <p className="m-0 mt-3 font-serif font-semibold leading-snug" style={{ fontSize: "clamp(20px, 2vw, 26px)", maxWidth: "56ch" }}>{t.says}</p></div>
      <div className="mt-4 flex flex-wrap items-center gap-x-6 gap-y-2"><SiteLink href="/tour/1" className="flex min-h-[48px] items-center no-underline"><span className="flex min-h-[48px] items-center px-6 text-base font-semibold" style={{ background: "var(--color-accent)", color: "#FFFFFF" }}>Start the tour</span></SiteLink><SiteLink href={`/tour/${t.n}`} className="link-body flex min-h-[48px] items-center text-base">Begin at this stop</SiteLink><span className="text-sm text-muted">{tour.length} stops, about {minutes} minutes in all.</span></div>
      <ol className="m-0 mt-6 grid list-none grid-cols-2 gap-x-5 gap-y-1 border-t border-ink p-0 pt-3 sm:grid-cols-4 lg:grid-cols-7" aria-label="The stops with a figure">{S.map((x, i) => <li key={x.href}><button type="button" aria-pressed={i === k} onClick={() => run.to(i * PER)} className="flex min-h-[58px] w-full flex-col justify-center bg-white px-0 text-left" style={{ borderTop: `3px solid ${i === k ? "var(--color-accent)" : "transparent"}` }}><span className="text-sm font-semibold leading-tight tabular-nums" style={{ color: i === k ? "var(--color-accent)" : "var(--color-ink)" }}>{x.fig}</span><span className="text-xs leading-tight text-muted">{x.title}</span></button></li>)}</ol>
      <Slide run={run} now={`${t.title}: ${t.fig}`}><span className="inline-block w-[104px]">Figure <strong className="tabular-nums">{k + 1}</strong> of {S.length}</span></Slide>
      <Note>Every figure is on the page of its stop or in a table behind it. Two stops, the Energy Digest and Grid conditions, change by the day and have no figure here. MW is power at one moment; MWh is energy; TBtu, a trillion British thermal units, is how the government counts fuel.</Note>
    </div>
  );
}
