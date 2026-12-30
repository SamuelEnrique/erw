// Chain 985 (session 33028): Congestion, direction A, "The price of a full line.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import where from "@/data/design985/where.json";
import type { Jam } from "../_lib/where";
import { Character } from "../_lib/parts";
import { Toll } from "./Toll";

export const metadata: Metadata = { title: { absolute: "Congestion, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="jam-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">The price of a full line.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a trader, a developer or their lender: what crowded lines add to the price in one place and take from it in another.</p>
          </header>
          <Toll jam={where.jam as unknown as Jam[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The same crowded line is good news on one side</strong> and bad news on the other.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every constraint, hour by hour, with its codes: <Link href="/congestion">the full congestion page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
