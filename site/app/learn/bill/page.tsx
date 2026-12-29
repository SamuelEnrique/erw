import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Cite } from "@/components/Cite";
import { Num } from "@/components/Num";
import { Section } from "@/components/Section";
import { TableDownloads } from "@/components/tool/TableDownloads";
import rules from "@/data/bill_rules.json";
import { BILL_KEYS, YEAR_MIN_HOURS, defaultBill, shareYear, twelveMonths, type BillKey } from "@/lib/bill";
import { series, type SeriesRow } from "@/lib/data";
import { shown } from "@/lib/format";
import { attempt } from "@/lib/supabase";
import { BillCalc } from "./BillCalc";
import { BillDecisions } from "./Decisions";

// Session 43: electricity bill explainer v0, for learning. Two bills (PG&E E-TOU-C in California, a home in Oncor's
// area of ERCOT); session 52 adds three (SCE TOU-D-4-9PM, SDG&E TOU-DR1, a home in CenterPoint's area of Houston), every rate from data/bill_rules.json with its tariff passage; the wholesale share from
// cost_of_power_monthly (derived, docs/methods/cost_of_power.md). The defaults are computed here, on the server, and
// checked by scripts/check-values.mjs (keys bill|...).
export const metadata: Metadata = { title: "What is on an electricity bill" };
export const revalidate = 3600;

const M = "cost_of_power_monthly";

function Chip() {
  return (
    <Link href="/data/standard" title="Text written for this site, with its sources named; not data" className="ml-1 border border-rule px-1 text-xs uppercase tracking-wide text-muted no-underline">
      written, cited
    </Link>
  );
}

/** The load-weighted real-time price of the latest complete month, else the latest month held (partial). */
async function wholesaleOf(entity: string): Promise<{ row: SeriesRow; partial: boolean; year: { months: string[]; prices: number[]; short: number; most: number } | null } | null> {
  const rows = await series(M, { entity });
  const by = new Map<string, Record<string, SeriesRow>>();
  for (const r of rows) (by.get(r.ts_utc.slice(0, 7)) ?? by.set(r.ts_utc.slice(0, 7), {}).get(r.ts_utc.slice(0, 7))!)[r.variable] = r;
  const months = [...by.keys()].filter((m) => by.get(m)!.rt_load_weighted).sort();
  // row D-A3 (4 December 2026): the load-weighted price's hours are rt_load_hours (rt_hours, every price hour, in a table built before)
  const full = months.filter((m) => (by.get(m)!.rt_load_hours ?? by.get(m)!.rt_hours)?.value === by.get(m)!.hours_in_month?.value);
  const m = full.at(-1) ?? months.at(-1);
  // chain 1010 (BIL-14): the twelve months that end with the card's month, when the card's month is complete and each of
  // the twelve holds a price for at least nine tenths of its hours; `short` counts those of the twelve that lack hours,
  // `most` is the largest number of hours one lacks
  const lacks = (k: string) => (by.get(k)!.hours_in_month?.value ?? NaN) - ((by.get(k)!.rt_load_hours ?? by.get(k)!.rt_hours)?.value ?? NaN);
  const near = months.filter((k) => lacks(k) <= (1 - YEAR_MIN_HOURS) * by.get(k)!.hours_in_month!.value);
  const twelve = m && full.includes(m) ? twelveMonths(Object.fromEntries(near.map((k) => [k, by.get(k)!.rt_load_weighted.value])), m) : null;
  const gaps = twelve ? twelve.months.map(lacks).filter((h) => h > 0) : [];
  const year = twelve ? { ...twelve, short: gaps.length, most: Math.max(0, ...gaps) } : null;
  return m ? { row: by.get(m)!.rt_load_weighted, partial: !full.includes(m), year } : null;
}

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const monthWords = (m: string) => `${MONTHS[Number(m.slice(5, 7)) - 1]} ${m.slice(0, 4)}`;

const GLOSSARY: [string, string, string][] = [
  ["Kilowatt-hour (kWh)", "The unit a bill counts: a thousand watts used for an hour. All five tariffs charge by it.", "PG&E E-TOU-C; Oncor Tariff for Retail Delivery Service"],
  ["Time of use", "A rate that costs more in some hours. On E-TOU-C the peak is 4 to 9 p.m. every day.", "PG&E E-TOU-C, Sheet 5"],
  ["Baseline allowance", "A daily amount of use, set by climate zone and season, that earns a credit; use above it pays more.", "PG&E E-TOU-C, Sheets 2 and 5"],
  ["Base services charge", "PG&E's fixed daily charge, set by household income, whose revenue lowers the per-kWh rates.", "PG&E E-TOU-C, Sheets 1 and 2"],
  ["Generation", "The cost of making or buying the electricity itself.", "PG&E E-TOU-C, Sheet 3"],
  ["Transmission", "The high-voltage lines that move power from plants to cities, shared across a grid.", "PG&E E-TOU-C, Sheet 3; Oncor Rider TCRF"],
  ["Distribution", "The local wires, poles and transformers that reach each home.", "PG&E E-TOU-C, Sheet 3; Oncor Residential Service"],
  ["Retail electric provider", "In most of ERCOT, the company that sells the power and sends the bill; the customer chooses it.", "Oncor Tariff for Retail Delivery Service (Competitive Retailer)"],
  ["Rider", "A separate charge added to a tariff to recover one cost, such as transmission or a rate case.", "Oncor Tariff, Riders TCRF, EECRF, DCRF, RCE, MG, IS"],
  ["Wholesale price", "What power costs between generators and buyers on the grid, before wires and programs: the ERW's cost of power.", "ERW, how the cost of power is worked out"],
];

