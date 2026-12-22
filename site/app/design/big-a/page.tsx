// Chain 985 (session 33040): Large load by grid, direction A, "Asked for is not built.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import more from "@/data/design985/more.json";
import type { Load } from "../_lib/more";
import { Character } from "../_lib/parts";
import { Steps } from "./Steps";

export const metadata: Metadata = { title: { absolute: "Large load by grid, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="big-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Asked for is not built.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a planner or an investor: what became of one utility&apos;s requests, stage by stage.</p>
          </header>
          <Steps load={more.load as unknown as Load[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Asking is free.</strong> Watch what happens to the number once it is not.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every filing with its page: <Link href="/datacenters?view=grids">large loads, grid by grid</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
