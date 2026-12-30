// Chain 985 (session 33049): Resource map, direction B, "Coast to coast.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import ground from "@/data/design985/ground.json";
import type { Ground } from "../_lib/ground";
import { Character } from "../_lib/parts";
import { Coast } from "./Coast";

export const metadata: Metadata = { title: { absolute: "Resource map, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="gnd-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Coast to coast.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a developer looking for land: the sun and the wind along one line across the country.</p>
          </header>
          <Coast ground={ground as Ground} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>No tolls on this road.</strong> Bring a hat for the middle.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Coal, gas, heat under the ground, and what is built on top: <Link href="/map?tab=resources">the full map</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
