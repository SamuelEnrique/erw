// Chain 985 (session 33037): Storage build-out, direction A, "How fast it grew.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import more from "@/data/design985/more.json";
import type { Store } from "../_lib/more";
import { Character } from "../_lib/parts";
import { Pile } from "./Pile";

export const metadata: Metadata = { title: { absolute: "Storage build-out, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="stor-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">How fast it grew.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever builds or finances batteries: what runs in the United States, and what is planned.</p>
          </header>
          <Pile store={more.store as unknown as Store} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>In 2019 you could have missed them.</strong> Not any more.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every unit, its size and its place: <Link href="/storage?tab=buildout">the full page on the build-out</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
