// Chain 985 (session 33064): The in-review page, direction A, "This page is not open yet.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import final from "@/data/design985/final.json";
import type { TourStop } from "../_lib/final";
import { OPEN } from "../_lib/open";
import { Character } from "../_lib/parts";
import { Meanwhile } from "./Meanwhile";

export const metadata: Metadata = { title: { absolute: "The in-review page, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="shut-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">This page is not open yet.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever followed a link and arrived early.</p>
          </header>
          <Meanwhile stops={final.tour as unknown as TourStop[]} open={OPEN.map((p) => p.href)} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Early</strong> is better than wrong. We are checking.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">How a figure gets checked: <Link href="/data">Data and methods</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
