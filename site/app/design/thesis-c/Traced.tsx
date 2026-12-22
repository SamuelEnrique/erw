"use client";
// Chain 985 (session 33002), Thesis Builder direction C, "Every number, traced": one plain paragraph about a real series, and
// each of its numbers walked back to the rows it came from: the months light up in the strip, the rows and the arithmetic
// stand beside it. The paragraph is written here from the series' own values; it is not quoted from a report.
import { useRef, useState } from "react";
import { SiteLink as Link } from "@/components/SiteLink";
import { useCalm, useFrames } from "../_lib/clock";
import { SAYS, monthAt, n0, readings, scale, words, type Niche } from "../_lib/thesis";
import { AskBox } from "../_lib/thesisparts";

const HOLD = 2400;                     // milliseconds a number is held up to its rows
type Claim = { say: string; rows: number[]; how: string };

export function Traced({ niches }: { niches: Niche[] }) {
  const calm = useCalm();
  const [at, setAt] = useState(0), [k, setK] = useState(0), [play, setPlay] = useState(true);
  const box = useRef<HTMLDivElement>(null), t = useRef(0);
  const n = niches[at], S = SAYS[n.id], u = scale(n), R = readings(n), v = n.value, L = R.last;
  const C: Claim[] = [
    { say: `${u.say(v[L])} ${u.unit}`, rows: [L], how: `${n0(v[L])} MWh, as published, over ${n0(u.by)}.` },
    { say: `${Math.abs(R.change).toFixed(1)} percent`, rows: [L - 12, L], how: `${n0(v[L])} over ${n0(v[L - 12])}, less one: ${R.change >= 0 ? "" : "−"}${Math.abs(R.change).toFixed(1)} percent.` },
    { say: `${u.say(v[R.peak])} ${u.unit}`, rows: [R.peak], how: `The largest of the ${n0(v.length)} months held.` },
    { say: `${u.say(R.year)} ${u.unit}`, rows: Array.from({ length: 12 }, (_, i) => L - 11 + i), how: `Twelve rows added: ${n0(R.year)} MWh.` },
  ];
  const running = play && !calm;
  useFrames(running, box, (dt) => { t.current += dt; if (t.current >= HOLD) { t.current = 0; setK((x) => (x + 1) % C.length); } });
  const hold = (i: number) => { setPlay(false); setK(i); };
  const now = C[k], lit = new Set(now.rows), max = Math.max(...v);
  const num = (i: number) => (
    <button type="button" onClick={() => hold(i)} aria-pressed={i === k} className={`inline cursor-pointer whitespace-nowrap border-b-2 px-0.5 font-serif font-semibold leading-tight tabular-nums ${i === k ? "border-accent bg-paper text-accent" : "border-muted text-ink hover:text-accent"}`}>{C[i].say}</button>
  );
  return (
    <div className="flex flex-col gap-8" ref={box}>
      <div className="grid gap-x-14 gap-y-6 lg:grid-cols-[minmax(0,1fr)_320px]">
        <div className="min-w-0">
          <p className="m-0 font-serif text-[24px] leading-[1.5] sm:text-[32px] sm:leading-[1.45]" style={{ fontWeight: 400 }} data-claim="1">
            {S.who} {S.did} {num(0)}{S.of} in {words(monthAt(n, L))}, {num(1)} {R.more} than a year earlier. The most in one month was {num(2)}, in {words(monthAt(n, R.peak))}. The last twelve months came to {num(3)}.
          </p>
        </div>
        <section aria-label="Where the number came from" className="min-h-[236px] border-t border-ink pt-3" aria-live={running ? "off" : "polite"}>
          <p className="m-0 font-serif text-[40px] font-semibold leading-none tabular-nums text-accent">{now.say}</p>
          <p className="m-0 mt-2 text-sm">{now.how}</p>
          <table className="mt-3 w-full border-collapse text-sm">
            <thead><tr><th scope="col" className="py-1 text-left text-xs">Row</th><th scope="col" className="py-1 text-right text-xs">MWh, as held</th></tr></thead>
            <tbody>
              {(now.rows.length > 3 ? [now.rows[0], now.rows[1], now.rows[now.rows.length - 1]] : now.rows).map((i, j) => (
                <tr key={i} className="border-b border-rule"><td className="py-1 font-mono">{monthAt(n, i)}{now.rows.length > 3 && j === 1 ? <span className="font-sans text-xs text-muted"> and 9 more</span> : null}</td><td className="py-1 text-right font-mono">{n0(v[i])}</td></tr>
              ))}
            </tbody>
          </table>
        </section>
      </div>
      <figure className="m-0">
        <div style={{ height: 120 }}><svg viewBox={`0 0 ${v.length * 4} 120`} preserveAspectRatio="none" className="block w-full" style={{ height: 120 }} role="img" aria-label={`${S.what}, one bar a month, ${n.from} to ${n.to}. The bars behind "${now.say}" are lit.`}>
          {v.map((x, i) => <rect key={i} x={i * 4} width="3" y={119 - (115 * x) / max} height={(115 * x) / max} fill={lit.has(i) ? "var(--color-accent)" : "#C9C3B6"} />)}
          <rect x="0" y="119" width={v.length * 4} height="1" fill="var(--color-ink)" />
        </svg></div>
        <div className="mt-1 flex justify-between text-xs tabular-nums text-muted"><span>{n.from}</span><span>{n.to}</span></div>
        <figcaption className="mt-2 flex flex-wrap items-start justify-between gap-x-8 gap-y-3">
          <p className="m-0 max-w-[68ch] text-xs text-muted">{S.what}, one bar a month. Source: {S.source}; table {n.table}. <Link href={`/data/methods/${S.method}`}>Method note</Link><br />Written for this page from the series itself, to show the check. It is not taken from a report.</p>
          <button type="button" onClick={() => setPlay((x) => !x)} disabled={calm} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{running ? "Pause" : calm ? "Press a number" : "Play"}</button>
        </figcaption>
      </figure>
      <AskBox wide niches={niches} at={at} pick={(i) => { setAt(i); setK(0); t.current = 0; setPlay(true); }} />
    </div>
  );
}
