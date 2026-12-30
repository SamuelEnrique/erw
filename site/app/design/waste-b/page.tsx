// Chain 985 (session 33010): Curtailment, direction B, "The season of waste.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/infra.json";
import { Character } from "../_lib/parts";
import type { Waste } from "../_lib/infra";
import { Seasons } from "./Seasons";

export const metadata: Metadata = { title: { absolute: "Curtailment, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="waste-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">The season of waste.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever builds wind and solar, buys their power or writes the rules they run by: how much clean power was turned away, every month held.</p>
          </header>
          <Seasons share={data.waste.share as unknown as Waste["share"]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>April is the cruellest month,</strong> the poet said. Our figures say March runs it close. Mild days, strong sun, and nobody running the air conditioning.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">The reasons, the batteries and the price of those hours: <Link href="/curtailment">the full curtailment page</Link>. How it is counted: <Link href="/data/methods/curtailment">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
