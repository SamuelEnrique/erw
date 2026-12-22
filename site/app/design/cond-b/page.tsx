// Chain 985 (session 33057): Grid conditions, direction B, "Every week since 2018.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/cond.json";
import type { Cond } from "../_lib/rest";
import { Character } from "../_lib/parts";
import { Years } from "./Years";

export const metadata: Metadata = { title: { absolute: "Grid conditions, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="cond-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Every week since 2018.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever has to plan for a tight day: when California&apos;s come, and how often the operator said so.</p>
          </header>
          <Years cond={data as unknown as Cond} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Heat</strong> has a season here. So do notices.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">The hours behind each week, and the other six grids: <Link href="/conditions">Grid conditions</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
