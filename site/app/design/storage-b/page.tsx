// Chain 985 (session 33009): Storage, direction B, "The night shift.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/infra.json";
import { Character } from "../_lib/parts";
import { Shift } from "./Shift";

export const metadata: Metadata = { title: { absolute: "Storage, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="storage-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">The night shift.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever builds storage, sells into the same hours or runs the grid around it: when the batteries fill up, and when they give it back.</p>
          </header>
          <Shift day={data.day} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>They sleep in the sun and go to work at dusk.</strong> There is a short breakfast shift too. Nobody has told them about weekends, but we think they suspect.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">How many there are and who owns them: <Link href="/storage">the full storage page</Link>. What one earns: <Link href="/cost-of-power/battery">the battery calculator</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
