"use client";
// Chain 985 (session 33064), the page a visitor meets at a tool still in review, direction A: it says so in one line, then offers one figure at a time from a tool that is open.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Slide, useRun } from "../_lib/stage";
import type { TourStop } from "../_lib/final";

const PER = 8;
export function Meanwhile({ stops, open }: { stops: TourStop[]; open: string[] }) {
  const S = stops.filter((t) => t.fig && open.includes(t.href.split("?")[0])), N = S.length * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9700), k = Math.min(S.length - 1, Math.floor(run.at / PER)), t = S[k];
  return (
    <div ref={box}>
      <p className="m-0 text-lg">It will open when it has been checked. <strong>{open.length} pages are open now.</strong> Here is one of them.</p>
      <div className="mt-5 border-t border-ink pt-5" style={{ minHeight: 262 }}>
        <p className="m-0 font-serif font-semibold tabular-nums text-accent" style={{ fontSize: "clamp(40px, 7vw, 90px)", lineHeight: 1.05, maxWidth: "none" }}>{t.fig}</p>
        <p className="m-0 mt-3 font-serif text-xl font-semibold leading-snug" style={{ maxWidth: "56ch" }}>{t.says}</p>
        <SiteLink href={t.href} className="mt-4 inline-flex min-h-[48px] items-center no-underline"><span className="flex min-h-[48px] items-center px-6 text-base font-semibold" style={{ background: "var(--color-accent)", color: "#FFFFFF" }}>{t.title}</span></SiteLink></div>
      <Slide run={run} now={`${t.title}: ${t.fig}`}><span className="inline-block w-[96px]"><strong className="tabular-nums">{k + 1}</strong> of {S.length}</span></Slide>
      <div className="mt-2 flex flex-wrap gap-x-8"><SiteLink href="/" className="link-body flex min-h-[44px] items-center text-base">Home</SiteLink><SiteLink href="/tour" className="link-body flex min-h-[44px] items-center text-base">The ten-minute tour</SiteLink><SiteLink href="/data" className="link-body flex min-h-[44px] items-center text-base">All the data</SiteLink></div>
      <Note>The heading is the same at every closed address. The pages counted as open are those the launch audit of 22 December 2026 does not hold back; the real page would read the release list.</Note>
    </div>
  );
}
