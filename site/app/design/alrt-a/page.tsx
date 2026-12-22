// Chain 985 (session 33056): Flex Alert scorecard, direction A, "Did anyone turn it down?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/flex.json";
import type { Flex } from "../_lib/rest";
import { Character } from "../_lib/parts";
import { Evening } from "./Evening";

export const metadata: Metadata = { title: { absolute: "Flex Alert scorecard, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="alrt-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Did anyone turn it down?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever pays for the alerts, or writes about them: 38 evenings when California asked people to use less.</p>
          </header>
          <Evening flex={data as unknown as Flex} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>&ldquo;We cannot tell&rdquo;</strong> is a finding. It is also what most scorecards leave out.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every day, every model and how each was tested: <Link href="/grid/caiso/alerts">the full scorecard</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
