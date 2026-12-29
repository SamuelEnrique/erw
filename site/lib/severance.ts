// Session 40: the severance tax calculator's arithmetic, on the rules of data/severance_rules.json (each rule cites the
// page that states it; docs/methods/severance.md). Shared by /severance (server defaults, the reader's inputs in the
// browser) and site/scripts/test-severance.mjs. No imports: Node runs this file as it is. An estimate for education and
// planning, not tax advice.

// Chain 1010, TAX-10: a rate or an exempt share that holds for a span of production months (YYYY-MM, both ends
// included). Louisiana resets its gas rate and its horizontal well shares each July 1, and changed its inactive and
// orphan rates on 1 October 2024. An open end is written 9999-12.
export type Period = { from: string; to: string; rate?: number; pct?: number };
/** The row that covers a production month; with no month (the calculator, which asks for none), the latest row. */
export function periodOf(periods: Period[] | undefined, month: string | undefined): Period | undefined {
  if (!periods?.length) return undefined;
  return month ? periods.find((p) => p.from <= month && month <= p.to) : periods[periods.length - 1];
}
const monthWords = (m: string) => `${["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][Number(m.slice(5, 7)) - 1]} ${m.slice(0, 4)}`;
/** What compute throws for a month no row of a rule covers: the lease tool then shows no dollars for the line. */
export const NOT_HELD = "not held: ";
function noRow(what: string, month: string, periods: Period[]): Error {
  const last = periods[periods.length - 1].to;
  return new Error(`${NOT_HELD}${what}: no rate for ${month} is held (the rules file holds ${monthWords(periods[0].from)} ${last.startsWith("9999") ? "on" : `to ${monthWords(last)}`})`);
}

export type Base = {
  id: string; name: string; basis: "pct_value" | "per_unit"; rate: number | "variant" | "choice" | "input" | "district";
  periods?: Period[]; periods_cite?: string;   // chain 1010, TAX-10: the rate by production month, and where its rows are read
  choices?: { label: string; rate: number }[]; input?: { label: string; default: number };
  min_per_unit?: number;                    // session 41: Texas oil, 4.6 cents a barrel when that is more (Sec. 202.052(a))
  districts?: { cite: string; note: string; list: { label: string; rate: number }[] };
  code?: { cite: string; section: string; quote: string };
  effective: string | null; cite: string; quote: string; cite2?: string; quote2?: string;
};
export type Option = {
  id: string; group: "rate" | "credit"; name: string;
  kind: "rate" | "rate_param" | "per_unit" | "exempt_pct" | "credit_tier" | "hcg_ratio";
  rate?: number | null; pct?: number; exempt_below_price?: number;
  periods?: Period[]; periods_cite?: string;   // chain 1010, TAX-10: the rate or the exempt share by production month
  param?: { label: string; min: number; max: number; default: number };
  tiers?: { label: string; pct: number }[];
  // session 41: the credit's price bounds (a price above `above` falls in that tier) and the certified prices by period
  bounds?: { above: number | null; pct: number }[];
  certified?: { cite: string; as_of: string; note: string; prices: { period: string; price: number; eligibility: string }[] };
  code?: { cite: string; section: string; quote: string };
  who: string; what: string; how_long: string | null; cite: string; quote: string; cite2?: string; quote2?: string;
};
export type Product = {
  // chain 1010, TAX-15: a fee may be held by period (Louisiana's oilfield site restoration fee, reset each July 1): the
  // row's rate is its amount per unit
  unit: string; base: Base[]; fees: { id: string; name: string; per_unit: number; effective: string | null; cite: string; quote: string; periods?: Period[] }[];
  options: Option[]; variants?: { id: string; label: string; rate: number }[];
  // chain 1010, TAX-01: a sentence the page draws under the completion list, and the source it links (Louisiana condensate)
  variant_note?: string; variant_note_cite?: string;
  // chain 1010, TAX-20: the pressure base of the state's Mcf (Louisiana gas), and another state's base to convert from
  pressure_base?: { psia: number; other_psia: number; other_where: string; cite: string; quote: string };
};
/** Chain 1010, TAX-02: a publisher's average values at the well for some months (Texas gas), typed from its pages */
export type WellValues = { cite: string; quote: string; months: { month: string; gas_well: number; casinghead: number; published: string; url: string }[] };
export type State = {
  name: string; basis_note: string; rates_as_of?: string; well_values?: WellValues;
  value_deduction?: { products: string[]; royalty?: boolean; label: string; cite: string; quote: string };
  products: Record<string, Product>;
};
export type Rules = { version: string; sources: Record<string, { publisher: string; title: string; url: string }>; states: Record<string, State> };

