// Chain 985 (session 33007): Generators, direction A, "What the sun is worth.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/earn.json";
import { Character } from "../_lib/parts";
import type { GenCase } from "../_lib/earn";
import { Discount } from "./Discount";

export const metadata: Metadata = { title: { absolute: "Generators, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="gen-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What the sun is worth.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever builds, buys or lends to a solar or wind plant: not the average price of power, but the price in the hours the plant is running.</p>
          </header>
          <Discount cases={data.generator as unknown as Record<string, GenCase>} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The sun sends no bill, and lately not much of a cheque.</strong> When every panel in the state is working, nobody is short of power. That is rather the point, and rather the problem.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">By hub, with a contract or without one: <Link href="/cost-of-power/seller">the full calculator</Link>. How it is worked out: <Link href="/data/methods/generator_earns_algorithm">every number, step by step</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
