"use client";
// Chain 985 (session 33059), Events direction B: heat against cold: the eight weather events on one scale, every region a mark, the region each event is about a large one.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { monthOf, type Storms } from "../_lib/rest";
import { EVENT, homeOf } from "../evts-a/words";

const PER = 13, INK = "#2E2D29", RED = "#8C1515", LO = -10, HI = 100, x = (v: number) => ((v - LO) / (HI - LO)) * 100;
export function Kind({ storms }: { storms: Storms }) {
  const E = storms.events.filter((e) => EVENT[e.id][1] !== "other").map((e) => ({ ...e, kind: EVENT[e.id][1], home: homeOf(e), v: e.regions[homeOf(e)].day[1] })).sort((a, b) => a.kind.localeCompare(b.kind) * -1 || a.v - b.v), N = (E.length + 2) * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9500), k = Math.min(E.length - 1, Math.floor(run.at / PER)), end = run.at >= E.length * PER, e = E[k];
  const span = (q: string) => { const v = E.filter((z) => z.kind === q).map((z) => z.v); return [Math.min(...v), Math.max(...v)]; }, hot = span("heat"), cold = span("cold"), name = (r: string) => storms.names[r].replace(/^the /, "");
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{end ? <><span className="text-accent">Heat added {hot[0].toFixed(0)} to {hot[1].toFixed(0)} percent.</span> Cold added {cold[0].toFixed(0)} to {cold[1].toFixed(0)}.</> : <>{EVENT[e.id][0]}: <span style={{ color: e.kind === "heat" ? RED : INK }}>{e.v.toFixed(0)} percent</span> above usual in {storms.names[e.home]}.</>}</Say></div>
      <div className="mt-3 border-t border-ink pt-3">{(["heat", "cold"] as const).map((q) => <div key={q} className="mt-3"><p className="m-0 font-serif text-lg font-semibold" style={{ color: q === "heat" ? RED : INK }}>{q === "heat" ? "Heat" : "Cold"}</p>{E.map((z, i) => z.kind === q && (
        <div key={z.id} className="grid items-center gap-x-6 border-b border-rule py-1 sm:grid-cols-[230px_minmax(0,1fr)]" style={{ minHeight: 48 }}>
          <SiteLink href={EVENT[z.id][2]} className="link-body flex min-h-[44px] flex-col justify-center text-sm leading-tight"><span>{EVENT[z.id][0]}</span><span className="text-xs text-muted">{monthOf(z.start)}</span></SiteLink>
          <div className="relative h-[34px]" role="img" aria-label={`${EVENT[z.id][0]}: ${Object.entries(z.regions).map(([r, v]) => `${name(r)} ${v.day[1].toFixed(0)} percent`).join(", ")}`}><span className="absolute left-0 right-0 top-1/2 border-t border-rule" /><span className="absolute top-0 h-full border-l border-ink" style={{ left: `${x(0)}%` }} />{Object.entries(z.regions).map(([r, v], j) => { const big = r === z.home, on = i < k || (i === k && (end || run.at % PER >= Math.min(j, PER - 1))); return on ? <span key={r} className="absolute top-1/2 rounded-full" style={{ left: `${x(v.day[1])}%`, width: big ? 20 : 9, height: big ? 20 : 9, transform: "translate(-50%, -50%)", background: big ? (q === "heat" ? RED : INK) : "#B8AD99", zIndex: big ? 1 : 0 }} /> : null; })}{(i < k || (i === k && (end || run.at % PER > 9))) && <span className="absolute top-1/2 whitespace-nowrap text-xs font-semibold tabular-nums" style={{ left: `calc(${x(z.v)}% + 14px)`, transform: "translateY(-50%)", background: "#FFFFFF", padding: "0 3px", zIndex: 2 }}>{z.v.toFixed(0)}%</span>}</div>
        </div>))}</div>)}
        <div className="grid gap-x-6 sm:grid-cols-[230px_minmax(0,1fr)]" aria-hidden="true"><span /><p className="relative m-0 h-6 text-xs text-muted" style={{ maxWidth: "none" }}>{[0, 25, 50, 75].map((v) => <span key={v} className="absolute whitespace-nowrap" style={{ left: `${x(v)}%`, transform: v ? "translateX(-50%)" : "none" }}>{v ? `${v}% more` : "usual"}</span>)}</p></div></div>
      <Slide run={run} now={EVENT[e.id][0]}><span className="inline-block w-[96px]">Event <strong className="tabular-nums">{k + 1}</strong> of {E.length}</span></Slide>
      <Note>Each mark is one region in the hardest 24 hours it had during the event, against the mean of the same weekday one and two years earlier. The large mark is the region the event is about, or, where it covered many, the one furthest above usual. In the heat, no region at all stood more than {Math.max(...E.filter((z) => z.kind === "heat").flatMap((z) => Object.values(z.regions).map((r) => r.day[1]))).toFixed(0)} percent above. Eight events are not a law: they were chosen because they were hard. EIA, Form EIA-930.</Note>
    </div>
  );
}
