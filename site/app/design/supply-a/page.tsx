// Chain 985 (session 33021): Supply, direction A, "Gas for the winter.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import use from "@/data/design985/use.json";
import type { Tank } from "../_lib/use";
import { Character } from "../_lib/parts";
import { Underground } from "./Underground";

export const metadata: Metadata = { title: { absolute: "Supply, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="supply-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Gas for the winter.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a gas buyer, a trader or a reporter: how much is in the ground, and whether that is a lot.</p>
          </header>
          <Underground gas={use.tanks[0] as unknown as Tank} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>We keep the winter underground.</strong> Every Thursday somebody goes and counts it.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every series, the trade figures and the next releases: <Link href="/supply">the full supply page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
