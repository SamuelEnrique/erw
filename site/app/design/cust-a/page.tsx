// Chain 985 (session 33034): What a battery saves a customer, direction A, "How big a battery?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { Character } from "../_lib/parts";
import { Size } from "./Size";

export const metadata: Metadata = { title: { absolute: "What a battery saves a customer, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="cust-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">How big a battery?</h1>
            <p className="m-0 max-w-[58ch] text-base">For a business with a demand charge: what a battery takes off the bill, and where more battery stops helping.</p>
          </header>
          <Size  />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>A battery bigger than your peak</strong> is mostly furniture.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Seasons, limits and every rule: <Link href="/battery/customer">the full calculator</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