export default async function LearnBill() {
  // session 52: five bills; each wholesale reference is its ISO zone's (two bills may share one)
  const ents = [...new Set(BILL_KEYS.map((k) => rules.bills[k].wholesale_entity as string))];
  const got = await Promise.all(ents.map((e) => attempt(() => wholesaleOf(e))));
  const byEnt = Object.fromEntries(ents.map((e, i) => [e, got[i].ok ? got[i].data : null]));
  const W = Object.fromEntries(BILL_KEYS.map((k) => [k, byEnt[rules.bills[k].wholesale_entity]])) as Record<BillKey, Awaited<ReturnType<typeof wholesaleOf>>>;
  const bills = Object.fromEntries(BILL_KEYS.map((k) => [k, defaultBill(rules, k)])) as Record<BillKey, ReturnType<typeof defaultBill>>;
  const wholesale = Object.fromEntries(BILL_KEYS.map((s) => [s, W[s] ? { price: W[s]!.row.value, month: W[s]!.row.ts_utc.slice(0, 7), partial: W[s]!.partial } : null]));
  const note: Record<BillKey, string> = {
    CA: "Winter (the season on 2026-10-01, when the tariffs were read), 20 percent in peak hours, territory T (San Francisco), Income Tier 3, 30 days.",
    SCE: "Winter (the season on 2026-10-01), 20 percent from 4 to 9 p.m., a third in 8 a.m. to 4 p.m., Baseline Region 9, 30 days.",
    // chain 1010 (BIL-04): the share and the allowance are the rules file's (the hours in force since 1 April 2026; SDG&E's allowance by climate zone)
    SDGE: `Winter (the season on 2026-10-01, as the other two), 20 percent from 4 to 9 p.m., ${Math.round(rules.bills.SDGE.defaults.super_share * 1000) / 10} percent in super off-peak hours (the hours in force since 1 April 2026), 30 days; the baseline credit on the ${rules.bills.SDGE.defaults.region} zone's allowance, ${(rules.bills.SDGE.baseline_quantities.basic as Record<string, number[]>)[rules.bills.SDGE.defaults.region][1]} kWh a day in winter, until you pick your zone or enter your own.`,
    // chain 1010 (BIL-13): no tariff sets a Texas home's energy charge; the default is the charge at which the bill equals Texas's average price
    TX: `Energy charge $${rules.bills.TX.energy_default.rate.toFixed(4)} per kWh (the labelled default): no tariff sets it, because the home buys its power from a retailer it chooses. It is the charge at which this bill equals the average price Texas homes paid (EIA, ${monthWords(rules.bills.TX.energy_default.eia_row.ts_utc.slice(0, 7))}); the delivery lines are Oncor's own tariff.`,
    TXC: `Energy charge $${rules.bills.TXC.energy_default.rate.toFixed(4)} per kWh (the labelled default): no tariff sets it, because the home buys its power from a retailer it chooses. It is the charge at which this bill equals the average price Texas homes paid (EIA, ${monthWords(rules.bills.TXC.energy_default.eia_row.ts_utc.slice(0, 7))}); the delivery lines are CenterPoint's own tariff.`,
  };
  return (
    <Brand>
    <div>
      <h1 className="mb-1 text-3xl">What is on an electricity bill</h1>
      <div className="mb-5 max-w-3xl text-sm">
        <p className="mb-2">
          A home&apos;s electricity bill pays for much more than the power itself: the wires and poles on the street, the high-voltage grid, meters,
          state programs and credits. This page builds <span data-bill-intro>five bills line by line, three from the utilities&apos; own tariffs and two on Texas&apos;s average price</span>:
          a PG&amp;E, an SCE and an SDG&amp;E home in California, and a home in Oncor&apos;s and in CenterPoint&apos;s area of Texas, where the delivery lines are the wires
          company&apos;s tariff and the energy charge, which no tariff sets, is the one at which the bill equals the average price Texas homes paid. It then shows how much of
          each is the wholesale price of energy. <Chip />
        </p>
        <p className="text-muted">
          For learning, not a bill: the rates are the tariffs&apos; as read on 2026-09-30 (PG&amp;E), 2026-10-01 (SCE, SDG&amp;E, CenterPoint) and 2026-12-29 (Oncor, and SDG&amp;E&apos;s allowance and hours), taxes and local fees are not included, and your usage and plan
          differ. Wholesale prices: <Link href="/cost-of-power">cost of power</Link>. The grids: <Link href="/grid?grid=caiso">CAISO</Link>, <Link href="/grid?grid=ercot">ERCOT</Link>.
        </p>
      </div>

      <Section title="The default bills (600 kWh a month, an assumption)">
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {BILL_KEYS.map((s) => {
            const w = W[s];
            const wUsd = w ? (bills[s].kwh * w.row.value) / 1000 : null;
            // chain 1010 (BIL-14): the same default bill against each of the twelve complete months that end with the card's month
            const yr = w?.year ? shareYear(w.year.prices, bills[s].kwh, bills[s].total) : null;
            return (
              <div key={s} className="border border-rule bg-panel p-3 text-sm">
                <p className="font-semibold">{rules.bills[s].name}</p>
                <p>Total: <strong><Num check={`bill|${s}|total`} raw={bills[s].total}>{shown(bills[s].total)}</Num></strong> USD for {bills[s].kwh} kWh.</p>
                {w && wUsd !== null ? (
                  <p>
                    Wholesale energy: <Num check={`bill|${s}|wholesale|${w.row.ts_utc}`} raw={wUsd}>{shown(wUsd)}</Num> USD, <Num check={`bill|${s}|share|${w.row.ts_utc}`} raw={(wUsd / bills[s].total) * 100}>{shown((wUsd / bills[s].total) * 100)}</Num> percent
                    of the bill, at <Num check={`series|${M}|${w.row.entity}|${w.row.variable}|${w.row.ts_utc}`} raw={w.row.value}>{shown(w.row.value)}</Num> USD/MWh ({w.row.ts_utc.slice(0, 7)}{w.partial ? ", a partial month" : ""}).
                  </p>
                ) : <p className="text-muted">The wholesale price is not held.</p>}
                {w?.year && yr ? (
                  <p data-bill-year={s}>
                    Over the last twelve months the same bill&apos;s share ran from <Num check={`bill|${s}|year_low|${w.row.ts_utc}`} raw={yr.low}>{shown(yr.low)}</Num> to <Num check={`bill|${s}|year_high|${w.row.ts_utc}`} raw={yr.high}>{shown(yr.high)}</Num> percent, <Num check={`bill|${s}|year_mean|${w.row.ts_utc}`} raw={yr.mean}>{shown(yr.mean)}</Num> on average.{" "}
                    <span className="text-xs text-muted">({monthWords(w.year.months[0])} to {monthWords(w.year.months[11])}: this bill at today&apos;s rates, against each month&apos;s wholesale price{w.year.short === 1 ? `; 1 of the twelve months lacks ${w.year.most} of its hours of prices` : w.year.short > 1 ? `; ${w.year.short} of the twelve months lack up to ${w.year.most} of their hours of prices` : ""}.)</span>
                  </p>
                ) : null}
                <p className="text-xs text-muted">{note[s]}</p>
              </div>
            );
          })}
        </div>
        <Cite tables={[M]} note="Bills: each rate as its tariff states it (PG&E Electric Schedule E-TOU-C; SCE Schedule TOU-D; SDG&E Schedule TOU-DR1; Oncor and CenterPoint Tariffs for Retail Delivery Service). Wholesale: the load-weighted real-time price of the ISO's zone" />
        {/* session 335: the page's note (docs/methods/bill.md) */}
        <p className="mt-1 text-xs text-muted" data-method="1"><Link href="/data/methods/bill">Method</Link></p>
      </Section>

      <Section title="Build a bill">
        <BillCalc rules={rules} wholesale={wholesale} />
        <p className="mt-3 max-w-3xl text-sm">
          What is the rest? Each line of the bill above names it, in the utility&apos;s own tariff: the local wires, poles and transformers
          (distribution), the high-voltage grid (transmission), the meter and fixed charges, and programs the state funds through the bill, such as
          public purpose programs, energy efficiency and, in California, wildfire charges. Open a line to read what it is, why it exists and the tariff
          passage behind its rate. <Chip />
        </p>
      </Section>

      <Section title="Ten terms" aside={<Chip />}>
        <dl className="grid gap-x-6 gap-y-2 text-sm md:grid-cols-2">
          {GLOSSARY.map(([t, d, s]) => (
            <div key={t}><dt className="font-semibold">{t}</dt><dd>{d} <span className="text-xs text-muted">({s.startsWith("ERW, ") ? <Link href="/data/methods/cost_of_power">{s}</Link> : s})</span></dd></div>
          ))}
        </dl>
      </Section>
      {/* session 335: the page's one table, as CSV with a Python and a Stata reader (session 328's shared line); the bills'
          rates are the site's own file, each with its tariff passage */}
      {/* session 7533 (chain 304): the choices that move a figure, each with its default and source on hover */}
      <BillDecisions />
      <TableDownloads tables={[M]} />
    </div>
    </Brand>
  );
}
