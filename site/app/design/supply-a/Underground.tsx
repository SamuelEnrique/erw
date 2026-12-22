"use client";
// Chain 985 (session 33021), Supply direction A: gas in storage, the last year week by week, against the range of the five years before. The line is drawn
// as the weeks pass.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import type { Tank } from "../_lib/use";
import { MONTHS } from "../_lib/infra";

const day = (s: string) => `${Number(s.slice(8))} ${MONTHS[Number(s.slice(5, 7)) - 1]}`, n0 = (v: number) => Math.round(v).toLocaleString("en-US");
export function Underground({ gas }: { gas: Tank }) {
  const W = gas.weeks, N = W.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), i = run.at, [d, v, avg, lo, hi] = W[i], top = Math.ceil(Math.max(gas.record[1], ...W.map((w) => w[4])) / 500) * 500, x = (k: number) => (1000 * k) / N, y = (g: number) => 300 - (300 * g) / top, pc = Math.round((100 * (v - avg)) / avg);
  const band = `M${W.map((w, k) => `${x(k)},${y(w[4])}`).join("L")}L${[...W].reverse().map((w, k) => `${x(N - k)},${y(w[3])}`).join("L")}Z`, line = (f: (w: Tank["weeks"][number]) => number, to: number) => `M${W.slice(0, to + 1).map((w, k) => `${x(k)},${y(f(w))}`).join("L")}`, marks = W.flatMap((w, k) => (k > 0 && w[0].slice(5, 7) !== W[k - 1][0].slice(5, 7) && Number(w[0].slice(5, 7)) % 2 === 1 ? [[k, `${MONTHS[Number(w[0].slice(5, 7)) - 1].slice(0, 3)}${w[0].slice(5, 7) === "01" ? ` ${w[0].slice(0, 4)}` : ""}`] as const] : []));
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={58}>On {day(d)}, <span className="whitespace-nowrap tabular-nums text-accent">{n0(v)} Bcf</span> of gas lay in storage: {pc === 0 ? "what is usual" : <>{Math.abs(pc)} percent {pc > 0 ? "over" : "under"} the usual</>}{v > hi ? ", a five-year high for the week" : v < lo ? ", a five-year low for the week" : " for the week"}.</Say></div>
      <div className="mt-3 flex gap-2"><div aria-hidden="true" className="relative text-right text-xs text-muted" style={{ flex: "0 0 40px" }}>{[0, 1000, 2000, 3000, 4000].map((g) => <span key={g} className="absolute right-0" style={{ top: `${(100 * y(g)) / 300}%`, transform: g ? "translateY(-50%)" : "translateY(-100%)" }}>{g.toLocaleString("en-US")}</span>)}</div>
        <div className="relative min-w-0 flex-1" style={{ height: "clamp(220px, 28vw, 330px)" }}><svg viewBox="0 0 1000 300" preserveAspectRatio="none" role="img" aria-label={`Gas in storage from ${day(W[0][0])} ${W[0][0].slice(0, 4)} to ${day(W[N][0])} ${W[N][0].slice(0, 4)}: now ${n0(W[N][1])} billion cubic feet, usual ${n0(W[N][2])}`} className="absolute inset-0 h-full w-full"><path d={band} fill="#E8E0D0" /><path d={line((w) => w[2], N)} fill="none" stroke="#8A8375" strokeWidth={1.5} strokeDasharray="5 4" vectorEffect="non-scaling-stroke" /><path d={line((w) => w[1], i)} fill="none" stroke="var(--color-accent)" strokeWidth={4} vectorEffect="non-scaling-stroke" /><line x1="0" x2="1000" y1="299.5" y2="299.5" stroke="var(--color-ink)" vectorEffect="non-scaling-stroke" /></svg>
          <span className="absolute block rounded-full bg-accent" style={{ left: `calc(${x(i) / 10}% - 7px)`, top: `calc(${y(v) / 3}% - 7px)`, width: 14, height: 14 }} /></div></div>
      <div aria-hidden="true" className="relative mt-1 text-xs" style={{ height: 18, marginLeft: 48 }}>{marks.map(([k, m]) => <span key={k} className="absolute whitespace-nowrap" style={{ left: `${x(k) / 10}%`, transform: x(k) > 900 ? "translateX(-60%)" : undefined }}>{m}</span>)}</div>
      <p className="m-0 mt-1 flex flex-wrap gap-x-6 gap-y-1 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 18, height: 4 }} />The last 12 months</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 18, borderTop: "2px dashed #8A8375" }} />Usual</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 18, height: 12, background: "#E8E0D0" }} />Highest and lowest of the five years before</span></p>
      <Slide run={run} now={day(d)}><strong>{day(d)}</strong> {d.slice(0, 4)}</Slide>
      <Note>Working gas in underground storage in the Lower 48, billion cubic feet (Bcf). Usual is the mean of the same week in the five years before. The newest week held is {day(W[N][0])} {W[N][0].slice(0, 4)}; the EIA publishes a new one every Thursday. The most ever counted since {gas.from.slice(0, 4)} was {n0(gas.record[1])} on {day(gas.record[0])} {gas.record[0].slice(0, 4)}. Source: EIA, Weekly Natural Gas Storage Report; table eia_gas_storage_weekly.</Note>
    </div>
  );
}
