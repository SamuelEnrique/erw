"use client";
// Chain 800, session 14100 (Samuel's part F): the after-tax model of the scenario in view, to an operator's and a
// lender's depth, in the internal view only (page.tsx draws it when `internal` is true). Every figure is computed in
// the browser by lib/battery/aftertax.ts from the scenario's own assumptions and revenue; nothing is sent, and the
// choices here stay on the reader's device (chain 840, row BW10: but for the three that start empty, kept in the address). The method and its sources:
// docs/methods/battery_after_tax.md. A parameter no source fixes for every project (the state rate, the price a buyer
// pays for a credit, a lender's coverage target, the year construction began) starts empty, and the panel computes
// nothing until it is given.
import { useEffect, useMemo, useState, type ReactNode } from "react";
import { useScenarios } from "@/components/decisions/ScenarioBlock";
import { PCT_DEFAULT, irrWhy, irrWords, resultOf, type Assumptions } from "@/lib/battery/finance";
import { ADDERS, BONUS_FULL, FEDERAL_RATE, RECOVERY, afterTax, check, creditRate, grid, type Recovery, type TaxInputs } from "@/lib/battery/aftertax";
import { useBattery } from "./Scenarios";

// chain 820, session 15005 (the laptop's row FW6): no negative zero ("-0.00" stood in the State tax column)
const num = (v: number, d = 2) => (Math.abs(v) < 0.5 * 10 ** -d ? 0 : v).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
const opt = (s: string): number | null => (s.trim() === "" || !Number.isFinite(Number(s)) ? null : Number(s));
// FW5: a select is as wide as its longest option; max-w-full keeps it inside its fieldset
const box = "max-w-full border border-muted bg-white px-2 py-1 text-sm";
// FW3: the financing inputs are bounded as the scenario's own are, and a typed value that is cut says so
type Bounded = { v: number | null; cut: string | null };
const within = (s: string, lo: number, hi: number): Bounded => {
  const v = opt(s);
  if (v === null) return { v: null, cut: null };
  if (v < lo) return { v: lo, cut: `taken as ${lo}, the least` };
  if (v > hi) return { v: hi, cut: `taken as ${hi}, the most` };
  return { v, cut: null };
};
// chain 840 (BW10): the address names of the three inputs that start empty; no scenario parameter (lib/battery/finance.ts
// isScenarioParam: v, or a or b and one letter) uses them, so the scenarios' own rewrite of the address keeps them
export const ADDRESS = { cy: "tcy", pp: "tpp", sr: "tsr" } as const;
const FIRST_48E = 2022;   // IRC 48E was enacted by Pub. L. 117-169 in 2022; an earlier year of construction is not taken

function Field({ label, children, note, cut }: { label: string; children: ReactNode; note?: string; cut?: string | null }) {
  return (
    <label className="flex flex-col gap-1 text-sm">
      <span className="font-medium">{label}</span>
      {children}
      {cut ? <span className="text-xs font-medium" data-after-tax-cut="1">{cut}</span> : null}
      {note ? <span className="text-xs text-muted">{note}</span> : null}
    </label>
  );
}

