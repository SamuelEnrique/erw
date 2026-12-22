"use client";
// Chain 985 (session 33022), Severance direction B: the tax on a month's oil or gas, plain, then with each break the law allows, one after another. The
// sums are lib/severance.ts's own; the reader sets the volume and the price.
import { useRef, useState } from "react";
import rules from "@/data/severance_rules.json";
import { compute, type Rules } from "@/lib/severance";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { monthOf, type Month } from "../_lib/money";

const R = rules as unknown as Rules, money = (v: number) => `$${Math.round(v).toLocaleString("en-US")}`;
const PLAIN: Record<string, [string, string]> = {
  tx_eor: ["Pushed out with water or gas", "certified enhanced recovery"], tx_eor_co2: ["Pushed out with captured carbon", "enhanced recovery, the most it can fall"], tx_oil_inactive: ["Brought back after two years idle", "certified, for five years"],
  tx_hcg: ["A costly well", "at the median cost, for ten years"], tx_restim: ["Fractured again", "certified, up to three years"], tx_gas_inactive: ["Brought back after two years idle", "certified, for five years"], tx_would_flare: ["Used on site instead of flared", "within 1,000 feet of the well"],
  la_incapable: ["A small well", "25 barrels a day or less"], la_stripper: ["A very small well", "10 barrels a day or less"], la_oil_inactive: ["Brought back after two years idle", "for ten years"], la_oil_orphan: ["Adopted from the orphan list", "for ten years"], la_oil_horizontal: ["A horizontal well", "until it has paid for itself, two years at most"], la_oil_deep: ["Deeper than 15,000 feet", "until it has paid for itself, two years at most"] };
const SETS = [["TX|oil", "Texas oil", "barrels"], ["TX|gas", "Texas gas", "thousand cubic feet"], ["LA|oil", "Louisiana oil", "barrels"]] as const;
export function Exempt({ start }: { start: Month }) {
  const [key, setKey] = useState<string>("TX|oil"), [vol, setVol] = useState(1000), [price, setPrice] = useState(start[1]), [state, product] = key.split("|"), set = SETS.find((s) => s[0] === key)!, P = R.states[state].products[product], opts = P.options.filter((o) => PLAIN[o.id]);
  const box = useRef<HTMLDivElement>(null), run = useRun(box, opts.length, 8400), at = Math.min(run.at, opts.length), x = { state, product, volume: vol, price }, full = compute(R, x).baseTotal, tax = opts.map((o) => compute(R, { ...x, option: { id: o.id } }).withTotal), rate = (v: number) => (vol * price > 0 ? `${parseFloat(((100 * v) / (vol * price)).toFixed(2))}%` : "");
  const pick = (v: string) => { setKey(v); setPrice(v === "TX|gas" ? 3 : start[1]); setVol(v === "TX|gas" ? 10000 : 1000); run.restart(); }, num = "h-11 w-[116px] border border-rule bg-transparent px-3 text-right font-mono text-base tabular-nums";
  const row = (k: number, name: string, sub: string, v: number) => { const on = k <= at, hot = k === at; return (
    <li key={name} className="grid grid-cols-[minmax(0,1fr)_92px] items-center gap-x-3 border-b border-rule py-2 sm:grid-cols-[320px_minmax(0,1fr)_92px_64px]"><span className="leading-tight"><span className="block text-base" style={{ fontWeight: hot ? 700 : 400 }}>{name}</span><span className="block text-xs text-muted">{sub}</span></span><span aria-hidden="true" className="relative order-last col-span-2 mt-1 block sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 22, background: "#EFE9DD" }}><span className="absolute inset-y-0 left-0 block" style={{ width: `${full > 0 && on ? (100 * v) / full : 100}%`, background: hot ? "var(--color-accent)" : on ? "var(--color-ink)" : "#EFE9DD", transition: "width 500ms ease" }} /></span><span className="text-right font-mono text-base tabular-nums">{on ? money(v) : ""}</span><span className="hidden text-right font-mono text-sm tabular-nums text-muted sm:block">{on ? rate(v) : ""}</span></li>); };
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={58}>{at === 0 ? <>On {vol.toLocaleString("en-US")} {set[2]} at ${price.toFixed(2)}, {R.states[state].name} takes <span className="whitespace-nowrap tabular-nums text-accent">{money(full)}</span>.</> : <>{PLAIN[opts[at - 1].id][0]}: the tax falls to {money(tax[at - 1])}, a break worth <span className="whitespace-nowrap tabular-nums text-accent">{money(full - tax[at - 1])}</span>.</>}</Say></div>
      <div className="mt-2 flex flex-wrap items-end gap-x-8 gap-y-3"><Choose label="What" value={key} onPick={pick} of={SETS.map((s) => [s[0], s[1]] as const)} />
        <label className="flex items-center gap-3 text-sm">{product === "gas" ? "Thousand cubic feet" : "Barrels"}<input type="number" min={0} max={10000000} value={vol} onChange={(e) => setVol(Math.max(0, Math.min(1e7, Number(e.target.value) || 0)))} className={num} /></label>
        <label className="flex items-center gap-3 text-sm">USD for each<input type="number" min={0} max={1000} step={0.01} value={price} onChange={(e) => setPrice(Math.max(0, Math.min(1000, Number(e.target.value) || 0)))} className={num} /></label></div>
      <ol className="m-0 mt-4 list-none border-t border-ink p-0">{row(0, "No break at all", state === "LA" ? "a well finished before July 2025" : "the rate in the law", full)}{opts.map((o, k) => row(k + 1, PLAIN[o.id][0], PLAIN[o.id][1], tax[k]))}</ol>
      <Slide run={run} now={at === 0 ? "No break" : PLAIN[opts[at - 1].id][0]}>{at === 0 ? "No break" : `Break ${at} of ${opts.length}`}</Slide>
      <Note>The oil price starts at WTI&apos;s mean for {monthOf(start[0])}; the gas price is a round figure for you to change. Each break has a form, a certificate and an end date. Texas&apos;s breaks for low-producing wells are left out: they pay only when the certified price of oil is $30 or less, in 2005 dollars, or of gas $3.50 or less. An estimate, not tax advice. Rules read on 30 September 2026. Sources: Texas Comptroller, Louisiana Legislature and Department of Revenue.</Note>
    </div>
  );
}
