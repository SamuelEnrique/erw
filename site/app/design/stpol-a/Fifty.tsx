"use client";
// Chain 985 (session 33047), Policy for one state direction A: a square a state, darker the more records name it, filling month by month; one state in words beside it.
import { useRef, useState } from "react";
import { SiteLink } from "@/components/SiteLink";
import where from "@/data/design985/where.json";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { Tiles } from "../_lib/tiles";
import type { States } from "../_lib/where";
import { BODY, MON, dayOf, type Pol } from "../_lib/learn";

const NAMES = where.states as unknown as States, STEP = [1, 5, 10, 20, 40], COLOR = ["#F3EEE3", "#EAD5CE", "#D9A9A2", "#CF938C", "#A84A46", "#8C1515"];
export function Fifty({ pol }: { pol: Pol }) {
  const ms = [...new Set(Object.values(pol).flatMap((v) => Object.keys(v.month)))].sort(), N = ms.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8200), [on, setOn] = useState("tx"), m = ms[run.at], n = (s: string) => Object.entries(pol[s.toUpperCase()]?.month ?? {}).filter(([q]) => q <= m).reduce((t, [, v]) => t + v, 0), b = (v: number) => STEP.filter((q) => v >= q).length, P = pol[on.toUpperCase()], name = NAMES[on].name, when = `${MON[Number(m.slice(5)) - 1]} ${m.slice(0, 4)}`, bodies = P ? Object.entries(P.body).sort((x, y) => y[1] - x[1]).slice(0, 3) : [], last = P?.new[0];
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{P ? <>From {MON[Number(ms[0].slice(5)) - 1]} {ms[0].slice(0, 4)} to {when}, <span className="whitespace-nowrap tabular-nums text-accent">{n(on)} {n(on) === 1 ? "record" : "records"}</span> named {name}.</> : <>No record is held by state for {name}.</>}</Say></div>
      <div className="mt-3 grid items-start gap-x-12 gap-y-6 border-t border-ink pt-5 lg:grid-cols-[minmax(0,660px)_minmax(0,1fr)]">
        <Tiles label={`Records by state, to ${when}`} on={on} pick={setOn} fill={(s) => (pol[s.toUpperCase()] ? COLOR[b(n(s))] : "#FFFFFF")} ink={(s) => (b(n(s)) >= 4 ? "#FFFFFF" : "#1A1917")} sub={(s) => (pol[s.toUpperCase()] ? String(n(s)) : "")} say={(s) => `${NAMES[s].name}: ${pol[s.toUpperCase()] ? `${n(s)} records` : "not held by state"}`} />
        {P && last && <div><p className="m-0 text-lg font-semibold">{name}</p><ul className="m-0 mt-1 list-none p-0">{bodies.map(([k, v]) => <li key={k} className="grid grid-cols-[minmax(0,1fr)_36px] gap-x-3 border-b border-rule py-1.5 text-sm"><span>{BODY[k] ?? k}</span><span className="text-right font-mono tabular-nums">{v}</span></li>)}</ul>
          <p className="m-0 mt-4 text-sm text-muted">The newest, {dayOf(last[0])} {last[0].slice(0, 4)}, {last[2]}</p><p className="m-0 mt-1 text-base leading-snug"><SiteLink href={last[4]} className="link-body">{last[3].length > 165 ? `${last[3].replace(/\s+\S*$/, "")} ...` : last[3]}</SiteLink></p></div>}
      </div>
      <Slide run={run} now={when}><strong className="inline-block w-[132px]">{when}</strong></Slide>
      <Note>Rules, notices, applications, orders and announcements that name the state, of the kinds the monitor holds; a record that names three states counts in each. Most come from federal agencies, so a bill in a state&apos;s own legislature is usually not here. A count is not a measure of how much is at stake. Source: the Federal Register and the agencies&apos; own pages, as the policy monitor holds them.</Note>
    </div>
  );
}