export type Input = {
  state: string; product: string; volume: number; price: number;
  variant?: string;                         // Louisiana oil: the well's completion date
  choice?: number;                          // New Mexico oil: the conservation rate chosen
  adval?: number;                           // New Mexico: the unit's ad valorem production rate, percent (its district's)
  royaltyPct?: number; trucking?: number;   // New Mexico: royalties (percent of value) and trucking (USD per unit)
  transport?: number;                       // Louisiana oil: trucking, barging and pipeline, USD per bbl
  month?: string;                           // chain 1010, TAX-10: the production month (YYYY-MM), for a rule held by period
  option?: { id: string; param?: number; tierPct?: number; period?: string };  // one rate-group option
  credit?: { id: string; tierPct?: number; period?: string };                   // one credit-group option (Texas oil)
};
export type Line = { id: string; name: string; rate: number; basis: string; tax: number; cite: string };
export type Result = {
  gross: number; taxable: number; perUnitValue: number;
  base: Line[]; baseTotal: number; withTotal: number; savings: number;
  applied: { id: string; name: string; effect: string; cite: string }[];
  // notHeld (chain 1010, TAX-15): the fee has no row for the production month; its amount is then 0 and is not a figure
  fees: { id: string; name: string; amount: number; cite: string; notHeld?: string }[];
};

/** The price the calculator taxes and the box shows (decided by chain 795 on 29 November 2026): a price the reader typed (the
 * empty box included) is never replaced; while none is typed, the mean of the report period's own month where a certified
 * credit is ticked and the month is held, else the price the page opened on. */
export type MonthPrice = { value: number; label: string };
export function boxPrice(typed: number | "" | null, period: string | undefined, means: Record<string, MonthPrice> | undefined, start: number | null): { price: number | ""; from: "typed" | "period" | "start" } {
  if (typed !== null) return { price: typed, from: "typed" };
  const m = period ? means?.[period] : undefined;
  return m ? { price: m.value, from: "period" } : { price: start ?? "", from: "start" };
}

function baseRate(b: Base, p: Product, x: Input): number {
  if (b.periods?.length && x.month) {
    const row = periodOf(b.periods, x.month);
    if (!row || row.rate === undefined) throw noRow(b.name, x.month, b.periods);
    return row.rate;
  }
  if (typeof b.rate === "number") return b.rate;
  if (b.rate === "variant") {
    const v = p.variants?.find((w) => w.id === x.variant) ?? p.variants?.[0];
    if (!v) throw new Error(`${b.id}: no variant`);
    return v.rate;
  }
  if (b.rate === "choice") return x.choice ?? b.choices![0].rate;
  return (x.adval ?? b.input?.default ?? 0) / 100;
}

/** The credit percent of a low-producing credit: from the certified price of a report period when one is chosen and
 * published (session 41), else the tier the reader picked. */
export function creditPct(o: Option, pick: { tierPct?: number; period?: string }): { pct: number; price?: number; period?: string } {
  const row = pick.period ? o.certified?.prices.find((p) => p.period === pick.period) : undefined;
  if (row && o.bounds) {
    const b = o.bounds.find((t) => t.above === null || row.price > t.above)!;
    return { pct: b.pct, price: row.price, period: row.period };
  }
  return { pct: pick.tierPct ?? 0 };
}

