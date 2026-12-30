"use client";
// Chain 985 (session 33056), Flex Alert direction A: the 38 scored alert evenings one after another, what California used against what the weather predicted, and a tally.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { clock, dayOf, nf, type Flex } from "../_lib/rest";

const PER = 4, W = 1000, H = 300, INK = "#2E2D29", RED = "#8C1515";
export function Evening({ flex }: { flex: Flex }) {
  const D = flex.days, N = (D.length + 5) * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9700), k = Math.min(D.length - 1, Math.floor(run.at / PER)), end = run.at >= D.length * PER, d = D[k];
  const kind = (x: { lo: number; hi: number }) => (x.lo > 0 ? 0 : x.hi < 0 ? 2 : 1), seen = D.slice(0, k + 1), n = [0, 1, 2].map((q) => seen.filter((x) => kind(x) === q).length);
  const lo = Math.min(...D.flatMap((x) => x.h.map((h) => Math.min(h[1], h[3])))), hi = Math.max(...D.flatMap((x) => x.h.map((h) => Math.max(h[1], h[4])))), h0 = 12, x = (h: number) => ((h - h0) / 11) * W, y = (v: number) => H - ((v - lo) / (hi - lo)) * H;
  const path = (i: 1 | 2) => d.h.map((h, j) => `${j ? "L" : "M"}${x(h[0]).toFixed(1)},${y(h[i]).toFixed(1)}`).join(""), band = `${d.h.map((h) => `${x(h[0]).toFixed(1)},${y(h[3]).toFixed(1)}`).join(" ")} ${[...d.h].reverse().map((h) => `${x(h[0]).toFixed(1)},${y(h[4]).toFixed(1)}`).join(" ")}`, boxed = d.h.filter((h) => h[5]);
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{end ? <>On {n[1]} of {D.length} evenings, <span className="text-accent">nobody can tell</span>. The change is smaller than the guess is good.</> : <>{dayOf(d.day, true)}: demand ran <span className="text-accent">{nf(Math.abs(d.cut))} MW {d.cut >= 0 ? "below" : "above"}</span> what the weather predicted.</>}</Say></div>
      <div className="mt-3 grid gap-x-10 gap-y-5 border-t border-ink pt-4 lg:grid-cols-[minmax(0,1fr)_280px]">
        <div>
          <svg viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="none" className="block h-[230px] w-full sm:h-[300px]" role="img" aria-label={`California's demand on ${dayOf(d.day, true)}, noon to midnight, against the prediction`}>
            {boxed.length > 0 && <rect x={x(boxed[0][0]) - W / 22} width={x(boxed[boxed.length - 1][0]) - x(boxed[0][0]) + W / 11} y={0} height={H} fill="#F4EEE3" />}
            <polygon points={band} fill="#D9CFBE" /><path d={path(2)} fill="none" stroke={INK} strokeWidth={2} strokeDasharray="7 5" vectorEffect="non-scaling-stroke" /><path d={path(1)} fill="none" stroke={RED} strokeWidth={4} vectorEffect="non-scaling-stroke" />
          </svg>
          <p className="m-0 mt-1 flex justify-between text-xs text-muted" style={{ maxWidth: "none" }}><span>noon</span><span>6 p.m.</span><span>11 p.m.</span></p>
          <p className="m-0 mt-2 flex flex-wrap gap-x-6 gap-y-1 text-sm" style={{ maxWidth: "none" }}><span><span aria-hidden="true" className="mr-2 inline-block h-[4px] w-6 align-middle" style={{ background: RED }} />used</span><span><span aria-hidden="true" className="mr-2 inline-block w-6 border-t-2 border-dashed border-ink align-middle" />predicted</span><span><span aria-hidden="true" className="mr-2 inline-block h-3 w-6 align-middle" style={{ background: "#D9CFBE" }} />where 90 of 100 guesses fall</span><span><span aria-hidden="true" className="mr-2 inline-block h-3 w-6 border border-rule align-middle" style={{ background: "#F4EEE3" }} />the alert, {clock(d.from)} to {clock(d.to)}</span></p>
        </div>
        <ul className="m-0 grid list-none content-start p-0" aria-label="The tally so far">{[["used less, for certain", 0], ["cannot tell", 1], ["used more, for certain", 2]].map(([s, q]) => <li key={s} className="flex items-baseline justify-between gap-x-4 border-b border-rule py-2"><span className="text-base">{s}</span><span className="font-mono tabular-nums" style={{ fontSize: "clamp(26px, 3vw, 38px)", color: q === 1 ? RED : INK }}>{n[q as number]}</span></li>)}<li className="pt-2 text-xs text-muted">Counted so far: {k + 1} of {D.length} alert days.</li></ul>
      </div>
      <Slide run={run} now={dayOf(d.day, true)}><span className="inline-block w-[140px]">{dayOf(d.day, true)}</span></Slide>
      <Note>A Flex Alert asks Californians to use less power for a few hours. The prediction comes from the temperature and the calendar, learned on days without an alert. &ldquo;For certain&rdquo; means the 90 percent range leaves out zero. Paid programs run on the same evenings, so a cut would not be the message&apos;s alone. EIA demand, California ISO notices, NOAA weather, 2018 to 2024.</Note>
    </div>
  );
}
