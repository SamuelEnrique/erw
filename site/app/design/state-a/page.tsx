// Chain 985 (session 33025): Every state, direction A, "What powers your state.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import where from "@/data/design985/where.json";
import type { States } from "../_lib/where";
import { Character } from "../_lib/parts";
import { Mix } from "./Mix";

export const metadata: Metadata = { title: { absolute: "Every state, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="state-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What powers your state.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a resident, a reporter or a teacher: where a state&apos;s electricity has come from since 2001.</p>
          </header>
          <Mix states={where.states as unknown as States} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Every state has a story in it.</strong> Most of them begin with coal.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Prices, plants, gas and the laws for large loads, state by state: <Link href="/states">the full states page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
