// Chain 985 (session 33022): Severance tax, direction B, "What an exemption is worth.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import money from "@/data/design985/money.json";
import type { Month } from "../_lib/money";
import { Character } from "../_lib/parts";
import { Exempt } from "./Exempt";

export const metadata: Metadata = { title: { absolute: "Severance tax, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="sever-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What an exemption is worth.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a producer or their accountant: the tax on your oil or gas, with and without the breaks the law allows.</p>
          </header>
          <Exempt start={money.oil[money.oil.length - 1] as unknown as Month} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The rate on the poster is not the rate everybody pays.</strong> Ask the state first; it wants a form.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">The calculator with every rule and its page of law, and a lease month by month: <Link href="/severance">the full severance page</Link>. An estimate, not tax advice.</p>
        </section>
      </div>
    </Brand>
  );
}
