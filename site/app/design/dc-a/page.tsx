// Chain 985 (session 33005): Datacenters, direction A, "The sentence is the form". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/datacenter.json";
import { Character } from "../_lib/parts";
import type { Dc } from "../_lib/dc";
import { Sentence } from "./Sentence";

export const metadata: Metadata = { title: { absolute: "Datacenters, direction A | ERW" }, robots: { index: false, follow: false } };

export default function DcA() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="dc-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What a datacenter pays.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever is choosing the site, lending against it or checking the pitch: the wholesale price of power for a load that never sleeps.</p>
          </header>
          <Sentence grids={data.grids as Record<string, Dc>} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>This is the energy, and only the energy.</strong> Wires, taxes and the retailer&apos;s supper come on top. Anyone quoting you one number for all of it has left something out.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Next questions: <Link href="/cost-of-power?view=grids">the same load, grid by grid</Link>, <Link href="/queues">how long until it is connected</Link>, <Link href="/data/methods/cost_of_power">how this is worked out</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
