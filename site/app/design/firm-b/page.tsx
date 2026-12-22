// Chain 985 (session 33014): Companies, direction B, "Look one up.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/who.json";
import type { Firms } from "../_lib/who";
import { Character } from "../_lib/parts";
import { Look } from "./Look";

export const metadata: Metadata = { title: { absolute: "Companies, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="firm-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Look one up.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever sells to power companies, lends to them or competes with them: what one of them runs, what it is building and what it has asked for.</p>
          </header>
          <Look c={data.companies as unknown as Firms} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Four numbers, and none of them is added to another.</strong> A plan and a request can be the same plant twice, so we keep them apart.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every company, with its plants, plans and filings: <Link href="/companies">the full directory</Link>. How a company is counted: <Link href="/data/methods/companies">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
