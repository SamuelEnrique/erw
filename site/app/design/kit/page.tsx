// Session 49504 (chain 1016, 1 January 2027; Samuel's review of 30 December 2026): the shared kit, every piece with figures of the warehouse.
// In review (lib/release.ts), in no menu. No number is typed here: each is read from the front page's own files (../front/facts.ts).
import type { Metadata } from "next";
import type { ReactNode } from "react";
import { Brand } from "@/components/Brand";
import { Cited } from "@/components/kit/Cited";
import { CountUp, DrawnBars, DrawnLine, Enter, LiftCard } from "@/components/kit/Motion";
import { citation } from "@/lib/citation";
import { flowsCite, mixCite } from "../front/cites";
import { board14, boardBuilt, counts, countsDay, exchanges, filesBuilt, mix, n0, n1, pictures } from "../front/facts";
import { Again } from "./Again";

export const metadata: Metadata = { title: "The kit", robots: { index: false, follow: false } };

const brent = board14.find((r) => r.id === "eia-brent-spot")!, hubs = board14.filter((r) => r.unit === "USD/MWh"), dollars = (v: number) => `$${v.toFixed(2)}`;
const gas = mix.sources.find((s) => s.id === "gas")!, years = pictures.batteries.map(([y, mw]) => ({ name: String(y), value: mw / 1000 }));
const size = citation({ what: "the warehouse\u2019s size", read: countsDay, method: "front_page", tables: [], note: "Counted from the warehouse\u2019s own list of its tables." });
const oil = citation({ what: "Brent, spot", read: boardBuilt, method: "front_page", part: "the-price-board", tables: ["eia_fuel_spot_prices"], csv: ["eia_fuel_spot_prices"] });
const power = citation({ what: "day-ahead power", read: boardBuilt, method: "front_page", part: "the-price-board", tables: [["iso_hub_prices_history", ["caiso", "spp"]], "ercot_all_hub_prices_history"], asked: ["nyiso", "isone", "pjm", "miso"] });
const fleet = citation({ what: "batteries on EIA\u2019s list", read: filesBuilt, method: "front_page", part: "the-tools-figures", tables: ["eia860m_operating_generators"] });

const Piece = ({ title, children }: { title: string; children: ReactNode }) => (
  <section className="mb-12" data-piece={title}>
    <h2 className="mb-3 border-b border-rule pb-1 font-serif text-xl text-accent">{title}</h2>
    {children}
  </section>
);
/** A piece, and its reduced-motion twin beside it. */
const Pair = ({ draw }: { draw: (still: boolean) => ReactNode }) => (
  <Again>
    <div className="grid grid-cols-1 gap-8 sm:grid-cols-2 [&>*]:min-w-0">
      <div><p className="mb-2 text-xs text-muted">Moves</p>{draw(false)}</div>
      <div data-twin="1"><p className="mb-2 text-xs text-muted">Reduced motion</p>{draw(true)}</div>
    </div>
  </Again>
);

export default function Kit() {
  return (
    <Brand>
      <h1 className="mb-8 font-serif text-3xl text-accent">The kit</h1>
      <Piece title="Citation card">
        <p className="text-lg">Brent was {dollars(brent.last.v)} a barrel<Cited c={oil} /></p>
        <p id="kit-power" className="mt-4 mb-1 text-sm">Day-ahead power, a MWh<Cited c={power} /></p>
        <table className="text-sm" aria-labelledby="kit-power">
          <tbody>
            {hubs.map((r) => (
              <tr key={r.id} className="border-b border-rule">
                <th scope="row" className="py-1 pr-8 text-left font-normal first-letter:uppercase">{r.name.replace("Power, ", "")}</th>
                <td className="py-1 text-right tabular-nums">{dollars(r.last.v)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </Piece>
      <Piece title="Count">
        <p className="mb-3 text-sm">Rows in the warehouse<Cited c={size} /></p>
        <Pair draw={(still) => <p className="font-serif text-4xl text-ink"><CountUp value={counts.rows} still={still} /></p>} />
      </Piece>
      <Piece title="Drawn line">
        <p className="mb-6 text-sm">Brent, $ a barrel<Cited c={oil} /></p>
        <Pair draw={(still) => <DrawnLine days={brent.days} values={brent.v} say={dollars} words={`Brent, dollars a barrel, to ${brent.last.t}`} still={still} />} />
      </Piece>
      <Piece title="Drawn bars">
        <p className="mb-3 text-sm">Batteries, GW, added up by start year<Cited c={fleet} /></p>
        <Pair draw={(still) => <DrawnBars bars={years} hot={years[years.length - 1].name} say={(v) => `${n1(v)} GW`} words="Batteries in gigawatts, added up by the year each started" still={still} />} />
      </Piece>
      <Piece title="Lift and open">
        <p className="mb-3 text-sm">Largest flow<Cited c={flowsCite} /></p>
        <Pair draw={(still) => (
          <LiftCard href="/design/front" name="erw-front-lead" title="The week on the wires" still={still}>
            <span className="mt-2 block text-sm">{exchanges[0].from} to {exchanges[0].to}: {n1(exchanges[0].gw)} GW</span>
          </LiftCard>
        )} />
      </Piece>
      <Piece title="Entrance">
        <p className="mb-3 text-sm">One day<Cited c={mixCite} /></p>
        <Pair draw={(still) => <Enter still={still}><p className="font-serif text-2xl text-ink">Gas made {n0(gas.share * 100)}% of the day&rsquo;s power</p></Enter>} />
      </Piece>
    </Brand>
  );
}