export function AfterTax({ mw }: { mw: number }) {
  const { s } = useScenarios<Assumptions>();
  const { revenue, ctx } = useBattery();
  const a = s[s.view];
  const rev = revenue(a.rte, a.cycles)?.l12 ?? null;

  const [hasCredit, setHasCredit] = useState(true);
  const [alternative, setAlternative] = useState(true);
  const [energyCommunity, setEC] = useState(false);
  const [domesticContent, setDC] = useState(false);
  const [constructionYear, setCY] = useState("");
  const [eligiblePct, setElig] = useState("100");
  const [monetize, setMonetize] = useState<"claim" | "transfer">("transfer");
  const [transferPrice, setPrice] = useState("");
  const [creditYear, setCreditYear] = useState<0 | 1>(0);
  const [owner, setOwner] = useState<"taxpayer" | "standalone">("standalone");
  const [statePct, setState] = useState("");
  const [stateBonus, setStateBonus] = useState(false);
  const [recovery, setRecovery] = useState<Recovery>(5);
  const [bonusPct, setBonus] = useState(String(BONUS_FULL));
  const [augmentation, setAug] = useState<"expense" | "capitalize">("capitalize");
  const [debt, setDebt] = useState<"share" | "dscr">("share");
  const [dscr, setDscr] = useState("");
  const [sculpt, setSculpt] = useState(true);
  const [merchantCounted, setMerchant] = useState("0");
  const [maxDebt, setMaxDebt] = useState("");

  // chain 840 (part C, chain 845's row BW10): the three inputs that start empty (the year construction began, the price
  // per dollar of credit, the state rate) are kept in the address as the scenarios are (tcy, tpp, tsr), so a reload or a
  // link sent gives the same panel; read once after the page is drawn, and written in place, every other parameter kept
  const [fromAddress, setFromAddress] = useState(false);
  useEffect(() => {
    const q = new URLSearchParams(window.location.search);
    const cy = q.get(ADDRESS.cy), pp = q.get(ADDRESS.pp), sr = q.get(ADDRESS.sr);
    if (cy !== null) setCY(cy);
    if (pp !== null) setPrice(pp);
    if (sr !== null) setState(sr);
    setFromAddress(true);
  }, []);
  useEffect(() => {
    if (!fromAddress) return;
    const cur = new URLSearchParams(window.location.search);
    const next = new URLSearchParams(cur);
    for (const [k, v] of [[ADDRESS.cy, constructionYear], [ADDRESS.pp, transferPrice], [ADDRESS.sr, statePct]] as const) {
      if (v.trim() === "") next.delete(k); else next.set(k, v.trim());
    }
    const qs = next.toString();
    if (qs !== cur.toString()) window.history.replaceState(window.history.state, "", `${window.location.pathname}${qs ? `?${qs}` : ""}${window.location.hash}`);
  }, [fromAddress, constructionYear, transferPrice, statePct]);

  const yearTyped = opt(constructionYear);
  const yearCut = yearTyped !== null && (yearTyped < FIRST_48E || yearTyped > 2100 || !Number.isInteger(yearTyped))
    ? `not taken: a whole year from ${FIRST_48E}, when IRC 48E was enacted (Pub. L. 117-169)` : null;
  const elig = within(eligiblePct, 0, 100), price = within(transferPrice, 0, 1), state = within(statePct, 0, 100);
  const bonus = within(bonusPct, 0, 100), merchant = within(merchantCounted, 0, 100), cap = within(maxDebt, 0, 100);
  const t: TaxInputs = {
    credit: hasCredit ? { alternative, energyCommunity, domesticContent, constructionYear: yearCut ? NaN : yearTyped ?? NaN, eligiblePct: elig.v ?? 100 } : null,
    monetize, transferPrice: price.v, creditYear, owner, federalPct: FEDERAL_RATE, statePct: state.v, stateBonus,
    recovery, bonusPct: bonus.v ?? 0, augmentation, debt, dscr: opt(dscr), sculpt,
    merchantCountedPct: merchant.v ?? 0, maxDebtPct: cap.v, sizeKw: mw * 1000,
  };
  const missing = check(t);
  const r = useMemo(() => (rev === null ? null : afterTax(a, rev, ctx, t)), [a, rev, ctx, JSON.stringify(t)]);  // eslint-disable-line react-hooks/exhaustive-deps
  // FW1: the page's own figures for the same scenario (lib/battery/finance.ts, resultOf), set beside the panel's
  const page = useMemo(() => (rev === null ? null : resultOf(a, rev, ctx)), [a, rev, ctx]);
  const why = r ? irrWhy(r.flows) : null;
  const p = t.transferPrice;
  // FW2: the price's high step stops at USD 1.00 (a buyer does not pay more than a dollar for a dollar of credit)
  const prices = p === null ? [] : [...new Set([p * (1 - PCT_DEFAULT / 100), p, Math.min(1, p * (1 + PCT_DEFAULT / 100))].map((v) => Math.round(v * 1e4) / 1e4))];
  const capexPcts = [-PCT_DEFAULT, 0, PCT_DEFAULT];
  const cells = useMemo(() => (rev === null || !r ? [] : grid(a, rev, ctx, t, capexPcts, prices)), [r]);  // eslint-disable-line react-hooks/exhaustive-deps
  const scale = mw * 1000;
  const money = (v: number) => `USD ${num(v)}`;

  return (
    <div className="mt-6 max-w-5xl border-t border-rule pt-4" data-after-tax={s.view}>
      <h3 className="text-base font-semibold">After tax, to an operator&apos;s depth (internal view)</h3>
      <p className="mt-1 max-w-3xl text-xs text-muted">
        Scenario {s.view.toUpperCase()} as set above (capital cost, debt rate and term, fixed O&amp;M, degradation or fade and augmentation, the contract, the life and the hurdle rate), with the
        federal tax worked in full: the investment credit of IRC 48E with its adders, its basis reduction (50(c)) and its sale (6418), depreciation by MACRS from IRC 168(b) with the bonus of 168(k),
        a state rate, losses carried at the 80 percent limit of IRC 172, the credit carried under 38(c) and 39, and debt sized on contracted cash. USD per kW unless a total is named; {mw.toLocaleString("en-US")} MW.
        Confirm the project&apos;s eligibility, its credit rate and its tax class with counsel before use.
      </p>

      <div className="mt-3 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        <fieldset className="flex min-w-0 flex-col gap-2 border border-rule p-3">
          <legend className="px-1 text-sm font-semibold">The investment credit (IRC 48E)</legend>
          <label className="text-sm"><input type="checkbox" checked={hasCredit} onChange={(e) => setHasCredit(e.target.checked)} /> Claim the credit</label>
          <label className="text-sm"><input type="checkbox" checked={alternative} onChange={(e) => setAlternative(e.target.checked)} /> The 30 percent rate (prevailing wage and apprenticeship met, or under 1 MW); else 6</label>
          <label className="text-sm"><input type="checkbox" checked={energyCommunity} onChange={(e) => setEC(e.target.checked)} /> In an energy community (+10 points, or +2 at the 6 percent rate)</label>
          <label className="text-sm"><input type="checkbox" checked={domesticContent} onChange={(e) => setDC(e.target.checked)} /> Domestic content met (+10 points, or +2)</label>
          <Field label="Year construction began" cut={yearCut} note="48E(e): full credit to 2033, 75 percent 2034, 50 percent 2035, none after">
            <input className={box} inputMode="numeric" value={constructionYear} onChange={(e) => setCY(e.target.value)} aria-label="Year construction began" />
          </Field>
          <Field label="Qualified investment, percent of capital cost" cut={elig.cut} note="the share of capex that is energy storage technology">
            <input className={box} inputMode="decimal" value={eligiblePct} onChange={(e) => setElig(e.target.value)} aria-label="Qualified investment, percent of capital cost" />
          </Field>
          <Field label="Turned into cash by">
            <select className={box} value={monetize} onChange={(e) => setMonetize(e.target.value as "claim" | "transfer")} aria-label="Turned into cash by">
              <option value="transfer">a sale under IRC 6418</option>
              <option value="claim">the owner&apos;s own tax</option>
            </select>
          </Field>
          {monetize === "transfer" ? (
            <Field label="Price per dollar of credit, USD" cut={price.cut} note="the buyer's cash, not income to the seller (6418(b)); no default">
              <input className={box} inputMode="decimal" value={transferPrice} onChange={(e) => setPrice(e.target.value)} aria-label="Price per dollar of credit" />
            </Field>
          ) : null}
          <Field label="The credit's cash arrives in">
            <select className={box} value={creditYear} onChange={(e) => setCreditYear(Number(e.target.value) as 0 | 1)} aria-label="The credit's cash arrives in">
              <option value={0}>year 0, with the equity (the page&apos;s convention)</option>
              <option value={1}>year 1</option>
            </select>
          </Field>
        </fieldset>

        <fieldset className="flex min-w-0 flex-col gap-2 border border-rule p-3">
          <legend className="px-1 text-sm font-semibold">Depreciation and the owner</legend>
          <Field label="Recovery period, years" note="5 is the page's (168(e)(3)(B)(vi)); its reach after Pub. L. 119-21 is not settled here">
            <select className={box} value={recovery} onChange={(e) => setRecovery(Number(e.target.value) as Recovery)} aria-label="Recovery period">
              {RECOVERY.map((y) => <option key={y} value={y}>{y}</option>)}
            </select>
          </Field>
          <Field label="Bonus depreciation, percent" cut={bonus.cut} note="168(k)(1)(A): 100 for property acquired after 19 January 2025; 0 is the election out (168(k)(7))">
            <input className={box} inputMode="decimal" value={bonusPct} onChange={(e) => setBonus(e.target.value)} aria-label="Bonus depreciation, percent" />
          </Field>
          <Field label="Augmentation for tax">
            <select className={box} value={augmentation} onChange={(e) => setAug(e.target.value as "expense" | "capitalize")} aria-label="Augmentation for tax">
              <option value="capitalize">capitalized and depreciated from the next year</option>
              <option value="expense">deducted when paid (the page&apos;s convention)</option>
            </select>
          </Field>
          <Field label="The owner">
            <select className={box} value={owner} onChange={(e) => setOwner(e.target.value as "taxpayer" | "standalone")} aria-label="The owner">
              <option value="standalone">a standalone project: losses and credits carried forward</option>
              <option value="taxpayer">a tax-paying owner: losses and credits used as they arise</option>
            </select>
          </Field>
          <Field label="State income tax rate, percent" cut={state.cut} note="the state's own; no default (0 for none). Federal: 21 (IRC 11(b))">
            <input className={box} inputMode="decimal" value={statePct} onChange={(e) => setState(e.target.value)} aria-label="State income tax rate, percent" />
          </Field>
          <label className="text-sm"><input type="checkbox" checked={stateBonus} onChange={(e) => setStateBonus(e.target.checked)} /> The state follows the federal bonus</label>
        </fieldset>

        <fieldset className="flex min-w-0 flex-col gap-2 border border-rule p-3">
          <legend className="px-1 text-sm font-semibold">The debt</legend>
          <Field label="Sized by">
            <select className={box} value={debt} onChange={(e) => setDebt(e.target.value as "share" | "dscr")} aria-label="Debt sized by">
              <option value="share">the scenario&apos;s debt share ({num(a.share, 0)} percent)</option>
              <option value="dscr">a coverage target on contracted cash</option>
            </select>
          </Field>
          {debt === "dscr" ? (
            <>
              <Field label="Coverage target, times" note="the lender's; no default">
                <input className={box} inputMode="decimal" value={dscr} onChange={(e) => setDscr(e.target.value)} aria-label="Coverage target" />
              </Field>
              <label className="text-sm"><input type="checkbox" checked={sculpt} onChange={(e) => setSculpt(e.target.checked)} /> Sculpted (else level payments)</label>
              <Field label="Merchant revenue counted, percent" cut={merchant.cut} note="0: the contract alone, less fixed O&M and augmentation">
                <input className={box} inputMode="decimal" value={merchantCounted} onChange={(e) => setMerchant(e.target.value)} aria-label="Merchant revenue counted, percent" />
              </Field>
              <Field label="Cap, percent of capital cost" cut={cap.cut} note="empty for none">
                <input className={box} inputMode="decimal" value={maxDebt} onChange={(e) => setMaxDebt(e.target.value)} aria-label="Debt cap, percent of capital cost" />
              </Field>
            </>
          ) : null}
          <p className="text-xs text-muted">Rate {num(a.rate)} percent over {Math.min(a.term, a.life)} years, the scenario&apos;s; interest is deducted each year.</p>
        </fieldset>
      </div>

      {rev === null ? <p className="mt-3 text-sm">No revenue is held for this scenario&apos;s efficiency and cycles.</p>
        : missing.length ? <p className="mt-3 text-sm" data-after-tax-missing="1">To compute: {missing.join("; ")}.</p>
        : r ? (
          <>
            <dl className="mt-4 grid max-w-4xl grid-cols-2 gap-x-6 gap-y-1 text-sm sm:grid-cols-4">
              <div><dt className="text-muted">Credit rate</dt><dd>{t.credit ? `${num(creditRate(t.credit))} percent` : "none"}</dd></div>
              <div><dt className="text-muted">Credit</dt><dd>{money(r.credit)}</dd></div>
              <div><dt className="text-muted">Credit&apos;s cash</dt><dd>{money(r.creditCash)}</dd></div>
              <div><dt className="text-muted">Depreciable basis</dt><dd>{money(r.basis)}</dd></div>
              <div><dt className="text-muted">Debt</dt><dd>{money(r.debt)}</dd></div>
              <div><dt className="text-muted">Equity paid in</dt><dd>{money(r.equityIn)}</dd></div>
              <div><dt className="text-muted">NPV at {num(a.hurdle)} percent</dt><dd data-after-tax-npv={r.npv}>{money(r.npv)}; USD {num((r.npv * scale) / 1e6)} million</dd></div>
              <div><dt className="text-muted">IRR to equity</dt><dd data-after-tax-irr={why?.kind}>{r.irr === null || why?.kind === "noequity" ? "none" : `${num(r.irr, 1)} percent`}</dd></div>
              <div><dt className="text-muted">Payback year</dt><dd>{r.payback === null ? "none in the life" : r.payback}</dd></div>
              <div><dt className="text-muted">Coverage, lowest and mean</dt><dd>{r.minDscr === null ? "no debt" : `${num(r.minDscr)}; ${num(r.avgDscr!)}`}</dd></div>
              <div><dt className="text-muted">Loss unused at the end</dt><dd>{money(r.nolLeft)}</dd></div>
              <div><dt className="text-muted">Credit unused; expired</dt><dd>{money(r.creditLeft)}; {money(r.creditExpired)}</dd></div>
            </dl>
            {why && why.kind !== "one" ? <p className="mt-1 max-w-3xl text-xs text-muted" data-after-tax-irr-words="1">IRR: {irrWords(why, (v) => num(v, 1))}.</p> : null}
            {/* FW1: the scenario's figures above and this panel's differ by their conventions; said, with the settings that join them */}
            {page ? (
              <p className="mt-2 max-w-3xl text-sm" data-after-tax-beside="1">
                Scenario {s.view.toUpperCase()} above, by the page&apos;s own conventions: NPV {money(page.npv)}; USD {num((page.npv * scale) / 1e6)} million,
                IRR {page.irr === null || page.irrWhy.kind === "noequity" ? "none" : `${num(page.irr, 1)} percent`}.
                The page takes the scenario&apos;s own investment tax credit (none unless set above), five-year MACRS with no bonus allowance and no state tax;
                this panel starts from a standalone project with the 100 percent bonus. At the page&apos;s defaults (no credit set above), with &quot;Claim the
                credit&quot; off, &quot;a tax-paying owner&quot;, bonus depreciation 0 and a state rate of 0, the panel gives the page&apos;s figures to the cent
                (read on the build of 10 December 2026). No setting here changes the page above.
              </p>
            ) : null}

            <details className="mt-4" open>
              <summary className="cursor-pointer py-1 text-sm font-medium">Each year, USD per kW</summary>
              <div className="overflow-x-auto">
                <table className="mt-2 min-w-full text-right text-xs" data-after-tax-years="1">
                  <thead>
                    <tr className="border-b border-rule">
                      {["Year", "Income", "Fixed O&M", "Augmentation", "Debt service", "Interest", "Coverage", "Federal depreciation", "State depreciation", "State tax", "Federal taxable", "Loss used", "Loss carried", "Regular tax", "Credit used", "Credit carried", "Federal tax", "Credit's cash", "To equity"].map((h) => <th key={h} className="px-1 py-1 font-medium">{h}</th>)}
                    </tr>
                  </thead>
                  <tbody className="font-mono">
                    <tr className="border-b border-rule"><td className="px-1">0</td><td colSpan={16} /><td className="px-1">{t.creditYear === 0 ? num(r.creditCash) : ""}</td><td className="px-1">{num(r.flows[0])}</td></tr>
                    {r.years.map((y) => (
                      <tr key={y.t} className="border-b border-rule">
                        <td className="px-1">{y.t}</td><td className="px-1">{num(y.income)}</td><td className="px-1">{num(y.fom)}</td><td className="px-1">{num(y.augmentation)}</td>
                        <td className="px-1">{num(y.debtService)}</td><td className="px-1">{num(y.interest)}</td><td className="px-1">{y.dscr === null ? "" : num(y.dscr)}</td>
                        <td className="px-1">{num(y.fedDepreciation)}</td><td className="px-1">{num(y.stateDepreciation)}</td><td className="px-1">{num(y.stateTax)}</td>
                        <td className="px-1">{num(y.fedTaxable)}</td><td className="px-1">{num(y.fedNolUsed)}</td><td className="px-1">{num(y.fedNolLeft)}</td><td className="px-1">{num(y.regularTax)}</td>
                        <td className="px-1">{num(y.creditUsed)}</td><td className="px-1">{num(y.creditLeft)}</td><td className="px-1">{num(y.fedTax)}</td><td className="px-1">{num(y.creditCash)}</td><td className="px-1">{num(y.equity)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </details>

            {cells.length ? (
              <details className="mt-4" open>
                <summary className="cursor-pointer py-1 text-sm font-medium">NPV and IRR by capital cost, adders{t.monetize === "transfer" ? " and the credit's price" : ""}</summary>
                {(t.monetize === "transfer" ? prices : [null]).map((pr) => (
                  <div key={String(pr)} className="mt-2 overflow-x-auto">
                    {pr !== null ? <p className="text-xs text-muted">Credit sold at USD {num(pr, 4)} per dollar</p> : null}
                    <table className="mt-1 text-right text-xs" data-after-tax-grid={pr ?? "claim"}>
                      <thead>
                        <tr className="border-b border-rule"><th className="px-2 py-1 text-left font-medium">Capital cost</th>
                          {ADDERS.map(([ec, dc]) => <th key={`${ec}${dc}`} className="px-2 py-1 font-medium">{ec && dc ? "both adders" : ec ? "energy community" : dc ? "domestic content" : "no adder"}</th>)}</tr>
                      </thead>
                      <tbody className="font-mono">
                        {capexPcts.map((cp) => (
                          <tr key={cp} className="border-b border-rule">
                            <td className="px-2 text-left font-sans">USD {num(a.capex * (1 + cp / 100), 0)}{cp ? ` (${cp > 0 ? "+" : ""}${cp} percent)` : ""}</td>
                            {ADDERS.map(([ec, dc]) => {
                              const c = cells.find((x) => x.capexPct === cp && x.price === pr && x.energyCommunity === ec && x.domesticContent === dc);
                              return <td key={`${ec}${dc}`} className="px-2">{c ? `${num(c.npv)}; ${c.irr === null ? "none" : `${num(c.irr, 1)}%`}` : ""}</td>;
                            })}
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                ))}
                <p className="mt-1 text-xs text-muted">Each cell: NPV, USD per kW; IRR to equity. Capital cost and the credit&apos;s price moved by {PCT_DEFAULT} percent, the page&apos;s own step; the price&apos;s high step stops at USD 1.00 per dollar.</p>
              </details>
            ) : null}
          </>
        ) : null}
    </div>
  );
}
