"use client";
// Chain 985 (session 33015), battery game direction A: the perfect battery plays the day first, in nine seconds; then the reader does, with three big
// buttons under the chart that stay in view on a phone. The rules and the score are the site's own game's, Easy.
import { useMemo, useRef, useState } from "react";
import { simulate, type Action } from "@/lib/battery";
import { useCalm, useFrames } from "../_lib/clock";
import { Choose, Note, Say } from "../_lib/stage";
import { RULES, placeOf, usd, type Day } from "../_lib/play";
import { hour, ym } from "../_lib/infra";

const WATCH = 8600, PLAY = 40000, ACTS: [Action, string][] = [[1, "Buy"], [0, "Wait"], [-1, "Sell"]];
export function Thumb({ days }: { days: Day[] }) {
  const box = useRef<HTMLDivElement>(null), calm = useCalm(), [slug, setSlug] = useState("caiso-duck"), d = days.find((x) => x.slug === slug)!, N = d.price.length;
  const [mode, setMode] = useState<"watch" | "play">("watch"), [t, setT] = useState(0), [on, setOn] = useState(true), [act, setAct] = useState<Action>(0), [mine, setMine] = useState<Action[]>([]);
  const x = calm && mode === "watch" ? N : t, i = Math.min(N, Math.floor(x + 1e-9)), running = on && !calm && t < N, over = i >= N;
  const walk = (by: number) => { const to = Math.min(N, t + by), a = Math.floor(t + 1e-9), b = Math.floor(to + 1e-9); setT(to); if (mode === "play" && b > a) setMine((m) => [...m, ...Array<Action>(b - a).fill(act)]); };
  useFrames(running, box, (dt) => walk((dt / (mode === "watch" ? WATCH : PLAY)) * N));
  const acts = mode === "watch" ? d.perfect.actions : mine, r = useMemo(() => simulate(d.price, acts, RULES, null, i), [d, acts, i]), full = r.soc[Math.min(i, r.soc.length - 1)] / RULES.kwh;
  const start = (m: "watch" | "play", s = slug) => { setSlug(s); setMode(m); setT(0); setMine([]); setAct(0); setOn(true); };
  const max = Math.max(...d.price), min = Math.min(0, ...d.price), span = max - min || 1, zero = (100 * max) / span, h = Math.min(23, Math.floor((i * 24) / N));
  return (
    <div ref={box}>
      <div style={{ minHeight: "clamp(88px, 7vw, 92px)" }}><Say wide={48}>{mode === "watch" ? (over ? <>The perfect battery made <span className="whitespace-nowrap text-accent">{usd(d.perfect.score)}</span>. Your turn.</> : <>At {hour(h)} the perfect battery has made <span className="whitespace-nowrap tabular-nums text-accent">{usd(r.score)}</span>.</>)
        : over ? <>You made <span className="whitespace-nowrap text-accent">{usd(r.score)}</span>. The perfect battery made {usd(d.perfect.score)}.</> : <>At {hour(h)} you have made <span className="whitespace-nowrap tabular-nums text-accent">{usd(r.score)}</span>.</>}</Say></div>
      <div className="mt-3 flex items-stretch gap-3">
        <div role="img" aria-label={`Prices of the day, from ${usd(Math.min(...d.price))} to ${usd(max)} a MWh; ${i} of ${N} quarter hours played`} className="relative min-w-0 flex-1" style={{ height: "clamp(190px, 28vw, 290px)" }}>
          {d.price.map((p, k) => { const past = k < i, a = past ? acts[k] ?? 0 : 0; return <span key={k} className="absolute" style={{ left: `${(100 * k) / N}%`, width: `calc(${100 / N}% - 1px)`, top: `${p >= 0 ? zero - (100 * p) / span : zero}%`, height: `max(1px, ${(100 * Math.abs(p)) / span}%)`, background: a === 1 ? "var(--color-ink)" : a === -1 ? "var(--color-accent)" : past ? "#A39C8D" : "#DDD6C7" }} />; })}
          {!over && <span className="absolute inset-y-0 bg-ink" style={{ left: `${(100 * x) / N}%`, width: 2 }} />}
        </div>
        <div role="img" aria-label={`The battery is ${Math.round(100 * full)} percent full`} className="relative border-2 border-ink" style={{ flex: "0 0 40px" }}><span className="absolute inset-x-0 bottom-0 block bg-ink" style={{ height: `${100 * full}%` }} /></div>
      </div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-6 gap-y-1 text-sm">{([["var(--color-ink)", "bought"], ["var(--color-accent)", "sold"], ["#A39C8D", "waited"]] as const).map(([c, s]) => <span key={s} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, background: c }} />{s}</span>)}<span className="ml-auto">{Math.round(100 * full)}% full</span></p>
      {mode === "play" && !over ? (
        <div className="mt-3"><div role="group" aria-label="What the battery does now" className="grid grid-cols-3 gap-2" style={{ maxWidth: 620 }}>{ACTS.map(([a, s]) => <button key={s} type="button" aria-pressed={act === a} onClick={() => setAct(a)} className="text-lg font-semibold" style={{ minHeight: 64, color: act === a ? "#FFFFFF" : "var(--color-ink)", background: act === a ? "var(--color-accent)" : "#FFFFFF", border: `2px solid var(--color-${act === a ? "accent" : "ink"})` }}>{s}</button>)}</div>
          <button type="button" onClick={() => (calm ? walk(4) : setOn((v) => !v))} className="mt-2 min-h-[44px] border border-muted bg-white px-4 text-sm">{calm ? "Next hour" : on ? "Pause" : "Go on"}</button></div>
      ) : <div className="mt-3 flex flex-wrap items-center gap-3"><button type="button" onClick={() => start("play")} className="px-8 text-lg font-semibold" style={{ minHeight: 64, color: "#FFFFFF", background: "var(--color-accent)", border: "2px solid var(--color-accent)" }}>{mode === "play" ? "Play again" : "Play this day"}</button><button type="button" disabled={calm && mode === "watch"} onClick={() => (mode === "watch" && !over ? setOn((v) => !v) : start("watch"))} className="min-h-[44px] border border-muted bg-white px-4 text-sm">{calm && mode === "watch" ? "Still" : mode === "watch" && !over ? (on ? "Pause" : "Go on") : "Watch the perfect one"}</button></div>}
      <div className="mt-4"><Choose label="The day" value={slug} onPick={(s) => start("watch", s)} of={days.map((x) => [x.slug, `${x.title}, ${placeOf(x)}, ${ym(x.date)}`] as const)} /></div>
      <Note>Real wholesale prices of {Number(d.date.slice(8))} {ym(d.date)} in {placeOf(d)}, every fifteen minutes; the tallest bar is {usd(max)} a MWh. The battery is made up: 13.5 kWh, 5 kW, half full at the start. The day&apos;s dearest hour pays twice, as in the full game. The perfect battery knew every price beforehand, which no real one does. No home is paid exactly these prices. Tables ercot_all_hub_prices_history and iso_rtm_hub_prices.</Note>
    </div>
  );
}
