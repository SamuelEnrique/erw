"use client";
// Chain 985 (session 33053), Data direction B: the tables as shelves by subject, each table a spine as tall as its rows; the page takes one down at a time and says what one row of it is.
import { useMemo, useRef, useState } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { n0, type Table } from "../_lib/final";

const SHELF: [string, string][] = [["power", "Power"], ["oil", "Oil"], ["gas", "Natural gas"], ["products", "Gasoline, diesel and the rest"], ["coal", "Coal"], ["carbon", "Carbon"]], plain = (t: string) => { const s = t.replace(/_/g, " "); return s[0].toUpperCase() + s.slice(1); };
export function Row({ tables }: { tables: Table[] }) {
  const [s, setS] = useState("gas"), on = useMemo(() => tables.filter((t) => t[2] === s).sort((a, b) => b[5] - a[5]).slice(0, 60), [tables, s]), full = tables.filter((t) => t[2] === s).length, step = Math.max(1, Math.floor(on.length / 6)), stops = Array.from({ length: Math.min(6, on.length) }, (_, i) => i * step), [hand, setHand] = useState<number | null>(null), box = useRef<HTMLDivElement>(null), run = useRun(box, stops.length * 10, 9400), k = hand ?? stops[Math.min(stops.length - 1, Math.floor(run.at / 10))], t = on[k], big = Math.log10(on[0][5]), tall = (r: number) => 24 + (76 * Math.max(0, Math.log10(Math.max(10, r)) - 1)) / Math.max(0.1, big - 1), name = SHELF.find((q) => q[0] === s)![1];
  const go = (d: number) => { setHand((k + d + on.length) % on.length); run.to(run.at); };
  return (
    <div ref={box}>
      <div className="min-h-[250px] sm:min-h-[136px]"><p className="m-0 text-sm text-muted">One row of this table is</p><div className="mt-1"><Say wide={66}>{t[1]}</Say></div></div>
      <div role="img" aria-label={`${name}: ${on.length} tables, tallest ${n0(on[0][5])} rows; the one in hand is ${plain(t[0])}`} className="mt-4 flex items-end border-b-4 border-ink" style={{ height: 190, gap: on.length > 30 ? 2 : 5 }}>{on.map((x, i) => <span key={x[0]} className="block min-w-0" style={{ flex: "1 1 0", maxWidth: 34, height: `${tall(x[5])}%`, marginBottom: i === k ? 14 : 0, background: i === k ? "var(--color-accent)" : i % 3 === 0 ? "#2E2D29" : i % 3 === 1 ? "#6B6459" : "#A39C8D" }} />)}</div>
      <dl className="m-0 mt-4 grid grid-cols-1 gap-x-10 gap-y-2 sm:grid-cols-[minmax(0,1fr)_auto_auto]"><div className="min-w-0"><dt className="text-xs text-muted">Table</dt><dd className="m-0 break-words text-lg font-semibold leading-snug">{plain(t[0])}</dd></div><div><dt className="text-xs text-muted">Years</dt><dd className="m-0 text-lg tabular-nums">{t[3] === t[4] ? t[3] : `${t[3]} to ${t[4]}`}</dd></div><div><dt className="text-xs text-muted">Rows</dt><dd className="m-0 text-lg tabular-nums">{n0(t[5])}</dd></div></dl>
      <div className="mt-3 flex flex-wrap items-center gap-x-4 gap-y-2"><Choose label="Shelf" value={s} onPick={(q) => { setS(q); setHand(null); run.restart(); }} of={SHELF} /><button type="button" onClick={() => go(-1)} className="min-h-[44px] border border-muted bg-white px-4 text-sm">The one before</button><button type="button" onClick={() => go(1)} className="min-h-[44px] border border-muted bg-white px-4 text-sm">The next one</button><SiteLink href="/data" className="link-body flex min-h-[44px] items-center text-sm">Its columns, source and file</SiteLink></div>
      {hand === null && <Slide run={run} now={plain(t[0])}><span className="inline-block w-[92px]">Table <strong className="tabular-nums">{k + 1}</strong> of {on.length}</span></Slide>}
      <Note>{full > on.length ? `The ${on.length} largest of ${full} tables on this shelf. ` : `All ${full} tables on this shelf. `}A spine ten times as many rows is one step taller, so a tall one is much bigger than it looks. Only tables a visitor may read, with a row described in words.</Note>
    </div>
  );
}
