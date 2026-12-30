// Chain 985 (session 33018): ERCOT peak premium, direction B, "Every hour of a Texas year.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import price from "@/data/design985/price.json";
import type { Rug } from "../_lib/price";
import { Character } from "../_lib/parts";
import { Carpet } from "./Carpet";

export const metadata: Metadata = { title: { absolute: "ERCOT peak premium, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="peak-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Every hour of a Texas year.</h1>
            <p className="m-0 max-w-[58ch] text-base">For anyone who runs a battery, a plant or a big load in Texas: when power is dear, day after day, seen all at once.</p>
          </header>
          <Carpet rugs={price.premium.rugs as unknown as Record<string, Rug>} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Read it like a carpet.</strong> The pattern in the evening was not there ten years ago.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every hub, every month and the files: <Link href="/prices?tab=ercot">the full peak premium page</Link>. How it is counted: <Link href="/data/methods/ercot_peak_premium">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
