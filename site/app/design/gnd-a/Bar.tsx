"use client";
// Chain 985 (session 33049), Map of resources direction A: the reader raises the bar, and the places that no longer clear it go pale.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { Lit, UNIT, latOf, type Ground, type Layer } from "../_lib/ground";

const FROM: Record<Layer, number> = { wind: 4, sun: 3.2 }, STEP: Record<Layer, number> = { wind: 0.1, sun: 0.05 }, N = 50, WHAT: Record<Layer, string> = { wind: "wind", sun: "sun" };
export function Bar({ ground: g }: { ground: Ground }) {
  const [l, setL] = useState<Layer>("wind"), box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8800), V = g[l], bar = Math.round((FROM[l] + STEP[l] * run.at) * 100) / 100, size = (i: number) => Math.cos((latOf(g, i) * Math.PI) / 180), all = V.reduce((s: number, v, i) => (v === null ? s : s + size(i)), 0), left = V.reduce((s: number, v, i) => (v === null || v < bar ? s : s + size(i)), 0), pct = (100 * left) / all, share = pct >= 99.5 ? "All" : pct < 1 ? "Less than 1 percent" : `${Math.round(pct)} percent`, unit = l === "wind" ? "meters a second" : "kWh a square meter a day";
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>Ask for {bar.toFixed(l === "wind" ? 1 : 2)} {unit} of {WHAT[l]}. <span className="whitespace-nowrap tabular-nums text-accent">{share}</span> of the lower 48 {share === "All" ? "has it" : "is left"}.</Say></div>
      <div className="mt-3 grid items-end gap-x-10 gap-y-4 lg:grid-cols-[minmax(0,800px)_minmax(0,1fr)]">
        <Lit g={g} color={(i) => (V[i]! >= bar ? "#8C1515" : "#E8E0D0")} say={`The lower 48 in cells of about 40 km: ${share} at ${bar} ${UNIT[l]} or more`} />
        <div><p className="m-0 font-mono tabular-nums" style={{ fontSize: 44, lineHeight: 1.1 }}>{share === "All" ? "100%" : pct < 1 ? "<1%" : `${Math.round(pct)}%`}</p><p className="m-0 mt-1 text-sm text-muted">of the land, at {bar.toFixed(l === "wind" ? 1 : 2)} or more</p><p className="m-0 mt-4 flex items-center gap-2 text-sm"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 14, height: 14 }} />clears the bar</p><p className="m-0 mt-1 flex items-center gap-2 text-sm"><span aria-hidden="true" className="inline-block" style={{ width: 14, height: 14, background: "#E8E0D0" }} />falls short</p></div></div>
      <div className="mt-2 flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Look for" value={l} onPick={(q) => { setL(q as Layer); run.restart(); }} of={[["wind", "wind, 100 meters up"], ["sun", "sun on flat ground"]]} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={`${bar} ${unit}`}><strong className="inline-block w-[60px] tabular-nums">{bar.toFixed(l === "wind" ? 1 : 2)}</strong></Slide></div></div>
      <Note>A long-run average from a model, not a measurement at your site: wind over 2007 to 2013 at 100 meters, sun over 1998 to 2016. Each cell is about 40 km across, the mean of the finer cells in it, so one good ridge can hide in a poor cell. Good wind is not a wind farm: it needs land, a line and a buyer. Alaska and Hawaii are on the full map. Credit: U.S. Department of Energy, NLR and ALLIANCE, whose notice is kept with the figures.</Note>
    </div>
  );
}
