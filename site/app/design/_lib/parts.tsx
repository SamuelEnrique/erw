// Chain 985 (session 33001): the blocks the three home directions share, so that only the direction differs. Words after
// docs/voice.md; figures from _lib/facts.ts.
import type { ReactNode } from "react";
import { SiteLink as Link } from "@/components/SiteLink";
import type { Facts } from "./facts";
import { n0 } from "./facts";

export const H2 = "m-0 font-serif text-[22px] font-semibold leading-tight text-ink";
const MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const month = (ym: string) => `${MONTH[Number(ym.slice(5, 7)) - 1]} ${ym.slice(0, 4)}`;

/** The latest prices as one ruled row: the grids whose license lets a visitor read them, and the three fuels. */
export function PricesNow({ f }: { f: Facts }) {
  return (
    <section aria-labelledby="now" className="border-t border-rule pt-4">
      <h2 id="now" className={H2}>Prices now</h2>
      <dl className="m-0 mt-3 grid grid-cols-2 gap-x-8 gap-y-5 sm:grid-cols-3 lg:grid-cols-6">
        {f.prices.map((p) => (
          <div key={p.id}>
            <dt className="text-sm font-medium">{p.name}</dt>
            <dd className="m-0 mt-0.5 font-serif text-2xl font-semibold tabular-nums">{p.value}</dd>
            <dd className="m-0 text-xs text-muted">{p.unit}<br />{p.what}<br />{p.when}</dd>
          </div>
        ))}
      </dl>
      <p className="m-0 mt-3 max-w-[68ch] text-xs text-muted">As each grid and the EIA publish them. A grid whose license is not settled is left out, never guessed. <Link href="/board">Every price held</Link></p>
    </section>
  );
}

export type Door = { id: string; href: string; title: string; line: string; figure: string; what: string };
export function doors(f: Facts): Door[] {
  return [
    { id: "grid", href: "/grid", title: "The grid", line: "What each US grid burns, trades and emits, hour by hour", figure: f.demand ? `${f.demand.mw} MW` : "not read", what: f.demand ? `Demand in the Lower 48, the hour from ${f.demand.when}` : "Demand in the Lower 48" },
    { id: "datacenters", href: "/cost-of-power", title: "Datacenters", line: "What a large load pays for power, grid by grid", figure: `${f.datacenter.per} USD per MWh`, what: `A flat load at ERCOT's North zone, ${month(f.datacenter.from)} to ${month(f.datacenter.to)}` },
    { id: "ask", href: "/ask", title: "Ask", line: "A question in plain words, answered from the tables it names", figure: `${f.questions.length} questions`, what: "Ready to start with, on US power and gas" },
    { id: "research", href: "/research", title: "Research", line: "One finding a day, with its chart and its data", figure: `${f.findings} findings`, what: "Approved and shown so far, each with its table and publisher" },
    { id: "thesis", href: "/thesis", title: "Thesis Builder", line: "A market report on one energy niche, every claim cited", figure: "none yet", what: "No report is listed until it has been read against its sources" },
  ];
}

export function DoorTable({ f }: { f: Facts }) {
  return (
    <>
    {/* a phone reads the same five as a list: a table that hides its figures past the edge answers nothing */}
    <ul className="m-0 list-none border-t border-ink p-0 sm:hidden">
      {doors(f).map((d) => (
        <li key={d.id} className="border-b border-rule py-3">
          <Link href={d.href} className="text-base font-semibold">{d.title}</Link>
          <p className="m-0 mt-0.5 text-sm">{d.line}</p>
          <p className="m-0 mt-1 font-mono text-sm">{d.figure}</p>
          <p className="m-0 text-xs text-muted">{d.what}</p>
        </li>
      ))}
    </ul>
    <div className="hidden overflow-x-auto sm:block">
      <table className="w-full min-w-[640px] border-collapse text-sm">
        <thead><tr><th scope="col" className="py-2 pr-3 text-left">Tool</th><th scope="col" className="px-3 py-2 text-right">A figure from it</th><th scope="col" className="py-2 pl-3 text-left">What the figure is</th></tr></thead>
        <tbody>
          {doors(f).map((d) => (
            <tr key={d.id} className="border-b border-rule">
              <th scope="row" className="py-3 pr-3 text-left font-normal"><Link href={d.href} className="font-semibold">{d.title}</Link><br /><span className="text-muted">{d.line}</span></th>
              <td className="px-3 py-3 text-right">{d.figure}</td>
              <td className="py-3 pl-3 text-muted">{d.what}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
    </>
  );
}

/** The character, in a module of its own, never beside a figure or in a chart (docs/brand.md, section 10). */
export function Character({ children, size = 72 }: { children: ReactNode; size?: number }) {
  return (
    <div className="flex items-end gap-5">
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img src="/brand/erw-character.svg" alt="ERW" width={size} height={(size * 120) / 96} className="shrink-0" />
      <div className="min-w-0 pb-1">{children}</div>
    </div>
  );
}

export function Counts({ f }: { f: Facts }) {
  return f.warehouse ? <>{n0(f.warehouse.all.rows)} rows in {n0(f.warehouse.all.tables)} tables, each with its publisher, its license and the time it was read.</> : <>The warehouse&apos;s own count was not read for this page.</>;
}
