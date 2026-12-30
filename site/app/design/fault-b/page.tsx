// Chain 985 (session 33048): Data faults, direction B, "When the data was wrong.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import learn from "@/data/design985/learn.json";
import type { Fault } from "../_lib/learn";
import { Character } from "../_lib/parts";
import { When } from "./When";

export const metadata: Metadata = { title: { absolute: "Data faults, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="fault-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">When the data was wrong.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever quotes an energy figure: the faults on a line of years, to check the dates you use.</p>
          </header>
          <When faults={learn.faults as unknown as Fault[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Check your dates</strong> before your reader does.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">The evidence behind every fault: <Link href="/data/faults">the full log</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
