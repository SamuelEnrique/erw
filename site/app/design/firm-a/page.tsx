// Chain 985 (session 33014): Companies, direction A, "Half of it.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/who.json";
import type { Firms } from "../_lib/who";
import { Character } from "../_lib/parts";
import { Half } from "./Half";

export const metadata: Metadata = { title: { absolute: "Companies, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="firm-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Half of it.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever sells to power companies, lends to them or competes with them: how few of them run how much.</p>
          </header>
          <Half c={data.companies as unknown as Firms} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>There are thousands of power companies.</strong> You could fit the ones that matter most in a school bus, if they agreed on who drives.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every company, with its plants, plans and filings: <Link href="/companies">the full directory</Link>. How a company is counted: <Link href="/data/methods/companies">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
