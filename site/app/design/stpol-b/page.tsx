// Chain 985 (session 33047): Policy for one state, direction B, "The latest for your state.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import learn from "@/data/design985/learn.json";
import type { Pol } from "../_lib/learn";
import { Character } from "../_lib/parts";
import { Latest } from "./Latest";

export const metadata: Metadata = { title: { absolute: "Policy for one state, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="stpol-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">The latest for your state.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a developer, a lender or a commission&apos;s staff: one state and its newest records, in the agency&apos;s own title.</p>
          </header>
          <Latest pol={learn.pol as unknown as Pol} to={learn.pol_built} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Read the title first.</strong> It is long, but the news is in it.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every record with its status and its next step: <Link href="/policy?view=monitor">the full policy monitor</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
