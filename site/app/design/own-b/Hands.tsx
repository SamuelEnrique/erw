"use client";
// Chain 985 (session 33038), Storage owners direction B: eight areas; the bars take one more owner at a time, one to ten, and fill with their share.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { slide } from "../_lib/use";
import { HAS, g1, type Own } from "../_lib/more";

export function Hands({ own }: { own: Own }) {
  const N = 9, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), s = run.calm || run.ended ? { i: run.at, next: run.at, e: 0, near: run.at } : slide(run.x, N), k = s.near + 1, gs = Object.keys(own).filter((g) => g !== "us").sort((a, b) => own[b].run[4] - own[a].run[4]), at = (g: string, i: number) => own[g].run[i], most = gs.reduce((a, g) => (at(g, k - 1) > at(a, k - 1) ? g : a), gs[0]), least = gs.reduce((a, g) => (at(g, k - 1) < at(a, k - 1) ? g : a), gs[0]), low = (g: string) => HAS[g].replace(/^The /, "the ").replace(/^Outside/, "outside"), inn = (g: string) => (g === "spp" ? "on the Plains" : g === "outside_isos" ? low(g) : `in ${low(g)}`), W = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"];
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{k === 1 ? "The largest owner has" : <>The {W[k]} largest owners have</>} <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(at(most, k - 1))} percent</span> of the batteries {inn(most)}, and <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(at(least, k - 1))}</span> {inn(least)}.</Say></div>
      <div className="mt-3 border-t border-ink">{gs.map((g) => { const v = at(g, s.i) + (at(g, s.next) - at(g, s.i)) * s.e; return (
        <div key={g} role="group" aria-label={`${HAS[g]}: the five largest of ${own[g].n} owners have ${Math.round(at(g, 4))} percent, the ten largest ${Math.round(at(g, 9))}`} className="grid grid-cols-[minmax(0,1fr)_52px] items-center gap-x-4 border-b border-rule py-1.5 sm:grid-cols-[210px_minmax(0,1fr)_52px_170px]"><span className="text-base" style={{ fontWeight: g === most || g === least ? 700 : 400 }}>{HAS[g]}</span><span aria-hidden="true" className="relative order-last col-span-2 mt-1.5 block sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 22, background: "#F3EEE3" }}><span className="absolute inset-y-0 left-0 block" style={{ width: `${v}%`, background: g === most || g === least ? "var(--color-accent)" : "var(--color-ink)" }} /></span><span className="text-right font-mono text-base tabular-nums">{Math.round(at(g, k - 1))}%</span><span className="hidden text-right text-sm tabular-nums text-muted sm:block">{g1(own[g].mw)} GW, {own[g].n} owners</span></div>); })}</div>
      <Slide run={run} now={`The ${W[k]} largest`}><span className="inline-block w-[130px]">The <strong>{k === 1 ? "largest" : `${W[k]} largest`}</strong></span></Slide>
      <Note>The share of each area&apos;s battery power that its largest owners hold. The owners are the names on EIA&apos;s form: a company that puts each project in a company of its own appears many times, so the true shares are larger. Batteries running in September 2026. Source: EIA, Form 860M.</Note>
    </div>
  );
}
