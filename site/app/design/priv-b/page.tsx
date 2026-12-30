// Chain 985 (session 33055): Privacy, direction B, "One visit, written down.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { Character } from "../_lib/parts";
import { Visit } from "./Visit";

export const metadata: Metadata = { title: { absolute: "Privacy, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="priv-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">One visit, written down.</h1>
            <p className="m-0 max-w-[58ch] text-base">For anyone who visits: the whole line one page view leaves, and what becomes of it.</p>
          </header>
          <Visit />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>By midnight</strong> we have forgotten which browser was yours.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every word, exactly: <Link href="/privacy">the full privacy page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
