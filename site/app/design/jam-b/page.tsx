// Chain 985 (session 33028): Congestion, direction B, "Twelve crowded lines.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import where from "@/data/design985/where.json";
import type { Line } from "../_lib/where";
import { Character } from "../_lib/parts";
import { Lines } from "./Lines";

export const metadata: Metadata = { title: { absolute: "Congestion, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="jam-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Twelve crowded lines.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a trader, a developer or their lender: the lines and transformers on the Plains that cost the most in 2026.</p>
          </header>
          <Lines lines={where.lines as unknown as Line[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Twelve lines and transformers,</strong> out of two thousand that filled up at least once.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every constraint, hour by hour, with its codes: <Link href="/congestion">the full congestion page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
