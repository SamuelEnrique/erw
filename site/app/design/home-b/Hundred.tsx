"use client";
// Chain 985 (session 33001), home direction B, "One hundred squares": the Lower 48's generation as a hundred squares, an
// hour at a time through one Eastern day. The sun's squares come down from the top of the block in the morning and go
// back up in the evening. The motion is the data: a square changes only when its share of the hour changed hands.
import { useMemo, useRef, useState, type ReactNode } from "react";
import { useCalm, useFrames } from "../_lib/clock";

export type Source = { id: string; name: string; made: string; mw: number[] };
type Props = { date: string; sources: Source[]; battery: number[]; source: ReactNode };

const HOUR = 800;                     // milliseconds an hour is shown
const FIRST = 5;                      // the day starts before the sun does
const n0 = (v: number) => Math.round(v).toLocaleString("en-US");
const clock = (h: number) => `${String(h).padStart(2, "0")}:00`;
/** each source's square; the one the reader follows is cardinal, whichever it is */
const INK: Record<string, { fill: string; edge: string }> = {
  nuclear: { fill: "var(--chart-light)", edge: "var(--chart-light)" }, coal: { fill: "var(--chart-grey)", edge: "var(--chart-grey)" }, gas: { fill: "var(--chart-ink)", edge: "var(--chart-ink)" },
  water: { fill: "var(--chart-blue)", edge: "var(--chart-blue)" }, wind: { fill: "#FFFFFF", edge: "var(--chart-blue)" }, other: { fill: "var(--color-rule)", edge: "var(--color-rule)" }, sun: { fill: "#FFFFFF", edge: "var(--chart-ink)" },
};
const HIT = { fill: "var(--color-accent)", edge: "var(--color-accent)" };

/** a hundred squares shared out by the largest remainder, so that they always come to a hundred */
function share(mw: number[]) {
  const all = mw.reduce((a, v) => a + v, 0), exact = mw.map((v) => (100 * v) / all), n = exact.map(Math.floor);
  const left = 100 - n.reduce((a, v) => a + v, 0);
  exact.map((v, i) => [v - n[i], i]).sort((x, y) => y[0] - x[0]).slice(0, left).forEach(([, i]) => { n[i] += 1; });
  return n;
}

