// Chain 985 (session 33007): Generators, direction B, "Which plant pays its way?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/earn.json";
import { Character } from "../_lib/parts";
import type { GenCase } from "../_lib/earn";
import { Race } from "./Race";

export const metadata: Metadata = { title: { absolute: "Generators, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="gen-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Which plant pays its way?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever builds, buys or lends to a power plant: what a year at market prices brings in, against the debt and the upkeep it has to cover.</p>
          </header>
          <Race cases={data.generator as unknown as Record<string, GenCase>} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>This is why power plants marry early.</strong> A contract fixes the price before the first panel goes up. The ones below are single, and most of them are struggling with the rent.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Add a contract, a tax credit or your own costs: <Link href="/cost-of-power/seller">the full calculator</Link>. How it is worked out: <Link href="/data/methods/generator_earns_algorithm">every number, step by step</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