export function compute(rules: Rules, x: Input): Result {
  const st = rules.states[x.state];
  const p = st?.products[x.product];
  if (!p) throw new Error(`no rules for ${x.state} ${x.product}`);
  const gross = x.volume * x.price;
  // the deductions each state's rule states: Louisiana's transport on oil, New Mexico's royalties and trucking
  let taxable = gross;
  const vd = st.value_deduction;
  if (vd && vd.products.includes(x.product)) {
    if (vd.royalty) taxable = gross - gross * ((x.royaltyPct ?? 0) / 100) - x.volume * (x.trucking ?? 0);
    else taxable = gross - x.volume * (x.transport ?? 0);
  }
  taxable = Math.max(0, taxable);
  const perUnitValue = x.volume > 0 ? taxable / x.volume : 0;
  const base: Line[] = p.base.map((b) => {
    const rate = baseRate(b, p, x);
    let tax = b.basis === "per_unit" ? x.volume * rate : taxable * rate;
    if (b.min_per_unit !== undefined) tax = Math.max(tax, x.volume * b.min_per_unit);  // the greater of the two (Texas oil)
    return { id: b.id, name: b.name, rate, basis: b.basis, tax, cite: b.cite };
  });
  const baseTotal = base.reduce((a, l) => a + l.tax, 0);
  let withTotal = baseTotal;
  const applied: Result["applied"] = [];
  const found = x.option ? p.options.find((o) => o.id === x.option!.id && o.group === "rate") : undefined;
  if (x.option && !found) throw new Error(`${x.option.id}: not a rate option of ${x.state} ${x.product}`);
  // chain 1010, TAX-10: an option held by period takes the rate or the share of the row that covers the month
  let opt = found;
  if (found?.periods?.length && x.month) {
    const row = periodOf(found.periods, x.month);
    if (!row) throw noRow(found.name, x.month, found.periods);
    opt = { ...found, rate: row.rate ?? found.rate, pct: row.pct ?? found.pct };
  }
  if (opt) {
    const first = base[0];
    const rest = baseTotal - first.tax;
    let tax = first.tax, effect = "";
    if (opt.kind === "rate") {
      tax = taxable * (opt.rate as number);
      effect = `${((opt.rate as number) * 100).toFixed(3).replace(/\.?0+$/, "")} percent of value`;
      if (opt.exempt_below_price !== undefined && perUnitValue < opt.exempt_below_price) {
        tax = 0;
        effect += `; exempt, the value is below $${opt.exempt_below_price} per ${p.unit}`;
      }
    } else if (opt.kind === "per_unit") {
      tax = x.volume * (opt.rate as number);
      effect = `${((opt.rate as number) * 100).toFixed(4).replace(/\.?0+$/, "")} cents per ${p.unit}`;
    } else if (opt.kind === "rate_param") {
      const v = x.option!.param ?? opt.param!.default;
      const r = opt.rate == null ? v / 100 : (opt.rate as number) * (1 - v / 100);
      tax = taxable * r;
      effect = `${(r * 100).toFixed(4).replace(/\.?0+$/, "")} percent of value`;
    } else if (opt.kind === "exempt_pct") {
      tax = first.tax * (1 - (opt.pct as number) / 100);
      effect = `${opt.pct} percent of the tax exempt`;
    } else if (opt.kind === "hcg_ratio") {
      // Sec. 201.057(c): the rate less the rate times the cost ratio over twice the median, never below zero
      const ratio = x.option!.param ?? opt.param!.default;
      const r = Math.max(0, first.rate - first.rate * (ratio / 2));
      tax = taxable * r;
      effect = `${(r * 100).toFixed(4).replace(/\.?0+$/, "")} percent of value (costs ${ratio} times the median)`;
    } else if (opt.kind === "credit_tier") {
      const c = creditPct(opt, x.option!);
      tax = first.tax * (1 - c.pct / 100);
      effect = `a ${c.pct} percent credit${c.price !== undefined ? ` (certified price $${c.price.toFixed(2)} for ${c.period}, 2005 dollars)` : ""}`;
    }
    withTotal = rest + tax;
    applied.push({ id: opt.id, name: opt.name, effect, cite: opt.cite });
  }
  const cr = x.credit ? p.options.find((o) => o.id === x.credit!.id && o.group === "credit") : undefined;
  if (x.credit && !cr) throw new Error(`${x.credit.id}: not a credit of ${x.state} ${x.product}`);
  if (cr) {
    const c = creditPct(cr, x.credit!);
    withTotal = withTotal * (1 - c.pct / 100);
    applied.push({ id: cr.id, name: cr.name, effect: `a ${c.pct} percent credit${c.price !== undefined ? ` (certified price $${c.price.toFixed(2)} for ${c.period}, 2005 dollars)` : ""}`, cite: cr.cite });
  }
  // chain 1010, TAX-15: a fee held by period takes the row that covers the month; a month no row covers has no fee
  // figure (the tax is still computed), and with no month (the calculator) the fee in force is used
  const fees = p.fees.map((f) => {
    if (f.periods?.length && x.month) {
      const row = periodOf(f.periods, x.month);
      if (!row || row.rate === undefined) return { id: f.id, name: f.name, amount: 0, cite: f.cite, notHeld: noRow(f.name, x.month, f.periods).message.slice(NOT_HELD.length) };
      return { id: f.id, name: f.name, amount: x.volume * row.rate, cite: f.cite };
    }
    return { id: f.id, name: f.name, amount: x.volume * f.per_unit, cite: f.cite };
  });
  return { gross, taxable, perUnitValue, base, baseTotal, withTotal, savings: baseTotal - withTotal, applied, fees };
}

const MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const monthName = (m: string) => `${MONTH_NAMES[Number(m.slice(5, 7)) - 1]} ${m.slice(0, 4)}`;

/** Chain 1010, TAX-02: the sentences beside the Texas gas price. The Comptroller's statewide averages are the rules
 *  file's (typed from its pages, with their link); the hub price of each month is the page's own, per Mcf, given in
 *  `hub` by month, and a month it does not hold drops its clause: no hub figure is typed. The first month of the list
 *  is set beside the hub price; the second gives how far the hub price stood from the two averages. */
export function wellValueWords(v: WellValues, hub: Record<string, number> | undefined): string[] {
  const out: string[] = [];
  const two = (x: number) => x.toFixed(2);
  const [a, b] = v.months;
  if (a) {
    const h = hub?.[a.month];
    out.push(`The Comptroller's statewide averages for ${monthName(a.month)} were USD ${two(a.gas_well)} per Mcf for gas wells and ${two(a.casinghead)} for casinghead gas${h !== undefined ? `, where this page's hub price gives ${two(h)}` : ""}.`);
  }
  const hb = b ? hub?.[b.month] : undefined;
  if (b && hb !== undefined) {
    const gaps = [b.gas_well, b.casinghead].map((x) => (hb / x - 1) * 100).sort((p, q) => p - q);   // negative: the hub price is under
    const n = (g: number) => Math.round(Math.abs(g));
    const [lo, hi] = gaps;
    out.push(hi <= 0 ? `In ${monthName(b.month)} the hub price was ${n(hi)} to ${n(lo)} percent under them.`
      : lo >= 0 ? `In ${monthName(b.month)} the hub price was ${n(lo)} to ${n(hi)} percent over them.`
      : `In ${monthName(b.month)} the hub price was from ${n(lo)} percent under to ${n(hi)} percent over them.`);
  }
  return out;
}

/** Chain 1010, TAX-20: the sentence beside a product whose Mcf has a pressure base (Louisiana gas). The factor is worked
 *  out here, the other base over the state's, and drawn to three decimals. */
export function pressureWords(stateName: string, p: NonNullable<Product["pressure_base"]>): string {
  return `${stateName}'s Mcf is measured at ${p.psia} pounds per square inch. Multiply a volume measured at ${p.other_psia}, as in ${p.other_where}, by ${(p.other_psia / p.psia).toFixed(3)} first.`;
}
