"use client";
// Chain 985 (session 33055), Privacy direction A: pick what you do here and read what is kept, for how long and who else sees it. Every line restates one on /privacy or /terms.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";

type Act = { do: string; say: string; keep: string[]; long: string; who: string };
const ACTS: Act[] = [
  { do: "Open a page", say: "five things, and none is your name", keep: ["the page", "the tool on it", "what happened: opened, changed, compared or downloaded", "the day", "a code for your browser, for that day only"], long: "The code goes when the day is over. The day's totals stay two years (730 days).", who: "The companies that run our servers handle each request, as any host does." },
  { do: "Ask a question", say: "the question, not who asked it", keep: ["the question", "the time", "whether it was answered"], long: "No end date is given today.", who: "Claude, a model made by Anthropic, reads the question to answer it." },
  { do: "Sign up for an email", say: "your address, until you say stop", keep: ["your address", "which emails you chose", "when you joined, confirmed or left"], long: "Until you leave. Then only a note not to write to you again, removed if you ask.", who: "Resend, which sends our emails." },
  { do: "Play the battery game", say: "your score, and a nickname if you give one", keep: ["the day you played, your moves and your score", "a random number for that one play", "a nickname, if you post your score"], long: "No end date is given today.", who: "Nobody else. Your battery settings never leave your device." },
  { do: "Build a thesis", say: "your thesis and the report on it", keep: ["the thesis you typed", "the report written for it", "the times"], long: "No end date is given today.", who: "Claude writes the report, on GitHub's servers." },
  { do: "Ask for an analysis", say: "your question and your address, so a person can answer", keep: ["your question", "your email address"], long: "No end date is given today.", who: "Samuel Enrique, who runs the ERW, reads it and answers." },
], NEVER = ["your internet address", "your kind of browser or device", "the page you came from", "what you type into a tool"], PER = 8;
export function Keep() {
  const N = ACTS.length * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9600), k = run.at >= N ? 0 : Math.floor(run.at / PER), a = ACTS[k], part = run.at >= N ? PER : run.at % PER;
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{a.do}, and we keep <span className="text-accent">{a.say}</span>.</Say></div>
      <div role="group" aria-label="What you do" className="mt-3 grid grid-cols-2 border-t border-ink sm:grid-cols-3 lg:grid-cols-6 lg:gap-x-4">{ACTS.map((x, i) => <button key={x.do} type="button" aria-pressed={i === k} onClick={() => run.to(i * PER + PER - 1)} className="min-h-[52px] bg-white px-0 text-left text-base" style={{ borderTop: `4px solid ${i === k ? "var(--color-accent)" : "transparent"}`, color: i === k ? "var(--color-accent)" : "var(--color-ink)", fontWeight: i === k ? 700 : 400 }}>{x.do}</button>)}</div>
      <div className="mt-5 grid gap-x-12 gap-y-6 sm:grid-cols-2 lg:grid-cols-[minmax(0,1.2fr)_minmax(0,1fr)_minmax(0,1fr)]">
        <div style={{ minHeight: 216 }}><h2 className="m-0 text-lg">What we keep</h2><ul className="m-0 mt-2 list-none border-t border-rule p-0">{a.keep.map((x, i) => i <= part && <li key={x} className="border-b border-rule py-2 text-base leading-snug">{x}</li>)}</ul></div>
        <div><h2 className="m-0 text-lg">For how long</h2><p className="m-0 mt-2 border-t border-rule pt-2 text-base leading-snug">{a.long}</p><h2 className="m-0 mt-5 text-lg">Who else sees it</h2><p className="m-0 mt-2 border-t border-rule pt-2 text-base leading-snug">{a.who}</p></div>
        <div className="p-5" style={{ background: "#F9F6F0" }}><h2 className="m-0 text-lg">Never written down when we count a visit</h2><ul className="m-0 mt-2 list-none p-0">{NEVER.map((x) => <li key={x} className="border-t border-rule py-2 text-base leading-snug">{x}</li>)}</ul></div></div>
      <Slide run={run} now={a.do}><span className="inline-block w-[86px]"><strong className="tabular-nums">{k + 1}</strong> of {ACTS.length}</span></Slide>
      <Note>No advertising, no tracking cookies, no profile of anyone. If your browser asks not to be tracked, we count nothing at all. A visit made with a reviewer&apos;s link is counted under that link&apos;s label. To stop a flood of requests, we also keep a scrambled code of an address for a day. The full words stay below.</Note>
    </div>
  );
}
