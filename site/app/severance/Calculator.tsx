"use client";
// Session 40: the severance tax calculator. The rules (data/severance_rules.json) each cite the page that states them;
// the arithmetic is lib/severance.ts. An estimate for education and planning, not tax advice.
import { useMemo, useState } from "react";
import { boxPrice, type MonthPrice } from "@/lib/severance";
import { Tip } from "@/components/tool/ToolPage";
import { compute, pressureWords, wellValueWords, type Input, type Option, type Rules } from "@/lib/severance";
import collections from "@/data/severance_collections.json";
import gasData from "@/data/forecast/gas.json";

// the base rate on all of Texas's oil beside what Texas collected, said in a hover (decided by chain 795 on 29 November
// 2026), with the Texas Comptroller's figures (data/severance_collections.json, from the replication's cross-check)
const whole = (v: number) => `$${v.toLocaleString("en-US", { maximumFractionDigits: 0 })}`;
const above = (ours: number, theirs: number) => ((ours / theirs - 1) * 100).toFixed(1);
const DEFAULT_PRICE = collections.texas_oil.filter((r) => r.price.startsWith("WTI"));
const FIRST_PURCHASE = collections.texas_oil.filter((r) => !r.price.startsWith("WTI"));
// chain 1010, TAX-03 (29 December 2026): the same cross-check's two gas rows. It priced one Mcf as one MMBtu; the tool
// prices one Mcf as gas.json's btu_per_cf over 1,000 MMBtu since 29 November 2026, so ours is multiplied by that here
const MMBTU_PER_MCF = gasData.btu_per_cf / 1000;
const GAS = collections.texas_gas.map((r) => ({ ...r, ours_usd: r.ours_usd * MMBTU_PER_MCF }));

