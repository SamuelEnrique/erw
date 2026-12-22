// Chain 985 (session 33059): Events, direction A, "Nine times the grid was tested.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/storms.json";
import type { Storms } from "../_lib/rest";
import { Character } from "../_lib/parts";
import { Nine } from "./Nine";

export const metadata: Metadata = { title: { absolute: "Events, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="evts-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Nine times the grid was tested.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever plans for the next one: what each storm, heat wave and shutdown did to demand.</p>
          </header>
          <Nine storms={data as unknown as Storms} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Nine events,</strong> and not one of them checked the calendar first.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Prices, plants and trade for each event: <Link href="/events">Events</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
