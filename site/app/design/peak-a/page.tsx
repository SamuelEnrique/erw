// Chain 985 (session 33018): ERCOT peak premium, direction A, "The evening costs more now.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import price from "@/data/design985/price.json";
import { Character } from "../_lib/parts";
import { Shape } from "./Shape";

export const metadata: Metadata = { title: { absolute: "ERCOT peak premium, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="peak-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">The evening costs more now.</h1>
            <p className="m-0 max-w-[58ch] text-base">For anyone who runs a battery, a plant or a big load in Texas: what the hours from 4 to 9 p.m. cost, against noon.</p>
          </header>
          <Shape years={price.premium.years as Record<string, number[]>} hours={price.premium.hours as Record<string, number[]>} to={price.premium.hours_to} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The sun got a job.</strong> Noon has not been the same since.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every hub, every month and the files: <Link href="/prices?tab=ercot">the full peak premium page</Link>. How it is counted: <Link href="/data/methods/ercot_peak_premium">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
