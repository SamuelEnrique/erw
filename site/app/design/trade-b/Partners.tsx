"use client";
// Chain 985 (session 33030), Exchange direction B: one region in the middle, its neighbors on the two sides: those it buys from at the left, those it sells
// to at the right, each a band as thick as the energy. The years slide; the reader changes the region.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { YEARS, slide } from "../_lib/use";
import { REGION, type Trade } from "../_lib/where";

const n1 = (v: number) => (v >= 9.95 ? Math.round(v).toString() : v.toFixed(1)), low = (r: string) => REGION[r].replace(/^The /, "the ");
export function Partners({ trade }: { trade: Trade }) {
  const [me, setMe] = useState("CAL"), N = YEARS.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), s = run.calm || run.ended ? { i: run.at, next: run.at, e: 0, near: run.at } : slide(run.x, N), y = YEARS[s.near];
  const mates = [...new Set(trade.filter((t) => t[0] === me || t[1] === me).map((t) => (t[0] === me ? t[1] : t[0])))], sold = (r: string, i: number) => { const t = trade.find((q) => q[2] === YEARS[i] && ((q[0] === me && q[1] === r) || (q[1] === me && q[0] === r))); return t ? (t[0] === me ? t[3] : -t[3]) : 0; }, now = (r: string) => sold(r, s.i) + (sold(r, s.next) - sold(r, s.i)) * s.e, max = Math.max(...YEARS.map((_, i) => Math.max(mates.reduce((q, r) => q + Math.max(0, sold(r, i)), 0), mates.reduce((q, r) => q + Math.max(0, -sold(r, i)), 0))));
  const net = mates.reduce((q, r) => q + sold(r, s.near), 0), big = mates.reduce((a, r) => (Math.abs(sold(r, s.near)) > Math.abs(sold(a, s.near)) ? r : a), mates[0]), T = 270, G = 14, sides = [-1, 1].map((d) => { const of = mates.filter((r) => now(r) * d > 0.02).sort((a, b) => Math.abs(sold(b, N)) - Math.abs(sold(a, N))), sum = of.reduce((q, r) => q + Math.abs(now(r)), 0); let a = (300 - ((sum * T) / max + G * Math.max(0, of.length - 1))) / 2, m = (300 - (sum * T) / max) / 2; return { d, of: of.map((r) => { const h = (Math.abs(now(r)) * T) / max, o = { r, h, a, m }; a += h + G; m += h; return o; }) }; }), tall = Math.max(...[-1, 1].map((d) => mates.reduce((q, r) => q + Math.max(0, now(r) * d), 0))) * (T / max);
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={60}>In {y}, {low(me)} {net < 0 ? "bought" : "sold"} <span className="whitespace-nowrap tabular-nums text-accent">{n1(Math.abs(net))} TWh</span> {net < 0 ? "more than it sold" : "more than it bought"}. Its biggest trade was {sold(big, s.near) < 0 ? "with" : "to"} {low(big)}: {n1(Math.abs(sold(big, s.near)))}.</Say></div>
      <div aria-hidden="true" className="mt-3 flex justify-between border-t border-ink pt-2 text-sm font-semibold"><span>It buys from</span><span>It sells to</span></div>
      <div className="relative" style={{ height: 300 }}><svg viewBox="0 0 1000 300" preserveAspectRatio="none" role="img" aria-label={`${REGION[me]}, ${y}: ${mates.map((r) => `${sold(r, s.near) < 0 ? "buys" : "sells"} ${n1(Math.abs(sold(r, s.near)))} TWh ${sold(r, s.near) < 0 ? "from" : "to"} ${low(r)}`).join(", ")}`} className="absolute inset-0 h-full w-full">{sides.flatMap(({ d, of }) => of.map(({ r, h, a, m }) => { const x0 = d < 0 ? 170 : 830, x1 = d < 0 ? 470 : 530, c = (x0 + x1) / 2; return <path key={r} d={`M${x0},${a}C${c},${a} ${c},${m} ${x1},${m}L${x1},${m + h}C${c},${m + h} ${c},${a + h} ${x0},${a + h}Z`} fill={d < 0 ? "var(--color-ink)" : "var(--color-accent)"} opacity={r === big ? 1 : 0.62} />; }))}<rect x="468" width="64" y={150 - Math.max(12, tall) / 2} height={Math.max(12, tall)} fill="#CFC5B4" /></svg>
        {sides.flatMap(({ d, of }) => of.map(({ r, h, a }) => <span key={r} className="absolute text-xs leading-tight sm:text-sm" style={{ [d < 0 ? "left" : "right"]: 0, top: a + h / 2, transform: "translateY(-50%)", width: "16%", textAlign: d < 0 ? "left" : "right" }}><strong className="tabular-nums">{n1(Math.abs(now(r)))}</strong> {REGION[r].replace(/^The /, "")}</span>))}</div>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Region" value={me} onPick={(v) => { setMe(v); run.restart(); }} of={Object.entries(REGION).filter(([k]) => k !== "CAN" && k !== "MEX")} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={String(y)}><strong>{y}</strong></Slide></div></div>
      <Note>TWh in the year, the balance with each neighbor: power that went both ways over a border is netted. EIA&apos;s thirteen regions of the Lower 48, with Canada and Mexico. Where the two sides of a border report different numbers, their mean. Metered flow, not contracts. Source: EIA, Form 930; table interchange_pair_monthly.</Note>
    </div>
  );
}
