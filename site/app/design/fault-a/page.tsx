// Chain 985 (session 33048): Data faults, direction A, "Can you use the number?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import learn from "@/data/design985/learn.json";
import type { Fault } from "../_lib/learn";
import { Character } from "../_lib/parts";
import { Usable } from "./Usable";

export const metadata: Metadata = { title: { absolute: "Data faults, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="fault-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Can you use the number?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever quotes an energy figure: thirty faults found in public data, and what became of each.</p>
          </header>
          <Usable faults={learn.faults as unknown as Fault[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Every source is wrong somewhere.</strong> We write down where.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">The evidence behind every fault: <Link href="/data/faults">the full log</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
