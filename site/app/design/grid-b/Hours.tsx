"use client";
// Chain 985 (session 33004), Lower 48 direction B: one row a grid, twenty-four bars a row, each bar a share of that grid's own busiest
// hour. A hand crosses the day on one clock; a grid's row says its peak when the hand reaches it. The rows stand in the order
// their peaks come. The figures are plain means of the same hour over seven days.
import { useRef, useState } from "react";
import { useCalm, useFrames, useHand } from "../_lib/clock";
import { clock, n0 } from "../_lib/gridparts";

export type Grid = { id: string; name: string; where: string; off: number; tz: string; avg: number[]; peak: number; local: number };
const PACE = 2.6;                  // hours a second

export function Hours({ grids, span }: { grids: Grid[]; span: string }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), [play, setPlay] = useState(true);
  const { t, setT, i } = useHand(24, 0), h = calm && play ? 23 : i, running = play && !calm && t < 24;
  useFrames(running, box, (dt) => setT((x) => Math.min(24, x + (dt / 1000) * PACE)));
  const sum = grids.reduce((a, g) => a + g.avg[h], 0), past = grids.filter((g) => g.peak <= h).length;
  return (
    <div ref={box}>
      <div className="flex flex-wrap items-end justify-between gap-x-10 gap-y-3">
        <p className="m-0 font-serif text-[22px] font-semibold leading-tight sm:text-[28px]">At <span className="tabular-nums text-accent">{clock(h)}</span> Eastern the seven use <span className="tabular-nums">{n0(sum)}</span> MW. {past === 0 ? "None has peaked." : past === 7 ? "All seven have peaked." : `${past} of 7 ${past === 1 ? "has" : "have"} peaked.`}</p>
        <button type="button" disabled={calm} onClick={() => { if (t >= 24) { setT(0); setPlay(true); } else setPlay((x) => !x); }} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{calm ? "Whole day" : running ? "Pause" : t >= 24 ? "Again" : "Play"}</button>
      </div>
      <ul className="m-0 mt-3 list-none border-t border-ink p-0">
        {grids.map((g) => {
          const on = h >= g.peak, low = Math.min(...g.avg), max = g.avg[g.peak], floor = 0.6;
          return (
            <li key={g.id} className="grid items-center gap-x-8 gap-y-1 border-b border-rule py-2 md:grid-cols-[190px_minmax(0,1fr)_250px]">
              <p className="m-0 text-sm"><strong>{g.name}</strong><span className="text-muted">, {g.where}</span></p>
              <div className="relative flex items-end gap-px" style={{ height: 46 }} role="img" aria-label={`${g.name}, average use by hour, Eastern time: highest ${n0(max)} MW at ${clock(g.peak)}, lowest ${n0(low)} MW.`}>
                {g.avg.map((v, x) => <span key={x} className="block" style={{ flex: "1 1 0", height: `${(100 * (v / max - floor)) / (1 - floor)}%`, background: x === g.peak && on ? "var(--color-accent)" : x <= h ? "var(--color-ink)" : "#E3DDD0" }} />)}
              </div>
              <p className={`m-0 text-sm tabular-nums md:text-right ${on ? "" : "text-muted"}`}>{on ? <><strong className="text-accent">{n0(max)} MW</strong> at {clock(g.local)} {g.tz}</> : "still climbing, or not up yet"}</p>
            </li>
          );
        })}
      </ul>
      <label className="mt-3 block max-w-[560px] text-sm">Move through the day<input type="range" min="0" max="23" value={h} aria-valuetext={`${clock(h)} Eastern`} onChange={(e) => { setPlay(false); setT(Number(e.target.value)); }} className="block h-[44px] w-full" style={{ accentColor: "var(--color-accent)" }} /></label>
      <p className="m-0 max-w-[76ch] text-xs text-muted">The average day of {span}, standard time. Each bar runs from 60 percent of the grid&apos;s own busiest hour to all of it, so the rows show habit, not size. Demand as each grid reports it to the EIA; California&apos;s can include power going into storage. Source: EIA, Form EIA-930, table eia930_all_demand.</p>
    </div>
  );
}
