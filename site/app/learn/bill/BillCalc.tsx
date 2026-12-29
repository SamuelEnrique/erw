"use client";
// Session 43: the bill explainer's calculator. The rates are data/bill_rules.json (each cites its tariff page); the
// arithmetic is lib/bill.ts. The wholesale reference arrives from the server (cost_of_power_monthly).
// Session 52: five bills: PG&E (E-TOU-C), SCE (TOU-D-4-9PM), SDG&E (TOU-DR1), Oncor and CenterPoint.
// Session 7533 (chain 304): `first`, the bill the calculator opens on (the page passes none: PG&E, as before), so a script
// can draw each of the five without a click (site/scripts/bill-figures.mjs, replication/bill/). And the SCE summer line
// under the super off-peak share: SCE's summer has no super off-peak hours, so the share is billed in winter only.
import { Fragment, useMemo, useState } from "react";
import {
  BILL_KEYS, billCA, billTDSP, billTOU, billTX, clampShares, defaultsCA, defaultsTDSP, defaultsTOU, defaultsTX, kwhs, POWER_GROUPS, powerCharge, touAllowanceKwh, type BillKey, type CAInput, type Line, type TOUInput, type TXInput,
} from "@/lib/bill";

const usd = (v: number) => `${v < 0 ? "-" : ""}$${Math.abs(v).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
const field = "w-full border border-rule bg-panel px-2 py-1 text-sm";
const pct = (v: string) => Math.min(100, Math.max(0, Number(v))) / 100;

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export function BillCalc({ rules, wholesale, first = "CA" }: { rules: any; wholesale: Record<string, { price: number; month: string; partial: boolean } | null>; first?: BillKey }) {
  const [key, setKey] = useState<BillKey>(first);
  const [ca, setCa] = useState<CAInput>(defaultsCA(rules));
  const [tou, setTou] = useState<Record<"SCE" | "SDGE", TOUInput>>({ SCE: defaultsTOU(rules, "SCE"), SDGE: defaultsTOU(rules, "SDGE") });
  const [tx, setTx] = useState<Record<"TX" | "TXC", TXInput>>({ TX: defaultsTX(rules), TXC: defaultsTDSP(rules, "TXC") });
  const bill = useMemo(() => (key === "CA" ? billCA(rules, ca) : key === "SCE" || key === "SDGE" ? billTOU(rules, key, tou[key]) : key === "TX" ? billTX(rules, tx.TX) : billTDSP(rules, key, tx.TXC)),
    [rules, key, ca, tou, tx]);
  const b = rules.bills[key];
  const w = wholesale[key];
  const wholesaleUsd = w ? (bill.kwh * w.price) / 1000 : null;
  const src = (id: string) => rules.sources[id];
  // chain 1010 (BIL-09): where the sheet is on the linked page, when the link is a page and not the sheet's own file
  const where = (id: string) => (src(id)?.where ? `; ${src(id).where}` : "");
  const groups: Record<string, Line[]> = {};
  for (const l of bill.lines) (groups[l.group ?? "Other"] ??= []).push(l);
  const share = wholesaleUsd !== null && bill.total > 0 ? Math.max(0, Math.min(1, wholesaleUsd / bill.total)) : null;
  // chain 1010 (BIL-07): the bill's own lines for power (a Texas retailer's energy charge, PG&E's and SCE's generation
  // lines), so "Everything else" is given in two parts: the charge for power above the wholesale price, and the rest
  const power = powerCharge(bill);
  const powerGroups = [...new Set(bill.lines.filter((l) => POWER_GROUPS.includes(l.group ?? "")).map((l) => l.group))].join(" and ");
  const aboveShare = share !== null && power !== null && wholesaleUsd !== null && bill.total > 0 ? Math.max(0, Math.min(1 - share, (power - wholesaleUsd) / bill.total)) : null;
  const kwh = key === "CA" ? ca.kwh : key === "SCE" || key === "SDGE" ? tou[key].kwh : tx[key].kwh;
  const setKwh = (v: number) => {
    if (key === "CA") setCa({ ...ca, kwh: v });
    else if (key === "SCE" || key === "SDGE") setTou({ ...tou, [key]: { ...tou[key], kwh: v } });
    else setTx({ ...tx, [key]: { ...tx[key], kwh: v } });
  };
  // session 261: one press puts the chosen bill's inputs back to its defaults (docs/brand.md, section 7); the other
  // four bills keep what the reader typed
  const reset = () => {
    if (key === "CA") setCa(defaultsCA(rules));
    else if (key === "SCE" || key === "SDGE") { setTou({ ...tou, [key]: defaultsTOU(rules, key) }); setHeld(null); }
    else setTx({ ...tx, [key]: key === "TX" ? defaultsTX(rules) : defaultsTDSP(rules, key) });
  };
  const t = key === "SCE" || key === "SDGE" ? tou[key] : null;
  const setT = (x: Partial<TOUInput>) => { if (key === "SCE" || key === "SDGE") setTou({ ...tou, [key]: { ...tou[key], ...x } }); };
  // session 288 (ruling 10b): the two shares are clamped at 100 together; the line under them says when a share was held
  const [held, setHeld] = useState<string | null>(null);
  const setShare = (typed: "peakShare" | "superShare", v: number) => {
    if (key !== "SCE" && key !== "SDGE") return;
    const next = clampShares(tou[key], typed, v);
    setHeld(next[typed] < v ? `Held at ${Math.round(next[typed] * 1000) / 10} percent: the two shares together can be at most 100 percent.` : null);
    setTou({ ...tou, [key]: next });
  };

  return (
    <div>
      <div className="mb-3 flex flex-wrap gap-2 text-sm">
        {BILL_KEYS.map((s) => (
          <button key={s} onClick={() => setKey(s)} className={`border px-3 py-1 ${key === s ? "border-accent text-accent" : "border-rule"}`}>{rules.bills[s].name}</button>
        ))}
      </div>
      <p className="mb-3 max-w-3xl text-xs text-muted">{b.note}</p>
      <div className="grid gap-6 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.6fr)]">
        <div className="space-y-3 text-sm">
          <label className="flex flex-col">Electricity used this month, kWh (default 600, an assumption)
            <input type="number" min={0} step={10} value={kwh} onChange={(e) => setKwh(Math.max(0, Number(e.target.value)))} className={field} />
          </label>
          {key === "CA" ? (
            <>
              <label className="flex flex-col">Share of use from 4 to 9 p.m., percent (default 20, the tariff&apos;s own example)
                <input type="number" min={0} max={100} step={5} value={Math.round(ca.peakShare * 100)} onChange={(e) => setCa({ ...ca, peakShare: pct(e.target.value) })} className={field} />
              </label>
              <label className="flex flex-col">Season
                <select value={ca.season} onChange={(e) => setCa({ ...ca, season: e.target.value as "summer" | "winter" })} className={field}>
                  {Object.entries(rules.bills.CA.seasons).map(([k, s]) => <option key={k} value={k}>{(s as { label: string }).label}</option>)}
                </select>
              </label>
              <label className="flex flex-col">Baseline territory (default T, San Francisco)
                <select value={ca.territory} onChange={(e) => setCa({ ...ca, territory: e.target.value })} className={field}>
                  {Object.entries(rules.bills.CA.baseline_quantities.code_B).map(([k, q]) => <option key={k} value={k}>Territory {k}: {(q as number[])[0]} kWh a day in summer, {(q as number[])[1]} in winter</option>)}
                </select>
              </label>
              <label className="flex flex-col">Income tier (default 3: no CARE or FERA discount)
                <select value={ca.tier} onChange={(e) => setCa({ ...ca, tier: e.target.value })} className={field}>
                  {Object.entries(rules.bills.CA.base_services.tiers).map(([k, r]) => <option key={k} value={k}>Tier {k}: ${String(r)} a day</option>)}
                </select>
              </label>
              <label className="block"><input type="checkbox" checked={ca.climateCredit} onChange={(e) => setCa({ ...ca, climateCredit: e.target.checked })} /> This bill carries the California Climate Credit (August or September)</label>
            </>
          ) : t ? (
            <>
              <label className="flex flex-col">Share of use from 4 to 9 p.m., percent ({b.defaults.labels.peak_share})
                <input type="number" min={0} max={100} step={1} value={Math.round(t.peakShare * 1000) / 10} onChange={(e) => setShare("peakShare", pct(e.target.value))} className={field} />
              </label>
              <label className="flex flex-col">Share in super off-peak hours, percent ({b.defaults.labels.super_share})
                {key === "SCE" && t.season === "summer" ? (
                  <span className="text-xs" data-sce-summer-super="1">Not billed in summer: SCE&apos;s summer has no super off-peak hours (8 a.m. to 4 p.m. is off-peak then), so this share moves nothing until the season is winter. It still counts toward the 100 percent the two shares can hold.</span>
                ) : null}
                <input type="number" min={0} max={100} step={1} value={Math.round(t.superShare * 1000) / 10} onChange={(e) => setShare("superShare", pct(e.target.value))} className={field} />
              </label>
              {held ? <p className="text-xs text-muted" role="status">{held}</p> : null}
              <label className="flex flex-col">Season
                <select value={t.season} onChange={(e) => setT({ season: e.target.value as "summer" | "winter" })} className={field}>
                  {Object.entries(b.seasons).map(([k, s]) => <option key={k} value={k}>{(s as { label: string }).label}</option>)}
                </select>
              </label>
              {key === "SCE" ? (
                <>
                  <label className="flex flex-col">Baseline region ({b.defaults.labels.region})
                    <select value={t.region} onChange={(e) => setT({ region: e.target.value })} className={field}>
                      {Object.entries(b.baseline_quantities.basic).map(([k, q]) => <option key={k} value={k}>Region {k}: {(q as number[])[0]} kWh a day in summer, {(q as number[])[1]} in winter</option>)}
                    </select>
                  </label>
                  <label className="block"><input type="checkbox" checked={!!t.climateCredit} onChange={(e) => setT({ climateCredit: e.target.checked })} /> This bill carries the California Climate Credit</label>
                </>
              ) : (
                <>
                  {/* chain 1010 (BIL-04): SDG&E's allowance by climate zone, coastal by default; the reader's own, entered, wins */}
                  <label className="flex flex-col">Climate zone, for the baseline allowance ({b.defaults.labels.region})
                    <select value={t.region ?? b.defaults.region} onChange={(e) => setT({ region: e.target.value, baselineKwh: undefined })} className={field} data-sdge-zone="1">
                      {Object.entries(b.baseline_quantities.basic).map(([k, q]) => <option key={k} value={k}>{k[0].toUpperCase() + k.slice(1)}: {(q as number[])[0]} kWh a day in summer, {(q as number[])[1]} in winter</option>)}
                    </select>
                  </label>
                  <label className="flex flex-col">Your baseline allowance for this bill, kWh (on your SDG&amp;E bill; left empty, the zone&apos;s: {kwhs(touAllowanceKwh(rules, "SDGE", { ...t, baselineKwh: undefined }))} kWh for these {t.days} days)
                    <input type="number" min={0} step={10} value={t.baselineKwh ?? ""} onChange={(e) => setT({ baselineKwh: e.target.value === "" ? undefined : Math.max(0, Number(e.target.value)) })} className={field} data-sdge-own-allowance="1" />
                  </label>
                </>
              )}
            </>
          ) : (
            <label className="flex flex-col">Your plan&apos;s energy charge, USD per kWh (default ${b.energy_default.rate}, an assumption)
              <input type="number" min={0} step={0.001} value={tx[key as "TX" | "TXC"].energyRate} onChange={(e) => setTx({ ...tx, [key]: { ...tx[key as "TX" | "TXC"], energyRate: Math.max(0, Number(e.target.value)) } })} className={field} />
              <span className="mt-1 text-xs text-muted">Default: {b.energy_default.derivation}.</span>
            </label>
          )}
          <button type="button" onClick={reset} className="border border-rule px-3 py-1">Reset this bill to its defaults</button>
        </div>

        <div className="text-sm">
          {/* session 2403: the table in its own scroll container, as every table of the site at 390 px (check-390.mjs) */}
          <div className="overflow-x-auto">
          <table className="w-full">
            <caption className="sr-only">The bill, line by line, with its total</caption>
            <tbody>
              {Object.entries(groups).map(([g, ls]) => (
                <Fragment key={g}>
                  <tr><th scope="rowgroup" colSpan={2} className="pt-2 text-left text-xs font-normal uppercase tracking-wide text-muted">{g}</th></tr>
                  {ls.map((l) => (
                    <tr key={l.id} className="border-t border-rule align-top">
                      <th scope="row" className="py-1 pr-2 text-left font-normal">
                        <details>
                          <summary className="cursor-pointer">{l.name}</summary>
                          <p className="text-xs">{l.what} <span className="text-muted">Why: {l.why}</span></p>
                          <p className="text-xs text-muted">{l.detail}. Effective {l.effective}. &quot;{l.quote}&quot; (<a href={src(l.cite)?.url}>{src(l.cite)?.title}</a>{where(l.cite)})</p>
                        </details>
                      </th>
                      <td className="py-1 text-right font-mono">{usd(l.amount)}</td>
                    </tr>
                  ))}
                </Fragment>
              ))}
              <tr className="border-t-2 border-ink font-semibold"><th scope="row" className="py-1 text-left">Total</th><td className="text-right font-mono">{usd(bill.total)}</td></tr>
              <tr><th scope="row" className="text-left text-xs font-normal text-muted">Per kWh, all in</th><td className="text-right font-mono text-xs text-muted">{bill.kwh ? usd(bill.total / bill.kwh) : ""}</td></tr>
            </tbody>
          </table>
          </div>
          {/* chain 1010 (BIL-08): charges of the tariff that are not in a month's lines, each with its reason and the tariff's words */}
          {Array.isArray(b.not_monthly) && b.not_monthly.length ? (
            <div className="mt-3 text-xs text-muted" data-not-monthly="1">
              <p className="font-semibold">In the tariff, not in these monthly lines</p>
              <ul className="list-disc pl-5">
                {(b.not_monthly as { id: string; name: string; rate: number; note: string; rule: string; cite: string }[]).map((n) => (
                  <li key={n.id} data-not-monthly-line={n.id}>{n.name}, ${n.rate} per kWh: {n.note}. &quot;{n.rule}&quot; (<a href={src(n.cite)?.url}>{src(n.cite)?.title}</a>{where(n.cite)})</li>
                ))}
              </ul>
            </div>
          ) : null}
          {share !== null && wholesaleUsd !== null && w ? (
            <div className="mt-4">
              <div className="mb-1 flex h-5 w-full overflow-hidden border border-rule" role="img" aria-label={`Wholesale energy ${Math.round(share * 100)} percent of the bill${aboveShare !== null ? `, the charge for power above the wholesale price ${Math.round(aboveShare * 100)} percent` : ""}`}>
                <div style={{ width: `${share * 100}%`, background: "var(--color-accent)" }} />
                {aboveShare !== null ? <div data-bar-power-above="1" style={{ width: `${aboveShare * 100}%`, background: "var(--color-accent)", opacity: 0.4 }} /> : null}
                <div style={{ width: `${(1 - share - (aboveShare ?? 0)) * 100}%`, background: "var(--color-rule)" }} />
              </div>
              <p className="text-xs">
                <span className="text-accent">Wholesale energy {usd(wholesaleUsd)}, {Math.round(share * 100)} percent</span>: {bill.kwh} kWh at the load-weighted real-time price of {b.wholesale_label ?? (b.iso === "ercot" ? "ERCOT's hub average" : "the ISO's zone")}, ${w.price.toFixed(2)} per MWh in {w.month}{w.partial ? " (a partial month, the latest held)" : ""}. <span className="text-muted">Everything else, {usd(bill.total - wholesaleUsd)}: {power !== null ? <span data-bill-split="1">the charge for power above the wholesale price, <span data-bill-power-above="1">{usd(power - wholesaleUsd)}</span> (what the power costs the utility or the retailer above the wholesale price: its contracts and hedges, the grid&apos;s reserves, the energy lost on the wires, its margin; here the lines under &quot;{powerGroups}&quot; above, {usd(power)}, less the wholesale energy), and the rest, <span data-bill-rest="1">{usd(bill.total - power)}</span>: </span> : null}the wires and poles that carry power to the home, the high-voltage grid, fixed charges, state programs and credits.{power === null ? <span data-bill-no-split="1"> This tariff gives one total rate for delivery and power together, so the charge for power above the wholesale price cannot be set apart on this bill.</span> : null}</span>
              </p>
            </div>
          ) : null}
        </div>
      </div>
    </div>
  );
}
