"use client";
// Chain 985 (session 33016), About direction A: three questions a reader might bring, each answered in a sentence that is always there, and the drawing
// behind the answer drawn beside it, one after another. The figures are those of the Curtailment, Datacenters and Companies directions.
import { useRef } from "react";
import { SiteLink as Link } from "@/components/SiteLink";
import { Note, PlayButton, useRun } from "../_lib/stage";
import type { About } from "../_lib/about";
import { ym } from "../_lib/infra";

const ONE = 30;
export function Asked({ about }: { about: About }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, 3 * ONE, 9000), q = Math.min(2, Math.floor(run.at / ONE)), part = run.calm || run.ended ? 1 : Math.min(1, ((run.x - q * ONE) / ONE) * 1.35), w = about.waste, t = about.texas, o = about.owners;
  const ASK = [
    ["How much of California's sun and wind is switched off?", <><strong>{w.pct.toFixed(1)} percent</strong> so far in 2026, to the end of October.</>, "/curtailment", "Curtailment"],
    ["What does power cost a datacenter in Texas?", <><strong>{(t.mean / 10).toFixed(1)} cents a kWh</strong> on the wholesale market, in the year to {ym(t.to)}, before the wires and the fees.</>, "/cost-of-power", "Datacenters"],
    ["Who runs the power plants?", <><strong>{o.half} companies</strong> run half of all capacity. The other {(o.runs - o.half).toLocaleString("en-US")} share the rest.</>, "/companies", "Companies"],
  ] as const;
  const bars = (v: readonly (readonly [string, number])[], every: (s: string) => string | null, high: (s: string) => boolean) => { const max = Math.max(...v.map((x) => x[1])), n = part * v.length; return <div className="relative" style={{ height: "100%" }}><div className="absolute inset-x-0 top-0" style={{ bottom: 22 }}>{v.map(([k, y], i) => <span key={k} className="absolute bottom-0 block" style={{ left: `${(100 * i) / v.length}%`, width: `calc(${100 / v.length}% - ${v.length > 30 ? 1 : 6}px)`, height: `${(100 * y * Math.max(0, Math.min(1, n - i))) / max}%`, background: high(k) ? "var(--color-accent)" : "var(--color-ink)" }} />)}</div>{v.map(([k], i) => every(k) ? <span key={k} className="absolute bottom-0 whitespace-nowrap text-xs" style={{ left: `${(100 * i) / v.length}%` }}>{every(k)}</span> : null)}</div>; };
  const acc = o.top.reduce<number[]>((s, x) => [...s, (s[s.length - 1] ?? 0) + x[1]], []);
  const draw = [
    <div key="w" role="img" aria-label={`Share of California's sun and wind switched off, month by month from January 2019: it is highest every spring`} style={{ height: "100%" }}>{bars(w.months, (m) => (m.endsWith("-01") && Number(m.slice(0, 4)) % 2 ? m.slice(0, 4) : null), (m) => m.startsWith("2026"))}</div>,
    <div key="t" role="img" aria-label={`Average wholesale price in ${t.place} of Texas, year by year: ${t.years.map((y) => `${y[0]} ${(y[1] / 10).toFixed(1)} cents`).join(", ")}`} style={{ height: "100%" }}>{bars(t.years.map((y) => [String(y[0]), y[1]] as const), (y) => (Number(y) % 2 ? y : null), (y) => y === "2021")}</div>,
    <div key="o" role="img" aria-label={`All operating capacity as one bar: ${o.half} companies hold the first half, from ${o.top[0][0]} down`} className="relative" style={{ height: "100%" }}><div className="absolute inset-x-0 top-0" style={{ bottom: 22, background: "#E4DCCB" }}>{o.top.map(([name, mw], i) => <span key={name} className="absolute inset-y-0 block bg-accent" style={{ left: `${(100 * (acc[i] - mw)) / o.mw}%`, width: `calc(${(100 * mw) / o.mw}% - 1px)`, visibility: i < part * o.top.length ? "visible" : "hidden" }} />)}</div><span className="absolute bottom-0 left-0 text-xs">{o.half} companies, largest first</span><span className="absolute bottom-0 right-0 text-xs">everybody else</span></div>,
  ];
  const under = ["Percent of it switched off, each month. The red is 2026.", "Cents a kWh, each year to November 2026. The red is 2021, the year of the winter storm.", "All capacity running in October 2026, to scale."];
  return (
    <div ref={box} className="grid items-start gap-x-14 gap-y-6 lg:grid-cols-[minmax(0,6fr)_minmax(0,5fr)]">
      <ol className="m-0 list-none border-t border-ink p-0">{ASK.map(([ask, answer, href, tool], i) => (
        <li key={ask} className="relative border-b border-rule py-4 pl-5"><span aria-hidden="true" className="absolute left-0 top-4 block bg-accent" style={{ width: 5, bottom: 16, opacity: i === q ? 1 : 0 }} />
          <button type="button" aria-pressed={i === q} onClick={() => { run.to((i + 1) * ONE - 1); }} className="block min-h-[44px] w-full border-0 bg-transparent p-0 text-left font-serif font-semibold leading-snug text-ink" style={{ fontSize: "clamp(20px, 2vw, 25px)" }}>{ask}</button>
          <p className="m-0 mt-1 text-base">{answer} <Link href={href}>See it in {tool}</Link></p>
        </li>))}</ol>
      <div className="order-first lg:order-none"><p className="m-0 mb-3 text-sm" style={{ minHeight: 42 }}>{under[q]}</p><div style={{ height: "clamp(150px, 26vw, 330px)" }}>{draw[q]}</div><div className="mt-3" /><PlayButton run={run} /></div>
      <div className="lg:col-span-2"><p className="m-0 text-base">Power, natural gas, oil, coal, nuclear fuel and carbon; prices, plants, projects and policy. The United States first, the rest of the world where it moves US markets. <strong>{about.listed} tables</strong>, each with the publisher it came from and the time it was read.</p>
        <Note>Curtailment: the California ISO&apos;s own count, January to {ym(w.to)}. Price: real time, {t.place}, {ym(t.from)} to {ym(t.to)}, every hour the same. Companies: the operators of EIA-860M, October 2026. Tables are those whose rows may be shown, counted from the catalogue of {about.newest.slice(0, 10)}.</Note></div>
    </div>
  );
}
