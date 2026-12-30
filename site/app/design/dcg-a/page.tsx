// Chain 985 (session 33033): Datacenters grid by grid, direction A, "A year without a break.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import next from "@/data/design985/next.json";
import type { Bill } from "../_lib/next";
import { Character } from "../_lib/parts";
import { Running } from "./Running";

export const metadata: Metadata = { title: { absolute: "Datacenters grid by grid, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="dcg-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">A year without a break.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever sites a datacenter: what 100 megawatts, never switched off, paid for power in nine places.</p>
          </header>
          <Running bill={next.bill as unknown as Bill[]} months={next.bill_months} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Computers do not sleep.</strong> Their bills do not either.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Your own load, contract and delivery costs: <Link href="/cost-of-power?view=grids">the full page, grid by grid</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
