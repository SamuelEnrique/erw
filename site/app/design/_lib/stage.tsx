"use client";
// Chain 985 (sessions 33009 to 33015): the parts the later directions share, so that only the drawing differs: a run from 0 to n that
// starts on its own, stops at the end, stands still for a reader who asked for no motion, and can be moved by hand.
import { useId, useState, type ReactNode, type RefObject } from "react";
import { useCalm, useFrames } from "./clock";

export type Run = { at: number; x: number; n: number; calm: boolean; running: boolean; ended: boolean; toggle: () => void; restart: () => void; to: (v: number) => void };
/** a run over the steps 0 to n that takes `ms` milliseconds; `at` is the step, `x` the place between steps */
export function useRun(box: RefObject<HTMLDivElement | null>, n: number, ms: number): Run {
  const calm = useCalm(), [k, setK] = useState(0), [play, setPlay] = useState(true);
  const running = play && !calm && k < n, x = calm && play ? n : Math.min(k, n);
  useFrames(running, box, (dt) => setK((v) => Math.min(n, v + (dt / ms) * n)));
  const restart = () => { setK(0); setPlay(true); };
  return { at: Math.floor(x + 1e-9), x, n, calm, running, ended: k >= n, restart, to: (v) => { setPlay(false); setK(v); }, toggle: () => { if (k >= n) restart(); else setPlay((p) => !p); } };
}
export function PlayButton({ run }: { run: Run }) {
  return <button type="button" disabled={run.calm} onClick={run.toggle} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{run.calm ? "Still" : run.running ? "Pause" : run.ended ? "Again" : "Play"}</button>;
}
export function Say({ children, wide = 44 }: { children: ReactNode; wide?: number }) {
  return <p className="m-0 font-serif font-semibold leading-snug" style={{ fontSize: "clamp(22px, 2.6vw, 32px)", maxWidth: `${wide}ch`, flex: "1 1 320px" }}>{children}</p>;
}
export function Pick<T extends string>({ label, value, of, onPick }: { label: string; value: T; of: readonly (readonly [T, string])[]; onPick: (v: T) => void }) {
  return (
    <div role="group" aria-label={label} className="flex flex-wrap">
      {of.map(([v, say]) => <button key={v} type="button" aria-pressed={v === value} onClick={() => onPick(v)} className={`min-h-[44px] border px-4 text-sm ${v === value ? "border-accent bg-accent text-white" : "border-muted bg-white text-ink hover:border-accent"}`}>{say}</button>)}
    </div>
  );
}
export function Choose<T extends string>({ label, value, of, onPick }: { label: string; value: T; of: readonly (readonly [T, string])[]; onPick: (v: T) => void }) {
  return <label className="flex max-w-full items-center gap-2 text-sm"><span className="whitespace-nowrap">{label}</span> <select value={value} onChange={(e) => onPick(e.target.value as T)} className="min-h-[44px] min-w-0 max-w-full border border-muted bg-white px-2 text-sm">{of.map(([v, say]) => <option key={v} value={v}>{say}</option>)}</select></label>;
}
export function Slide({ run, now, children }: { run: Run; now: string; children: ReactNode }) {
  const id = useId();
  return (
    <div className="mt-3 flex flex-wrap items-center gap-x-6 gap-y-2">
      <label htmlFor={id} className="text-sm">{children}</label>
      <input id={id} type="range" min="0" max={run.n} step="1" value={run.at} aria-valuetext={now} onChange={(e) => run.to(Number(e.target.value))} className="h-[44px] min-w-[200px] max-w-[420px] flex-1" style={{ accentColor: "var(--color-accent)" }} />
      <PlayButton run={run} />
    </div>
  );
}
export function Note({ children }: { children: ReactNode }) { return <p className="m-0 mt-2 max-w-[92ch] text-xs text-muted">{children}</p>; }
