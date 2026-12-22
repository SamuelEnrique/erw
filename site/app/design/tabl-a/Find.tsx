"use client";
// Chain 985 (session 33053), Data direction A: a search box over every listed table; it types five words of its own first, and the list narrows as it does.
import { useRef, useState } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Say, useRun } from "../_lib/stage";
import { n0, type Table } from "../_lib/final";

const WORDS = ["battery", "solar", "temperature", "coal", "interchange"], PER = 14, plain = (t: string) => { const s = t.replace(/_/g, " "); return s[0].toUpperCase() + s.slice(1); };
export function Find({ tables, rows }: { tables: Table[]; rows: number }) {
  const [typed, setTyped] = useState<string | null>(null), N = WORDS.length * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9400), k = Math.min(WORDS.length - 1, Math.floor(run.at / PER)), auto = run.at >= N ? "" : WORDS[k].slice(0, 1 + (run.at % PER)), q = typed ?? auto, w = q.toLowerCase().split(/\s+/).filter(Boolean), hit = tables.filter((t) => { const s = `${t[0].replace(/_/g, " ")} ${t[1]}`.toLowerCase(); return w.every((x) => s.includes(x)); }), show = [...hit].sort((a, b) => b[5] - a[5]).slice(0, 7), none = !q;
  return (
    <div ref={box}>
      <div className="min-h-[146px] sm:min-h-[90px]"><Say wide={62}>{none ? <><span className="tabular-nums text-accent">{n0(tables.length)} tables</span>. Type a word and the list gets shorter.</> : <><span className="tabular-nums text-accent">{hit.length ? n0(hit.length) : "No"} {hit.length === 1 ? "table" : "tables"}</span> with &ldquo;{q}&rdquo;{hit.length ? "." : ". Try a simpler word."}</>}</Say></div>
      <div className="mt-3 flex flex-wrap items-end gap-3"><label className="min-w-0 flex-1 text-sm" style={{ flexBasis: 300 }}>What are you looking for?<input type="search" value={q} onChange={(e) => { setTyped(e.target.value); run.to(run.at); }} onFocus={() => { if (typed === null) { setTyped(""); run.to(run.at); } }} className="mt-1 block min-h-[52px] w-full border-2 border-ink bg-white px-3 text-lg text-ink" /></label><button type="button" onClick={() => { setTyped(null); run.restart(); }} disabled={run.calm} className="min-h-[52px] border border-muted bg-white px-4 text-sm">Show me again</button></div>
      <ol className="m-0 mt-4 list-none border-t border-ink p-0" style={{ minHeight: 462 }}>{show.map((t) => <li key={t[0]} className="grid items-center gap-x-6 gap-y-1 border-b border-rule py-2 sm:grid-cols-[minmax(0,1fr)_104px_120px]" style={{ minHeight: 66 }}><div className="min-w-0"><p className="m-0 break-words text-base font-semibold leading-snug" style={{ maxWidth: "none" }}><SiteLink href="/data" className="link-body">{plain(t[0])}</SiteLink></p><p className="m-0 text-sm leading-snug text-muted" style={{ maxWidth: "none", display: "-webkit-box", WebkitLineClamp: 2, WebkitBoxOrient: "vertical", overflow: "hidden" }}>{t[1]}</p></div><span className="text-sm tabular-nums">{t[3] === t[4] ? t[3] : `${t[3]} to ${t[4]}`}</span><span className="text-sm tabular-nums text-muted">{n0(t[5])} rows</span></li>)}</ol>
      <p className="m-0 mt-2 text-sm text-muted">{hit.length > show.length ? `The ${show.length} largest of ${n0(hit.length)}. One more word will help.` : hit.length ? "That is all of them." : "Nothing by that name."}</p>
      <Note>Tables a visitor may read, with a row described in words: {n0(tables.length)} of them, out of {n0(rows)} rows listed in all. Each opens to its columns, its source, its license and the file. Tables that wait for a publisher&apos;s permission are not in this list.</Note>
    </div>
  );
}
