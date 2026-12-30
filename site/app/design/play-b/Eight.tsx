"use client";
// Chain 985 (session 33015), battery game direction B: no clock. A day in eight parts of three hours; each is buy, wait or sell, and the score moves
// with every tap. All 6,561 plans were tried when the page's file was built, so the best is known.
import { useMemo, useRef, useState } from "react";
import { simulate, type Action } from "@/lib/battery";
import { Choose, Note, Say, useRun } from "../_lib/stage";
import { RULES, placeOf, usd, type Day } from "../_lib/play";
import { hour, ym } from "../_lib/infra";

const WORD: Record<string, string> = { "1": "Buy", "0": "Wait", "-1": "Sell" }, NEXT = (a: Action): Action => (a === 0 ? 1 : a === 1 ? -1 : 0), EMPTY: Action[] = Array(8).fill(0);
export function Eight({ days }: { days: Day[] }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, 8, 8000), [slug, setSlug] = useState("caiso-duck"), d = days.find((x) => x.slug === slug)!, [mine, setMine] = useState<Action[] | null>(null);
  const showing = mine === null, plan = showing ? d.eight.plan.map((a, k) => (k < run.at ? a : 0)) as Action[] : mine, r = useMemo(() => simulate(d.price, plan.flatMap((a) => Array<Action>(12).fill(a)), RULES), [d, plan]);
  const part = (k: number) => d.price.slice(k * 12, k * 12 + 12), mean = Array.from({ length: 8 }, (_, k) => part(k).reduce((s, p) => s + p, 0) / 12), max = Math.max(...d.price), min = Math.min(0, ...d.price), span = max - min || 1, zero = (100 * max) / span, won = !showing && r.score >= d.eight.score - 0.005;
  const full = (k: number) => r.soc[Math.min(r.soc.length - 1, (k + 1) * 12)] / RULES.kwh;
  return (
    <div ref={box}>
      <div style={{ minHeight: "clamp(88px, 7vw, 92px)" }}><Say wide={48}>{showing ? (run.at >= 8 ? <>The best eight choices make <span className="whitespace-nowrap text-accent">{usd(d.eight.score)}</span>. Can you see why?</> : <>One best answer, being filled in: <span className="whitespace-nowrap tabular-nums text-accent">{usd(r.score)}</span> so far.</>) : won ? <><span className="text-accent">{usd(r.score)}</span>. That is the best there is.</> : <>Your eight choices make <span className="whitespace-nowrap tabular-nums text-accent">{usd(r.score)}</span>. The best make {usd(d.eight.score)}.</>}</Say></div>
      <div className="mt-3" style={{ maxWidth: 1120 }}>
        <div className="grid gap-[3px] sm:gap-2" style={{ gridTemplateColumns: "repeat(8, minmax(0, 1fr))" }}>
          {plan.map((a, k) => (
            <div key={k} className="min-w-0">
              <div aria-hidden="true" className="relative" style={{ height: "clamp(150px, 22vw, 240px)", background: "#F7F4EC" }}>{part(k).map((p, j) => <span key={j} className="absolute" style={{ left: `${(100 * j) / 12}%`, width: `${100 / 12}%`, top: `${p >= 0 ? zero - (100 * p) / span : zero}%`, height: `max(1px, ${(100 * Math.abs(p)) / span}%)`, background: a === 1 ? "var(--color-ink)" : a === -1 ? "var(--color-accent)" : "#A39C8D" }} />)}</div>
              <button type="button" onClick={() => { const next = (showing ? EMPTY : plan).slice(); next[k] = NEXT(next[k]); setMine(next); }} aria-label={`${hour(k * 3)} to ${hour((k * 3 + 3) % 24)}, average price ${usd(mean[k])}: ${WORD[a]}. Press to change`} className="mt-1 w-full px-0 text-sm font-semibold" style={{ minHeight: 52, color: a ? "#FFFFFF" : "var(--color-ink)", background: a === 1 ? "var(--color-ink)" : a === -1 ? "var(--color-accent)" : "#FFFFFF", border: `2px solid var(--color-${a === 1 ? "ink" : a === -1 ? "accent" : "muted"})` }}>{WORD[a]}</button>
              <p aria-hidden="true" className="m-0 mt-1 text-center text-xs text-muted">{hour(k * 3).replace(".m.", "").replace("midnight", "12 a").replace("noon", "12 p")}</p>
              <span aria-hidden="true" className="mt-1 block border border-ink" style={{ height: 10 }}><span className="block h-full bg-ink" style={{ width: `${100 * full(k)}%` }} /></span>
            </div>
          ))}
        </div>
        <p className="m-0 mt-1 text-xs text-muted">The thin bar is how full the battery is when that part of the day ends.</p>
      </div>
      <div className="mt-4 flex flex-wrap items-center gap-3">{showing ? <button type="button" onClick={() => setMine(EMPTY)} className="px-6 text-base font-semibold" style={{ minHeight: 52, color: "#FFFFFF", background: "var(--color-accent)", border: "2px solid var(--color-accent)" }}>Clear it and try</button> : <><button type="button" onClick={() => setMine(EMPTY)} className="min-h-[44px] border border-muted bg-white px-4 text-sm">Clear</button><button type="button" onClick={() => { setMine(null); run.restart(); }} className="min-h-[44px] border border-muted bg-white px-4 text-sm">Show the best</button></>}
        {showing && !run.calm && !run.ended && <button type="button" onClick={run.toggle} className="min-h-[44px] border border-muted bg-white px-4 text-sm">{run.running ? "Pause" : "Go on"}</button>}
        <Choose label="The day" value={slug} onPick={(s) => { setSlug(s); setMine(EMPTY); }} of={days.map((x) => [x.slug, `${x.title}, ${placeOf(x)}, ${ym(x.date)}`] as const)} /></div>
      <Note>Real wholesale prices of {Number(d.date.slice(8))} {ym(d.date)} in {placeOf(d)}, every fifteen minutes; the tallest bar is {usd(max)} a MWh. The battery is made up: 13.5 kWh, 5 kW, half full at the start. The day&apos;s dearest hour pays twice, as in the full game. Choosing every quarter hour instead of every three hours, the perfect battery makes {usd(d.perfect.score)}. No home is paid exactly these prices. Tables ercot_all_hub_prices_history and iso_rtm_hub_prices.</Note>
    </div>
  );
}
