// Chain 985 (session 33006): Batteries, direction A, "Is it worth building?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/earn.json";
import { Character } from "../_lib/parts";
import type { BatCase } from "../_lib/earn";
import { Hole } from "./Hole";

export const metadata: Metadata = { title: { absolute: "Batteries, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="bat-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Is it worth building?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever builds grid batteries, lends to them or is asked to approve one: what the owners put in, and what comes back in twenty years.</p>
          </header>
          <Hole cases={data.battery as unknown as Record<string, BatCase>} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Covering your debt is not the same as paying off.</strong> The lender sleeps well here. It is the owner who should be reading this page twice.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Change the cost, the debt or the return asked: <Link href="/cost-of-power/battery">the full calculator</Link>. How a battery is split between its two jobs: <Link href="/data/methods/battery_earns_algorithm">every number, step by step</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
