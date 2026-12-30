// Chain 985 (session 33006): Batteries, direction B, "Paid to wait, paid to work.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/earn.json";
import { Character } from "../_lib/parts";
import type { BatCase } from "../_lib/earn";
import { TwoJobs } from "./TwoJobs";

export const metadata: Metadata = { title: { absolute: "Batteries, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="bat-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Paid to wait, paid to work.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever builds grid batteries, lends to them or trades around them: which of a battery&apos;s two jobs pays the bills, and how that has changed.</p>
          </header>
          <TwoJobs cases={data.battery as unknown as Record<string, BatCase>} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Standing by used to be the better job.</strong> Then everybody with a battery applied for it. The power system calls that competition; the battery has another word.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">What the two jobs add up to after debt: <Link href="/cost-of-power/battery">the full calculator</Link>. How the hours are split so nothing is counted twice: <Link href="/data/methods/battery_earns_algorithm">every number, step by step</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
