// Chain 985 (session 33009): Storage, direction A, "Who has the batteries?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/infra.json";
import { Character } from "../_lib/parts";
import { Fleet } from "./Fleet";

export const metadata: Metadata = { title: { absolute: "Storage, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="storage-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Who has the batteries?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever builds storage, sells into the same hours or runs the grid around it: how much is plugged in, where, and for how long it lasts.</p>
          </header>
          <Fleet f={data.fleet} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Ask how big, then ask how long.</strong> A battery is a tap and a tank. Everybody quotes the tap.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">By owner, by county, by year of opening: <Link href="/storage">the full storage page</Link>. What one earns: <Link href="/cost-of-power/battery">the battery calculator</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
