// Chain 985 (session 33011): Queues, direction B, "The wait.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/infra.json";
import { Character } from "../_lib/parts";
import type { Queue } from "../_lib/infra";
import { Wait } from "./Wait";

export const metadata: Metadata = { title: { absolute: "Queues, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="queue-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">The wait.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever is waiting to plug in a power plant, lending to one or wondering why it takes so long: how many years it took those who made it.</p>
          </header>
          <Wait q={data.queue as unknown as Queue} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>These are the ones who got in.</strong> Most of the queue went home. Bring a book, and a second book.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Who was built and who withdrew: <Link href="/queues">the full queues page</Link>. How the years are counted: <Link href="/data/methods/interconnection_queue_summary">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
