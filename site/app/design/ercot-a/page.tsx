// Chain 985 (session 33004): one grid (ERCOT), direction A, "One day, named once". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/grid.json";
import { Character } from "../_lib/parts";
import { GridRow, dayOf, type By } from "../_lib/gridparts";
import { OneDay } from "./OneDay";

export const metadata: Metadata = { title: { absolute: "ERCOT, direction A | ERW" }, robots: { index: false, follow: false } };

export default function ErcotA() {
  const d = data.day;
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="ercot-a">
        <div className="flex flex-col gap-5">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3">
            <h1 className="m-0">Texas, {dayOf(d.from, 6)}.</h1>
            <p className="m-0 max-w-[58ch] text-base">For anyone with a plant, a load or a position in Texas: what the grid used, what made it and what it cost, on one clock. ERCOT runs the power for most of the state.</p>
          </header>
          <GridRow on="ERCOT" />
          <OneDay hours={d.hours} by={d.by as By} demand={d.demand as number[]} price={d.price as number[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Why a day old?</strong> Because it is whole. Demand, generation and price reach us at different speeds, and a page that mixes three &quot;latests&quot; is a page you end up apologizing for.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Newer and not yet whole: <Link href="/board">the latest price</Link>. Longer: <Link href="/prices?tab=ercot">prices since 2015</Link>, <Link href="/queues">what is waiting to connect</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
