"use client";
// Chain 985 (session 33010), Curtailment direction B: a calendar. Years down, months across, each cell the share of wind and solar output
// that went unused; the months fill in order.
import { useRef, useState } from "react";
import { Note, Pick, Say, Slide, useRun } from "../_lib/stage";
import { MONTHS, n0, ym, type Waste } from "../_lib/infra";

/** white to the accent, in seven steps that stay apart in grey */
const STEP = ["#F7F1EE", "#EBD3CE", "#DBAEA7", "#C98279", "#B2554E", "#9C2F2D", "#6E0F10"], CUT = [1, 2, 4, 6, 9, 13];
const shade = (v: number) => STEP[CUT.filter((c) => v >= c).length];

export function Seasons({ share }: { share: Waste["share"] }) {
  const box = useRef<HTMLDivElement>(null);
  const [g, setG] = useState<"caiso" | "spp">("caiso"), d = share[g], ms = Object.keys(d).sort(), run = useRun(box, ms.length - 1, 8800), i = Math.min(run.at, ms.length - 1), m = ms[i], v = d[m];
  const years = [...new Set(ms.map((x) => x.slice(0, 4)))], best = ms.slice(0, i + 1).reduce((a, b) => (d[b][0] > d[a][0] ? b : a)), place = g === "caiso" ? "California" : "the Plains";
  return (
    <div ref={box}>
      <Say wide={48}>{ym(m)}: <span className="tabular-nums text-accent">{v[0].toFixed(1)} percent</span> of the wind and solar power {place} could have had was turned away. The worst month so far: {ym(best)}, {d[best][0].toFixed(1)}.</Say>
      <div className="mt-4"><Pick label="Grid" value={g} onPick={(x) => { setG(x); run.restart(); }} of={[["caiso", "California"], ["spp", "The Plains, SPP"]]} /></div>
      <div role="img" aria-label={`Share of wind and solar output unused in ${place}, by month, ${ym(ms[0])} to ${ym(ms[ms.length - 1])}. The highest is ${ym(best)}, ${d[best][0].toFixed(1)} percent.`} className="mt-5">
        <div className="flex text-xs text-muted"><span style={{ flex: "0 0 40px" }} />{MONTHS.map((x) => <span key={x} className="min-w-0 text-center" style={{ flex: "1 1 0" }}><span className="hidden sm:inline">{x.slice(0, 3)}</span><span className="sm:hidden">{x[0]}</span></span>)}</div>
        {years.map((y) => (
          <div key={y} className="mt-[3px] flex items-center gap-[3px]" style={{ height: 27 }}><span className="text-xs text-muted" style={{ flex: "0 0 37px" }}>{y}</span>
            {MONTHS.map((_, k) => { const key = `${y}-${String(k + 1).padStart(2, "0")}`, c = d[key], on = c && ms.indexOf(key) <= i; return <span key={key} className="flex h-full min-w-0 items-center justify-center text-xs tabular-nums" style={{ flex: "1 1 0", background: on ? shade(c[0]) : "#FBFAF7", color: on && c[0] >= 6 ? "#FFFFFF" : "var(--color-ink)", boxShadow: key === m ? "inset 0 0 0 2px var(--color-ink)" : "none" }}><span className="hidden sm:inline">{on ? c[0].toFixed(1) : ""}</span></span>; })}
          </div>
        ))}
      </div>
      <Slide run={run} now={ym(m)}>From {ym(ms[0])} to <strong>{ym(m)}</strong>: {n0(v[1])} MWh unused</Slide>
      <Note>Energy curtailed as a share of that energy plus what wind and solar did make, percent, over the days both are held; a month held for less than 95 percent of its hours is blank. {g === "caiso" ? "CAISO's own curtailment and output." : "SPP's own curtailment, over output from the EIA's hourly grid monitor."} The two grids count curtailment by their own rules, so compare a grid with itself. Table iso_curtailment_monthly.</Note>
    </div>
  );
}
