// Chain 985 (session 33005): Datacenters, direction B, "What if it could pause?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/datacenter.json";
import { Character } from "../_lib/parts";
import type { Dc } from "../_lib/dc";
import { Pause } from "./Pause";

export const metadata: Metadata = { title: { absolute: "Datacenters, direction B | ERW" }, robots: { index: false, follow: false } };

export default function DcB() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="dc-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What if it could pause?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever builds datacenters, powers them or has to say yes to one: what a large load pays, and how much of that a few hours are to blame for.</p>
          </header>
          <Pause grids={data.grids as Record<string, Dc>} step={data.step} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Hindsight is a wonderful trader.</strong> This picks the dearest hours after the fact. A real datacenter has to guess, so read it as the most that pausing could have saved, not as a plan.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">For the same load with its own hours, cooling and contract: <Link href="/cost-of-power">the full calculator</Link>. For how it is worked out: <Link href="/data/methods/cost_of_power">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
