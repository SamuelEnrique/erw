"use client";
// Chain 985 (session 33059), Events direction A: nine events, and for each the thirteen regions by how much more power than usual they used on their hardest day.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { monthOf, type Storm, type Storms } from "../_lib/rest";
import { EVENT, homeOf, sayOf } from "./words";

const PER = 8, INK = "#2E2D29", RED = "#8C1515";
export function Nine({ storms }: { storms: Storms }) {
  const E = storms.events, N = E.length * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9700), k = Math.min(E.length - 1, Math.floor(run.at / PER)), e = E[k], home = homeOf(e), val = (s: Storm, r: string) => (s.id === "covid_2020" ? s.regions[r]?.all : s.regions[r]?.day[1]) ?? null;
  const R = Object.keys(storms.names).map((r) => [r, val(e, r)] as const).sort((a, b) => (e.id === "covid_2020" ? (a[1] ?? 99) - (b[1] ?? 99) : (b[1] ?? -99) - (a[1] ?? -99))), max = 90;
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{sayOf(e, storms)}</Say></div>
      <div className="mt-3 grid gap-x-12 gap-y-6 border-t border-ink pt-4 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.15fr)]">
        <ol className="order-2 m-0 list-none p-0 lg:order-1">{E.map((x, i) => <li key={x.id} className="flex items-center justify-between gap-x-4 border-b border-rule" style={{ borderLeft: `4px solid ${i === k ? RED : "transparent"}` }}><button type="button" aria-pressed={i === k} onClick={() => run.to(i * PER)} className="min-h-[44px] flex-1 bg-white px-3 text-left text-base leading-tight" style={{ fontWeight: i === k ? 700 : 400 }}>{EVENT[x.id][0]}<span className="block text-xs font-normal text-muted">{monthOf(x.start)}</span></button><SiteLink href={EVENT[x.id][2]} className="link-body flex min-h-[44px] items-center text-sm" aria-label={`Open ${EVENT[x.id][0]}`}>Open it</SiteLink></li>)}</ol>
        <div className="order-1 lg:order-2"><p className="m-0 mb-2 text-sm text-muted">{e.id === "covid_2020" ? "Power used from March to May, against usual" : "Power used in each region's hardest 24 hours, against usual"}</p>
          <ul className="m-0 list-none p-0">{R.map(([r, v]) => <li key={r} className="grid items-center gap-x-3" style={{ gridTemplateColumns: "138px minmax(0,1fr)", height: 30 }}><span className="text-sm" style={{ fontWeight: r === home ? 700 : 400 }}>{storms.names[r].replace(/^the /, "")}</span>{v === null ? <span className="text-xs text-muted">not held</span> : <span className="flex items-center gap-x-2"><span className="block h-[18px]" style={{ width: `${Math.max(0.6, (Math.abs(v) / max) * 82)}%`, background: r === home ? RED : v < 0 ? "#FFFFFF" : INK, border: v < 0 ? `2px solid ${r === home ? RED : INK}` : "none" }} /><span className="text-sm tabular-nums">{v > 0 ? "+" : v < 0 ? "minus " : ""}{Math.abs(v).toFixed(0)}%</span></span>}</li>)}</ul></div>
      </div>
      <Slide run={run} now={EVENT[e.id][0]}><span className="inline-block w-[96px]">Event <strong className="tabular-nums">{k + 1}</strong> of {E.length}</span></Slide>
      <Note>Usual is the mean of the same weekday one and two years earlier. A region&apos;s hardest day is the 24 hours of the event in which it stood furthest above that; the days differ from region to region. A region may be high for a reason of its own. A hollow bar is a fall. EIA, Form EIA-930, thirteen regions of the lower 48. {Object.keys(storms.names).length - Object.keys(e.regions).length > 0 ? "One region has no comparison for this event. " : ""}Lone hours that jump by more than 30 percent and back are taken as faults of reporting and left out.</Note>
    </div>
  );
}
