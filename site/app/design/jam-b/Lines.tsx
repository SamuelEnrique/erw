"use client";
// Chain 985 (session 33028), Congestion direction B: SPP's twelve costliest constraints of 2026, one rectangle each: as wide as the hours it was full, as
// tall as what it cost in those hours, so the area is its bill. They are laid side by side, the costliest at the left, and arrive from the twelfth to the first.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import type { Line } from "../_lib/where";

const cap = (w: string) => (/\d/.test(w) || w.length < 4 ? w : w[0] + w.slice(1).toLowerCase());
const plain = (m: string) => { const [k, ...r] = m.split(" "), [a, b] = r.join(" ").split(" - ").map((s) => s.trim().split("_").map(cap).join(" ")); return { kind: k === "XFMR" ? "transformer" : "line", name: k === "XFMR" || a === b ? a : `${a} to ${b}` }; };
export function Lines({ lines }: { lines: Line[] }) {
  const N = lines.length, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), at = N + 1 - Math.max(1, run.at), W = lines.reduce((s, l) => s + l[3], 0), H = Math.max(...lines.map((l) => l[5])), l = lines[at - 1], p = plain(l[1]);
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={60}>{at === 1 ? "The costliest was" : `Number ${at}:`} the <span className="text-accent">{p.name}</span> {p.kind}: full for {l[3].toLocaleString("en-US")} hours, at ${Math.round(l[5])} a MW on average.</Say></div>
      <div role="img" aria-label={`Twelve constraints: ${lines.map((q) => `${plain(q[1]).name}, ${q[3]} hours at ${Math.round(q[5])} dollars`).join("; ")}`} className="mt-3 flex items-end border-b border-ink" style={{ height: "clamp(200px, 25vw, 290px)" }}>{lines.map((q, k) => <span key={q[0]} className="block" style={{ width: `${(100 * q[3]) / W}%`, height: `${(100 * q[5]) / H}%`, background: k >= at - 1 ? (k === at - 1 ? "var(--color-accent)" : "var(--color-ink)") : "#EFE9DD", boxShadow: "inset -2px 0 0 #FFFFFF" }} />)}</div>
      <p className="m-0 mt-1 text-sm text-muted">Wide: many hours full. Tall: dear while it was full. The area is the bill.</p>
      <ol className="m-0 mt-4 grid list-none gap-x-10 border-t border-rule p-0 lg:grid-cols-2">{lines.map((q, k) => { const n = plain(q[1]); return <li key={q[0]} className="grid grid-cols-[22px_minmax(0,1fr)_74px_58px] items-baseline gap-x-2 border-b border-rule py-1.5" style={{ color: k === at - 1 ? "var(--color-accent)" : undefined }}><span className="text-xs tabular-nums">{k + 1}</span><span className="text-base leading-tight">{n.name} <span className="text-xs text-muted">{n.kind}</span></span><span className="text-right font-mono text-sm tabular-nums">{q[3].toLocaleString("en-US")} h</span><span className="text-right font-mono text-sm tabular-nums">${Math.round(q[5])}</span></li>; })}</ol>
      <Slide run={run} now={`${at}: ${p.name}`}>Number <strong>{at}</strong></Slide>
      <Note>SPP&apos;s day-ahead market, January to 20 December 2026: the hours each line or transformer was at its limit, and the mean shadow price then, which is what one more MW of room would have saved. The bill is the two multiplied. The names are the two ends as SPP writes them, some cut short; one piece of equipment can be here twice, for two different outages it guards against. Source: SPP, Day-Ahead Binding Constraints; table constraints_binding_hourly.</Note>
    </div>
  );
}
