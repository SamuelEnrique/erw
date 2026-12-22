"use client";
// Chain 985 (session 33055), Privacy direction B: one visit as the line it leaves; the clock goes to midnight, the code is struck out, and only a count is left. An example, and it says so.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";

const N = 60, LINE: [string, string][] = [["The page", "/storage"], ["The tool", "Storage"], ["What happened", "opened"], ["The day", "a Tuesday"], ["A code, for today", "k7 ... 3f"]], NOT = ["Your name", "Your internet address", "Your browser and device", "Where you came from", "What you typed"];
export function Visit() {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9600), a = run.at, wrote = Math.min(LINE.length, Math.floor(a / 4)), hour = Math.min(24, 9 + Math.max(0, a - 22) * 0.75), night = a >= 42, clock = night ? "midnight" : hour < 12 ? `${Math.floor(hour)} a.m.` : `${Math.floor(hour) === 12 ? 12 : Math.floor(hour) - 12} p.m.`, days = Math.round(730 * Math.max(0, Math.min(1, (a - 46) / 13)));
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{a < 22 ? <>You open one page. This is <span className="text-accent">all we write down</span>.</> : !night ? <>For the rest of the day, a code tells your browser <span className="text-accent">from the next one</span>.</> : a < 46 ? <>At midnight, the code <span className="text-accent">is deleted</span>. Tomorrow you are somebody new.</> : <>What is left is a count: <span className="text-accent">one more visit that day</span>. After two years, that goes too.</>}</Say></div>
      <div className="mt-3 grid items-start gap-x-14 gap-y-6 border-t border-ink pt-4 lg:grid-cols-[minmax(0,1fr)_330px]">
        <div><p className="m-0 flex justify-between text-sm" style={{ maxWidth: "none" }}><strong>The line we keep</strong><span className="tabular-nums text-muted">{a < 46 ? clock : `day ${days} of 730`}</span></p>
          <dl className="m-0 mt-2 border-t border-rule">{LINE.map(([l, v], i) => { const gone = night && i === 4, there = i < wrote; return <div key={l} className="grid grid-cols-[130px_minmax(0,1fr)] items-center gap-x-4 border-b border-rule sm:grid-cols-[180px_minmax(0,1fr)]" style={{ minHeight: 48 }}><dt className="text-sm text-muted">{l}</dt><dd className="m-0 font-mono text-lg" style={{ color: gone ? "var(--color-accent)" : "var(--color-ink)" }}>{!there ? "" : gone ? "deleted" : v}</dd></div>; })}</dl>
          <div aria-hidden="true" className="mt-4" style={{ height: 10, background: "#E8E0D0" }}><span className="block h-full" style={{ width: `${a < 46 ? (100 * (hour - 9)) / 15 : (100 * days) / 730}%`, background: a < 46 ? "var(--color-ink)" : "var(--color-accent)" }} /></div><p className="m-0 mt-1 text-xs text-muted">{a < 46 ? "The day, from nine in the morning to midnight" : "Two years, and then the day's count is deleted"}</p></div>
        <div className="p-5" style={{ background: "#F9F6F0" }}><h2 className="m-0 text-lg">Not on the line</h2><ul className="m-0 mt-2 list-none p-0">{NOT.map((x) => <li key={x} className="border-t border-rule py-2 text-base">{x}</li>)}</ul></div></div>
      <Slide run={run} now={a < 46 ? clock : `day ${days} of 730`}><span className="inline-block w-[96px] tabular-nums">{a < 46 ? clock : `day ${days}`}</span></Slide>
      <Note>An example, not a real visit: the code and the day are made up to show the shape of a line. Times are UTC. If your browser asks not to be tracked, no line is written. Asking a question, signing up, playing or building a thesis keeps more, and the full words below say what. The company that runs our database keeps its own copies for a few days.</Note>
    </div>
  );
}
