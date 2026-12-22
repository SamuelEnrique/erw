// Chain 985 (session 33012): Policy, direction A, "What is due.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/who.json";
import type { Policy } from "../_lib/who";
import { Character } from "../_lib/parts";
import { Due } from "./Due";

export const metadata: Metadata = { title: { absolute: "Policy, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="policy-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What is due.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever has to answer, comment or comply: every date the government has set for the next sixty days, in its own words.</p>
          </header>
          <Due p={data.policy as unknown as Policy} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>A deadline is a rule with a clock on it.</strong> Ours come with the sentence that set them, so you can blame the right agency.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every record, with filters and its history: <Link href="/policy">the full policy page</Link>. How a date is read: <Link href="/data/methods/policy_monitor">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