export function Hundred({ date, sources, battery, source }: Props) {
  const calm = useCalm();
  const [h, setH] = useState(FIRST);
  const [play, setPlay] = useState(true);
  const [pick, setPick] = useState("sun");
  const box = useRef<HTMLDivElement>(null), into = useRef(0);
  const running = play && !calm;
  useFrames(running, box, (dt) => { into.current += dt; if (into.current >= HOUR) { into.current -= HOUR; setH((v) => (v + 1) % 24); } });

  const hours = useMemo(() => Array.from({ length: 24 }, (_, i) => share(sources.map((s) => s.mw[i]))), [sources]);
  const n = hours[h], at = sources.findIndex((s) => s.id === pick), followed = sources[at];
  // the squares, from the bottom row up and left to right; the sun is last in the list, so its squares are the top's
  const cells = n.flatMap((k, i) => Array<string>(k).fill(sources[i].id));
  const most = Math.max(...hours.map((x) => x[at]));
  const go = (v: number) => { setPlay(false); setH(v); };
  return (
    <div className="grid gap-x-14 gap-y-5 lg:grid-cols-[minmax(0,456px)_minmax(0,1fr)] lg:grid-rows-[auto_1fr]" ref={box}>
      <div role="img" aria-label={`At ${clock(h)} Eastern, of every 100 MWh generated in the Lower 48: ${sources.map((s, i) => `${s.name} ${n[i]}`).join(", ")}`}
        className="order-2 grid w-full grid-cols-10 gap-[5px] self-start lg:order-none lg:row-span-2">
        {Array.from({ length: 100 }, (_, k) => {
          const id = cells[(9 - Math.floor(k / 10)) * 10 + (k % 10)], c = id === pick ? HIT : INK[id];
          return <span key={k} className="block aspect-square border-2" style={{ background: c.fill, borderColor: c.edge, transition: "background-color 180ms ease-out, border-color 180ms ease-out" }} />;
        })}
      </div>

      <div className="order-1 min-w-0 lg:order-none">
        <p className="m-0 text-xs text-muted">The hour from <span className="tabular-nums">{clock(h)}</span> Eastern, {date}, the Lower 48</p>
        <p className="m-0 mt-1 font-serif text-[24px] font-semibold leading-[1.2] sm:text-[36px]" aria-live={running ? "off" : "polite"} data-readout="1">
          {followed.made} <span className="text-[44px] leading-none text-accent sm:text-[64px]">{n[at]}</span> of every 100 MWh.
        </p>
      </div>
      <div className="order-3 min-w-0 lg:order-none">
        <table className="w-full border-collapse text-sm">
          <thead><tr><th scope="col" className="py-1.5 text-left">Press a source to follow it</th><th scope="col" className="py-1.5 text-right">Of 100</th><th scope="col" className="py-1.5 text-right">MW</th></tr></thead>
          <tbody>
            {[...sources].reverse().map((s) => {
              const i = sources.indexOf(s), on = s.id === pick, c = on ? HIT : INK[s.id];
              return (
                <tr key={s.id} className={`border-b border-rule ${on ? "bg-paper" : ""}`}>
                  <th scope="row" className="p-0 text-left font-normal">
                    <button type="button" data-bar="1" aria-pressed={on} onClick={() => setPick(s.id)} className={`flex h-11 w-full items-center gap-2.5 sm:h-8 bg-transparent px-1 text-left ${on ? "font-semibold" : ""}`}>
                      <span className="block h-3 w-3 shrink-0 border-2" style={{ background: c.fill, borderColor: c.edge }} />{s.name}
                    </button>
                  </th>
                  <td className="text-right">{n[i]}</td><td className="pr-1 text-right">{n0(s.mw[h])}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
        <p className="m-0 mt-2 text-xs text-muted">Batteries are kept out of the hundred, since what they give back was counted when it was first made. This hour they {battery[h] < 0 ? "took in" : "gave back"} <span className="tabular-nums">{n0(Math.abs(battery[h]))}</span> MW, net.</p>
      </div>

      <div className="order-4 lg:order-none lg:col-span-2">
        <div className="flex items-end gap-4">
          <button type="button" onClick={() => setPlay((v) => !v)} className="min-h-[44px] w-[84px] shrink-0 border border-muted bg-white text-sm">{running ? "Pause" : "Play"}</button>
          <div className="flex h-[72px] min-w-0 flex-1 touch-pan-y items-end gap-[3px] border-b border-ink" role="group" aria-label={`The day by hour: ${followed.name}'s squares`}
            onPointerMove={(e) => { if (!e.buttons) return; const r = e.currentTarget.getBoundingClientRect(); go(Math.min(23, Math.max(0, Math.floor((24 * (e.clientX - r.left)) / r.width)))); }}>
            {hours.map((x, i) => (
              <button key={i} type="button" data-bar="1" onClick={() => go(i)} aria-label={`${clock(i)}, ${x[at]} of 100`} aria-pressed={i === h} className="flex h-full min-w-0 flex-1 flex-col justify-end bg-transparent p-0">
                <span className={`block w-full ${i === h ? "bg-accent" : "bg-muted/45"}`} style={{ height: `${Math.max(2, (100 * x[at]) / Math.max(1, most))}%` }} />
              </button>
            ))}
          </div>
        </div>
        <div className="mt-1 flex justify-between pl-[100px] text-xs text-muted"><span>00:00</span><span>06:00</span><span>12:00</span><span>18:00</span><span>23:00</span></div>
        <p className="m-0 mt-2 max-w-[68ch] text-xs text-muted">{source}</p>
      </div>
    </div>
  );
}
