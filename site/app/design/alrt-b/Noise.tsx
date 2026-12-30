"use client";
// Chain 985 (session 33056), Flex Alert direction B: how far demand fell from the prediction on 128 hot days without an alert, and on the 38 with one: two heaps of dots on one scale.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { nf, type Flex } from "../_lib/rest";

const STEP = 500, INK = "#2E2D29", RED = "#8C1515";
export function Noise({ flex }: { flex: Flex }) {
  const calm = flex.held.map((h) => -h[2]), alert = flex.days.map((d) => d.cut), all = [...calm, ...alert], lo = Math.floor(Math.min(...all) / STEP), hi = Math.floor(Math.max(...all) / STEP), B = hi - lo + 1;
  const N = calm.length + alert.length * 2, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9000), a = Math.min(calm.length, run.at), b = Math.max(0, Math.min(alert.length, Math.floor((run.at - calm.length) / 2))), end = run.at >= N;
  const heap = (v: number[], n: number) => { const c = Array.from({ length: B }, () => 0); return v.slice(0, n).map((x) => { const i = Math.floor(x / STEP) - lo; return [i, c[i]++] as const; }); }, tall = (v: number[]) => Math.max(...Array.from({ length: B }, (_, i) => v.filter((x) => Math.floor(x / STEP) - lo === i).length));
  const S = 42, IN = 3, zero = -lo * S, mean = flex.pool.pooled_reduction_mw, up = Math.ceil(tall(calm) / IN), low = Math.ceil(tall(alert) / IN);
  const row = (v: number[], n: number, t: number, c: string, label: string) => <svg viewBox={`0 0 ${B * S} ${t * 13 + 4}`} className="block w-full" role="img" aria-label={label}><line x1={zero} x2={zero} y1={0} y2={t * 13 + 4} stroke={INK} strokeWidth={1} strokeDasharray="3 3" />{heap(v, n).map(([i, j], q) => <circle key={q} cx={i * S + 8 + (j % IN) * 13} cy={t * 13 - 5 - Math.floor(j / IN) * 13} r={5.4} fill={c} />)}<line x1={0} x2={B * S} y1={t * 13 + 3} y2={t * 13 + 3} stroke={INK} strokeWidth={1.4} /></svg>;
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{end ? <>The {alert.length} alert evenings look <span className="text-accent">like any other hot evening</span>.</> : b === 0 ? <>First, {calm.length} hot days with no alert. The guess is off by <span className="text-accent">{nf(Math.round(flex.pool.oos_rmse_mw / 100) * 100)} MW</span>, give or take.</> : <>Now the evenings with an alert: <span className="text-accent">{b}</span> of {alert.length}.</>}</Say></div>
      <div className="mt-3 grid gap-y-5 border-t border-ink pt-4 lg:max-w-[1000px]">
        <div><p className="m-0 mb-1 text-sm"><strong>No alert.</strong> The hottest {calm.length} other days</p>{row(calm, a, up, INK, `${calm.length} hot days without an alert, by how far demand was from the prediction`)}</div>
        <div><p className="m-0 mb-1 text-sm" style={{ color: RED }}><strong>An alert.</strong> All {alert.length} days scored</p>{row(alert, b, low, RED, `${alert.length} alert days, by how far demand was from the prediction`)}</div>
        <p className="m-0 flex justify-between text-sm" style={{ maxWidth: "none" }}><span>{nf(-lo * STEP)} MW more than predicted</span><span className="text-right">{nf((hi + 1) * STEP)} MW less</span></p>
      </div>
      <Slide run={run} now={`${a} days without an alert, ${b} with one`}><span className="inline-block w-[150px] tabular-nums">{b ? `${b} alert days` : `${a} other days`}</span></Slide>
      <Note>One dot is one day; the dashed line is a perfect guess. If alerts worked and the effect were large, the red heap would sit to the right of the black one. Over the alert hours its average is {nf(Math.abs(mean))} MW {mean < 0 ? "to the left" : "to the right"}, well inside what the guess gets wrong on any hot evening. It does not show that alerts fail: a cut of a few hundred megawatts could be there and be missed. EIA demand, California ISO notices, NOAA weather.</Note>
    </div>
  );
}
