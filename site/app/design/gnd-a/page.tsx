// Chain 985 (session 33049): Resource map, direction A, "How much is enough?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import ground from "@/data/design985/ground.json";
import type { Ground } from "../_lib/ground";
import { Character } from "../_lib/parts";
import { Bar } from "./Bar";

export const metadata: Metadata = { title: { absolute: "Resource map, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="gnd-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">How much is enough?</h1>
            <p className="m-0 max-w-[58ch] text-base">For a developer looking for land: the wind and the sun of the lower 48, and what is left when you ask for more.</p>
          </header>
          <Bar ground={ground as Ground} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Raise the bar.</strong> The map gets shorter of breath.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Coal, gas, heat under the ground, and what is built on top: <Link href="/map?tab=resources">the full map</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
