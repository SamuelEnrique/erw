// Chain 985 (session 33023): Battery awards, direction A, "On paper and in the bank.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import money from "@/data/design985/money.json";
import type { Award } from "../_lib/money";
import { Character } from "../_lib/parts";
import { Paper } from "./Paper";

export const metadata: Metadata = { title: { absolute: "Battery awards, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="award-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">On paper and in the bank.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever lends to a battery, owns one or models one: what Texas&apos;s batteries were awarded, against a perfect plan.</p>
          </header>
          <Paper months={money.awards as Award[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The model had a wonderful year.</strong> The model also never breaks down, never waits and never signs a contract.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every award, node by node, and why the model earns more: <Link href="/cost-of-power/battery/awards">the full awards page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
