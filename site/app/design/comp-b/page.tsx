// Chain 985 (session 33046): One company, direction B, "What do they run on?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import learn from "@/data/design985/learn.json";
import type { Fleet } from "../_lib/learn";
import { Character } from "../_lib/parts";
import { Ten } from "./Ten";

export const metadata: Metadata = { title: { absolute: "One company, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="comp-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What do they run on?</h1>
            <p className="m-0 max-w-[58ch] text-base">For a lender or a developer: the ten largest fleets in the country, and their fuels.</p>
          </header>
          <Ten fleet={learn.fleet as unknown as Fleet} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Same business, ten recipes.</strong> Nobody agrees on the seasoning.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every plant and every record that names it: <Link href="/companies/eia-6452">the full page of a company</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