const usd = (v: number) => `$${v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
const pct = (r: number) => `${(r * 100).toLocaleString("en-US", { maximumFractionDigits: 4 })}%`;
const field = "w-full border border-rule bg-panel px-2 py-1 text-sm";

export function Calculator({ rules, prices, means, hub }: { rules: Rules; prices: { oil: number | null; gas: number | null; label: { oil: string; gas: string } }; means?: { oil: Record<string, MonthPrice>; gas: Record<string, MonthPrice> }; hub?: Record<string, number> }) {
  const [state, setState] = useState("TX");
  const products = Object.keys(rules.states[state].products);
  const [product, setProduct] = useState("oil");
  const prod = rules.states[state].products[product] ?? rules.states[state].products[products[0]];
  const kind = product === "gas" ? "gas" : "oil";
  const [volume, setVolume] = useState(1000);
  // the price the reader typed; null while the box holds a price the page put there (decided by chain 795, 29 November 2026)
  const [typed, setTyped] = useState<number | "" | null>(null);
  const [variant, setVariant] = useState("la_oil_pre2025");
  const choice = 0.0024;
  // session 7502: the district chosen is kept by its label, not by its rate: three pairs of TRD's 35 districts share a
  // rate (Rio Arriba 3910 and 3920, Roosevelt 4110 and 4130, San Juan 4521 and 4530), and a list keyed by the rate
  // showed the first of a pair when a reader chose the second (docs/reviews/severance-faults-2026-11-16.md, row 3)
  const [district, setDistrict] = useState("");
  const districtRate = prod.base.find((b) => b.rate === "district")?.districts?.list.find((d) => d.label === district)?.rate;
  const adval = districtRate === undefined ? 0 : Math.round(districtRate * 1e6) / 1e4;
  const [royaltyPct, setRoyaltyPct] = useState(0);
  const [trucking, setTrucking] = useState(0);
  const [transport, setTransport] = useState(0);
  const [option, setOption] = useState<string>("");
  const [param, setParam] = useState<Record<string, number>>({});
  const [tier, setTier] = useState<Record<string, number>>({});
  // session 41: a report period for the Texas low-producing credits; the tier follows from its certified price
  const [period, setPeriod] = useState<Record<string, string>>({});
  const [credit, setCredit] = useState<string>("");

  function latest(id: string): string | undefined {
    const o = Object.values(rules.states).flatMap((st) => Object.values(st.products)).flatMap((pr) => pr.options).find((q) => q.id === id);
    return o?.certified?.prices[0]?.period;
  }
  // the report period in force: the one under a ticked low-producing credit. While no price is typed, the box holds that
  // month's own mean, as the Lease tab prices the month; with none ticked, the price the page opened on
  const certified = prod.options.find((o) => o.certified && (o.id === option || o.id === credit));
  const inForce = certified ? period[certified.id] ?? latest(certified.id) : undefined;
  const box = boxPrice(typed, inForce, means?.[kind], kind === "gas" ? prices.gas : prices.oil);
  const price = box.price;
  // session 7511 (docs/reviews/severance-read-2026-11-16.md, rows 1 and 3): a certified price is drawn to the cent
  // ("$1.20", not "$1.2"); and the list's own tip says the period is the production month, which month's mean the price
  // box opened on, and that choosing a period does not change the price: until then a reader saw August's certified
  // price beside October's hub price with no word that they were two months
  const tierPick = (o: Option) => o.certified ? (
    <div className="ml-5" data-report-period={o.id}>
      <span className="text-xs">Report period (the production month)
        <Tip id={`sev-period-${o.id}`} label="the report period and the price">
          <span className="block">The credit follows the Comptroller&apos;s certified price of the month chosen here. The latest month this page holds is {o.certified.as_of}.</span>
          <span className="block" data-period-price="1">The price box follows this list while it holds a price the page put there: the mean of the month chosen, as the Lease tab prices each month of a file, so the tax and the credit are of one month. A price you typed is never replaced (a change between oil and gas, or Reset, brings the page&apos;s price back). The page opened on: {kind === "gas" ? prices.label.gas : prices.label.oil}.</span>
          <span className="block">Source: EIA daily spot prices (eia_fuel_spot_prices); the Comptroller&apos;s certified prices.</span>
        </Tip>
      </span>
      <select value={period[o.id] ?? o.certified.prices[0].period} onChange={(e) => setPeriod({ ...period, [o.id]: e.target.value })} className={field + " text-xs"} aria-label={`Report period, ${o.name}`}>
        {o.certified.prices.map((p) => <option key={p.period} value={p.period}>Report period {p.period}: certified ${p.price.toFixed(2)} ({p.eligibility})</option>)}
      </select>
    </div>
  ) : (
    <select value={tier[o.id] ?? 0} onChange={(e) => setTier({ ...tier, [o.id]: Number(e.target.value) })} className={field + " ml-5 text-xs"} aria-label={`Credit tier, ${o.name}`}>
      {o.tiers!.map((t) => <option key={t.pct} value={t.pct}>{t.label}</option>)}
    </select>
  );
  const pick = (s: string, p: string) => {
    const ps = Object.keys(rules.states[s].products);
    const np = ps.includes(p) ? p : ps[0];
    setState(s); setProduct(np); setOption(""); setCredit("");
    if ((np === "gas") !== (kind === "gas")) setTyped(null);   // a price typed per barrel is not one per Mcf; otherwise it is kept
  };
  const x: Input = {
    state, product, volume, price: typeof price === "number" ? price : 0, variant, choice, adval, royaltyPct, trucking, transport,
    option: option ? { id: option, param: param[option], tierPct: tier[option], period: period[option] ?? latest(option) } : undefined,
    credit: credit ? { id: credit, tierPct: tier[credit] ?? 0, period: period[credit] ?? latest(credit) } : undefined,
  };
  const r = useMemo(() => {
    // session 282: an empty price is no result, not a price of 0 (the line "Enter a volume and a price." then shows)
    if (price === "") return null;
    try { return compute(rules, x); } catch { return null; }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [JSON.stringify(x)]);
  // session 282: every input back to what the page opens on
  const reset = () => {
    setState("TX"); setProduct("oil"); setVolume(1000); setTyped(null); setVariant("la_oil_pre2025");
    setDistrict(""); setRoyaltyPct(0); setTrucking(0); setTransport(0); setOption(""); setParam({}); setTier({}); setPeriod({}); setCredit("");
  };
  const src = (id: string) => rules.sources[id];
  const Cite = ({ id }: { id: string }) => <a href={src(id)?.url} className="text-xs">{src(id)?.publisher === "Louisiana State Legislature" ? "La. R.S. 47:633" : src(id)?.title}</a>;
  const rateOpts = prod.options.filter((o) => o.group === "rate");
  const credits = prod.options.filter((o) => o.group === "credit");
  const st = rules.states[state];
  const nm = state === "NM", la = state === "LA";

  return (
    <div className="grid gap-6 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.2fr)]">
      <div className="space-y-3 text-sm">
        <p className="text-xs"><button type="button" onClick={reset} className="underline">Reset to the defaults</button><span className="text-muted">: Texas, oil, a monthly volume of 1,000 at the latest price shown, no deductions.</span></p>
        <div className="grid grid-cols-2 gap-3">
          <label className="flex flex-col">State
            <select value={state} onChange={(e) => pick(e.target.value, product)} className={field}>
              {Object.entries(rules.states).map(([k, s]) => <option key={k} value={k}>{s.name}</option>)}
            </select>
          </label>
          <label className="flex flex-col">Product
            <select value={product} onChange={(e) => pick(state, e.target.value)} className={field}>
              {Object.keys(st.products).map((p) => <option key={p} value={p}>{p}</option>)}
            </select>
          </label>
          {/* session 7511 (the read's row 9): the label and its tip sit beside each other, the tip outside the label so the
              box keeps its one name; the tip says the tax follows the volume in proportion, so an owner's share of a
              month can be typed. Who bears the tax is no rule this page has read, and the tip says so */}
          <div className="flex flex-col" data-volume-share="1">
            <span><label htmlFor="sev-volume">Monthly volume, {prod.unit}</label>
              <Tip id="sev-volume-share" label="the volume and a share of it">
                <span className="block">Every tax and fee here is in proportion to the volume: the whole well&apos;s or lease&apos;s month gives the whole tax, and one owner&apos;s share of the volume (a one-eighth royalty: the month&apos;s volume divided by 8) gives the tax on that share.</span>
                {/* chain 1010, TAX-08 and TAX-18 (29 December 2026, the owner's sentences). The line here read "Who bears the
                    tax, the operator or each owner, is not a rule this page has read."; that still holds for New Mexico */}
                <span className="block" data-exempt-royalties="1">Take the royalties of the United States, Texas and its counties, schools and universities off the volume first. In Louisiana, the United States&apos; only.</span>
                <span className="block" data-who-pays="1">Every owner bears the tax on his share, royalty owners included; the purchaser or operator withholds it (Tax Code Secs. 201.205 and 202.156; La. R.S. 47:632 and 47:636). A lease may say otherwise.</span>
                <span className="block">Who bears the tax in New Mexico, the operator or each owner, is not a rule this page has read.</span>
              </Tip>
            </span>
            <input id="sev-volume" type="number" min={0} value={volume} onChange={(e) => setVolume(Math.max(0, Number(e.target.value)))} className={field} />
          </div>
          <label className="flex flex-col">Price, USD per {prod.unit}
            <input type="number" min={0} step="0.01" value={price} onChange={(e) => setTyped(e.target.value === "" ? "" : Number(e.target.value))} className={field} data-price-from={box.from} />
          </label>
        </div>
        <p className="text-xs text-muted" data-price-label={box.from}>{box.from === "period" ? `The report period's price (an assumption, edit it): ${means![kind][inForce!].label}` : `Default price (an assumption, edit it): ${kind === "gas" ? prices.label.gas : prices.label.oil}`}. A hub price is not the value at the well, which is what the states tax.</p>
        {/* chain 1010, Part 2 (29 December 2026): three sentences beside the price and the volume, each drawn for the
            state and product it is about. TAX-02: the Comptroller's statewide averages are the rules file's, with the
            link; the hub figures are this page's own, worked out when it is drawn. TAX-20: the factor is worked out
            from the two pressure bases. TAX-19: New Mexico has no condensate product */}
        {kind === "gas" && st.well_values ? (
          <p className="text-xs" data-well-values={state}>{st.name} taxes gas at its value at the well. {wellValueWords(st.well_values, hub).join(" ")} Find your county at <a href={src(st.well_values.cite)?.url}>the Comptroller&apos;s page</a>.</p>
        ) : null}
        {prod.pressure_base ? (
          <p className="text-xs" data-pressure-base={state}>{pressureWords(st.name, prod.pressure_base)} <Cite id={prod.pressure_base.cite} /></p>
        ) : null}
        {nm ? (
          <p className="text-xs" data-nm-condensate="1">In New Mexico condensate is taxed as oil: put it in the oil column. Here, choose oil.</p>
        ) : null}
        {/* chain 1010, TAX-01: the completion list is drawn for any product that has variants (Louisiana oil, and its
            condensate since the Department of Revenue's return gives both one pair of rates), with the product's own
            sentence under it when the rules file holds one */}
        {prod.variants?.length ? (
          <label className="flex flex-col">Well completion
            <select value={variant} onChange={(e) => setVariant(e.target.value)} className={field}>
              {prod.variants.map((v) => <option key={v.id} value={v.id}>{v.label} ({pct(v.rate)})</option>)}
            </select>
          </label>
        ) : null}
        {prod.variants?.length && prod.variant_note ? (
          <p className="text-xs" data-variant-note={product}>{prod.variant_note}{prod.variant_note_cite && src(prod.variant_note_cite) ? <> <a href={src(prod.variant_note_cite).url}>The return&apos;s instructions</a>.</> : null}</p>
        ) : null}
        {la && st.value_deduction?.products.includes(product) ? (
          <label className="flex flex-col">{st.value_deduction.label}
            <input type="number" min={0} step="0.01" value={transport} onChange={(e) => setTransport(Math.max(0, Number(e.target.value)))} className={field} />
          </label>
        ) : null}
        {nm ? (
          <div className="grid grid-cols-2 gap-3">
            <label className="flex flex-col">Royalties to the US, NM or a tribe, % of value
              <input type="number" min={0} max={100} step="0.1" value={royaltyPct} onChange={(e) => setRoyaltyPct(Math.min(100, Math.max(0, Number(e.target.value))))} className={field} />
            </label>
            <label className="flex flex-col">Trucking, USD per {prod.unit}
              <input type="number" min={0} step="0.01" value={trucking} onChange={(e) => setTrucking(Math.max(0, Number(e.target.value)))} className={field} />
            </label>
            <label className="col-span-2 flex flex-col">Ad valorem production: your unit&apos;s county, district and suffix (TRD&apos;s 2026 table)
              <select value={district} onChange={(e) => setDistrict(e.target.value)} className={field} data-nm-district={district || "none"}>
                <option value="">Not chosen: ad valorem left out</option>
                {prod.base.find((b) => b.rate === "district")?.districts?.list.map((d) => <option key={d.label} value={d.label}>{d.label}: {(d.rate * 100).toFixed(4)}%</option>)}
              </select>
            </label>
          </div>
        ) : null}
        <fieldset className="border border-rule p-2">
          <legend className="px-1 text-xs text-muted">Reduced rate or exemption (one per well and month)</legend>
          <label className="block"><input type="radio" name="opt" checked={option === ""} onChange={() => setOption("")} /> None: the base rate</label>
          {rateOpts.length === 0 ? <p className="text-xs text-muted">None listed for {st.name} {product} on the pages read (see the method).</p> : null}
          {rateOpts.map((o) => (
            <div key={o.id} className="mt-1">
              <label className="block"><input type="radio" name="opt" checked={option === o.id} onChange={() => setOption(o.id)} /> {o.name}</label>
              {option === o.id && (o.kind === "rate_param" || o.kind === "hcg_ratio") ? (
                <label className="ml-5 flex flex-col text-xs">{o.param!.label}
                  <input type="number" min={o.param!.min} max={o.param!.max} step="0.1" value={param[o.id] ?? o.param!.default} onChange={(e) => setParam({ ...param, [o.id]: Math.min(o.param!.max, Math.max(o.param!.min, Number(e.target.value))) })} className={field} />
                </label>
              ) : null}
              {option === o.id && o.kind === "credit_tier" ? tierPick(o) : null}
            </div>
          ))}
        </fieldset>
        {credits.map((o) => (
          <div key={o.id}>
            <label className="block"><input type="checkbox" checked={credit === o.id} onChange={(e) => setCredit(e.target.checked ? o.id : "")} /> {o.name}</label>
            {credit === o.id ? tierPick(o) : null}
          </div>
        ))}
      </div>

      <div className="text-sm">
        {!r ? <p className="text-muted">Enter a volume and a price.</p> : (
          <>
            <table className="w-full">
              <tbody>
                <tr><td className="py-1">Gross value</td><td className="text-right font-mono">{usd(r.gross)}</td><td /></tr>
                {r.taxable !== r.gross ? <tr><td className="py-1">Taxable value, after the deductions the rule states</td><td className="text-right font-mono">{usd(r.taxable)}</td><td className="pl-2">{st.value_deduction ? <Cite id={st.value_deduction.cite} /> : null}</td></tr> : null}
                {r.base.map((l) => {
                  // session 7511 (the read's rows 5 and 6): the district's rate is TRD's rate table's, so the line cites the
                  // table (as the Lease tab does), not TRD's general page; and with no district chosen the line says the
                  // tax is left out and how far the districts run, where it read "0%" and "$0.00" as if none were owed
                  const dist = prod.base.find((b) => b.id === l.id && b.rate === "district")?.districts;
                  const out = dist && districtRate === undefined;
                  const rs = dist ? dist.list.map((d) => d.rate) : [];
                  return (
                    <tr key={l.id} className="border-t border-rule" data-base-line={l.id} data-left-out={out ? "1" : undefined}>
                      <td className="py-1">{l.name}, {out ? `no district chosen: left out of the total (${(Math.min(...rs) * 100).toFixed(4)}% to ${(Math.max(...rs) * 100).toFixed(4)}% by district)` : l.basis === "per_unit" ? `$${l.rate} per ${prod.unit}` : pct(l.rate)}</td>
                      <td className="text-right font-mono">{out ? "left out" : usd(l.tax)}</td><td className="pl-2"><Cite id={dist ? dist.cite : l.cite} /></td>
                    </tr>
                  );
                })}
                <tr className="border-t border-ink font-semibold"><td className="py-1">Tax at the base rate
                  <Tip id="sev-base-collections" label="the tax at the base rate and what a state collects">
                    <span className="block">The base rate on a hub price is not what a state collects. It was measured for Texas oil: on all of Texas&apos;s oil, 4.6 percent of EIA&apos;s production at this tool&apos;s default price (WTI Cushing monthly means) is {DEFAULT_PRICE.map((r) => `${whole(r.ours_usd)} for fiscal ${r.fiscal_year} against ${whole(r.collected_usd)} collected (${above(r.ours_usd, r.collected_usd)} percent above)`).join(", and ")}. At EIA&apos;s Texas first purchase price: {FIRST_PURCHASE.map((r) => `${above(r.ours_usd, r.collected_usd)} percent above for fiscal ${r.fiscal_year}`).join(" and ")}.</span>
                    <span className="block">Not measured here: {collections.not_measured}. No other state&apos;s collections are in these figures.</span>
                    {/* chain 1010, TAX-03: gas, on the cross-check's own rows; the oil rows above stay as they were. The
                        line above read "No other state's collections, nor gas, are in these figures." */}
                    <span className="block" data-gas-collections="1">On Texas gas: 7.5 percent of EIA&apos;s marketed production at the Henry Hub monthly mean, one Mcf priced as {MMBTU_PER_MCF} MMBtu, is {GAS.map((r) => `${above(r.ours_usd, r.collected_usd)} percent above the whole natural gas production tax collected in fiscal ${r.fiscal_year}`).join(" and ")}. Not measured: {collections.gas_not_measured}.</span>
                    <span className="block">Source: {collections.source}. For gas: {collections.gas_source}.</span>
                  </Tip>
                </td><td className="text-right font-mono">{usd(r.baseTotal)}</td><td /></tr>
                {r.applied.map((a) => (
                  <tr key={a.id}><td className="py-1 text-muted">{a.name}: {a.effect}</td><td /><td className="pl-2"><Cite id={a.cite} /></td></tr>
                ))}
                <tr className="font-semibold"><td className="py-1">Tax with the exemptions chosen</td><td className="text-right font-mono">{usd(r.withTotal)}</td><td /></tr>
                <tr className="font-semibold text-[var(--color-down)]"><td className="py-1">Savings</td><td className="text-right font-mono">{usd(r.savings)}</td><td /></tr>
                {r.fees.map((f) => (
                  <tr key={f.id} className="border-t border-rule"><td className="py-1 text-muted">{f.name} (a fee, not in the tax or the savings)</td><td className="text-right font-mono text-muted">{usd(f.amount)}</td><td className="pl-2"><Cite id={f.cite} /></td></tr>
                ))}
              </tbody>
            </table>
            {[...rateOpts, ...credits].filter((o) => o.id === option || o.id === credit).map((o) => (
              <div key={o.id} className="mt-3 border-l-2 border-accent pl-2 text-xs">
                <p><strong>{o.name}.</strong> Who qualifies: {o.who}. What it reduces: {o.what}.{o.how_long ? ` How long: ${o.how_long}.` : ""}</p>
                <p className="text-muted">&quot;{o.quote}&quot; (<Cite id={o.cite} />)</p>
                {o.code ? <p className="text-muted">{o.code.section}: &quot;{o.code.quote}&quot; (<Cite id={o.code.cite} />)</p> : null}
              </div>
            ))}
            <p className="mt-3 text-xs text-muted">{st.basis_note}</p>
          </>
        )}
      </div>
    </div>
  );
}
