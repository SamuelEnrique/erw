"use client";
// Chain 985 (session 33026), Consumption direction A: three lines since 2001, homes, businesses and factories, TWh over twelve months. The last month at
// which businesses pass homes is found in the data.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { FULL, type Sales } from "../_lib/where";
import { PLACES } from "../_lib/money";

const LINE: [string, string][] = [["Homes", "var(--color-ink)"], ["Businesses", "var(--color-accent)"], ["Factories", "#8A8375"]], n0 = (v: number) => (v < 99.5 ? v.toFixed(1) : Math.round(v).toLocaleString("en-US"));
const when = (m: string) => (m.endsWith("12") ? `In ${m.slice(0, 4)}` : `In the year to ${FULL[Number(m.slice(5)) - 1]} ${m.slice(0, 4)}`);
export function Users({ sales }: { sales: Sales }) {
  const [st, setSt] = useState("us"), T = sales[st], ms = Object.keys(T).sort(), N = ms.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), i = Math.min(N, run.at), v = T[ms[i]] as number[], top = Math.max(...ms.flatMap((m) => T[m].slice(0, 3) as number[])) * 1.08, pos = (m: string) => (Number(m.slice(0, 4)) - 2001) * 12 + Number(m.slice(5)) - 12, end = pos(ms[N]), x = (k: number) => (1000 * pos(ms[k])) / end, y = (q: number) => 300 - (300 * q) / top, b = v.slice(0, 3).indexOf(Math.max(...v.slice(0, 3)));
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={58}>{when(ms[i])}, {LINE[b][0].toLowerCase()} used the most: <span className="whitespace-nowrap tabular-nums text-accent">{n0(v[b])} TWh</span>. {b === 1 ? "Homes" : "Businesses"} used {n0(v[b === 1 ? 0 : 1])}.</Say></div>
      <div className="mt-3 flex"><div className="relative min-w-0 flex-1" style={{ height: "clamp(230px, 28vw, 330px)" }}><svg viewBox="0 0 1000 300" preserveAspectRatio="none" role="img" aria-label={`Power bought over twelve months: homes ${n0(T[ms[N]][0]!)}, businesses ${n0(T[ms[N]][1]!)}, factories ${n0(T[ms[N]][2]!)} TWh at the newest`} className="absolute inset-0 h-full w-full"><line x1="0" x2="1000" y1="299.5" y2="299.5" stroke="var(--color-ink)" vectorEffect="non-scaling-stroke" />{LINE.map(([n, c], k) => <g key={n}><path d={`M${ms.map((m, q) => `${x(q)},${y(T[m][k]!)}`).join("L")}`} fill="none" stroke="#E8E0D0" strokeWidth={3} vectorEffect="non-scaling-stroke" /><path d={`M${ms.slice(0, i + 1).map((m, q) => `${x(q)},${y(T[m][k]!)}`).join("L")}`} fill="none" stroke={c} strokeWidth={k === 1 ? 5 : 3.5} vectorEffect="non-scaling-stroke" /></g>)}</svg>
        {LINE.map(([n, c], k) => <span key={n} className="absolute block rounded-full" style={{ left: `calc(${x(i) / 10}% - 6px)`, top: `calc(${y(v[k]) / 3}% - 6px)`, width: 12, height: 12, background: c }} />)}</div></div>
      <div aria-hidden="true" className="relative mt-1 text-xs" style={{ height: 18 }}>{[2001, 2005, 2010, 2015, 2020, 2025].map((q) => <span key={q} className="absolute" style={{ left: `${((q - 2001) * 1200) / end}%`, transform: q === 2025 ? "translateX(-50%)" : undefined }}>{q}</span>)}</div>
      <ul className="m-0 flex list-none flex-wrap gap-x-8 gap-y-1 p-0 text-sm">{LINE.map(([n, c], k) => <li key={n} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 18, height: 4, background: c }} />{n} <strong className="tabular-nums">{n0(v[k])}</strong></li>)}<li className="text-muted">TWh in twelve months</li></ul>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Where" value={st} onPick={(q) => { setSt(q); run.restart(); }} of={[["us", "The whole country"], ...PLACES.filter((p) => p[0] !== "us")]} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={when(ms[i])}><strong>{ms[i].endsWith("12") ? ms[i].slice(0, 4) : `To ${FULL[Number(ms[i].slice(5)) - 1]} ${ms[i].slice(0, 4)}`}</strong></Slide></div></div>
      <Note>Power sold to customers over twelve months, TWh. Businesses are EIA&apos;s commercial customers: offices, shops, schools and most datacenters. Across the country they first passed homes in the year to March 2026, the first time since this record began in 2001; a mild year at home counts too. The newest months are estimates that EIA revises. Source: EIA, Form 861M; table eia_retail_sales_monthly.</Note>
    </div>
  );
}
