// Chain 985 (session 33004): one grid (ERCOT), direction B, "What is left to burn". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/grid.json";
import { Character } from "../_lib/parts";
import { GridRow, dayOf, type By } from "../_lib/gridparts";
import { Left } from "./Left";

export const metadata: Metadata = { title: { absolute: "ERCOT, direction B | ERW" }, robots: { index: false, follow: false } };

export default function ErcotB() {
  const d = data.day;
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="ercot-b">
        <div className="flex flex-col gap-5">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3">
            <h1 className="m-0">What the wind and sun left for Texas to burn.</h1>
            <p className="m-0 max-w-[58ch] text-base">For anyone who buys, sells or finances power in Texas. Take the weather&apos;s share off the day&apos;s demand, and watch what the price does.</p>
          </header>
          <GridRow on="ERCOT" />
          <Left date={dayOf(d.from, 6)} by={d.by as By} demand={d.demand as number[]} price={d.price as number[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>One day proves nothing.</strong> It does make a decent introduction. The same shape can be checked against every price since 2015, and please do.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm"><Link href="/prices?tab=ercot">Prices by hour since 2015</Link>, <Link href="/curtailment">what was turned away</Link>, <Link href="/cost-of-power">what a datacenter pays</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
