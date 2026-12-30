// Chain 985 (session 33026): Consumption, direction B, "Where business grew.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import where from "@/data/design985/where.json";
import type { Sales } from "../_lib/where";
import { Character } from "../_lib/parts";
import { Growth } from "./Growth";

export const metadata: Metadata = { title: { absolute: "Consumption, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="sales-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Where business grew.</h1>
            <p className="m-0 max-w-[58ch] text-base">For anyone who plans, sells or reports on power: how much more power businesses buy in each state than in 2019.</p>
          </header>
          <Growth sales={where.sales as unknown as Sales} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Offices, shops and datacenters share one line on the bill.</strong> In some states it is easy to guess which of them moved it.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every sector and state, by month: <Link href="/demand?view=consumption">the full consumption page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
