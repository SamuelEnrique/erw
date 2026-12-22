// Chain 985 (session 33027): Where and when power is spare, direction B, "Set your clock.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import where from "@/data/design985/where.json";
import type { Spare } from "../_lib/where";
import { Character } from "../_lib/parts";
import { Hours24 } from "./Hours24";

export const metadata: Metadata = { title: { absolute: "Where and when power is spare, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="spare-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Set your clock.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever can choose when to use power: nine places, and how often each hour is worth less than nothing.</p>
          </header>
          <Hours24 spare={where.spare as unknown as Spare[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>In California, spare power keeps office hours.</strong> On the Plains it works nights.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every place, year and hour: <Link href="/curtailment/where-when">the full where and when page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
