"use client";
// Chain 985 (session 33020), Demand growth direction B: how much more (or less) power each hour of the day uses than in 2019, for one grid or the whole
// Lower 48. The hour that grew most is named.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { YEARS, slide, type Area } from "../_lib/use";
import { caisoJoinDay } from "@/lib/caisoJoin";
import { hour } from "../_lib/infra";

const gw = (v: number) => (Math.abs(v) >= 9950 ? (v / 1000).toFixed(0) : (v / 1000).toFixed(1));
export function Hours({ areas }: { areas: Area[] }) {
  const N = YEARS.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), [code, setCode] = useState("US48"), a = areas.find((v) => v[0] === code)!, s = run.calm || run.ended ? { i: run.at, next: run.at, e: 0, near: run.at } : slide(run.x, N), y = YEARS[s.near];
  const d = (i: number, h: number) => a[3][YEARS[i]][2][h] - a[3][2019][2][h], all = YEARS.flatMap((_, i) => Array.from({ length: 24 }, (_, h) => d(i, h))), hi = Math.max(0, ...all), lo = Math.min(0, ...all), span = hi - lo || 1, now = Array.from({ length: 24 }, (_, h) => d(s.near, h)), most = now.indexOf(Math.max(...now)), least = now.indexOf(Math.min(...now)), zero = (100 * hi) / span, name = a[1].replace(/^The /, "the ");
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={56}>{y === 2019 ? <>What {name} used in 2019, hour by hour, set to zero.</> : now[most] <= 0 ? <>In {y}, {name} used less than in 2019 at every hour of the day.</> : <>In {y}, demand in {name} had grown most at <span className="whitespace-nowrap text-accent">{hour(most)}</span>, by {gw(now[most])} GW, and {now[least] < 0 ? "shrunk" : "least"} at <span className="whitespace-nowrap text-accent">{hour(least)}</span>, by {gw(Math.abs(now[least]))} GW.</>}</Say></div>
      <div role="img" aria-label={`Change in average demand by hour of the day in ${a[1]}, ${y} against 2019: from ${gw(now[least])} GW at ${hour(least)} to ${gw(now[most])} GW at ${hour(most)}`} className="relative mt-3" style={{ height: "clamp(220px, 28vw, 330px)" }}>
        {now.map((_, h) => { const v = d(s.i, h) + (d(s.next, h) - d(s.i, h)) * s.e, hot = y !== 2019 && (h === most || h === least); return <span key={h}><span className="absolute block" style={{ left: `${(100 * h) / 24}%`, width: `calc(${100 / 24}% - 3px)`, top: `${v >= 0 ? zero - (100 * v) / span : zero}%`, height: `max(1px, ${(100 * Math.abs(v)) / span}%)`, background: hot ? "var(--color-accent)" : v < 0 ? "#A39C8D" : "var(--color-ink)" }} /></span>; })}
        <span className="absolute inset-x-0 block bg-ink" style={{ top: `${zero}%`, height: 1 }} />
      </div>
      <div aria-hidden="true" className="relative mt-1 text-xs" style={{ height: 18 }}>{[0, 6, 12, 18].map((h) => <span key={h} className="absolute" style={{ left: `${(100 * h) / 24}%` }}>{hour(h)}</span>)}</div>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Where" value={code} onPick={(v) => { setCode(v); run.restart(); }} of={areas.map((v) => [v[0], v[1]] as const)} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={String(y)}><strong>{y}</strong> against 2019</Slide></div></div>
      <Note>The year&apos;s average demand at each clock hour, less the same hour&apos;s average in 2019. The grid&apos;s own clock; the Lower 48 on Eastern time. What was metered: power from panels on a roof never reaches the meter, so it shows as demand that is not there. Full years only. California&apos;s borders changed on {caisoJoinDay()}, which touches the last two weeks of its last year. Source: EIA, Form 930; table eia930_demand_growth.</Note>
    </div>
  );
}
