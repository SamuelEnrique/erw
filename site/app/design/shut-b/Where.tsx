"use client";
// Chain 985 (session 33064), the page a visitor meets at a tool still in review, direction B: a box to say what they came for, and the open pages that match.
import { useRef, useState } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Say, useRun } from "../_lib/stage";

export type Open = { href: string; label: string; line: string; group: string };
const WORDS = ["battery", "price", "gas", "storm"], PER = 24;
export function Where({ pages }: { pages: Open[] }) {
  const N = (WORDS.length + 0.6) * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9500), [own, setOwn] = useState<string | null>(null), k = Math.min(WORDS.length - 1, Math.floor(run.at / PER)), u = run.x - k * PER, end = run.at >= WORDS.length * PER, typed = own ?? (end ? "" : WORDS[k].slice(0, Math.min(WORDS[k].length, Math.ceil(u / 1.4)))), q = typed.trim().toLowerCase();
  const hit = pages.filter((p) => q.length < 2 || `${p.label} ${p.line}`.toLowerCase().includes(q)), groups = [...new Set(pages.map((p) => p.group))];
  return (
    <div ref={box}>
      <p className="m-0 text-lg">It will open when it has been checked. <strong>{pages.length} others are open now.</strong></p>
      <label htmlFor="came-for" className="mt-5 block text-sm">What did you come for?</label>
      <div className="mt-1 flex flex-wrap gap-3"><input id="came-for" type="text" value={typed} autoComplete="off" onChange={(e) => setOwn(e.target.value)} onFocus={() => { if (own === null) setOwn(""); }} className="min-h-[52px] min-w-0 flex-1 border-2 border-ink bg-white px-4 text-lg" /><button type="button" disabled={run.calm} onClick={() => { setOwn(null); run.restart(); }} className="min-h-[52px] border border-muted bg-white px-4 text-sm">Show me again</button></div>
      <div className="mt-4 min-h-[52px]"><Say wide={62}>{q.length < 2 ? <>All {pages.length}, by kind.</> : hit.length ? <><span className="text-accent">{hit.length} {hit.length === 1 ? "page" : "pages"}</span> with &ldquo;{q}&rdquo;.</> : <>Nothing open with &ldquo;{q}&rdquo;. Try a shorter word.</>}</Say></div>
      <div className="mt-2 border-t border-ink pt-3" style={{ minHeight: 420 }}>{q.length >= 2 ? <ul className="m-0 grid list-none gap-x-12 p-0 lg:grid-cols-2">{hit.slice(0, 12).map((p) => <li key={p.href} className="border-b border-rule py-2"><SiteLink href={p.href} className="link-body flex min-h-[32px] items-center text-base font-semibold">{p.label}</SiteLink><span className="block text-sm leading-snug text-muted">{p.line}</span></li>)}</ul>
        : <div className="grid gap-x-10 gap-y-5 sm:grid-cols-2 lg:grid-cols-3">{groups.map((g) => <div key={g}><h2 className="m-0 text-base">{g}</h2><ul className="m-0 mt-1 list-none p-0">{pages.filter((p) => p.group === g).map((p) => <li key={p.href}><SiteLink href={p.href} className="link-body flex min-h-[32px] items-center text-sm">{p.label}</SiteLink></li>)}</ul></div>)}</div>}</div>
      <Note>The heading is the same at every closed address. The pages listed as open are those of the menu that the launch audit of 22 December 2026 does not hold back; the real page would read the release list.</Note>
    </div>
  );
}
