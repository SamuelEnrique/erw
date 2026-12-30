// Chain 985 (session 33045): The bill, direction B, "One bill, line by line.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { Character } from "../_lib/parts";
import { Lines } from "./Lines";

export const metadata: Metadata = { title: { absolute: "The bill, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="bill-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">One bill, line by line.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever pays one: a home&apos;s bill, one charge at a time, with what each is for.</p>
          </header>
          <Lines />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Somebody wrote every line.</strong> Here is what they meant.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every tariff line and a bill of your own: <Link href="/learn/bill">the full lesson</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
